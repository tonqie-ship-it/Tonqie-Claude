#!/bin/bash
# The user already cut this video. Nothing is removed: the picture is split only at the user's cuts (muted, frame-exact, checked by frame count),
# and the voice stays one continuous track. Her switch clicks in the silent demo gaps are turned down (they peak at -6 dB) and the 50 Hz mains hum is filtered out.
# Usage: tools/cut.sh <source clip>
S=${1:?source clip}
D="$(cd "$(dirname "$0")/.." && pwd)/assets"
mkdir -p "$D/footage" "$D/voice"
cut() { n=$1; a=$2; b=$3   # frame numbers at 30 fps
  ss=$(python3 -c "print(f'{$a/30:.6f}')"); t=$(python3 -c "print(f'{($b-$a)/30:.6f}')")
  ffmpeg -nostdin -v error -y -ss $ss -i "$S" -t $t -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -frames:v $(($b-$a)) -c:v libx264 -preset fast -crf 17 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart "$D/footage/$n.mp4"
  echo "$n want $(($b-$a)) got $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$D/footage/$n.mp4")"
}
cut c01_hook 0 218 & cut c02_set 218 712 & cut c03_outdoor 712 799 & cut c04_suis 799 864 & wait
cut c05_wayar 864 898 & cut c06_porch 898 954 & cut c07_ternakan 954 1040 & cut c08_promo 1040 1110 & wait
cut c09_watt 1110 1263 & cut c10_pilih 1263 1521 & cut c11_cta 1521 1662 & wait
ffmpeg -nostdin -v error -y -i "$S" -vn -t 55.4 -af "highpass=f=95,highpass=f=95,volume='if(between(t,3.62,7.2)+between(t,19.05,20.0)+between(t,22.72,23.9),0.32,1.0)':eval=frame,alimiter=limit=0.8:level=false,aresample=48000" -ac 2 "$D/voice/voice.wav" && echo voice ok
