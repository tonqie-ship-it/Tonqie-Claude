#!/bin/bash
# The clip's own sound at an even level; the sound of the bag being pulled off the roll is brought up a little. Usage: tools/voice.sh <main clip>
cd "$(dirname "$0")/.." || exit 1; mkdir -p assets/voice
E='1+0.7*max(0,min(1,min((t-41.35)/0.15,(43.95-t)/0.1)))'
ffmpeg -nostdin -v error -y -i "$1" -vn -af "volume='$E':eval=frame,volume=8.7dB,acompressor=threshold=-14dB:ratio=2.5:attack=5:release=120,alimiter=limit=0.8:level=false" -ac 2 -ar 48000 -t 57.9667 assets/voice/voice.wav
