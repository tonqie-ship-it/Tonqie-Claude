#!/bin/bash
# Usage: tools/music.sh <raw MusicGen wav>   -> assets/bgm/track.wav (59.2 s, -15 LUFS, dipped around 2-4 kHz so her voice stays clear,
# gently compressed, and lifted in the three pauses where her track is fully silent so there is no dead air)
D="$(cd "$(dirname "$0")/.." && pwd)"; T=$(mktemp -d); mkdir -p "$D/assets/bgm"
python3 -I "$D/tools/music.py" "$1" "$T/long.wav" 59.2 &&
ffmpeg -nostdin -v error -y -i "$T/long.wav" -af "highpass=f=60,equalizer=f=2800:t=q:w=0.9:g=-3,lowpass=f=11000,acompressor=threshold=-24dB:ratio=3:attack=15:release=250:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=5,volume='1+0.7*(min(1,max(0,min((t-16.75)/0.15,(17.55-t)/0.15)))+min(1,max(0,min((t-22.8)/0.15,(23.5-t)/0.15)))+min(1,max(0,min((t-33.2)/0.2,(34.7-t)/0.2))))':eval=frame,aresample=48000" -ac 2 "$D/assets/bgm/track.wav"
rm -r "$T"
