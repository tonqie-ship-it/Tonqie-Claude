#!/bin/bash
# Tuala mandi coral fleece: five talking takes (60p HEVC 1728x3072), cut to 30p 1080x1920, muted; her voice is one continuous track from the
# same ranges. Order: the absorbency test as the hook (v1 "seller cakap super absorbent ... jom kita tes", v3 wipe the wet chair, v4 wipe the
# wet hand), then size and fit (v2), then tips, thickness, promo and CTA (v5). Left out: v2 "ya ini korang" false start and its second take of
# "letak di atas dada ... lutut" (v2 2.0-17.43 stays one shot: a cut at its 0.7 s pause jumped, user: "sangkut"), v5 filler "ya ini kan", and pauses. No colour grade: the user wants the original colours.
# Times are source seconds (multiples of 1/30).
S=/tmp/claude-0/s/374207696616/scratchpad/f18/src
V1=$S/v1_153916.mov; V2=$S/v2_153924.mov; V3=$S/v3_154013.mov; V4=$S/v4_154022.mov; V5=$S/v5_154033.mov
D="$(cd "$(dirname "$0")/.." && pwd)/assets"
cut() { n=$1; src=$2; a=$3; b=$4   # seconds
  t=$(python3 -c "print(f'{$b-$a:.6f}')"); nf=$(python3 -c "print(round(($b-$a)*30))")
  ffmpeg -nostdin -v error -y -ss $a -i $src -t $t -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" -frames:v $nf -c:v libx264 -preset medium -crf 18 -g 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an -movflags +faststart $D/footage/$n.mp4
  echo "$n $a $t $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 $D/footage/$n.mp4)/$nf"
}
# talking clips, in order: name src in out
TALK="c01_hook V1 0.0 6.8
c02_kerusi V3 0.0 3.466667
c03_kering V3 4.733333 7.966667
c04_tangan V4 0.0 4.666667
c05_keringtgn V4 8.6 11.566667
c06_saiz V2 2.0 17.433333
c08_dada V2 17.7 20.9
c09_tips V5 0.9 4.466667
c10_basuh V5 5.966667 8.766667
c11_sangkut V5 9.266667 14.3
c12_tebal V5 15.966667 20.566667
c13_promo V5 21.066667 26.4
c14_cta V5 26.966667 32.033333"
if [ -z "$ONLY_VOICE" ]; then
while read n s a b; do cut $n ${!s} $a $b; done <<< "$TALK"
# cutaways (muted, over her voice)
cut x2_tekstur $V4 6.0 8.0          # close-up of the pile, over "tebal sangat tak, nipis sangat pun tak"
cut x3_bentang $V5 10.0 12.0        # towel held open, over the promo
fi
# voice clean-up (user: "cleankan sound suara"): RNNoise speech denoiser takes out the rain; pauses went from -39 to -47 dB RMS, speech kept at
# -14 LUFS, and a re-transcription heard the words at least as clearly. Model: GregorR/rnnoise-models, somnolent-hogwash (sh.rnnn), downloaded here.
RNN=/tmp/claude-0/s/374207696616/scratchpad/f18/sh.rnnn
[ -f $RNN ] || curl -sSL -o $RNN https://raw.githubusercontent.com/GregorR/rnnoise-models/master/somnolent-hogwash-2018-09-01/sh.rnnn
# voice (ONLY_VOICE=1 skips the picture; VCHAIN / VOUT override the clean-up chain and output for tests)
IN=""; FC=""; L=""; i=0
while read n s a b; do IN="$IN -i ${!s}"; FC="$FC[$i:a]atrim=$a:$b,asetpts=N/SR/TB,afade=t=in:d=0.015,afade=t=out:st=$(python3 -c "print(f'{$b-$a-0.015:.6f}')"):d=0.015[a$i];"; L="$L[a$i]"; i=$((i+1)); done <<< "$TALK"
ffmpeg -nostdin -v error -y $IN -vn -filter_complex "${FC}${L}concat=n=$i:v=0:a=1,${VCHAIN:-highpass=f=90,arnndn=m=$RNN:mix=1,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80,volume=5dB,alimiter=limit=0.84},aresample=48000" -ac 2 ${VOUT:-$D/voice/voice.wav} && echo "voice $(ffprobe -v error -show_entries format=duration -of csv=p=0 ${VOUT:-$D/voice/voice.wav})"
