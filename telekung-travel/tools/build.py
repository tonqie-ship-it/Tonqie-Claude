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
    ("c01_hook", 0, 2.9667, HAND),
    ("c02_set", 2.9667, 3.9, FACE),
    ("c03_ruang", 6.8667, 5.8, FACE),
    ("c04_tinggal", 12.6667, 2.9667, FACE),
    ("c05_nour", 15.6334, 4.2667, HAND),
    ("c06_tapak", 19.9001, 2.6, HAND),
    ("c07_ringan", 22.5001, 6.0667, HAND),
    ("c08_material", 28.5668, 7.1, FACE),
    ("c09_lycra", 35.6668, 3.1333, FACE),
    ("c10_border", 38.8001, 4.8667, FACE),
    ("c11_terbang", 43.6668, 2.7333, FACE),
    ("c12_cari", 46.4001, 4.0, HAND),
    ("c13_cta", 50.4001, 5.8, HAND),
]
TOTAL = 56.2001
BROLL = [  # cutaways over her voice, each on what she is saying
    ("x1_handbag", 18.3001, 2.5, FOOD),  # "... daripada Hiqmah" into "korang tengok eh" (covers the cut inside w07)
    ("x2_kain", 34.9668, 2.5, FOOD),  # "awning dia ni" into "tengok kain jenis lycra" (covers the cut inside w05)
    ("x3_lipat", 49.4001, 3.6, FOOD),  # timelapse of the fold, ~8.9x: "boleh dapatkan" into "telekung daripada Hiqmah ni" (covers the cut inside w01)
]
SNAPS = [("c01_hook", 2.46, 1.1), ("c06_tapak", 21.2601, 1.1), ("c07_ringan", 24.8801, 1.1), ("c11_terbang", 45.4735, 1.1)]  # "ada apa", "tapak tangan", "230 gram", "anti terbang"
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low
    ("sx-chime", "chime-soft", 0.15, 2.5, 0.2),
    ("sx-cut0", "swish", 2.8667, 0.5, 0.14),
    ("sx-cut1", "swish", 6.7667, 0.5, 0.1),
    ("sx-cut2", "swish", 12.5667, 0.5, 0.1),
    ("sx-cut3", "swish", 15.5334, 0.5, 0.14),
    ("sx-cut4", "swish", 19.8001, 0.5, 0.1),
    ("sx-cut5", "swish", 22.4001, 0.5, 0.1),
    ("sx-cut6", "swish", 28.4668, 0.5, 0.14),
    ("sx-cut7", "swish", 35.5668, 0.5, 0.1),
    ("sx-cut8", "swish", 38.7001, 0.5, 0.1),
    ("sx-cut9", "swish", 43.5668, 0.5, 0.1),
    ("sx-cut10", "swish", 46.3001, 0.5, 0.14),
    ("sx-cut11", "swish", 50.3001, 0.5, 0.1),
    ("sx-br0", "swish", 18.2001, 0.5, 0.09),
    ("sx-br1", "swish", 34.8668, 0.5, 0.09),
    ("sx-br2", "swish", 49.3001, 0.5, 0.09),
    ("sx-p0", "bloop", 4.0067, 0.24, 0.14),
    ("sx-p1", "tok", 9.7067, 0.26, 0.14),
    ("sx-p2", "bloop", 11.8067, 0.24, 0.14),
    ("sx-p3", "tok", 14.2467, 0.26, 0.14),
    ("sx-p4", "bloop", 19.2334, 0.24, 0.14),
    ("sx-p5", "tok", 21.2401, 0.26, 0.14),
    ("sx-p6", "bloop", 24.8601, 0.24, 0.14),
    ("sx-p7", "tok", 27.0801, 0.26, 0.14),
    ("sx-p8", "bloop", 31.9401, 0.24, 0.14),
    ("sx-p9", "tok", 34.8001, 0.26, 0.14),
    ("sx-p10", "bloop", 36.9135, 0.24, 0.14),
    ("sx-p11", "tok", 40.0001, 0.26, 0.14),
    ("sx-p12", "bloop", 42.8401, 0.24, 0.14),
    ("sx-p13", "tok", 45.4535, 0.26, 0.14),
    ("sx-p14", "bloop", 47.6201, 0.24, 0.14),
    ("sx-p15", "tok", 53.3601, 0.26, 0.14),
    ("sx-notif", "notif-soft", 54.5001, 1.6, 0.12),
]
FLASH = [("fl1", 2.9667, 0.14), ("fl2", 6.8667, 0.08), ("fl3", 12.6667, 0.08), ("fl4", 15.6334, 0.14), ("fl5", 19.9001, 0.08), ("fl6", 22.5001, 0.08), ("fl7", 28.5668, 0.14), ("fl8", 35.6668, 0.08), ("fl9", 38.8001, 0.08), ("fl10", 43.6668, 0.08), ("fl11", 46.4001, 0.14), ("fl12", 50.4001, 0.08)]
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
