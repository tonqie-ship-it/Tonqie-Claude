#!/bin/bash
# make.sh <folder klip> <suara.mp3> <folder kerja> <skala 1|2> <keluar.mp4>
set -e; cd "$(dirname "$0")"; PY=${PY:-python3}; K=$1 V=$2 W=$3 S=$4 O=$5; mkdir -p "$W"
[ -f "$W/track.json" ] || $PY track.py "$K" "$W/track.json"
$PY audio.py "$K" "$V" "$W/mix.wav" & N=$($PY -c "from edl import *;print(round(TOTAL*FPS))"); J=4; P=()
for i in $(seq 0 $((J-1))); do $PY render.py "$K" "$W/track.json" "$W/p$S-$i.mp4" $S $((N*i/J)) $((N*(i+1)/J)) 2> >(grep -v ontconfig >&2) & P+=($!); done; for p in ${P[@]}; do wait $p; done; wait
for i in $(seq 0 $((J-1))); do echo "file 'p$S-$i.mp4'"; done > "$W/list$S.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$W/list$S.txt" -i "$W/mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest "$O"
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of compact "$O"
