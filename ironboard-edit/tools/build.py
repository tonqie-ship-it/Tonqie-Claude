"""Generate the HyperFrames project for the ironing-board UGC edit.

Source = one 4K clip (58.84 s), proxied to 1080x1920 30fps.
Run: python3 -I build.py <project_dir> <transcript.json>
"""
import json, sys, os, re, html

PROJ, TRANSCRIPT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
FPS = 30

# ---------------------------------------------------------------- cut list (funnel order)
# (id, src_in, src_out, layout); layout says where captions may sit:
#   wide  = full-body shot, board at waist: on the shirt between her face and the board
#   low   = full-body shot, board lower in frame: on the shirt just above the board
#   close = board fills the lower frame, face cropped: on the shirt above the board
#   side  = board held upright in the middle: left / right columns over the curtains
SEGS = [
    ("jgn1",   10.50, 12.72, "wide"),   # Jangan tengok harga dan
    ("jgn2",   13.20, 14.26, "wide"),   # rupa sahaja tau.
    ("aud",     7.40, 10.13, "wide"),   # Kalau korang jenis selalu gosok baju dekat rumah kan?
    ("kena",   14.42, 17.30, "close"),  # Korang kena tengok juga tau, pelapik untuk ironboard.
    ("mdl1",   18.38, 20.73, "close"),  # Model ni korang, dia guna pelapik
    ("mdl2",   21.27, 22.34, "close"),  # daripada kapas.
    ("cabut",  22.60, 25.11, "close"),  # So yang ni dia boleh cabut dan mudah nak basuh.
    ("lagi",   25.78, 27.24, "wide"),   # Lagi satu, kalau korang tengok,
    ("kain1",  28.17, 28.82, "wide"),   # yang ni kan
    ("kain2",  29.20, 31.00, "wide"),   # (dia) jenis kain penebat haba tau.
    ("hangus", 32.16, 34.52, "close"),  # So dia tak mudah hangus, dia tak mudah terbakar.
    ("besi",   34.52, 39.40, "side"),   # Lagi satu, ironboard ni kan semua full body dia daripada besi kukuh.
    ("laras",  39.69, 43.20, "side"),   # Yang lagi best korang, dia dah siap ada besi laras dekat bawah ni.
    ("tinggi", 43.50, 47.46, "side"),   # Ketinggian dia boleh laras sehingga 90 cm tau.
    ("cari",   49.54, 53.32, "low"),    # Kalau korang tengah cari ironboard yang kukuh, yang selesa macam ni kan?
    ("cta",    54.01, 58.04, "low"),    # Saya dah letak dalam beg kuning. Korang boleh check sendiri tau dapat harga berapa.
]
LAYOUT = {sid: lay for sid, a, b, lay in SEGS}
SEGS = [(sid, a, b) for sid, a, b, lay in SEGS]
BROLL = []   # no cutaways: the close-ups are already in the take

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

# ---------------------------------------------------------------- words
FIX = {"penerbat": "penebat"}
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
        w[0] = re.sub(base, FIX[base], w[0], flags=re.I)
    if w[0].lower() == "cm":
        w[0] = "CM"

# whisper word clocks run early/late by up to ~0.3 s on this file: place by overlap with the kept range
placed = []
for txt, s, e in words:
    best = None
    for seg in timeline:
        ov = min(e, seg[4]) - max(s, seg[3])
        if ov > 0 and (ov >= 0.12 or ov >= 0.5 * (e - s) or (seg[3] <= e <= seg[4] and ov >= 0.06)
                       or (seg[3] <= e <= seg[4] and e - s >= 0.5 and ov > 0)) and (best is None or ov > best[0]):
            best = (ov, seg)
    if best:
        sid, os_, od, a, b = best[1]
        ws = os_ + (max(s, a) - a)
        we = os_ + (min(e, b) - a)
        placed.append({"text": txt, "start": q(ws), "end": q(max(we, ws + 0.08)), "seg": sid})
# the stumbled "di" before "jenis kain" sits in the cut gap; drop it if it lands anyway
placed = [w for w in placed if not (w["seg"] in ("kain1", "kain2") and w["text"].lower() == "di")]

# ---------------------------------------------------------------- look
FONT = "'Montserrat', sans-serif"
NEON = "#FF9F43"   # warm orange, picked from her scarf
GRADE = {"preset": "skin-soft", "intensity": 0.5,
         "adjust": {"exposure": -0.02, "contrast": 0.13, "highlights": -0.16, "shadows": 0.03,
                    "whites": -0.03, "blacks": -0.07, "temperature": 0.01, "tint": 0.0,
                    "vibrance": 0.06, "saturation": -0.02},
         "details": {"vignette": 0.2}}

# camera: (offset, scale, ease, dur); first entry = start state. Short power3.out moves = punch-ins (inner layer)
cam_moves = {
    "jgn1":   [(0, 1.3, None, 0), (0.0, 1.0, "expo.out", 0.7), (1.0, 1.1, "power3.out", 0.2)],
    "jgn2":   [(0, 1.12, None, 0), (0.1, 1.2, "power3.out", 0.2)],
    "aud":    [(0, 1.0, None, 0), (0.0, 1.06, "none", 2.7)],
    "kena":   [(0, 1.0, None, 0), (1.1, 1.1, "power3.out", 0.22)],
    "mdl1":   [(0, 1.0, None, 0), (0.0, 1.06, "none", 2.3)],
    "mdl2":   [(0, 1.1, None, 0), (0.0, 1.16, "none", 1.0)],
    "cabut":  [(0, 1.0, None, 0), (0.6, 1.1, "power3.out", 0.2)],
    "lagi":   [(0, 1.15, None, 0), (0.0, 1.0, "power2.out", 1.2)],
    "kain1":  [(0, 1.0, None, 0)],
    "kain2":  [(0, 1.0, None, 0), (0.6, 1.1, "power3.out", 0.2)],
    "hangus": [(0, 1.0, None, 0), (0.0, 1.06, "none", 2.3)],
    "besi":   [(0, 1.0, None, 0), (3.2, 1.08, "power3.out", 0.22)],
    "laras":  [(0, 1.0, None, 0), (0.0, 1.05, "none", 3.4)],
    "tinggi": [(0, 1.0, None, 0), (1.9, 1.08, "power3.out", 0.2)],
    "cari":   [(0, 1.18, None, 0), (0.0, 1.0, "power2.out", 1.4)],
    "cta":    [(0, 1.0, None, 0), (0.0, 1.06, "none", 3.9)],
}

vids, cams_js = [], []
for i, (sid, os_, od, a, b) in enumerate(timeline):
    vids.append(f'''      <div id="cam-{sid}" class="cam" style="z-index:{i + 1}"><div id="pz-{sid}" class="pz">
        <video id="v-{sid}" class="clip src" src="assets/footage.mp4" playsinline data-has-audio="true"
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

scene("hook-title", 0, at("aud"))
scene("audience", at("aud"), at("kena") - at("aud"))
scene("pad", at("kena") - 0.2, at("lagi") - at("kena") + 0.2)
scene("heat", at("lagi"), at("besi") - at("lagi"))
scene("frame", at("besi"), at("cari") - at("besi"))
scene("cta", at("cari"), TOTAL - at("cari"))
scene("captions", 0, TOTAL, "captions")

exec(open(os.path.join(HERE, "helpers.py")).read())

files = {}
MID = 600   # wide shots: on her shirt, between face (ends ~y 500) and the board (top ~y 1130)
TOPC = 320  # close shots: on her shirt above the board (her face is out of frame)


def checks(prefix, rows, top, size=62):
    """rows: [(white, accent, src_time)] -> html"""
    out = []
    for i, (a, b, _) in enumerate(rows):
        out.append(f'    <div id="{prefix}{i}" class="ctr big" style="left:40px;width:1000px;top:{top + i * (size + 30)}px;'
                   f'font-size:{size}px;display:flex;align-items:center;justify-content:center;gap:16px">'
                   f'<span class="neon" style="display:inline-block;width:{size + 6}px;height:{size + 6}px">{CHECK}</span>'
                   f'<span>{a} <span class="blu">{b}</span></span></div>')
    return "\n".join(out)


def checks_js(prefix, rows, r):
    return "\n".join(
        f'    tl.fromTo("#{prefix}{i}", {{ opacity: 0, x: -40, filter: "blur(10px)" }}, '
        f'{{ opacity: 1, x: 0, filter: "blur(0px)", duration: 0.28, ease: "power4.out" }}, {r(t)});'
        for i, (_, _, t) in enumerate(rows))


# ---- 1 hook: JANGAN TENGOK / HARGA & RUPA SAHAJA (her words), angled wipe on her shirt
sd = SCENES[0][2]; r = lambda t: rel("hook-title", t)
files["hook-title"] = scene_file("hook-title", f'''
    #ht {{ left: 60px; top: {MID - 20}px; width: 960px; transform: rotate(-6deg); text-align: center; }}
    #ht1 {{ font-size: 76px; white-space: nowrap; }} #ht2 {{ font-size: 60px; white-space: nowrap; }}
''', f'''
    <div id="ht" class="ab">
      <div><span id="ht1" class="wipe big">JANGAN TENGOK</span></div>
      <div><span id="ht2" class="wipe big blu">HARGA &amp; RUPA SAHAJA</span></div>
    </div>
    {SVG_OPEN}{neon_path("harc", "M120 860 C 360 845, 700 815, 960 740", 8)}</svg>
''', f'''
    wipeIn("#ht1", 0.08, 0.36);
    wipeIn("#ht2", {r(T(11.32))}, 0.4);
    draw("#harc", {r(T(11.6))}, 0.5);
    blurOut("#ht, #harc", {sd});
''', sd)
sfx("impact-bass-1", 0.03, 0.45)
sfx("whoosh-short", 0.06, 0.28)
sfx("whoosh-short", T(11.32), 0.24)
sfx("glitch-2", at("jgn2"), 0.16)

# ---- 2 audience: SELALU GOSOK BAJU DEKAT RUMAH?
sd = SCENES[1][2]; r = lambda t: rel("audience", t)
files["audience"] = scene_file("audience", "", f'''
{lbl("l-gosok", "SELALU GOSOK BAJU DEKAT RUMAH?", 140, MID + 40)}
''', f'''
    label("#l-gosok", {r(T(8.26))}, {sd});
''', sd)
sfx("key-press", T(8.26), 0.42)

# ---- 3 the pad (close shots: top band over her shirt)
sd = SCENES[2][2]; r = lambda t: rel("pad", t)
rows = [("BOLEH", "CABUT", T(23.40)), ("MUDAH", "BASUH", T(24.30))]
files["pad"] = scene_file("pad", f'''
    #pt {{ left: 60px; top: {TOPC}px; width: 960px; transform: rotate(-6deg); text-align: center; }}
    #pt1 {{ font-size: 62px; white-space: nowrap; }} #pt2 {{ font-size: 74px; white-space: nowrap; }}
    #kp-ic {{ left: 494px; top: {TOPC - 20}px; width: 92px; height: 92px; }}
    #kp-t {{ top: {TOPC + 84}px; left: 40px; width: 1000px; font-size: 80px; }}
''', f'''
    <div id="pt" class="ab">
      <div><span id="pt1" class="wipe big">TENGOK JUGA</span></div>
      <div><span id="pt2" class="wipe big blu">PELAPIK DIA!</span></div>
    </div>
    <div id="kp-ic" class="ab neon">{STAR}</div>
    <div id="kp-t" class="ctr big">PELAPIK <span class="blu">KAPAS</span></div>
{checks("ck", rows, TOPC + 10, 60)}
''', f'''
    wipeIn("#pt1", {r(T(14.72))}, 0.34);
    wipeIn("#pt2", {r(T(15.54))}, 0.4);
    blurOut("#pt", {r(at("mdl1"))});
    tl.fromTo("#kp-ic", {{ scale: 0, rotation: -90, opacity: 0 }}, {{ scale: 1, rotation: 0, opacity: 1, duration: 0.45, ease: "back.out(1.8)" }}, {r(T(19.94))});
    tl.fromTo("#kp-t", {{ opacity: 0, filter: "blur(14px)", scale: 1.12 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.3, ease: "power4.out" }}, {r(T(20.0))});
    tl.to("#kp-t", {{ scale: 1.08, duration: 0.14, ease: "power2.out" }}, {r(at("mdl2", 0.35))});
    tl.to("#kp-t", {{ scale: 1, duration: 0.25, ease: "power2.out" }}, {r(at("mdl2", 0.52))});
    blurOut("#kp-ic, #kp-t", {r(at("cabut"))});
{checks_js("ck", rows, r)}
    blurOut("#ck0, #ck1", {sd});
''', sd)
sfx("whoosh-cinematic", at("kena") - 0.35, 0.34)
sfx("whoosh-short", T(14.72), 0.22)
sfx("sparkle", T(19.94), 0.3)
sfx("pop", T(23.40), 0.34)
sfx("pop", T(24.30), 0.34)

# ---- 4 heat: KAIN PENEBAT HABA (wide), TAK MUDAH HANGUS / TERBAKAR (close)
sd = SCENES[3][2]; r = lambda t: rel("heat", t)
rows = [("TAK MUDAH", "HANGUS", T(32.94)), ("TAK MUDAH", "TERBAKAR", T(33.92))]
files["heat"] = scene_file("heat", f'''
    #kt {{ left: 60px; top: {MID + 40}px; width: 960px; transform: rotate(-6deg); text-align: center; }}
    #kt1 {{ font-size: 64px; white-space: nowrap; }} #kt2 {{ font-size: 74px; white-space: nowrap; }}
''', f'''
    <div id="kt" class="ab">
      <div><span id="kt1" class="wipe big">KAIN</span></div>
      <div><span id="kt2" class="wipe big blu">PENEBAT HABA</span></div>
    </div>
{checks("hk", rows, TOPC + 10, 56)}
''', f'''
    wipeIn("#kt1", {r(T(29.40))}, 0.3);
    wipeIn("#kt2", {r(T(29.78))}, 0.4);
    blurOut("#kt", {r(at("hangus"))});
{checks_js("hk", rows, r)}
    blurOut("#hk0, #hk1", {sd});
''', sd)
sfx("whoosh-short", at("lagi") - 0.03, 0.22)
sfx("whoosh", T(29.40), 0.24)
sfx("pop", T(32.94), 0.34)
sfx("glitch-1", T(33.92), 0.14)

# ---- 5 frame: FULL BODY BESI KUKUH, BESI LARAS, LARAS SEHINGGA 90 CM (board upright: left column)
sd = SCENES[4][2]; r = lambda t: rel("frame", t)
files["frame"] = scene_file("frame", f'''
    #ft {{ left: 640px; top: 250px; width: 300px; text-align: right; }}
    #ft1 {{ font-size: 42px; white-space: nowrap; }} #ft2 {{ font-size: 60px; line-height: 1.0; }}
    #nn {{ left: 40px; top: 480px; width: 440px; text-align: left; font-size: 118px; }}
''', f'''
    <div id="ft" class="ab">
      <div><span id="ft1" class="wipe big">FULL BODY</span></div>
      <div><span id="ft2" class="wipe big blu">BESI<br/>KUKUH</span></div>
    </div>
{lbl("l-laras", "BESI LARAS DI BAWAH", 40, 480)}
{lbl("l-tinggi", "LARAS SEHINGGA", 44, 420)}
    <div id="nn" class="ab big">90<span class="blu">CM</span></div>
    {SVG_OPEN}{neon_path("nnl", "M60 640 L 400 640", 7)}</svg>
''', f'''
    wipeIn("#ft1", {r(T(36.30))}, 0.34);
    wipeIn("#ft2", {r(T(38.40))}, 0.4);
    blurOut("#ft", {r(at("laras"))});
    label("#l-laras", {r(T(41.40))}, {r(at("tinggi"))});
    label("#l-tinggi", {r(T(44.46))});
    tl.fromTo("#nn", {{ opacity: 0, scale: 1.25, filter: "blur(12px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.3, ease: "power4.out", transformOrigin: "0% 50%" }}, {r(T(45.40))});
    draw("#nnl", {r(T(45.55))}, 0.45);
    blurOut("#l-tinggi, #nn, #nnl", {sd});
''', sd)
sfx("whoosh", T(36.30), 0.22)
sfx("impact-bass-2", T(38.40), 0.26)
sfx("key-press", T(41.40), 0.42)
sfx("key-press", T(44.46), 0.42)
sfx("impact-bass-1", T(45.40), 0.3)
sfx("whoosh-short", T(45.55), 0.2)

# ---- 6 CTA: red wash, YANG KUKUH, YANG SELESA (her words), promo card with BEG KUNING in the top band
sd = SCENES[5][2]; r = lambda t: rel("cta", t)
files["cta"] = scene_file("cta", f'''
    #wash {{ left: 0; top: 0; width: {W}px; height: {H}px;
             background: linear-gradient(90deg, rgba(255,40,30,0) 0%, rgba(230,20,20,.85) 30%, rgba(255,60,40,.9) 55%, rgba(255,40,30,0) 100%);
             mix-blend-mode: screen; }}
    #ct {{ left: 60px; top: 660px; width: 960px; transform: rotate(-6deg); text-align: center; }}
    #ct1 {{ font-size: 76px; white-space: nowrap; }} #ct2 {{ font-size: 76px; white-space: nowrap; }}
    #card {{ left: 120px; top: 680px; width: 840px; height: 190px; border-radius: 32px; background: rgba(255,255,255,.96);
             box-shadow: 0 18px 50px rgba(0,0,0,.35); display: flex; align-items: center; gap: 22px; padding: 14px; }}
    #card img {{ width: 250px; height: 162px; object-fit: cover; border-radius: 22px; }}
    #card .ttl {{ font-weight: 900; font-size: 46px; color: #0b0b0b; line-height: 1; }}
    #card .sub {{ font-weight: 700; font-size: 28px; color: #4b4f58; margin-top: 8px; }}
    #card .pill {{ display: inline-flex; align-items: center; margin-top: 12px; background: #0b0b0b; color: #FFD400; font-weight: 900;
                   font-size: 28px; padding: 8px 18px; border-radius: 999px; }}
    #tag {{ left: 400px; top: 850px; background: #E8202A; color: #fff; font-weight: 900; font-size: 28px; padding: 6px 14px;
            border-radius: 12px; transform: rotate(-4deg); white-space: nowrap; }}
''', f'''
    <div id="wash" class="ab" data-layout-ignore></div>
    <div id="ct" class="ab">
      <div><span id="ct1" class="wipe big">YANG KUKUH,</span></div>
      <div><span id="ct2" class="wipe big blu">YANG SELESA</span></div>
    </div>
    <div id="card" class="ab">
      <img src="assets/product-thumb.jpg" alt="" />
      <div><div class="ttl">IRONBOARD</div><div class="sub">Pelapik kapas · laras 90 cm</div>
        <div class="pill">{BAG}BEG KUNING</div></div>
    </div>
    <div id="tag" class="ab">CHECK HARGA SENDIRI</div>
''', f'''
    tl.fromTo("#wash", {{ x: -{W} }}, {{ x: {W}, duration: 0.55, ease: "power2.inOut" }}, 0.0);
    wipeIn("#ct1", {r(T(51.40))}, 0.32);
    wipeIn("#ct2", {r(T(52.10))}, 0.38);
    blurOut("#ct", {r(at("cta"))});
    tl.fromTo("#card", {{ y: -80, opacity: 0, scale: 0.85 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.5)" }}, {r(T(54.60))});
    tl.fromTo("#tag", {{ scale: 0, rotation: -24 }}, {{ scale: 1, rotation: -4, duration: 0.3, ease: "back.out(2.2)" }}, {r(T(55.98))});
''', sd)
sfx("riser", at("cari") - 1.2, 0.2)
sfx("impact-bass-2", at("cari"), 0.34)
sfx("whoosh-short", T(51.40), 0.22)
sfx("notification", T(54.60), 0.3)
sfx("pop", T(55.98), 0.34)

# ---- captions: one word, white. Each word is placed where the frame under it is free of hands (skin)
# and bottles (dark red-brown): candidates are tried in order, scored on the actual source frame.
import subprocess
import numpy as np
SW, SH = 270, 480          # analysis frame size (1/4)

def frame_at(src_t):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{max(src_t, 0):.3f}", "-i", f"{PROJ}/assets/footage.mp4",
                          "-frames:v", "1", "-vf", f"scale={SW}:{SH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(SH, SW, 3).astype(np.float32)

def busy_mask(img):
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    c = img.max(-1) - img.min(-1)
    skin = ((r > 95) & (g > 45) & (b > 25) & (r > g) & (g > b) & ((r - g) >= 12) & ((r - g) <= 75)
            & ((g - b) >= 6) & ((g - b) <= 70) & (c < 130) & (c >= 40) & ((r - g) >= 18) & (c <= 0.45 * img.max(-1)))   # c>=40: curtains; sat cap: the orange scarf
    p = np.pad(skin.astype(np.uint8), 1)
    nb = sum(p[1 + dy:SH + 1 + dy, 1 + dx:SW + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1))
    skin = (nb >= 6).astype(np.uint8)
    for _ in range(2):   # grow: pale fingertips fall outside the rule
        p = np.pad(skin, 1)
        skin = (sum(p[1 + dy:SH + 1 + dy, 1 + dx:SW + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1)) > 0).astype(np.uint8)
    # the board's black legs / mesh, dilated 3 px
    metal = ((img.max(-1) < 85) & (c < 28)).astype(np.uint8)
    for _ in range(3):
        p = np.pad(metal, 1)
        metal = (sum(p[1 + dy:SH + 1 + dy, 1 + dx:SW + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1)) > 0).astype(np.uint8)
    return skin.astype(bool) | metal.astype(bool)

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
    "wide":  [(1000, "c"), (940, "c"), (1060, "c"), (1000, "l"), (1000, "r"), (940, "l"), (940, "r"), (880, "c"), (1060, "l"), (1060, "r")],
    "low":   [(1120, "c"), (1060, "c"), (1120, "l"), (1120, "r"), (1000, "c")],
    "close": [(560, "c"), (500, "c"), (620, "c"), (560, "l"), (560, "r")],
    "side":  [(1500, "r"), (1500, "l"), (1000, "r"), (1100, "r"), (1400, "r"), (1650, "r"), (1400, "l"), (1650, "l")],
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
    w["mask"], w["scale"], w["br"], w["tm"] = busy_mask(frame_at(src)), scale, br, tm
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
    <title>Ironboard</title>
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
      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, ease: "power2.in" }}, {q(at("kena") - 0.1)});
      tl.to("#flash", {{ opacity: 0, duration: 0.4, ease: "power2.out" }}, {q(at("kena") + 0.02)});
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
    f.write(f"# Edit decision list\n\nTotal: {TOTAL:.2f}s (source 58.84s, 1 clip)\n\n| # | Out | Source | Line |\n|---|---|---|---|\n")
    for i, (sid, os_, od, a, b) in enumerate(timeline):
        line = " ".join(w["text"] for w in placed if w["seg"] == sid)
        f.write(f"| {i+1} | {os_:.2f}–{os_+od:.2f} | {a:.2f}–{b:.2f} | {line} |\n")
    f.write("\n## B-roll (gambar sahaja, suara terus)\n\n")
    for bid, at_src, s_in, d in BROLL:
        f.write(f"- {bid}: out {T(at_src):.2f}–{T(at_src)+d:.2f}, source {s_in:.2f}–{s_in+d:.2f}\n")
print("phrases", len(phrases)); print("cover>4%:", [(w["text"], w["pos"]) for w in placed if w["pos"][2] > 0.04])
print("TOTAL", TOTAL, "words", len(placed), "sfx", len(SFX), "bgm", bool(bgm_tag))
