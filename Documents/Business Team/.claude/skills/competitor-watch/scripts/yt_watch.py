#!/usr/bin/env python3
"""YouTube outlier check for watchlist channels (YouTube Data API v3).

Usage:
  python yt_watch.py @handle [@handle ...] [--videos 30] [--min-age-days 3] [--factor 2.0]

Key: env var YT_API_KEY (or YOUTUBE_API_KEY), else the file ~/.youtube/api_key.txt (the key alone).
For each channel: subscribers, video count, median views of the last N uploads, and outliers
(views >= factor x median, at least min-age-days old), each marked Short (<= 3 min) or long.
About 3 API quota units per channel. Reads only; never prints the key.
Exit 0 = all channels read, 1 = some failed, 2 = no key.
"""
import argparse
import datetime as dt
import json
import os
import re
import statistics
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://www.googleapis.com/youtube/v3/"


def get_key():
    for var in ("YT_API_KEY", "YOUTUBE_API_KEY"):
        if os.environ.get(var, "").strip():
            return os.environ[var].strip()
    f = Path.home() / ".youtube" / "api_key.txt"
    return f.read_text(encoding="utf-8").strip() if f.is_file() else ""


def call(endpoint, key, **params):
    params["key"] = key
    url = API + endpoint + "?" + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            msg = json.load(e).get("error", {}).get("message", "")
        except Exception:
            msg = ""
        raise RuntimeError(f"HTTP {e.code} {msg}".strip()) from None


def seconds(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return 0
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def channel_report(handle, key, n, min_age, factor):
    handle = handle if handle.startswith("@") else "@" + handle
    ch = call("channels", key, part="snippet,statistics,contentDetails", forHandle=handle).get("items", [])
    if not ch:
        return f"## {handle}\nnot found\n", False
    ch = ch[0]
    st = ch.get("statistics", {})
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    items = call("playlistItems", key, part="contentDetails", playlistId=uploads,
                 maxResults=min(n, 50)).get("items", [])
    ids = [i["contentDetails"]["videoId"] for i in items]
    vids = call("videos", key, part="snippet,statistics,contentDetails", id=",".join(ids)).get("items", []) if ids else []
    now = dt.datetime.now(dt.timezone.utc)
    rows = []
    for v in vids:
        pub = dt.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))
        rows.append({
            "title": v["snippet"]["title"][:80],
            "views": int(v.get("statistics", {}).get("viewCount", 0)),
            "age": (now - pub).days,
            "date": pub.date().isoformat(),
            "kind": "Short" if seconds(v["contentDetails"].get("duration")) <= 180 else "long",
            "id": v["id"],
        })
    subs = "hidden" if st.get("hiddenSubscriberCount") else f"{int(st.get('subscriberCount', 0)):,}"
    out = [f"## {ch['snippet']['title']} ({handle})",
           f"Subscribers: {subs} · Videos: {int(st.get('videoCount', 0)):,} · Sample: last {len(rows)} uploads"]
    if not rows:
        return "\n".join(out + ["no uploads found", ""]), True
    week = sum(1 for r in rows if r["age"] <= 7)
    out.append(f"Uploads in the last 7 days: {week}")
    for kind in ("Short", "long"):
        group = [r for r in rows if r["kind"] == kind]
        if not group:
            continue
        med = statistics.median(r["views"] for r in group)
        label = "Shorts" if kind == "Short" else "Long videos"
        out.append(f"{label}: {len(group)} in sample, median views {med:,.0f}")
        hits = sorted((r for r in group if r["age"] >= min_age and med and r["views"] >= factor * med),
                      key=lambda r: -r["views"])
        for r in hits:
            out.append(f"  OUTLIER {r['views'] / med:.1f}x  {r['views']:,} views  {r['date']}  {r['title']}  "
                       f"https://youtu.be/{r['id']}")
        if not hits:
            out.append(f"  no outliers at {factor:g}x")
    return "\n".join(out + [""]), True


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("handles", nargs="+")
    ap.add_argument("--videos", type=int, default=30)
    ap.add_argument("--min-age-days", type=int, default=3)
    ap.add_argument("--factor", type=float, default=2.0)
    a = ap.parse_args()
    key = get_key()
    if not key:
        print("ERROR no YouTube API key: set YT_API_KEY or put the key alone in ~/.youtube/api_key.txt")
        sys.exit(2)
    ok_all = True
    for h in a.handles:
        try:
            text, ok = channel_report(h, key, a.videos, a.min_age_days, a.factor)
        except Exception as e:  # report and continue with the next channel
            text, ok = f"## {h}\nERROR {str(e).replace(key, '[key]')}\n", False
        ok_all &= ok
        print(text)
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
