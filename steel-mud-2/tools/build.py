#!/usr/bin/env python3
"""Plastic Steel Mud (style telekung): index.html. Picture = assets/footage/main.mp4 from tools/compose.sh;
tools/render4k.sh renders only the text (transparent) and lays it over the 4K picture. Usage: python3 -I tools/build.py <project_dir>"""
import os, sys
P = sys.argv[1]
TOTAL = 73.433
SFX = [  # id, file, start, vol: swishes at the transitions, taps on key words
    ("sw217", "swish", 7.068, 0.06),
    ("sw324", "swish", 10.635, 0.09),
    ("sw553", "swish", 18.268, 0.09),
    ("sw616", "swish", 20.368, 0.09),
    ("sw814", "swish", 26.968, 0.05),
    ("sw1018", "swish", 33.768, 0.09),
    ("sw1138", "swish", 37.768, 0.05),
    ("sw1306", "swish", 43.368, 0.09),
    ("sw1378", "swish", 45.768, 0.09),
    ("sw1498", "swish", 49.768, 0.05),
    ("sw1750", "swish", 58.168, 0.05),
    ("sw1930", "swish", 64.168, 0.09),
    ("sw1990", "swish", 66.168, 0.09),
    ("x0", "chime-soft", 0.1, 0.13),
    ("x1", "tok", 4.04, 0.09),
    ("x2", "tok", 5.38, 0.11),
    ("x3", "chime-soft", 9.2, 0.11),
    ("x4", "bloop", 12.6, 0.12),
    ("x5", "bloop", 16.4, 0.12),
    ("x6", "tok", 19.42, 0.1),
    ("x7", "tok", 66.78, 0.1),
    ("x8", "tok", 67.88, 0.11),
    ("x9", "chime-soft", 70.32, 0.1),
    ("x10", "bloop", 71.94, 0.12),
    ("x11", "bloop", 72.32, 0.12),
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
