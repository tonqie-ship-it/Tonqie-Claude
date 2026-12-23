#!/usr/bin/env python3
"""Bidai / timber blinds (style telekung) index.html generator: talking head with her own voice, soft music under it.
Usage: python3 -I tools/build.py <project_dir>, then tools/grade.sh (regenerating wipes the grade)."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE, PROD, WIDE = "50% 30%", "50% 45%", "62% 42%"
CLIPS = [  # id, out start, dur, origin   (source times in EDL.md)
    ("a01_hook", 0, 8.24, FACE),
    ("a02_kayu", 8.24, 9.30, PROD),
    ("a03_kalis", 17.54, 5.70, FACE),
    ("a04_langsir", 23.24, 9.27, PROD),
    ("a05_lap", 32.51, 4.10, PROD),
    ("a06_tali", 36.61, 10.23, PROD),
    ("a07_murah", 46.84, 9.95, WIDE),
    ("a08_saiz", 56.79, 8.03, FACE),
    ("a09_cta", 64.82, 5.40, FACE),
]
TOTAL = 70.22
# muted B-roll over the voice: the blinds rolling up to show the window, while she says custom ones cost more
BROLL = [("b01_naik", 48.2, 3.9, "50% 40%")]
SNAPS = [("a01_hook", 4.4, 1.16), ("a02_kayu", 13.69, 1.16), ("a04_langsir", 31.79, 1.16), ("a07_murah", 55.14, 1.16)]  # "langsir", "kayu asli", "lap je", "lebih murah"
SFX = [  # id, file, start, dur, vol
    ("sx-spk", "sparkle", 0.3, 1.6, 0.26), ("sx-w1", "whoosh-short", 8.2, 0.55, 0.13),
    ("sx-spk2", "sparkle", 13.62, 1.4, 0.22), ("sx-pop", "pop", 18.66, 0.5, 0.18),
    ("sx-w2", "whoosh-short", 23.2, 0.55, 0.12), ("sx-spk3", "sparkle", 31.72, 1.4, 0.22),
    ("sx-w3", "whoosh-short", 36.57, 0.55, 0.12), ("sx-w4", "whoosh-short", 48.16, 0.55, 0.12),
    ("sx-spk4", "sparkle", 55.08, 1.4, 0.22), ("sx-ris", "riser", 61.35, 3.47, 0.09),
    ("sx-ping", "ping", 64.9, 0.8, 0.26),
]
FLASH = [("fl1", 4.4, 0.26), ("fl2", 8.24, 0.2), ("fl3", 13.69, 0.24), ("fl4", 23.24, 0.2), ("fl5", 31.79, 0.24),
         ("fl6", 36.61, 0.2), ("fl7", 55.14, 0.26), ("fl8", 64.82, 0.24)]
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
