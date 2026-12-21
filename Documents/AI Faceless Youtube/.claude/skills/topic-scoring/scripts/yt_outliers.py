#!/usr/bin/env python3
"""Find outlier videos for a search query with the YouTube Data API v3.

For each search result: views, its channel's median views over recent long-form uploads,
and outlier ratio = views / median. Needs env YT_API_KEY (free key from Google Cloud,
"YouTube Data API v3"). One run of 25 results costs roughly 150–250 quota units of the
default 10,000/day.

Every row carries "source": "youtube-api" and "retrieved" (today), and the table is wrapped in
<!-- yt-api retrieved: DATE --> markers, so yt_purge.py can delete it after 30 days (YouTube's rule).

Usage: yt_outliers.py "query" [--max 25] [--recent 30] [--min-ratio 0] [--json] [--cache topics/yt-cache.json]
       yt_outliers.py --fixture fixture.json "query"    (offline test with canned responses)
Stdlib only.
"""
import argparse, datetime, json, os, re, statistics, sys, urllib.parse, urllib.request

API = "https://www.googleapis.com/youtube/v3/"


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


def video_stats(c, ids):
    out = {}
    for i in range(0, len(ids), 50):
        r = c.get("videos", part="statistics,contentDetails,snippet", id=",".join(ids[i:i + 50]))
        for it in r.get("items", []):
            out[it["id"]] = {"views": int(it["statistics"].get("viewCount", 0)),
                             "secs": iso_seconds(it["contentDetails"].get("duration")),
                             "title": it["snippet"]["title"], "published": it["snippet"]["publishedAt"][:10],
                             "channel": it["snippet"]["channelTitle"], "channelId": it["snippet"]["channelId"]}
    return out


def channel_median(c, channel_id, recent):
    ch = c.get("channels", part="contentDetails", id=channel_id)
    items = ch.get("items", [])
    if not items:
        return None, 0
    uploads = items[0]["contentDetails"]["relatedPlaylists"]["uploads"]
    pl = c.get("playlistItems", part="contentDetails", playlistId=uploads, maxResults=50)
    ids = [it["contentDetails"]["videoId"] for it in pl.get("items", [])]
    stats = video_stats(c, ids)
    # long-form only (> 3 min) so Shorts don't drag the median down; skip uploads under 7 days old
    cutoff = (datetime.date.today() - datetime.timedelta(days=7)).isoformat()
    views = [v["views"] for v in stats.values() if v["secs"] > 180 and v["published"] <= cutoff][:recent]
    if len(views) < 5:
        return None, len(views)
    return statistics.median(views), len(views)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument("--max", type=int, default=25)
    ap.add_argument("--recent", type=int, default=30)
    ap.add_argument("--min-ratio", type=float, default=0)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--fixture")
    ap.add_argument("--cache", help="append the rows to this JSON file (purged by yt_purge.py after 30 days)")
    a = ap.parse_args()
    today = datetime.date.today().isoformat()
    if a.fixture:
        with open(a.fixture, encoding="utf-8") as f:
            c = Client(fixture=json.load(f))
    else:
        key = os.environ.get("YT_API_KEY")
        if not key:
            sys.exit("error: set YT_API_KEY (YouTube Data API v3 key). Without it, collect views/medians by hand.")
        c = Client(key=key)
    s = c.get("search", part="snippet", q=a.query, type="video", maxResults=min(a.max, 50),
              order="relevance", videoDuration="medium")
    ids = [it["id"]["videoId"] for it in s.get("items", [])]
    vids = video_stats(c, ids)
    medians, rows = {}, []
    for vid, v in vids.items():
        if v["channelId"] not in medians:
            medians[v["channelId"]] = channel_median(c, v["channelId"], a.recent)
        med, n = medians[v["channelId"]]
        ratio = v["views"] / med if med else None
        if ratio is not None and ratio < a.min_ratio:
            continue
        rows.append({"video_id": vid, "title": v["title"], "channel": v["channel"], "published": v["published"],
                     "views": v["views"], "channel_median": med, "median_n": n,
                     "ratio": round(ratio, 2) if ratio else None,
                     "label": "strong" if ratio and ratio >= 10 else "outlier" if ratio and ratio >= 3 else "",
                     "query": a.query, "source": "youtube-api", "retrieved": today})
    rows.sort(key=lambda r: -(r["ratio"] or 0))
    if a.cache:
        old = json.load(open(a.cache, encoding="utf-8")) if os.path.exists(a.cache) else []
        os.makedirs(os.path.dirname(os.path.abspath(a.cache)), exist_ok=True)
        json.dump(old + rows, open(a.cache, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    if a.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return
    print(f"<!-- yt-api retrieved: {today} -->")
    print(f"| Ratio | Views | Channel median (n) | Title | Channel | Published |\n|---|---|---|---|---|---|")
    for r in rows:
        ratio = f"{r['ratio']}× {r['label']}" if r["ratio"] else "n/a (too few uploads)"
        med = f"{int(r['channel_median']):,} ({r['median_n']})" if r["channel_median"] else "—"
        print(f"| {ratio} | {r['views']:,} | {med} | {r['title']} | {r['channel']} | {r['published']} |")
    print("<!-- /yt-api -->")


if __name__ == "__main__":
    main()
