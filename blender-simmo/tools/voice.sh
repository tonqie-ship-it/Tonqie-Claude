#!/bin/bash
# The clip's own sound; only the blender noise in the two blending shots is turned down (no speech there). Usage: tools/voice.sh <main clip>
cd "$(dirname "$0")/.." || exit 1; mkdir -p assets/voice
R='if(between(t,A,B),1-(1-G)*min(1,min((t-A)/0.12,(B-t)/0.12)),1)'
E1=$(echo "$R" | sed 's/G/0.56/g; s/A/28.5/g; s/B/34.9/g'); E2=$(echo "$R" | sed 's/G/0.38/g; s/A/42.3/g; s/B/49.75/g')
ffmpeg -nostdin -v error -y -i "$1" -vn -af "volume='$E1':eval=frame,volume='$E2':eval=frame,volume=1.26,alimiter=limit=0.8:level=false" -ac 2 -ar 48000 -t 58.4 assets/voice/voice.wav
