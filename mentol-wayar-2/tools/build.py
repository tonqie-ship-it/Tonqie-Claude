#!/usr/bin/env python3
"""Mentol + wayar 2 (style telekung) index.html generator. The user cut this video: the cuts and the voice are kept as they are;
only motion text, SFX, music, transitions at the cuts and the grade are added. Picture clips are muted; the voice is one continuous track.
Usage: python3 -I tools/build.py <project_dir>, then tools/grade.sh (regenerating wipes the grade)."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE, PROD = "50% 20%", "50% 50%"  # FACE pivots near the top of her head so the zooms never push it into the text band
FR = [  # id, first frame, end frame, origin   (= source frames: nothing is removed; split only at the user's cuts)
    ("c01_hook", 0, 145, FACE), ("c02_kos", 145, 290, FACE), ("c03_gelap", 290, 662, PROD), ("c04_kandang", 662, 702, PROD),
    ("c05_7meter", 702, 910, PROD), ("c06_suis", 910, 1000, PROD), ("c07_nyala", 1000, 1026, PROD), ("c08_consider", 1026, 1210, FACE),
    ("c09_siap", 1210, 1295, FACE), ("c10_watt", 1295, 1581, FACE), ("c11_murah", 1581, 1776, FACE),
]
# starts sit 1-2 ms before the frame time: a start rounded up (9.667 > 290/30) leaves one black frame on the cut
T0 = lambda f: 0 if f == 0 else int(f / 30 * 1000 - 1) / 1000
CLIPS = [(c, T0(a), round((59.2 if b == 1776 else T0(b)) - T0(a), 3), o) for c, a, b, o in FR]
TOTAL = 59.2
BROLL = []
SNAPS = [("c01_hook", 2.66, 1.1), ("c05_7meter", 26.3, 1.1), ("c09_siap", 42.1, 1.1), ("c10_watt", 47.6, 1.1), ("c11_murah", 54.18, 1.1)]  # "tak perlu", "7 meter", "suis", "sangat terang", "murah"
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low under the voice
    ("sx-chime", "chime-soft", 0.15, 2.5, 0.18), ("sx-blp1", "bloop", 2.64, 0.24, 0.14),
    ("sx-sw1", "swish", 4.72, 0.5, 0.12), ("sx-tok1", "tok", 7.62, 0.26, 0.16),
    ("sx-sw2", "swish", 9.5, 0.5, 0.15), ("sx-tok2", "tok", 16.18, 0.26, 0.16),
    ("sx-clk1", "click-soft", 19.68, 0.39, 0.14), ("sx-clk2", "click-soft", 21.78, 0.39, 0.16),  # her lamp goes off / on in the picture
    ("sx-sw3", "swish", 23.23, 0.5, 0.15), ("sx-blp2", "bloop", 26.28, 0.24, 0.14),
    ("sx-sw4", "swish", 30.2, 0.5, 0.1), ("sx-clk3", "click-soft", 33.32, 0.39, 0.16),  # lamp on
    ("sx-sw5", "swish", 34.03, 0.5, 0.15), ("sx-sw6", "swish", 40.2, 0.5, 0.11), ("sx-tok3", "tok", 42.08, 0.26, 0.16),
    ("sx-sw7", "swish", 43.03, 0.5, 0.11), ("sx-tok4", "tok", 46.06, 0.26, 0.15), ("sx-spk", "chime-soft", 47.58, 2.0, 0.1),
    ("sx-sw8", "swish", 52.56, 0.5, 0.12), ("sx-blp3", "bloop", 54.16, 0.24, 0.14),
    ("sx-notif", "notif-soft", 56.6, 2.4, 0.09),
]
FLASH = [("fl1", 4.8333, 0.12), ("fl4", 40.3333, 0.12), ("fl5", 43.1667, 0.12), ("fl6", 52.7, 0.14), ("fl7", 30.3333, 0.07), ("fl8", 33.3333, 0.12)]
SWEEP = [("sw1", 9.6667, 0.5), ("sw2", 23.4, 0.42), ("sw3", 34.2, 0.5)]  # scene changes room <-> night: a warm light leak passes over the cut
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
        background: radial-gradient(110% 70% at 50% 35%, rgba(255,246,232,1) 0%, rgba(255,240,225,0.5) 50%, rgba(255,240,225,0) 85%); }}
      .sweep {{ position: absolute; left: -200px; top: -100px; width: 1480px; height: 2120px; opacity: 0; pointer-events: none; z-index: 41; mix-blend-mode: screen;
        background: linear-gradient(100deg, rgba(255,214,160,0) 8%, rgba(255,214,160,0.55) 34%, rgba(255,244,226,1) 50%, rgba(255,205,150,0.55) 66%, rgba(255,205,150,0) 92%); }}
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
