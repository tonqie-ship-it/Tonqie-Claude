#!/bin/bash
# Usage: tools/compose.sh <main clip> <b-roll folder>  -> assets/footage/main.mp4 (three parts at once)
cd "$(dirname "$0")/.." || exit 1
T=$(mktemp -d); i=0
for r in "0 570" "570 1110" "1110 1660" "1660 1973"; do set -- "$1" "$2" $r; python3 -I tools/compose.py "$1" "$2" $T/$i.mp4 $3 $4 & echo "file $T/$i.mp4" >> $T/l.txt; i=$((i+1)); done; wait
ffmpeg -nostdin -v error -y -f concat -safe 0 -i $T/l.txt -c copy -movflags +faststart assets/footage/main.mp4; rm -r $T
