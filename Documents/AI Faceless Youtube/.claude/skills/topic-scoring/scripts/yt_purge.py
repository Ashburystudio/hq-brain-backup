#!/usr/bin/env python3
"""Enforce YouTube's 30-day rule on stored API data (YouTube API Services Developer Policies:
statistics and other non-authorized data may not be kept more than 30 days without refresh or deletion).

Finds API data by its markers and removes what is older than --days:
  JSON  any object with "source": "youtube-api" and "retrieved": "YYYY-MM-DD"  -> the object is dropped
        (in candidates.json, an outlier list keeps its other entries)
  Text  a section between <!-- yt-api retrieved: YYYY-MM-DD --> and <!-- /yt-api -->
        -> replaced by one line saying it was removed and how to refresh it

Usage: yt_purge.py ROOT [ROOT...] [--days 30] [--apply]
Without --apply it only reports (exit 1 if anything is expired). Run weekly (Scout), and before each
upload; --apply is safe: it only touches marked API data. Also flags YouTube numbers written without
markers in topic and research files (exit 1) so they can be marked or removed.
"""
import argparse, datetime, json, os, re, sys

SECTION = re.compile(r"<!--\s*yt-api retrieved:\s*(\d{4}-\d{2}-\d{2})\s*-->(.*?)<!--\s*/yt-api\s*-->", re.S)
UNMARKED = re.compile(r"\b\d[\d,.]*\s*(views|subscribers)\b|\bchannel[_ ]median\b", re.I)


def expired(date, today, days):
    try:
        return (today - datetime.date.fromisoformat(date)).days > days
    except ValueError:
        return True  # unreadable date counts as expired


def prune(obj, today, days, hits):
    if isinstance(obj, list):
        keep = []
        for x in obj:
            if isinstance(x, dict) and x.get("source") == "youtube-api" and expired(str(x.get("retrieved", "")), today, days):
                hits.append(x.get("retrieved", "?"))
                continue
            keep.append(prune(x, today, days, hits))
        return keep
    if isinstance(obj, dict):
        return {k: prune(v, today, days, hits) for k, v in obj.items()}
    return obj


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("roots", nargs="+")
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--today", help="YYYY-MM-DD (testing)")
    a = ap.parse_args()
    today = datetime.date.fromisoformat(a.today) if a.today else datetime.date.today()
    found, unmarked = 0, []
    for root in a.roots:
        files = [root] if os.path.isfile(root) else [os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs]
        for path in files:
            if path.endswith(".json"):
                try:
                    data = json.load(open(path, encoding="utf-8"))
                except (ValueError, OSError):
                    continue
                hits = []
                new = prune(data, today, a.days, hits)
                if hits:
                    found += len(hits)
                    print(f"{'PURGED' if a.apply else 'EXPIRED'} {len(hits)} API record(s) in {path} (retrieved {min(hits)})")
                    if a.apply:
                        json.dump(new, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            elif path.endswith((".md", ".txt", ".csv")):
                try:
                    text = open(path, encoding="utf-8").read()
                except (UnicodeDecodeError, OSError):
                    continue
                n = [0]

                def repl(m):
                    if not expired(m.group(1), today, a.days):
                        return m.group(0)
                    n[0] += 1
                    return (f"<!-- yt-api removed {today.isoformat()} -->(YouTube API data from {m.group(1)} removed after "
                            f"{a.days} days; re-run topic-scoring/scripts/yt_outliers.py to refresh)<!-- /yt-api -->")
                new = SECTION.sub(repl, text)
                if n[0]:
                    found += n[0]
                    print(f"{'PURGED' if a.apply else 'EXPIRED'} {n[0]} marked section(s) in {path}")
                    if a.apply:
                        open(path, "w", encoding="utf-8").write(new)
                outside = SECTION.sub("", text)
                if path.endswith(".md") and UNMARKED.search(outside):
                    unmarked.append(path)
    for p in unmarked:
        print(f"UNMARKED YouTube numbers in {p}: wrap them in <!-- yt-api retrieved: DATE --> ... <!-- /yt-api --> or remove them")
    print(f"{found} expired item(s){' removed' if a.apply else ''}; {len(unmarked)} file(s) with unmarked numbers")
    if (found and not a.apply) or unmarked:
        sys.exit(1)


if __name__ == "__main__":
    main()
