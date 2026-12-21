#!/bin/bash
# Source is iPhone HDR (HLG / BT.2020, 10-bit): tonemapped to SDR BT.709 here, else the renderer shows it dark and yellow.
# Beg organizer cuts from copy_91A0ECAB-1121-4633-ABBC-B9A902A4E6DA.MOV (720x1280 HEVC, 53.8 s, no voice). All muted.
SRC=/tmp/claude-0/s/374207696616/scratchpad/f5/src.MOV
O=$(cd "$(dirname "$0")/.." && pwd)/assets/footage
cut() { n=$1; ss=$2; to=$3
  d=$(python3 -c "print(round($to-$ss,3))")
  ffmpeg -nostdin -v error -y -ss $ss -i $SRC -t $d -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,fps=30" -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -an -movflags +faststart $O/$n.mp4
  echo "$n $d"
}
cut s01_hook    47.80 50.40
cut s02_kotak    0.50  2.90
cut s03_keluar   7.00 10.60
cut s04_buka    10.60 13.80
cut s05_poket   14.00 16.60
cut s06_ubat    17.60 21.60
cut s07_pouch   25.40 30.20
cut s08_isi     31.00 34.20
cut s09_penuh   35.00 37.40
cut s10_zip     39.40 44.20
cut s11_bawa    50.45 52.40
