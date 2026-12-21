#!/usr/bin/env python3
"""Beg organizer (style telekung) index.html generator: product-hands footage, no voice, music only.
Usage: python3 -I tools/build.py <project_dir>, then tools/grade.sh (regenerating wipes the grade)."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
PROD = "50% 50%"
CLIPS = [  # all muted (no voice in the source): id, out start, dur, origin (source times in EDL.md)
    ("s01_hook", 0.0, 2.6, PROD),
    ("s02_kotak", 2.6, 2.4, PROD),
    ("s03_keluar", 5.0, 3.6, PROD),
    ("s04_buka", 8.6, 3.2, PROD),
    ("s05_poket", 11.8, 2.6, PROD),
    ("s06_ubat", 14.4, 4.0, PROD),
    ("s07_pouch", 18.4, 4.8, PROD),
    ("s08_isi", 23.2, 3.2, PROD),
    ("s09_penuh", 26.4, 2.4, PROD),
    ("s10_zip", 28.8, 4.8, PROD),
    ("s11_bawa", 33.6, 1.95, PROD),
]
TOTAL = 35.55
BROLL = []
PIP = None
SNAPS = [("s04_buka", 9.05, 1.16)]  # bag falls open: 2 compartments
SFX = [  # id, file, start, dur, vol
    ("sx-spk", "sparkle", 0.3, 1.6, 0.3), ("sx-w1", "whoosh-short", 2.56, 0.55, 0.14),
    ("sx-spk2", "sparkle", 9.0, 1.4, 0.24), ("sx-w2", "whoosh-short", 14.36, 0.55, 0.13),
    ("sx-pop", "pop", 18.55, 0.5, 0.2), ("sx-w3", "whoosh-short", 23.16, 0.55, 0.13),
    ("sx-clk", "click-soft", 32.55, 0.37, 0.25), ("sx-ris", "riser", 30.13, 3.47, 0.1),
    ("sx-spk3", "sparkle", 32.3, 1.6, 0.26),
]
FLASH = [("fl1", 2.6, 0.22), ("fl2", 9.05, 0.26), ("fl3", 33.6, 0.26)]
MUSIC = os.path.exists(f"{P}/assets/bgm/track.wav")


def r(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


snap_at = {cid: (t, s) for cid, t, s in SNAPS}
vids, js = [], []


def cam(cid, st, du, org, a, b):
    if cid in snap_at:  # push up to the key word, snap, settle
        t, s = snap_at[cid]
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: {a}, transformOrigin: "{org}" }}, {{ scale: {a + 0.04:.2f}, duration: {r(t - st)}, ease: "power1.inOut" }}, {r(st)});')
        js.append(f'      tl.to("#cam-{cid}", {{ scale: {s}, duration: 0.14, ease: "power3.out" }}, {r(t)});')
        js.append(f'      tl.to("#cam-{cid}", {{ scale: {s - 0.06:.2f}, duration: {r(st + du - t - 0.14)}, ease: "power1.inOut" }}, {r(t + 0.14)});')
    else:
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: {a}, transformOrigin: "{org}" }}, {{ scale: {b}, duration: {r(du)}, ease: "power1.inOut" }}, {r(st)});')


for z, (cid, st, du, org) in enumerate(CLIPS, 1):
    vids.append(f'''      <div class="cam" id="cam-{cid}" style="z-index:{z}">
        <video id="v-{cid}" class="clip" src="assets/footage/{cid}.mp4" data-start="{r(st)}" data-duration="{r(du)}" data-track-index="0" muted playsinline></video>
      </div>''')
    if cid == "s05_poket":  # sticker in the source, bottom-left: 1.24+ about (60%, 25%) pushes it below the frame
        cam(cid, st, du, "60% 25%", 1.24, 1.28)
    else:
        cam(cid, st, du, org, *((1.0, 1.07) if z % 2 else (1.12, 1.05)))
for bid, bst, bdu, a, b, org in BROLL:
    vids.append(f'''      <div class="cam" id="cam-{bid}" style="z-index:30">
        <video id="v-{bid}" class="clip" src="assets/footage/{bid}.mp4" data-start="{r(bst)}" data-duration="{r(bdu)}" data-track-index="1" muted playsinline></video>
      </div>''')
    cam(bid, bst, bdu, org, a, b)

if PIP:
    pid, pst, pdu = PIP
    vids.append(f'''      <div id="pip" class="pip">
            <video id="v-{pid}" class="clip" src="assets/footage/{pid}.mp4" data-start="{r(pst)}" data-duration="{r(pdu)}" data-track-index="5" muted playsinline></video>
          </div>''')
    js.append(f'      tl.fromTo("#pip", {{ opacity: 0, scale: 0.86, y: 16, filter: "blur(8px)" }}, {{ opacity: 1, scale: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, {r(pst + 0.12)});')
    js.append(f'      tl.to("#pip", {{ opacity: 0, scale: 0.94, filter: "blur(6px)", duration: 0.2, ease: "power2.in" }}, {r(pst + pdu - 0.26)});')

for fid, t, o in FLASH:
    js.append(f'      tl.fromTo("#{fid}", {{ opacity: 0 }}, {{ opacity: {o}, duration: 0.06 }}, {r(max(0, t - 0.06))});')
    js.append(f'      tl.to("#{fid}", {{ opacity: 0, duration: 0.35, ease: "power2.in" }}, {r(t)});')

auds, lanes = [], {}
for sid, f, st, du, vol in SFX:
    L = 6
    while any(not (st >= e or st + du <= s) for s, e in lanes.get(L, [])):
        L += 1
    lanes.setdefault(L, []).append((st, st + du))
    auds.append(f'      <audio id="{sid}" class="clip" src="assets/sfx/{f}.mp3" data-start="{r(st)}" data-duration="{r(du)}" data-volume="{vol}" data-fade-out="0.12" data-track-index="{L}"></audio>')
if MUSIC:
    auds.append(f'      <audio id="bgm" class="clip" src="assets/bgm/track.wav" data-start="0" data-duration="{r(TOTAL)}" data-volume="1" data-fade-in="0.2" data-fade-out="1.5" data-track-index="9"></audio>')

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
      .pip {{ position: absolute; left: 130px; top: 330px; width: 250px; height: 444px; overflow: hidden; z-index: 35; opacity: 0;
        border-radius: 28px; border: 3px solid rgba(255,236,214,0.85); box-shadow: 0 14px 36px rgba(0,0,0,0.38); background: #000; }}
      .pip video {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; transform: scale(1.45); transform-origin: 38% 30%; }}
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
