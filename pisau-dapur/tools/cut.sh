#!/bin/bash
# The footage arrives already cut (talking head, knife close-ups, chicken cutting). The picture is split only at those cuts (muted, frame-exact);
# the only thing removed is a 0.73 s silent stretch in the chicken shot (source 21.10-21.83, just before "daging"). The voice is one continuous track with the same gap removed.
S=/tmp/claude-0/s/374207696616/scratchpad/f14/src/src.mp4
D="$(cd "$(dirname "$0")/.." && pwd)/assets"
cut() { n=$1; a=$2; b=$3   # frame numbers at 30 fps
  ss=$(python3 -c "print(f'{$a/30:.6f}')"); t=$(python3 -c "print(f'{($b-$a)/30:.6f}')")
  ffmpeg -nostdin -v error -y -ss $ss -i $S -t $t -vf "scale=${RES:-1080:1920}:flags=lanczos,fps=30,format=yuv420p" -frames:v $(($b-$a)) -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart $D/footage/$n.mp4
  echo "$n $ss $t $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 $D/footage/$n.mp4)"
}
cut c01_hook     0   94
cut c02_masak   94  317
cut c03_mata   317  511
cut c04_ayam   511  633
cut c05_ayam2  655  780
cut c06_dapur  780  905
cut c07_pisau  905  958
cut c08_pesan  958 1385
cut c09_cta   1385 1736
ffmpeg -nostdin -v error -y -i $S -vn -filter_complex "[0:a]atrim=0:21.1,afade=t=out:st=21.08:d=0.02,asetpts=N/SR/TB[a];[0:a]atrim=21.833333:57.866667,afade=t=in:d=0.02,asetpts=N/SR/TB[b];[a][b]concat=n=2:v=0:a=1,highpass=f=70,volume=-1.5dB,alimiter=limit=0.84,aresample=48000" -ac 2 $D/voice/voice.wav && echo "voice $(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/voice/voice.wav)"
