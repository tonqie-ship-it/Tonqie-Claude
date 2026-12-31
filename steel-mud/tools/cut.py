#!/usr/bin/env python3
"""The cut: seven Drive clips -> one 2160x3840 30 fps picture (no grade) and one voice track.
Usage: python3 -I tools/cut.py <folder with a.mp4 b.mp4 c.mp4 d.mov e.mov f.mov g.mov> <folder with the upscaled demo parts> <out.mp4> [voice]
PIC: first frame, clip, source time. Demo parts (a, b, c) were 464-720 px wide; they come upscaled (Real-ESRGAN general x4v3) as <first frame>.mp4"""
import subprocess, sys, os
SRC, DEMO, OUT = sys.argv[1:4]
TOTAL = 1691
PIC = [(0, "f", 0.24), (36, "a", 0.3), (89, "f", 3.2067), (138, "f", 5.02), (204, "f", 10.38), (314, "g", 0.04), (407, "g", 3.55), (496, "f", 21.62), (592, "f", 25.36),
    (697, "d", 0.0), (758, "c", 11.5), (818, "c", 89), (878, "g", 6.74), (964, "b", 3), (1004, "c", 25), (1057, "c", 98.5), (1094, "g", 22.66), (1165, "e", 3.28),
    (1262, "e", 6.86), (1386, "e", 21.16), (1453, "d", 5.76)]
VOICE = [(0, 138, "f", 0.24, 0), (138, 204, "f", 5.02, 0), (204, 314, "f", 10.38, 0), (314, 407, "g", 0.04, 0), (407, 496, "g", 3.55, 0), (496, 592, "f", 21.62, 0), (592, 697, "f", 25.36, 0),
    (697, 758, "d", 0.0, 0), (758, 818, "c", 11.5, 1), (818, 878, "c", 89, 1), (878, 1094, "g", 6.74, 0), (1094, 1165, "g", 22.66, 0), (1165, 1262, "e", 3.28, 0), (1262, 1386, "e", 6.86, 0),
    (1386, 1453, "e", 21.16, 0), (1453, 1691, "d", 5.76, 0)]  # first, last frame, clip, source time, 1 = the demo's own room sound (quiet)
clip = lambda k: f"{SRC}/{k}." + ("mp4" if k in "abc" else "mov")
ff = lambda *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)
T = OUT + ".parts"; os.makedirs(T, exist_ok=True)
if "voice" in sys.argv:
    import re
    for i, (a, b, k, t, room) in enumerate(VOICE):
        d = (b - a) / 30; cut = ["-ss", f"{t:.4f}", "-t", f"{d:.4f}", "-i", clip(k), "-vn", "-ac", "2", "-ar", "48000"]
        base = "highpass=f=85" if not room else "highpass=f=120"
        r = subprocess.run(["ffmpeg", "-nostdin", *cut, "-af", base + ",ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        lufs = float(re.findall(r"I: +(-?[\d.]+) LUFS", r)[-1]); g = 12 if room else -17.5 - lufs
        print(i, k, t, "LUFS", lufs, "gain", round(g, 1))
        ff(*cut, "-af", f"{base},volume={g:.2f}dB" + ("" if room else ",acompressor=threshold=-16dB:ratio=2.5:attack=5:release=120:makeup=1.3") + f",alimiter=limit=0.8:level=false,apad,atrim=0:{d:.6f},afade=t=in:d=0.02,afade=t=out:st={d - 0.04:.4f}:d=0.04", f"{T}/{i:02}.wav")
    open(f"{T}/v.txt", "w").write("".join(f"file '{i:02}.wav'\n" for i in range(len(VOICE))))
    ff("-f", "concat", "-safe", "0", "-i", f"{T}/v.txt", "-c", "copy", OUT); sys.exit()
X = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-g", "15", "-pix_fmt", "yuv420p", "-r", "30", "-video_track_timescale", "15360", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
parts = []
for i, (a, k, t) in enumerate(PIC):
    n = (PIC + [(TOTAL,)])[i + 1][0] - a; o = f"{T}/{a}_{k}_{t}_{n}.mp4"; parts.append(o)
    if os.path.exists(o): continue  # made before from the same clip and time
    if k in "abc": ff("-i", f"{DEMO}/{a}.mp4", "-frames:v", str(n), "-an", *X, o)
    else: ff("-ss", f"{t:.4f}", "-i", clip(k), "-an", "-vf", "fps=30,scale=2160:3840:flags=lanczos", "-frames:v", str(n), *X, o)
    c = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", o], capture_output=True, text=True).stdout.strip().strip(",")); assert c == n, (a, c, n)
open(f"{T}/p.txt", "w").write("".join(f"file '{os.path.basename(o)}'\n" for o in parts))
ff("-f", "concat", "-safe", "0", "-i", f"{T}/p.txt", "-c", "copy", "-movflags", "+faststart", OUT); print("done")
