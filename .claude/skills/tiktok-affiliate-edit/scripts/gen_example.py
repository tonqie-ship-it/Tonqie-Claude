#!/usr/bin/env python3
"""Generate the HyperFrames project files for kipas-gantung."""
import json, os

P = "/home/user/Tonqie-Claude/kipas-gantung"
W, H = 1080, 1920

# ---------------- A-roll / B-roll edit list ----------------
AROLL = [  # id, start, dur, volume, transform-origin
    ("s01_hook", 0.00, 3.30, 1.0, "50% 30%"),
    ("s02_situasi", 3.30, 6.70, 1.0, "50% 30%"),
    ("s03a_senam", 10.00, 2.05, 1.0, "50% 30%"),
    ("s03b_rumah", 12.05, 1.95, 1.0, "50% 30%"),
    ("s04_berpeluh", 14.00, 3.90, 1.0, "50% 30%"),
    ("s05_aircool", 17.90, 2.55, 1.0, "50% 55%"),
    ("s06_pakai", 20.45, 5.50, 1.0, "50% 30%"),
    ("s07a_kepit", 25.95, 1.80, 0, "50% 55%"),
    ("s07b_tepi", 27.75, 3.85, 0, "50% 60%"),
    ("s08_cta", 31.60, 3.72, 1.0, "50% 30%"),
]
MUTED = {"s07a_kepit", "s07b_tepi"}
TOTAL = 35.32
BROLL = [  # id, file, start, dur, media-start
    ("b03", "b03_open", 5.26, 1.44, 0.3),
    ("b04", "b04_lanyard", 8.70, 1.30, 0.6),
    ("b01", "b01_closeup", 16.28, 1.62, 0.2),
    ("b02", "b02_grill", 19.70, 0.75, 0.6),
]

# ---------------- captions: one word per screen ----------------
raw = [w for s in json.load(open("/tmp/claude-0/s/534275981232/scratchpad/work/edit.json")) for w in s["words"]]
words = [[w["w"].strip().strip(",.?").upper(), w["s"], w["e"]] for w in raw]
fixed = []
i = 0
while i < len(words):
    t, s, e = words[i]
    if t == "MAK" and i + 1 < len(words) and words[i + 1][0] == "MAK":
        fixed.append(["MAK-MAK", s, words[i + 1][2]]); i += 2; continue
    if t == "LAJU" and i + 1 < len(words) and words[i + 1][0] == "-LAJU":
        fixed.append(["LAJU-LAJU", s, words[i + 1][2]]); i += 2; continue
    fixed.append([t, s, e]); i += 1
out = []
for t, s, e in fixed:
    if t == "KEPIP": t = "KEPIT"
    if abs(s - 26.56) < 0.02: t = "NI"
    if abs(s - 31.32) < 0.02: out.append(["BOLEH!", 31.18, 31.56]); continue
    if abs(s - 31.40) < 0.02: continue  # "boleh" merged above
    if abs(s - 31.58) < 0.02: t, s = "PERGILAH", 31.62
    out.append([t, s, e])
out = [w for w in out if w[1] < 25.95]
for seg in json.load(open("/tmp/claude-0/s/534275981232/scratchpad/work/B.json"))[1:]:
    for w in seg["words"]:
        t = w["w"].strip().strip(",.?").upper()
        if t == "PERGILAH": continue
        if t == "-LAJU": out[-1][0] = "LAJU-LAJU"; out[-1][2] = round(w["e"] + 28.02, 3); continue
        out.append([t, round(w["s"] + 28.02, 3), round(w["e"] + 28.02, 3)])
HILITE = {"GANTUNG", "BERPELUH", "AIR", "COOLING", "TUDUNG", "KEPIT", "KUNING", "MENYESAL", "SERIUS", "BOLEH!", "TERBARU"}
caps = []
for k, (t, s, e) in enumerate(out):
    nxt = out[k + 1][1] if k + 1 < len(out) else TOTAL
    end = nxt if nxt - e < 0.45 else e + 0.2
    if s < 25.95: end = min(end, 25.95)
    caps.append((t, round(max(0.1, s), 3), round(min(end, TOTAL), 3)))

# ---------------- SFX ----------------
SFX = [  # id, file, start, dur, volume, media-start
    ("sfx-imp1", "impact-bass-1", 1.65, 1.6, 0.55, 0),
    ("sfx-wh1", "whoosh", 3.26, 0.55, 0.45, 0),
    ("sfx-pop1", "pop", 6.02, 0.5, 0.40, 0),
    ("sfx-pop2", "pop", 7.52, 0.5, 0.40, 0),
    ("sfx-pop3", "pop", 9.26, 0.5, 0.40, 0),
    ("sfx-wh2", "whoosh-short", 9.96, 0.55, 0.45, 0),
    ("sfx-pop4", "pop", 11.18, 0.5, 0.40, 0),
    ("sfx-pop5", "pop", 12.68, 0.5, 0.40, 0),
    ("sfx-imp2", "impact-bass-2", 14.97, 1.6, 0.50, 0),
    ("sfx-wh3", "whoosh", 16.24, 0.55, 0.40, 0),
    ("sfx-wh4", "whoosh-short", 17.86, 0.55, 0.45, 0),
    ("sfx-spk", "sparkle", 19.70, 1.6, 0.45, 0),
    ("sfx-wh5", "whoosh", 20.41, 0.55, 0.45, 0),
    ("sfx-pop6", "pop", 21.04, 0.5, 0.40, 0),
    ("sfx-pop7", "pop", 23.48, 0.5, 0.40, 0),
    ("sfx-wh6", "whoosh-short", 25.91, 0.55, 0.45, 0),
    ("sfx-sp1", "pop", 26.13, 0.5, 0.45, 0),
    ("sfx-sp2", "pop", 26.93, 0.5, 0.45, 0),
    ("sfx-sp3", "pop", 27.73, 0.5, 0.45, 0),
    ("sfx-sp4", "pop", 28.53, 0.5, 0.45, 0),
    ("sfx-pf", "sparkle", 30.28, 1.3, 0.40, 0),
    ("sfx-riser", "riser", 28.13, 3.50, 0.30, 0),
    ("sfx-whc", "whoosh-cinematic", 31.10, 1.2, 0.45, 2.0),
    ("sfx-ping", "ping", 32.52, 1.2, 0.45, 0),
    ("sfx-imp3", "impact-bass-1", 33.89, 1.3, 0.45, 0),
]

# ---------------- flashes (light leaks on cuts / keywords) ----------------
FLASH = [  # id, time, colour, peak opacity
    ("fl1", 3.30, "255,255,255", 0.75),
    ("fl2", 10.00, "255,170,40", 0.70),
    ("fl3", 14.98, "255,40,40", 0.55),
    ("fl4", 17.90, "255,255,255", 0.70),
    ("fl5", 19.72, "60,190,255", 0.65),
    ("fl6", 20.45, "255,255,255", 0.65),
    ("fl7", 25.95, "255,200,40", 0.65),
    ("fl8", 31.60, "255,214,0", 0.75),
]


def r(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


# ======================= index.html =======================
vids = []
z = 1
for vid, st, du, vol, org in AROLL:
    vids.append(f'''      <div class="cam" id="cam-{vid}" style="z-index:{z}">
        <video id="v-{vid}" class="clip" src="assets/footage/{vid}.mp4" data-start="{r(st)}" data-duration="{r(du)}" data-track-index="0" {'muted' if vid in MUTED else f'data-has-audio="true" data-volume="{vol}"'} playsinline></video>
      </div>''')
    z += 1
for bid, f, st, du, ms in BROLL:
    vids.append(f'''      <div class="cam broll" id="cam-{bid}" style="z-index:{z}">
        <video id="v-{bid}" class="clip" src="assets/footage/{f}.mp4" data-start="{r(st)}" data-duration="{r(du)}" data-media-start="{r(ms)}" data-track-index="1" muted playsinline></video>
      </div>''')
    z += 1

auds = []
lane = {}
for sid, f, st, du, vol, ms in SFX:
    # lane: lowest lane (3..) where it overlaps nothing
    L = 3
    while any(not (st >= e or st + du <= s) for (s, e) in lane.get(L, [])):
        L += 1
    lane.setdefault(L, []).append((st, st + du))
    extra = f' data-media-start="{r(ms)}"' if ms else ""
    auds.append(f'      <audio id="{sid}" class="clip" src="assets/sfx/{f}.mp3" data-start="{r(st)}" data-duration="{r(du)}"{extra} data-volume="{vol}" data-fade-out="0.15" data-track-index="{L}"></audio>')

flashes = "\n".join(
    f'      <div id="{fid}" class="flash" style="background: radial-gradient(120% 80% at 30% 20%, rgba({c},1) 0%, rgba({c},0.55) 45%, rgba({c},0) 80%);"></div>'
    for fid, t, c, o in FLASH)

cam_js = []
def cam(v, t, s, d=0, ease="none", x=None):
    tgt = f'"#cam-{v}"'
    props = f"scale: {s}" + (f", x: {x}" if x is not None else "")
    if d == 0:
        cam_js.append(f"      tl.set({tgt}, {{ {props} }}, {r(t)});")
    else:
        cam_js.append(f'      tl.to({tgt}, {{ {props}, duration: {r(d)}, ease: "{ease}" }}, {r(t)});')

for vid, st, du, vol, org in AROLL:
    cam_js.append(f'      tl.set("#cam-{vid}", {{ transformOrigin: "{org}", scale: 1, x: 0 }}, 0);')
for bid, *_ in BROLL:
    cam_js.append(f'      tl.set("#cam-{bid}", {{ transformOrigin: "50% 50%", scale: 1, x: 0 }}, 0);')
# hook: zoom-out reveal then punch on "gantung"
cam_js.append('      tl.fromTo("#cam-s01_hook", { scale: 1.25 }, { scale: 1.0, duration: 0.55, ease: "expo.out" }, 0);')
cam("s01_hook", 1.98, 1.14)
# situasi: punch-ins on beats
cam("s02_situasi", 7.54, 1.16)
cam("s03a_senam", 10.0, 1.12)
cam("s03b_rumah", 13.40, 1.12)
# berpeluh: snap zoom + shake
cam("s04_berpeluh", 14.98, 1.28, 0.18, "power3.out")
for k, dx in enumerate([14, -12, 9, -6, 3, 0]):
    cam_js.append(f'      tl.set("#cam-s04_berpeluh", {{ x: {dx} }}, {r(15.02 + k * 0.05)});')
cam("s04_berpeluh", 15.90, 1.0, 0.25, "power2.inOut")
# product close-up: snap on "air cooling"
cam("s05_aircool", 17.90, 1.04)
cam("s05_aircool", 19.10, 1.18, 0.2, "power3.out")
cam("s06_pakai", 23.04, 1.16)
# CTA: zoom-out reveal, punch on "serius"
cam_js.append('      tl.fromTo("#cam-s08_cta", { scale: 1.2 }, { scale: 1.0, duration: 0.5, ease: "expo.out" }, 31.6);')
cam("s07a_kepit", 25.95, 1.08)
cam("s07b_tepi", 29.24, 1.12, 0.2, "power3.out")
cam("s08_cta", 33.9, 1.2)
# B-roll: gentle push for life
for bid, f, st, du, ms in BROLL:
    cam_js.append(f'      tl.fromTo("#cam-{bid}", {{ scale: 1.12 }}, {{ scale: 1.0, duration: {r(du)}, ease: "power2.out" }}, {r(st)});')

fl_js = []
for fid, t, c, o in FLASH:
    fl_js.append(f'      tl.fromTo("#{fid}", {{ opacity: 0 }}, {{ opacity: {o}, duration: 0.06, ease: "power2.out" }}, {r(max(0, t - 0.06))});')
    fl_js.append(f'      tl.to("#{fid}", {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, {r(t)});')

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
      .flash {{ position: absolute; inset: 0; opacity: 0; mix-blend-mode: screen; pointer-events: none; z-index: 40; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{r(TOTAL)}" data-width="{W}" data-height="{H}">
      <!-- A-roll (lane 0) and B-roll cutaways (lane 1) -->
{chr(10).join(vids)}

      <!-- light-leak flashes on cuts and keywords -->
{flashes}

      <!-- overlays: motion graphics (lane 2) -->
      <div id="overlays" data-composition-id="overlays" data-composition-src="compositions/overlays.html" data-start="0" data-duration="{r(TOTAL)}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:50"></div>
      <!-- captions: one word per screen -->
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{r(TOTAL)}" data-track-index="9" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:60"></div>

      <!-- sound effects -->
{chr(10).join(auds)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      // camera: punch-ins, zooms, shake (wrappers, never the media)
{chr(10).join(cam_js)}
      // flashes
{chr(10).join(fl_js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(f"{P}/index.html", "w").write(index)

# ======================= captions.html =======================
cap_html = []
cap_js = []
for k, (t, s, e) in enumerate(caps):
    cls = "w hl" if t in HILITE else "w"
    cap_html.append(f'    <div id="cw{k}" class="cg"><span class="{cls}">{t}</span></div>')
    cap_js.append(f'    tl.set("#cw{k}", {{ opacity: 1, visibility: "visible" }}, {r(s)});')
    cap_js.append(f'    tl.fromTo("#cw{k} .w", {{ scale: 0.82 }}, {{ scale: 1, duration: 0.09, ease: "back.out(2)" }}, {r(s)});')
    cap_js.append(f'    tl.set("#cw{k}", {{ opacity: 0, visibility: "hidden" }}, {r(e)});')

captions = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; }}
    #root .cg {{ position: absolute; left: 0; top: 1150px; width: {W}px; height: 100px; text-align: center; opacity: 0; visibility: hidden; overflow: visible; }}
    #root .w {{ display: inline-block; font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 62px; line-height: 100px; letter-spacing: 0.02em; color: #fff;
      text-shadow: 0 4px 14px rgba(0,0,0,0.75), 0 0 2px rgba(0,0,0,0.9); -webkit-text-stroke: 1.5px rgba(0,0,0,0.35); }}
    #root .w.hl {{ color: #ffd400; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-caption-zone>
{chr(10).join(cap_html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cap_js)}
    window.__timelines["captions"] = tl;
  </script>
</template>
'''
os.makedirs(f"{P}/compositions", exist_ok=True)
open(f"{P}/compositions/captions.html", "w").write(captions)
json.dump(caps, open("/tmp/claude-0/s/534275981232/scratchpad/work/caps.json", "w"), indent=0)
print(len(caps), "caption words;", len(SFX), "sfx")
