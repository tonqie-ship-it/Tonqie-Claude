#!/bin/bash
# Usage: tools/compose.sh <main clip>  -> assets/footage/main.mp4 (four parts at once)
cd "$(dirname "$0")/.." || exit 1
C="$1"; T=$(mktemp -d); i=0
for r in "0 540" "540 1100" "1100 1640" "1640 2183"; do set -- $r; python3 -I tools/compose.py "$C" $T/$i.mp4 $1 $2 & echo "file $T/$i.mp4" >> $T/l.txt; i=$((i+1)); done; wait
ffmpeg -nostdin -v error -y -f concat -safe 0 -i $T/l.txt -c copy -movflags +faststart assets/footage/main.mp4; rm -r $T
