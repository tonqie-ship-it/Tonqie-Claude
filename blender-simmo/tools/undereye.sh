#!/bin/bash
# Usage: tools/undereye.sh <main4k.mp4> <landmarks.npy> <out.mp4>  (three parts at once; frame count checked)
cd "$(dirname "$0")/.." || exit 1; T=$(mktemp -d); i=0
for r in "0 580" "580 1170" "1170 1752"; do set -- "$1" "$2" "$3" $r; python3 -I tools/undereye.py "$1" "$2" $T/$i.mp4 $4 $5 & echo "file $T/$i.mp4" >> $T/l.txt; i=$((i+1)); done; wait
n=0; for f in $T/?.mp4; do c=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $f); n=$((n+${c:-0})); done; [ $n = 1752 ] || { echo "only $n frames"; exit 1; }
ffmpeg -nostdin -v error -y -f concat -safe 0 -i $T/l.txt -c copy -movflags +faststart "$3"; rm -r $T
