"""Cut every piece in cuts.json from the raw clip (Drive folder, one 95 s file) into _footage/: 1080x1920, 30 fps.
Source 8.6-42.4 s is a landscape clip letterboxed in the vertical frame (1080x608 at y=656): those pieces are cropped
to a full-frame 9:16 window (342x608, centred on the action per segment, LANDX) and scaled up with a light sharpen.
No voice in the footage: hands / fan sounds only, kept as a low ambient layer.
Usage: python3 cut.py <folder with v.mp4> [piece ids to re-cut, e.g. cta_1]"""
import json, subprocess, sys
RAW = sys.argv[1]
ONLY = set(sys.argv[2:])
cuts = json.load(open(__file__.rsplit("/", 1)[0] + "/cuts.json"))
O = __file__.rsplit("/", 1)[0] + "/_footage"
LAND = (8.6, 42.4)
LANDX = {"buka": 529, "filter": 469, "dalam": 509, "pasang": 479, "panel": 439}  # crop left edge in the 1080 frame
jobs = []
for k, pcs in cuts.items():
    for j, (f, a, b) in enumerate(pcs):
        if ONLY and f"{k}_{j}" not in ONLY:
            continue
        d = round(b - a, 3)
        af = f"highpass=f=80,afftdn=nf=-30,acompressor=threshold=-26dB:ratio=2.5:attack=5:release=120,alimiter=limit=0.6,afade=t=in:d=0.08,afade=t=out:st={round(d-0.1,3)}:d=0.1"
        if LAND[0] <= a and b <= LAND[1]:
            vf = ["-vf", f"crop=342:608:{LANDX[k]}:656,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0,fps=30,format=yuv420p"]
        else:
            vf = ["-vf", "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p"]
        jobs.append(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-i", f"{RAW}/{f}.mp4", "-t", str(d), *vf,
                     "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-g", "15",
                     "-af", af, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", f"{O}/{k}_{j}.mp4"])
procs = []
for cmd in jobs:
    procs.append(subprocess.Popen(cmd))
    if len(procs) >= 3:
        procs.pop(0).wait()
for p in procs: p.wait()
print(len(jobs), "pieces")
