#!/usr/bin/env python3
"""Plastic Steel Mud (style telekung): index.html. Picture = assets/footage/main.mp4 from tools/compose.sh;
tools/render4k.sh renders only the text (transparent) and lays it over the 4K picture. Usage: python3 -I tools/build.py <project_dir>"""
import os, sys
P = sys.argv[1]
TOTAL = 82.300
SFX = [  # id, file, start, vol: swishes at the transitions, taps on key words
    ("sw217", "swish", 7.068, 0.05),
    ("sw324", "swish", 10.635, 0.08),
    ("sw553", "swish", 18.268, 0.08),
    ("sw616", "swish", 20.368, 0.08),
    ("sw748", "swish", 24.768, 0.05),
    ("sw846", "swish", 28.035, 0.08),
    ("sw938", "swish", 31.102, 0.08),
    ("sw1023", "swish", 33.935, 0.08),
    ("sw1086", "swish", 36.035, 0.08),
    ("sw1279", "swish", 42.468, 0.05),
    ("sw1416", "swish", 47.035, 0.08),
    ("sw1478", "swish", 49.102, 0.05),
    ("sw1590", "swish", 52.835, 0.05),
    ("sw1700", "swish", 56.502, 0.08),
    ("sw1800", "swish", 59.835, 0.05),
    ("sw1900", "swish", 63.168, 0.05),
    ("sw1979", "swish", 65.802, 0.08),
    ("sw2118", "swish", 70.435, 0.05),
    ("sw2256", "swish", 75.035, 0.08),
    ("x0", "chime-soft", 0.1, 0.13),
    ("x1", "tok", 4.04, 0.09),
    ("x2", "tok", 5.38, 0.11),
    ("x3", "chime-soft", 9.2, 0.11),
    ("x4", "bloop", 12.6, 0.12),
    ("x5", "bloop", 16.4, 0.12),
    ("x6", "tok", 19.42, 0.1),
    ("x7", "tok", 22.59, 0.09),
    ("x8", "tok", 25.99, 0.09),
    ("x9", "tok", 29.09, 0.09),
    ("x10", "tok", 31.61, 0.09),
    ("x11", "tok", 34.87, 0.09),
    ("x12", "tok", 40.69, 0.09),
    ("x13", "tok", 53.83, 0.09),
    ("x14", "tok", 58.07, 0.09),
    ("x15", "tok", 71.19, 0.09),
    ("x16", "chime-soft", 42.73, 0.1),
    ("x17", "bloop", 44.65, 0.11),
    ("x18", "bloop", 47.33, 0.11),
    ("x19", "bloop", 49.75, 0.11),
    ("x20", "bloop", 62.77, 0.11),
    ("x21", "bloop", 64.09, 0.11),
    ("x22", "bloop", 64.89, 0.11),
    ("x23", "bloop", 65.21, 0.11),
    ("x24", "tok", 75.65, 0.1),
    ("x25", "tok", 76.75, 0.11),
    ("x26", "chime-soft", 79.19, 0.1),
    ("x27", "bloop", 80.81, 0.12),
    ("x28", "bloop", 81.19, 0.12),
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
    auds.append(f'      <audio id="bgm" class="clip" src="assets/bgm/track.wav" data-start="0" data-duration="{TOTAL}" data-volume="0.24" data-fade-in="0.3" data-fade-out="1.2" data-track-index="9"></audio>')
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
