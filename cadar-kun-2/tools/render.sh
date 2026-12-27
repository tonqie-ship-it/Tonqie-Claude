#!/bin/bash
# (a finished renders/text.mov is reused)
# Text layer (transparent) over assets/footage/main.mp4, with a finished mix. Usage: tools/render.sh <mix.wav>  -> renders/cadar-kun-2.mp4 + cadar-kun-2-preview.mp4
cd "$(dirname "$0")/.." || exit 1
MIX="$1"; T=renders/textlayer; mkdir -p $T; cp -r compositions hyperframes.json package.json meta.json $T/; ln -sfn "$PWD/assets" $T/assets
sed -e '/<video id="main"/d' -e '/<audio /d' index.html > $T/index.html
[ -f renders/text.mov ] || (cd $T && npx --yes hyperframes@0.10.43 render --format mov -o ../text.mov) &&
ffmpeg -nostdin -v error -y -i assets/footage/main.mp4 -i renders/text.mov -i "$MIX" -filter_complex "[1:v]format=yuva444p10le[t];[0:v][t]overlay=0:0:format=auto,format=yuv420p,split[a][b];[b]scale=540:960[p];[2:a]alimiter=limit=0.84:level=false,asplit[x][y]" \
 -map "[a]" -map "[x]" -frames:v 1713 -c:v libx264 -preset fast -crf 17 -g 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart renders/cadar-kun-2.mp4 \
 -map "[p]" -map "[y]" -frames:v 1713 -c:v libx264 -preset veryfast -crf 24 -c:a aac -b:a 160k -movflags +faststart cadar-kun-2-preview.mp4 && rm renders/text.mov
