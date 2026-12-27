#!/bin/bash
# Usage: tools/compose.sh <main clip> [out.mp4]  -> assets/footage/main.mp4 by default (four parts at once); a 2160x3840 clip stays 2160x3840
cd "$(dirname "$0")/.." || exit 1
C="$1"; O="${2:-assets/footage/main.mp4}"; T=$(mktemp -d); i=0
for r in "0 430" "430 860" "860 1290" "1290 1713"; do set -- $r; python3 -I tools/compose.py "$C" $T/$i.mp4 $1 $2 & echo "file $T/$i.mp4" >> $T/l.txt; i=$((i+1)); done; wait
ffmpeg -nostdin -v error -y -f concat -safe 0 -i $T/l.txt -c copy -movflags +faststart "$O"; rm -r $T
