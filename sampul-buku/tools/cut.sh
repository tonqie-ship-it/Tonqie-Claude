#!/bin/bash
# The user already cut this video. Nothing is removed: the picture is split only at the user's cuts (muted, frame-exact, checked by frame count),
# and the voice stays one continuous track.
# Usage: tools/cut.sh <source clip>
S=${1:?source clip}
D="$(cd "$(dirname "$0")/.." && pwd)/assets"
mkdir -p "$D/footage" "$D/voice"
cut() { n=$1; a=$2; b=$3   # frame numbers at 30 fps
  ss=$(python3 -c "print(f'{$a/30:.6f}')"); t=$(python3 -c "print(f'{($b-$a)/30:.6f}')")
  ffmpeg -nostdin -v error -y -ss $ss -i "$S" -t $t -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -frames:v $(($b-$a)) -c:v libx264 -preset fast -crf 17 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart "$D/footage/$n.mp4"
  echo "$n want $(($b-$a)) got $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$D/footage/$n.mp4")"
}
cut c01_hook 0 186 & cut c02_percuma 186 251 & cut c03_buku 251 611 & cut c04_beli 611 631 & wait
cut c05_saiz 631 941 & cut c06_guna 941 1258 & cut c07_grab 1258 1522 & cut c08_cta 1522 1624 & wait
ffmpeg -nostdin -v error -y -i "$S" -vn -t 54.133 -af "highpass=f=80,volume=1.06,alimiter=limit=0.8:level=false,aresample=48000" -ac 2 "$D/voice/voice.wav" && echo voice ok
