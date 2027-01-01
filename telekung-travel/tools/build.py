#!/usr/bin/env python3
"""Telekung travel (style telekung) index.html generator. Twelve short takes trimmed to the clean lines (tools/cut.sh): hook, the problem,
the product, material, CTA; three cutaways (into a handbag, the fabric, folding), each over her voice and each covering a cut inside one take.
Motion text, SFX, music and transitions are added. No colour grade. Picture clips are muted; the voice is one continuous track.
Usage: python3 -I tools/build.py <project_dir>"""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE, FOOD, HAND = "50% 30%", "50% 50%", "50% 55%"
CLIPS = [  # id, out start, dur, origin   (source times in tools/cut.sh and EDL.md)
    ("c01_hook", 0, 3.8667, HAND),
    ("c02_set", 3.8667, 3.9, FACE),
    ("c03_ruang", 7.7667, 5.8, FACE),
    ("c04_tinggal", 13.5667, 2.9667, FACE),
    ("c05_nour", 16.5334, 4.2667, HAND),
    ("c06_tapak", 20.8001, 2.6, HAND),
    ("c07_ringan", 23.4001, 6.0667, HAND),
    ("c08_material", 29.4668, 7.1, FACE),
    ("c09_lycra", 36.5668, 3.1333, FACE),
    ("c10_border", 39.7001, 4.8667, FACE),
    ("c11_terbang", 44.5668, 2.7333, FACE),
    ("c12_cari", 47.3001, 2.3, HAND),
    ("c13_cta", 49.6001, 5.8, HAND),
]
TOTAL = 55.4001
BROLL = [  # cutaways over her voice, each on what she is saying
    ("x1_handbag", 19.2001, 2.5, FOOD),  # "... daripada Hiqmah" into "korang tengok eh" (covers the cut inside w07)
    ("x3_lipat", 48.6001, 3.6, FOOD),  # timelapse of the fold, ~8.9x: "boleh dapatkan" into "telekung daripada Hiqmah ni" (covers the cut inside w01)
]
SNAPS = [("c01_hook", 3.36, 1.1), ("c06_tapak", 22.1601, 1.1), ("c07_ringan", 25.7801, 1.1), ("c11_terbang", 46.3735, 1.1)]  # "ada apa", "tapak tangan", "230 gram", "anti terbang"
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low
    ("sx-catch", "tok", 0.66, 0.26, 0.12),
    ("sx-chime", "chime-soft", 1.0, 2.5, 0.2),
    ("sx-cut0", "swish", 3.7667, 0.5, 0.14),
    ("sx-cut1", "swish", 7.6667, 0.5, 0.1),
    ("sx-cut2", "swish", 13.4667, 0.5, 0.1),
    ("sx-cut3", "swish", 16.4334, 0.5, 0.14),
    ("sx-cut4", "swish", 20.7001, 0.5, 0.1),
    ("sx-cut5", "swish", 23.3001, 0.5, 0.1),
    ("sx-cut6", "swish", 29.3668, 0.5, 0.14),
    ("sx-cut7", "swish", 36.4668, 0.5, 0.1),
    ("sx-cut8", "swish", 39.6001, 0.5, 0.1),
    ("sx-cut9", "swish", 44.4668, 0.5, 0.1),
    ("sx-cut10", "swish", 47.2001, 0.5, 0.14),
    ("sx-cut11", "swish", 49.5001, 0.5, 0.1),
    ("sx-br0", "swish", 19.1001, 0.5, 0.09),
    ("sx-br1", "swish", 48.5001, 0.5, 0.09),
    ("sx-p0", "bloop", 4.9067, 0.24, 0.14),
    ("sx-p1", "tok", 10.6067, 0.26, 0.14),
    ("sx-p2", "bloop", 12.7067, 0.24, 0.14),
    ("sx-p3", "tok", 15.1467, 0.26, 0.14),
    ("sx-p4", "bloop", 20.1334, 0.24, 0.14),
    ("sx-p5", "tok", 22.1401, 0.26, 0.14),
    ("sx-p6", "bloop", 25.7601, 0.24, 0.14),
    ("sx-p7", "tok", 27.9801, 0.26, 0.14),
    ("sx-p8", "bloop", 32.8401, 0.24, 0.14),
    ("sx-p9", "tok", 35.7001, 0.26, 0.14),
    ("sx-p10", "bloop", 37.8135, 0.24, 0.14),
    ("sx-p11", "tok", 40.9001, 0.26, 0.14),
    ("sx-p12", "bloop", 43.7401, 0.24, 0.14),
    ("sx-p13", "tok", 46.3535, 0.26, 0.14),
    ("sx-p14", "bloop", 48.5201, 0.24, 0.14),
    ("sx-p15", "tok", 52.5601, 0.26, 0.14),
    ("sx-notif", "notif-soft", 53.7001, 1.6, 0.12),
]
FLASH = [("fl1", 3.8667, 0.14), ("fl2", 7.7667, 0.08), ("fl3", 13.5667, 0.08), ("fl4", 16.5334, 0.14), ("fl5", 20.8001, 0.08), ("fl6", 23.4001, 0.08), ("fl7", 29.4668, 0.14), ("fl8", 36.5668, 0.08), ("fl9", 39.7001, 0.08), ("fl10", 44.5668, 0.08), ("fl11", 47.3001, 0.14), ("fl12", 49.6001, 0.08)]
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
