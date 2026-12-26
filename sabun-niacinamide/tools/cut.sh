#!/bin/bash
# Cut the A-roll (voice kept, cleaned and levelled) and B-roll (muted) from the single clip (720x1280 30p, SDR BT.709, upscaled to 1080x1920).
S=/tmp/claude-0/s/374207696616/scratchpad/f12/src
O="$(cd "$(dirname "$0")/.." && pwd)/assets/footage"
cut() { n=$1; f=$2; ss=$3; to=$4; aud=$5
  d=$(python3 -c "print(round($to-$ss,3))")
  if [ "$aud" = 1 ]; then A="-af highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=4dB,alimiter=limit=0.89,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print(round($d-0.035,3))"):d=0.035 -c:a aac -b:a 192k -ar 48000"; else A="-an"; fi
  ffmpeg -nostdin -v error -y -ss $ss -i $S/$f.mp4 -t $d -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 $A -movflags +faststart $O/$n.mp4
  echo "$n $d"
}
cut c01_hook      src  0.78  4.98 1
cut c02_sama      src  5.12 11.70 1
cut c03_murah     src 12.00 21.55 1
cut c04_soap      src 22.24 26.20 1
cut c05_bahan     src 27.45 33.15 1
cut c06_arbutin   src 34.20 36.06 1
cut c07_cerah     src 36.067 46.10 1
cut c08_npra      src 46.95 59.86 1
cut c09_shop      src 59.87 64.35 1
cut c10_cta       src 65.05 72.80 1
