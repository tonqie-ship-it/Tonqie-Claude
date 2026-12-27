#!/bin/bash
# 2160x3840, 30 fps. The text is rendered natively at 4K; the footage is 720x1280 and is upscaled. Usage: tools/render4k.sh <mix.wav> <mix without music.wav>  (after tools/render.sh)
cd "$(dirname "$0")/.." || exit 1
R="$PWD/renders"
(cd $R/textlayer && npx --yes hyperframes@0.10.43 render --workers 3 --resolution portrait-4k --format mov -o ../text4k.mov) &&
ffmpeg -nostdin -v error -stats -y -i assets/footage/main.mp4 -i $R/text4k.mov -filter_complex "[0:v]scale=2160:3840:flags=lanczos,unsharp=7:7:0.35:7:7:0,format=yuv444p10le[v];[1:v]format=yuva444p10le[t];[v][t]overlay=0:0:format=auto,format=yuv420p" \
 -frames:v 1713 -an -c:v libx264 -preset fast -crf 18 -maxrate 30M -bufsize 60M -g 30 -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 $R/v4k.mp4 &&
for p in "$1|muzik" "$2|tanpa-muzik"; do ffmpeg -nostdin -v error -y -i $R/v4k.mp4 -i "${p%|*}" -map 0:v -map 1:a -c:v copy -af "alimiter=limit=0.84:level=false" -c:a aac -b:a 320k -movflags +faststart $R/cadar-kun-2-4k-${p#*|}.mp4; done &&
rm $R/text4k.mov $R/v4k.mp4
