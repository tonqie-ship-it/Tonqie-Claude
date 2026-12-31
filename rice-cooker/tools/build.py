#!/usr/bin/env python3
"""Micro pressure cooker (style telekung) index.html generator. One talking take, trimmed to the clean lines (tools/cut.sh), plus a second take of her hands on
the pot explaining the details (its own voice) and B-roll of fish in banana leaf cooked in it, every shot over her voice.
Motion text, SFX, music, transitions and the grade are added. Picture clips are muted; the voice is one continuous track.
Usage: python3 -I tools/build.py <project_dir>, then tools/grade.sh (regenerating wipes the grade)."""
import os, sys

P = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
W, H = 1080, 1920
FACE, FOOD, POT = "50% 35%", "50% 50%", "50% 45%"
CLIPS = [  # id, out start, dur, origin   (source times in tools/cut.sh and EDL.md)
    ("c01_hook", 0, 6.3, FACE),
    ("c02_cari", 6.3, 5.7, FACE),
    ("c03_saiz", 12.0, 2.8667, FACE),
    ("c04_pegang", 14.8667, 6.3667, FACE),
    ("d1_tertarik", 21.2334, 4.9333, POT),
    ("d2_micro", 26.1667, 5.1667, POT),
    ("d3_penutup", 31.3334, 4.1333, POT),
    ("d4_kaca", 35.4667, 3.3333, POT),
    ("d5_tahap", 38.8, 4.0, POT),
    ("d6_satu", 42.8, 2.6, POT),
    ("d7_watt", 45.4, 5.2667, POT),
    ("d8_sesuai", 50.6667, 3.7, POT),
    ("c05_cta", 54.3667, 17.0333, FACE),
]
TOTAL = 71.4
BROLL = [  # cutaways over her voice, each on what she is saying
    ("x1_masak", 9.75, 2.0, FOOD),  # "yang ni boleh korang consider"
    ("m1_ikan", 13.6, 1.2667, FOOD),  # "saiz dia pun besar juga"
    ("m3_tutup", 15.8, 1.5, FOOD),  # "tengok pemegang dia"
    ("x2_pemegang", 19.3501, 1.8833, FOOD),  # "senang nak pegang"
    ("x4_masak", 51.0667, 2.0, FOOD),  # "sesuai untuk yang selalu memasak dekat rumah"
    ("m2_daun", 55.9334, 1.5, FOOD),  # "pergilah grab laju-laju korang"
    ("m4_wap", 57.4334, 1.0, FOOD),  # "memang rugi sangat"
    ("m5_buka", 58.4334, 2.0, FOOD),  # "tak grab ... sebab sekarang"
    ("x3_sudu", 63.1334, 2.5, FOOD),  # "harga memang murah, memang jimat sangat"
]
SNAPS = [("c01_hook", 4.2, 1.1), ("d2_micro", 26.8134, 1.1), ("d7_watt", 47.4867, 1.1), ("c05_cta", 66.4134, 1.1)]  # "60%", "Micro", "4 liter", "cepat-cepat"
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low
    ("sx-chime", "chime-soft", 0.15, 2.5, 0.2),
    ("sx-cut0", "swish", 6.2, 0.5, 0.14),
    ("sx-cut1", "swish", 11.9, 0.5, 0.14),
    ("sx-cut2", "swish", 14.7667, 0.5, 0.1),
    ("sx-cut3", "swish", 21.1334, 0.5, 0.14),
    ("sx-cut4", "swish", 26.0667, 0.5, 0.1),
    ("sx-cut5", "swish", 31.2334, 0.5, 0.1),
    ("sx-cut6", "swish", 35.3667, 0.5, 0.1),
    ("sx-cut7", "swish", 38.7, 0.5, 0.1),
    ("sx-cut8", "swish", 42.7, 0.5, 0.1),
    ("sx-cut9", "swish", 45.3, 0.5, 0.1),
    ("sx-cut10", "swish", 50.5667, 0.5, 0.1),
    ("sx-cut11", "swish", 54.2667, 0.5, 0.14),
    ("sx-br0", "swish", 9.65, 0.5, 0.09),
    ("sx-br1", "swish", 13.5, 0.5, 0.09),
    ("sx-br2", "swish", 15.7, 0.5, 0.09),
    ("sx-br3", "swish", 19.2501, 0.5, 0.09),
    ("sx-br4", "swish", 50.9667, 0.5, 0.09),
    ("sx-br5", "swish", 55.8334, 0.5, 0.09),
    ("sx-br6", "swish", 57.3334, 0.5, 0.09),
    ("sx-br7", "swish", 58.3334, 0.5, 0.09),
    ("sx-br8", "swish", 63.0334, 0.5, 0.09),
    ("sx-p0", "bloop", 4.18, 0.24, 0.14),
    ("sx-p1", "tok", 8.88, 0.26, 0.14),
    ("sx-p2", "bloop", 11.1, 0.24, 0.14),
    ("sx-p3", "tok", 14.08, 0.26, 0.14),
    ("sx-p4", "bloop", 18.53, 0.24, 0.14),
    ("sx-p5", "tok", 22.6601, 0.26, 0.14),
    ("sx-p6", "bloop", 26.7934, 0.24, 0.14),
    ("sx-p7", "tok", 29.8734, 0.26, 0.14),
    ("sx-p8", "bloop", 34.9267, 0.24, 0.14),
    ("sx-p9", "tok", 37.5534, 0.26, 0.14),
    ("sx-p10", "bloop", 41.02, 0.24, 0.14),
    ("sx-p11", "tok", 44.72, 0.26, 0.14),
    ("sx-p12", "bloop", 47.4667, 0.24, 0.14),
    ("sx-p13", "tok", 52.7267, 0.26, 0.14),
    ("sx-p14", "bloop", 55.9534, 0.24, 0.14),
    ("sx-p15", "tok", 60.4934, 0.26, 0.14),
    ("sx-p16", "bloop", 64.7934, 0.24, 0.14),
    ("sx-p17", "tok", 68.5934, 0.26, 0.14),
    ("sx-notif", "notif-soft", 69.7, 1.6, 0.12),
]
FLASH = [("fl1", 6.3, 0.12), ("fl2", 12.0, 0.1), ("fl3", 14.8667, 0.1), ("fl4", 21.2334, 0.14), ("fl5", 26.1667, 0.06), ("fl6", 31.3334, 0.06), ("fl7", 35.4667, 0.06), ("fl8", 38.8, 0.06), ("fl9", 42.8, 0.06), ("fl10", 45.4, 0.06), ("fl11", 50.6667, 0.06), ("fl12", 54.3667, 0.14)]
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
