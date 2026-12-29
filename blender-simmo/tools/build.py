#!/usr/bin/env python3
"""Blender Simmo (style telekung): index.html. Picture = assets/footage/main.mp4 from tools/compose.sh;
tools/render4k.sh renders only the text (transparent) and lays it over the 4K picture. Usage: python3 -I tools/build.py <project_dir>"""
import os, sys
P = sys.argv[1]
TOTAL = 58.4
SFX = [  # id, file, start, vol: swishes at the transitions, taps on key words
    ("sw175", "swish", 5.668, 0.11),
    ("sw532", "swish", 17.568, 0.1),
    ("sw638", "swish", 21.102, 0.06),
    ("sw858", "swish", 28.435, 0.11),
    ("sw1046", "swish", 34.702, 0.1),
    ("sw1271", "swish", 42.202, 0.07),
    ("sw1496", "swish", 49.702, 0.1),
    ("x0", "chime-soft", 0.15, 0.13),
    ("x1", "bloop", 2.6, 0.12),
    ("x2", "tok", 4.42, 0.11),
    ("x3", "bloop", 7.2, 0.13),
    ("x4", "bloop", 9.55, 0.13),
    ("x5", "bloop", 12.85, 0.13),
    ("x6", "bloop", 14.6, 0.13),
    ("x7", "tok", 16.45, 0.11),
    ("x8", "tok", 18.66, 0.11),
    ("x9", "chime-soft", 23.36, 0.11),
    ("x10", "tok", 27.5, 0.12),
    ("x11", "tok", 29.05, 0.11),
    ("x12", "tok", 35.2, 0.11),
    ("x13", "tok", 38.8, 0.11),
    ("x14", "tok", 42.9, 0.11),
    ("x15", "tok", 46.5, 0.11),
    ("x16", "bloop", 50.62, 0.13),
    ("x17", "bloop", 52.72, 0.13),
    ("x18", "bloop", 56.7, 0.11),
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
    auds.append(f'      <audio id="bgm" class="clip" src="assets/bgm/track.wav" data-start="0" data-duration="{TOTAL}" data-volume="0.28" data-fade-in="0.3" data-fade-out="1.2" data-track-index="9"></audio>')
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
