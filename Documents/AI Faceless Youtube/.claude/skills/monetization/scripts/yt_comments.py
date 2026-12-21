#!/usr/bin/env python3
"""Pull public YouTube comments as raw material for audience-voice research.

Usage:
  python .claude/skills/monetization/scripts/yt_comments.py VIDEO [VIDEO ...] --out analytics/comments/<name>.json
        [--max 300] [--order relevance|time]
VIDEO = a video id or a youtube.com / youtu.be URL. Works on our videos and on competitors' videos.
Needs env YT_API_KEY (YouTube Data API v3; same key as topic-scoring/scripts/yt_outliers.py).

Output: a JSON list. Each record has source "youtube-api" and today's date as "retrieved", so
topic-scoring/scripts/yt_purge.py enforces YouTube's 30-day limit on it. Fields: video_id, likes, replies,
published, text. No usernames or channel ids are saved: we study what people say, not who said it.
Standard library only. Exit 0 ok, 1 request failed, 2 no key.
"""
import argparse, datetime, json, os, re, sys, urllib.error, urllib.parse, urllib.request

API = "https://www.googleapis.com/youtube/v3/commentThreads"


def vid(s):
    m = re.search(r"(?:v=|youtu\.be/|shorts/|embed/)([A-Za-z0-9_-]{11})", s)
    return m.group(1) if m else s.strip()


def fetch(video, key, limit, order):
    rows, token = [], ""
    while len(rows) < limit:
        q = {"part": "snippet", "videoId": video, "maxResults": 100, "order": order,
             "textFormat": "plainText", "key": key}
        if token:
            q["pageToken"] = token
        try:
            with urllib.request.urlopen(API + "?" + urllib.parse.urlencode(q), timeout=30) as r:
                data = json.load(r)
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")[:300]
            print(f"{video}: HTTP {e.code} {body}", file=sys.stderr)
            return rows, False
        for it in data.get("items", []):
            s = it["snippet"]["topLevelComment"]["snippet"]
            rows.append({"source": "youtube-api", "retrieved": datetime.date.today().isoformat(), "video_id": video, "likes": s.get("likeCount", 0),
                         "replies": it["snippet"].get("totalReplyCount", 0),
                         "published": s.get("publishedAt", "")[:10],
                         "text": " ".join(s.get("textDisplay", "").split())})
        token = data.get("nextPageToken", "")
        if not token:
            break
    return rows[:limit], True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("videos", nargs="+"); ap.add_argument("--out", required=True)
    ap.add_argument("--max", type=int, default=300); ap.add_argument("--order", default="relevance", choices=["relevance", "time"])
    a = ap.parse_args()
    key = os.environ.get("YT_API_KEY", "").strip()
    if not key:
        print("error: set YT_API_KEY", file=sys.stderr)
        sys.exit(2)
    allrows, ok = [], True
    for v in a.videos:
        rows, good = fetch(vid(v), key, a.max, a.order)
        ok &= good
        allrows += rows
        print(f"{vid(v)}: {len(rows)} comments")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(allrows, f, ensure_ascii=False, indent=1)
    print(f"wrote {len(allrows)} comments to {a.out} (YouTube API data: purge after 30 days with yt_purge.py)")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
