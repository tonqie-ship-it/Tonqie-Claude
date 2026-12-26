"""audio.py <folder klip> <suara.mp3> <keluar.wav>: suara + bunyi air asal setiap syot (perlahan di bawah suara)"""
import subprocess, sys
from edl import *
SRC, VO, OUT = sys.argv[1:4]; F = .12
names = sorted({s[2] for s in SHOTS}); inp = []; fc = []; lab = []
for i, s in enumerate(SHOTS):
    d = s[1] - s[0] + F; a = s[3] - (d if s[4] < 0 else 0); sp = abs(s[4]); n = d * sp
    inp += ["-ss", f"{max(0, a):.3f}", "-t", f"{n:.3f}", "-i", f"{SRC}/{s[2]}.mp4"]
    fc.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=90" + (f",atempo={sp}" if sp != 1 else "") +
              f",volume={s[8] + 1}dB,afade=t=in:d={F},afade=t=out:st={d-F:.3f}:d={F},adelay={round(s[0]*1000)}:all=1[a{i}]"); lab.append(f"[a{i}]")
n = len(SHOTS); inp += ["-i", VO]
fc.append("".join(lab) + f"amix=inputs={n}:normalize=0:duration=longest,volume=0.8[amb]")
fc.append(f"[{n}:a]aresample=48000,highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=12:release=160:makeup=1.5,aformat=channel_layouts=stereo,apad,atrim=0:{TOTAL},asplit[vo][sc]")
fc.append("[amb][sc]sidechaincompress=threshold=0.03:ratio=3:attack=60:release=450[duck]")
fc.append(f"[vo][duck]amix=inputs=2:normalize=0:duration=first,afade=t=out:st={TOTAL-.7:.2f}:d=0.7,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[o]", "-t", str(TOTAL), OUT], check=True)
