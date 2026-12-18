#!/bin/bash
SRC=/tmp/claude-0/s/374207696616/scratchpad/dl/1218.mp4
O=/home/user/Tonqie-Claude/tuala-mandi-3/assets/footage
cut() { n=$1; ss=$2; to=$3; aud=$4
  d=$(python3 -c "print(round($to-$ss,3))")
  if [ "$aud" = 1 ]; then A="-af highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=5.5dB,alimiter=limit=0.89,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print(round($d-0.035,3))"):d=0.035 -c:a aac -b:a 192k -ar 48000"; else A="-an"; fi
  ffmpeg -nostdin -v error -y -ss $ss -i $SRC -t $d -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 18 -g 15 $A -movflags +faststart $O/$n.mp4
  echo "$n $d"
}
cut c01_hook    19.98 22.04 1
cut c02_lusuh   22.37 26.96 1
cut c03_serap   29.98 35.36 1
cut c04_dada    35.56 40.86 1
cut c05_lembut  44.62 48.36 1
cut c06_kering  48.98 50.70 1
cut c07_sangkut 51.42 54.47 1
cut c08_promo   6.84  14.04 1
cut c09_3helai  14.36 17.72 1
cut c10_cta     57.19 64.10 1
cut b01_penyangkut 57.52 59.54 0
cut b02_hero    0.90  3.25  0
