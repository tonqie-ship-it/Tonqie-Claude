"""Generate the HyperFrames project for the book-cover (pembalut buku) UGC edit.

Source = one pre-cut clip (54.94 s, 4K), proxied to 1080x1920 30fps.
Run: python3 -I build.py <project_dir> <transcript.json>
"""
import json, sys, os, re, html

PROJ, TRANSCRIPT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
FPS = 30

# ---------------------------------------------------------------- cut list (funnel order)
# hook -> problem -> solution -> offer -> sizes (consideration) -> audience -> CTA
# layout: talk = talking head (face top, product at chest: titles/captions on the lower band)
#         demo = hands on the table (titles top band, captions auto-placed)
SEGS = [
    ("hook",  0.00,  4.52, "talk"),   # Mak ayah, jangan beli lagi pembalut buku sebelum korang tengok set pembalut buku yang ni tau.
    ("demo1", 34.99, 46.52, "demo"),  # Kalau guna sampul biasa ... Plastik dia jernih dan tebal, jelas je nampak kalau tulis nama.
    ("o1",    5.61,  9.16, "talk"),   # kalau beli pembalut buku kan korang akan dapat 30 keping je, size S, M dengan L.
    ("o2",    9.38, 10.80, "talk"),   # Tapi kali ni korang, seller
    ("o3",   11.24, 14.46, "talk"),   # baik hati sangat, dia bagi korang size S 10 keping,
    ("o4",   14.84, 15.60, "talk"),   # size M
    ("o5",   15.92, 17.20, "talk"),   # 20 keping tau.
    ("o6",   18.20, 19.10, "talk"),   # Dan size L
    ("o7",   19.32, 20.16, "talk"),   # 10 keping.
    ("o8",   20.46, 22.32, "talk"),   # Total korang akan dapat 40 keping.
    ("sz",   22.34, 31.84, "demo"),   # Size small ... hak milik sekolah korang tak boleh guna.
    ("szL",  31.84, 34.98, "demo"),   # Size large pula ... bersaiz A4.  (slowed, see OVR)
    ("end",  46.52, 54.45, "demo"),   # Untuk mak-mak yang ada anak sekolah ... dapat harga berapa.
]
LAYOUT = {sid: lay for sid, a, b, lay in SEGS}
SEGS = [(sid, a, b) for sid, a, b, lay in SEGS]
BROLL = []
# segments played from their own pre-rendered file: (file, speed, duration). szL = source 31.84-34.98 at 0.88x
# (she says it very fast) plus a 0.43 s breath after "A4" (picture runs on, audio silent)
OVR = {"szL": ("assets/szL.mp4", 0.88, 4.0)}

def q(t):
    return round(round(t * FPS) / FPS, 4)

timeline, t = [], 0.0
for sid, a, b in SEGS:
    d = q(OVR[sid][2]) if sid in OVR else q(b - a)
    timeline.append((sid, q(t), d, a, b))
    t = q(t + d)
TOTAL = q(t)
SEG = {s[0]: s for s in timeline}

def at(sid, off=0.0):
    return q(SEG[sid][1] + off)

def T(src):
    for sid, os_, od, a, b in timeline:
        if a - 1e-6 <= src <= b + 1e-6:
            return q(os_ + (src - a) / (OVR[sid][1] if sid in OVR else 1.0))
    raise AssertionError(src)

# ---------------------------------------------------------------- words
FIX = {"selera": "seller", "seletip": "selotip", "s": "S", "m": "M", "l": "L"}
raw = []
for s in json.load(open(TRANSCRIPT)):
    for w in s["words"]:
        raw.append([w["w"].strip(), w["s"], w["e"]])
words = []
for w in raw:
    if (w[0].startswith("-") or w[0].startswith("'")) and words:
        words[-1][0] += w[0]; words[-1][2] = w[2]
    else:
        words.append(list(w))
for w in words:
    base = re.sub(r"[^\w-]", "", w[0]).lower()
    if base in FIX:
        w[0] = re.sub(re.escape(base), FIX[base], w[0], flags=re.I)

# caption words come from a transcription of the cut audio (edit order), so their times are output times
EDIT_FIX = {"jadi": "jenis", "sel-de-save.": "adhesive,", "F.": "A4.", "simple": "simpel", "tercabut.": "tercabut,"}
ew = []
for d in json.load(open(sys.argv[3])):
    t_ = d["w"].strip()
    if t_.startswith("-") and ew:
        ew[-1]["text"] += t_; ew[-1]["end"] = d["e"]
    else:
        ew.append({"text": t_, "start": d["s"], "end": d["e"]})
placed = []
for i, w in enumerate(ew):
    w["text"] = EDIT_FIX.get(w["text"], w["text"])
    if w["text"] == "benda" and placed and placed[-1]["text"] == "sekolah,":
        placed.append({"text": "inilah", "start": q(w["start"] - 0.3), "end": q(w["start"] - 0.02)})   # heard, dropped by whisper
    placed.append(w)
CUTS = [os_ for sid, os_, od, a, b in timeline[1:]]
for w in placed:
    for c_ in CUTS:   # whisper starts bleed back across a cut: a word that straddles one starts at the cut
        if w["start"] + 0.04 < c_ < w["end"] - 0.08:
            w["start"] = c_
    w["start"], w["end"] = q(w["start"]), q(max(w["end"], w["start"] + 0.08))
    mid = (w["start"] + min(w["end"], w["start"] + 0.3)) / 2
    w["seg"] = next(sid for sid, os_, od, a, b in timeline if os_ - 1e-6 <= mid < os_ + od + 1e-6)

# ---------------------------------------------------------------- look
FONT = "'Montserrat', sans-serif"
NEON = "#FFC83D"   # school yellow (beg kuning)
GRADE = {"preset": "skin-soft", "intensity": 0.5,
         "adjust": {"exposure": 0.0, "contrast": 0.12, "highlights": -0.14, "shadows": 0.04,
                    "whites": -0.02, "blacks": -0.06, "temperature": 0.01, "tint": 0.0,
                    "vibrance": 0.08, "saturation": 0.0},
         "details": {"vignette": 0.18}}

# camera: (offset, scale, ease, dur); first entry = start state. Short power3.out moves = punch-ins (inner layer)
# the talking-head jump cuts alternate framing so each cut reads as intentional
cam_moves = {
    "hook":  [(0, 1.3, None, 0), (0.0, 1.0, "expo.out", 0.7), (2.9, 1.1, "power3.out", 0.2)],
    "demo1": [(0, 1.0, None, 0), (0.0, 1.06, "none", 11.5), (4.08, 1.1, "power3.out", 0.22)],
    "o1":    [(0, 1.0, None, 0), (0.0, 1.05, "none", 3.5)],
    "o2":    [(0, 1.12, None, 0)],
    "o3":    [(0, 1.0, None, 0), (1.9, 1.1, "power3.out", 0.2)],
    "o4":    [(0, 1.14, None, 0)],
    "o5":    [(0, 1.0, None, 0)],
    "o6":    [(0, 1.12, None, 0)],
    "o7":    [(0, 1.0, None, 0)],
    "o8":    [(0, 1.0, None, 0), (0.7, 1.14, "power3.out", 0.22)],
    "sz":    [(0, 1.0, None, 0), (0.0, 1.06, "none", 9.5)],
    "szL":   [(0, 1.0, None, 0), (0.0, 1.05, "none", 4.0)],
    "end":   [(0, 1.0, None, 0), (0.0, 1.05, "none", 3.5), (3.6, 1.1, "power3.out", 0.22)],
}

vids, cams_js = [], []
for i, (sid, os_, od, a, b) in enumerate(timeline):
    vids.append(f'''      <div id="cam-{sid}" class="cam" style="z-index:{i + 1}"><div id="pz-{sid}" class="pz">
        <video id="v-{sid}" class="clip src" src="{OVR[sid][0] if sid in OVR else 'assets/footage.mp4'}" playsinline data-has-audio="true"
          data-start="{os_}" data-duration="{od}" data-media-start="{0 if sid in OVR else a}" data-track-index="0"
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

broll_html = []
BR = {}
for j, (bid, at_src, s_in, d) in enumerate(BROLL):
    st = T(at_src)
    BR[bid] = (st, q(d))
    broll_html.append(f'''      <div id="cam-{bid}" class="cam" style="z-index:{30 + j}"><div class="pz">
        <video id="v-{bid}" class="clip src" src="assets/footage.mp4" playsinline muted
          data-start="{st}" data-duration="{q(d)}" data-media-start="{s_in}" data-track-index="{3 + j}"
          data-color-grading='{json.dumps(GRADE)}'></video>
      </div></div>''')
    cams_js.append(f'      tl.fromTo("#cam-{bid}", {{ scale: 1.12 }}, {{ scale: 1.0, duration: {q(d)}, ease: "power1.out" }}, {st});')

# ---------------------------------------------------------------- SFX
SFX = []
def sfx(name, t, vol=0.5):
    SFX.append((name, q(max(t, 0)), vol))

# ---------------------------------------------------------------- scenes
SCENES = []
def scene(sid, start, dur, kind="graphics"):
    SCENES.append((sid, q(start), q(dur), kind))

scene("hook-title", 0, at("demo1"))
scene("problem", at("demo1"), T(39.07) - at("demo1"))
scene("solution", T(39.07), at("o1") - T(39.07))
scene("offer", at("o1"), at("sz") - at("o1"))
scene("sizes", at("sz"), at("end") - at("sz"))
scene("cta", at("end"), TOTAL - at("end"))
scene("captions", 0, TOTAL, "captions")

exec(open(os.path.join(HERE, "helpers.py")).read())

files = {}
TB = 1370   # talking head: lower band over her jeans (face top, product at chest)
DT = 240    # demo: top band over the table edge, clear of the hands in the middle

CROSS = ('<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="none" stroke="#FF4D4D" stroke-width="8"/>'
         '<path d="M33 33 L67 67 M67 33 L33 67" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/></svg>')


def rows_html(prefix, rows, top, size, icon, left=70, width=940, align="flex-start"):
    out = []
    for i, (a, b, _) in enumerate(rows):
        out.append(f'    <div id="{prefix}{i}" class="ab big" style="left:{left}px;width:{width}px;top:{top + i * (size + 26)}px;'
                   f'font-size:{size}px;display:flex;align-items:center;justify-content:{align};gap:16px;white-space:nowrap">'
                   f'<span class="neon" style="display:inline-block;width:{size + 6}px;height:{size + 6}px;flex:none">{icon}</span>'
                   f'<span>{a} <span class="blu">{b}</span></span></div>')
    return "\n".join(out)


def rows_js(prefix, rows, r):
    return "\n".join(
        f'    tl.fromTo("#{prefix}{i}", {{ opacity: 0, x: -40, filter: "blur(10px)" }}, '
        f'{{ opacity: 1, x: 0, filter: "blur(0px)", duration: 0.28, ease: "power4.out" }}, {r(t)});'
        for i, (_, _, t) in enumerate(rows))


# ---- 1 hook: MAK AYAH! / JANGAN BELI LAGI / PEMBALUT BUKU (her words)
sd = SCENES[0][2]; r = lambda t: rel("hook-title", t)
files["hook-title"] = scene_file("hook-title", f'''
    #ht {{ left: 60px; top: {TB}px; width: 960px; transform: rotate(-5deg); text-align: center; }}
    #ht1 {{ font-size: 70px; white-space: nowrap; }} #ht2 {{ font-size: 88px; white-space: nowrap; }}
''', f'''
{lbl("l-mak", "MAK AYAH!", 70, TB - 90)}
    <div id="ht" class="ab">
      <div><span id="ht1" class="wipe big">JANGAN BELI LAGI</span></div>
      <div><span id="ht2" class="wipe big blu">PEMBALUT BUKU</span></div>
    </div>
''', f'''
    label("#l-mak", 0.03);
    wipeIn("#ht1", {r(T(0.58))}, 0.34);
    wipeIn("#ht2", {r(T(1.36))}, 0.4);
    tl.to("#ht2", {{ scale: 1.08, duration: 0.14, ease: "power2.out" }}, {r(T(3.36))});
    tl.to("#ht2", {{ scale: 1, duration: 0.25, ease: "power2.out" }}, {r(T(3.52))});
    blurOut("#l-mak, #ht", {sd});
''', sd)
sfx("impact-bass-1", 0.03, 0.45)
sfx("key-press", 0.06, 0.4)
sfx("whoosh-short", T(0.58), 0.26)
sfx("whoosh-short", T(1.36), 0.24)
sfx("pop", T(3.36), 0.3)

# ---- 2 problem: SAMPUL BIASA? x koyak / tercabut / comot
sd = SCENES[1][2]; r = lambda t: rel("problem", t)
rows = [("KEJAP", "KOYAK", T(36.24)), ("KEJAP", "TERCABUT", T(37.14)), ("BUKU CEPAT", "COMOT", T(37.86))]
files["problem"] = scene_file("problem", "", f'''
{lbl("l-biasa", "GUNA SAMPUL BIASA?", 70, DT)}
{rows_html("px", rows, DT + 80, 58, CROSS)}
''', f'''
    label("#l-biasa", {r(T(35.52))});
{rows_js("px", rows, r)}
    blurOut("#l-biasa, #px0, #px1, #px2", {sd});
''', sd)
sfx("whoosh-cinematic", at("demo1") - 0.3, 0.3)
sfx("key-press", T(35.52), 0.4)
sfx("glitch-1", T(36.24), 0.14)

# ---- 3 solution: JENIS ADHESIVE + checks, then PLASTIK JERNIH & TEBAL
sd = SCENES[2][2]; r = lambda t: rel("solution", t)
rows = [("TAMPAL", "TERUS", T(40.38)), ("TAK PERLU", "SELOTIP", T(41.16)), ("LEKAT", "KEMAS", T(42.58))]
files["solution"] = scene_file("solution", f'''
    #st {{ left: 60px; top: {DT}px; width: 960px; transform: rotate(-5deg); text-align: center; }}
    #st1 {{ font-size: 60px; white-space: nowrap; }} #st2 {{ font-size: 92px; white-space: nowrap; }}
    #pt {{ left: 60px; top: {DT}px; width: 960px; transform: rotate(-5deg); text-align: center; }}
    #pt1 {{ font-size: 84px; white-space: nowrap; }} #pt2 {{ font-size: 84px; white-space: nowrap; }}
''', f'''
    <div id="st" class="ab">
      <div><span id="st1" class="wipe big">YANG NI JENIS</span></div>
      <div><span id="st2" class="wipe big blu">ADHESIVE</span></div>
    </div>
{rows_html("sc", rows, DT + 210, 54, CHECK)}
    <div id="pt" class="ab">
      <div><span id="pt1" class="wipe big">PLASTIK JERNIH</span></div>
      <div><span id="pt2" class="wipe big blu">&amp; TEBAL</span></div>
    </div>
{lbl("l-nama", "JELAS TULIS NAMA", 70, DT + 250)}
''', f'''
    wipeIn("#st1", {r(T(39.24))}, 0.3);
    wipeIn("#st2", {r(T(39.70))}, 0.4);
{rows_js("sc", rows, r)}
    blurOut("#st, #sc0, #sc1, #sc2", {r(T(43.62))});
    wipeIn("#pt1", {r(T(43.84))}, 0.34);
    wipeIn("#pt2", {r(T(44.50))}, 0.34);
    label("#l-nama", {r(T(45.0))});
    blurOut("#pt, #l-nama", {sd});
''', sd)
sfx("pop", T(41.16), 0.32)
sfx("pop", T(42.58), 0.32)
sfx("whoosh-short", T(43.84), 0.22)
sfx("sparkle", T(44.50), 0.26)
sfx("key-press", T(45.0), 0.4)

# ---- 4 offer (talking head, lower band): 30 KEPING JE -> struck, S/M/L pills, TOTAL 40 KEPING
sd = SCENES[3][2]; r = lambda t: rel("offer", t)
pills = [("S", "10", T(13.46)), ("M", "20", T(15.40)), ("L", "10", T(18.84))]
pill_html = "\n".join(
    f'    <div id="pl{i}" class="ab" style="left:{60 + i * 330}px;top:{TB + 20}px;width:300px;height:150px;border-radius:28px;'
    f'background:rgba(12,12,16,.72);border:4px solid {NEON};display:flex;flex-direction:column;align-items:center;justify-content:center">'
    f'<div class="big" style="font-size:40px">SIZE {a}</div><div class="big blu" style="font-size:48px;white-space:nowrap">{b} KEPING</div></div>'
    for i, (a, b, _) in enumerate(pills))
pill_js = "\n".join(
    f'    tl.fromTo("#pl{i}", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "back.out(1.8)" }}, {r(t)});'
    for i, (_, _, t) in enumerate(pills))
files["offer"] = scene_file("offer", f'''
    #o30 {{ left: 60px; top: {TB + 10}px; width: 960px; text-align: center; font-size: 104px; white-space: nowrap; }}
    #o40 {{ left: 60px; top: {TB - 10}px; width: 960px; text-align: center; transform: rotate(-5deg); }}
    #o40a {{ font-size: 64px; }} #o40b {{ font-size: 120px; }}
''', f'''
    <div id="o30" class="ab big">30 KEPING <span class="blu">JE?</span></div>
    {SVG_OPEN}<path id="strike" d="M150 1450 L 930 1410" fill="none" stroke="#FF4D4D" stroke-width="12" stroke-linecap="round"
      pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>
{lbl("l-seller", "SELLER BAIK HATI SANGAT", 70, TB - 80)}
{pill_html}
    <div id="o40" class="ab">
      <div><span id="o40a" class="wipe big">TOTAL</span></div>
      <div><span id="o40b" class="wipe big blu">40 KEPING</span></div>
    </div>
''', f'''
    tl.fromTo("#o30", {{ opacity: 0, scale: 1.3, filter: "blur(12px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.3, ease: "power4.out" }}, {r(T(7.02))});
    draw("#strike", {r(at("o2"))}, 0.3);
    blurOut("#o30, #strike", {r(at("o3"))});
    label("#l-seller", {r(T(11.30))}, {r(T(13.30))});
{pill_js}
    blurOut("#pl0, #pl1, #pl2", {r(T(21.10))});
    wipeIn("#o40a", {r(T(21.00))}, 0.3);
    wipeIn("#o40b", {r(T(21.18))}, 0.4);
    tl.to("#o40b", {{ scale: 1.08, duration: 0.14, ease: "power2.out" }}, {r(T(21.70))});
    tl.to("#o40b", {{ scale: 1, duration: 0.25, ease: "power2.out" }}, {r(T(21.86))});
    blurOut("#o40", {sd});
''', sd)
sfx("whoosh-short", at("o1") - 0.03, 0.2)
sfx("impact-bass-1", T(7.02), 0.3)
sfx("pop", T(13.46), 0.34)
sfx("pop", T(15.40), 0.34)
sfx("pop", T(18.84), 0.34)
sfx("impact-bass-2", T(21.18), 0.34)

# ---- 5 sizes (demo): one label per size, her caveat on school-owned textbooks kept
sd = SCENES[4][2]; r = lambda t: rel("sizes", t)
labels = [("l-s", "SIZE S · BUKU EXERCISE", T(22.54), T(25.62)),
          ("l-m", "SIZE M · BUKU TEKS AKTIVITI", T(25.70), T(31.84)),
          ("l-x", "BUKU TEKS HAK MILIK SEKOLAH: TAK BOLEH", T(29.78), T(31.84)),
          ("l-l", "SIZE L · BUKU TEKS A4", T(31.96), None)]
files["sizes"] = scene_file("sizes", "", "\n".join(
    lbl(i, txt, 70, DT + (70 if i == "l-x" else 0), "font-size:40px" if i != "l-x" else "font-size:30px;background:#FFE3E3")
    for i, txt, _, _ in labels), "\n".join(
    f'    label("#{i}", {r(a)}' + (f', {r(b)});' if b else ');') for i, txt, a, b in labels) + f'\n    blurOut("#l-l", {sd});', sd)
sfx("key-press", T(22.54), 0.4)
sfx("key-press", T(25.70), 0.4)
sfx("notification", T(29.78), 0.22)
sfx("key-press", T(31.96), 0.4)

# ---- 6 audience + CTA: SIMPEL & JIMAT, card with BEG KUNING
sd = SCENES[5][2]; r = lambda t: rel("cta", t)
files["cta"] = scene_file("cta", f'''
    #wash {{ left: 0; top: 0; width: {W}px; height: {H}px;
             background: linear-gradient(90deg, rgba(255,200,40,0) 0%, rgba(255,190,20,.8) 30%, rgba(255,220,60,.85) 55%, rgba(255,200,40,0) 100%);
             mix-blend-mode: screen; }}
    #at {{ left: 60px; top: {DT + 60}px; width: 960px; transform: rotate(-5deg); text-align: center; }}
    #at1 {{ font-size: 72px; white-space: nowrap; }} #at2 {{ font-size: 72px; white-space: nowrap; }}
    #card {{ left: 120px; top: {DT}px; width: 840px; height: 190px; border-radius: 32px; background: rgba(255,255,255,.96);
             box-shadow: 0 18px 50px rgba(0,0,0,.35); display: flex; align-items: center; gap: 22px; padding: 14px; }}
    #card img {{ width: 250px; height: 162px; object-fit: cover; border-radius: 22px; }}
    #card .ttl {{ font-weight: 900; font-size: 42px; color: #0b0b0b; line-height: 1; }}
    #card .sub {{ font-weight: 700; font-size: 30px; color: #4b4f58; margin-top: 8px; }}
    #card .pill {{ display: inline-flex; align-items: center; margin-top: 12px; background: #0b0b0b; color: #FFD400; font-weight: 900;
                   font-size: 28px; padding: 8px 18px; border-radius: 999px; }}
    #tag {{ left: 400px; top: {DT + 170}px; background: #E8202A; color: #fff; font-weight: 900; font-size: 30px; padding: 6px 14px;
            border-radius: 12px; transform: rotate(-4deg); white-space: nowrap; }}
''', f'''
{lbl("l-mak2", "UNTUK MAK-MAK YANG ADA ANAK SEKOLAH", 70, DT)}
    <div id="at" class="ab">
      <div><span id="at1" class="wipe big">BENDA SIMPEL</span></div>
      <div><span id="at2" class="wipe big blu">&amp; JIMAT</span></div>
    </div>
    <div id="wash" class="ab" data-layout-ignore></div>
    <div id="card" class="ab">
      <img src="assets/product-thumb.jpg" alt="" />
      <div><div class="ttl">SET PEMBALUT BUKU</div><div class="sub">Adhesive · S 10 · M 20 · L 10</div>
        <div class="pill">{BAG}BEG KUNING</div></div>
    </div>
    <div id="tag" class="ab">CHECK HARGA</div>
''', f'''
    label("#l-mak2", {r(T(46.70))}, {r(T(50.08))});
    wipeIn("#at1", {r(T(48.06))}, 0.34);
    wipeIn("#at2", {r(T(48.76))}, 0.38);
    blurOut("#at", {r(T(50.08))});
    tl.fromTo("#wash", {{ x: -{W} }}, {{ x: {W}, duration: 0.55, ease: "power2.inOut" }}, {r(T(50.08))});
    tl.fromTo("#card", {{ y: -80, opacity: 0, scale: 0.85 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.5)" }}, {r(T(50.46))});
    tl.fromTo("#tag", {{ scale: 0, rotation: -24 }}, {{ scale: 1, rotation: -4, duration: 0.3, ease: "back.out(2.2)" }}, {r(T(52.12))});
    tl.to("#tag", {{ scale: 1.1, duration: 0.14, ease: "power2.out" }}, {r(T(53.78))});
    tl.to("#tag", {{ scale: 1, duration: 0.25, ease: "power2.out" }}, {r(T(53.94))});
''', sd)
sfx("key-press", T(46.70), 0.4)
sfx("whoosh", T(48.06), 0.22)
sfx("riser", T(48.9) - 0.6, 0.18)
sfx("impact-bass-2", T(50.08), 0.34)
sfx("notification", T(50.46), 0.3)
sfx("pop", T(52.12), 0.34)

# ---- captions: one word, white. Each word is placed where the frame under it is free of hands (skin)
# and bottles (dark red-brown): candidates are tried in order, scored on the actual source frame.
import subprocess
import numpy as np
SW, SH = 270, 480          # analysis frame size (1/4)

def frame_at(src_t, path="assets/footage.mp4"):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{max(src_t, 0):.3f}", "-i", f"{PROJ}/{path}",
                          "-frames:v", "1", "-vf", f"scale={SW}:{SH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(SH, SW, 3).astype(np.float32)

def busy_mask(img, lay="demo"):
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    v = img.max(-1); c = v - img.min(-1)
    m = ((r > 95) & (g > 45) & (b > 25) & (r > g) & (g > b) & ((r - g) >= 18) & ((r - g) <= 75)
         & ((g - b) >= 6) & ((g - b) <= 70) & (c >= 40) & (c <= 0.45 * v))          # hands / face
    if lay == "demo":
        m = m | ((v > 175) & (c < 40))     # the product: white backing sheets and clear covers
    m = m.astype(np.uint8)
    p = np.pad(m, 1)
    nb = sum(p[1 + dy:SH + 1 + dy, 1 + dx:SW + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1))
    m = (nb >= 6).astype(np.uint8)
    for _ in range(2):
        p = np.pad(m, 1)
        m = (sum(p[1 + dy:SH + 1 + dy, 1 + dx:SW + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1)) > 0).astype(np.uint8)
    return m.astype(bool)

def cam_scale(sid, off):
    moves = cam_moves.get(sid)
    if not moves:
        return 1.0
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
CANDS_BY = {
    # talking head: lower band under the product, below the titles band when one is up
    "talk": [(1600, "c"), (1660, "c"), (1600, "l"), (1600, "r"), (1720, "c")],
    # demo: anywhere the table is clear; the top band belongs to the titles
    "demo": [(1620, "c"), (1540, "c"), (1700, "c"), (1460, "c"), (1620, "l"), (1620, "r"), (1540, "l"), (1540, "r"),
             (1380, "c"), (1300, "c"), (1380, "l"), (1380, "r")],
}
LABEL_TIMES = []
def cap_box(y, side, txtw):
    w = txtw + 40
    x = {"c": (W - w) / 2, "l": 70, "r": W - 140 - w}[side]   # right: clear of the TikTok button column
    return x, y, w, 64

# timing + per-word frame masks
for i, w in enumerate(placed):
    s0 = w["start"]
    nxt = placed[i + 1]["start"] if i + 1 < len(placed) else TOTAL
    e0 = q(min(nxt - 0.034, max(w["end"] + 0.25, s0 + 0.2), TOTAL))
    w["e0"] = q(s0 + 0.08) if e0 - s0 < 0.08 else e0
    w["txt"] = html.escape(w["text"].upper().strip(".,?!"))
    tm = (s0 + w["e0"]) / 2
    sid, os_, od, a, b = SEG[w["seg"]]
    src, scale, br = a + (tm - os_), cam_scale(sid, tm - os_), None
    for bid, (bst, bd) in BR.items():
        if bst <= tm < bst + bd:
            src = next(x[2] for x in BROLL if x[0] == bid) + (tm - bst)
            scale = 1.12 + (1.0 - 1.12) * ((tm - bst) / bd); br = bid
    fr_ = frame_at(tm - os_, OVR[sid][0]) if sid in OVR else frame_at(src)
    w["mask"], w["scale"], w["br"], w["tm"] = busy_mask(fr_, LAYOUT[w["seg"]]), scale, br, tm
    w["low"] = any(ls - 0.05 <= tm <= le + 0.05 for ls, le in LABEL_TIMES)

# phrases: one position per phrase so the caption doesn't hop word to word
phrases, cur = [], []
for i, w in enumerate(placed):
    cur.append(w)
    n = placed[i + 1] if i + 1 < len(placed) else None
    if (n is None or n["seg"] != w["seg"] or n["br"] != w["br"] or n["low"] != w["low"]
            or n["start"] - w["end"] >= 0.3 or re.search(r"[.,?!]$", w["text"]) or len(cur) >= 3):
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
    best = None
    for k, (y, side) in enumerate(CANDS_BY[LAYOUT[ph[0]["seg"]]]):
        if ph[0]["low"] and y + 64 > 1690:
            continue
        x, yy, bw, bh = cap_box(y, side, txtw)
        cov = max(coverage(w, x, yy, bw) for w in ph)
        if os.environ.get("DBG") and ph[0]["text"] in os.environ["DBG"].split(","):
            print(ph[0]["text"], y, side, [round(coverage(w, x, yy, bw), 3) for w in ph], [round(w["scale"], 2) for w in ph])
        score = cov + k * 0.006
        if best is None or score < best[0]:
            best = (score, x, yy, bw, cov)
        if cov < 0.03:               # first clean spot in preference order (centre first)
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

# ---------------------------------------------------------------- music bed (optional) with ducking under her voice
bgm_tag = ""
if os.path.exists(f"{PROJ}/assets/bgm.wav"):
    LOUD, DUCK = 0.32, 0.11
    pts = [(0.0, LOUD), (0.35, DUCK)]
    # open up only in gaps >= 0.5 s between words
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

INDEX = f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Pembalut Buku</title>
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
      <!-- FOOTAGE: jump-cut edit of assets/footage.mp4 (1 clip) -->
{chr(10).join(vids)}
      <!-- B-ROLL cutaways (picture only) -->
{chr(10).join(broll_html)}
      <div id="flash"></div>
      <!-- OVERLAYS (graphics) + CAPTIONS -->
{chr(10).join(hosts)}
      <!-- MUSIC -->
{bgm_tag}
      <!-- SFX -->
{chr(10).join(audio_tags)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cams_js)}
      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, ease: "power2.in" }}, {q(T(39.07) - 0.1)});
      tl.to("#flash", {{ opacity: 0, duration: 0.4, ease: "power2.out" }}, {q(T(39.07) + 0.02)});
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
    f.write(f"# Edit decision list\n\nTotal: {TOTAL:.2f}s (source 54.94s, 1 clip)\n\n| # | Out | Source | Line |\n|---|---|---|---|\n")
    for i, (sid, os_, od, a, b) in enumerate(timeline):
        line = " ".join(w["text"] for w in placed if w["seg"] == sid)
        f.write(f"| {i+1} | {os_:.2f}–{os_+od:.2f} | {a:.2f}–{b:.2f} | {line} |\n")
    f.write("\n## B-roll (gambar sahaja, suara terus)\n\n")
    for bid, at_src, s_in, d in BROLL:
        f.write(f"- {bid}: out {T(at_src):.2f}–{T(at_src)+d:.2f}, source {s_in:.2f}–{s_in+d:.2f}\n")
print("phrases", len(phrases)); print("cover>4%:", [(w["text"], w["pos"]) for w in placed if w["pos"][2] > 0.04])
print("TOTAL", TOTAL, "words", len(placed), "sfx", len(SFX), "bgm", bool(bgm_tag))
