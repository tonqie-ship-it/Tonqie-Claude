#!/bin/bash
# Tuala Mandi 4 cuts. A = 1218.mp4 (talking), W = 1216 (1).mp4 (water demo), K = dji_export_20261220_130504_0.f_compose_0.MOV (car, 60 fps)
SCR=/tmp/claude-0/s/374207696616/scratchpad
A=$SCR/dl/1218.mp4; W=$SCR/broll/1216.mp4; K=$SCR/broll/dji_130504.MOV
O=$(cd "$(dirname "$0")/.." && pwd)/assets/footage
cut() { n=$1; src=$2; ss=$3; to=$4; aud=$5
  d=$(python3 -c "print(round($to-$ss,3))")
  if [ "$aud" = 1 ]; then A_="-af highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=5.5dB,alimiter=limit=0.89,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print(round($d-0.035,3))"):d=0.035 -c:a aac -b:a 192k -ar 48000"; else A_="-an"; fi
  ffmpeg -nostdin -v error -y -ss $ss -i $src -t $d -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 18 -g 15 $A_ -movflags +faststart $O/$n.mp4
  echo "$n $d"
}
cut a01_serap   $A 29.98 31.40 1
cut a02_cari    $A 19.98 22.04 1
cut a03_lusuh   $A 22.37 26.96 1
cut a04_saiz    $A 31.52 35.36 1
cut a05_dada    $A 35.56 40.86 1
cut a06_lembut  $A 44.62 48.36 1
cut a07_kering  $A 48.98 50.70 1
cut a08_warna   $A 54.78 57.17 1
cut a09_promo   $A 6.84  14.04 1
cut a10_3helai  $A 14.36 17.72 1
cut a11_cta     $A 57.19 64.10 1
cut w01_tuang   $W 1.00  2.60  0
cut w02_tekan   $W 4.75  6.17  0
cut w03_pip     $W 8.00  15.20 0
cut k01_warna   $K 5.60  7.99  0
cut k02_cta     $K 0.30  2.63  0
