#!/bin/bash
# Renders the text layer alone (transparent), lays it over the footage with transitions. Usage: tools/render.sh   -> renders/video.mp4 (no sound)
cd "$(dirname "$0")/.." || exit 1
T=renders/textlayer; mkdir -p $T; cp -r compositions hyperframes.json package.json meta.json $T/; ln -sfn "$PWD/assets" $T/assets
sed -e '/<video id="main"/d' -e '/<audio /d' index.html > $T/index.html
(cd $T && npx --yes hyperframes@0.10.43 render --format mov -o ../text.mov) &&
ffmpeg -nostdin -v error -y -i renders/perfume-solacity-transisi.mp4 -i renders/text.mov -filter_complex "[1:v]format=yuva444p10le[t];[0:v][t]overlay=0:0:format=auto,format=yuv420p" -frames:v 2333 -an \
  -c:v libx264 -preset fast -crf 17 -g 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart renders/video.mp4
