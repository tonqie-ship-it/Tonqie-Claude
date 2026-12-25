#!/usr/bin/env python3
"""Sampul buku (style telekung) index.html generator. The user cut this video: the cuts and the voice are kept as they are;
only motion text, SFX, music, transitions at the cuts and the grade are added. Picture clips are muted; the voice is one continuous track.
Usage: python3 -I tools/build.py <project_dir>, then tools/grade.sh (regenerating wipes the grade)."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE = "50% 85%"  # zooms pivot low, so the sheets move up, away from the text band
FROM = {"c02_percuma": (1.1, 1.06), "c03_buku": (1.04, 1.08), "c04_beli": (1.1, 1.09), "c08_cta": (1.1, 1.06)}
FR = [  # id, first frame, end frame, origin   (= source frames: nothing is removed; split only at the user's cuts)
    ("c01_hook", 0, 186, FACE), ("c02_percuma", 186, 251, FACE), ("c03_buku", 251, 611, FACE), ("c04_beli", 611, 631, FACE),
    ("c05_saiz", 631, 941, FACE), ("c06_guna", 941, 1258, FACE), ("c07_grab", 1258, 1522, FACE), ("c08_cta", 1522, 1624, FACE),
]
# starts sit 1-2 ms before the frame time: a start rounded up (9.667 > 290/30) leaves one black frame on the cut
T0 = lambda f: 0 if f == 0 else int(f / 30 * 1000 - 1) / 1000
TOTAL = 54.133
CLIPS = [(c, T0(a), round((TOTAL if b == 1624 else T0(b)) - T0(a), 3), o) for c, a, b, o in FR]
BF = [  # b-roll over the talking shots: id, first frame, end frame, origin (tools/broll.py)
    ("b1_buku", 388, 452, "50% 60%"), ("b2_kecil", 452, 482, "50% 30%"), ("b3_sederhana", 482, 516, "50% 30%"), ("b4_besar", 516, 556, "50% 30%"),
    ("b5_cabut", 1029, 1084, "50% 60%"), ("b6_tekan", 1084, 1115, "50% 60%"), ("b7_tampal", 1115, 1190, "60% 50%"), ("b8_siap", 1190, 1258, "50% 40%"),
    ("b9_sampul", 1326, 1392, "60% 40%"),
]
BROLL = [(c, T0(a), round(T0(b) - T0(a), 3), o) for c, a, b, o in BF]
SNAPS = [("c01_hook", 4.14, 1.11), ("c05_saiz", 28.69, 1.12), ("c06_guna", 33.33, 1.11), ("c07_grab", 49.63, 1.12)]  # "10 keping lagi", "40 keping", "jenis stiker", "berbaloi"
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low
    ("sx-chime", "chime-soft", 0.15, 2.5, 0.15), ("sx-blp1", "bloop", 4.12, 0.24, 0.15), ("sx-sw1", "swish", 6.1, 0.5, 0.12),
    ("sx-spk", "chime-soft", 7.1, 2.5, 0.1), ("sx-sw2", "swish", 8.2, 0.5, 0.14), ("sx-tok1", "tok", 10.34, 0.26, 0.13),
    ("sx-tok2", "tok", 14.0, 0.26, 0.13), ("sx-tok3", "tok", 17.54, 0.26, 0.13), ("sx-sw3", "swish", 20.93, 0.5, 0.1),
    ("sx-tok4", "tok", 21.59, 0.26, 0.15), ("sx-tok5", "tok", 24.07, 0.26, 0.15), ("sx-tok6", "tok", 26.73, 0.26, 0.15),
    ("sx-chime2", "chime-soft", 28.67, 2.5, 0.13), ("sx-sw4", "swish", 31.27, 0.5, 0.11), ("sx-tok7", "tok", 33.31, 0.26, 0.13),
    ("sx-swb1", "swish", 12.83, 0.5, 0.1), ("sx-tok10", "tok", 15.5, 0.26, 0.13), ("sx-tok11", "tok", 16.58, 0.26, 0.13), ("sx-swb2", "swish", 44.1, 0.5, 0.08), ("sx-sw5", "swish", 34.2, 0.5, 0.12), ("sx-clk1", "click-soft", 37.15, 0.39, 0.14), ("sx-tok8", "tok", 40.65, 0.26, 0.13),
    ("sx-sw6", "swish", 41.77, 0.5, 0.14), ("sx-blp2", "bloop", 43.13, 0.24, 0.14), ("sx-tok9", "tok", 45.67, 0.26, 0.12),
    ("sx-blp3", "bloop", 49.61, 0.24, 0.15), ("sx-sw7", "swish", 50.63, 0.5, 0.11), ("sx-notif", "notif-soft", 51.7, 2.4, 0.09),
]
FLASH = [("fl1", 6.2, 0.12), ("fl2", 20.3667, 0.06), ("fl3", 21.0333, 0.08), ("fl4", 31.3667, 0.11), ("fl5", 50.7333, 0.11),
         ("fl6", 12.9333, 0.09), ("fl7", 34.3, 0.1), ("fl8", 44.2, 0.07)]  # fl6-8: into the b-roll
SWEEP = [("sw1", 8.3667, 0.42), ("sw2", 41.9333, 0.42)]  # new topic / call to action: a neutral light leak passes over the cut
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
        f0, f1 = FROM.get(cid, (1.04, 1.08))
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: {f0}, transformOrigin: "{org}" }}, {{ scale: {f1}, duration: {r(t - st)}, ease: "power1.inOut" }}, {r(st)});')
        js.append(f'      tl.to("#cam-{cid}", {{ scale: {s}, duration: 0.14, ease: "power3.out" }}, {r(t)});')
        js.append(f'      tl.to("#cam-{cid}", {{ scale: {max(s - 0.06, f0):.2f}, duration: {r(st + du - t - 0.14)}, ease: "power1.inOut" }}, {r(t + 0.14)});')
    elif cid in FROM:
        f0, f1 = FROM[cid]
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: {f0}, transformOrigin: "{org}" }}, {{ scale: {f1}, duration: {r(du)}, ease: "power1.inOut" }}, {r(st)});')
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

for wid, t, o in SWEEP:  # peaks exactly on the cut
    js.append(f'      tl.fromTo("#{wid}", {{ x: -1500, opacity: 0 }}, {{ x: 0, opacity: {o}, duration: 0.22, ease: "power1.in" }}, {r(t - 0.22)});')
    js.append(f'      tl.to("#{wid}", {{ x: 1500, opacity: 0, duration: 0.36, ease: "power1.out" }}, {r(t)});')

auds, lanes = [], {}
for sid, f, st, du, vol in SFX:
    L = 3
    while any(not (st >= e or st + du <= s) for s, e in lanes.get(L, [])):
        L += 1
    lanes.setdefault(L, []).append((st, st + du))
    auds.append(f'      <audio id="{sid}" class="clip" src="assets/sfx/{f}.mp3" data-start="{r(st)}" data-duration="{r(du)}" data-volume="{vol}" data-fade-out="0.12" data-track-index="{L}"></audio>')
auds.append(f'      <audio id="voice" class="clip" src="assets/voice/voice.wav" data-start="0" data-duration="{r(TOTAL)}" data-volume="1" data-track-index="8"></audio>')
if MUSIC:
    auds.append(f'      <audio id="bgm" class="clip" src="assets/bgm/track.wav" data-start="0" data-duration="{r(TOTAL)}" data-volume="0.22" data-fade-in="0.3" data-fade-out="1.2" data-track-index="9"></audio>')

flashes = "\n".join(f'      <div id="{f}" class="flash"></div>' for f, *_ in FLASH)
flashes += "\n" + "\n".join(f'      <div id="{w}" class="sweep"></div>' for w, *_ in SWEEP)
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
        background: radial-gradient(110% 70% at 50% 35%, rgba(246,249,255,1) 0%, rgba(238,244,255,0.5) 50%, rgba(238,244,255,0) 85%); }}
      .sweep {{ position: absolute; left: -200px; top: -100px; width: 1480px; height: 2120px; opacity: 0; pointer-events: none; z-index: 41; mix-blend-mode: screen;
        background: linear-gradient(100deg, rgba(214,228,250,0) 8%, rgba(214,228,250,0.55) 34%, rgba(248,251,255,1) 50%, rgba(214,228,250,0.55) 66%, rgba(214,228,250,0) 92%); }}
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
