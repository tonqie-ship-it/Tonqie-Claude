#!/usr/bin/env python3
"""The user's own cut (27.6 s) with their voice-over how-to put in after "cara guna pun memang senang sangat"; each picture follows the sentence. 1080x1920, 30 fps.
Usage: python3 -I tools/cut.py <1231.mp4> <folder with the upscaled kitchen parts, 1.mp4 ... J.mp4> <cut.mp4> <folder with the first takes d f g.mov>
       python3 -I tools/cut.py <1231.mp4> <voice-over file> <voice.wav> voice"""
import re, subprocess, sys, os
SRC, DEMO, OUT = sys.argv[1:4]
SPLIT, END, LEAD = 616, 829, 9                          # frames of the user's cut; the voice-over starts LEAD frames into the how-to
P = [  # clip, start (s), frames, crop; kitchen parts are ready made, first takes (.mov, 60 fps) play at half speed
    ("A", 0, 132), ("B", 0, 98), ("7", 0, 92), ("f.mov", 23.1, 85), ("1", 0, 63), ("F", 0, 193), ("G", 0, 137), ("2", 0, 62), ("8", 0, 112), ("J", 0, 110),
    ("3", 0, 100), ("4", 0, 100), ("2", 62 / 30, 79), ("g.mov", 23.4, 139), ("d.mov", 11.0, 138, "crop=iw/2:ih/2:iw*0.3:ih*0.212,")]
HOW = sum(p[2] for p in P); TOTAL = END + HOW
if __name__ == "__main__":
    ff = lambda *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)
    if "voice" in sys.argv:
        def lev(f):
            r = subprocess.run(["ffmpeg", "-nostdin", "-i", f, "-vn", "-af", "highpass=f=85,ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
            l = float(re.findall(r"I: +(-?[\d.]+) LUFS", r)[-1]); print("LUFS", l); return f"aresample=48000,aformat=channel_layouts=stereo,highpass=f=85,volume={-17.5 - l:.2f}dB,acompressor=threshold=-16dB:ratio=2.5:attack=5:release=120:makeup=1.3,alimiter=limit=0.8:level=false"
        s = SPLIT / 30; e = (END - SPLIT) / 30; h = HOW / 30; d = LEAD * 1000 // 30
        ff("-i", SRC, "-i", DEMO, "-vn", "-filter_complex", f"[0:a]{lev(SRC)},asplit[a][b];[1:a]{lev(DEMO)},adelay={d}|{d},apad,atrim=0:{h:.6f},afade=t=in:st={d / 1000}:d=0.02,afade=t=out:st={h - 0.05:.4f}:d=0.05[v];"
           f"[a]atrim=0:{s:.6f},afade=t=in:d=0.02,afade=t=out:st={s - 0.05:.4f}:d=0.05[x];[b]atrim={s:.6f},asetpts=PTS-STARTPTS,apad,atrim=0:{e:.6f},afade=t=in:d=0.03,afade=t=out:st={e - 0.05:.4f}:d=0.05[y];[x][v][y]concat=n=3:v=0:a=1", "-t", f"{TOTAL / 30:.6f}", OUT); sys.exit()
    T = OUT + ".parts"; os.makedirs(T, exist_ok=True)
    X = ["-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", "-g", "15", "-pix_fmt", "yuv420p", "-r", "30", "-video_track_timescale", "15360", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
    L = [("t0", SRC, "0", SPLIT, "")]
    for i, (c, ss, n, *cr) in enumerate(P):
        mov = c.endswith("mov"); L.append((f"d{i:02}", f"{sys.argv[4]}/{c}" if mov else f"{DEMO}/{c}.mp4", f"{ss:.4f}", n, ("fps=60,setpts=N/30/TB," if mov else "") + "".join(cr)))
    L.append(("t1", SRC, f"{SPLIT / 30 - 0.01:.4f}", END - SPLIT, ""))
    for k, f, ss, n, vf in L:
        ff("-ss", ss, "-i", f, "-vf", vf + "scale=1080:1920:flags=lanczos+accurate_rnd", "-frames:v", str(n), *X, f"{T}/{k}.mp4")
        c = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f"{T}/{k}.mp4"], capture_output=True, text=True).stdout.strip().strip(",")); assert c == n, (k, c, n)
    open(f"{T}/l.txt", "w").write("".join(f"file '{k}.mp4'\n" for k, *_ in L)); ff("-f", "concat", "-safe", "0", "-i", f"{T}/l.txt", "-c", "copy", OUT); print("done", TOTAL)
