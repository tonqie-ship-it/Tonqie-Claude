#!/usr/bin/env python3
"""Cadar KUN AirySoft (style telekung): index.html. Picture = assets/footage/main.mp4 from tools/compose.py; tools/render.sh renders only the text
(transparent) and lays it over that picture. Usage: python3 -I tools/build.py <project_dir>"""
import os, sys
P = sys.argv[1]
TOTAL = 57.1
SFX = [  # id, file, start, vol: swishes at the bigger transitions, taps on key words
    ("sw135", "swish", 4.335, 0.11),
    ("sw328", "swish", 10.768, 0.07),
    ("sw526", "swish", 17.368, 0.12),
    ("sw659", "swish", 21.802, 0.09),
    ("sw891", "swish", 29.535, 0.11),
    ("sw973", "swish", 32.268, 0.1),
    ("sw1037", "swish", 34.402, 0.1),
    ("sw1131", "swish", 37.535, 0.05),
    ("sw1403", "swish", 46.602, 0.08),
    ("sw1530", "swish", 50.835, 0.08),
    ("chime", "chime-soft", 0.15, 0.13),
    ("blp1", "bloop", 0.94, 0.13),
    ("blp2", "bloop", 6.34, 0.13),
    ("blp3", "bloop", 9.0, 0.13),
    ("blp4", "bloop", 11.58, 0.13),
    ("tok1", "tok", 13.0, 0.12),
    ("blp5", "bloop", 16.06, 0.14),
    ("tok2", "tok", 18.96, 0.11),
    ("tok3", "tok", 20.24, 0.11),
    ("blp6", "bloop", 24.28, 0.13),
    ("tok4", "tok", 26.36, 0.1),
    ("blp7", "bloop", 28.0, 0.13),
    ("blp8", "bloop", 30.4, 0.13),
    ("blp9", "bloop", 32.86, 0.13),
    ("blp10", "bloop", 35.9, 0.13),
    ("tok5", "tok", 38.46, 0.11),
    ("tok6", "tok", 39.76, 0.11),
    ("tok7", "tok", 40.44, 0.11),
    ("tok8", "tok", 40.88, 0.11),
    ("tok9", "tok", 44.36, 0.11),
    ("tok10", "tok", 48.28, 0.11),
    ("chime2", "chime-soft", 49.88, 0.1),
    ("blp11", "bloop", 51.76, 0.14),
    ("tok11", "tok", 53.48, 0.12),
    ("tok12", "tok", 54.94, 0.12),
    ("blp12", "bloop", 56.22, 0.13),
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
    auds.append(f'      <audio id="bgm" class="clip" src="assets/bgm/track.wav" data-start="0" data-duration="{TOTAL}" data-volume="0.2" data-fade-in="0.3" data-fade-out="1.2" data-track-index="9"></audio>')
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
