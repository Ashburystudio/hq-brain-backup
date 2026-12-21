#!/usr/bin/env python3
"""Automatic Instagram numbers for the Content Analyst (17). Read-only: it only ever sends GET requests to graph.instagram.com.

Usage (from the team folder; on Windows use py instead of python):
  python .claude/skills/content-learning/scripts/fetch_instagram.py setup <account>    # once per account; asks for the token
  python .claude/skills/content-learning/scripts/fetch_instagram.py run [--account A] [--force]
  python .claude/skills/content-learning/scripts/fetch_instagram.py status
  (testing: --root <folder>, --today YYYY-MM-DD, --config <file>)

The token lives in ONE file outside the team folders (default %USERPROFILE%\\.ashbury\\instagram.json, or the file named
in the ASHBURY_IG_CONFIG variable). It is never printed or written anywhere else; bots must not open that file.

`run` (the scheduled task runs it daily):
  1. refreshes each account's 60-day token when 30 days or less are left;
  2. lists the account's recent posts and reels (only those on or after the account's track_from date);
  3. links each one to its row in results/posts.csv: by the post's link (url column), else by account + day when that
     is unambiguous; anything else is listed as UNLINKED for 17 to place;
  4. for linked posts it appends one snapshot to results/metrics.csv at about 2, 7, 14 and 30 days of age (a number
     Robert typed in counts as a snapshot too); at most one row per post per day.
It writes only inside results/ (metrics.csv, ig-media.csv, fetch-log.csv, fetch-last.txt) and its own token file.
It never touches posts.csv, never posts, never reads comments or messages. Standard library only.
"""
import argparse
import csv
import datetime as dt
import getpass
import importlib.util
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HOST = "graph.instagram.com"
DEFAULT_VERSION = "v26.0"
# Read-only guard: these are the only paths the script will ever request.
ALLOWED = re.compile(r"^/(?:v\d+\.\d+/)?(?:me|me/media|\d+/insights|refresh_access_token)$")
SLOTS = (2, 7, 14, 30)        # ages (days) at which a snapshot is wanted
LAST_DAY = 35                 # stop fetching a post after this age
REFRESH_WHEN_LEFT = 30        # refresh the token when this many days or fewer remain
LONG_LIVED_DAYS = 60
METRICS = {
    "REELS": ["views", "reach", "saved", "shares", "likes", "comments", "ig_reels_avg_watch_time"],
    "FEED": ["views", "reach", "saved", "shares", "likes", "comments", "profile_visits", "follows"],
}
COLMAP = {"views": "views", "reach": "reach", "saved": "saves", "shares": "shares", "likes": "likes",
          "comments": "comments", "profile_visits": "profile_visits", "follows": "follows",
          "ig_reels_avg_watch_time": "avg_watch_s"}
MEDIA_COLS = ["media_id", "account", "permalink", "posted_at", "product_type", "media_type", "caption_head", "post_id",
              "first_seen"]
LOG_COLS = ["when", "account", "status", "media_seen", "snapshots", "note"]


def _load_results():
    spec = importlib.util.spec_from_file_location("ashbury_results", Path(__file__).with_name("results.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


RES = _load_results()
POST_COLS, METRIC_COLS = RES.POST_COLS, RES.METRIC_COLS


def day(s):
    return dt.date.fromisoformat(s)


def parse_day(s):
    try:
        return day(s[:10]) if s else None
    except ValueError:
        return None


# ---------- talking to Instagram (GET only) ----------

def _json(raw):
    try:
        return json.loads(raw.decode("utf-8"))
    except Exception:
        return {}


def http_get(url):
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "ashbury-content-analyst/1"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, _json(r.read())
    except urllib.error.HTTPError as e:
        return e.code, _json(e.read())
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return 0, {"error": {"message": f"network problem ({type(e).__name__})", "code": -1}}


class ApiError(Exception):
    def __init__(self, status, code, message):
        super().__init__(message)
        self.status, self.code, self.message = status, code, message

    is_network = property(lambda s: s.status == 0)
    is_token = property(lambda s: s.code == 190 or s.status == 401)
    is_permission = property(lambda s: s.code == 10 or (s.code is not None and 200 <= s.code < 300))
    is_rate = property(lambda s: s.code in (4, 17, 32, 613, 80002))
    fatal = property(lambda s: s.is_network or s.is_token or s.is_permission or s.is_rate)


class Api:
    def __init__(self, token, version=DEFAULT_VERSION, getter=http_get):
        self.token, self.version, self.getter = token, version, getter

    def get(self, path, **params):
        full = path if path == "/refresh_access_token" else f"/{self.version}{path}"
        if not ALLOWED.match(full):
            raise ValueError(f"path not allowed: {path}")
        q = {k: v for k, v in params.items() if v is not None}
        q["access_token"] = self.token
        url = f"https://{HOST}{full}?{urllib.parse.urlencode(q)}"
        status, body = self.getter(url)
        err = body.get("error") if isinstance(body, dict) else None
        if status != 200 or err:
            err = err or {}
            msg = str(err.get("message") or f"HTTP {status}").replace(self.token, "***")
            raise ApiError(status, err.get("code"), msg[:300])
        return body


def item_value(item):
    try:
        v = item["values"][0]["value"]
    except (KeyError, IndexError, TypeError):
        v = (item.get("total_value") or {}).get("value")
    return v if isinstance(v, (int, float)) else None


def fmt(v):
    return "" if v is None else (str(int(v)) if float(v).is_integer() else f"{v:.2f}".rstrip("0").rstrip("."))


def list_media(api, since):
    out, after = [], None
    for _ in range(10):
        body = api.get("/me/media", fields="id,caption,media_type,media_product_type,permalink,timestamp", limit=50,
                       after=after)
        data = body.get("data", [])
        out += data
        after = ((body.get("paging") or {}).get("cursors") or {}).get("after")
        oldest = parse_day(data[-1].get("timestamp", "")) if data else None
        if not data or not (body.get("paging") or {}).get("next") or not after or (oldest and oldest < since):
            break
    return out


def read_insights(api, media_id, product, bad):
    """Ask for all metrics at once; if the API refuses one, ask one by one and remember which are unsupported."""
    skip = bad.setdefault(product, set())
    want = [m for m in METRICS[product] if m not in skip]
    got, notes = {}, []
    if not want:
        return got, notes

    def ask(ms):
        for item in api.get(f"/{media_id}/insights", metric=",".join(ms)).get("data", []):
            v = item_value(item)
            if v is not None:
                got[item.get("name")] = v

    try:
        ask(want)
    except ApiError as e:
        if e.fatal:
            raise
        failed = []
        for m in (want if len(want) > 1 else []):
            try:
                ask([m])
            except ApiError as e2:
                if e2.fatal:
                    raise
                failed.append(m)
                notes.append(f"{m}: {e2.message}")
        if len(want) == 1:
            failed, notes = want, [f"{want[0]}: {e.message}"]
        if len(failed) < len(want):   # some worked: the failed ones are unsupported for this kind of post
            skip.update(failed)
    return got, notes


# ---------- files ----------

def config_path(override=None):
    return Path(override or os.environ.get("ASHBURY_IG_CONFIG") or Path.home() / ".ashbury" / "instagram.json")


def load_config(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def save_config(path, cfg):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    try:
        os.chmod(tmp, 0o600)
    except OSError:
        pass
    os.replace(tmp, path)


def read_csv(path, cols):
    if not path.is_file():
        return []
    with path.open(encoding="utf-8", newline="") as f:
        return [{c: (r.get(c) or "").strip() for c in cols} for r in csv.DictReader(f)]


def write_csv(path, cols, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def append_csv(path, cols, rows):
    if not rows:
        return
    new = not path.is_file() or path.stat().st_size == 0
    lead = False
    if not new:
        with path.open("rb") as f:
            f.seek(-1, os.SEEK_END)
            lead = f.read(1) != b"\n"
    with path.open("a", encoding="utf-8", newline="") as f:
        if new:
            f.write(",".join(cols) + "\n")
        elif lead:
            f.write("\n")
        csv.DictWriter(f, fieldnames=cols, lineterminator="\n").writerows(rows)


def shortcode(url):
    m = re.search(r"/(?:p|reels?|tv)/([\w-]+)", url or "")
    return m.group(1) if m else ""


# ---------- token ----------

class TokenProblem(Exception):
    pass


def ensure_token(acct, today, getter, version, save, emit, name):
    """Refresh the long-lived token when 30 days or less are left. Returns days left."""
    token_date = parse_day(acct.get("token_date")) or today
    exp = parse_day(acct.get("expires_at")) or token_date + dt.timedelta(days=LONG_LIVED_DAYS)
    left = (exp - today).days
    if 0 <= left <= REFRESH_WHEN_LEFT and (today - token_date).days >= 1:
        try:
            body = Api(acct["token"], version, getter).get("/refresh_access_token", grant_type="ig_refresh_token")
            acct["token"] = body["access_token"]
            acct["token_date"] = today.isoformat()
            secs = int(body.get("expires_in") or LONG_LIVED_DAYS * 86400)
            acct["expires_at"] = (today + dt.timedelta(seconds=secs)).isoformat()
            save()                      # keep the new token before doing anything else
            left = secs // 86400
            emit(f"{name}: token refreshed, valid for {left} more days")
        except (ApiError, KeyError) as e:
            if isinstance(e, ApiError) and e.is_token:
                raise TokenProblem(e.message)
            emit(f"WARN {name}: token refresh failed ({getattr(e, 'message', e)}); {left} days left")
    return left


# ---------- run ----------

def link_media(items, posts, taken):
    """Return {media_id: post_id} for media that can be matched with certainty."""
    links = {}
    by_code = {shortcode(p["url"]): p["id"] for p in posts if shortcode(p["url"])}
    for it in items:
        pid = by_code.get(shortcode(it["permalink"]))
        if pid and pid not in taken:
            links[it["media_id"]] = pid
            taken.add(pid)
    left = [it for it in items if it["media_id"] not in links]
    for it in left:
        d = parse_day(it["posted_at"])
        cands = [p for p in posts if p["id"] not in taken and p["account"].lower() == it["account"]
                 and (not p["platform"] or p["platform"].lower().startswith(("insta", "ig")))
                 and parse_day(p["date_posted"]) and d and abs((parse_day(p["date_posted"]) - d).days) <= 1]
        if len(cands) == 1:
            pd = parse_day(cands[0]["date_posted"])
            rivals = [o for o in left if o["media_id"] not in links and o is not it
                      and (d2 := parse_day(o["posted_at"])) and abs((d2 - pd).days) <= 1]
            if not rivals:
                links[it["media_id"]] = cands[0]["id"]
                taken.add(cands[0]["id"])
    return links


def needs_snapshot(age, ages, today_has_row):
    if today_has_row or age < SLOTS[0] or age > LAST_DAY:
        return False
    return any(s <= age and not any(a >= s for a in ages) for s in SLOTS)


def run(root, today, only=None, force=False, getter=http_get, cfg_file=None):
    lines = []

    def emit(s):
        lines.append(s)
        print(s)

    res = root / "results"
    cpath = config_path(cfg_file)
    cfg = load_config(cpath)
    if not cfg or not cfg.get("accounts"):
        emit(f"NO CONFIG: {cpath} is missing or has no accounts. Robert runs ops\\ig_connect.cmd once per account "
             "(see ops/instagram-numbers-setup.md). Until then, numbers come from Robert's drops in results/inbox/.")
        return 2, lines
    version, unit = cfg.get("api_version", DEFAULT_VERSION), cfg.get("avg_watch_unit", "ms")
    posts = read_csv(res / "posts.csv", POST_COLS)
    mets = read_csv(res / "metrics.csv", METRIC_COLS)
    media = read_csv(res / "ig-media.csv", MEDIA_COLS)
    bad, worst, logrows = {}, 0, []
    for name, acct in sorted(cfg["accounts"].items()):
        if only and name != only:
            continue
        status, note, seen, snaps = "OK", "", 0, 0
        try:
            left = ensure_token(acct, today, getter, version, lambda: save_config(cpath, cfg), emit, name)
            api = Api(acct["token"], version, getter)
            try:
                me = api.get("/me", fields="user_id,username,followers_count")
            except ApiError as e:
                if e.fatal:
                    raise
                me = api.get("/me", fields="user_id,username")
            followers = me.get("followers_count")
            floor = today - dt.timedelta(days=LAST_DAY)
            since = max(parse_day(acct.get("track_from")) or floor, floor)
            items = []
            for it in list_media(api, since):
                posted = parse_day(it.get("timestamp", ""))
                prod = it.get("media_product_type", "")
                if not posted or posted < since or prod not in METRICS:
                    continue
                items.append({"media_id": it["id"], "account": name, "permalink": it.get("permalink", ""),
                              "posted_at": it.get("timestamp", "")[:19], "product_type": prod,
                              "media_type": it.get("media_type", ""),
                              "caption_head": " ".join((it.get("caption") or "").split())[:60], "post_id": "",
                              "first_seen": today.isoformat()})
            seen = len(items)
            known = {r["media_id"]: r for r in media}
            taken = {r["post_id"] for r in media if r["post_id"]}
            fresh = []
            for it in items:
                if it["media_id"] in known:
                    known[it["media_id"]].update(permalink=it["permalink"], caption_head=it["caption_head"])
                else:
                    media.append(it)
                    known[it["media_id"]] = it
                if not known[it["media_id"]]["post_id"]:
                    fresh.append(known[it["media_id"]])
            for mid, pid in link_media(fresh, posts, taken).items():
                known[mid]["post_id"] = pid
            new_rows = []
            for it in items:
                row = known[it["media_id"]]
                pid = row["post_id"]
                if not pid:
                    if (today - parse_day(row["posted_at"])).days <= LAST_DAY:
                        emit(f"UNLINKED {name} media {row['media_id']} {row['posted_at'][:10]} {row['permalink']} "
                             f"\"{row['caption_head']}\"")
                    continue
                post = next((p for p in posts if p["id"] == pid), None)
                if post is None:
                    emit(f"NOTE {name}: {row['media_id']} is linked to {pid}, which is not in posts.csv; skipped")
                    continue
                posted = parse_day(post["date_posted"]) or parse_day(row["posted_at"])
                mine = [m for m in mets if m["post_id"] == pid]
                ages = [(day(m["date_checked"]) - posted).days for m in mine]
                age = (today - posted).days
                has_today = any(m["date_checked"] == today.isoformat() for m in mine)
                if not (needs_snapshot(age, ages, has_today) or (force and not has_today and 0 <= age <= LAST_DAY)):
                    continue
                got, notes = read_insights(api, row["media_id"], row["product_type"], bad)
                if notes:
                    emit(f"NOTE {name} {pid}: some numbers unavailable ({'; '.join(notes)[:200]})")
                if not got:
                    continue
                snap = {c: "" for c in METRIC_COLS}
                snap.update(post_id=pid, date_checked=today.isoformat())
                for k, col in COLMAP.items():
                    if k in got:
                        v = got[k] / (1000 if unit == "ms" else 1) if k == "ig_reels_avg_watch_time" else got[k]
                        snap[col] = fmt(round(v, 2) if k == "ig_reels_avg_watch_time" else v)
                if followers is not None:
                    snap["followers"] = str(followers)
                try:
                    if snap["avg_watch_s"] and float(post["length_s"] or 0) and float(snap["avg_watch_s"]) > 1.5 * float(post["length_s"]):
                        emit(f"WARN {name} {pid}: average watch time {snap['avg_watch_s']}s is longer than the post; "
                             "check the unit (set avg_watch_unit to \"s\" in the token file if the API reports seconds)")
                except ValueError:
                    pass
                new_rows.append(snap)
                mets.append(snap)
            snaps = len(new_rows)
            append_csv(res / "metrics.csv", METRIC_COLS, new_rows)
            write_csv(res / "ig-media.csv", MEDIA_COLS, media)
            note = f"{left} days of token left" + (f", followers {followers}" if followers is not None else "")
            emit(f"OK {name} (@{me.get('username', '?')}): {seen} posts seen, {snaps} new snapshots, {note}")
            if left <= 14:
                emit(f"WARN {name}: token ends in {left} days; if the refresh keeps failing Robert must make a new token")
        except TokenProblem as e:
            status, note = "TOKEN", f"token rejected ({e}). Robert must make a new token (ops/instagram-numbers-setup.md)"
        except ApiError as e:
            status = "TOKEN" if e.is_token else "NO_INSIGHTS" if e.is_permission else "RATE" if e.is_rate else "FAILED"
            note = e.message + (" - the token lacks the insights permission (instagram_business_manage_insights)"
                                if e.is_permission else " - token expired or revoked: Robert must make a new token"
                                if e.is_token else "")
        except Exception as e:  # keep going with the other account; never show the token
            status, note = "FAILED", f"{type(e).__name__}: {str(e).replace(acct.get('token', '-'), '***')[:150]}"
        if status != "OK":
            worst = 1
            emit(f"{status} {name}: {note}")
        logrows.append({"when": f"{today.isoformat()} {dt.datetime.now().strftime('%H:%M')}", "account": name,
                        "status": status, "media_seen": seen, "snapshots": snaps, "note": note[:200]})
    res.mkdir(exist_ok=True)
    append_csv(res / "fetch-log.csv", LOG_COLS, logrows)
    (res / "fetch-last.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return worst, lines


# ---------- setup and status ----------

def setup(root, account, today, getter=http_get, ask=input, ask_secret=getpass.getpass, cfg_file=None, show=False,
          track_from=None):
    if not re.fullmatch(r"[a-z0-9_]{2,20}", account or ""):
        print("Account name: letters and digits, e.g. ashbury or personal.")
        return 2
    token = (ask("Paste the token and press Enter: ") if show else ask_secret("Paste the token (nothing shows as you paste), then Enter: ")).strip()
    cpath = config_path(cfg_file)
    cfg = load_config(cpath) or {}
    version = cfg.get("api_version", DEFAULT_VERSION)
    api = Api(token, version, getter)
    try:
        me = api.get("/me", fields="user_id,username")
    except ApiError as e:
        print(f"Instagram refused the token: {e.message}")
        return 1
    user = me.get("username", "?")
    print(f"This token belongs to @{user}.")
    if ask(f"Is that the {account} account? Type yes to save: ").strip().lower() != "yes":
        print("Nothing saved.")
        return 1
    try:
        items = [m for m in api.get("/me/media", fields="id,media_product_type,permalink", limit=10).get("data", [])
                 if m.get("media_product_type") in METRICS]
        if items:
            got = api.get(f"/{items[0]['id']}/insights", metric="reach")
            print(f"Insights test: OK (reach {item_value(got['data'][0]) if got.get('data') else '?'} on {items[0].get('permalink', 'a post')}).")
        else:
            print("Insights test skipped: no posts or reels on the account yet.")
    except ApiError as e:
        print(f"Insights test FAILED: {e.message}")
        print("The token can see the account but not its numbers. In the Meta app, turn on instagram_business_manage_insights, then make a new token.")
        return 1
    old = cfg.setdefault("accounts", {}).get(account, {})
    cfg["accounts"][account] = {"token": token, "user_id": str(me.get("user_id", "")), "username": user,
                                "token_date": today.isoformat(),
                                "expires_at": (today + dt.timedelta(days=LONG_LIVED_DAYS)).isoformat(),
                                "track_from": track_from or old.get("track_from") or today.isoformat()}
    cfg.setdefault("api_version", version)
    cfg.setdefault("avg_watch_unit", "ms")
    save_config(cpath, cfg)
    print(f"Saved. Posts from {cfg['accounts'][account]['track_from']} on will be tracked. Token file: {cpath}")
    return 0


def status(root, today, cfg_file=None):
    cpath = config_path(cfg_file)
    cfg = load_config(cpath)
    if not cfg or not cfg.get("accounts"):
        print(f"NOT SET UP: no token file at {cpath}. Numbers come from Robert's drops in results/inbox/ until he runs ops\\ig_connect.cmd.")
        return 2
    log = read_csv(root / "results" / "fetch-log.csv", LOG_COLS)
    media = read_csv(root / "results" / "ig-media.csv", MEDIA_COLS)
    for name, a in sorted(cfg["accounts"].items()):
        exp = parse_day(a.get("expires_at"))
        left = (exp - today).days if exp else None
        last = [r for r in log if r["account"] == name]
        unl = [r for r in media if r["account"] == name and not r["post_id"]
               and parse_day(r["posted_at"]) and (today - parse_day(r["posted_at"])).days <= LAST_DAY]
        print(f"{name} (@{a.get('username', '?')}): token {'ends in ' + str(left) + ' days' if left is not None else 'expiry unknown'}; "
              f"tracking from {a.get('track_from', '?')}; last run: "
              f"{(last[-1]['when'] + ' ' + last[-1]['status']) if last else 'never'}; unlinked recent posts: {len(unl)}")
    return 0


def main():
    for s in ("stdout", "stderr"):
        st = getattr(sys, s)
        if st is None:
            setattr(sys, s, open(os.devnull, "w"))
        else:
            try:
                st.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["setup", "run", "status"])
    ap.add_argument("account", nargs="?")
    ap.add_argument("--account", dest="only", default="")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--show", action="store_true", help="setup: show the token as you paste it")
    ap.add_argument("--track-from", default="")
    ap.add_argument("--root", default="")
    ap.add_argument("--today", default="")
    ap.add_argument("--config", default="")
    a = ap.parse_args()
    root = Path(a.root) if a.root else Path(__file__).resolve().parents[4]
    today = day(a.today) if a.today else dt.date.today()
    if a.cmd == "setup":
        return setup(root, a.account, today, cfg_file=a.config or None, show=a.show, track_from=a.track_from or None)
    if a.cmd == "status":
        return status(root, today, a.config or None)
    code, _ = run(root, today, only=a.only or None, force=a.force, cfg_file=a.config or None)
    return code


if __name__ == "__main__":
    sys.exit(main())
