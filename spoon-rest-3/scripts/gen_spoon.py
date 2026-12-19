#!/usr/bin/env python3
"""Generic aesthetic generator: gen_spoon.py <spec.json>.
spec: project, clips [[id,dur,origin,snap|null,audio(bool)]], broll [[id,start,dur]], sfx [[id,file,start,dur,vol,(media_start)]],
flash [[id,t,opacity]], bgm_vol"""
import json, os, sys
S = json.load(open(sys.argv[1])); P = S["project"]; W, H = 1080, 1920
def r(x): return f"{x:.3f}".rstrip("0").rstrip(".")
vids, js, t = [], [], 0.0
for z, (cid, du, org, snap, aud) in enumerate(S["clips"], 1):
    a = 'data-has-audio="true" data-volume="1"' if aud else 'muted'
    vids.append(f'''      <div class="cam" id="cam-{cid}" style="z-index:{z}">
        <video id="v-{cid}" class="clip" src="assets/footage/{cid}.mp4" data-start="{r(t)}" data-duration="{r(du)}" data-track-index="0" {a} playsinline></video>
      </div>''')
    s0, s1 = (1.0, 1.06) if z % 2 else (1.12, 1.06)
    pd = (snap - t) if snap else du
    js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: {s0}, transformOrigin: "{org}" }}, {{ scale: {s1}, duration: {r(pd)}, ease: "power1.inOut" }}, {r(t)});')
    if snap:
        js.append(f'      tl.to("#cam-{cid}", {{ scale: {s1 + 0.12:.2f}, duration: 0.14, ease: "power3.out" }}, {r(snap)});')
    t += du
TOTAL = round(t, 3)
for bid, bst, bdu in S.get("broll", []):
    vids.append(f'''      <div class="cam" id="cam-{bid}" style="z-index:30">
        <video id="v-{bid}" class="clip" src="assets/footage/{bid}.mp4" data-start="{r(bst)}" data-duration="{r(bdu)}" data-track-index="1" muted playsinline></video>
      </div>''')
    js.append(f'      tl.fromTo("#cam-{bid}", {{ scale: 1.0, transformOrigin: "50% 40%" }}, {{ scale: 1.08, duration: {r(bdu)}, ease: "power1.inOut" }}, {r(bst)});')
for fid, ft, o in S.get("flash", []):
    js.append(f'      tl.fromTo("#{fid}", {{ opacity: 0 }}, {{ opacity: {o}, duration: 0.06 }}, {r(max(0, ft - 0.06))});')
    js.append(f'      tl.to("#{fid}", {{ opacity: 0, duration: 0.35, ease: "power2.in" }}, {r(ft)});')
auds, lanes = [], {}
for sx in S.get("sfx", []):
    sid, f, st, du, vol = sx[:5]; ms = f' data-media-start="{sx[5]}"' if len(sx) > 5 else ""
    L = 3
    while any(not (st >= e or st + du <= s) for s, e in lanes.get(L, [])): L += 1
    lanes.setdefault(L, []).append((st, st + du))
    auds.append(f'      <audio id="{sid}" class="clip" src="assets/sfx/{f}.mp3" data-start="{r(st)}" data-duration="{r(du)}"{ms} data-volume="{vol}" data-fade-out="0.12" data-track-index="{L}"></audio>')
if os.path.exists(f"{P}/assets/bgm/track.wav"):
    auds.append(f'      <audio id="bgm" class="clip" src="assets/bgm/track.wav" data-start="0" data-duration="{r(TOTAL)}" data-volume="{S.get("bgm_vol", 0.2)}" data-fade-in="0.2" data-fade-out="1.2" data-track-index="9"></audio>')
flashes = "\n".join(f'      <div id="{f[0]}" class="flash"></div>' for f in S.get("flash", []))
index = f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #000; }}
      .cam {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; overflow: hidden; }}
      .cam video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      .flash {{ position: absolute; inset: 0; opacity: 0; pointer-events: none; z-index: 40; mix-blend-mode: screen;
        background: radial-gradient(110% 70% at 50% 35%, rgba(255,246,232,1) 0%, rgba(255,240,225,0.5) 50%, rgba(255,240,225,0) 85%); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{r(TOTAL)}" data-width="{W}" data-height="{H}">
{chr(10).join(vids)}
{flashes}
      <div id="overlays" data-composition-id="overlays" data-composition-src="compositions/overlays.html" data-start="0" data-duration="{r(TOTAL)}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:50"></div>
{chr(10).join(auds)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(f"{P}/index.html", "w").write(index)
print(P, "total", TOTAL, "music", os.path.exists(f"{P}/assets/bgm/track.wav"))
