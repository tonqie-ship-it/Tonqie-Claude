#!/bin/bash
# The footage arrives already cut (talking in the car, then hands covering books on a table, then talking again), her voice running over every shot.
# The picture is split at those cuts (muted, frame-exact). Removed: 0.6 s of silence after "saiz L" (source 15.33-15.97) and the silent tail after 56.3 s.
# The voice is one continuous track with the same gap taken out (timestamps reset before the fades, so the fade times are output times).
S=/tmp/claude-0/s/374207696616/scratchpad/f16/src/src.mp4
D="$(cd "$(dirname "$0")/.." && pwd)/assets"
cut() { n=$1; a=$2; b=$3   # frame numbers at 30 fps
  ss=$(python3 -c "print(f'{$a/30:.6f}')"); t=$(python3 -c "print(f'{($b-$a)/30:.6f}')")
  ffmpeg -nostdin -v error -y -ss $ss -i $S -t $t -vf "scale=${RES:-1080:1920}:flags=lanczos,fps=30,format=yuv420p" -frames:v $(($b-$a)) -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart $D/footage/$n.mp4
  echo "$n $ss $t $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 $D/footage/$n.mp4)"
}
cut c01_hook         0  460
cut c02_sekolah    479  753
cut c03_kecil      753  857
cut c04_sederhana  857  923
cut c05_teks       923  974
cut c06_a4         974 1118
cut c07_biasa     1118 1187
cut c08_koyak     1187 1211
cut c09_tampal    1211 1267
cut c10_lekat     1267 1300
cut c11_kemas     1300 1382
cut c12_tebal     1382 1403
cut c13_nama      1403 1477
cut c14_cta       1477 1689
ffmpeg -nostdin -v error -y -i $S -vn -filter_complex "[0:a]atrim=0:15.333333,asetpts=N/SR/TB,afade=t=out:st=15.313333:d=0.02[a];[0:a]atrim=15.966667:56.3,asetpts=N/SR/TB,afade=t=in:d=0.02,afade=t=out:st=40.2:d=0.13[b];[a][b]concat=n=2:v=0:a=1,highpass=f=70,volume=-1.5dB,alimiter=limit=0.84,aresample=48000" -ac 2 $D/voice/voice.wav && echo "voice $(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/voice/voice.wav)"
