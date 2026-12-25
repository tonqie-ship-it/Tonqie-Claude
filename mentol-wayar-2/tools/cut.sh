#!/bin/bash
# The user already cut this video. Nothing is removed: the picture is split only at the user's cuts (muted, frame-exact, checked by frame count),
# and the voice stays one continuous track. Her voice-over on the night shots (9.8-33.3 s) was recorded ~3 dB quieter, so it is lifted to match.
# Usage: tools/cut.sh <source clip>
S=${1:?source clip}
D="$(cd "$(dirname "$0")/.." && pwd)/assets"
mkdir -p "$D/footage" "$D/voice"
cut() { n=$1; a=$2; b=$3   # frame numbers at 30 fps
  ss=$(python3 -c "print(f'{$a/30:.6f}')"); t=$(python3 -c "print(f'{($b-$a)/30:.6f}')")
  ffmpeg -nostdin -v error -y -ss $ss -i "$S" -t $t -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -frames:v $(($b-$a)) -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart "$D/footage/$n.mp4"
  echo "$n want $(($b-$a)) got $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$D/footage/$n.mp4")"
}
cut c01_hook 0 145 & cut c02_kos 145 290 & cut c03_gelap 290 662 & wait
cut c04_kandang 662 702 & cut c05_7meter 702 910 & cut c06_suis 910 1000 & cut c07_nyala 1000 1026 & wait
cut c08_consider 1026 1210 & cut c09_siap 1210 1295 & cut c10_watt 1295 1581 & cut c11_murah 1581 1776 & wait
ffmpeg -nostdin -v error -y -i "$S" -vn -t 59.2 -af "highpass=f=70,volume='if(between(t,9.8,33.3),1.2,0.85)':eval=frame,alimiter=limit=0.84:level=false,aresample=48000" -ac 2 "$D/voice/voice.wav" && echo voice ok
