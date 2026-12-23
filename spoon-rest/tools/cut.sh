#!/bin/bash
# Cut the A-roll (voice kept, cleaned and levelled) and B-roll (muted) from the single clip (1080x1920 30p, SDR BT.709).
S=/tmp/claude-0/s/374207696616/scratchpad/f7/src
O="$(cd "$(dirname "$0")/.." && pwd)/assets/footage"
cut() { n=$1; f=$2; ss=$3; to=$4; aud=$5
  d=$(python3 -c "print(round($to-$ss,3))")
  if [ "$aud" = 1 ]; then A="-af highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=4dB,alimiter=limit=0.89,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print(round($d-0.035,3))"):d=0.035 -c:a aac -b:a 192k -ar 48000"; else A="-an"; fi
  ffmpeg -nostdin -v error -y -ss $ss -i $S/$f.mp4 -t $d -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 $A -movflags +faststart $O/$n.mp4
  echo "$n $d"
}
cut c01_hook    src  0.00  4.72 1
cut c02_dua     src  5.30 11.60 1
cut c03_dapur   src 11.80 15.35 1
cut c04_senduk  src 15.85 24.90 1
cut c05_pp      src 24.90 32.10 1
cut c06_cta     src 32.20 42.30 1
