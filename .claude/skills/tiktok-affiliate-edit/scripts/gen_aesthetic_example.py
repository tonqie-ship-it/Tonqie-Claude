#!/usr/bin/env python3
"""Aesthetic-style index.html generator (example: tuala-mandi-2, talking + B-roll). Usage: python3 gen_aesthetic_example.py <project_dir>. Edit CLIPS/BROLL/SFX/FLASH, then re-apply grading."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
CLIPS = [  # id, start, dur, origin
    ("c01_hook", 0, 4.46, "50% 28%"),
    ("c02_3helai", 4.46, 3.38, "50% 28%"),
    ("c03_lusuh", 7.84, 4.52, "50% 28%"),
    ("c04_serap", 12.36, 3.14, "50% 28%"),
    ("c05_saiz", 15.5, 1.92, "50% 28%"),
    ("c06_dada", 17.42, 5.48, "50% 28%"),
    ("c07_material", 22.9, 2.3, "50% 28%"),
    ("c08_lembut", 25.2, 1.4, "50% 50%"),
    ("c09_warna", 26.6, 2.1, "50% 28%"),
    ("c10_kering", 28.7, 1.66, "50% 28%"),
    ("c11_sangkut", 30.36, 3.08, "50% 28%"),
    ("c12_payday", 33.44, 2.46, "50% 28%"),
    ("c13_50", 35.9, 1.83, "50% 28%"),
    ("c14_pilihan", 37.73, 2.3, "50% 28%"),
    ("c15_cta", 40.03, 4.33, "50% 28%"),
]
TOTAL = 44.36
BROLL = [("b01_penyangkut", 31.21, 2.12)]
SFX = [  # id, file, start, dur, vol
    ("sx-spk", "sparkle", 3.26, 1.6, 0.32), ("sx-w1", "whoosh-short", 12.32, 0.55, 0.15),
    ("sx-w2", "whoosh-short", 22.86, 0.55, 0.15), ("sx-w3", "whoosh-short", 31.17, 0.55, 0.13),
    ("sx-spk2", "sparkle", 36.55, 1.4, 0.26), ("sx-ris", "riser", 36.56, 3.47, 0.1),
    ("sx-ping", "ping", 40.62, 0.8, 0.3),
]
FLASH = [("fl1", 3.28, 0.3), ("fl2", 12.36, 0.22), ("fl3", 22.9, 0.22), ("fl4", 36.57, 0.28), ("fl5", 40.03, 0.28)]
MUSIC = os.path.exists(f"{P}/assets/bgm/track.wav")


def r(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


vids, js = [], []
for z, (cid, st, du, org) in enumerate(CLIPS, 1):
    vids.append(f'''      <div class="cam" id="cam-{cid}" style="z-index:{z}">
        <video id="v-{cid}" class="clip" src="assets/footage/{cid}.mp4" data-start="{r(st)}" data-duration="{r(du)}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>
      </div>''')
    if cid == "c01_hook":
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: 1.0, transformOrigin: "{org}" }}, {{ scale: 1.04, duration: 3.28, ease: "power1.inOut" }}, 0);')
    elif cid == "c13_50":
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: 1.14, transformOrigin: "{org}" }}, {{ scale: 1.11, duration: 0.67, ease: "power1.inOut" }}, {r(st)});')
    elif z % 2:
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: 1.0, transformOrigin: "{org}" }}, {{ scale: 1.06, duration: {r(du)}, ease: "power1.inOut" }}, {r(st)});')
    else:
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: 1.14, transformOrigin: "{org}" }}, {{ scale: 1.08, duration: {r(du)}, ease: "power1.inOut" }}, {r(st)});')
# hook snaps on the clicks
js.append('      tl.to("#cam-c01_hook", { scale: 1.16, duration: 0.14, ease: "power3.out" }, 3.28);')
js.append('      tl.to("#cam-c13_50", { scale: 1.22, duration: 0.14, ease: "power3.out" }, 36.57);')
for bid, bst, bdu in BROLL:
    vids.append(f'''      <div class="cam" id="cam-{bid}" style="z-index:30">
        <video id="v-{bid}" class="clip" src="assets/footage/{bid}.mp4" data-start="{r(bst)}" data-duration="{r(bdu)}" data-track-index="1" muted playsinline></video>
      </div>''')
    js.append(f'      tl.fromTo("#cam-{bid}", {{ scale: 1.0, transformOrigin: "50% 40%" }}, {{ scale: 1.08, duration: {r(bdu)}, ease: "power1.inOut" }}, {r(bst)});')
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
