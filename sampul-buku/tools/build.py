#!/usr/bin/env python3
"""Sampul buku sekolah (style telekung) index.html generator. The footage arrives already cut (talking in the car, hands covering books on a table,
talking again): the cuts and the voice are kept; only 0.63 s of silence after "saiz L" and the silent tail are removed. Motion text, SFX, music,
transitions at the cuts and the grade are added. Picture clips are muted; the voice is one continuous track.
Usage: python3 -I tools/build.py <project_dir>, then tools/grade.sh (regenerating wipes the grade)."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE, TABLE = "45% 30%", "50% 50%"
CLIPS = [  # id, out start, dur, origin   (source frames in EDL.md)
    ("c01_hook", 0, 15.3333, FACE),
    ("c02_sekolah", 15.3333, 9.1333, FACE),
    ("c03_kecil", 24.4667, 3.4667, TABLE),
    ("c04_sederhana", 27.9333, 2.2, TABLE),
    ("c05_teks", 30.1333, 1.7, TABLE),
    ("c06_a4", 31.8333, 4.8, TABLE),
    ("c07_biasa", 36.6333, 2.3, TABLE),
    ("c08_koyak", 38.9333, 0.8, TABLE),
    ("c09_tampal", 39.7333, 1.8667, TABLE),
    ("c10_lekat", 41.6, 1.1, TABLE),
    ("c11_kemas", 42.7, 2.7333, TABLE),
    ("c12_tebal", 45.4333, 0.7, TABLE),
    ("c13_nama", 46.1333, 2.4667, TABLE),
    ("c14_cta", 48.6, 7.0667, FACE),
]
TOTAL = 55.6667
BROLL = []
SNAPS = [("c01_hook", 7.18, 1.1), ("c02_sekolah", 22.09, 1.1), ("c14_cta", 53.83, 1.1)]  # "40 keping", "senang nak guna", "berbaloi"
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low
    ("sx-chime", "chime-soft", 0.15, 2.5, 0.2), ("sx-blp1", "bloop", 2.42, 0.24, 0.15),
    ("sx-sw1", "swish", 3.0, 0.5, 0.14), ("sx-tok1", "tok", 7.16, 0.26, 0.18),
    ("sx-blp2", "bloop", 12.98, 0.24, 0.15), ("sx-sw2", "swish", 15.2333, 0.5, 0.14),
    ("sx-tok2", "tok", 22.07, 0.26, 0.17), ("sx-sw3", "swish", 24.3667, 0.5, 0.15),
    ("sx-tok3", "tok", 30.87, 0.26, 0.16), ("sx-blp3", "bloop", 36.37, 0.24, 0.15),
    ("sx-tok4", "tok", 42.49, 0.26, 0.16), ("sx-blp4", "bloop", 46.73, 0.24, 0.15),
    ("sx-sw4", "swish", 48.5, 0.5, 0.15), ("sx-blp5", "bloop", 53.81, 0.24, 0.16),
    ("sx-notif", "notif-soft", 54.0, 1.6, 0.12),
]
FLASH = [("fl1", 15.3333, 0.12), ("fl2", 24.4667, 0.16), ("fl3", 27.9333, 0.1), ("fl4", 31.8333, 0.1), ("fl5", 36.6333, 0.12),
         ("fl6", 39.7333, 0.1), ("fl7", 42.7, 0.1), ("fl8", 46.1333, 0.1), ("fl9", 48.6, 0.14)]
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
