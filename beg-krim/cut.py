"""Cut every piece in cuts.json from the raw DJI clips (Drive folder) into _footage/: 1080x1920, 30 fps, ambient chain (no voice in this footage).
Usage: python3 cut.py <folder with the raw <id>.mov files> [piece ids to re-cut, e.g. cta75_1]"""
import json, subprocess, sys
RAW = sys.argv[1]
ONLY = set(sys.argv[2:])
cuts = json.load(open(__file__.rsplit("/", 1)[0] + "/cuts.json"))
O = __file__.rsplit("/", 1)[0] + "/_footage"
jobs = []
for k, pcs in cuts.items():
    for j, (f, a, b) in enumerate(pcs):
        if ONLY and f"{k}_{j}" not in ONLY:
            continue
        d = round(b - a, 3)
        af = f"highpass=f=80,afftdn=nf=-30,acompressor=threshold=-26dB:ratio=2.5:attack=5:release=120,volume=3dB,alimiter=limit=0.7,afade=t=in:d=0.08,afade=t=out:st={round(d-0.1,3)}:d=0.1"
        jobs.append(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-i", f"{RAW}/{f}.mov", "-t", str(d),
                     "-vf", "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-g", "15",
                     "-af", af, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", f"{O}/{k}_{j}.mp4"])
procs = []
for cmd in jobs:
    procs.append(subprocess.Popen(cmd))
    if len(procs) >= 3:
        procs.pop(0).wait()
for p in procs: p.wait()
print(len(jobs), "pieces")
