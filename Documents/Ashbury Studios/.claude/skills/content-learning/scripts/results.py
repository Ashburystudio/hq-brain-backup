#!/usr/bin/env python3
"""Numbers for the Content Analyst: check the results files, report how posts did against each account's own usual,
and print rows for Business's analytics/content.csv.

Usage (from the team folder):
  python .claude/skills/content-learning/scripts/results.py check
  python .claude/skills/content-learning/scripts/results.py report [--since 2026-11-01]
  python .claude/skills/content-learning/scripts/results.py content-rows [--since 2026-11-01]
  (add --root <folder> or --today YYYY-MM-DD, for testing)

Reads results/posts.csv and results/metrics.csv. Writes nothing. Standard library only.
Each post is compared at its first snapshot taken 7 to 14 days after posting, so ages line up (platform numbers only grow,
so a number first taken later is not comparable). Index = that number divided by the median of the account's previous
scored posts (up to 10, at least 3). 1.0 is the account's usual. Posts whose numbers came late are shown but not scored.
Labels: n under 5 = anecdote, 5-29 = early signal, 30+ = pattern.
"""
import argparse
import csv
import datetime as dt
import statistics
import sys
from pathlib import Path

POST_COLS = ["id", "film", "series", "episode", "account", "platform", "format", "date_posted", "url", "length_s",
             "structure", "hook", "look", "explore", "model", "credits", "robert_min", "qa", "notes"]
METRIC_COLS = ["post_id", "date_checked", "views", "reach", "likes", "comments", "saves", "shares", "profile_visits",
               "follows", "link_clicks", "inquiries", "avg_watch_s", "followers"]
NUMERIC = ["views", "reach", "likes", "comments", "saves", "shares", "profile_visits", "follows", "link_clicks",
           "inquiries", "avg_watch_s", "followers"]
PRIMARY = {"ashbury": ["saves"], "personal": ["saves", "shares"]}  # content plan: saves; saves + shares
DEFAULT_PRIMARY = ["saves", "shares"]
MATURE_DAYS, MATURE_MAX, BASE_N, BASE_MIN = 7, 14, 10, 3
WIN, MISS = 2.0, 0.5
TAGS = ["format", "structure", "hook", "look", "explore", "model"]
CONTENT_COLS = ["date", "account", "platform", "post_slug", "type", "views", "saves", "shares", "comments",
                "profile_visits", "link_clicks", "inquiries", "followers_after"]


def read(path, cols):
    if not path.is_file():
        return [], [f"{path.name}: file not found"]
    with path.open(encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        errs = []
        if rd.fieldnames is None or [c.strip() for c in rd.fieldnames] != cols:
            errs.append(f"{path.name}: header must be exactly: {','.join(cols)}")
        return [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in rd], errs


def day(s):
    return dt.date.fromisoformat(s)


def num(s):
    return float(s) if s not in ("", None) else None


def load(root):
    posts, e1 = read(root / "results" / "posts.csv", POST_COLS)
    mets, e2 = read(root / "results" / "metrics.csv", METRIC_COLS)
    return posts, mets, e1 + e2


def check(posts, mets):
    errs, ids = [], set()
    for i, p in enumerate(posts, 2):
        if not p["id"]:
            errs.append(f"posts.csv line {i}: empty id")
        elif p["id"] in ids:
            errs.append(f"posts.csv line {i}: duplicate id {p['id']}")
        ids.add(p["id"])
        if not p["account"]:
            errs.append(f"posts.csv line {i} ({p['id']}): account is empty")
        try:
            day(p["date_posted"])
        except ValueError:
            errs.append(f"posts.csv line {i} ({p['id']}): date_posted must be YYYY-MM-DD")
        if p["explore"] not in ("yes", "no"):
            errs.append(f"posts.csv line {i} ({p['id']}): explore must be yes or no")
    for i, m in enumerate(mets, 2):
        if m["post_id"] not in ids:
            errs.append(f"metrics.csv line {i}: post_id {m['post_id']} is not in posts.csv")
        try:
            day(m["date_checked"])
        except ValueError:
            errs.append(f"metrics.csv line {i}: date_checked must be YYYY-MM-DD")
        for c in NUMERIC:
            try:
                num(m[c])
            except ValueError:
                errs.append(f"metrics.csv line {i}: {c} is not a number: {m[c]!r}")
    return errs


def latest(posts, mets):
    """One row per post: the post, the snapshot used for comparing (the first one 7-14 days after posting, else None),
    the newest snapshot, the age in days at the comparing snapshot, and late = its first numbers came after day 14."""
    snaps = {}
    for m in mets:
        snaps.setdefault(m["post_id"], []).append(m)
    out = []
    for p in sorted(posts, key=lambda r: (r["date_posted"], r["id"])):
        ms = sorted(snaps.get(p["id"], []), key=lambda m: m["date_checked"])
        age_of = lambda m: (day(m["date_checked"]) - day(p["date_posted"])).days
        mature = [m for m in ms if MATURE_DAYS <= age_of(m) <= MATURE_MAX]
        m = mature[0] if mature else None
        out.append({"p": p, "m": m, "last": ms[-1] if ms else None, "age": age_of(m) if m else None,
                    "late": m is None and bool(ms) and age_of(ms[0]) > MATURE_MAX})
    return out


def primary(row):
    m = row["m"]
    if not m:
        return None
    cols = PRIMARY.get(row["p"]["account"].lower(), DEFAULT_PRIMARY)
    vals = [num(m[c]) for c in cols]
    return None if any(v is None for v in vals) else sum(vals)


def add_index(rows):
    by_acct = {}
    for r in rows:
        r["main"] = primary(r)
        r["mature"] = r["m"] is not None and r["main"] is not None
        r["index"] = None
        hist = by_acct.setdefault(r["p"]["account"].lower(), [])
        if r["mature"]:
            base = [h["main"] for h in hist[-BASE_N:]]
            if len(base) >= BASE_MIN and statistics.median(base) > 0:
                r["index"] = r["main"] / statistics.median(base)
            hist.append(r)
    return rows


def label(n):
    return "anecdote" if n < 5 else ("early signal" if n < 30 else "pattern")


def report(rows, since, today):
    rows = [r for r in rows if not since or r["p"]["date_posted"] >= since]
    print("# Results report\n")
    print(f"{len(rows)} posts; {sum(1 for r in rows if r['mature'])} with numbers taken at day {MATURE_DAYS}-{MATURE_MAX}; "
          f"{sum(1 for r in rows if r['index'] is not None)} have a baseline to compare with; "
          f"{sum(1 for r in rows if r['late'])} late (shown, not scored).\n")
    print("| Post | Date | Account | Format | Explore | Age (d) | Main number | Index | Flag |")
    print("|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        p, ix = r["p"], r["index"]
        flag = "late" if r["late"] else ("" if ix is None else ("WIN" if ix >= WIN else ("MISS" if ix <= MISS else "")))
        main = "-" if r["main"] is None else f"{r['main']:g}"
        age = "-" if r["age"] is None else r["age"]
        print(f"| {p['id']} | {p['date_posted']} | {p['account']} | {p['format']} | {p['explore']} | {age} | {main} | "
              f"{'-' if ix is None else f'{ix:.2f}'} | {flag} |")
    scored = [r for r in rows if r["index"] is not None]
    if scored:
        print("\n## Against each account's usual (index 1.0 = usual)")
        for tag in TAGS:
            groups = {}
            for r in scored:
                groups.setdefault(r["p"][tag] or "(blank)", []).append(r["index"])
            if len(groups) < 2:
                continue
            print(f"\n**{tag}**\n\n| Value | Posts | Median index | Read as |\n|---|---|---|---|")
            for k, v in sorted(groups.items(), key=lambda kv: -statistics.median(kv[1])):
                print(f"| {k} | {len(v)} | {statistics.median(v):.2f} | {label(len(v))} |")
        ranked = sorted(scored, key=lambda r: r["index"])
        print("\n## Look at these first")
        for title, sel in (("Highest", ranked[::-1][:3]), ("Lowest", ranked[:3])):
            print(f"\n{title}: " + ", ".join(f"{r['p']['id']} ({r['index']:.2f})" for r in sel))
    need, unscored = [], []
    for r in rows:
        age_now = (today - day(r["p"]["date_posted"])).days
        if r["mature"] or age_now < 2:
            continue
        if age_now <= MATURE_MAX and not r["late"]:
            if r["last"] is None or age_now >= MATURE_DAYS:
                need.append(r["p"]["id"])      # a day 7-14 number can still be taken
        elif age_now > MATURE_MAX:
            unscored.append(r["p"]["id"])      # the day 7-14 number was never taken; it cannot be recovered
    print("\n## Needs numbers (take them now: only numbers from day 7-14 count)\n" + (", ".join(need) if need else "none"))
    print("\n## Not scored (no number from day 7-14; can't be recovered)\n" + (", ".join(unscored) if unscored else "none"))
    print("\nA difference is not a cause. Under 30 posts in a group is an early signal at best; say the sample size.")


def content_rows(rows, since):
    w = csv.writer(sys.stdout, lineterminator="\n")
    for r in rows:
        p, m = r["p"], r["last"]
        if not m or (since and p["date_posted"] < since):
            continue
        w.writerow([p["date_posted"], p["account"], p["platform"], p["film"] or p["id"], p["format"], m["views"],
                    m["saves"], m["shares"], m["comments"], m["profile_visits"], m["link_clicks"], m["inquiries"],
                    m["followers"]])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["check", "report", "content-rows"])
    ap.add_argument("--since", default="")
    ap.add_argument("--root", default="")
    ap.add_argument("--today", default="")
    a = ap.parse_args()
    root = Path(a.root) if a.root else Path(__file__).resolve().parents[4]
    posts, mets, errs = load(root)
    if not errs:
        errs = check(posts, mets)
    if a.cmd == "check":
        for e in errs:
            print("FAIL", e)
        print(f"results check: {'FAIL' if errs else 'OK'} ({len(posts)} posts, {len(mets)} metric rows)")
        return 1 if errs else 0
    if errs:
        for e in errs:
            print("FAIL", e)
        return 1
    rows = add_index(latest(posts, mets))
    today = day(a.today) if a.today else dt.date.today()
    report(rows, a.since, today) if a.cmd == "report" else content_rows(rows, a.since)
    return 0


if __name__ == "__main__":
    sys.exit(main())
