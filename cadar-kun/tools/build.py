#!/usr/bin/env python3
"""Cadar KUN AirySoft (style telekung): index.html. Picture = assets/footage/main.mp4 from tools/compose.py; tools/render.sh renders only the text
(transparent) and lays it over that picture. Usage: python3 -I tools/build.py <project_dir>"""
import os, sys
P = sys.argv[1]
TOTAL = 72.767
SFX = [  # id, file, start, vol: swishes at the bigger transitions, taps on key words
    ("sw183", "swish", 5.935, 0.12),
    ("sw333", "swish", 10.935, 0.07),
    ("sw560", "swish", 18.502, 0.13),
    ("sw720", "swish", 23.835, 0.11),
    ("sw994", "swish", 32.968, 0.07),
    ("sw1079", "swish", 35.802, 0.12),
    ("sw1392", "swish", 46.235, 0.11),
    ("sw1569", "swish", 52.135, 0.09),
    ("sw1806", "swish", 60.035, 0.08),
    ("chime", "chime-soft", 0.15, 0.13),
    ("blp1", "bloop", 2.98, 0.13),
    ("tok1", "tok", 8.9, 0.11),
    ("tok2", "tok", 12.1, 0.11),
    ("tok3", "tok", 14.3, 0.11),
    ("blp2", "bloop", 15.66, 0.12),
    ("blp3", "bloop", 17.36, 0.12),
    ("chime2", "chime-soft", 21.1, 0.1),
    ("tok4", "tok", 22.78, 0.11),
    ("blp4", "bloop", 25.9, 0.13),
    ("blp5", "bloop", 26.48, 0.13),
    ("tok5", "tok", 28.26, 0.11),
    ("tok6", "tok", 32.54, 0.12),
    ("blp6", "bloop", 34.2, 0.12),
    ("blp7", "bloop", 34.98, 0.12),
    ("blp8", "bloop", 38.3, 0.13),
    ("blp9", "bloop", 39.86, 0.13),
    ("blp10", "bloop", 41.0, 0.13),
    ("tok7", "tok", 44.76, 0.12),
    ("tok8", "tok", 48.58, 0.11),
    ("tok9", "tok", 51.04, 0.11),
    ("chime3", "chime-soft", 53.88, 0.12),
    ("tok10", "tok", 57.44, 0.11),
    ("blp11", "bloop", 61.54, 0.14),
    ("tok11", "tok", 64.0, 0.11),
    ("tok12", "tok", 67.34, 0.12),
    ("tok13", "tok", 69.24, 0.12),
    ("blp12", "bloop", 71.32, 0.13),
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
