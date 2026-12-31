#!/usr/bin/env python3
"""Plastic Steel Mud (style telekung): index.html. Picture = assets/footage/main.mp4 from tools/compose.sh;
tools/render4k.sh renders only the text (transparent) and lays it over the 4K picture. Usage: python3 -I tools/build.py <project_dir>"""
import os, sys
P = sys.argv[1]
TOTAL = 56.367
SFX = [  # id, file, start, vol: swishes at the transitions, taps on key words
    ("sw36", "swish", 1.035, 0.1),
    ("sw89", "swish", 2.802, 0.1),
    ("sw138", "swish", 4.435, 0.06),
    ("sw204", "swish", 6.635, 0.1),
    ("sw314", "swish", 10.302, 0.1),
    ("sw407", "swish", 13.402, 0.06),
    ("sw496", "swish", 16.368, 0.1),
    ("sw592", "swish", 19.568, 0.05),
    ("sw697", "swish", 23.068, 0.1),
    ("sw758", "swish", 25.102, 0.1),
    ("sw818", "swish", 27.102, 0.1),
    ("sw878", "swish", 29.102, 0.05),
    ("sw964", "swish", 31.968, 0.1),
    ("sw1004", "swish", 33.302, 0.1),
    ("sw1057", "swish", 35.068, 0.1),
    ("sw1094", "swish", 36.302, 0.1),
    ("sw1165", "swish", 38.668, 0.1),
    ("sw1262", "swish", 41.902, 0.06),
    ("sw1386", "swish", 46.035, 0.1),
    ("sw1453", "swish", 48.268, 0.06),
    ("x0", "chime-soft", 0.1, 0.13),
    ("x1", "tok", 3.8, 0.09),
    ("x2", "tok", 4.94, 0.11),
    ("x3", "chime-soft", 8.92, 0.11),
    ("x4", "tok", 11.38, 0.1),
    ("x5", "bloop", 14.16, 0.12),
    ("x6", "bloop", 18.04, 0.12),
    ("x7", "bloop", 21.46, 0.12),
    ("x8", "tok", 24.1, 0.1),
    ("x9", "bloop", 25.45, 0.13),
    ("x10", "bloop", 27.45, 0.13),
    ("x11", "tok", 32.22, 0.11),
    ("x12", "tok", 33.66, 0.11),
    ("x13", "tok", 35.46, 0.1),
    ("x14", "bloop", 39.3, 0.11),
    ("x15", "tok", 40.42, 0.1),
    ("x16", "chime-soft", 44.9, 0.11),
    ("y0", "tok", 46.95, 0.1),
    ("y1", "tok", 49.81, 0.11),
    ("y2", "chime-soft", 52.23, 0.1),
    ("y3", "bloop", 53.83, 0.12),
    ("y4", "bloop", 54.45, 0.12),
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
