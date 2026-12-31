#!/bin/bash
# 1080p preview with music: text layer over assets/footage/main.mp4. Usage: tools/preview.sh <mix.wav> <out.mp4>
cd "$(dirname "$0")/.." || exit 1
T=$PWD/renders/prevlayer; mkdir -p $T; cp -r compositions hyperframes.json package.json meta.json $T/; ln -sfn "$PWD/assets" $T/assets; sed -e '/<video id="main"/d' -e '/<audio /d' index.html > $T/index.html
(cd $T && npx --yes hyperframes@0.10.43 render --workers 3 --format mov -o ../text1080.mov) &&
ffmpeg -nostdin -v error -y -i assets/footage/main.mp4 -i renders/text1080.mov -i "$1" -filter_complex "[0:v]format=yuv444p10le[v];[1:v]format=yuva444p10le[t];[v][t]overlay=0:0:format=auto,format=yuv420p" \
 -frames:v 1577 -map 2:a -af "alimiter=limit=0.84:level=false" -c:a aac -b:a 160k -c:v libx264 -preset fast -crf 20 -maxrate 10M -bufsize 20M -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart "$2"
