#!/usr/bin/env python3
"""The user's own cut (27.6 s) with the kitchen how-to put in after "cara guna pun memang senang sangat". 1080x1920, 30 fps.
Usage: python3 -I tools/cut.py <1231.mp4> <folder with 1.mp4 ... 9.mp4, the upscaled how-to parts> <cut.mp4>   (picture)
       python3 -I tools/cut.py <1231.mp4> - <voice.wav> voice   (their sound at an even level; silent during the how-to, for their own script)"""
import re, subprocess, sys, os
SRC, DEMO, OUT = sys.argv[1:4]
SPLIT, END = 616, 829                                  # frames of the user's cut
PARTS = [198, 204, 120, 168, 72, 120, 252, 180, 60]    # how-to: picit (4), the other sink, ratakan (3), the finished corner at half speed
HOW = sum(PARTS); TOTAL = END + HOW
if __name__ == "__main__":
    ff = lambda *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)
    if "voice" in sys.argv:
        r = subprocess.run(["ffmpeg", "-nostdin", "-i", SRC, "-vn", "-af", "highpass=f=85,ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        l = float(re.findall(r"I: +(-?[\d.]+) LUFS", r)[-1]); g = -17.5 - l; print("LUFS", l, "gain", round(g, 1)); s = SPLIT / 30; e = (END - SPLIT) / 30
        ff("-i", SRC, "-vn", "-filter_complex", f"[0:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=85,volume={g:.2f}dB,acompressor=threshold=-16dB:ratio=2.5:attack=5:release=120:makeup=1.3,alimiter=limit=0.8:level=false,asplit[a][b];"
           f"[a]atrim=0:{s:.6f},afade=t=in:d=0.02,afade=t=out:st={s - 0.05:.4f}:d=0.05,apad=pad_dur={HOW / 30:.6f}[x];[b]atrim={s:.6f},asetpts=PTS-STARTPTS,apad,atrim=0:{e:.6f},afade=t=in:d=0.03,afade=t=out:st={e - 0.05:.4f}:d=0.05[y];[x][y]concat=n=2:v=0:a=1", "-t", f"{TOTAL / 30:.6f}", OUT); sys.exit()
    T = OUT + ".parts"; os.makedirs(T, exist_ok=True)
    X = ["-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", "-g", "15", "-pix_fmt", "yuv420p", "-r", "30", "-video_track_timescale", "15360", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
    L = [("t0", SRC, "0", SPLIT)] + [(f"d{i + 1}", f"{DEMO}/{i + 1}.mp4", "0", n) for i, n in enumerate(PARTS)] + [("t1", SRC, f"{SPLIT / 30 - 0.01:.4f}", END - SPLIT)]
    for k, f, ss, n in L:
        ff("-ss", ss, "-i", f, "-vf", "scale=1080:1920:flags=lanczos+accurate_rnd", "-frames:v", str(n), *X, f"{T}/{k}.mp4")
        c = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f"{T}/{k}.mp4"], capture_output=True, text=True).stdout.strip().strip(",")); assert c == n, (k, c, n)
    open(f"{T}/l.txt", "w").write("".join(f"file '{k}.mp4'\n" for k, *_ in L)); ff("-f", "concat", "-safe", "0", "-i", f"{T}/l.txt", "-c", "copy", OUT); print("done", TOTAL)
