#!/usr/bin/env python3
"""Build and credit the channel's real-recording sound library from Openverse (openly licensed audio).

  search QUERY [--max-dur 6] [--licenses cc0,pdm,by] [--n 10]
        list matches (id, licence, length, source, title, creator)
  get QUERY --type TYPE --lib DIR [--n 5] [--max-dur 6] [--min-dur 0.1] [--licenses ...] [--dry-run]
        download into DIR/TYPE/ and record each file in DIR/catalog.csv and DIR/credits.csv
  fill --root library/sfx [--plan plan.json] [--dry-run]
        run a whole plan (default: the channel's starter set) into ROOT/openverse (main) and
        ROOT/openverse-extra (fallback whooshes/hits, so the channel kit stays the signature sound)
  catalog DIR [--own "earshot 0.x, kit bible/sound-kit.json, terms checked 2026-11-17"]
        write DIR/catalog.csv from type-named subfolders (e.g. the earshot channel kit); with --own, also a
        credits.csv marking every file as channel-made with that licence note
  credits RESOLVED_CUES.json --lib DIR [--lib DIR...] [--out credits.md]
        attribution for every library file an episode used (from Real SFX's *_resolved_cues.json)

Licence rule (monetized channel): only CC0, Public Domain Mark and CC BY are fetched. CC BY needs the
credit line in the video description (the credits command writes it). Never BY-SA (share-alike would reach
the whole video), never NC or ND. Openverse reports licences from the source site; for any CC BY sound
used in an episode, open its landing URL once and confirm the licence before publishing.

catalog.csv (type,file,source) is what Real SFX reads to know each sound's role.
Openverse anonymous limits: 20 requests/min, 200/day; this script paces itself and backs off on 429.
"""
import argparse, csv, datetime, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

API = "https://api.openverse.org/v1/audio/"
ALLOWED = {"cc0", "pdm", "by"}
UA = {"User-Agent": "channel-sound-library/1.0 (sound-recipe skill)"}
CREDIT_FIELDS = ["file", "openverse_id", "title", "creator", "creator_url", "license", "license_version",
                 "license_url", "landing_url", "provider", "attribution", "retrieved"]
TYPES = {"whoosh", "impact", "riser", "pop", "chime", "ui", "click", "typing", "error", "camera", "paper",
         "glass", "foley", "water", "ambience", "glitch", "other", "atmosphere"}

# Starter set for a business-history channel (~16 requests). "extra" = fallback tier in Real SFX.
DEFAULT_PLAN = [
    {"type": "paper", "queries": ["paper rustle", "page turn", "document stamp"], "n": 5},
    {"type": "typing", "queries": ["typewriter typing", "keyboard typing"], "n": 4},
    {"type": "camera", "queries": ["camera shutter", "film camera flash"], "n": 4},
    {"type": "other", "queries": ["coins drop", "cash register"], "n": 4},   # "other": Real SFX reads the coin role from the name
    {"type": "foley", "queries": ["pen writing", "desk drawer"], "n": 4},
    {"type": "ambience", "queries": ["office ambience", "trading floor crowd", "city street ambience", "room tone"], "n": 3},
    {"type": "chime", "queries": ["bell ding", "stock exchange bell"], "n": 3},
    {"type": "whoosh", "queries": ["whoosh", "swoosh"], "n": 6, "lib": "extra"},
    {"type": "impact", "queries": ["impact hit", "boom hit"], "n": 6, "lib": "extra"},
]

_last = [0.0]


def call(params):
    """GET the audio search with pacing (≤ 20/min) and backoff on 429."""
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(4):
        wait = 3.2 - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                left = r.headers.get("x-ratelimit-available-anon_sustained")
                if left is not None and int(left) < 10:
                    print(f"WARN only {left} Openverse requests left today (anonymous limit 200/day)")
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 3:
                time.sleep(30 * (attempt + 1)); continue
            raise
    return {}


def search(q, licenses, max_dur, min_dur, n):
    lic = ",".join(sorted(set(licenses) & ALLOWED))
    if not lic:
        sys.exit("error: none of the requested licences are allowed (cc0, pdm, by)")
    d = call({"q": q, "license": lic, "page_size": 20})
    out = []
    for r in d.get("results", []):
        dur = (r.get("duration") or 0) / 1000.0
        if r.get("license") not in ALLOWED or not r.get("url"):
            continue
        if dur and (dur > max_dur or dur < min_dur):
            continue
        out.append(r)
    # public domain first: fewer credits to carry in every description
    out.sort(key=lambda r: 0 if r.get("license") in ("cc0", "pdm") else 1)
    return out[:n]


def slug(s, n=40):
    return re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")[:n] or "sound"


def append_csv(path, fields, row):
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        if new:
            w.writeheader()
        w.writerow(row)


def known_ids(lib):
    p = os.path.join(lib, "credits.csv")
    if not os.path.exists(p):
        return set()
    return {r["openverse_id"] for r in csv.DictReader(open(p, encoding="utf-8"))}


def get(q, typ, lib, n, max_dur, min_dur, licenses, dry):
    if typ not in TYPES:
        sys.exit(f"error: --type must be one of {', '.join(sorted(TYPES))}")
    have = known_ids(lib)
    res = [r for r in search(q, licenses, max_dur, min_dur, n * 2) if r["id"] not in have][:n]
    os.makedirs(os.path.join(lib, typ), exist_ok=True)
    got = 0
    for r in res:
        ext = (r.get("filetype") or os.path.splitext(urllib.parse.urlparse(r["url"]).path)[1].lstrip(".") or "mp3").lower()
        rel = f"{typ}/ov_{slug(r.get('title'))}_{r['id'][:8]}.{ext}"
        dest = os.path.join(lib, rel)
        if dry:
            print(f"would get [{r['license']}] {rel}  <- {r['url']}")
            continue
        try:
            with urllib.request.urlopen(urllib.request.Request(r["url"], headers=UA), timeout=60) as resp, open(dest, "wb") as f:
                f.write(resp.read())
        except (urllib.error.URLError, OSError) as e:
            print(f"FAILED {r['id']} ({r['url']}): {e}")
            continue
        append_csv(os.path.join(lib, "catalog.csv"), ["type", "file", "source"],
                   {"type": typ, "file": rel, "source": f"{r.get('title', '')} — {r.get('creator', '')} ({r.get('provider', '')})"})
        append_csv(os.path.join(lib, "credits.csv"), CREDIT_FIELDS, {
            "file": rel, "openverse_id": r["id"], "title": r.get("title", ""), "creator": r.get("creator", ""),
            "creator_url": r.get("creator_url", ""), "license": r["license"], "license_version": r.get("license_version", ""),
            "license_url": r.get("license_url", ""), "landing_url": r.get("foreign_landing_url", ""),
            "provider": r.get("provider", ""), "attribution": r.get("attribution", ""),
            "retrieved": datetime.date.today().isoformat()})
        got += 1
        print(f"got [{r['license']}] {rel}")
    if not dry:
        print(f"{got} new file(s) for '{q}' in {lib}/{typ}")
    return got


def catalog(lib, own=None):
    rows = []
    for typ in sorted(os.listdir(lib)):
        d = os.path.join(lib, typ)
        if not os.path.isdir(d) or typ not in TYPES:
            continue
        for fn in sorted(os.listdir(d)):
            if fn.lower().endswith((".wav", ".mp3", ".flac", ".ogg", ".aif", ".aiff")):
                rows.append({"type": typ, "file": f"{typ}/{fn}", "source": os.path.splitext(fn)[0]})
    with open(os.path.join(lib, "catalog.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["type", "file", "source"])
        w.writeheader(); w.writerows(rows)
    if own:
        with open(os.path.join(lib, "credits.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=CREDIT_FIELDS)
            w.writeheader()
            for r in rows:
                w.writerow({"file": r["file"], "openverse_id": "", "title": r["source"], "creator": "channel",
                            "license": "own", "attribution": own, "retrieved": datetime.date.today().isoformat()})
    print(f"wrote {lib}/catalog.csv ({len(rows)} files)" + (" and credits.csv (channel-made)" if own else ""))


def credits(resolved, libs, out):
    used = {os.path.normcase(os.path.abspath(c["file"])) for c in json.load(open(resolved, encoding="utf-8")).get("cues", []) if c.get("file")}
    need, courtesy, own, unknown = [], [], [], []
    seen = set()
    for lib in libs:
        p = os.path.join(lib, "credits.csv")
        if not os.path.exists(p):
            continue
        for r in csv.DictReader(open(p, encoding="utf-8")):
            full = os.path.normcase(os.path.abspath(os.path.join(lib, r["file"])))
            if full in used:
                seen.add(full)
                (need if r["license"] == "by" else own if r["license"] == "own" else courtesy).append(r)
    libroots = [os.path.normcase(os.path.abspath(l)) for l in libs]
    for f in used - seen:
        if any(f.startswith(root) for root in libroots):
            unknown.append(f)
    lines = ["## Sound credits", ""]
    if need:
        lines += ["Required (CC BY) — paste into the video description:", ""]
        lines += [f"- {r['attribution'] or (r['title'] + ' by ' + r['creator'] + ' — CC BY ' + r['license_version'])} ({r['landing_url']})" for r in need]
        lines += [""]
    if courtesy:
        lines += ["Public domain / CC0 (no credit required; kept for the record):", ""]
        lines += [f"- {r['title']} — {r['creator']} ({r['license']}, {r['landing_url']})" for r in courtesy]
        lines += [""]
    if own:
        lines += ["Channel-made (earshot kit):", ""]
        lines += [f"- {r['file']} — {r['attribution']}" for r in own]
        lines += [""]
    if unknown:
        lines += ["WARNING — used files with no licence record (replace or document before publishing):", ""]
        lines += [f"- {u}" for u in unknown]
    text = "\n".join(lines) + "\n"
    if out:
        open(out, "w", encoding="utf-8").write(text)
    print(text)
    if unknown:
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("search", "get"):
        p = sub.add_parser(name)
        p.add_argument("query")
        p.add_argument("--n", type=int, default=10 if name == "search" else 5)
        p.add_argument("--max-dur", type=float, default=6.0)
        p.add_argument("--min-dur", type=float, default=0.1)
        p.add_argument("--licenses", default="cc0,pdm,by")
        if name == "get":
            p.add_argument("--type", required=True)
            p.add_argument("--lib", required=True)
            p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("fill"); p.add_argument("--root", required=True); p.add_argument("--plan"); p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("catalog"); p.add_argument("lib"); p.add_argument("--own")
    p = sub.add_parser("credits"); p.add_argument("resolved"); p.add_argument("--lib", action="append", required=True); p.add_argument("--out")
    a = ap.parse_args()

    if a.cmd == "search":
        for r in search(a.query, a.licenses.split(","), a.max_dur, a.min_dur, a.n):
            print(f"{r['id'][:8]}  {r['license']:<4} {(r.get('duration') or 0) / 1000:5.1f}s  {r.get('provider', ''):<10} "
                  f"{(r.get('title') or '')[:40]:<40}  {r.get('creator', '')}")
    elif a.cmd == "get":
        get(a.query, a.type, a.lib, a.n, a.max_dur, a.min_dur, a.licenses.split(","), a.dry_run)
    elif a.cmd == "fill":
        plan = json.load(open(a.plan, encoding="utf-8")) if a.plan else DEFAULT_PLAN
        for item in plan:
            lib = os.path.join(a.root, "openverse-extra" if item.get("lib") == "extra" else "openverse")
            for q in item["queries"]:
                get(q, item["type"], lib, item.get("n", 4), item.get("max_dur", 30.0 if item["type"] == "ambience" else 6.0),
                    item.get("min_dur", 0.1), item.get("licenses", "cc0,pdm,by").split(","), a.dry_run)
    elif a.cmd == "catalog":
        catalog(a.lib, a.own)
    elif a.cmd == "credits":
        credits(a.resolved, a.lib, a.out)


if __name__ == "__main__":
    main()
