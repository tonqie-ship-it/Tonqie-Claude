#!/bin/bash
# Cut the A-roll (voice kept, cleaned and levelled) and B-roll (muted) from the six DJI clips (1728x3072 60p, SDR BT.709).
S=/tmp/claude-0/s/374207696616/scratchpad/f6/src
O="$(cd "$(dirname "$0")/.." && pwd)/assets/footage"
cut() { n=$1; f=$2; ss=$3; to=$4; aud=$5
  d=$(python3 -c "print(round($to-$ss,3))")
  if [ "$aud" = 1 ]; then A="-af highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=4dB,alimiter=limit=0.89,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print(round($d-0.035,3))"):d=0.035 -c:a aac -b:a 192k -ar 48000"; else A="-an"; fi
  ffmpeg -nostdin -v error -y -ss $ss -i $S/$f.mov -t $d -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 $A -movflags +faststart $O/$n.mp4
  echo "$n $d"
}
cut a01_hook    c0836  3.16 11.40 1
cut a02_kayu    c0736  1.55 10.85 1
cut a03_kalis   c0736 15.70 21.40 1
cut a04_langsir c0802  1.93 11.20 1
cut a05_lap     c0802 12.10 16.20 1
cut a06_tali    c0836 11.92 22.15 1
cut a07_murah   c0948 10.90 20.85 1
cut a08_saiz    c0922  0.67  8.70 1
cut a09_cta     c0922 17.90 23.30 1
cut b01_naik    c0836 22.40 26.40 0
