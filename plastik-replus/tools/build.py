#!/usr/bin/env python3
"""Plastik RePlus (style telekung): index.html. Picture = assets/footage/main.mp4 from tools/compose.sh;
tools/render4k.sh renders only the text (transparent) and lays it over the 4K picture. Usage: python3 -I tools/build.py <project_dir>"""
import os, sys
P = sys.argv[1]
TOTAL = 57.967
SFX = [  # id, file, start, vol: swishes at the transitions, taps on key words
    ("sw168", "swish", 5.435, 0.11),
    ("sw422", "swish", 13.902, 0.09),
    ("sw488", "swish", 16.102, 0.06),
    ("sw646", "swish", 21.368, 0.11),
    ("sw779", "swish", 25.802, 0.11),
    ("sw883", "swish", 29.268, 0.1),
    ("sw940", "swish", 31.168, 0.11),
    ("sw1242", "swish", 41.235, 0.05),
    ("sw1319", "swish", 43.802, 0.07),
    ("sw1396", "swish", 46.368, 0.1),
    ("x0", "chime-soft", 0.12, 0.13),
    ("x1", "bloop", 2.86, 0.13),
    ("x2", "tok", 4.32, 0.1),
    ("x3", "bloop", 5.98, 0.13),
    ("x4", "tok", 9.72, 0.1),
    ("x5", "bloop", 10.4, 0.1),
    ("x6", "bloop", 11.72, 0.1),
    ("x7", "bloop", 14.28, 0.13),
    ("x8", "tok", 17.48, 0.11),
    ("x9", "tok", 19.22, 0.11),
    ("x10", "bloop", 23.62, 0.13),
    ("x11", "chime-soft", 27.5, 0.12),
    ("x12", "tok", 29.74, 0.11),
    ("x13", "bloop", 31.54, 0.13),
    ("x14", "tok", 34.48, 0.11),
    ("x15", "tok", 37.4, 0.1),
    ("x16", "tok", 40.02, 0.11),
    ("x17", "tok", 45.0, 0.11),
    ("x18", "chime-soft", 46.95, 0.11),
    ("x19", "tok", 52.3, 0.11),
    ("x20", "bloop", 53.88, 0.12),
    ("x21", "bloop", 54.3, 0.12),
    ("x22", "bloop", 54.76, 0.12),
    ("x23", "bloop", 55.94, 0.11),
]
DUR = {"chime-soft": 2.5, "bloop": 0.24, "tok": 0.26, "notif-soft": 1.45, "swish": 0.50}
r = lambda x: f"{x:.3f}".rstrip("0").rstrip(".")
auds, lanes = [], {}
for sid, f, st, vol in SFX:
    L = 3
    while any(not (st >= e or st + DUR[f] <= s) for s, e in lanes.get(L, [])): L += 1
    lanes.setdefault(L, []).append((st, st + DUR[f]))
    auds.append(f'      <audio id="sx-{sid}" class="clip" src="assets/sfx/{f}.mp3" data-start="{r(st)}" data-duration="{DUR[f]}" data-volume="{vol}" data-fade-out="0.12" data-track-index="{L}"></audio>')
auds.append(f'      <audio id="voice" class="clip" src="assets/voice/voice.wav" data-start="0" data-duration="{TOTAL}" data-volume="1" data-track-index="8"></audio>')
if os.path.exists(f"{P}/assets/bgm/track.wav"):
    auds.append(f'      <audio id="bgm" class="clip" src="assets/bgm/track.wav" data-start="0" data-duration="{TOTAL}" data-volume="0.22" data-fade-in="0.3" data-fade-out="1.2" data-track-index="9"></audio>')
open(f"{P}/index.html", "w").write(f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      #main {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <video id="main" class="clip" src="assets/footage/main.mp4" data-start="0" data-duration="{TOTAL}" data-track-index="0" muted playsinline></video>
      <div id="overlays" data-composition-id="overlays" data-composition-src="compositions/overlays.html" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:50"></div>
{chr(10).join(auds)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
