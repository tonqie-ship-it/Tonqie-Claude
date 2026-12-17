"""Cut tightened A-roll beats and B-roll shots from the raw footage.
usage: python3 cut.py <raw_dir> <words.json> <out_project_dir> <plan.json>
Writes assets/*.mp4 and edl.json (beat-local word timings + internal jump-cut points)."""
import json, subprocess, sys, os, re
raw, words_path, proj, plan_path = sys.argv[1:5]
W = json.load(open(words_path)); plan = json.load(open(plan_path))
os.makedirs(f"{proj}/assets", exist_ok=True)
RAW = {k: f"{raw}/{k}.MOV" for k in W}
FIX = {"Elstif": "Elseve", "L": "L'Oréal", "'Oreal": ""}

def silences(clip, d=0.18):
    out = subprocess.run(["ffmpeg","-i",f"{raw}/{clip}.MOV","-af",f"silencedetect=n=-34dB:d={d}","-f","null","-"],capture_output=True,text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return list(zip(st, en + [1e9]*(len(st)-len(en))))
SIL = {}
PAD = float(os.environ.get("CUT_PAD", "0.04"))
def pieces(clip, t0, t1):
    if clip not in SIL: SIL[clip] = silences(clip)
    keep = [[t0, t1]]
    for s, e in SIL[clip]:
        s2, e2 = s + PAD, e - PAD
        if e2 - s2 < 0.12: continue
        nk = []
        for a, b in keep:
            if e2 <= a or s2 >= b: nk.append([a, b]); continue
            if s2 > a: nk.append([a, s2])
            if e2 < b: nk.append([e2, b])
        keep = nk
    return [p for p in keep if p[1] - p[0] > 0.12]

VF = "scale=" + os.environ.get("CONFORM", "1080:1920") + ":flags=lanczos,fps=30,format=yuv420p"
ENC = ["-c:v","libx264","-preset","medium","-crf","18","-g","30","-keyint_min","30","-sc_threshold","0","-movflags","+faststart"]
AF = "highpass=f=85,lowpass=f=14000,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7"
edl = {"beats": [], "broll": []}
for b in plan["beats"]:
    clip = b["clip"]; ps = pieces(clip, b["t0"], b["t1"])
    fc, ins = [], []
    for i, (a, z) in enumerate(ps):
        fc.append(f"[0:v]trim={a}:{z},setpts=PTS-STARTPTS,{VF}[v{i}];[0:a]atrim={a}:{z},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={z-a-0.015:.3f}:d=0.015[a{i}]")
        ins.append(f"[v{i}][a{i}]")
    fc.append("".join(ins) + f"concat=n={len(ps)}:v=1:a=1[vc][ac];[ac]{AF},aresample=48000[ao]")
    out = f"{proj}/assets/{b['id']}.mp4"
    if not os.path.exists(out): subprocess.run(["ffmpeg","-v","error","-y","-i",RAW[clip],"-filter_complex",";".join(fc),"-map","[vc]","-map","[ao]",*ENC,"-c:a","aac","-b:a","192k",out],check=True)
    dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out],capture_output=True,text=True).stdout)
    words, cuts, offs, off = [], [], [], 0.0
    for a, z in ps:
        if off > 0: cuts.append(round(off, 3))
        offs.append(off); off += z - a
    for w in W[clip]:
        if min(w["e"], b["t1"]) - max(w["s"], b["t0"]) < 0.5 * (w["e"] - w["s"]): continue
        ov = [max(0, min(w["e"], z) - max(w["s"], a)) for a, z in ps]
        k = max(range(len(ps)), key=lambda i: (ov[i], -min(abs(w["s"]-ps[i][1]), abs(w["e"]-ps[i][0]))))
        if ov[k] == 0:  # word fell inside a removed pause: snap to the nearest kept piece
            k = min(range(len(ps)), key=lambda i: min(abs(w["s"]-ps[i][1]), abs(w["e"]-ps[i][0])))
        a, z = ps[k]
        t = w["w"].strip(); t = FIX.get(t, t)
        if not t: continue
        s0 = min(max(w["s"], a), z - 0.05); e0 = max(min(w["e"], z), s0 + 0.05)
        words.append({"text": t, "start": round(offs[k] + s0 - a, 3), "end": round(offs[k] + e0 - a, 3)})
    for ins in b.get("insert", []): words.append(dict(ins))
    words.sort(key=lambda w: w["start"])
    for i in range(1, len(words)):
        if words[i]["start"] < words[i-1]["end"]: words[i-1]["end"] = words[i]["start"]
    # merge "L'Oréal" pieces already handled; join hyphen tails ("-akak")
    merged = []
    for w in words:
        if w["text"].startswith("-") and merged: merged[-1]["text"] += w["text"]; merged[-1]["end"] = w["end"]
        else: merged.append(w)
    edl["beats"].append({"id": b["id"], "src": f"assets/{b['id']}.mp4", "duration": round(dur, 3), "cuts": cuts, "words": merged, "removed": round((b["t1"]-b["t0"]) - dur, 2)})
    print(b["id"], f"{dur:.2f}s", f"cut {b['t1']-b['t0']-dur:.2f}s", len(ps), "pieces |", " ".join(w["text"] for w in merged))
for r in plan["broll"]:
    out = f"{proj}/assets/{r['id']}.mp4"
    if not os.path.exists(out): subprocess.run(["ffmpeg","-v","error","-y","-ss",str(r["t0"]),"-t",str(r["t1"]-r["t0"]),"-i",RAW[r["clip"]],"-an","-vf",VF,*ENC,out],check=True)
    edl["broll"].append({"id": r["id"], "src": f"assets/{r['id']}.mp4", "duration": round(r["t1"]-r["t0"], 3)})
json.dump(edl, open(f"{proj}/edl.json", "w"), indent=1, ensure_ascii=False)
