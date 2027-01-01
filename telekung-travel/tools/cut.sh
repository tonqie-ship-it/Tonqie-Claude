#!/bin/bash
# Telekung travel in a small pouch (opens on her catching the tossed pouch, w12 2.1-3.0): twelve DJI takes (60p HEVC 1728x3072), cut to 30p 1080x1920, muted; her voice is one continuous track
# from the same ranges. Order: hook "korang teka dalam beg kecil ni ada apa?", "telekung satu set", the problem (a normal telekung takes space,
# gets left behind), the product (palm-sized, 230 g, hook), material, border, anti-terbang, CTA. Left out: the repeated "bahagian muka pula
# awning dia ni", the dangling "lepas tu..", the first try of "boleh dapatkan telekung daripada.." in w01 (2.3-4.9, she restarts it), and pauses. w02 (into the handbag) and w03 (fabric, folding) have no usable speech: cutaways only,
# each over her voice, and each covers a cut inside one take so the picture does not jump. No colour grade. Times are source seconds.
S=/tmp/claude-0/s/374207696616/scratchpad/f19/src
W01=$S/w01_154705.mov; W02=$S/w02_154743.mov; W03=$S/w03_154808.mov; W04=$S/w04_154925.mov; W05=$S/w05_154947a.mov; W06=$S/w06_154947b.mov
W07=$S/w07_155152a.mov; W08=$S/w08_155152b.mov; W09=$S/w09_155301a.mov; W10=$S/w10_155301b.mov; W11=$S/w11_155353.mov; W12=$S/w12_155439.mov
D="$(cd "$(dirname "$0")/.." && pwd)/assets"
cut() { n=$1; src=$2; a=$3; b=$4   # seconds
  t=$(python3 -c "print(f'{$b-$a:.6f}')"); nf=$(python3 -c "print(round(($b-$a)*30))")
  ffmpeg -nostdin -v error -y -ss $a -i $src -t $t -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -frames:v $nf -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart $D/footage/$n.mp4
  echo "$n $a $t $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 $D/footage/$n.mp4)/$nf"
}
fast() { n=$1; src=$2; a=$3; b=$4; d=$5   # source a..b squeezed into d seconds (timelapse)
  f=$(python3 -c "print(f'{($b-$a)/$d:.6f}')"); nf=$(python3 -c "print(round($d*30))")
  ffmpeg -nostdin -v error -y -ss $a -t $(python3 -c "print($b-$a)") -i $src -vf "setpts=(PTS-STARTPTS)/$f,scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -frames:v $nf -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart $D/footage/$n.mp4
  echo "$n ${f}x $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 $D/footage/$n.mp4)/$nf"
}
# talking clips, in order: name src in out
TALK="c01_hook W12 2.1 5.966667
c02_set W11 1.3 5.2
c03_ruang W09 0.3 6.1
c04_tinggal W10 0.3 3.266667
c05_nour W07 0.6 4.866667
c06_tapak W07 5.9 8.5
c07_ringan W08 0.7 6.766667
c08_material W05 0.366667 7.466667
c09_lycra W05 11.733333 14.866667
c10_border W06 0.6 5.466667
c11_terbang W04 0.933333 3.666667
c12_cari W01 0.0 2.3
c13_cta W01 4.9 10.7"
if [ -z "$ONLY_VOICE" ]; then
while read n s a b; do cut $n ${!s} $a $b; done <<< "$TALK"
# cutaways (muted, over her voice)
cut x1_handbag $W02 1.0 3.5     # pouch goes into a handbag, over the join c05/c06 ("besar tapak tangan je")
fast x3_lipat  $W03 12.0 44.0 3.6   # the whole fold into the pouch at ~8.9x, over the join c12/c13 ("boleh dapatkan telekung ...")
cut x4_zip     $W02 4.5 7.0     # zipping the handbag shut, over "makan ruang ... tak muat" (spare)
fi
# voice clean-up: RNNoise speech denoiser (mix 0.85; the room is quieter than the towel video's rain), compressor, +6.5 dB.
RNN=/tmp/claude-0/s/374207696616/scratchpad/f18/sh.rnnn
[ -f $RNN ] || curl -sSL -o $RNN https://raw.githubusercontent.com/GregorR/rnnoise-models/master/somnolent-hogwash-2018-09-01/sh.rnnn
# voice (ONLY_VOICE=1 skips the picture; VCHAIN / VOUT override the clean-up chain and output for tests)
IN=""; FC=""; L=""; i=0
while read n s a b; do IN="$IN -i ${!s}"; FC="$FC[$i:a]atrim=$a:$b,asetpts=N/SR/TB,afade=t=in:d=0.015,afade=t=out:st=$(python3 -c "print(f'{$b-$a-0.015:.6f}')"):d=0.015[a$i];"; L="$L[a$i]"; i=$((i+1)); done <<< "$TALK"
ffmpeg -nostdin -v error -y $IN -vn -filter_complex "${FC}${L}concat=n=$i:v=0:a=1,${VCHAIN:-highpass=f=80,arnndn=m=$RNN:mix=0.85,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80,volume=6.5dB,alimiter=limit=0.84},aresample=48000" -ac 2 ${VOUT:-$D/voice/voice.wav} && echo "voice $(ffprobe -v error -show_entries format=duration -of csv=p=0 ${VOUT:-$D/voice/voice.wav})"
