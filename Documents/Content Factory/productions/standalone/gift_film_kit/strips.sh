# bash strips.sh out.jpg clip1 clip2 ... : five frames per clip, one row each, for the eye check
out=$1; shift; d=$(mktemp -d); i=0
for c in "$@"; do i=$((i+1)); L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$c")
 ffmpeg -v error -y -threads 2 -i "$c" -vf "fps=5/$L,scale=480:-1,tile=5x1" -frames:v 1 "$d/$(printf %02d $i).jpg" & done; wait
ffmpeg -v error -y -i "$d/%02d.jpg" -vf "tile=1x$i" -frames:v 1 -q:v 3 "$out"; rm -r "$d"
