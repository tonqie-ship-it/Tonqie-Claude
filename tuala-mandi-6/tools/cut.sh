#!/bin/bash
# The user already cut this video. Nothing is removed: the picture is split only at the user's cuts (muted, frame-exact),
# and the voice is kept as one continuous track (light high-pass, 1.5 dB down and a peak limiter, so music and SFX have headroom).
S=/tmp/claude-0/s/374207696616/scratchpad/f11/src/src.mp4
D="$(cd "$(dirname "$0")/.." && pwd)/assets"
cut() { n=$1; a=$2; b=$3   # frame numbers at 30 fps
  ss=$(python3 -c "print(f'{$a/30:.6f}')"); t=$(python3 -c "print(f'{($b-$a)/30:.6f}')")
  ffmpeg -nostdin -v error -y -ss $ss -i $S -t $t -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -frames:v $(($b-$a)) -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart $D/footage/$n.mp4
  echo "$n $ss $t $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 $D/footage/$n.mp4)"
}
cut c01_hook       0  189
cut c02_lembut   189  310
cut c03_material 310  526
cut c04_saiz     526  675
cut c05_dewasa   675  937
cut c06_lusuh    937 1058
cut c07_tukar   1058 1245
cut c08_cta     1245 1424
ffmpeg -nostdin -v error -y -i $S -vn -t 47.466667 -af "highpass=f=70,volume=-1.5dB,alimiter=limit=0.84,aresample=48000" -ac 2 $D/voice/voice.wav && echo voice ok
