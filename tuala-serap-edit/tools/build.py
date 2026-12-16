"""Generate the HyperFrames project for the towel absorption test (tuala serap air) UGC edit.

Faceless demo: 4 silent clips (main, b76, b77, b78) cut to a separate voiceover (assets/vo.wav,
already cut into funnel order, denoised and loudness-normalised). Caption word times are output times.
Run: python3 -I build.py <project_dir> <vo_words.json>
"""
import json, sys, os, re, html

PROJ, WORDS = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
FPS = 30

def q(t):
    return round(round(t * FPS) / FPS, 4)

# ---------------------------------------------------------------- shots (picture only), laid to the VO sections
# (id, clip, media in, duration, section)
SHOTS = [
    ("hook", "b76", 0.5, 5.94, "hook"),   # Ada customer komen tuala ni tak serap air. Jadi hari ni ... ujian ringkas ni.
    ("prob", "b78", 0.0, 8.86, "prob"),   # Pernah tak beli tuala ... kemampuan kain dia tu menyerap air.
    ("t1", "main", 0.0, 2.16, "test"),    # Saya tuangkan sedikit air atas permukaan.
    ("t2", "main", 3.5, 3.24, "test"),    # Kemudian kan saya tekap tuala ni untuk tengok hasil dia.
    ("t3", "main", 15.0, 2.86, "test"),   # Ha korang boleh nampak ya tuala dah mula serap air.
    ("j", "main", 23.5, 3.18, "honest"),  # Cuma saya nak jujur bukanlah sekali lap terus kering sepenuhnya.
    ("u", "main", 30.0, 6.80, "use"),     # Tuala ni kalau untuk kegunaan harian ... masih boleh consider untuk korang guna.
    ("c", "b77", 0.0, 5.50, "cotton"),    # Tapi dia tak samalah dengan tuala yang 100% cotton. Sebab yang itu harga dia jauh lebih mahal.
    ("m1", "b77", 11.8, 4.40, "mat"),     # Kalau korang nak tengok sendiri jenis dan material tuala ni, boleh je klik beg kuning tau.
    ("m2", "b76", 10.0, 2.94, "mat"),     # Baca detail produk dulu sebelum buat pilihan.
    ("cta", "b76", 16.9, 8.92, "cta"),    # Lagipun yang ni ... beli satu percuma dua. Yang mana nak grab ... dekat beg kuning.
]
timeline, t = [], 0.0
for sid, clip, a, d, sec in SHOTS:
    timeline.append((sid, q(t), q(d), clip, a, sec))
    t = q(t + d)
TOTAL = q(t)
SHOT = {s[0]: s for s in timeline}
SECTION = {}
for sid, st, d, clip, a, sec in timeline:
    s0, e0 = SECTION.get(sec, (st, st + d))
    SECTION[sec] = (min(s0, st), max(e0, st + d))

def at(sid, off=0.0):
    return q(SHOT[sid][1] + off)

def shot_at(t_):
    for s in timeline:
        if s[1] - 1e-6 <= t_ < s[1] + s[2] + 1e-6:
            return s
    return timeline[-1]

# ---------------------------------------------------------------- words (output times)
FIX = {"100": "100%"}
placed = []
for d in json.load(open(WORDS)):
    t_ = d["w"].strip()
    if t_ in ("%", "%,", "%.") and placed:
        placed[-1]["text"] += t_[1:]; placed[-1]["end"] = d["e"]; continue
    placed.append({"text": FIX.get(t_, t_), "start": d["s"], "end": d["e"]})
CUTS = [s[1] for s in timeline[1:]]
for w in placed:
    w["start"], w["end"] = q(w["start"]), q(max(w["end"], w["start"] + 0.08))
    w["seg"] = shot_at((w["start"] + min(w["end"], w["start"] + 0.3)) / 2)[0]
    w["sec"] = SHOT[w["seg"]][5]

def wt(text, after=0.0):
    """output start time of the first word == text at/after `after`"""
    for w in placed:
        if w["start"] >= after - 1e-6 and w["text"].lower().strip(".,?!") == text.lower():
            return w["start"]
    raise AssertionError(text)

# ---------------------------------------------------------------- look
FONT = "'Montserrat', sans-serif"
NEON = "#4FE3C1"   # mint, from the towel trim
GRADE = {"preset": "skin-soft", "intensity": 0.3,
         "adjust": {"exposure": 0.02, "contrast": 0.14, "highlights": -0.12, "shadows": 0.06,
                    "whites": 0.0, "blacks": -0.06, "temperature": -0.04, "tint": 0.0,
                    "vibrance": 0.1, "saturation": 0.0},
         "details": {"vignette": 0.16}}

# camera: (offset, scale, ease, dur); first = start state. Short power3.out = punch-in (inner layer)
cam_moves = {
    "hook": [(0, 1.25, None, 0), (0.0, 1.0, "expo.out", 0.7), (wt("tak"), 1.1, "power3.out", 0.2)],
    "prob": [(0, 1.0, None, 0), (0.0, 1.07, "none", 8.86)],
    "t1":   [(0, 1.0, None, 0), (0.0, 1.05, "none", 2.16), (wt("air", 15) - at("t1"), 1.1, "power3.out", 0.22)],
    "t2":   [(0, 1.08, None, 0), (0.0, 1.0, "none", 3.24)],
    "t3":   [(0, 1.0, None, 0), (0.0, 1.04, "none", 2.86), (wt("mula") - at("t3"), 1.1, "power3.out", 0.22)],
    "j":    [(0, 1.0, None, 0), (0.0, 1.05, "none", 3.18)],
    "u":    [(0, 1.08, None, 0), (0.0, 1.0, "none", 6.8)],
    "c":    [(0, 1.0, None, 0), (0.0, 1.06, "none", 5.5), (wt("100%") - at("c"), 1.1, "power3.out", 0.22)],
    "m1":   [(0, 1.0, None, 0), (0.0, 1.05, "none", 4.4)],
    "m2":   [(0, 1.06, None, 0), (0.0, 1.0, "none", 2.94)],
    "cta":  [(0, 1.0, None, 0), (0.0, 1.06, "none", 5.8), (wt("grab") - at("cta"), 1.1, "power3.out", 0.22)],
}

vids, cams_js = [], []
for i, (sid, os_, od, clip, a, sec) in enumerate(timeline):
    vids.append(f'''      <div id="cam-{sid}" class="cam" style="z-index:{i + 1}"><div id="pz-{sid}" class="pz">
        <video id="v-{sid}" class="clip src" src="assets/{clip}.mp4" playsinline muted
          data-start="{os_}" data-duration="{od}" data-media-start="{a}" data-track-index="0"
          data-color-grading='{json.dumps(GRADE)}'></video>
      </div></div>''')
    moves = cam_moves[sid]
    base = moves[0][1]
    cams_js.append(f'      tl.set("#cam-{sid}", {{ scale: {base} }}, {os_});')
    for off, sc, ease, d in moves[1:]:
        if ease == "power3.out" and d <= 0.3:
            cams_js.append(f'      tl.fromTo("#pz-{sid}", {{ scale: 1 }}, {{ scale: {round(sc / base, 3)}, duration: {d}, ease: "{ease}", immediateRender: false }}, {q(os_ + off)});')
        else:
            cams_js.append(f'      tl.to("#cam-{sid}", {{ scale: {sc}, duration: {d}, ease: "{ease}" }}, {q(os_ + off)});')
            base = sc

# ---------------------------------------------------------------- SFX
SFX = []
def sfx(name, t, vol=0.5):
    SFX.append((name, q(max(t, 0)), vol))

# ---------------------------------------------------------------- scenes
SCENES = []
def scene(sid, start, dur, kind="graphics"):
    SCENES.append((sid, q(start), q(dur), kind))

for sec in ("hook", "prob", "test", "honest", "use", "cotton", "mat", "cta"):
    s0, e0 = SECTION[sec]
    scene(sec, s0, e0 - s0)
scene("captions", 0, TOTAL, "captions")

exec(open(os.path.join(HERE, "helpers.py")).read())

files = {}
CROSS = ('<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="none" stroke="#FF4D4D" stroke-width="8"/>'
         '<path d="M33 33 L67 67 M67 33 L33 67" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/></svg>')
DROP = (f'<svg viewBox="0 0 100 100"><path d="M50 6 C 34 32, 20 50, 20 64 a30 30 0 0 0 60 0 C 80 50, 66 32, 50 6Z" '
        f'fill="rgba(79,227,193,.25)" stroke="{NEON}" stroke-width="7" stroke-linejoin="round"/>'
        f'<path d="M36 66 a14 14 0 0 0 12 14" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>')


def rows_html(prefix, rows, top, size, icon, left=70, width=900):
    out = []
    for i, (a, b, _) in enumerate(rows):
        out.append(f'    <div id="{prefix}{i}" class="ab big" style="left:{left}px;width:{width}px;top:{top + i * (size + 26)}px;'
                   f'font-size:{size}px;display:flex;align-items:center;gap:16px;white-space:nowrap">'
                   f'<span class="neon" style="display:inline-block;width:{size + 6}px;height:{size + 6}px;flex:none">{icon}</span>'
                   f'<span>{a} <span class="blu">{b}</span></span></div>')
    return "\n".join(out)


def rows_js(prefix, rows, r):
    return "\n".join(
        f'    tl.fromTo("#{prefix}{i}", {{ opacity: 0, x: -40, filter: "blur(10px)" }}, '
        f'{{ opacity: 1, x: 0, filter: "blur(0px)", duration: 0.28, ease: "power4.out" }}, {r(t)});'
        for i, (_, _, t) in enumerate(rows))


def title2(id_, l1, l2, top, s1, s2, rot=-5):
    css = (f'    #{id_} {{ left: 60px; top: {top}px; width: 960px; transform: rotate({rot}deg); text-align: center; }}\n'
           f'    #{id_}1 {{ font-size: {s1}px; white-space: nowrap; }} #{id_}2 {{ font-size: {s2}px; white-space: nowrap; }}\n')
    body = (f'    <div id="{id_}" class="ab">\n      <div><span id="{id_}1" class="wipe big">{l1}</span></div>\n'
            f'      <div><span id="{id_}2" class="wipe big blu">{l2}</span></div>\n    </div>')
    return css, body


def pop(sel, t):
    return (f'    tl.to("{sel}", {{ scale: 1.08, duration: 0.14, ease: "power2.out" }}, {q(t)});\n'
            f'    tl.to("{sel}", {{ scale: 1, duration: 0.25, ease: "power2.out" }}, {q(t + 0.16)});')

# per-section title band (top px) and caption candidates, from the frames:
# hook/test/cotton/mat: product mid-frame, titles on the clear table below it
# prob: pink towels mid-frame, titles on the wall above; honest/use: towel+hand top half, table below
TY = {"hook": 1330, "prob": 170, "test": 1430, "honest": 1170, "use": 1060, "cotton": 1290, "mat": 1400, "cta": 1410}
CAP = {"hook": [1690, 1740], "prob": [1610, 1560, 1670], "test": [1640, 1700, 1580], "honest": [1600, 1660, 1540],
       "use": [1540, 1600], "cotton": [1660, 1720], "mat": [1660, 1720], "cta": [1700, 1740]}

# ---- 1 hook: CUSTOMER KOMEN / TAK SERAP AIR? -> UJIAN RINGKAS
sec = "hook"; s0, e0 = SECTION[sec]; sd = q(e0 - s0); r = lambda t: q(t - s0); ty = TY[sec]
css, body = title2("ht", "CUSTOMER KOMEN", "TAK SERAP AIR?", ty, 66, 96)
files[sec] = scene_file(sec, css + f'''
    #drop {{ left: 860px; top: {ty - 140}px; width: 120px; height: 120px; }}
''', f'''
{body}
    <div id="drop" class="ab neon">{DROP}</div>
{lbl("l-uji", "UJIAN RINGKAS", 70, ty + 40, "font-size:44px")}
''', f'''
    wipeIn("#ht1", {r(wt("customer"))}, 0.32);
    wipeIn("#ht2", {r(wt("tak"))}, 0.4);
    tl.fromTo("#drop", {{ y: -260, opacity: 0, scale: 0.6 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "bounce.out" }}, {r(wt("air"))});
{pop("#ht2", r(wt("air")))}
    blurOut("#ht, #drop", {r(wt("ujian"))});
    label("#l-uji", {r(wt("ujian"))});
    blurOut("#l-uji", {sd});
''', sd)
sfx("impact-bass-1", 0.02, 0.42)
sfx("whoosh-short", wt("customer"), 0.24)
sfx("whoosh", wt("tak"), 0.26)
sfx("pop", wt("air"), 0.32)
sfx("key-press", wt("ujian"), 0.4)

# ---- 2 problem (b78, titles on the wall above the towels)
sec = "prob"; s0, e0 = SECTION[sec]; sd = q(e0 - s0); r = lambda t: q(t - s0); ty = TY[sec]
css, body = title2("pt", "KEMAMPUAN KAIN", "MENYERAP AIR", ty + 40, 72, 92)
files[sec] = scene_file(sec, css, f'''
{lbl("l-beli", "BELI TUALA TAPI TAK SERAP AIR?", 70, ty, "font-size:40px")}
{lbl("l-seb", "SEBELUM BELI TUALA, TENGOK DULU", 70, ty, "font-size:40px")}
{body}
''', f'''
    label("#l-beli", {r(wt("pernah"))}, {r(wt("sebab"))});
    label("#l-seb", {r(wt("sebelum"))}, {r(wt("kemampuan"))});
    wipeIn("#pt1", {r(wt("kemampuan"))}, 0.34);
    wipeIn("#pt2", {r(wt("menyerap"))}, 0.4);
    blurOut("#pt", {sd});
''', sd)
sfx("whoosh-short", s0 - 0.05, 0.22)
sfx("key-press", wt("pernah"), 0.4)
sfx("glitch-1", wt("tak", wt("rasa")), 0.14)
sfx("key-press", wt("sebelum"), 0.4)
sfx("whoosh", wt("kemampuan"), 0.24)
sfx("sparkle", wt("menyerap"), 0.24)

# ---- 3 test (main): step labels, ring on the puddle, check
sec = "test"; s0, e0 = SECTION[sec]; sd = q(e0 - s0); r = lambda t: q(t - s0); ty = TY[sec]
rows = [("TUALA DAH MULA", "SERAP AIR", wt("tuala", wt("ha")))]
files[sec] = scene_file(sec, "", f'''
{lbl("l-1", "1 · TUANG AIR", 70, ty, "font-size:46px")}
{lbl("l-2", "2 · TEKAP TUALA", 70, ty, "font-size:46px")}
    {SVG_OPEN}<ellipse id="ring" cx="640" cy="1150" rx="300" ry="150" fill="none" stroke="{NEON}" stroke-width="8"
      pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1" transform="rotate(-6 640 1150)"/></svg>
{rows_html("ck", rows, ty, 50, CHECK, left=60)}
''', f'''
    label("#l-1", {r(wt("saya", s0))}, {r(wt("kemudian"))});
    draw("#ring", {r(wt("air", s0))}, 0.5);
    blurOut("#ring", {r(wt("kemudian"))});
    label("#l-2", {r(wt("tekap"))}, {r(wt("ha"))});
{rows_js("ck", rows, r)}
{pop("#ck0", r(wt("serap", wt("mula"))))}
    blurOut("#ck0", {sd});
''', sd)
sfx("whoosh-cinematic", s0 - 0.25, 0.26)
sfx("key-press", wt("saya", s0), 0.4)
sfx("riser", wt("air", s0) - 0.1, 0.12)
sfx("key-press", wt("tekap"), 0.4)
sfx("pop", wt("tuala", wt("ha")), 0.34)
sfx("sparkle", wt("serap", wt("mula")), 0.26)

# ---- 4 honest: JUJURNYA… / BUKAN SEKALI LAP TERUS KERING
sec = "honest"; s0, e0 = SECTION[sec]; sd = q(e0 - s0); r = lambda t: q(t - s0); ty = TY[sec]
css, body = title2("jt", "BUKAN SEKALI LAP", "TERUS KERING", ty + 80, 70, 92)
files[sec] = scene_file(sec, css, f'''
{lbl("l-jujur", "SAYA NAK JUJUR…", 70, ty, "font-size:42px")}
{body}
''', f'''
    label("#l-jujur", {r(wt("nak", s0))});
    wipeIn("#jt1", {r(wt("bukanlah"))}, 0.34);
    wipeIn("#jt2", {r(wt("terus"))}, 0.4);
    blurOut("#l-jujur, #jt", {sd});
''', sd)
sfx("whoosh-short", s0, 0.22)
sfx("key-press", wt("nak", s0), 0.4)
sfx("whoosh", wt("bukanlah"), 0.24)

# ---- 5 daily use: checks + MASIH BOLEH CONSIDER
sec = "use"; s0, e0 = SECTION[sec]; sd = q(e0 - s0); r = lambda t: q(t - s0); ty = TY[sec]
rows = [("KEGUNAAN", "HARIAN", wt("kegunaan")), ("LAP &amp;", "KERINGKAN BADAN", wt("mengelap"))]
files[sec] = scene_file(sec, "", f'''
{rows_html("uc", rows, ty, 52, CHECK)}
{lbl("l-cons", "MASIH BOLEH CONSIDER", 70, ty + 175, "font-size:44px")}
''', f'''
{rows_js("uc", rows, r)}
    label("#l-cons", {r(wt("masih"))});
    blurOut("#uc0, #uc1, #l-cons", {sd});
''', sd)
sfx("pop", wt("kegunaan"), 0.32)
sfx("pop", wt("mengelap"), 0.32)
sfx("key-press", wt("masih"), 0.4)

# ---- 6 cotton (b77 wringing): TAK SAMA DENGAN / 100% COTTON + label
sec = "cotton"; s0, e0 = SECTION[sec]; sd = q(e0 - s0); r = lambda t: q(t - s0); ty = TY[sec]
css, body = title2("ct", "TAK SAMA DENGAN", "100% COTTON", ty, 68, 100)
files[sec] = scene_file(sec, css, f'''
{body}
{lbl("l-mahal", "YANG ITU HARGA JAUH LEBIH MAHAL", 70, ty + 230, "font-size:36px")}
''', f'''
    wipeIn("#ct1", {r(wt("tak", s0))}, 0.34);
    wipeIn("#ct2", {r(wt("100%"))}, 0.4);
{pop("#ct2", r(wt("cotton")))}
    label("#l-mahal", {r(wt("sebab", s0))});
    blurOut("#ct, #l-mahal", {sd});
''', sd)
sfx("glitch-2", s0, 0.12)
sfx("whoosh", wt("100%"), 0.24)
sfx("key-press", wt("sebab", SECTION["cotton"][0]), 0.4)

# ---- 7 material: TENGOK SENDIRI JENIS & MATERIAL -> KLIK BEG KUNING -> BACA DETAIL PRODUK DULU
sec = "mat"; s0, e0 = SECTION[sec]; sd = q(e0 - s0); r = lambda t: q(t - s0); ty = TY[sec]
files[sec] = scene_file(sec, f'''
    #klik {{ left: 70px; top: {ty + 80}px; background: #0b0b0b; color: #FFD400; font-weight: 900; font-size: 40px; padding: 10px 22px;
             border-radius: 999px; white-space: nowrap; box-shadow: 0 8px 26px rgba(0,0,0,.4); display: flex; align-items: center; }}
''', f'''
{lbl("l-mat", "TENGOK SENDIRI JENIS &amp; MATERIAL", 70, ty, "font-size:40px")}
    <div id="klik" class="ab">{BAG.replace('width:34px;height:34px', 'width:44px;height:44px')}KLIK BEG KUNING</div>
{lbl("l-detail", "BACA DETAIL PRODUK DULU", 70, ty, "font-size:42px")}
''', f'''
    label("#l-mat", {r(wt("tengok", s0))}, {r(wt("baca"))});
    tl.fromTo("#klik", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "back.out(1.8)", transformOrigin: "0% 50%" }}, {r(wt("boleh", s0))});
{pop("#klik", r(wt("kuning")))}
    blurOut("#klik", {r(wt("dulu", wt("baca")))});
    label("#l-detail", {r(wt("baca"))});
    blurOut("#l-detail", {sd});
''', sd)
sfx("whoosh-short", s0, 0.2)
sfx("key-press", wt("tengok", s0), 0.4)
sfx("pop", wt("boleh", SECTION["mat"][0]), 0.34)
sfx("key-press", wt("baca"), 0.4)

# ---- 8 CTA: card with BEG KUNING + GRAB SEKARANG (her offer stays in the captions only)
sec = "cta"; s0, e0 = SECTION[sec]; sd = q(e0 - s0); r = lambda t: q(t - s0); ty = TY[sec]
files[sec] = scene_file(sec, f'''
    #wash {{ left: 0; top: 0; width: {W}px; height: {H}px;
             background: linear-gradient(90deg, rgba(79,227,193,0) 0%, rgba(79,227,193,.75) 30%, rgba(140,245,220,.85) 55%, rgba(79,227,193,0) 100%);
             mix-blend-mode: screen; }}
    #card {{ left: 120px; top: {ty}px; width: 840px; height: 190px; border-radius: 32px; background: rgba(255,255,255,.96);
             box-shadow: 0 18px 50px rgba(0,0,0,.35); display: flex; align-items: center; gap: 22px; padding: 14px; }}
    #card img {{ width: 250px; height: 162px; object-fit: cover; border-radius: 22px; }}
    #card .ttl {{ font-weight: 900; font-size: 46px; color: #0b0b0b; line-height: 1; }}
    #card .sub {{ font-weight: 700; font-size: 28px; color: #4b4f58; margin-top: 8px; }}
    #card .pill {{ display: inline-flex; align-items: center; margin-top: 12px; background: #0b0b0b; color: #FFD400; font-weight: 900;
                   font-size: 28px; padding: 8px 18px; border-radius: 999px; }}
    #tag {{ left: 430px; top: {ty + 170}px; background: #E8202A; color: #fff; font-weight: 900; font-size: 32px; padding: 6px 16px;
            border-radius: 12px; transform: rotate(-4deg); white-space: nowrap; }}
''', f'''
    <div id="wash" class="ab" data-layout-ignore></div>
    <div id="card" class="ab">
      <img src="assets/product-thumb.jpg" alt="" />
      <div><div class="ttl">TUALA</div><div class="sub">Baca detail produk dulu</div>
        <div class="pill">{BAG}BEG KUNING</div></div>
    </div>
    <div id="tag" class="ab">GRAB SEKARANG</div>
''', f'''
    tl.fromTo("#wash", {{ x: -{W} }}, {{ x: {W}, duration: 0.55, ease: "power2.inOut" }}, {r(wt("yang", wt("dua")) - 0.2)});
    tl.fromTo("#card", {{ y: 80, opacity: 0, scale: 0.85 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.5)" }}, {r(wt("yang", wt("dua")))});
    tl.fromTo("#tag", {{ scale: 0, rotation: -24 }}, {{ scale: 1, rotation: -4, duration: 0.3, ease: "back.out(2.2)" }}, {r(wt("grab"))});
{pop("#tag", r(wt("grab", wt("boleh", wt("grab")))))}
{pop("#card .pill", r(wt("kuning", wt("dekat"))))}
''', sd)
sfx("riser", wt("yang", wt("dua")) - 0.8, 0.16)
sfx("impact-bass-2", wt("yang", wt("dua")) - 0.2, 0.32)
sfx("notification", wt("yang", wt("dua")), 0.28)
sfx("pop", wt("grab"), 0.34)

# ---- captions: auto-placed where the frame under the phrase is free of hands and towel
import subprocess
import numpy as np
SW, SH = 270, 480

def frame_at(clip, src_t):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{max(src_t, 0):.3f}", "-i", f"{PROJ}/assets/{clip}.mp4",
                          "-frames:v", "1", "-vf", f"scale={SW}:{SH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(SH, SW, 3).astype(np.float32)

def busy_mask(img):
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    v = img.max(-1); c = v - img.min(-1)
    skin = ((r > 95) & (g > 45) & (b > 25) & (r > g) & (g > b) & ((r - g) >= 18) & ((r - g) <= 75)
            & ((g - b) >= 6) & ((g - b) <= 70) & (c >= 40) & (c <= 0.45 * v))
    towel = (v > 110) & (b >= r - 4) & (c < 90)                    # blue/grey towel + wall (wood and wet glare are warm: r > b)
    pink = (r > 170) & (r - g >= 8) & (r - g <= 45) & (b >= g - 4)  # pink towel (cream bedding has g > b)
    m = (skin | towel | pink).astype(np.uint8)
    p = np.pad(m, 1)
    nb = sum(p[1 + dy:SH + 1 + dy, 1 + dx:SW + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1))
    m = (nb >= 6).astype(np.uint8)
    for _ in range(2):
        p = np.pad(m, 1)
        m = (sum(p[1 + dy:SH + 1 + dy, 1 + dx:SW + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1)) > 0).astype(np.uint8)
    return m.astype(bool)

def cam_scale(sid, off):
    moves = cam_moves[sid]
    sc = moves[0][1]; inner = 1.0
    for o, s1, ease, d in moves[1:]:
        if off <= o:
            break
        k = 1.0 if d == 0 else min(1.0, (off - o) / d)
        if ease == "power3.out" and d <= 0.3:
            inner = 1 + (s1 / sc - 1) * k
        else:
            sc = sc + (s1 - sc) * k
    return sc * inner

OX, OY = W * 0.5, H * 0.36
FIXED = {"hook", "use", "cotton", "mat", "cta"}
def cap_box(y, side, txtw):
    w = txtw + 40
    x = {"c": (W - w) / 2, "l": 70, "r": W - 140 - w}[side]
    return x, y, w, 64

for i, w in enumerate(placed):
    s0 = w["start"]
    nxt = placed[i + 1]["start"] if i + 1 < len(placed) else TOTAL
    e0 = q(min(nxt - 0.034, max(w["end"] + 0.25, s0 + 0.2), TOTAL))
    w["e0"] = q(s0 + 0.08) if e0 - s0 < 0.08 else e0
    w["txt"] = html.escape(w["text"].upper().strip(".,?!"))
    tm = (s0 + w["e0"]) / 2
    sid, os_, od, clip, a, sec = SHOT[w["seg"]]
    w["mask"], w["scale"] = busy_mask(frame_at(clip, a + (tm - os_))), cam_scale(sid, tm - os_)

phrases, cur = [], []
for i, w in enumerate(placed):
    cur.append(w)
    n = placed[i + 1] if i + 1 < len(placed) else None
    if (n is None or n["seg"] != w["seg"] or n["start"] - w["end"] >= 0.3
            or re.search(r"[.,?!]$", w["text"]) or len(cur) >= 3):
        phrases.append(cur); cur = []

def coverage(w, x, y, bw, bh=64):
    sc = w["scale"]; m = w["mask"]
    x0 = (OX + (x - OX) / sc) * SW / W; x1 = (OX + (x + bw - OX) / sc) * SW / W
    y0 = (OY + (y - OY) / sc) * SH / H; y1 = (OY + (y + bh - OY) / sc) * SH / H
    sub = m[max(int(y0), 0):min(int(np.ceil(y1)), SH), max(int(x0), 0):min(int(np.ceil(x1)), SW)]
    return float(sub.mean()) if sub.size else 1.0

cap_html, cap_js, i = [], [], 0
for ph in phrases:
    txtw = max(int(0.66 * 44 * len(w["txt"])) + 10 for w in ph)
    cands = [(y, s) for y in CAP[ph[0]["sec"]] for s in ("c", "l", "r")]
    if ph[0]["sec"] in FIXED:   # wet-glare table / towel fills the frame: the mask can't tell, use the band picked by eye
        cands = cands[:1]
    best = None
    for k, (y, side) in enumerate(cands):
        x, yy, bw, bh = cap_box(y, side, txtw)
        cov = max(coverage(w, x, yy, bw) for w in ph)
        score = cov + k * 0.006
        if best is None or score < best[0]:
            best = (score, x, yy, bw, cov)
        if cov < 0.03:
            best = (score, x, yy, bw, cov); break
    _, x, y, bw, cov = best
    for w in ph:
        w["pos"] = (int(x), int(y), round(cov, 3))
        cap_html.append(f'    <div class="cw" id="cw{i}" style="left:{int(x)}px;width:{int(bw)}px;top:{int(y)}px">{w["txt"]}</div>')
        cap_js.append(f'    tl.fromTo("#cw{i}", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.05, ease: "power2.out" }}, {max(q(w["start"] - 0.02), 0)});')
        cap_js.append(f'    tl.set("#cw{i}", {{ opacity: 0, visibility: "hidden" }}, {w["e0"]});')
        i += 1

files["captions"] = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cw {{ position: absolute; text-align: center; opacity: 0;
           font-family: {FONT}; font-weight: 800; font-size: 44px; letter-spacing: .04em; color: #fff; -webkit-text-stroke: 3px rgba(0,0,0,.6); paint-order: stroke fill;
           text-shadow: 0 2px 6px rgba(0,0,0,.8), 0 0 18px rgba(0,0,0,.4); }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-caption-zone>
{chr(10).join(cap_html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cap_js)}
    tl.set({{}}, {{}}, {TOTAL});
    window.__timelines["captions"] = tl;
  </script>
</template>
'''

# ---------------------------------------------------------------- music bed (optional) with ducking under the VO
bgm_tag = ""
if os.path.exists(f"{PROJ}/assets/bgm.wav"):
    LOUD, DUCK = 0.32, 0.11
    pts = [(0.0, LOUD), (0.35, DUCK)]
    for i in range(len(placed) - 1):
        g0, g1 = placed[i]["end"], placed[i + 1]["start"]
        if g1 - g0 >= 0.5:
            pts += [(q(g0 + 0.08), DUCK), (q(g0 + 0.2), LOUD * 0.8), (q(g1 - 0.2), LOUD * 0.8), (q(g1 - 0.06), DUCK)]
    last = placed[-1]["end"]
    pts += [(q(last + 0.1), DUCK), (q(last + 0.3), LOUD), (q(TOTAL - 0.05), 0.0)]
    auto = json.dumps({"version": 1, "lanes": [{"target": "volume", "points": [{"t": t_, "v": round(v, 3)} for t_, v in pts]}]})
    bgm_tag = (f'      <audio id="bgm" class="clip" src="assets/bgm.wav" data-timeline-role="music" data-start="0" '
               f'data-duration="{TOTAL}" data-volume="{DUCK}" data-track-index="8" data-automation=\'{auto}\'></audio>')

MAN = json.load(open(f"{PROJ}/assets/sfx/manifest.json"))
SFX.sort(key=lambda s: s[1])
audio_tags = [f'      <audio id="sfx{i:02d}-{n}" class="clip" src="assets/sfx/{n}.mp3" data-start="{st}" '
              f'data-duration="{min(MAN[n]["duration"], q(TOTAL - st))}" data-volume="{vol}" data-track-index="9"></audio>'
              for i, (n, st, vol) in enumerate(SFX)]

hosts = []
for sid, st, du, kind in SCENES:
    track, z = (2, 60) if kind == "captions" else (1, 50)
    hosts.append(f'''      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html"
        data-start="{st}" data-duration="{du}" data-track-index="{track}" data-track-kind="{kind}"
        data-width="{W}" data-height="{H}" style="z-index:{z}"></div>''')

VO_DUR = 54.64
INDEX = f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Tuala Serap Air</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      .cam, .pz {{ position: absolute; inset: 0; transform-origin: 50% 36%; }}
      .cam video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #flash {{ position: absolute; inset: 0; background: #ffffff; opacity: 0; z-index: 40; pointer-events: none; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}"
      data-width="{W}" data-height="{H}">
      <!-- FOOTAGE: 4 silent clips cut to the voiceover -->
{chr(10).join(vids)}
      <div id="flash"></div>
      <!-- OVERLAYS (graphics) + CAPTIONS -->
{chr(10).join(hosts)}
      <!-- VOICEOVER (cut, denoised, -16 LUFS) -->
      <audio id="vo" class="clip" src="assets/vo.wav" data-start="0" data-duration="{min(VO_DUR, TOTAL)}" data-volume="1" data-track-index="7"></audio>
      <!-- MUSIC -->
{bgm_tag}
      <!-- SFX -->
{chr(10).join(audio_tags)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cams_js)}
      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 0.9, duration: 0.1, ease: "power2.in" }}, {q(SECTION["test"][0] - 0.1)});
      tl.to("#flash", {{ opacity: 0, duration: 0.4, ease: "power2.out" }}, {q(SECTION["test"][0] + 0.02)});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''

os.makedirs(f"{PROJ}/compositions", exist_ok=True)
open(f"{PROJ}/index.html", "w").write(INDEX)
for k, v in files.items():
    open(f"{PROJ}/compositions/{k}.html", "w").write(v)

with open(f"{PROJ}/EDL.md", "w") as f:
    f.write(f"# Edit decision list\n\nTotal: {TOTAL:.2f}s. Voiceover assets/vo.wav (cut list in vo_cuts.json), picture from 4 silent clips.\n\n"
            "| # | Out | Clip | In | Section | Line |\n|---|---|---|---|---|---|\n")
    for i, (sid, os_, od, clip, a, sec) in enumerate(timeline):
        line = " ".join(w["text"] for w in placed if w["seg"] == sid)
        f.write(f"| {i+1} | {os_:.2f}–{os_+od:.2f} | {clip} | {a:.2f}–{a+od:.2f} | {sec} | {line} |\n")
print("phrases", len(phrases)); print("cover>4%:", [(w["text"], w["pos"]) for w in placed if w["pos"][2] > 0.04])
print("TOTAL", TOTAL, "words", len(placed), "sfx", len(SFX), "bgm", bool(bgm_tag))
