#!/usr/bin/env python3
"""Watch-list builder: per channel -> id, subs, last-10 long-upload median, last upload date,
plus any recent long upload at >=3x that median. Stdlib only. Env YT_API_KEY."""
import json, os, re, statistics, sys, urllib.parse, urllib.request, datetime
API = "https://www.googleapis.com/youtube/v3/"
KEY = os.environ["YT_API_KEY"]
def get(ep, **p):
    p["key"] = KEY
    with urllib.request.urlopen(API + ep + "?" + urllib.parse.urlencode(p), timeout=30) as r:
        return json.load(r)
def secs(d):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    if not m: return 0
    dd,h,mi,s = (int(x or 0) for x in m.groups())
    return dd*86400+h*3600+mi*60+s
def main(names):
    out = []
    for name in names:
        try:
            s = get("search", part="snippet", q=name, type="channel", maxResults=1)
            items = s.get("items", [])
            if not items:
                out.append({"name": name, "error": "no channel found"}); continue
            cid = items[0]["snippet"]["channelId"]
            ch = get("channels", part="snippet,statistics,contentDetails", id=cid)["items"][0]
            up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
            vids, token = [], None
            while len(vids) < 50:
                pl = get("playlistItems", part="contentDetails", playlistId=up, maxResults=50,
                         **({"pageToken": token} if token else {}))
                vids += [i["contentDetails"]["videoId"] for i in pl.get("items", [])]
                token = pl.get("nextPageToken")
                if not token: break
            longs = []
            for i in range(0, len(vids), 50):
                vd = get("videos", part="snippet,statistics,contentDetails", id=",".join(vids[i:i+50]))
                for v in vd.get("items", []):
                    dur = secs(v["contentDetails"]["duration"])
                    if dur < 180: continue
                    longs.append({"id": v["id"], "t": v["snippet"]["title"],
                                  "pub": v["snippet"]["publishedAt"][:10], "dur": dur,
                                  "views": int(v["statistics"].get("viewCount", 0))})
            longs.sort(key=lambda x: x["pub"], reverse=True)
            last10 = longs[:10]
            med = statistics.median([v["views"] for v in last10]) if last10 else 0
            outliers = [dict(v, ratio=round(v["views"]/med, 1)) for v in longs[:25]
                        if med and v["views"] >= 3*med]
            out.append({"name": ch["snippet"]["title"], "query": name, "id": cid,
                        "subs": int(ch["statistics"].get("subscriberCount", 0)),
                        "videos_long_sampled": len(longs), "median_last10": med,
                        "last_upload": longs[0]["pub"] if longs else None,
                        "median_dur_min": round(statistics.median([v["dur"] for v in last10])/60, 1) if last10 else 0,
                        "outliers": sorted(outliers, key=lambda x: -x["ratio"])[:4]})
        except Exception as e:
            out.append({"name": name, "error": repr(e)[:200]})
        print(json.dumps(out[-1], ensure_ascii=False), flush=True)
    json.dump(out, open("ops/scratch/watchlist-raw.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
main(sys.argv[1:])
