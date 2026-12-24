# usage: dl.sh <folder> name=<file part of the Higgsfield result URL> ...
B=https://d8j0ntlcm91z4.cloudfront.net/user_35lyfiSgSLvkrUZZbrEUDzPEpyK
d="$1"; shift; mkdir -p "$d"; r=0
for a in "$@"; do curl -sSfL --retry 3 -o "$d/${a%%=*}" "$B/${a#*=}" & done
for j in $(jobs -p); do wait $j || r=1; done; [ $r = 0 ] || echo "DOWNLOAD FAILED"; exit $r
