"""Build a HyperFrames project (index.html + compositions/) for one UGC cut.
usage: python3 build.py <project_dir> <style: deal|pain>
Reads <project_dir>/edl.json (from cut.py) and the edit spec in specs.py."""
import json, sys, os, html, importlib.util

proj, style = sys.argv[1], sys.argv[2]
spec_mod = importlib.util.spec_from_file_location("specs", os.path.join(os.path.dirname(__file__), "specs.py"))
specs = importlib.util.module_from_spec(spec_mod); spec_mod.loader.exec_module(specs)
S = specs.SPECS[style]
E = json.load(open(f"{proj}/edl.json"))
beats = {b["id"]: b for b in E["beats"]}
RATE = S.get("rate", 1.0)
for b in beats.values():  # speech sped up slightly (pitch kept): every beat-local time scales by 1/RATE
    b["duration"] = round(b["duration"] / RATE, 3); b["cuts"] = [round(c / RATE, 3) for c in b["cuts"]]
    b["words"] = [dict(w, start=round(w["start"] / RATE, 3), end=round(w["end"] / RATE, 3)) for w in b["words"]]
CAP_OFF = S.get("caption_offset", 0.0)
broll = {r["id"]: r for r in E["broll"]}
W, H = 1080, 1920

# ---------- global timing ----------
t = 0.0; starts = {}
for bid in S["order"]:
    starts[bid] = round(t, 3); t += beats[bid]["duration"]
TOTAL = round(t + S.get("tail", 0), 3)

def wt(bid, word, n=1, edge="start"):
    """global time of the n-th occurrence of `word` in beat `bid`"""
    k = 0
    for w in beats[bid]["words"]:
        if w["text"].lower().strip(",.?!") == word.lower():
            k += 1
            if k == n: return round(starts[bid] + w[edge], 3)
    raise KeyError(f"{word} not in {bid}")
def bend(bid): return round(starts[bid] + beats[bid]["duration"], 3)
def resolve(x):
    if isinstance(x, (int, float)): return float(x)
    if x[0] == "end": return bend(x[1])
    if x[0] == "_shift": return round(resolve(x[1]) + x[2], 3)
    if x[0] == "beat": return starts[x[1]] + x[2]
    bid, word = x[0], x[1]; n = x[2] if len(x) > 2 else 1; off = x[3] if len(x) > 3 else 0
    return round(wt(bid, word, n) + off, 3)

# ---------- captions: groups ----------
groups = []
for bid in S["order"]:
    cur = []
    for i, w in enumerate(beats[bid]["words"]):
        g = dict(w, start=min(starts[bid] + w["start"] + CAP_OFF, starts[bid] + beats[bid]["duration"] - 0.1), end=starts[bid] + w["end"] + CAP_OFF)
        if cur and (len(cur) >= S["group_max"] or g["start"] - cur[-1]["end"] >= 0.15 or cur[-1]["text"][-1] in ",.?!"):
            groups.append(cur); cur = []
        cur.append(g)
    if cur: groups.append(cur)
HL = set(w.lower() for w in S["highlight"])
cap_items = []
for gi, g in enumerate(groups):
    st = max(0.12, g[0]["start"] - 0.04)
    en = groups[gi + 1][0]["start"] - 0.02 if gi + 1 < len(groups) else TOTAL - 0.05
    en = min(en, g[-1]["end"] + 0.6)
    cap_items.append({"id": f"cg{gi}", "start": round(st, 3), "end": round(en, 3),
                      "words": [{"t": w["text"].strip(",."), "s": round(w["start"], 3), "hl": w["text"].lower().strip(",.?!") in HL} for w in g]})

# ---------- write files ----------
import shutil; shutil.rmtree(f"{proj}/compositions", ignore_errors=True); os.makedirs(f"{proj}/compositions")
GSAP = '<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>'

cap_html = []
for c in cap_items:
    spans = "".join(f'<span class="w{" hl" if w["hl"] else ""}">{html.escape(w["t"].upper() if S["caps_upper"] else w["t"])}</span> ' for w in c["words"])
    cap_html.append(f'      <div class="cg" id="{c["id"]}"><div class="cg-in">{spans.strip()}</div></div>')
cap_js = json.dumps([{"id": c["id"], "start": c["start"], "end": c["end"], "ws": [w["s"] for w in c["words"]]} for c in cap_items])
open(f"{proj}/compositions/captions.html", "w").write(f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
{S["caption_css"]}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{chr(10).join(cap_html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    const CAPS = {cap_js};
    CAPS.forEach((c) => {{
      const g = document.getElementById(c.id);
      const ws = g.querySelectorAll(".w");
      tl.set(g, {{ opacity: 0, visibility: "hidden" }}, 0);
{S["caption_js"]}
      tl.to(g, {{ opacity: 0, duration: 0.08, ease: "power2.in" }}, c.end - 0.08);
      tl.set(g, {{ opacity: 0, visibility: "hidden" }}, c.end);
    }});
    window.__timelines["captions"] = tl;
  </script>
</template>
""")

# graphics: each one its own scene file
gfx_hosts = []
for g in S["gfx"]:
    st, en = resolve(g["start"]), resolve(g["end"])
    dur = round(en - st, 3)
    marks = {k: round(resolve(v) - st, 3) for k, v in g.get("marks", {}).items()}
    js = g["js"]
    for k, v in marks.items(): js = js.replace("{" + k + "}", str(v))
    js = js.replace("{DUR}", str(dur))
    open(f"{proj}/compositions/{g['id']}.html", "w").write(f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
{S["gfx_css"]}
{g.get("css", "")}
  </style>
  <div id="root" data-composition-id="{g['id']}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{g["html"]}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{g['id']}"] = tl;
  </script>
</template>
""")
    gfx_hosts.append(f'      <div id="{g["id"]}" data-composition-id="{g["id"]}" data-composition-src="compositions/{g["id"]}.html" data-start="{st}" data-duration="{dur}" data-track-index="3" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{g.get("z", 20)}"></div>')

# footage
vids, cams_js, sched = [], [], {}
for i, bid in enumerate(S["order"]):
    b = beats[bid]
    src_, dur_ = b["src"], b["duration"]
    if bid == S["order"][-1] and S.get("tail", 0) > 0:
        # hold the last frame (and silence) under the closing graphic so the tail never goes black
        src_ = b["src"].replace(".mp4", "-hold.mp4"); dur_ = round(b["duration"] + S["tail"], 3)
        extra = round(S["tail"] * RATE + 0.2, 3)
        if not os.path.exists(f"{proj}/{src_}") or os.path.getmtime(f"{proj}/{src_}") < os.path.getmtime(f"{proj}/{b['src']}"):
            import subprocess
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{proj}/{b['src']}", "-vf", f"tpad=stop_mode=clone:stop_duration={extra}",
                            "-af", f"apad=pad_dur={extra}", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-g", "30", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{proj}/{src_}"], check=True)
    vids.append(f'      <div class="cam" id="cam-{bid}"><video id="v-{bid}" class="clip aroll" src="{src_}" data-start="{starts[bid]}" data-duration="{dur_}" data-media-start="0" data-playback-rate="{RATE}" data-has-audio="true" data-track-index="0"></video></div>')
    # jump-cut punch-ins: alternate framing on every cut inside the beat and on every new beat
    seq = [0.0] + b["cuts"]
    for j, c in enumerate(seq):
        sc = S["frames"][(i + j) % len(S["frames"])]
        cams_js.append(f'    tl.set("#cam-{bid}", {{ scale: {sc} }}, {round(starts[bid] + c, 3)});')
        sched.setdefault(bid, []).append((starts[bid] + c, sc))
for p in S.get("punch", []):
    bid, word = p[0], p[1]; n = p[2] if len(p) > 2 else 1; amt = p[3] if len(p) > 3 else 1.07
    tt = wt(bid, word, n)
    base = [sc for (t0, sc) in sorted(sched[bid]) if t0 <= tt][-1]
    sched[bid].append((tt, round(base * amt, 3)))
    cams_js.append(f'    tl.fromTo("#cam-{bid}", {{ scale: {base} }}, {{ scale: {round(base * amt, 3)}, duration: 0.2, ease: "power3.out", immediateRender: false }}, {round(tt - 0.03, 3)});')
for k, r in enumerate(S["broll"]):
    st, en = resolve(r["start"]), resolve(r["end"])
    src = broll[r["clip"]]
    dur = round(min(en - st, src["duration"] - r.get("ms", 0)), 3)
    cid = f'b{k}-{r["clip"]}'
    vids.append(f'      <div class="cam broll" id="cam-{cid}"><video id="v-{cid}" class="clip" src="{src["src"]}" data-start="{st}" data-duration="{dur}" data-media-start="{r.get("ms", 0)}" muted data-track-index="1"></video></div>')
    ent = r.get("enter", "whip")
    if ent == "whip":
        cams_js.append(f'    tl.fromTo("#cam-{cid}", {{ yPercent: 100 }}, {{ yPercent: 0, duration: 0.24, ease: "expo.out" }}, {st});')
    elif ent == "zoom":
        cams_js.append(f'    tl.fromTo("#cam-{cid}", {{ scale: 1.35 }}, {{ scale: 1.0, duration: 0.35, ease: "expo.out" }}, {st});')
    elif ent == "punch":
        cams_js.append(f'    tl.fromTo("#cam-{cid}", {{ scale: 1.18 }}, {{ scale: 1.0, duration: 0.2, ease: "expo.out" }}, {st});')
    # gentle push inside the b-roll shot keeps the frame alive
    cams_js.append(f'    tl.fromTo("#cam-{cid}", {{ scale: 1.0 }}, {{ scale: {r.get("push", 1.08)}, duration: {round(dur - 0.36, 3)}, ease: "none", immediateRender: false }}, {round(st + 0.36, 3)});')

# sfx
sfx_tags = []
for k, s in enumerate(S["sfx"]):
    tt = resolve(s["at"]) - s.get("lead", 0)
    tt = max(0.0, round(tt, 3))
    sfx_tags.append(f'      <audio id="sfx{k}" src="assets/sfx/{s["file"]}.wav" data-start="{tt}" data-duration="{s["dur"]}" data-volume="{s.get("vol", 0.5)}" data-track-index="{s.get("track", 5)}"></audio>')

index = f"""<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    {GSAP}
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      .cam {{ position: absolute; inset: 0; transform-origin: {S.get("cam_origin", "50% 34%")}; z-index: 1; }}
      .cam.broll {{ z-index: 2; transform-origin: 50% 50%; }}
      .cam video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      #captions {{ z-index: 30; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{chr(10).join(vids)}
{chr(10).join(gfx_hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{TOTAL}" data-track-index="4" data-track-kind="captions" data-width="{W}" data-height="{H}"></div>
{chr(10).join(sfx_tags)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cams_js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(f"{proj}/index.html", "w").write(index)
json.dump({"total": TOTAL, "starts": starts}, open(f"{proj}/timing.json", "w"), indent=1)
print(proj, "total", TOTAL, "s |", len(cap_items), "caption groups |", len(S["gfx"]), "graphics |", len(S["sfx"]), "sfx |", len(S["broll"]), "b-roll")
