#!/usr/bin/env python3
"""Find YouTube outlier videos (Long-form or Shorts) via YouTube Data API v3.

For each search result: views, its channel's median views over recent uploads of the SAME format
(so Shorts never skew Long-form medians and vice versa), and outlier ratio = views / median.

Reads API key from YT_API_KEY env var or %USERPROFILE%\\.youtube\\api_key.txt (never prints key).
Every row carries "source": "youtube-api" and "retrieved" (today), and markdown output is wrapped
in <!-- yt-api retrieved: DATE --> markers for ops/yt_purge.py (30-day compliance).

Usage:
  python ops/yt_outliers.py "query" [--mode long|shorts|all] [--max 20] [--recent 30] [--min-ratio 3] [--json] [--cache hunts/yt-cache.json]
  python ops/yt_outliers.py --self-test
Stdlib only.
"""
import argparse
import datetime
import json
import os
import re
import statistics
import sys
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://www.googleapis.com/youtube/v3/"


def load_api_key():
    key = (os.environ.get("YT_API_KEY") or "").strip()
    if key:
        return key
    key_file = Path.home() / ".youtube" / "api_key.txt"
    if key_file.is_file():
        return key_file.read_text(encoding="utf-8").strip()
    return ""


class Client:
    def __init__(self, key=None, fixture=None):
        self.key, self.fixture = key, fixture

    def get(self, endpoint, **params):
        if self.fixture is not None:
            k = endpoint + "?" + "&".join(f"{p}={params[p]}" for p in sorted(params))
            for pattern, resp in self.fixture.items():
                if re.fullmatch(pattern, k):
                    return resp
            raise KeyError(f"fixture has no response for {k}")
        params["key"] = self.key
        url = API + endpoint + "?" + urllib.parse.urlencode(params)
        with urllib.request.urlopen(url, timeout=30) as r:
            return json.load(r)


def iso_seconds(d):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    if not m:
        return 0
    dd, h, mi, s = (int(x or 0) for x in m.groups())
    return dd * 86400 + h * 3600 + mi * 60 + s


def fmt_duration(secs):
    if secs >= 3600:
        return f"{secs // 3600}:{(secs % 3600) // 60:02d}:{secs % 60:02d}"
    return f"{secs // 60}:{secs % 60:02d}"


def matches_mode(secs, mode):
    if mode == "long":
        return secs > 180
    if mode == "shorts":
        return 0 < secs <= 65
    return secs > 0


def video_stats(c, ids):
    out = {}
    for i in range(0, len(ids), 50):
        r = c.get("videos", part="statistics,contentDetails,snippet", id=",".join(ids[i:i + 50]))
        for it in r.get("items", []):
            secs = iso_seconds(it["contentDetails"].get("duration"))
            out[it["id"]] = {
                "views": int(it["statistics"].get("viewCount", 0)),
                "secs": secs,
                "format": "Short" if secs <= 65 else "Long",
                "title": it["snippet"]["title"].replace("|", "/"),
                "published": it["snippet"]["publishedAt"][:10],
                "channel": it["snippet"]["channelTitle"].replace("|", "/"),
                "channelId": it["snippet"]["channelId"],
                "url": f"https://www.youtube.com/watch?v={it['id']}",
            }
    return out


def channel_median(c, channel_id, recent, mode, today_date=None):
    ch = c.get("channels", part="contentDetails", id=channel_id)
    items = ch.get("items", [])
    if not items:
        return None, 0
    uploads = items[0]["contentDetails"]["relatedPlaylists"]["uploads"]
    pl = c.get("playlistItems", part="contentDetails", playlistId=uploads, maxResults=50)
    ids = [it["contentDetails"]["videoId"] for it in pl.get("items", [])]
    stats = video_stats(c, ids)
    ref = today_date or datetime.date.today()
    cutoff = (ref - datetime.timedelta(days=7)).isoformat()
    views = [
        v["views"] for v in stats.values()
        if matches_mode(v["secs"], mode) and v["published"] <= cutoff
    ][:recent]
    if len(views) < 5:
        return None, len(views)
    return statistics.median(views), len(views)


def run_search(c, query, mode="long", max_results=25, recent=30, min_ratio=0.0, today_date=None):
    ref = today_date or datetime.date.today()
    today = ref.isoformat()
    search_params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": min(max_results, 50),
        "order": "relevance",
    }
    if mode == "shorts":
        search_params["videoDuration"] = "short"
    elif mode == "long":
        search_params["videoDuration"] = "medium"
    s = c.get("search", **search_params)
    ids = [it["id"]["videoId"] for it in s.get("items", [])]
    vids = video_stats(c, ids)
    medians, rows = {}, []
    for vid, v in vids.items():
        if not matches_mode(v["secs"], mode):
            continue
        cache_key = (v["channelId"], mode)
        if cache_key not in medians:
            medians[cache_key] = channel_median(c, v["channelId"], recent, mode, today_date=ref)
        med, n = medians[cache_key]
        ratio = v["views"] / med if med else None
        if min_ratio and (ratio is None or ratio < min_ratio):
            continue
        rows.append({
            "video_id": vid,
            "title": v["title"],
            "channel": v["channel"],
            "url": v["url"],
            "format": v["format"],
            "length": fmt_duration(v["secs"]),
            "published": v["published"],
            "views": v["views"],
            "channel_median": med,
            "median_n": n,
            "ratio": round(ratio, 2) if ratio is not None else None,
            "label": "breakout" if ratio and ratio >= 10 else "outlier" if ratio and ratio >= 3 else "",
            "mode": mode,
            "query": query,
            "source": "youtube-api",
            "retrieved": today,
        })
    rows.sort(key=lambda r: (-(r["ratio"] or 0), -r["views"]))
    return rows


def format_markdown(rows, today):
    lines = [
        f"<!-- yt-api retrieved: {today} -->",
        "| Ratio | Views | Channel Median (n) | Format | Length | Title | Channel | URL | Published |",
        "|---:|---:|---:|---|---|---|---:|---|---|",
    ]
    for r in rows:
        ratio = f"{r['ratio']}x {r['label']}".strip() if r["ratio"] is not None else "n/a (too few uploads)"
        med = f"{int(r['channel_median']):,} ({r['median_n']})" if r["channel_median"] else "—"
        lines.append(
            f"| {ratio} | {r['views']:,} | {med} | {r['format']} | {r['length']} | "
            f"{r['title']} | {r['channel']} | {r['url']} | {r['published']} |"
        )
    lines.append("<!-- /yt-api -->")
    return "\n".join(lines)


def self_test():
    today = datetime.date(2026, 12, 9)
    fixture = {
        r"search\?.*": {
            "items": [
                {"id": {"videoId": "vid_hit"}},
                {"id": {"videoId": "vid_short"}},
            ]
        },
        r"videos\?.*id=vid_hit.*": {
            "items": [
                {
                    "id": "vid_hit",
                    "statistics": {"viewCount": "500000"},
                    "contentDetails": {"duration": "PT10M15S"},
                    "snippet": {
                        "title": "How X Built a Silent Empire",
                        "publishedAt": "2026-11-20T12:00:00Z",
                        "channelTitle": "TestChannel",
                        "channelId": "ch_1",
                    },
                },
                {
                    "id": "vid_short",
                    "statistics": {"viewCount": "900000"},
                    "contentDetails": {"duration": "PT45S"},
                    "snippet": {
                        "title": "Short Clip That Should Be Excluded In Long Mode",
                        "publishedAt": "2026-11-20T12:00:00Z",
                        "channelTitle": "TestChannel",
                        "channelId": "ch_1",
                    },
                },
            ]
        },
        r"channels\?.*id=ch_1.*": {
            "items": [{"contentDetails": {"relatedPlaylists": {"uploads": "pl_1"}}}]
        },
        r"playlistItems\?.*playlistId=pl_1.*": {
            "items": [{"contentDetails": {"videoId": f"hist_{i}"}} for i in range(1, 7)]
        },
        r"videos\?.*id=hist_1.*": {
            "items": [
                {
                    "id": f"hist_{i}",
                    "statistics": {"viewCount": str(v)},
                    "contentDetails": {"duration": dur},
                    "snippet": {
                        "title": f"Hist {i}",
                        "publishedAt": "2026-10-01T00:00:00Z",
                        "channelTitle": "TestChannel",
                        "channelId": "ch_1",
                    },
                }
                for i, (v, dur) in enumerate([
                    (20000, "PT8M0S"),
                    (25000, "PT9M0S"),
                    (25000, "PT11M0S"),
                    (30000, "PT12M0S"),
                    (30000, "PT15M0S"),
                    (1000, "PT35S"),  # Short upload: must be ignored in long-mode median
                ], 1)
            ]
        },
    }
    c = Client(fixture=fixture)
    rows = run_search(c, "test query", mode="long", min_ratio=3.0, today_date=today)
    assert len(rows) == 1, f"expected 1 long outlier, got {len(rows)}"
    assert rows[0]["video_id"] == "vid_hit"
    assert rows[0]["channel_median"] == 25000, f"expected median 25000, got {rows[0]['channel_median']}"
    assert rows[0]["ratio"] == 20.0, f"expected 20.0x, got {rows[0]['ratio']}"
    md = format_markdown(rows, today.isoformat())
    assert "<!-- yt-api retrieved: 2026-12-09 -->" in md and "20.0x breakout" in md
    print("yt_outliers self-test: OK (1 long outlier, 20.0x breakout, Short excluded from median)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?", help="YouTube search query")
    ap.add_argument("--mode", choices=["long", "shorts", "all"], default="long", help="Filter format and match median against same format")
    ap.add_argument("--max", type=int, default=20)
    ap.add_argument("--recent", type=int, default=30)
    ap.add_argument("--min-ratio", type=float, default=0.0)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--fixture", help="Optional JSON fixture file for offline testing")
    ap.add_argument("--cache", help="Append rows to this JSON file (purged by yt_purge.py after 30 days)")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        self_test()
        return
    if not a.query:
        ap.error("pass a query or --self-test")
    today = datetime.date.today().isoformat()
    if a.fixture:
        with open(a.fixture, encoding="utf-8") as f:
            c = Client(fixture=json.load(f))
    else:
        key = load_api_key()
        if not key:
            sys.exit("error: YT_API_KEY not found in env or %USERPROFILE%\\.youtube\\api_key.txt. Fall back to web search.")
        c = Client(key=key)
    rows = run_search(c, a.query, mode=a.mode, max_results=a.max, recent=a.recent, min_ratio=a.min_ratio)
    if a.cache:
        cache_p = Path(a.cache)
        old = json.loads(cache_p.read_text(encoding="utf-8")) if cache_p.is_file() else []
        cache_p.parent.mkdir(parents=True, exist_ok=True)
        cache_p.write_text(json.dumps(old + rows, ensure_ascii=False, indent=2), encoding="utf-8")
    if a.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return
    print(format_markdown(rows, today))


if __name__ == "__main__":
    main()
