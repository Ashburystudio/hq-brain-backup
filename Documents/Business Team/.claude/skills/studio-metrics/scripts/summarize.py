#!/usr/bin/env python3
"""Summarize Ashbury's numbers from the CSV files.

Usage (from the project folder):
  python .claude/skills/studio-metrics/scripts/summarize.py [--since YYYY-MM-DD] [--root PATH]

Reads analytics/film-costs.csv, pipeline/crm.csv, analytics/content.csv (any may be missing or empty).
Prints a plain-text summary. Writes nothing. Standard library only.
"""
import argparse
import csv
from collections import defaultdict
from pathlib import Path


def rows(path):
    if not path.is_file():
        return []
    with path.open(encoding="utf-8-sig", newline="") as f:
        return [r for r in csv.DictReader(f) if any((v or "").strip() for v in r.values())]


def num(v):
    try:
        return float(str(v).replace(",", "").strip())
    except (TypeError, ValueError):
        return 0.0


def films(root, since):
    data = [r for r in rows(root / "analytics/film-costs.csv") if not since or (r.get("g3_date") or "") >= since]
    print("FILMS")
    if not data:
        print("  no finished films logged yet")
        return
    for r in data:
        cr = sum(num(r.get(k)) for k in ("image_credits", "video_credits", "sound_credits"))
        secs = num(r.get("finished_seconds"))
        per = f"{cr / secs:.1f} credits/s" if secs else "n/a"
        print(f"  {r.get('film')}: {cr:.0f} credits, ${num(r.get('other_cost_usd')):.2f} other, "
              f"{num(r.get('robert_hours')):.1f} h Robert, {secs:.0f} s finished -> {per}")
    last = data[-3:]
    tot_cr = sum(sum(num(r.get(k)) for k in ("image_credits", "video_credits", "sound_credits")) for r in last)
    tot_s = sum(num(r.get("finished_seconds")) for r in last)
    if tot_s:
        print(f"  average over last {len(last)} film(s): {tot_cr / tot_s:.1f} credits per finished second"
              + ("" if len(last) >= 3 else "  (fewer than 3 films: early signal)"))


def outreach(root, since):
    data = [r for r in rows(root / "pipeline/crm.csv")
            if (r.get("first_sent") or "").strip() and (not since or r["first_sent"] >= since)]
    print("OUTREACH")
    if not data:
        print("  no messages sent yet")
        return
    replied_states = {"replied", "call-booked", "proposal", "won", "lost", "client"}
    by = defaultdict(lambda: [0, 0, 0])
    for r in data:
        v = (r.get("headline") or "?").strip() or "?"
        by[v][0] += 1
        st = (r.get("status") or "").strip()
        by[v][1] += st in replied_states or bool((r.get("reply") or "").strip())
        by[v][2] += st in {"call-booked", "proposal", "won", "client"}
    total = sum(b[0] for b in by.values())
    for v in sorted(by):
        s, rep, calls = by[v]
        print(f"  headline {v}: {rep}/{s} replied ({rep / s:.0%}), {calls} calls or better")
    if total < 40:
        print(f"  {total} sent in total: too few to compare headlines (target 40 before reading it)")


def content(root, since):
    data = [r for r in rows(root / "analytics/content.csv") if not since or (r.get("date") or "") >= since]
    print("CONTENT")
    if not data:
        print("  no posts logged yet")
        return
    agg = defaultdict(lambda: defaultdict(float))
    for r in data:
        a = agg[(r.get("account") or "?").strip()]
        a["posts"] += 1
        for k in ("views", "saves", "shares", "profile_visits", "link_clicks", "inquiries"):
            a[k] += num(r.get(k))
    for acct, a in sorted(agg.items()):
        p = a["posts"]
        print(f"  {acct}: {p:.0f} posts, {a['views'] / p:.0f} avg views, "
              f"{(a['saves'] + a['shares']) / p:.1f} avg saves+shares, {a['profile_visits']:.0f} profile visits, "
              f"{a['link_clicks']:.0f} link clicks, {a['inquiries']:.0f} inquiries")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--since", default="")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[4]))
    a = ap.parse_args()
    root = Path(a.root)
    films(root, a.since)
    outreach(root, a.since)
    content(root, a.since)


if __name__ == "__main__":
    main()
