#!/usr/bin/env python3
"""Enforce YouTube's 30-day rule on stored API data (YouTube API Services Developer Policies).

Finds API data by its markers and removes records/sections older than --days (default 30):
  JSON  any object with "source": "youtube-api" and "retrieved": "YYYY-MM-DD" -> dropped
  Text  a section between <!-- yt-api retrieved: YYYY-MM-DD --> and <!-- /yt-api -->
        -> replaced by a short removal note

Usage:
  python ops/yt_purge.py ROOT [ROOT...] [--days 30] [--apply]
  python ops/yt_purge.py --self-test
Without --apply it only reports (exit 1 if anything is expired). Stdlib only.
"""
import argparse
import datetime
import json
import os
import re
import sys
import tempfile
from pathlib import Path

SECTION = re.compile(r"<!--\s*yt-api retrieved:\s*(\d{4}-\d{2}-\d{2})\s*-->(.*?)<!--\s*/yt-api\s*-->", re.S)


def expired(date_str, today, days):
    try:
        return (today - datetime.date.fromisoformat(date_str)).days > days
    except ValueError:
        return True


def prune_json(obj, today, days, hits):
    if isinstance(obj, list):
        keep = []
        for x in obj:
            if isinstance(x, dict) and x.get("source") == "youtube-api" and expired(str(x.get("retrieved", "")), today, days):
                hits.append(str(x.get("retrieved", "?")))
                continue
            keep.append(prune_json(x, today, days, hits))
        return keep
    if isinstance(obj, dict):
        return {k: prune_json(v, today, days, hits) for k, v in obj.items()}
    return obj


def purge_roots(roots, today, days=30, apply=False):
    found = 0
    messages = []
    for root in roots:
        if not os.path.exists(root):
            continue
        files = [root] if os.path.isfile(root) else [os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs]
        for path in sorted(files):
            if path.endswith(".json"):
                try:
                    data = json.loads(Path(path).read_text(encoding="utf-8"))
                except (ValueError, OSError):
                    continue
                hits = []
                new = prune_json(data, today, days, hits)
                if hits:
                    found += len(hits)
                    messages.append(f"{'PURGED' if apply else 'EXPIRED'} {len(hits)} API record(s) in {path} (oldest {min(hits)})")
                    if apply:
                        Path(path).write_text(json.dumps(new, ensure_ascii=False, indent=2), encoding="utf-8")
            elif path.endswith((".md", ".txt", ".csv")):
                try:
                    text = Path(path).read_text(encoding="utf-8")
                except (UnicodeDecodeError, OSError):
                    continue
                n = [0]

                def repl(m):
                    if not expired(m.group(1), today, days):
                        return m.group(0)
                    n[0] += 1
                    return (
                        f"<!-- yt-api removed {today.isoformat()} -->"
                        f"(YouTube API data from {m.group(1)} removed after {days} days; re-run ops/yt_outliers.py to refresh)"
                        f"<!-- /yt-api -->"
                    )

                new = SECTION.sub(repl, text)
                if n[0]:
                    found += n[0]
                    messages.append(f"{'PURGED' if apply else 'EXPIRED'} {n[0]} marked section(s) in {path}")
                    if apply:
                        Path(path).write_text(new, encoding="utf-8")
    return found, messages


def self_test():
    today = datetime.date(2026, 12, 9)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_p = Path(tmp)
        md = tmp_p / "hunt.md"
        md.write_text(
            "Keep header\n"
            "<!-- yt-api retrieved: 2026-10-01 -->\n| old |\n<!-- /yt-api -->\n"
            "<!-- yt-api retrieved: 2026-12-01 -->\n| fresh |\n<!-- /yt-api -->\n",
            encoding="utf-8"
        )
        js = tmp_p / "cache.json"
        js.write_text(json.dumps([
            {"source": "youtube-api", "retrieved": "2026-10-01", "video_id": "old"},
            {"source": "youtube-api", "retrieved": "2026-12-01", "video_id": "fresh"},
        ]), encoding="utf-8")

        found_dry, _ = purge_roots([str(tmp_p)], today=today, days=30, apply=False)
        assert found_dry == 2, f"expected 2 expired items in dry run, got {found_dry}"

        found_apply, _ = purge_roots([str(tmp_p)], today=today, days=30, apply=True)
        assert found_apply == 2, f"expected 2 purged items, got {found_apply}"

        md_after = md.read_text(encoding="utf-8")
        assert "| old |" not in md_after and "| fresh |" in md_after
        js_after = json.loads(js.read_text(encoding="utf-8"))
        assert len(js_after) == 1 and js_after[0]["video_id"] == "fresh"
        print("yt_purge self-test: OK (purged expired md + json, preserved fresh items)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("roots", nargs="*")
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--today", help="YYYY-MM-DD (testing)")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        self_test()
        return
    if not a.roots:
        ap.error("pass one or more root paths or --self-test")
    today = datetime.date.fromisoformat(a.today) if a.today else datetime.date.today()
    found, messages = purge_roots(a.roots, today=today, days=a.days, apply=a.apply)
    for m in messages:
        print(m)
    print(f"{found} expired item(s){' removed' if a.apply else ''}")
    if found and not a.apply:
        sys.exit(1)


if __name__ == "__main__":
    main()
