#!/bin/bash
# 2160x3840, 30 fps, from a 2160x3840 clip (text and picture both native). Usage: tools/render4k.sh <4K picture from compose.sh> <mix.wav> <mix without music.wav>
cd "$(dirname "$0")/.." || exit 1
R="$PWD/renders"; T=$R/textlayer; mkdir -p $T; cp -r compositions hyperframes.json package.json meta.json $T/; ln -sfn "$PWD/assets" $T/assets; sed -e '/<video id="main"/d' -e '/<audio /d' index.html > $T/index.html
R="$PWD/renders"; V="$(realpath "$1")"
(cd $R/textlayer && npx --yes hyperframes@0.10.43 render --workers 3 --resolution portrait-4k --format mov -o ../text4k.mov) &&
ffmpeg -nostdin -v error -stats -y -i "$V" -i $R/text4k.mov -filter_complex "[0:v]scale=in_color_matrix=bt709:in_range=tv,format=gbrp10le,lut3d=tools/cool.cube:interp=tetrahedral,scale=out_color_matrix=bt709:out_range=tv,format=yuv444p10le[v];[1:v]format=yuva444p10le[t];[v][t]overlay=0:0:format=auto,format=yuv420p" \
 -frames:v 2328 -an -c:v libx264 -preset fast -crf 18 -maxrate 30M -bufsize 60M -g 30 -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 $R/v4k.mp4 &&
for p in "$2|muzik" "$3|tanpa-muzik"; do ffmpeg -nostdin -v error -y -i $R/v4k.mp4 -i "${p%|*}" -map 0:v -map 1:a -c:v copy -af "alimiter=limit=0.84:level=false" -c:a aac -b:a 320k -movflags +faststart $R/pembalut-buku-4k-${p#*|}.mp4; done &&
rm $R/text4k.mov $R/v4k.mp4 &&
ffmpeg -nostdin -v error -y -i $R/pembalut-buku-4k-muzik.mp4 -vf scale=1080:1920:flags=lanczos -c:v libx264 -preset fast -crf 20 -maxrate 10M -bufsize 20M -c:a aac -b:a 160k -movflags +faststart pembalut-buku-preview.mp4
