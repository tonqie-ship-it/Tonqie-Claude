#!/usr/bin/env python3
"""Sabun niacinamide (style telekung) index.html generator: talking head (720p source, upscaled), own voice, soft music, quiet soft SFX.
Usage: python3 -I tools/build.py <project_dir>, then tools/grade.sh (regenerating wipes the grade)."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE = "50% 15%"  # zoom anchored near the top, so her face moves down, away from the top-band text, when the shot zooms in
CLIPS = [  # id, out start, dur, origin   (source times in EDL.md; only the pauses between sentences are taken out)
    ("c01_hook", 0, 4.2, FACE),
    ("c02_sama", 4.2, 6.58, FACE),
    ("c03_murah", 10.78, 9.55, FACE),
    ("c04_soap", 20.33, 3.96, FACE),
    ("c05_bahan", 24.29, 5.7, FACE),
    ("c06_arbutin", 29.99, 1.86, FACE),
    ("c07_cerah", 31.85, 10.033, FACE),
    ("c08_npra", 41.883, 12.91, FACE),
    ("c09_shop", 54.793, 4.48, FACE),
    ("c10_cta", 59.273, 7.75, FACE),
]
TOTAL = 67.023
BROLL = []
SNAPS = [("c01_hook", 3.42, 1.1), ("c04_soap", 21.85, 1.12), ("c08_npra", 52.91, 1.1), ("c10_cta", 62.74, 1.1)]  # "fake", "niacinamide", "NPRA", "RM15"
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low
    ("sx-chime", "chime-soft", 0.15, 2.5, 0.2), ("sx-blp1", "bloop", 3.4, 0.24, 0.15),
    ("sx-sw1", "swish", 4.1, 0.5, 0.15), ("sx-tok1", "tok", 8.5, 0.26, 0.18),
    ("sx-sw2", "swish", 10.68, 0.5, 0.14), ("sx-tok2", "tok", 13.7, 0.26, 0.18),
    ("sx-sw3", "swish", 20.23, 0.5, 0.15), ("sx-blp2", "bloop", 21.83, 0.24, 0.16),
    ("sx-blp3", "bloop", 30.63, 0.24, 0.15), ("sx-sw4", "swish", 31.75, 0.5, 0.14),
    ("sx-sw5", "swish", 41.78, 0.5, 0.15), ("sx-tok3", "tok", 48.77, 0.26, 0.18),
    ("sx-blp4", "bloop", 52.89, 0.24, 0.16), ("sx-sw6", "swish", 54.69, 0.5, 0.14),
    ("sx-sw7", "swish", 59.17, 0.5, 0.15), ("sx-blp5", "bloop", 62.72, 0.24, 0.16),
    ("sx-notif", "notif-soft", 63.9, 2.4, 0.12),
]
FLASH = [("fl1", 4.2, 0.14), ("fl2", 20.33, 0.16), ("fl3", 41.883, 0.14), ("fl4", 59.273, 0.14)]
# Listing screenshots from the user: four listings the user says are fake, then the original shop (the user's own call).
# Small pop-up cards in the upper-left corner, over the background beside her face (user: "pop screen kecil je").
# id, image, start, dur, kind, row (0-1 of image height the arrow points at), image w, h
CW, CLEFT, CTOP = 280, 36, 540
CARDS = [
    ("f1", "fake1.jpg", 11.0, 2.27, "fake", 0.815, 1290, 1693),
    ("f2", "fake2.jpg", 13.27, 2.27, "fake", 0.823, 1290, 1707),
    ("f3", "fake3.jpg", 15.54, 2.27, "fake", 0.725, 1290, 1875),
    ("f4", "fake4.jpg", 17.81, 2.27, "fake", 0.735, 1290, 1810),
    ("o1", "original.jpg", 55.0, 4.1, "ori", 0.145, 1223, 1240),
]
CARD_BG = []  # no full-screen background: she stays on screen
for cid, img, st, du, kind, row, iw, ih in CARDS:  # each card: bloop in, soft tok on the stamp
    SFX.append((f"sx-{cid}a", "bloop", st + 0.02, 0.24, 0.14))
    SFX.append((f"sx-{cid}b", "tok", st + 0.5, 0.26, 0.17))
SFX[:] = [x for x in SFX if x[0] != "sx-tok2"]  # the card sounds replace the tok at 13.7
MUSIC = os.path.exists(f"{P}/assets/bgm/track.wav")


def r(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


snap_at = {cid: (t, s) for cid, t, s in SNAPS}
vids, js = [], []
for z, (cid, st, du, org) in enumerate(CLIPS, 1):
    vids.append(f'''      <div class="cam" id="cam-{cid}" style="z-index:{z}">
        <video id="v-{cid}" class="clip" src="assets/footage/{cid}.mp4" data-start="{r(st)}" data-duration="{r(du)}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>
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
for bid, st, du in CARD_BG:
    vids.append(f'      <div id="{bid}" class="clip ov cardbg" data-start="{r(st)}" data-duration="{r(du)}" data-track-index="12" style="z-index:34"></div>')
    js.append(f'      tl.fromTo("#{bid}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {r(st)});')
    js.append(f'      tl.to("#{bid}", {{ opacity: 0, duration: 0.18 }}, {r(st + du - 0.2)});')
for cid, img, st, du, kind, row, iw, ih in CARDS:
    h = round(CW * ih / iw)
    ay = round(CTOP + row * h)
    label, col = ("FAKE", "#e0393e") if kind == "fake" else ("ORIGINAL", "#2e9e5b")
    sy = CTOP + 14 if kind == "fake" else CTOP + h + 16  # FAKE on the card banner; ORIGINAL under the card, clear of the listing
    sx = 150 if kind == "fake" else 120
    vids.append(f'''      <div id="{cid}" class="clip ov" data-start="{r(st)}" data-duration="{r(du)}" data-track-index="11" style="z-index:35">
        <div id="{cid}-c" class="card" style="left:{CLEFT}px; top:{CTOP}px; height:{h}px"><img src="assets/img/{img}" alt="" /></div>
        <svg id="{cid}-a" class="arrow" style="top:{ay - 21}px" width="80" height="42" viewBox="0 0 160 84"><path d="M6 28 H96 V8 L154 42 L96 76 V56 H6 Z" fill="{col}" stroke="#fff" stroke-width="5" stroke-linejoin="round"/></svg>
        <div id="{cid}-s" class="stamp" style="left:{sx}px; top:{sy}px; background:{col}">{label}</div>
      </div>''')
    js.append(f'      tl.fromTo("#{cid}-c", {{ opacity: 0, scale: 0.5, transformOrigin: "0% 0%" }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.7)" }}, {r(st)});')
    js.append(f'      tl.fromTo("#{cid}-a", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.28, ease: "power2.out" }}, {r(st + 0.35)});')
    js.append(f'      tl.to("#{cid}-a", {{ x: 8, duration: 0.3, repeat: 3, yoyo: true, ease: "sine.inOut" }}, {r(st + 0.66)});')
    js.append(f'      tl.fromTo("#{cid}-s", {{ opacity: 0, scale: 1.6, rotation: -14 }}, {{ opacity: 1, scale: 1, rotation: -8, duration: 0.22, ease: "power3.out" }}, {r(st + 0.5)});')
    js.append(f'      tl.to(["#{cid}-c", "#{cid}-a", "#{cid}-s"], {{ opacity: 0, scale: 0.85, duration: 0.15 }}, {r(st + du - 0.18)});')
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
      .ov {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
      .cardbg {{ background: radial-gradient(90% 60% at 50% 45%, #f6f0e9 0%, #e8ddd1 70%, #dccfc0 100%); }}
      .card {{ position: absolute; width: 280px; border-radius: 16px; overflow: hidden; border: 4px solid #fff;
        box-shadow: 0 14px 34px rgba(30,20,10,0.35); background: #fff; }}
      .card img {{ display: block; width: 100%; height: 100%; object-fit: cover; object-position: top; }}
      .arrow {{ position: absolute; left: 0px; filter: drop-shadow(0 6px 10px rgba(0,0,0,0.25)); }}
      .stamp {{ position: absolute; font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 28px; letter-spacing: 0.08em;
        color: #fff; padding: 4px 14px; border: 3px solid #fff; border-radius: 10px; box-shadow: 0 10px 24px rgba(0,0,0,0.25); transform: rotate(-8deg); }}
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
