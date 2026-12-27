#!/usr/bin/env python3
"""Perfume Solacity Dusk Anchor, top/middle/base note (style telekung): index.html. Picture = assets/footage/main.mp4 from tools/compose.sh;
tools/render4k.sh renders only the text (transparent) and lays it over the 4K picture. Usage: python3 -I tools/build.py <project_dir>"""
import os, sys
P = sys.argv[1]
TOTAL = 68.633
SFX = [  # id, file, start, vol: swishes at the bigger transitions, taps on key words
    ("sw148", "swish", 4.768, 0.11),
    ("sw218", "swish", 7.102, 0.1),
    ("sw293", "swish", 9.602, 0.11),
    ("sw562", "swish", 18.568, 0.11),
    ("sw609", "swish", 20.135, 0.07),
    ("sw667", "swish", 22.068, 0.12),
    ("sw736", "swish", 24.368, 0.08),
    ("sw958", "swish", 31.768, 0.12),
    ("sw1062", "swish", 35.235, 0.11),
    ("sw1294", "swish", 42.968, 0.1),
    ("sw1343", "swish", 44.602, 0.08),
    ("sw1541", "swish", 51.202, 0.12),
    ("sw1670", "swish", 55.502, 0.06),
    ("sw1790", "swish", 59.502, 0.1),
    ("sw1876", "swish", 62.368, 0.1),
    ("chime", "chime-soft", 0.15, 0.13),
    ("blp1", "bloop", 3.62, 0.13),
    ("tok1", "tok", 8.0, 0.12),
    ("blp2", "bloop", 11.22, 0.14),
    ("tok2", "tok", 14.56, 0.11),
    ("tok3", "tok", 20.6, 0.11),
    ("blp3", "bloop", 21.56, 0.13),
    ("blp4", "bloop", 23.88, 0.14),
    ("tok4", "tok", 26.92, 0.11),
    ("tok5", "tok", 29.28, 0.11),
    ("tok6", "tok", 31.06, 0.12),
    ("tok7", "tok", 35.54, 0.11),
    ("blp5", "bloop", 36.86, 0.13),
    ("blp6", "bloop", 40.0, 0.14),
    ("tok8", "tok", 41.72, 0.11),
    ("tok9", "tok", 43.52, 0.11),
    ("chime2", "chime-soft", 45.76, 0.1),
    ("blp7", "bloop", 48.36, 0.13),
    ("blp8", "bloop", 50.76, 0.13),
    ("tok10", "tok", 53.98, 0.12),
    ("tok11", "tok", 56.48, 0.12),
    ("tok12", "tok", 58.74, 0.11),
    ("chime3", "chime-soft", 60.7, 0.1),
    ("tok13", "tok", 64.78, 0.12),
    ("blp9", "bloop", 67.7, 0.13),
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
