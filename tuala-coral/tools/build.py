#!/usr/bin/env python3
"""Tuala mandi coral fleece (style telekung) index.html generator. Five talking takes trimmed to the clean lines (tools/cut.sh): the absorbency
test first, then size and fit, tips, promo, CTA; three short cutaways from the same takes, each over her voice.
Motion text, SFX, music and transitions are added. No colour grade (the user wants the original colours). Picture clips are muted; the voice is one continuous track.
Usage: python3 -I tools/build.py <project_dir>"""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE, FOOD, HAND = "50% 38%", "50% 50%", "50% 45%"
CLIPS = [  # id, out start, dur, origin   (source times in tools/cut.sh and EDL.md)
    ("c01_hook", 0, 6.8, FACE),
    ("c02_kerusi", 6.8, 3.4667, HAND),
    ("c03_kering", 10.2667, 3.2333, HAND),
    ("c04_tangan", 13.5, 4.6667, HAND),
    ("c05_keringtgn", 18.1667, 2.9667, HAND),
    ("c06_saiz", 21.1334, 8.8333, FACE),
    ("c07_dewasa", 29.9667, 5.9, FACE),
    ("c08_dada", 35.8667, 3.2, FACE),
    ("c09_tips", 39.0667, 3.5667, FACE),
    ("c10_basuh", 42.6334, 2.8, FACE),
    ("c11_sangkut", 45.4334, 5.0333, FACE),
    ("c12_tebal", 50.4667, 4.6, FACE),
    ("c13_promo", 55.0667, 5.3333, FACE),
    ("c14_cta", 60.4, 5.0667, FACE),
]
TOTAL = 65.4667
BROLL = [  # cutaways over her voice, each on what she is saying
    ("x1_lebar", 24.7334, 1.8333, FOOD),  # "70 x 140 cm"
    ("x2_tekstur", 50.7, 2.0, FOOD),  # "nak kata tebal sangat tak, nipis sangat pun tak"
    ("x3_bentang", 57.3, 2.0, FOOD),  # "kalau korang nak beli 2 pieces boleh"
]
SNAPS = [("c01_hook", 1.7, 1.1), ("c03_kering", 12.9134, 1.1), ("c05_keringtgn", 20.6067, 1.1), ("c08_dada", 38.5067, 1.1), ("c14_cta", 63.4533, 1.1)]  # "absorbent", "kering", "kering", "lutut", "warna"
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low
    ("sx-chime", "chime-soft", 0.15, 2.5, 0.2),
    ("sx-cut0", "swish", 6.7, 0.5, 0.14),
    ("sx-cut1", "swish", 10.1667, 0.5, 0.1),
    ("sx-cut2", "swish", 13.4, 0.5, 0.1),
    ("sx-cut3", "swish", 18.0667, 0.5, 0.1),
    ("sx-cut4", "swish", 21.0334, 0.5, 0.14),
    ("sx-cut5", "swish", 29.8667, 0.5, 0.1),
    ("sx-cut6", "swish", 35.7667, 0.5, 0.1),
    ("sx-cut7", "swish", 38.9667, 0.5, 0.14),
    ("sx-cut8", "swish", 42.5334, 0.5, 0.1),
    ("sx-cut9", "swish", 45.3334, 0.5, 0.1),
    ("sx-cut10", "swish", 50.3667, 0.5, 0.1),
    ("sx-cut11", "swish", 54.9667, 0.5, 0.14),
    ("sx-cut12", "swish", 60.3, 0.5, 0.1),
    ("sx-br0", "swish", 24.6334, 0.5, 0.09),
    ("sx-br1", "swish", 50.6, 0.5, 0.09),
    ("sx-br2", "swish", 57.2, 0.5, 0.09),
    ("sx-p0", "bloop", 6.48, 0.24, 0.14),
    ("sx-p1", "tok", 8.82, 0.26, 0.14),
    ("sx-p2", "bloop", 12.8934, 0.24, 0.14),
    ("sx-p3", "tok", 16.54, 0.26, 0.14),
    ("sx-p4", "bloop", 20.5867, 0.24, 0.14),
    ("sx-p5", "tok", 24.7134, 0.26, 0.14),
    ("sx-p6", "bloop", 32.5934, 0.24, 0.14),
    ("sx-p7", "tok", 38.4867, 0.26, 0.14),
    ("sx-p8", "bloop", 41.6867, 0.24, 0.14),
    ("sx-p9", "tok", 44.3467, 0.26, 0.14),
    ("sx-p10", "bloop", 49.1667, 0.24, 0.14),
    ("sx-p11", "tok", 51.9, 0.26, 0.14),
    ("sx-p12", "bloop", 53.58, 0.24, 0.14),
    ("sx-p13", "tok", 57.98, 0.26, 0.14),
    ("sx-p14", "bloop", 63.4333, 0.24, 0.14),
    ("sx-notif", "notif-soft", 63.7667, 1.6, 0.12),
]
FLASH = [("fl1", 6.8, 0.14), ("fl2", 10.2667, 0.08), ("fl3", 13.5, 0.08), ("fl4", 18.1667, 0.08), ("fl5", 21.1334, 0.14), ("fl6", 29.9667, 0.08), ("fl7", 35.8667, 0.08), ("fl8", 39.0667, 0.14), ("fl9", 42.6334, 0.08), ("fl10", 45.4334, 0.08), ("fl11", 50.4667, 0.08), ("fl12", 55.0667, 0.14), ("fl13", 60.4, 0.08)]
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
