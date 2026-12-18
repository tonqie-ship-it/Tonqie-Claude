#!/bin/bash
# name src in out [audio=1|0]
R=/tmp/claude-0/s/534275981232/scratchpad/raw
O=/home/user/Tonqie-Claude/kipas-gantung/assets/footage
cut() { n=$1; src=$R/$2.MOV; ss=$3; to=$4; aud=$5
  d=$(python3 -c "print(round($to-$ss,3))")
  if [ "$aud" = 1 ]; then A="-af highpass=f=90,acompressor=threshold=-22dB:ratio=3:attack=5:release=120,volume=4dB,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print($d-0.04)"):d=0.04 -c:a aac -b:a 192k -ar 48000"; else A="-an"; fi
  ffmpeg -v error -y -ss $ss -i $src -t $d -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -c:v libx264 -preset medium -crf 18 -g 15 $A -movflags +faststart $O/$n.mp4
  echo "$n $d"
}
#cut s01_hook       B_224537 0.00   3.30  1
#cut s02_situasi    A_223940 16.45  23.15 1
#cut s03a_senam     A_223940 25.70  27.75 1
#cut s03b_rumah     A_223940 28.40  30.35 1
#cut s04_berpeluh   A_223940 30.65  34.55 1
#cut s05_aircool    A_223940 35.55  38.10 1
#cut s06_pakai      A_223940 0.60   6.10  1
cut s07a_kepit     A_223940 92.45  94.25 0
cut s07b_tepi      A_223940 97.85  101.70 0
#cut s08_cta       B_224537 3.58   7.30  1
#cut b01_closeup    A_223940 62.80  65.30 0
#cut b02_grill      A_223940 128.50 131.50 0
#cut b03_open       A_223940 123.00 126.00 0
#cut b04_lanyard    A_223940 134.00 137.00 0
