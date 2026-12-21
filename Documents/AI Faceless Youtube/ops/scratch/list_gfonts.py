import json, sys, urllib.request
for fam in sys.argv[1:]:
    req = urllib.request.Request(f"https://api.github.com/repos/google/fonts/contents/ofl/{fam}", headers={"User-Agent": "font-fetch"})
    for f in json.load(urllib.request.urlopen(req, timeout=30)):
        print(fam, f["name"], f["size"], f["download_url"])
