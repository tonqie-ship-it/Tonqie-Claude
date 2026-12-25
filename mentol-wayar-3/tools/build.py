#!/usr/bin/env python3
"""Mentol + wayar 3 (style telekung) index.html generator. The user cut this video: the cuts and the voice are kept as they are;
only motion text, SFX, music, transitions at the cuts and the grade are added. Picture clips are muted; the voice is one continuous track.
Usage: python3 -I tools/build.py <project_dir>, then tools/grade.sh (regenerating wipes the grade)."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE, PROD = "50% 20%", "50% 50%"  # FACE pivots near the top of her head so the zooms never push it into the text band
DROP = "50% 0%"  # room clips zoom from the top edge: her face moves down, away from the text above it
FROM = {"c03_outdoor": (1.08, 1.13), "c09_watt": (1.08, 1.11), "c10_pilih": (1.08, 1.12), "c11_cta": (1.08, 1.1)}  # start scale, scale before the snap / at the end (default 1.04, 1.08)
FR = [  # id, first frame, end frame, origin   (= source frames: nothing is removed; split only at the user's cuts)
    ("c01_hook", 0, 218, DROP), ("c02_set", 218, 712, DROP), ("c03_outdoor", 712, 799, DROP), ("c04_suis", 799, 864, PROD),
    ("c05_wayar", 864, 898, PROD), ("c06_porch", 898, 954, PROD), ("c07_ternakan", 954, 1040, PROD), ("c08_promo", 1040, 1110, DROP),
    ("c09_watt", 1110, 1263, DROP), ("c10_pilih", 1263, 1521, DROP), ("c11_cta", 1521, 1662, DROP),
]
# starts sit 1-2 ms before the frame time: a start rounded up (9.667 > 290/30) leaves one black frame on the cut
T0 = lambda f: 0 if f == 0 else int(f / 30 * 1000 - 1) / 1000
TOTAL = 55.4
CLIPS = [(c, T0(a), round((TOTAL if b == 1662 else T0(b)) - T0(a), 3), o) for c, a, b, o in FR]
BROLL = []
SNAPS = [("c01_hook", 3.5, 1.1), ("c02_set", 15.38, 1.1), ("c09_watt", 40.76, 1.14), ("c10_pilih", 49.7, 1.14), ("c11_cta", 51.1333, 1.13)]  # lamp on, "7 meter", "60 watt", "mampu milik", lamp on
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low; the switch clicks in the room are her own, only quieter
    ("sx-chime", "chime-soft", 0.15, 2.5, 0.16), ("sx-spk", "chime-soft", 3.5, 2.5, 0.12), ("sx-sw1", "swish", 7.16, 0.5, 0.12),
    ("sx-tok1", "tok", 9.64, 0.26, 0.15), ("sx-tok2", "tok", 12.08, 0.26, 0.13), ("sx-blp1", "bloop", 15.36, 0.24, 0.15),
    ("sx-tok3", "tok", 18.46, 0.26, 0.14), ("sx-sw2", "swish", 23.63, 0.5, 0.11), ("sx-sw3", "swish", 26.46, 0.5, 0.15),
    ("sx-tok4", "tok", 30.06, 0.26, 0.14), ("sx-tok5", "tok", 31.26, 0.26, 0.14), ("sx-tok6", "tok", 33.0, 0.26, 0.12),
    ("sx-clk1", "click-soft", 33.25, 0.39, 0.13), ("sx-clk2", "click-soft", 34.38, 0.39, 0.14),
    ("sx-sw4", "swish", 34.5, 0.5, 0.14), ("sx-blp2", "bloop", 36.1, 0.24, 0.14), ("sx-sw5", "swish", 36.9, 0.5, 0.1),
    ("sx-tok7", "tok", 40.74, 0.26, 0.15), ("sx-sw6", "swish", 42.0, 0.5, 0.11), ("sx-blp3", "bloop", 49.68, 0.24, 0.14),
    ("sx-sw7", "swish", 50.6, 0.5, 0.11), ("sx-notif", "notif-soft", 52.9, 2.4, 0.09),
]
FLASH = [("fl1", 7.2667, 0.12), ("fl2", 23.7333, 0.12), ("fl3", 28.8, 0.06), ("fl4", 29.9333, 0.06), ("fl5", 31.8, 0.07),
         ("fl6", 37.0, 0.11), ("fl7", 42.1, 0.11), ("fl8", 50.7, 0.11)]
SWEEP = [("sw1", 26.6333, 0.42), ("sw2", 34.6667, 0.42)]  # talking <-> close-up: a neutral light leak passes over the cut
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
