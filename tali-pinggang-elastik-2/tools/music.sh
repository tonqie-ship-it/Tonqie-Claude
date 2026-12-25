#!/bin/bash
# Usage: tools/music.sh <raw MusicGen wav>   -> assets/bgm/track.wav (42.933 s, -15 LUFS, dipped around 2-4 kHz so her voice stays clear,
# gently compressed, and lifted in the three pauses where her track is fully silent so there is no dead air)
D="$(cd "$(dirname "$0")/.." && pwd)"; T=$(mktemp -d); mkdir -p "$D/assets/bgm"
python3 -I "$D/tools/music.py" "$1" "$T/long.wav" 42.933 &&
ffmpeg -nostdin -v error -y -i "$T/long.wav" -af "highpass=f=60,equalizer=f=2800:t=q:w=0.9:g=-3,lowpass=f=11000,acompressor=threshold=-24dB:ratio=3:attack=15:release=250:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=5,volume='1+0.35*(min(1,max(0,min((t-16.85)/0.15,(18.1-t)/0.15)))+min(1,max(0,min((t-28.95)/0.1,(29.4-t)/0.1)))+min(1,max(0,min((t-33.1)/0.15,(34.3-t)/0.15))))':eval=frame,aresample=48000" -ac 2 "$D/assets/bgm/track.wav"
rm -r "$T"
