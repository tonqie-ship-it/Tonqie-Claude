"""The creator's own edit (v.mov, already cut): split it at its shot changes into video-only pieces in _footage/
(1080x1920, 30 fps), and its sound, whole and unbroken, into _vo/voice.wav with the voice chain.
Usage: python3 cut.py <folder with v.mov> [piece ids to re-cut]"""
import json, subprocess, sys
RAW = sys.argv[1]
ONLY = set(sys.argv[2:])
D = __file__.rsplit("/", 1)[0]
cuts = json.load(open(f"{D}/cuts.json"))
procs = []
for k, pcs in cuts.items():
    for j, (f, a, b) in enumerate(pcs):
        if ONLY and f"{k}_{j}" not in ONLY:
            continue
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-i", f"{RAW}/{f}.mov", "-t", str(round(b - a, 4)), "-an",
               "-vf", "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-g", "15",
               "-movflags", "+faststart", f"{D}/_footage/{k}_{j}.mp4"]
        procs.append(subprocess.Popen(cmd))
        if len(procs) >= 3:
            procs.pop(0).wait()
for p in procs: p.wait()
if not ONLY:
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{RAW}/v.mov", "-vn",
                    "-af", "highpass=f=90,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=5dB,alimiter=limit=0.89",
                    "-ar", "48000", "-ac", "2", f"{D}/_vo/voice.wav"], check=True)
print("done")
