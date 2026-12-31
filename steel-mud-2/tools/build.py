#!/usr/bin/env python3
"""Plastic Steel Mud (style telekung): index.html. Picture = assets/footage/main.mp4 from tools/compose.sh;
tools/render4k.sh renders only the text (transparent) and lays it over the 4K picture. Usage: python3 -I tools/build.py <project_dir>"""
import os, sys
P = sys.argv[1]
TOTAL = 68.867
SFX = [  # id, file, start, vol: swishes at the transitions, taps on key words
    ("sw217", "swish", 7.068, 0.05),
    ("sw324", "swish", 10.635, 0.08),
    ("sw553", "swish", 18.268, 0.08),
    ("sw616", "swish", 20.368, 0.08),
    ("sw723", "swish", 23.935, 0.05),
    ("sw811", "swish", 26.868, 0.08),
    ("sw910", "swish", 30.168, 0.08),
    ("sw988", "swish", 32.768, 0.08),
    ("sw1052", "swish", 34.902, 0.08),
    ("sw1217", "swish", 40.402, 0.05),
    ("sw1327", "swish", 44.068, 0.08),
    ("sw1370", "swish", 45.502, 0.05),
    ("sw1489", "swish", 49.468, 0.05),
    ("sw1582", "swish", 52.568, 0.08),
    ("sw1690", "swish", 56.168, 0.05),
    ("sw1783", "swish", 59.268, 0.05),
    ("sw1853", "swish", 61.602, 0.08),
    ("x0", "chime-soft", 0.1, 0.13),
    ("x1", "tok", 4.04, 0.09),
    ("x2", "tok", 5.38, 0.11),
    ("x3", "chime-soft", 9.2, 0.11),
    ("x4", "bloop", 12.6, 0.12),
    ("x5", "bloop", 16.4, 0.12),
    ("x6", "tok", 19.42, 0.1),
    ("x7", "tok", 22.59, 0.09),
    ("x8", "tok", 25.27, 0.09),
    ("x9", "tok", 28.27, 0.09),
    ("x10", "tok", 30.69, 0.09),
    ("x11", "tok", 33.77, 0.09),
    ("x12", "tok", 39.07, 0.09),
    ("x13", "tok", 50.35, 0.09),
    ("x14", "tok", 54.15, 0.09),
    ("x15", "chime-soft", 40.69, 0.1),
    ("x16", "bloop", 41.67, 0.11),
    ("x17", "bloop", 44.35, 0.11),
    ("x18", "bloop", 46.59, 0.11),
    ("x19", "bloop", 58.79, 0.11),
    ("x20", "bloop", 59.99, 0.11),
    ("x21", "bloop", 60.73, 0.11),
    ("x22", "bloop", 61.11, 0.11),
    ("x23", "tok", 62.21, 0.1),
    ("x24", "tok", 63.31, 0.11),
    ("x25", "chime-soft", 65.75, 0.1),
    ("x26", "bloop", 67.37, 0.12),
    ("x27", "bloop", 67.75, 0.12),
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
