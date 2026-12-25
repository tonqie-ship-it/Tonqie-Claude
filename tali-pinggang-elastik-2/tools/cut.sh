#!/bin/bash
# The user already cut this video. Nothing is removed: the picture is split only at the user's cuts (muted, frame-exact, checked by frame count),
# and the voice stays one continuous track. Her voice-over on the close-ups (17-33.5 s) was recorded ~3.5 dB quieter, so it is lifted to match.
# Usage: tools/cut.sh <source clip>
S=${1:?source clip}
D="$(cd "$(dirname "$0")/.." && pwd)/assets"
mkdir -p "$D/footage" "$D/voice"
cut() { n=$1; a=$2; b=$3   # frame numbers at 30 fps
  ss=$(python3 -c "print(f'{$a/30:.6f}')"); t=$(python3 -c "print(f'{($b-$a)/30:.6f}')")
  ffmpeg -nostdin -v error -y -ss $ss -i "$S" -t $t -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -frames:v $(($b-$a)) -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart "$D/footage/$n.mp4"
  echo "$n want $(($b-$a)) got $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$D/footage/$n.mp4")"
}
cut c01_hook 0 121 & cut c02_ketat 121 340 & cut c03_elastik 340 435 & wait
cut c04_harian 435 508 & cut c05_woven 508 739 & wait
cut c06_saiz 739 1018 & cut c07_cta 1018 1288 & wait
ffmpeg -nostdin -v error -y -i "$S" -vn -t 42.933 -af "highpass=f=70,volume='if(between(t,16.95,33.5),1.5,1.06)':eval=frame,alimiter=limit=0.8:level=false,aresample=48000" -ac 2 "$D/voice/voice.wav" && echo voice ok
