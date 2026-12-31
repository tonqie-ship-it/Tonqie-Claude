#!/bin/bash
# Rice cooker: one talking take (a1, 66 s, 60p) + five B-roll takes (fish in banana leaf cooked in the same pot). All cut to 30p 1080x1920, muted.
# Kept from a1: hook, "yang ni boleh korang consider", sizes, colours + handle, CTA. Removed: the repeated "sebab kalau korang tengok kan",
# the unfinished "lagi satu dia punya ni" and the off-script stretch (31.6-47.97 s). The voice is one track from the same ranges, with 8 s of
# silence where the B-roll montage plays. Times below are source seconds (multiples of 1/30).
A=/tmp/claude-0/s/374207696616/scratchpad/f17/src/a1_122039.mov
B=/tmp/claude-0/s/374207696616/scratchpad/f17/br
D="$(cd "$(dirname "$0")/.." && pwd)/assets"
cut() { n=$1; src=$2; a=$3; b=$4   # seconds
  t=$(python3 -c "print(f'{$b-$a:.6f}')"); nf=$(python3 -c "print(round(($b-$a)*30))")
  ffmpeg -nostdin -v error -y -ss $a -i $src -t $t -vf "scale=${RES:-1080:1920}:flags=lanczos,fps=30,format=yuv420p" -frames:v $nf -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart $D/footage/$n.mp4
  echo "$n $a $t $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 $D/footage/$n.mp4)/$nf"
}
cut c01_hook      $A  0.0      6.3
cut c02_cari      $A  6.6     12.3
cut c03_saiz      $A 15.7     23.5
cut c04_pegang    $A 23.566667 31.6
cut m1_ikan       $B/b1_133610.mov 18.2 20.2
cut m2_daun       $B/b1_133610.mov 21.5 23.0
cut m3_tutup      $B/b2_133645.mov  9.2 10.7
cut m4_wap        $B/b4_133755.mov  4.5  5.5
cut m5_buka       $B/b5_133804.mov  4.4  6.4
cut c05_cta       $A 47.966667 65.0
cut x1_masak      $B/b3_133746.mov  2.0  4.0
cut x2_pemegang   $B/b2_133645.mov  3.8  6.3
cut x3_sudu       $B/b5_133804.mov  9.0 11.5
seg() { echo "[0:a]atrim=$1:$2,asetpts=N/SR/TB,afade=t=in:d=0.015,afade=t=out:st=$(python3 -c "print(f'{$2-$1-0.015:.6f}')"):d=0.015[$3];"; }
FC="$(seg 0.0 6.3 a1)$(seg 6.6 12.3 a2)$(seg 15.7 23.5 a3)$(seg 23.566667 31.6 a4)anullsrc=r=48000:cl=mono,atrim=0:8,asetpts=N/SR/TB[gap];$(seg 47.966667 65.0 a5)"
ffmpeg -nostdin -v error -y -i $A -vn -filter_complex "${FC}[a1][a2][a3][a4][gap][a5]concat=n=6:v=0:a=1,highpass=f=70,alimiter=limit=0.84,aresample=48000" -ac 2 $D/voice/voice.wav && echo "voice $(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/voice/voice.wav)"
