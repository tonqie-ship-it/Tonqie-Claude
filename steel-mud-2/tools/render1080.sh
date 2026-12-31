#!/bin/bash
# 1080x1920 finals: the text layer over the picture from tools/compose.sh. Usage: tools/render1080.sh <main.mp4> <mix.wav> <mix without music.wav>
cd "$(dirname "$0")/.." || exit 1
T=$PWD/renders/prevlayer; mkdir -p $T; cp -r compositions hyperframes.json package.json meta.json $T/; ln -sfn "$PWD/assets" $T/assets; sed -e '/<video id="main"/d' -e '/<audio /d' index.html > $T/index.html
(cd $T && npx --yes hyperframes@0.10.43 render --workers 3 --format mov -o ../text1080.mov) || exit 1
ffmpeg -nostdin -v error -y -i "$1" -i renders/text1080.mov -filter_complex "[0:v]scale=1080:1920:flags=lanczos,format=yuv444p10le[v];[1:v]format=yuva444p10le[t];[v][t]overlay=0:0:format=auto,format=yuv420p" \
 -frames:v 2066 -an -c:v libx264 -preset medium -crf 15 -maxrate 24M -bufsize 48M -g 30 -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 renders/v1080.mp4 &&
for p in "$2|muzik" "$3|tanpa-muzik"; do ffmpeg -nostdin -v error -y -i renders/v1080.mp4 -i "${p%|*}" -map 0:v -map 1:a -c:v copy -af "alimiter=limit=0.84:level=false" -c:a aac -b:a 320k -movflags +faststart renders/steel-mud-2-1080p-${p#*|}.mp4; done; rm renders/v1080.mp4
