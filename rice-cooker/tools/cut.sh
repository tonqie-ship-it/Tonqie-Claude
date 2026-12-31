#!/bin/bash
# Rice cooker: one talking take (a1, 66 s, 60p) + five B-roll takes (fish in banana leaf cooked in the same pot). All cut to 30p 1080x1920, muted.
# Kept from a1: hook, "yang ni boleh korang consider", "saiz dia pun besar juga, korang boleh buat pilihan 3 liter dan 4 liter. Dia ada 2 pilihan
# warna", and a short CTA. Removed (user): "lagi satu kan kalau korang tengok pemegang dia ... senang nak pegang" (25.2-31.6) and the CTA's
# "memang rugi sangat tak grab, sebab sekarang tengah promo kau-kau tau" (50.6-56.53); also the repeated "sebab kalau korang tengok kan"
# and the off-script stretch (31.6-47.97 s).
# b6 (hands on the pot, her voice): the detail section between the handle and the CTA, picture and voice in sync; the silent pot move, the
# "1000 watt ... sorry" false start and the tail are left out. The voice is one continuous track from the same ranges;
# every B-roll shot plays over her voice (user: no silent B-roll). The B-roll takes have no usable speech. Times are source seconds (multiples of 1/30).
A=/tmp/claude-0/s/374207696616/scratchpad/f17/src/a1_122039.mov
B=/tmp/claude-0/s/374207696616/scratchpad/f17/br
N=/tmp/claude-0/s/374207696616/scratchpad/f17/br2/b6.mov   # second B-roll take, her voice explaining the details (added later)
D="$(cd "$(dirname "$0")/.." && pwd)/assets"
cut() { n=$1; src=$2; a=$3; b=$4   # seconds
  t=$(python3 -c "print(f'{$b-$a:.6f}')"); nf=$(python3 -c "print(round(($b-$a)*30))")
  ffmpeg -nostdin -v error -y -ss $a -i $src -t $t -vf "scale=${RES:-1080:1920}:flags=lanczos,fps=30,format=yuv420p" -frames:v $nf -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart $D/footage/$n.mp4
  echo "$n $a $t $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 $D/footage/$n.mp4)/$nf"
}
cut c01_hook      $A  0.0      6.3
cut c02_cari      $A  6.6     12.3
cut c03_saiz      $A 15.7     25.2
cut d1_tertarik   $N  2.833333  7.766667
cut d2_micro      $N  7.833333 13.0
cut d3_penutup    $N 13.466667 17.6
cut d4_kaca       $N 22.133333 25.466667
cut d5_tahap      $N 26.0      30.0
cut d6_satu       $N 31.0      33.6
cut d7_watt       $N 43.333333 48.6
cut d8_sesuai     $N 49.5      53.2
cut m1_ikan       $B/b1_133610.mov 18.2 20.2
cut m2_daun       $B/b1_133610.mov 21.5 23.0
cut m3_tutup      $B/b2_133645.mov  9.2 10.7
cut m4_wap        $B/b4_133755.mov  4.5  5.5
cut m5_buka       $B/b5_133804.mov  4.4  6.4
cut c05_grab      $A 47.966667 50.6
cut c06_murah     $A 56.533333 59.5
cut c07_cta       $A 59.933333 65.0
cut x1_masak      $B/b3_133746.mov  2.0  4.0
cut x2_pemegang   $B/b2_133645.mov  3.8  6.3
cut x3_sudu       $B/b5_133804.mov  9.0 11.5
cut x4_masak      $B/b5_133804.mov  7.0  9.0
seg() { echo "[0:a]atrim=$1:$2,asetpts=N/SR/TB,afade=t=in:d=0.015,afade=t=out:st=$(python3 -c "print(f'{$2-$1-0.015:.6f}')"):d=0.015[$3];"; }
FC="$(seg 0.0 6.3 a1)$(seg 6.6 12.3 a2)$(seg 15.7 25.2 a3)"
FD="$(seg 2.833333 7.766667 d1 | sed 's/0:a/1:a/')$(seg 7.833333 13.0 d2 | sed 's/0:a/1:a/')$(seg 13.466667 17.6 d3 | sed 's/0:a/1:a/')$(seg 22.133333 25.466667 d4 | sed 's/0:a/1:a/')$(seg 26.0 30.0 d5 | sed 's/0:a/1:a/')$(seg 31.0 33.6 d6 | sed 's/0:a/1:a/')$(seg 43.333333 48.6 d7 | sed 's/0:a/1:a/')$(seg 49.5 53.2 d8 | sed 's/0:a/1:a/')"
FE="$(seg 47.966667 50.6 a5)$(seg 56.533333 59.5 a6)$(seg 59.933333 65.0 a7)"
ffmpeg -nostdin -v error -y -i $A -i $N -vn -filter_complex "${FC}${FD}${FE}[a1][a2][a3][d1][d2][d3][d4][d5][d6][d7][d8][a5][a6][a7]concat=n=14:v=0:a=1,highpass=f=70,alimiter=limit=0.84,aresample=48000" -ac 2 $D/voice/voice.wav && echo "voice $(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/voice/voice.wav)"
