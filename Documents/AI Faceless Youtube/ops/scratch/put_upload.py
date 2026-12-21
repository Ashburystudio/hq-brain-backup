import sys, urllib.request
url, path = sys.argv[1], sys.argv[2]
data = open(path, 'rb').read()
for hdrs in ({'Content-Type': 'image/png', 'If-None-Match': '*', 'User-Agent': 'Mozilla/5.0'}, {'Content-Type': 'image/png', 'User-Agent': 'Mozilla/5.0'}):
    req = urllib.request.Request(url, data=data, method='PUT', headers=hdrs)
    try:
        r = urllib.request.urlopen(req, timeout=120); print(path, r.status, len(data)); break
    except urllib.error.HTTPError as e:
        print(path, 'HTTP', e.code, e.read()[:300])
