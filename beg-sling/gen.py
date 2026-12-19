#!/usr/bin/env python3
"""Beg sling edit, aesthetic style ("style telekung"): writes index.html and compositions/overlays.html.
Usage: python3 gen.py   (then re-apply the colour grade: regenerating wipes it)."""
import os

P = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
# id, source in, source out (talking clips, back to back on lane 0)
CUTS = [
    ("c01_hook", 0.00, 3.40), ("c02_warna", 3.40, 10.94), ("c03_muat", 10.94, 17.40),
    ("c04_luas", 17.40, 26.58), ("c05_smooth", 26.58, 28.44), ("c06_poket", 29.02, 30.80),
    ("c07_makmak", 32.68, 36.90), ("c08_2style", 37.30, 40.30), ("c09_handbag", 41.22, 44.58),
    ("c10_sling", 45.28, 48.24), ("c11_air", 51.48, 59.32), ("c12_grab", 59.98, 63.00),
    ("c13_kuning", 63.44, 65.42), ("c14_sale", 65.44, 69.48),
    ("c15_kualiti", 69.48, 71.20), ("c16_harga", 71.56, 75.00),
]
CLOSE = {"c04_luas", "c05_smooth", "c06_poket", "c11_air"}  # product close-ups: origin lower
CLIPS, t = [], 0.0
for cid, a, b in CUTS:
    CLIPS.append((cid, round(t, 3), round(b - a, 3), a))
    t += b - a
TOTAL = round(t, 3)
START = {c[0]: c[1] for c in CLIPS}


def o(cid, src):
    """output time of a source time inside clip cid"""
    c = next(c for c in CLIPS if c[0] == cid)
    return round(c[1] + src - c[3], 3)


# muted B-roll over the camera shake at the start of c07 (she turns with the pink bag)
BROLL = [("b01_pusing", START["c07_makmak"], 1.72)]
SNAPS = [("c01_hook", 2.76), ("c02_warna", 7.88), ("c08_2style", 39.08), ("c11_air", 55.40), ("c14_sale", 66.86),
         ("c16_harga", 72.28)]
SFX = [  # id, file, start, dur, vol
    ("sx-spk", "sparkle", 2.74, 1.6, 0.3),
    ("sx-w1", "whoosh-short", START["c04_luas"] - 0.04, 0.55, 0.15),
    ("sx-k1", "click-soft", o("c05_smooth", 27.72), 0.35, 0.35),
    ("sx-w2", "whoosh-short", START["c07_makmak"] - 0.04, 0.55, 0.14),
    ("sx-w3", "whoosh-short", START["c08_2style"] - 0.04, 0.55, 0.13),
    ("sx-w4", "whoosh-short", START["c11_air"] - 0.04, 0.55, 0.15),
    ("sx-spk2", "sparkle", o("c11_air", 55.40), 1.4, 0.24),
    ("sx-ping", "ping", o("c13_kuning", 64.56), 0.8, 0.3),
    ("sx-ris", "riser", o("c14_sale", 66.86) - 3.47, 3.47, 0.1),
    ("sx-spk3", "sparkle", o("c14_sale", 66.86), 1.4, 0.26),
]
FLASH = [("fl1", 2.76, 0.28), ("fl2", START["c04_luas"], 0.22), ("fl3", START["c08_2style"], 0.22),
         ("fl4", o("c11_air", 55.40), 0.24), ("fl5", o("c14_sale", 66.86), 0.28)]
MUSIC = os.path.exists(f"{P}/assets/bgm/track.wav")

# hook, title, one pill per beat: (start, end, html). Last one holds to the end.
HOOK = ("PAYDAY SALE", "beg ni tengah murah", 0.05, 3.30)
TITLE = ("Beg Serbaguna",)
PILLS = [
    (3.45, 7.50, "dah ada warna <b>kofi</b>?"),
    (7.55, 10.80, "kali ni <b>soft pink</b> pula"),
    (10.99, 17.25, "kecil, tapi <b>muat macam-macam</b>"),
    (17.45, 22.40, "ruang dalam <b>luas</b>"),
    (22.45, 26.45, "<b>zip dalam</b> &amp; <b>zip depan</b>"),
    (26.63, 28.30, "zip <b>smooth</b>"),
    (28.49, 30.08, "poket <b>kiri &amp; kanan</b>"),
    (30.27, 34.30, "suka <b>bawa barang banyak</b>?"),
    (34.49, 37.30, "<b>2 style</b> nak bawa"),
    (37.49, 40.66, "sangkut bahu · jadi <b>handbag</b>"),
    (40.85, 43.62, "atau jadi <b>sling bag</b>"),
    (43.81, 51.46, "<b>water resistant</b> · tak mudah basah"),
    (51.65, 56.46, "2 warna · <b>kofi</b> &amp; <b>soft pink</b>"),
    (56.65, 60.55, "sale <b>sehingga 40%</b> · tengah murah"),
    (60.69, None, "<b>berkualiti</b> · pilih warna sendiri"),
]
PILL_PULSE = {13: o("c14_sale", 66.86)}


def r(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


# ---------------- index.html ----------------
vids, js = [], []
for z, (cid, st, du, _) in enumerate(CLIPS, 1):
    vids.append(f'''      <div class="cam" id="cam-{cid}" style="z-index:{z}">
        <video id="v-{cid}" class="clip" src="assets/footage/{cid}.mp4" data-start="{r(st)}" data-duration="{r(du)}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>
      </div>''')
    org = "50% 55%" if cid in CLOSE else "50% 28%"
    if z % 2:
        a, b = 1.0, 1.06
    else:
        a, b = 1.14, 1.08
    js.append(f'      tl.fromTo("#cam-{cid}", {{ scale: {a}, transformOrigin: "{org}" }}, {{ scale: {b}, duration: {r(du)}, ease: "power1.inOut" }}, {r(st)});')
ODD = {c[0]: i % 2 for i, c in enumerate(CLIPS)}  # 0 -> clip pushes 1.0->1.06, 1 -> 1.14->1.08
for cid, src in SNAPS:
    js.append(f'      tl.to("#cam-{cid}", {{ scale: {1.16 if ODD[cid] == 0 else 1.2}, duration: 0.14, ease: "power3.out" }}, {r(o(cid, src))});')
for bid, bst, bdu in BROLL:
    vids.append(f'''      <div class="cam" id="cam-{bid}" style="z-index:30">
        <video id="v-{bid}" class="clip" src="assets/footage/{bid}.mp4" data-start="{r(bst)}" data-duration="{r(bdu)}" data-track-index="1" muted playsinline></video>
      </div>''')
    js.append(f'      tl.fromTo("#cam-{bid}", {{ scale: 1.12, transformOrigin: "50% 40%" }}, {{ scale: 1.0, duration: {r(bdu)}, ease: "power1.out" }}, {r(bst)});')
for fid, ft, op in FLASH:
    js.append(f'      tl.fromTo("#{fid}", {{ opacity: 0 }}, {{ opacity: {op}, duration: 0.06 }}, {r(max(0, ft - 0.06))});')
    js.append(f'      tl.to("#{fid}", {{ opacity: 0, duration: 0.35, ease: "power2.in" }}, {r(ft)});')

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

# ---------------- compositions/overlays.html ----------------
# Text sits where the bags are not: under the bags (legs) in the wide shots,
# above them (on the hijab) in the close-ups 17.4-30.2 s, on the chest when a bag hangs low. One block = script title + one pill.
LOW, MID, TOP = 1300, 545, 300  # block top (title); the pill sits 92 px under it
# MID = on the chest, between her face and a bag hanging low
SEGS = [HOOK[3] + 0.1, 7.55, START["c04_luas"], START["c07_makmak"], START["c08_2style"],
        START["c09_handbag"], START["c12_grab"], START["c14_sale"], TOTAL]
SEG_POS = [MID, LOW, TOP, LOW, MID, LOW, MID, MID + 155]  # CTA: she steps back, chin drops


def pos_at(t):
    for k in range(len(SEG_POS)):
        if t < SEGS[k + 1] - 0.01:
            return SEG_POS[k]
    return SEG_POS[-1]


STAR = '<svg viewBox="0 0 30 30"><path d="M15 2 L18 12 L28 15 L18 18 L15 28 L12 18 L2 15 L12 12 Z" fill="#ffe7a8"/></svg>'
pill_div, pill_js = [], []
for i, (s0, e, html) in enumerate(PILLS, 1):
    end = TOTAL if e is None else e + 0.02
    top = pos_at(s0) + 92
    pill_div.append(f'    <div id="o-s{i}" class="ov clip" data-start="{r(s0)}" data-duration="{r(end - s0)}" data-track-index="2"><div class="sp" style="top:{top}px"><span id="s{i}">{html}</span></div></div>')
    pill_js.append(f'    tl.fromTo("#s{i}", {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }}, {r(s0 + 0.03)});')
    if e is not None:
        pill_js.append(f'    tl.to("#s{i}", {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, {r(e - 0.16)});')
for i, pt in PILL_PULSE.items():
    pill_js.append(f'    tl.to("#s{i}", {{ scale: 1.08, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, {r(pt)});')

hs, hb, h0, h1 = HOOK
tb = TITLE[0]
title_div, title_js, scrim_div, scrim_js = [], [], [], []
for k, top in enumerate(SEG_POS):
    a, b = SEGS[k], SEGS[k + 1]
    last = k == len(SEG_POS) - 1
    title_div.append(f'    <div id="o-title{k}" class="ov clip" data-start="{r(a)}" data-duration="{r(b - a)}" data-track-index="1">'
                     f'<div class="ttl" style="top:{top}px"><span id="tt{k}" class="ttl-b">{tb} {STAR}</span></div></div>')
    title_js.append(f'    tl.fromTo("#tt{k}", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out" }}, {r(a + 0.02)});')
    if not last:
        title_js.append(f'    tl.to("#tt{k}", {{ opacity: 0, filter: "blur(6px)", duration: 0.14, ease: "power2.in" }}, {r(b - 0.15)});')
    sa = 0 if k == 0 else a
    scrim_div.append(f'    <div id="o-scrim{k}" class="ov clip" data-start="{r(sa)}" data-duration="{r(b - sa)}" data-track-index="3"><div id="scrim{k}" class="scrim" style="top:{top - 110}px"></div></div>')
    scrim_js.append(f'    tl.fromTo("#scrim{k}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power1.out" }}, {r(sa)});')

CSS = f"""
    @font-face {{ font-family: "Great Vibes"; src: url("assets/fonts/GreatVibes.woff2") format("woff2"); font-weight: 400; }}
    #root {{ position: absolute; inset: 0; font-family: "Montserrat", sans-serif; }}
    #root .ov {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: visible; }}

    /* hook: under the bags */
    #root .hk {{ position: absolute; left: 40px; top: {LOW - 10}px; width: 800px; text-align: center; }}
    #root .hk-s {{ display: block; font-weight: 800; font-size: 42px; letter-spacing: 0.32em; color: #fff; text-shadow: 0 3px 14px rgba(0,0,0,0.65); }}
    #root .hk-b {{ display: block; font-family: "Great Vibes", cursive; font-size: 104px; line-height: 1.1; color: #fff;
      text-shadow: 0 4px 22px rgba(0,0,0,0.6), 0 0 30px rgba(255,236,214,0.45); }}

    /* title (moves with the block) */
    #root .ttl {{ position: absolute; left: 40px; width: 800px; text-align: center; }}
    #root .ttl-b {{ display: inline-flex; align-items: center; gap: 12px; font-family: "Great Vibes", cursive; font-size: 84px; line-height: 1; color: #fff;
      text-shadow: 0 3px 18px rgba(0,0,0,0.6), 0 0 24px rgba(255,236,214,0.4); }}
    #root .ttl-b svg {{ width: 34px; height: 34px; }}

    /* one spec pill at a time, under the title */
    #root .sp {{ position: absolute; left: 40px; width: 800px; text-align: center; }}
    #root .sp span {{ display: inline-block; font-weight: 700; font-size: 32px; color: #fff; padding: 10px 24px; border-radius: 40px;
      background: rgba(20,16,14,0.55); border: 1.5px solid rgba(255,236,214,0.55); text-shadow: 0 2px 8px rgba(0,0,0,0.35); }}
    #root .sp b {{ font-weight: 900; color: #ffe7a8; }}
    #root .scrim {{ position: absolute; left: 0; width: 1080px; height: 400px;
      background: radial-gradient(70% 50% at 42% 50%, rgba(10,8,6,0.45) 0%, rgba(10,8,6,0.25) 55%, rgba(10,8,6,0) 100%); }}
"""
NL = "\n"
ov = (
    "<template>\n  <style>" + CSS + "  </style>\n\n"
    '  <div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>\n'
    + NL.join(scrim_div) + "\n"
    f'    <div id="o-hook" class="ov clip" data-start="{r(h0)}" data-duration="{r(h1 - h0 + 0.05)}" data-track-index="0">\n'
    f'      <div class="hk"><span id="hk-s" class="hk-s">{hs}</span><span id="hk-b" class="hk-b">{hb}</span></div>\n    </div>\n'
    + NL.join(title_div) + "\n" + NL.join(pill_div) + "\n  </div>\n\n  <script>\n"
    "    const tl = gsap.timeline({ paused: true });\n"
    + NL.join(scrim_js) + "\n"
    '    tl.fromTo("#hk-s", { opacity: 0, scale: 1.25, filter: "blur(6px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }, 0.08);\n'
    '    tl.fromTo("#hk-b", { opacity: 0, y: 18, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out" }, 0.3);\n'
    '    tl.to("#hk-b", { scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }, 2.76);\n'
    f'    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, {r(h1 - 0.18)});\n'
    + NL.join(title_js) + "\n" + NL.join(pill_js) + "\n\n"
    '    window.__timelines["overlays"] = tl;\n  </script>\n</template>\n'
)
os.makedirs(f"{P}/compositions", exist_ok=True)
open(f"{P}/compositions/overlays.html", "w").write(ov)
print("total", TOTAL, "music", MUSIC)
for c in CLIPS:
    print(c[0], c[1], c[2])
