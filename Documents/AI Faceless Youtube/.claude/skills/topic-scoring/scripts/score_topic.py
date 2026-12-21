#!/usr/bin/env python3
"""Score topic candidates on the 100-point card and print a ranked backlog (Markdown).

Usage: score_topic.py candidates.json [--last-structure heist] [--covered-file topics/covered.txt] [--top 10]
Stdlib only. Criteria and caps match topic-scoring/SKILL.md.
"""
import argparse, datetime, json, statistics, sys

CAPS = {"unanswered_questions": 10, "search_interest": 10, "timeliness": 5,
        "structure_fit": 6, "story_material": 10, "power_map": 8, "visual": 6, "lesson": 5, "recognisability": 5,
        "packaging_promise": 10, "gap": 10}
# Caps before story_material was added (2026-11-24). Cards without story_material are rescaled from these.
OLD_CAPS = {"structure_fit": 8, "visual": 8, "lesson": 8, "recognisability": 8}
DEMAND = ["unanswered_questions", "search_interest", "timeliness"]
FIT = ["structure_fit", "story_material", "power_map", "visual", "lesson", "recognisability"]
ANGLE = ["packaging_promise", "gap"]


def fresh(outliers, days=30):
    """YouTube API rows older than 30 days may not be used (or kept): drop them and say so."""
    keep, stale = [], 0
    today = datetime.date.today()
    for o in outliers or []:
        r = o.get("retrieved")
        if o.get("source") == "youtube-api" and r:
            try:
                if (today - datetime.date.fromisoformat(r)).days > days:
                    stale += 1
                    continue
            except ValueError:
                stale += 1
                continue
        keep.append(o)
    return keep, stale


def outlier_points(outliers):
    ratios = []
    for o in outliers or []:
        v, m = o.get("views"), o.get("channel_median")
        if v and m:
            ratios.append(v / m)
    if not ratios:
        return 0, None, 0
    best = max(ratios)
    strong = sum(r >= 3 for r in ratios)
    if best >= 10 and strong >= 2:
        pts = 15
    elif best >= 10:
        pts = 12
    elif best >= 5:
        pts = 9
    elif best >= 3:
        pts = 6
    else:
        pts = 2
    return pts, best, strong


def score(c, last_structure, covered):
    problems, flags = [], []
    if not c.get("filter_pass"):
        problems.append("fails safe-story filter")
    if c.get("banned_topic"):
        problems.append("banned topic")
    if c.get("slug") in covered:
        problems.append("already covered by channel")
    s = dict(c.get("scores", {}))
    if "story_material" not in s:          # scored on the old card: rescale and flag
        for k, old in OLD_CAPS.items():
            if k in s:
                s[k] = round(s[k] * CAPS[k] / old)
        flags.append("no story_material score (old card, rescaled)")
    for k, cap in CAPS.items():
        v = s.get(k, 0)
        if not isinstance(v, (int, float)) or v < 0 or v > cap:
            sys.exit(f"error: {c.get('slug')}: {k}={v} must be 0..{cap}")
    outs, stale = fresh(c.get("outliers"))
    if stale:
        flags.append(f"{stale} outlier row(s) older than 30 days ignored: re-run yt_outliers.py")
    c = dict(c, outliers=outs)
    op, best, n3 = outlier_points(outs)
    demand = op + sum(s.get(k, 0) for k in DEMAND)
    fit = sum(s.get(k, 0) for k in FIT)
    angle = sum(s.get(k, 0) for k in ANGLE)
    if last_structure and c.get("structure") == last_structure:
        flags.append(f"same structure as last episode ({last_structure}) — can't be next")
    if best is None:
        flags.append("no outlier data")
    return {"slug": c.get("slug"), "title": c.get("title", ""), "structure": c.get("structure"),
            "type": c.get("type"), "total": demand + fit + angle, "demand": demand, "fit": fit,
            "angle": angle, "best_ratio": best, "outliers_3x": n3, "problems": problems,
            "flags": flags, "story": c.get("story", ""), "angle_text": c.get("angle", ""),
            "outliers": c.get("outliers", [])}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("candidates")
    ap.add_argument("--last-structure")
    ap.add_argument("--covered-file")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    with open(a.candidates, encoding="utf-8") as f:
        cands = json.load(f)
    covered = set()
    if a.covered_file:
        try:
            with open(a.covered_file, encoding="utf-8") as f:
                covered = {l.strip() for l in f if l.strip()}
        except FileNotFoundError:
            pass
    rows = [score(c, a.last_structure, covered) for c in cands]
    ok = sorted([r for r in rows if not r["problems"]], key=lambda r: -r["total"])
    dropped = [r for r in rows if r["problems"]]
    if a.json:
        print(json.dumps({"ranked": ok[:a.top], "dropped": dropped}, indent=2))
        return
    print("# Topic backlog\n")
    print("| # | Topic | Score | Demand | Fit | Angle | Structure | Best outlier | Flags |")
    print("|---|---|---|---|---|---|---|---|---|")
    for i, r in enumerate(ok[:a.top], 1):
        br = f"{r['best_ratio']:.1f}× ({r['outliers_3x']} ≥3×)" if r["best_ratio"] else "—"
        d0 = sorted(o["retrieved"] for o in r["outliers"] if o.get("source") == "youtube-api" and o.get("retrieved"))
        if r["best_ratio"] and d0:
            br = f"<!-- yt-api retrieved: {d0[0]} -->{br}<!-- /yt-api -->"
        print(f"| {i} | {r['title'] or r['slug']} | **{r['total']}** | {r['demand']} | {r['fit']} | {r['angle']} | {r['structure']} | {br} | {'; '.join(r['flags']) or '—'} |")
    print()
    for i, r in enumerate(ok[:a.top], 1):
        api = [o for o in r["outliers"] if o.get("views") and o.get("channel_median")]
        ev = ", ".join(f"{o.get('title')} — {o.get('channel')} — {o.get('views'):,}/{o.get('channel_median'):,} = {o['views']/o['channel_median']:.1f}×"
                       for o in api) or "none"
        dates = sorted(o["retrieved"] for o in api if o.get("source") == "youtube-api" and o.get("retrieved"))
        if dates:  # mark API-derived evidence so yt_purge.py removes it after 30 days
            ev = f"<!-- yt-api retrieved: {dates[0]} -->{ev}<!-- /yt-api -->"
        print(f"**{i}. {r['slug']}** — {r['story']}\n- Outlier evidence: {ev}\n- Angle: {r['angle_text']}\n")
    if len(ok) < a.top:
        print(f"> Only {len(ok)} topics passed the gates (target {a.top}).\n")
    if dropped:
        print("Dropped by gates: " + "; ".join(f"{r['slug']} — {', '.join(r['problems'])}" for r in dropped))


if __name__ == "__main__":
    main()
