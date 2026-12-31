#!/usr/bin/env python3
"""Rice cooker (style telekung) index.html generator. One talking take, trimmed to the clean lines (tools/cut.sh), plus B-roll of fish in
banana leaf cooked in the same pot, every shot played over her voice (no silent B-roll).
Motion text, SFX, music, transitions and the grade are added. Picture clips are muted; the voice is one continuous track.
Usage: python3 -I tools/build.py <project_dir>, then tools/grade.sh (regenerating wipes the grade)."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE, FOOD = "50% 35%", "50% 50%"
CLIPS = [  # id, out start, dur, origin   (source times in tools/cut.sh and EDL.md)
    ("c01_hook", 0, 6.3, FACE),
    ("c02_cari", 6.3, 5.7, FACE),
    ("c03_saiz", 12.0, 7.8, FACE),
    ("c04_pegang", 19.8, 8.0333, FACE),
    ("c05_cta", 27.8333, 17.0333, FACE),
]
TOTAL = 44.8667
BROLL = [  # cutaways over her voice, each on what she is saying
    ("x1_masak", 9.75, 2.0, FOOD),      # "yang ni boleh korang consider"
    ("m1_ikan", 13.6, 2.0, FOOD),       # "saiz dia pun besar juga"
    ("m3_tutup", 22.75, 1.5, FOOD),     # "tengok pemegang dia"
    ("x2_pemegang", 25.95, 1.8833, FOOD),  # "senang nak angkat tutup periuk, senang nak pegang"
    ("m2_daun", 29.4, 1.5, FOOD),       # "pergilah grab laju-laju korang"
    ("m4_wap", 30.9, 1.0, FOOD),        # "memang rugi sangat"
    ("m5_buka", 31.9, 2.0, FOOD),       # "tak grab ... sebab sekarang"
    ("x3_sudu", 36.6, 2.5, FOOD),       # "harga memang murah, memang jimat sangat"
]
SNAPS = [("c01_hook", 4.2, 1.1), ("c03_saiz", 17.32, 1.1), ("c05_cta", 39.88, 1.1)]  # "60%", "3 liter", "cepat-cepat"
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low
    ("sx-chime", "chime-soft", 0.15, 2.5, 0.2), ("sx-blp1", "bloop", 4.18, 0.24, 0.15),
    ("sx-sw1", "swish", 6.2, 0.5, 0.14), ("sx-tok1", "tok", 8.88, 0.26, 0.17), ("sx-sw2", "swish", 9.65, 0.5, 0.12),
    ("sx-sw3", "swish", 11.9, 0.5, 0.14), ("sx-sw4", "swish", 13.5, 0.5, 0.1), ("sx-tok2", "tok", 17.3, 0.26, 0.17),
    ("sx-sw5", "swish", 19.7, 0.5, 0.14), ("sx-tok3", "tok", 20.16, 0.26, 0.16), ("sx-sw6", "swish", 22.65, 0.5, 0.1),
    ("sx-tok4", "tok", 25.12, 0.26, 0.16), ("sx-sw7", "swish", 27.7333, 0.5, 0.15), ("sx-sw8", "swish", 29.3, 0.5, 0.1),
    ("sx-blp2", "bloop", 29.42, 0.24, 0.13), ("sx-sw9", "swish", 31.8, 0.5, 0.1), ("sx-blp3", "bloop", 33.96, 0.24, 0.15),
    ("sx-sw10", "swish", 36.5, 0.5, 0.1), ("sx-tok5", "tok", 38.26, 0.26, 0.16), ("sx-blp4", "bloop", 42.06, 0.24, 0.15),
    ("sx-notif", "notif-soft", 43.2, 1.6, 0.12),
]
FLASH = [("fl1", 6.3, 0.12), ("fl2", 12.0, 0.12), ("fl3", 19.8, 0.12), ("fl4", 27.8333, 0.14)]
MUSIC = os.path.exists(f"{P}/assets/bgm/track.wav")


def r(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


snap_at = {cid: (t, s) for cid, t, s in SNAPS}
vids, js = [], []
for z, (cid, st, du, org) in enumerate(CLIPS, 1):
    vids.append(f'''      <div class="cam" id="cam-{cid}" style="z-index:{z}">
        <video id="v-{cid}" class="clip" src="assets/footage/{cid}.mp4" data-start="{r(st)}" data-duration="{r(du)}" data-track-index="0" muted playsinline></video>
      </div>''')
    if cid in snap_at:  # slow push up to the key word, snap, settle
        t, s = snap_at[cid]
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: 1.04, transformOrigin: "{org}" }}, {{ scale: 1.08, duration: {r(t - st)}, ease: "power1.inOut" }}, {r(st)});')
        js.append(f'      tl.to("#cam-{cid}", {{ scale: {s}, duration: 0.14, ease: "power3.out" }}, {r(t)});')
        js.append(f'      tl.to("#cam-{cid}", {{ scale: {s - 0.06:.2f}, duration: {r(st + du - t - 0.14)}, ease: "power1.inOut" }}, {r(t + 0.14)});')
    elif z % 2:
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: 1.0, transformOrigin: "{org}" }}, {{ scale: 1.06, duration: {r(du)}, ease: "power1.inOut" }}, {r(st)});')
    else:
        js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: 1.14, transformOrigin: "{org}" }}, {{ scale: 1.08, duration: {r(du)}, ease: "power1.inOut" }}, {r(st)});')
for bid, bst, bdu, org in BROLL:
    vids.append(f'''      <div class="cam" id="cam-{bid}" style="z-index:30">
        <video id="v-{bid}" class="clip" src="assets/footage/{bid}.mp4" data-start="{r(bst)}" data-duration="{r(bdu)}" data-track-index="1" muted playsinline></video>
      </div>''')
    js.append(f'      tl.fromTo("#cam-{bid}", {{ scale: 1.0, transformOrigin: "{org}" }}, {{ scale: 1.08, duration: {r(bdu)}, ease: "power1.inOut" }}, {r(bst)});')
for fid, t, o in FLASH:
    js.append(f'      tl.fromTo("#{fid}", {{ opacity: 0 }}, {{ opacity: {o}, duration: 0.06 }}, {r(max(0, t - 0.06))});')
    js.append(f'      tl.to("#{fid}", {{ opacity: 0, duration: 0.35, ease: "power2.in" }}, {r(t)});')

auds, lanes = [], {}
for sid, f, st, du, vol in SFX:
    L = 3
    while any(not (st >= e or st + du <= s) for s, e in lanes.get(L, [])):
        L += 1
    lanes.setdefault(L, []).append((st, st + du))
    auds.append(f'      <audio id="{sid}" class="clip" src="assets/sfx/{f}.mp3" data-start="{r(st)}" data-duration="{r(du)}" data-volume="{vol}" data-fade-out="0.12" data-track-index="{L}"></audio>')
auds.append(f'      <audio id="voice" class="clip" src="assets/voice/voice.wav" data-start="0" data-duration="{r(TOTAL)}" data-volume="1" data-track-index="8"></audio>')
if MUSIC:
    auds.append(f'      <audio id="bgm" class="clip" src="assets/bgm/track.wav" data-start="0" data-duration="{r(TOTAL)}" data-volume="0.2" data-fade-in="0.2" data-fade-out="1.2" data-track-index="9"></audio>')

flashes = "\n".join(f'      <div id="{f}" class="flash"></div>' for f, *_ in FLASH)
index = f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #000; }}
      .cam {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; overflow: hidden; }}
      .cam video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      .flash {{ position: absolute; inset: 0; opacity: 0; pointer-events: none; z-index: 40; mix-blend-mode: screen;
        background: radial-gradient(110% 70% at 50% 35%, rgba(255,246,232,1) 0%, rgba(255,240,225,0.5) 50%, rgba(255,240,225,0) 85%); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{r(TOTAL)}" data-width="{W}" data-height="{H}">
{chr(10).join(vids)}
{flashes}
      <div id="overlays" data-composition-id="overlays" data-composition-src="compositions/overlays.html" data-start="0" data-duration="{r(TOTAL)}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:50"></div>
{chr(10).join(auds)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(f"{P}/index.html", "w").write(index)
print("music:", MUSIC)
