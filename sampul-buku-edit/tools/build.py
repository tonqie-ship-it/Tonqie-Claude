"""Generate the HyperFrames project for the second pembalut buku (sampul buku) UGC edit.

Source = one 45.6 s 4K clip (talking head 0-14.7, table demo after), proxied to 1080x1920 30fps.
Run: python3 -I build.py <project_dir> <transcript.json> <edit_words.json>
"""
import json, sys, os, re, html

PROJ, TRANSCRIPT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
FPS = 30

# ---------------------------------------------------------------- cut list (source order is already the funnel)
# dropped: 9.29-14.74 (first "saiz S, M, L" + "So saiz dia memang berbeza": repeated on the demo shot), pauses
SEGS = [
    ("h1", 0.00,  6.16, "talk"),   # Mak ayah yang tengah buat persiapan barang sekolah anak kan. Korang kena tengok tau sampul buku daripada seller ni.
    ("h2", 6.40,  9.29, "talk"),   # Sebab korang buku sekolah anak ni dia ada pelbagai saiz.
    ("d1", 14.74, 19.40, "demo"),  # Bila dah ada saiz yang berbeza macam ni barulah senang korang nak padankan dengan buku sekolah anak kan.
    ("d2", 19.70, 22.74, "demo"),  # Yang ni dia ada saiz S, dia ada saiz M, dia ada saiz L.
    ("d3", 23.12, 28.20, "demo"),  # Lagi satu korang dalam setiap set ni dia ada 10 keping tau. Yang lagi best seller tambah lagi tau.
    ("d4", 28.54, 30.47, "demo"),  # 10 keping untuk saiz M.
    ("d5", 30.78, 33.51, "demo"),  # So total korang akan dapat 40 keping.
    ("d6", 33.91, 35.92, "demo"),  # Tak perlu ambil set berasingan.
    ("d7", 36.18, 41.82, "demo"),  # Ambil satu set macam ni lagi jimat lagi berbaloi. Kalau mak ayah yang tengah cari pembalut buku sekolah kan.
    ("d8", 42.17, 44.98, "demo"),  # Boleh grab laju-laju dekat beg kuning sementara masih ada stok.
]
LAYOUT = {sid: lay for sid, a, b, lay in SEGS}
SEGS = [(sid, a, b) for sid, a, b, lay in SEGS]
BROLL = []
OVR = {}

def q(t):
    return round(round(t * FPS) / FPS, 4)

timeline, t = [], 0.0
for sid, a, b in SEGS:
    d = q(b - a)
    timeline.append((sid, q(t), d, a, b))
    t = q(t + d)
TOTAL = q(t)
SEG = {s[0]: s for s in timeline}

def at(sid, off=0.0):
    return q(SEG[sid][1] + off)

def T(src):
    for sid, os_, od, a, b in timeline:
        if a - 1e-6 <= src <= b + 1e-6:
            return q(os_ + (src - a))
    raise AssertionError(src)

# caption words come from a transcription of the cut audio (edit order), so their times are output times
EDIT_FIX = {"sailor": "seller", "back": "beg", "corner": "kuning", "stop.": "stok.", "stop": "stok", "s,": "S,", "m,": "M,", "l.": "L.", "m.": "M."}
ew = []
for d in json.load(open(sys.argv[3])):
    t_ = d["w"].strip()
    if t_.startswith("-") and ew:
        ew[-1]["text"] += t_; ew[-1]["end"] = d["e"]
    else:
        ew.append({"text": t_, "start": d["s"], "end": d["e"]})
placed = []
for w in ew:
    w["text"] = EDIT_FIX.get(w["text"].lower(), w["text"])
    if w["text"] == "dia" and placed and placed[-1]["text"] == "Bila":
        w["text"] = "dah"      # "Bila dah ada saiz yang berbeza" (whisper hears "dia" on the cut audio)
    placed.append(w)
CUTS = [os_ for sid, os_, od, a, b in timeline[1:]]
for w in placed:
    for c_ in CUTS:
        if w["start"] + 0.04 < c_ < w["end"] - 0.08:
            w["start"] = c_
    w["start"], w["end"] = q(w["start"]), q(max(w["end"], w["start"] + 0.08))
    mid = (w["start"] + min(w["end"], w["start"] + 0.3)) / 2
    w["seg"] = next(sid for sid, os_, od, a, b in timeline if os_ - 1e-6 <= mid < os_ + od + 1e-6)

# ---------------------------------------------------------------- look
FONT = "'Montserrat', sans-serif"
NEON = "#FFC83D"   # school yellow (beg kuning)
GRADE = {"preset": "skin-soft", "intensity": 0.5,
         "adjust": {"exposure": 0.02, "contrast": 0.12, "highlights": -0.14, "shadows": 0.06,
                    "whites": -0.02, "blacks": -0.06, "temperature": 0.01, "tint": 0.0,
                    "vibrance": 0.08, "saturation": 0.0},
         "details": {"vignette": 0.18}}

cam_moves = {
    "h1": [(0, 1.3, None, 0), (0.0, 1.0, "expo.out", 0.7), (3.46, 1.12, "power3.out", 0.2)],
    "h2": [(0, 1.0, None, 0), (0.0, 1.06, "none", 2.9)],
    "d1": [(0, 1.0, None, 0), (0.0, 1.06, "none", 4.66)],
    "d2": [(0, 1.08, None, 0), (0.0, 1.0, "none", 3.04)],
    "d3": [(0, 1.0, None, 0), (0.0, 1.05, "none", 5.08), (3.70, 1.1, "power3.out", 0.22)],
    "d4": [(0, 1.1, None, 0)],
    "d5": [(0, 1.0, None, 0), (1.1, 1.14, "power3.out", 0.22)],
    "d6": [(0, 1.06, None, 0), (0.0, 1.0, "none", 2.0)],
    "d7": [(0, 1.0, None, 0), (0.0, 1.06, "none", 5.64), (1.3, 1.1, "power3.out", 0.22)],
    "d8": [(0, 1.0, None, 0), (0.0, 1.05, "none", 2.8), (0.3, 1.1, "power3.out", 0.22)],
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

scene("hook", 0, at("d1"))
scene("sizes", at("d1"), T(23.90) - at("d1"))
scene("offer", T(23.90), at("d6") - T(23.90))
scene("value", at("d6"), T(38.50) - at("d6"))
scene("cta", T(38.50), TOTAL - T(38.50))
scene("captions", 0, TOTAL, "captions")

exec(open(os.path.join(HERE, "helpers.py")).read())

files = {}
TT = 300    # talking head: top band over the wall/door, clear of her face (face ~720-1050)
DT = 240    # demo: top band over the wall, above the stack of books


def title2(id_, l1, l2, top, s1, s2, rot=-5):
    css = (f'    #{id_} {{ left: 60px; top: {top}px; width: 960px; transform: rotate({rot}deg); text-align: center; }}\n'
           f'    #{id_}1 {{ font-size: {s1}px; white-space: nowrap; }} #{id_}2 {{ font-size: {s2}px; white-space: nowrap; }}\n')
    body = (f'    <div id="{id_}" class="ab">\n      <div><span id="{id_}1" class="wipe big">{l1}</span></div>\n'
            f'      <div><span id="{id_}2" class="wipe big blu">{l2}</span></div>\n    </div>')
    return css, body


def pop(sel, t):
    return (f'    tl.to("{sel}", {{ scale: 1.08, duration: 0.14, ease: "power2.out" }}, {q(t)});\n'
            f'    tl.to("{sel}", {{ scale: 1, duration: 0.25, ease: "power2.out" }}, {q(t + 0.16)});')

# ---- 1 hook (talk): MAK AYAH! / PERSIAPAN BARANG SEKOLAH -> TENGOK DULU SAMPUL BUKU NI -> PELBAGAI SAIZ
sd = SCENES[0][2]; r = lambda t: rel("hook", t)
c1, b1 = title2("ht", "PERSIAPAN", "BARANG SEKOLAH", TT + 70, 70, 92)
c2, b2 = title2("hs", "KENA TENGOK", "SAMPUL BUKU NI", TT + 70, 70, 92)
c3, b3 = title2("hp", "BUKU SEKOLAH ADA", "PELBAGAI SAIZ", TT + 70, 64, 96)
files["hook"] = scene_file("hook", c1 + c2 + c3, f'''
{lbl("l-mak", "MAK AYAH!", 70, TT, "font-size:44px")}
{b1}
{b2}
{b3}
''', f'''
    label("#l-mak", 0.03, {r(T(3.46))});
    wipeIn("#ht1", {r(T(1.30))}, 0.34);
    wipeIn("#ht2", {r(T(2.16))}, 0.4);
    blurOut("#ht", {r(T(3.46))});
    wipeIn("#hs1", {r(T(3.64))}, 0.32);
    wipeIn("#hs2", {r(T(4.30))}, 0.4);
{pop("#hs2", r(T(5.42)))}
    blurOut("#hs", {r(T(6.16))});
    wipeIn("#hp1", {r(T(7.16))}, 0.32);
    wipeIn("#hp2", {r(T(8.34))}, 0.4);
    blurOut("#hp", {sd});
''', sd)
sfx("impact-bass-1", 0.02, 0.42)
sfx("key-press", 0.05, 0.4)
sfx("whoosh-short", T(1.30), 0.24)
sfx("whoosh", T(3.64), 0.24)
sfx("pop", T(5.42), 0.3)
sfx("whoosh-short", T(7.16), 0.22)

# ---- 2 sizes (demo): SENANG PADANKAN, then S / M / L pills
sd = SCENES[1][2]; r = lambda t: rel("sizes", t)
c1, b1 = title2("sp", "BARULAH SENANG", "PADANKAN", DT, 64, 96)
pills = [("S", T(20.58)), ("M", T(21.50)), ("L", T(22.36))]
pill_html = "\n".join(
    f'    <div id="pl{i}" class="ab" style="left:{90 + i * 310}px;top:{DT + 10}px;width:280px;height:150px;border-radius:28px;'
    f'background:rgba(12,12,16,.72);border:4px solid {NEON};display:flex;flex-direction:column;align-items:center;justify-content:center">'
    f'<div class="big" style="font-size:40px">SAIZ</div><div class="big blu" style="font-size:84px">{a}</div></div>'
    for i, (a, _) in enumerate(pills))
pill_js = "\n".join(
    f'    tl.fromTo("#pl{i}", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "back.out(1.8)" }}, {r(t)});'
    for i, (_, t) in enumerate(pills))
files["sizes"] = scene_file("sizes", c1, f'''
{b1}
{pill_html}
''', f'''
    wipeIn("#sp1", {r(T(16.56))}, 0.32);
    wipeIn("#sp2", {r(T(17.42))}, 0.4);
    blurOut("#sp", {r(at("d2"))});
{pill_js}
    blurOut("#pl0, #pl1, #pl2", {sd});
''', sd)
sfx("whoosh-cinematic", at("d1") - 0.3, 0.28)
sfx("whoosh", T(17.42), 0.24)
sfx("pop", T(20.58), 0.32)
sfx("pop", T(21.50), 0.32)
sfx("pop", T(22.36), 0.32)

# ---- 3 offer: SETIAP SET 10 KEPING -> SELLER TAMBAH LAGI +10 SAIZ M -> TOTAL 40 KEPING
sd = SCENES[2][2]; r = lambda t: rel("offer", t)
c1, b1 = title2("o10", "SETIAP SET", "10 KEPING", DT, 64, 100)
c2, b2 = title2("o40", "TOTAL", "40 KEPING", DT - 10, 64, 120)
files["offer"] = scene_file("offer", c1 + c2 + f'''
    #plus {{ left: 70px; top: {DT + 80}px; background: #0b0b0b; color: #FFE066; font-weight: 900; font-size: 56px; padding: 10px 26px;
             border-radius: 22px; border: 4px solid {NEON}; white-space: nowrap; box-shadow: 0 8px 26px rgba(0,0,0,.4); }}
''', f'''
{b1}
{lbl("l-best", "YANG LAGI BEST, SELLER TAMBAH LAGI", 70, DT, "font-size:36px")}
    <div id="plus" class="ab">+10 KEPING SAIZ M</div>
{b2}
''', f'''
    wipeIn("#o101", {r(T(23.98))}, 0.32);
    wipeIn("#o102", {r(T(24.98))}, 0.4);
    blurOut("#o10", {r(T(26.00))});
    label("#l-best", {r(T(26.00))}, {at("d5") - SCENES[2][1]});
    tl.fromTo("#plus", {{ scale: 0, opacity: 0, rotation: -10 }}, {{ scale: 1, opacity: 1, rotation: 0, duration: 0.4, ease: "back.out(1.8)", transformOrigin: "0% 50%" }}, {r(T(28.60))});
    blurOut("#plus", {at("d5") - SCENES[2][1]});
    wipeIn("#o401", {r(T(30.90))}, 0.3);
    wipeIn("#o402", {r(T(31.90))}, 0.4);
{pop("#o402", r(T(32.42)))}
    blurOut("#o40", {sd});
''', sd)
sfx("whoosh-short", T(23.98), 0.22)
sfx("key-press", T(26.00), 0.4)
sfx("pop", T(28.60), 0.34)
sfx("riser", T(31.90) - 0.7, 0.16)
sfx("impact-bass-2", T(31.90), 0.34)

# ---- 4 value: TAK PERLU AMBIL SET BERASINGAN -> LAGI JIMAT LAGI BERBALOI (her words)
sd = SCENES[3][2]; r = lambda t: rel("value", t)
c1, b1 = title2("v1", "TAK PERLU AMBIL", "SET BERASINGAN", DT, 64, 88)
c2, b2 = title2("v2", "LAGI JIMAT", "LAGI BERBALOI", DT, 80, 92)
files["value"] = scene_file("value", c1 + c2, f'''
{b1}
{b2}
''', f'''
    wipeIn("#v11", {r(T(34.00))}, 0.32);
    wipeIn("#v12", {r(T(34.88))}, 0.4);
    blurOut("#v1", {r(at("d7"))});
    wipeIn("#v21", {r(T(37.28))}, 0.32);
    wipeIn("#v22", {r(T(37.74))}, 0.4);
    blurOut("#v2", {sd});
''', sd)
sfx("glitch-1", T(34.00), 0.12)
sfx("whoosh", T(37.28), 0.24)
sfx("sparkle", T(37.90), 0.24)

# ---- 5 CTA: label + card BEG KUNING + GRAB LAJU-LAJU
sd = SCENES[4][2]; r = lambda t: rel("cta", t)
files["cta"] = scene_file("cta", f'''
    #wash {{ left: 0; top: 0; width: {W}px; height: {H}px;
             background: linear-gradient(90deg, rgba(255,200,40,0) 0%, rgba(255,190,20,.8) 30%, rgba(255,220,60,.85) 55%, rgba(255,200,40,0) 100%);
             mix-blend-mode: screen; }}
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
{lbl("l-cari", "MAK AYAH CARI PEMBALUT BUKU SEKOLAH?", 70, DT, "font-size:34px")}
    <div id="wash" class="ab" data-layout-ignore></div>
    <div id="card" class="ab">
      <img src="assets/product-thumb.jpg" alt="" />
      <div><div class="ttl">SET PEMBALUT BUKU</div><div class="sub">Saiz S · M · L · 40 keping</div>
        <div class="pill">{BAG}BEG KUNING</div></div>
    </div>
    <div id="tag" class="ab">GRAB LAJU-LAJU!</div>
''', f'''
    label("#l-cari", {r(T(38.72))}, {r(at("d8"))});
    tl.fromTo("#wash", {{ x: -{W} }}, {{ x: {W}, duration: 0.55, ease: "power2.inOut" }}, {r(at("d8")) - 0.2});
    tl.fromTo("#card", {{ y: -80, opacity: 0, scale: 0.85 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.5)" }}, {r(at("d8"))});
    tl.fromTo("#tag", {{ scale: 0, rotation: -24 }}, {{ scale: 1, rotation: -4, duration: 0.3, ease: "back.out(2.2)" }}, {r(T(42.48))});
{pop("#card .pill", r(T(43.32)))}
''', sd)
sfx("key-press", T(38.72), 0.4)
sfx("impact-bass-2", at("d8") - 0.2, 0.32)
sfx("notification", at("d8"), 0.28)
sfx("pop", T(42.48), 0.34)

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
    "talk": [(1700, "c"), (1640, "c"), (1760, "c"), (1700, "l")],
    # demo: anywhere the table is clear; the top band belongs to the titles
    "demo": [(1700, "l"), (1640, "l"), (1760, "l"), (1700, "c"), (1640, "c"), (1580, "l"), (1760, "c"), (1520, "l")],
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
    <title>Sampul Buku</title>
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
      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 0.9, duration: 0.1, ease: "power2.in" }}, {q(at("d1") - 0.1)});
      tl.to("#flash", {{ opacity: 0, duration: 0.4, ease: "power2.out" }}, {q(at("d1") + 0.02)});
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
    f.write(f"# Edit decision list\n\nTotal: {TOTAL:.2f}s (source 45.65s, 1 clip)\n\n| # | Out | Source | Line |\n|---|---|---|---|\n")
    for i, (sid, os_, od, a, b) in enumerate(timeline):
        line = " ".join(w["text"] for w in placed if w["seg"] == sid)
        f.write(f"| {i+1} | {os_:.2f}–{os_+od:.2f} | {a:.2f}–{b:.2f} | {line} |\n")
    f.write("\n## B-roll (gambar sahaja, suara terus)\n\n")
    for bid, at_src, s_in, d in BROLL:
        f.write(f"- {bid}: out {T(at_src):.2f}–{T(at_src)+d:.2f}, source {s_in:.2f}–{s_in+d:.2f}\n")
print("phrases", len(phrases)); print("cover>4%:", [(w["text"], w["pos"]) for w in placed if w["pos"][2] > 0.04])
print("TOTAL", TOTAL, "words", len(placed), "sfx", len(SFX), "bgm", bool(bgm_tag))
