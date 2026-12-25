#!/bin/bash
# Usage: tools/music.sh <raw MusicGen wav>   -> assets/bgm/track.wav (59.2 s, -15 LUFS, dipped around 2-4 kHz so her voice stays clear)
D="$(cd "$(dirname "$0")/.." && pwd)"; T=$(mktemp -d); mkdir -p "$D/assets/bgm"
python3 -I "$D/tools/music.py" "$1" "$T/long.wav" 59.2 &&
ffmpeg -nostdin -v error -y -i "$T/long.wav" -af "highpass=f=60,equalizer=f=2800:t=q:w=0.9:g=-3,lowpass=f=11000,loudnorm=I=-15:TP=-1.5:LRA=7,aresample=48000" -ac 2 "$D/assets/bgm/track.wav"
rm -r "$T"
