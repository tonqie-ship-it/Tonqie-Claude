#!/usr/bin/env python3
"""Perfume Solacity Dusk Anchor in the car (style telekung): index.html. Picture = assets/footage/main.mp4 from tools/compose.py;
tools/render.sh renders only the text (transparent) and lays it over that picture. Usage: python3 -I tools/build.py <project_dir>"""
import os, sys
P = sys.argv[1]
TOTAL = 65.767
SFX = [  # id, file, start, vol: swishes at the bigger transitions, taps on key words
    ("sw266", "swish", 8.702, 0.13),
    ("sw325", "swish", 10.668, 0.09),
    ("sw453", "swish", 14.935, 0.08),
    ("sw504", "swish", 16.635, 0.09),
    ("sw722", "swish", 23.902, 0.13),
    ("sw910", "swish", 30.168, 0.06),
    ("sw1008", "swish", 33.435, 0.1),
    ("sw1115", "swish", 37.002, 0.06),
    ("sw1215", "swish", 40.335, 0.11),
    ("sw1396", "swish", 46.368, 0.12),
    ("sw1455", "swish", 48.335, 0.11),
    ("sw1523", "swish", 50.602, 0.08),
    ("sw1570", "swish", 52.168, 0.11),
    ("chime", "chime-soft", 0.15, 0.13),
    ("blp1", "bloop", 2.62, 0.13),
    ("tok1", "tok", 7.06, 0.12),
    ("tok2", "tok", 9.9, 0.1),
    ("tok3", "tok", 12.76, 0.11),
    ("blp2", "bloop", 15.56, 0.12),
    ("tok5", "tok", 17.0, 0.12),
    ("blp3", "bloop", 18.8, 0.13),
    ("tok6", "tok", 22.66, 0.11),
    ("chime2", "chime-soft", 25.0, 0.1),
    ("blp4", "bloop", 29.8, 0.13),
    ("blp5", "bloop", 31.24, 0.13),
    ("blp6", "bloop", 32.86, 0.13),
    ("tok8", "tok", 36.5, 0.12),
    ("tok9", "tok", 41.06, 0.12),
    ("blp7", "bloop", 44.66, 0.14),
    ("tok10", "tok", 48.96, 0.12),
    ("chime3", "chime-soft", 52.6, 0.12),
    ("tok11", "tok", 53.8, 0.11),
    ("sw1664", "swish", 55.302, 0.12),
    ("blp8", "bloop", 57.66, 0.12),
    ("tok12", "tok", 59.5, 0.13),
    ("tok13", "tok", 62.34, 0.12),
    ("blp9", "bloop", 63.6, 0.13),
    ("notif", "notif-soft", 64.3, 0.07),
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
