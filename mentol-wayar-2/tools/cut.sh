#!/bin/bash
# RES=2160:3840 tools/cut.sh cuts at full 4K (render with --resolution portrait-4k).
# A-roll from the talking clip (voice kept, cleaned and levelled) and muted B-roll from the second clip (both 2160x3840 30p, SDR BT.709).
# The A clip shows only her sleeve from 11.4 to 36.5 s (voice carries on), so B-roll covers all of that stretch.
S=/tmp/claude-0/s/374207696616/scratchpad/f13/src
O="$(cd "$(dirname "$0")/.." && pwd)/assets/footage"
cut() { n=$1; f=$2; ss=$3; to=$4; aud=$5; sp=${6:-1}   # sp < 1 = slow motion (B-roll only)
  d=$(python3 -c "print(round($to-$ss,3))")
  if [ "$aud" = 1 ]; then A="-af highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=4dB,alimiter=limit=0.89,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print(round($d-0.035,3))"):d=0.035 -c:a aac -b:a 192k -ar 48000"; else A="-an"; fi
  V="scale=${RES:-1080:1920}:flags=lanczos"   # RES=2160:3840 tools/cut.sh for the 4K render
  [ "$sp" != 1 ] && V="$V,setpts=PTS/$sp,framerate=fps=30"
  ffmpeg -nostdin -v error -y -ss $ss -t $d -i $S/$f.mp4 -vf "$V,fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 $A -movflags +faststart $O/$n.mp4
  echo "$n $(ffprobe -v error -show_entries format=duration -of csv=p=0 $O/$n.mp4)"
}
cut c01_hook    a  0.35  5.50 1
cut c02_wiring  a  6.45 36.45 1
cut c03_suis    a 36.75 45.38 1
cut c04_cta     a 45.40 58.40 1
cut b01_gelap   b 28.82 29.92 0 0.5
cut b02_halaman b 33.28 34.36 0 0.5
cut b03_socket  b 17.60 20.75 0
cut b04_plug    b  0.10  3.45 0
cut b05_terang  b  3.50  7.20 0
cut b06_wayar   b 13.50 17.55 0
cut b07_nyala   b 20.80 23.70 0
cut b08_tiang   b 29.93 31.78 0
cut b09_malam   b 31.80 33.25 0 0.85
cut b10_suis    b 26.62 28.78 0 0.74
cut b11_cahaya  b 50.75 52.60 0
