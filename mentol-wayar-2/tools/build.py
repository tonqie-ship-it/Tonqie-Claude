#!/usr/bin/env python3
"""Mentol + wayar 7 m, second video (style telekung) index.html generator: talking head (her voice) with her plug / switch / night shots from the second clip as B-roll, soft music, quiet soft SFX.
Usage: python3 -I tools/build.py <project_dir>, then tools/grade.sh (regenerating wipes the grade)."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE, PROD = "50% 15%", "50% 45%"
CLIPS = [  # id, out start, dur, origin   (source times in EDL.md)
    ("c01_hook", 0, 5.167, FACE),
    ("c02_wiring", 5.167, 30.0, FACE),   # 10.1-35.17 shows only her sleeve: fully covered by B-roll
    ("c03_suis", 35.167, 8.633, FACE),
    ("c04_cta", 43.8, 13.0, FACE),
]
TOTAL = 56.8
BROLL = [  # id, out start, dur, origin   (muted, from the second clip; b01/b02/b09/b10 slowed)
    ("b01_gelap", 10.1, 2.233, "50% 50%"),     # "terutama kalau dekat stor"
    ("b02_halaman", 12.333, 2.2, "50% 50%"),   # "belakang rumah ... tak ada lampu"
    ("b03_socket", 14.533, 3.167, "50% 40%"),  # "nak pasang lampu baru"
    ("b04_plug", 17.7, 3.367, "50% 30%"),      # "kalau ada socket berdekatan"
    ("b05_terang", 21.067, 3.7, "50% 35%"),    # "tak semestinya perlu wiring baru"
    ("b06_wayar", 24.767, 4.067, "50% 40%"),   # "wire sepanjang 7 meter"
    ("b07_nyala", 28.833, 2.9, "0% 0%")  ,     # "kedudukan socket tu sesuai"
    ("b08_tiang", 31.733, 1.867, "50% 40%"),   # "gunakan socket sedia ada"
    ("b09_malam", 33.6, 1.567, "50% 40%"),     # "tanpa perlu buat wiring baru"
    ("b10_suis", 35.167, 2.92, "50% 55%"),     # "wire dia dah siap ada switch on off"
    ("b11_cahaya", 41.95, 1.85, "50% 40%"),    # "cahaya dia pun sangat terang"
]
SNAPS = [("c01_hook", 2.95, 1.12), ("c02_wiring", 9.0, 1.12), ("c03_suis", 41.0, 1.12), ("c04_cta", 52.06, 1.12)]  # "tak perlu", "pening", "60 watt", "mampu milik"
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low
    ("sx-chime", "chime-soft", 0.15, 2.5, 0.2), ("sx-blp1", "bloop", 2.93, 0.24, 0.16),
    ("sx-sw1", "swish", 5.07, 0.5, 0.15), ("sx-tok1", "tok", 8.98, 0.26, 0.18),
    ("sx-sw2", "swish", 10.0, 0.5, 0.14), ("sx-tok2", "tok", 17.42, 0.26, 0.17),
    ("sx-blp2", "bloop", 22.98, 0.24, 0.15), ("sx-blp3", "bloop", 27.38, 0.24, 0.16),
    ("sx-sw3", "swish", 35.07, 0.5, 0.14), ("sx-tok3", "tok", 36.84, 0.26, 0.18),
    ("sx-blp4", "bloop", 40.98, 0.24, 0.16), ("sx-sw4", "swish", 43.7, 0.5, 0.14),
    ("sx-blp5", "bloop", 52.04, 0.24, 0.16), ("sx-notif", "notif-soft", 55.0, 1.8, 0.12),
]
FLASH = [("fl1", 5.167, 0.14), ("fl2", 10.1, 0.12), ("fl3", 35.167, 0.14), ("fl4", 38.087, 0.12), ("fl5", 43.8, 0.14)]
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
