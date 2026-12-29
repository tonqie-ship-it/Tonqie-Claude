#!/usr/bin/env python3
"""Pisau dapur serbaguna (style telekung) index.html generator. The footage arrives already cut (talking head, knife close-ups, chicken cutting):
the cuts and the voice are kept; only a 0.73 s silent stretch in the chicken shot is removed. Motion text, SFX, music, transitions at the cuts and the grade are added.
Picture clips are muted; the voice is one continuous track.
Usage: python3 -I tools/build.py <project_dir>, then tools/grade.sh (regenerating wipes the grade)."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE, CLOSE, BOARD = "50% 30%", "50% 40%", "50% 60%"
CLIPS = [  # id, out start, dur, origin   (source frames in EDL.md)
    ("c01_hook", 0, 3.1333, FACE),
    ("c02_masak", 3.1333, 7.4333, FACE),
    ("c03_mata", 10.5667, 6.4667, CLOSE),
    ("c04_ayam", 17.0333, 4.0667, BOARD),
    ("c05_ayam2", 21.1, 4.1667, BOARD),
    ("c06_dapur", 25.2667, 4.1667, BOARD),
    ("c07_pisau", 29.4333, 1.7667, CLOSE),
    ("c08_pesan", 31.2, 14.2333, FACE),
    ("c09_cta", 45.4333, 11.7, FACE),
]
TOTAL = 57.1333
BROLL = []
SNAPS = [("c01_hook", 1.76, 1.1), ("c03_mata", 12.74, 1.1), ("c08_pesan", 34.5833, 1.1), ("c09_cta", 53.0633, 1.1)]  # "masakan", "stainless", "jangan", "RM25"
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low
    ("sx-chime", "chime-soft", 0.15, 2.5, 0.2), ("sx-blp1", "bloop", 1.74, 0.24, 0.15),
    ("sx-sw1", "swish", 3.03, 0.5, 0.15), ("sx-tok1", "tok", 9.04, 0.26, 0.18),
    ("sx-sw2", "swish", 10.47, 0.5, 0.14), ("sx-blp2", "bloop", 12.72, 0.24, 0.16),
    ("sx-tok2", "tok", 16.28, 0.26, 0.18), ("sx-sw3", "swish", 16.93, 0.5, 0.14),
    ("sx-tok3", "tok", 24.7633, 0.26, 0.17), ("sx-sw4", "swish", 29.3333, 0.5, 0.14),
    ("sx-sw5", "swish", 31.1033, 0.5, 0.14), ("sx-blp3", "bloop", 34.5633, 0.24, 0.16),
    ("sx-tok4", "tok", 41.0833, 0.26, 0.17), ("sx-sw6", "swish", 45.3333, 0.5, 0.15),
    ("sx-blp4", "bloop", 53.0433, 0.24, 0.16), ("sx-notif", "notif-soft", 55.3333, 1.8, 0.12),
]
FLASH = [("fl1", 3.1333, 0.14), ("fl2", 10.5667, 0.16), ("fl3", 17.0333, 0.14), ("fl4", 21.1, 0.1), ("fl5", 25.2666, 0.1),
         ("fl6", 29.4333, 0.14), ("fl7", 31.2, 0.14), ("fl8", 45.4333, 0.14)]
MUSIC = os.path.exists(f"{P}/assets/bgm/track.wav")


def r(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


snap_at = {cid: (t, s) for cid, t, s in SNAPS}
vids, js = [], []
for z, (cid, st, du, org) in enumerate(CLIPS, 1):
    vids.append(f'''      <div class="cam" id="cam-{cid}" style="z-index:{z}">
        <video id="v-{cid}" class="clip" src="assets/footage/{cid}.mp4" data-start="{r(st)}" data-duration="{r(du)}" data-track-index="0" muted playsinline></video>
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
auds.append(f'      <audio id="voice" class="clip" src="assets/voice/voice.wav" data-start="0" data-duration="{r(TOTAL)}" data-volume="1" data-track-index="8"></audio>')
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
