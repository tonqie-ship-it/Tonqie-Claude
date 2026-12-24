#!/bin/bash
# Cut the A-roll (voice kept, cleaned and levelled) and B-roll (muted) from the single clip (2160x3840 30p, SDR BT.709).
S=/tmp/claude-0/s/374207696616/scratchpad/f9/src
O="$(cd "$(dirname "$0")/.." && pwd)/assets/footage"
cut() { n=$1; f=$2; ss=$3; to=$4; aud=$5
  d=$(python3 -c "print(round($to-$ss,3))")
  if [ "$aud" = 1 ]; then A="-af highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=4dB,alimiter=limit=0.89,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print(round($d-0.035,3))"):d=0.035 -c:a aac -b:a 192k -ar 48000"; else A="-an"; fi
  ffmpeg -nostdin -v error -y -ss $ss -i $S/$f.mp4 -t $d -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 $A -movflags +faststart $O/$n.mp4
  echo "$n $d"
}
cut c01_hook    src  0.00  4.35 1
cut c02_dewasa  src  4.82  9.25 1
cut c03_saiz    src  9.38 16.20 1
cut c04_lutut   src 16.62 22.25 1
cut c05_material src 23.05 31.15 1
cut c06_promo   src 31.35 35.80 1
cut c07_cta     src 36.45 40.50 1
