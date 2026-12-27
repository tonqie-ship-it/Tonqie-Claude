#!/bin/bash
# Usage: tools/compose.sh <4K main clip> <b-roll folder> <main4k.mp4>  -> the 4K picture (four parts at once) and assets/footage/main.mp4 (1080x1920, for checks)
cd "$(dirname "$0")/.." || exit 1
T=$(mktemp -d); i=0
for r in "0 520" "520 1040" "1040 1550" "1550 2059"; do set -- "$1" "$2" "$3" $r; python3 -I tools/compose.py "$1" "$2" $T/$i.mp4 $4 $5 & echo "file $T/$i.mp4" >> $T/l.txt; i=$((i+1)); done; wait
n=0; for f in $T/?.mp4; do c=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $f); n=$((n+${c:-0})); done; [ $n = 2059 ] || { echo "only $n frames"; exit 1; }
ffmpeg -nostdin -v error -y -f concat -safe 0 -i $T/l.txt -c copy -movflags +faststart "$3"; rm -r $T
ffmpeg -nostdin -v error -y -i "$3" -vf scale=1080:1920 -c:v libx264 -preset veryfast -crf 17 -g 30 assets/footage/main.mp4
