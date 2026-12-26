#!/usr/bin/env python3
"""Perfume Solacity Dusk Anchor (style telekung): index.html. The picture is the user's cut with the transitions already in (tools/transitions.py);
text, soft SFX and music go on top. tools/render.sh renders only the text (transparent) and lays it over that picture, so the footage is not re-drawn.
Usage: python3 -I tools/build.py <project_dir>"""
import os, sys
P = sys.argv[1]
TOTAL = 77.767
SFX = [  # id, file, start, vol   -- on key words only; the swishes at the cuts are already in the voice track
    ("chime", "chime-soft", 0.15, 0.13), ("blp1", "bloop", 2.7, 0.13), ("tok1", "tok", 6.92, 0.13), ("tok2", "tok", 9.2, 0.11), ("tok3", "tok", 12.88, 0.11),
    ("tok4", "tok", 16.5, 0.11), ("tok5", "tok", 18.52, 0.13), ("tok6", "tok", 23.5, 0.11), ("chime2", "chime-soft", 27.4, 0.1), ("tok7", "tok", 30.66, 0.11),
    ("blp2", "bloop", 34.62, 0.13), ("blp3", "bloop", 36.96, 0.13), ("blp4", "bloop", 38.86, 0.13), ("tok8", "tok", 44.74, 0.12), ("tok9", "tok", 49.26, 0.12),
    ("tok10", "tok", 51.52, 0.13), ("blp5", "bloop", 56.08, 0.14), ("tok11", "tok", 59.96, 0.12), ("chime3", "chime-soft", 62.38, 0.12), ("tok12", "tok", 67.52, 0.11),
    ("blp6", "bloop", 70.84, 0.13), ("tok13", "tok", 73.86, 0.12), ("notif", "notif-soft", 75.3, 0.08),
]
DUR = {"chime-soft": 2.5, "bloop": 0.24, "tok": 0.26, "notif-soft": 2.4}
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
