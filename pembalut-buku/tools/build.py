#!/usr/bin/env python3
"""Pembalut buku sekolah (style telekung): index.html. Picture = assets/footage/main.mp4 from tools/compose.sh;
tools/render4k.sh renders only the text (transparent) and lays it over the 4K picture. Usage: python3 -I tools/build.py <project_dir>"""
import os, sys
P = sys.argv[1]
TOTAL = 77.6
SFX = [  # id, file, start, vol: swishes at the bigger transitions, taps on key words
    ("sw202", "swish", 6.568, 0.12),
    ("sw484", "swish", 15.968, 0.06),
    ("sw641", "swish", 21.202, 0.11),
    ("sw930", "swish", 30.835, 0.11),
    ("sw1174", "swish", 38.968, 0.06),
    ("sw1472", "swish", 48.902, 0.11),
    ("sw1528", "swish", 50.768, 0.08),
    ("sw1617", "swish", 53.735, 0.06),
    ("sw1699", "swish", 56.468, 0.08),
    ("sw1852", "swish", 61.568, 0.09),
    ("sw2045", "swish", 68.002, 0.1),
    ("x0", "chime-soft", 0.15, 0.13),
    ("x1", "bloop", 3.7, 0.13),
    ("x2", "tok", 8.53, 0.11),
    ("x3", "tok", 10.28, 0.11),
    ("x4", "tok", 14.7, 0.11),
    ("x5", "tok", 17.68, 0.11),
    ("x6", "tok", 20.64, 0.12),
    ("x7", "bloop", 23.68, 0.13),
    ("x8", "chime-soft", 25.5, 0.1),
    ("x9", "bloop", 31.95, 0.13),
    ("x10", "bloop", 34.1, 0.13),
    ("x11", "bloop", 37.3, 0.13),
    ("x12", "chime-soft", 41.86, 0.11),
    ("x13", "bloop", 45.84, 0.14),
    ("x14", "tok", 47.46, 0.11),
    ("x15", "tok", 51.58, 0.11),
    ("x16", "tok", 53.38, 0.11),
    ("x17", "tok", 55.58, 0.11),
    ("x18", "tok", 57.93, 0.11),
    ("x19", "bloop", 60.28, 0.13),
    ("x20", "bloop", 61.88, 0.13),
    ("x21", "tok", 64.98, 0.11),
    ("x22", "bloop", 69.84, 0.13),
    ("x23", "chime-soft", 72.0, 0.1),
    ("x24", "tok", 73.98, 0.11),
    ("x25", "bloop", 76.92, 0.13),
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
