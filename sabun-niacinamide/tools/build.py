#!/usr/bin/env python3
"""Sabun niacinamide (style telekung) index.html generator: talking head (720p source, upscaled), own voice, soft music, quiet soft SFX.
Usage: python3 -I tools/build.py <project_dir>, then tools/grade.sh (regenerating wipes the grade)."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE = "50% 15%"  # zoom anchored near the top, so her face moves down, away from the top-band text, when the shot zooms in
CLIPS = [  # id, out start, dur, origin   (source times in EDL.md; only the pauses between sentences are taken out)
    ("c01_hook", 0, 4.2, FACE),
    ("c02_sama", 4.2, 6.58, FACE),
    ("c03_murah", 10.78, 9.55, FACE),
    ("c04_soap", 20.33, 3.96, FACE),
    ("c05_bahan", 24.29, 5.7, FACE),
    ("c06_arbutin", 29.99, 1.86, FACE),
    ("c07_cerah", 31.85, 10.033, FACE),
    ("c08_npra", 41.883, 12.91, FACE),
    ("c09_shop", 54.793, 4.48, FACE),
    ("c10_cta", 59.273, 7.75, FACE),
]
TOTAL = 67.023
BROLL = []
SNAPS = [("c01_hook", 3.42, 1.1), ("c04_soap", 21.85, 1.12), ("c08_npra", 52.91, 1.1), ("c10_cta", 62.74, 1.1)]  # "fake", "niacinamide", "NPRA", "RM15"
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low
    ("sx-chime", "chime-soft", 0.15, 2.5, 0.2), ("sx-blp1", "bloop", 3.4, 0.24, 0.15),
    ("sx-sw1", "swish", 4.1, 0.5, 0.15), ("sx-tok1", "tok", 8.5, 0.26, 0.18),
    ("sx-sw2", "swish", 10.68, 0.5, 0.14), ("sx-tok2", "tok", 13.7, 0.26, 0.18),
    ("sx-sw3", "swish", 20.23, 0.5, 0.15), ("sx-blp2", "bloop", 21.83, 0.24, 0.16),
    ("sx-blp3", "bloop", 30.63, 0.24, 0.15), ("sx-sw4", "swish", 31.75, 0.5, 0.14),
    ("sx-sw5", "swish", 41.78, 0.5, 0.15), ("sx-tok3", "tok", 48.77, 0.26, 0.18),
    ("sx-blp4", "bloop", 52.89, 0.24, 0.16), ("sx-sw6", "swish", 54.69, 0.5, 0.14),
    ("sx-sw7", "swish", 59.17, 0.5, 0.15), ("sx-blp5", "bloop", 62.72, 0.24, 0.16),
    ("sx-notif", "notif-soft", 63.9, 2.4, 0.12),
]
FLASH = [("fl1", 4.2, 0.14), ("fl2", 20.33, 0.16), ("fl3", 41.883, 0.14), ("fl4", 59.273, 0.14)]
MUSIC = os.path.exists(f"{P}/assets/bgm/track.wav")


def r(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


snap_at = {cid: (t, s) for cid, t, s in SNAPS}
vids, js = [], []
for z, (cid, st, du, org) in enumerate(CLIPS, 1):
    vids.append(f'''      <div class="cam" id="cam-{cid}" style="z-index:{z}">
        <video id="v-{cid}" class="clip" src="assets/footage/{cid}.mp4" data-start="{r(st)}" data-duration="{r(du)}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>
      </div>''')
    if cid in snap_at:  # slow push up to the key word, snap, settle
        t, s = snap_at[cid]
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: 1.04, transformOrigin: "{org}" }}, {{ scale: 1.08, duration: {r(t - st)}, ease: "power1.inOut" }}, {r(st)});')
        js.append(f'      tl.to("#cam-{cid}", {{ scale: {s}, duration: 0.14, ease: "power3.out" }}, {r(t)});')
        js.append(f'      tl.to("#cam-{cid}", {{ scale: {s - 0.06:.2f}, duration: {r(st + du - t - 0.14)}, ease: "power1.inOut" }}, {r(t + 0.14)});')
    elif z % 2:
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: 1.0, transformOrigin: "{org}" }}, {{ scale: 1.06, duration: {r(du)}, ease: "power1.inOut" }}, {r(st)});')
    else:
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: 1.14, transformOrigin: "{org}" }}, {{ scale: 1.08, duration: {r(du)}, ease: "power1.inOut" }}, {r(st)});')
for bid, bst, bdu, org in BROLL:
    vids.append(f'''      <div class="cam" id="cam-{bid}" style="z-index:30">
        <video id="v-{bid}" class="clip" src="assets/footage/{bid}.mp4" data-start="{r(bst)}" data-duration="{r(bdu)}" data-track-index="1" muted playsinline></video>
      </div>''')
    js.append(f'      tl.fromTo("#cam-{bid}", {{ scale: 1.0, transformOrigin: "{org}" }}, {{ scale: 1.08, duration: {r(bdu)}, ease: "power1.inOut" }}, {r(bst)});')
for fid, t, o in FLASH:
    js.append(f'      tl.fromTo("#{fid}", {{ opacity: 0 }}, {{ opacity: {o}, duration: 0.06 }}, {r(max(0, t - 0.06))});')
    js.append(f'      tl.to("#{fid}", {{ opacity: 0, duration: 0.35, ease: "power2.in" }}, {r(t)});')

auds, lanes = [], {}
for sid, f, st, du, vol in SFX:
    L = 3
    while any(not (st >= e or st + du <= s) for s, e in lanes.get(L, [])):
        L += 1
    lanes.setdefault(L, []).append((st, st + du))
    auds.append(f'      <audio id="{sid}" class="clip" src="assets/sfx/{f}.mp3" data-start="{r(st)}" data-duration="{r(du)}" data-volume="{vol}" data-fade-out="0.12" data-track-index="{L}"></audio>')
if MUSIC:
    auds.append(f'      <audio id="bgm" class="clip" src="assets/bgm/track.wav" data-start="0" data-duration="{r(TOTAL)}" data-volume="0.2" data-fade-in="0.2" data-fade-out="1.2" data-track-index="9"></audio>')

flashes = "\n".join(f'      <div id="{f}" class="flash"></div>' for f, *_ in FLASH)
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
print("music:", MUSIC)
