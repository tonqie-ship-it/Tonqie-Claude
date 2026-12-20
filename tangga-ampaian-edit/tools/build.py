"""Generate the HyperFrames project for the 2-in-1 folding ladder + drying rack (tangga ampaian) edit.

Faceless demo: one silent 4K clip (assets/main.mp4, 1080x1920 proxy) cut to an ElevenLabs voiceover
(assets/vo.wav, loudness-normalised). Caption word times are output times (= VO times).
Run: python3 -I tools/build.py <project_dir> <vo_words.json>
"""
import json, sys, os, re, html

PROJ, WORDS = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
FPS = 30

def q(t):
    return round(round(t * FPS) / FPS, 4)

# ---------------------------------------------------------------- shots (picture only), laid to the VO
# (id, media in, duration, section)   all from assets/main.mp4
SHOTS = [
    ("h1",    0.0,  2.60, "hook"),   # Korang, jangan beli lagi tangga dekat rumah tu   (holds the folded ladder)
    ("h2",   34.6,  1.80, "hook"),   # sebelum korang tengok yang ni tau.                (rack, full view)
    ("two",  17.9,  2.50, "hook"),   # Sebab yang ni, dia dua dalam satu.                (man + rods spread)
    ("open",  2.4,  2.60, "open"),   # Bila buka, dia jadi tangga lipat macam biasa.
    ("naik",  5.1,  3.05, "open"),   # Saya naik berdiri atas ni pun rasa stabil je.
    ("rod",  11.0,  6.33, "rod"),    # Yang bestnya korang ... batang ampaian. Tarik je keluar, terus jadi ampaian baju.
    ("step", 21.2,  4.67, "step"),   # Anak tangga dia lebar, permukaan pun bergaris. Pijak pun rasa selesa.
    ("ra",   26.0,  3.75, "rack"),   # So, bila tak guna tangga, boleh terus jadikan tempat sidai baju,
    ("rb",   30.0,  4.60, "rack"),   # tuala, ataupun baju kerja ... Tak payah beli ampaian lain dah.
    ("lima", 37.2,  2.15, "tall"),   # Tangga ni ada lima anak tangga.
    ("tg",    8.2,  2.20, "tall"),   # Cukup tinggi kalau nak tukar mentol,
    ("alm",  39.35, 2.80, "tall"),   # lap kipas siling, ataupun ambil barang atas almari.
    ("dual", 46.0,  2.00, "dual"),   # Satu barang, dua kegunaan kan?
    ("tolak", 49.0, 3.10, "store"),  # Nak simpan pun senang. Tolak masuk batang ampaian,
    ("lipat", 57.8, 1.70, "store"),  # lepas tu lipat je tangga dia.
    ("nip",  59.6,  4.50, "thin"),   # Bila dah lipat, dia nipis. Boleh selit tepi dinding. Tak makan ruang langsung.
    ("c1",   52.2,  4.40, "cta"),    # Kalau korang tengah cari ... saya dah letak dalam beg kuning.
    ("c2",   64.2,  2.95, "cta"),    # Cek sendiri tengok dapat harga berapa.
]
timeline, t = [], 0.0
for sid, a, d, sec in SHOTS:
    timeline.append((sid, q(t), q(d), "main", a, sec))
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
FIX = {"Cek": "Check"}
placed = []
for d in json.load(open(WORDS)):
    t_ = d["w"].strip()
    placed.append({"text": FIX.get(t_, t_), "start": d["s"], "end": d["e"]})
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
NEON = "#FFC83D"   # warm amber: sits on the beige curtains, matches beg kuning
GRADE = {"preset": "skin-soft", "intensity": 0.25,
         "adjust": {"exposure": 0.0, "contrast": 0.16, "highlights": -0.14, "shadows": 0.08,
                    "whites": 0.0, "blacks": -0.08, "temperature": 0.02, "tint": 0.0,
                    "vibrance": 0.08, "saturation": 0.0},
         "details": {"vignette": 0.16}}

# camera: (offset, scale, ease, dur); first = start state. Short power3.out = punch-in (inner layer)
cam_moves = {
    "h1":    [(0, 1.25, None, 0), (0.0, 1.0, "expo.out", 0.7), (wt("tangga") - at("h1"), 1.1, "power3.out", 0.2)],
    "h2":    [(0, 1.0, None, 0), (0.0, 1.06, "none", 1.8)],
    "two":   [(0, 1.08, None, 0), (0.0, 1.0, "none", 2.5), (wt("dua") - at("two"), 1.1, "power3.out", 0.22)],
    "open":  [(0, 1.0, None, 0), (0.0, 1.05, "none", 2.6)],
    "naik":  [(0, 1.06, None, 0), (0.0, 1.0, "none", 3.05), (wt("stabil") - at("naik"), 1.1, "power3.out", 0.22)],
    "rod":   [(0, 1.0, None, 0), (0.0, 1.06, "none", 6.33), (wt("tarik") - at("rod"), 1.1, "power3.out", 0.22)],
    "step":  [(0, 1.0, None, 0), (0.0, 1.06, "none", 4.67)],
    "ra":    [(0, 1.06, None, 0), (0.0, 1.0, "none", 3.75)],
    "rb":    [(0, 1.0, None, 0), (0.0, 1.06, "none", 4.6), (wt("payah") - at("rb"), 1.1, "power3.out", 0.22)],
    "lima":  [(0, 1.0, None, 0), (0.0, 1.05, "none", 2.15), (wt("lima") - at("lima"), 1.1, "power3.out", 0.22)],
    "tg":    [(0, 1.06, None, 0), (0.0, 1.0, "none", 2.2)],
    "alm":   [(0, 1.0, None, 0), (0.0, 1.05, "none", 2.8)],
    "dual":  [(0, 1.0, None, 0), (0.0, 1.06, "none", 2.0), (wt("dua", 39) - at("dual"), 1.1, "power3.out", 0.22)],
    "tolak": [(0, 1.0, None, 0), (0.0, 1.05, "none", 3.1)],
    "lipat": [(0, 1.06, None, 0), (0.0, 1.0, "none", 1.7)],
    "nip":   [(0, 1.0, None, 0), (0.0, 1.06, "none", 4.5), (wt("nipis") - at("nip"), 1.1, "power3.out", 0.22)],
    "c1":    [(0, 1.0, None, 0), (0.0, 1.06, "none", 4.4)],
    "c2":    [(0, 1.06, None, 0), (0.0, 1.0, "none", 2.95)],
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

SECS = ("hook", "open", "rod", "step", "rack", "tall", "dual", "store", "thin", "cta")
for sec in SECS:
    s0, e0 = SECTION[sec]
    scene(sec, s0, e0 - s0)
scene("captions", 0, TOTAL, "captions")

exec(open(os.path.join(HERE, "helpers.py")).read())
# amber accent in place of the towel mint
BASE_CSS = BASE_CSS.replace("#7CF5DA", "#FFD24A").replace("#053B33", "#3A2400") \
    .replace("rgba(79,227,193,.55)", "rgba(255,200,61,.55)").replace("rgba(0,150,120,.4)", "rgba(200,120,0,.4)") \
    .replace("#0A9C7E", "#B86E00")

files = {}

def rows_html(prefix, rows, top, size, icon, left=100, width=880):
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
    css = (f'    #{id_} {{ left: 90px; top: {top}px; width: 900px; transform: rotate({rot}deg); text-align: center; }}\n'
           f'    #{id_}1 {{ font-size: {s1}px; white-space: nowrap; }} #{id_}2 {{ font-size: {s2}px; white-space: nowrap; }}\n')
    body = (f'    <div id="{id_}" class="ab">\n      <div><span id="{id_}1" class="wipe big">{l1}</span></div>\n'
            f'      <div><span id="{id_}2" class="wipe big blu">{l2}</span></div>\n    </div>')
    return css, body


def pop(sel, t):
    return (f'    tl.to("{sel}", {{ scale: 1.08, duration: 0.14, ease: "power2.out" }}, {q(t)});\n'
            f'    tl.to("{sel}", {{ scale: 1, duration: 0.25, ease: "power2.out" }}, {q(t + 0.16)});')


def sec_r(sec):
    s0, e0 = SECTION[sec]
    return s0, q(e0 - s0), (lambda t: q(t - s0))

# titles sit on the curtains above the man / ladder; captions on the floor below it
TY = {"hook": 290, "open": 300, "rod": 300, "step": 300, "rack": 300, "tall": 290, "dual": 300,
      "store": 300, "thin": 300, "cta": 1020}
CAPY = {"hook": 1400, "open": 1420, "rod": 1420, "step": 1420, "rack": 1420, "tall": 1420, "dual": 1420,
        "store": 1420, "thin": 1420, "cta": 1300}

# ---- 1 hook: JANGAN BELI TANGGA / SEBELUM TENGOK NI -> 2 IN 1 badge
sec = "hook"; s0, sd, r = sec_r(sec); ty = TY[sec]
css, body = title2("ht", "JANGAN BELI TANGGA", "SEBELUM TENGOK NI!", ty, 70, 84)
files[sec] = scene_file(sec, css, f'''
{body}
{badge("b21", "2 IN 1", "AMPAIAN", 820, ty + 120, r=135)}
{lbl("l-tg", "TANGGA + AMPAIAN BAJU", 410, ty + 290, "font-size:40px")}
''', f'''
    wipeIn("#ht1", {r(wt("jangan"))}, 0.34);
    wipeIn("#ht2", {r(wt("sebelum"))}, 0.4);
{pop("#ht2", r(wt("tau")))}
    blurOut("#ht", {r(wt("sebab"))});
{badge_js("b21", r(wt("dua")))}
    label("#l-tg", {r(wt("dua"))});
    blurOut("#b21, #l-tg", {sd});
''', sd)
sfx("impact-bass-1", 0.02, 0.42)
sfx("whoosh-short", wt("jangan"), 0.24)
sfx("whoosh", wt("sebelum"), 0.26)
sfx("glitch-1", SHOT["h2"][1], 0.12)
sfx("riser", wt("sebab") - 0.2, 0.14)
sfx("impact-bass-2", wt("dua"), 0.34)
sfx("sparkle", wt("dua") + 0.1, 0.24)

# ---- 2 open: TANGGA LIPAT -> STABIL
sec = "open"; s0, sd, r = sec_r(sec); ty = TY[sec]
rows = [("NAIK PUN", "RASA STABIL", wt("naik", s0))]
files[sec] = scene_file(sec, "", f'''
{lbl("l-lipat", "BUKA → TANGGA LIPAT BIASA", 100, ty, "font-size:44px")}
{rows_html("st", rows, ty, 62, CHECK)}
''', f'''
    label("#l-lipat", {r(wt("bila", s0))}, {r(wt("saya", s0))});
{rows_js("st", rows, r)}
{pop("#st0", r(wt("stabil")))}
    blurOut("#st0", {sd});
''', sd)
sfx("whoosh-cinematic", s0 - 0.2, 0.24)
sfx("key-press", wt("bila", s0), 0.4)
sfx("pop", wt("naik", s0), 0.34)

# ---- 3 rod: BATANG AMPAIAN (+ arrows) -> TARIK JE KELUAR
sec = "rod"; s0, sd, r = sec_r(sec); ty = TY[sec]
css, body = title2("rt", "TARIK JE KELUAR", "JADI AMPAIAN", ty + 70, 70, 96, rot=-4)
files[sec] = scene_file(sec, css, f'''
{lbl("l-batang", "ADA BATANG AMPAIAN DEKAT ATAS", 100, ty, "font-size:40px")}
{body}
''', f'''
    label("#l-batang", {r(wt("dekat", s0))}, {r(wt("tarik"))});
    wipeIn("#rt1", {r(wt("tarik"))}, 0.34);
    wipeIn("#rt2", {r(wt("ampaian", wt("jadi", wt("tarik"))))}, 0.4);
{pop("#rt2", r(wt("baju", wt("tarik"))))}
    blurOut("#rt", {sd});
''', sd)
sfx("whoosh-short", s0, 0.2)
sfx("key-press", wt("dekat", s0), 0.4)
sfx("whoosh", wt("tarik"), 0.26)
sfx("sparkle", wt("ampaian", wt("jadi", wt("tarik"))), 0.24)

# ---- 4 step: checks
sec = "step"; s0, sd, r = sec_r(sec); ty = TY[sec]
rows = [("ANAK TANGGA", "LEBAR", wt("anak", s0)), ("PERMUKAAN", "BERGARIS", wt("permukaan")),
        ("PIJAK PUN", "SELESA", wt("pijak"))]
files[sec] = scene_file(sec, "", f'''
{rows_html("sp", rows, ty, 54, CHECK)}
''', f'''
{rows_js("sp", rows, r)}
    blurOut("#sp0, #sp1, #sp2", {sd});
''', sd)
sfx("whoosh-cinematic", s0 - 0.25, 0.22)
for k in ("anak", "permukaan", "pijak"):
    sfx("pop", wt(k, s0), 0.32)

# ---- 5 rack: SIDAI BAJU · TUALA · BAJU KERJA -> TAK PAYAH BELI AMPAIAN LAIN
sec = "rack"; s0, sd, r = sec_r(sec); ty = TY[sec]
css, body = title2("kt", "TAK PAYAH BELI", "AMPAIAN LAIN", ty + 40, 70, 96)
files[sec] = scene_file(sec, css, f'''
{lbl("l-sidai", "TEMPAT SIDAI:", 100, ty, "font-size:40px")}
{rows_html("kr", [("", "BAJU", 0), ("", "TUALA", 0), ("", "BAJU KERJA", 0)], ty + 80, 54, CHECK)}
{body}
''', f'''
    label("#l-sidai", {r(wt("tempat"))}, {r(wt("tak", wt("gosok")))});
{rows_js("kr", [(0, 0, wt("baju", wt("sidai"))), (0, 0, wt("tuala")), (0, 0, wt("kerja"))], r)}
    blurOut("#kr0, #kr1, #kr2", {r(wt("tak", wt("gosok")))});
    wipeIn("#kt1", {r(wt("tak", wt("gosok")))}, 0.34);
    wipeIn("#kt2", {r(wt("ampaian", wt("gosok")))}, 0.4);
{pop("#kt2", r(wt("dah", wt("ampaian", wt("gosok")))))}
    blurOut("#kt", {sd});
''', sd)
sfx("whoosh-short", s0, 0.2)
sfx("key-press", wt("tempat"), 0.4)
for k in (wt("baju", wt("sidai")), wt("tuala"), wt("kerja")):
    sfx("pop", k, 0.3)
sfx("whoosh", wt("tak", wt("gosok")), 0.24)

# ---- 6 tall: 5 ANAK TANGGA badge -> uses
sec = "tall"; s0, sd, r = sec_r(sec); ty = TY[sec]
rows = [("TUKAR", "MENTOL", wt("tukar")), ("LAP", "KIPAS SILING", wt("lap")),
        ("AMBIL BARANG", "ATAS ALMARI", wt("ataupun", wt("siling")))]
files[sec] = scene_file(sec, "", f'''
{badge("b5", "5 ANAK", "TANGGA", 540, ty + 160, r=150)}
{lbl("l-tinggi", "CUKUP TINGGI UNTUK:", 100, ty, "font-size:42px")}
{rows_html("tr", rows, ty + 80, 54, CHECK)}
''', f'''
{badge_js("b5", r(wt("lima")), r(wt("cukup")))}
    label("#l-tinggi", {r(wt("cukup"))});
{rows_js("tr", rows, r)}
    blurOut("#l-tinggi, #tr0, #tr1, #tr2", {sd});
''', sd)
sfx("whoosh-short", s0, 0.2)
sfx("impact-bass-1", wt("lima") - 0.05, 0.3)
sfx("key-press", wt("cukup"), 0.4)
for k in ("tukar", "lap", "ambil"):
    sfx("pop", wt(k) if k != "ambil" else wt("ataupun", wt("siling")), 0.3)

# ---- 7 dual: SATU BARANG / DUA KEGUNAAN
sec = "dual"; s0, sd, r = sec_r(sec); ty = TY[sec]
css, body = title2("dt", "SATU BARANG", "DUA KEGUNAAN", ty, 78, 100)
files[sec] = scene_file(sec, css, body, f'''
    wipeIn("#dt1", {r(wt("satu", s0))}, 0.34);
    wipeIn("#dt2", {r(wt("dua", s0))}, 0.4);
{pop("#dt2", r(wt("kegunaan")))}
    blurOut("#dt", {sd});
''', sd)
sfx("glitch-2", s0, 0.12)
sfx("whoosh", wt("satu", s0), 0.24)
sfx("sparkle", wt("kegunaan"), 0.24)

# ---- 8 store: step labels
sec = "store"; s0, sd, r = sec_r(sec); ty = TY[sec]
files[sec] = scene_file(sec, "", f'''
{lbl("l-sen", "NAK SIMPAN PUN SENANG", 100, ty, "font-size:44px")}
{lbl("l-s1", "1 · TOLAK MASUK AMPAIAN", 100, ty + 80, "font-size:44px")}
{lbl("l-s2", "2 · LIPAT TANGGA", 100, ty + 80, "font-size:44px")}
''', f'''
    label("#l-sen", {r(wt("nak", s0))});
    label("#l-s1", {r(wt("tolak"))}, {r(wt("lepas", wt("tolak")))});
    label("#l-s2", {r(wt("lepas", wt("tolak")))});
    blurOut("#l-sen, #l-s2", {sd});
''', sd)
sfx("whoosh-short", s0, 0.2)
sfx("key-press", wt("nak", s0), 0.4)
sfx("key-press", wt("tolak"), 0.4)
sfx("key-press", wt("lepas", wt("tolak")), 0.4)

# ---- 9 thin: NIPIS / TAK MAKAN RUANG
sec = "thin"; s0, sd, r = sec_r(sec); ty = TY[sec]
css, body = title2("nt", "NIPIS, SELIT TEPI DINDING", "TAK MAKAN RUANG", ty + 30, 58, 92)
files[sec] = scene_file(sec, css, f'''
{body}
''', f'''
    wipeIn("#nt1", {r(wt("nipis"))}, 0.34);
    wipeIn("#nt2", {r(wt("tak", wt("dinding")))}, 0.4);
{pop("#nt2", r(wt("langsung")))}
    blurOut("#nt", {sd});
''', sd)
sfx("whoosh-cinematic", s0 - 0.2, 0.22)
sfx("whoosh", wt("nipis"), 0.24)
sfx("pop", wt("tak", wt("dinding")), 0.32)

# ---- 10 CTA: card with BEG KUNING + CHECK HARGA
sec = "cta"; s0, sd, r = sec_r(sec); ty = TY[sec]
files[sec] = scene_file(sec, f'''
    #wash {{ left: 0; top: 0; width: {W}px; height: {H}px;
             background: linear-gradient(90deg, rgba(255,200,61,0) 0%, rgba(255,200,61,.7) 30%, rgba(255,226,140,.85) 55%, rgba(255,200,61,0) 100%);
             mix-blend-mode: screen; }}
    #card {{ left: 120px; top: {ty}px; width: 840px; height: 190px; border-radius: 32px; background: rgba(255,255,255,.96);
             box-shadow: 0 18px 50px rgba(0,0,0,.35); display: flex; align-items: center; gap: 22px; padding: 14px; }}
    #card img {{ width: 250px; height: 162px; object-fit: cover; border-radius: 22px; }}
    #card .ttl {{ font-weight: 900; font-size: 44px; color: #0b0b0b; line-height: 1; }}
    #card .sub {{ font-weight: 700; font-size: 28px; color: #4b4f58; margin-top: 8px; }}
    #card .pill {{ display: inline-flex; align-items: center; margin-top: 12px; background: #0b0b0b; color: #FFD400; font-weight: 900;
                   font-size: 28px; padding: 8px 18px; border-radius: 999px; }}
    #tag {{ left: 430px; top: {ty + 170}px; background: #E8202A; color: #fff; font-weight: 900; font-size: 32px; padding: 6px 16px;
            border-radius: 12px; transform: rotate(-4deg); white-space: nowrap; }}
''', f'''
    <div id="wash" class="ab" data-layout-ignore></div>
    <div id="card" class="ab">
      <img src="assets/product-thumb.jpg" alt="" />
      <div><div class="ttl">TANGGA 2 IN 1</div><div class="sub">Tangga lipat + ampaian baju</div>
        <div class="pill">{BAG}BEG KUNING</div></div>
    </div>
    <div id="tag" class="ab">CHECK HARGA</div>
''', f'''
    tl.fromTo("#wash", {{ x: -{W} }}, {{ x: {W}, duration: 0.55, ease: "power2.inOut" }}, {r(wt("saya", s0) - 0.2)});
    tl.fromTo("#card", {{ y: 80, opacity: 0, scale: 0.85 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.5)" }}, {r(wt("saya", s0))});
{pop("#card .pill", r(wt("kuning")))}
    tl.fromTo("#tag", {{ scale: 0, rotation: -24 }}, {{ scale: 1, rotation: -4, duration: 0.3, ease: "back.out(2.2)" }}, {r(wt("check"))});
{pop("#tag", r(wt("harga", wt("check"))))}
''', sd)
sfx("riser", wt("saya", SECTION["cta"][0]) - 0.8, 0.16)
sfx("impact-bass-2", wt("saya", SECTION["cta"][0]) - 0.2, 0.32)
sfx("notification", wt("saya", SECTION["cta"][0]), 0.28)
sfx("pop", wt("check"), 0.34)

# ---- captions: up to 3 words a phrase, fixed band per section (floor below the ladder)
for i, w in enumerate(placed):
    s0 = w["start"]
    nxt = placed[i + 1]["start"] if i + 1 < len(placed) else TOTAL
    e0 = q(min(nxt - 0.034, max(w["end"] + 0.25, s0 + 0.2), TOTAL))
    w["e0"] = q(s0 + 0.08) if e0 - s0 < 0.08 else e0
    w["txt"] = html.escape(w["text"].upper().strip(".,?!"))

cap_html, cap_js = [], []
for i, w in enumerate(placed):
    y = CAPY[w["sec"]]
    cap_html.append(f'    <div class="cw" id="cw{i}" style="left:60px;width:960px;top:{y}px">{w["txt"]}</div>')
    cap_js.append(f'    tl.fromTo("#cw{i}", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.05, ease: "power2.out" }}, {max(q(w["start"] - 0.02), 0)});')
    cap_js.append(f'    tl.set("#cw{i}", {{ opacity: 0, visibility: "hidden" }}, {w["e0"]});')

files["captions"] = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cw {{ position: absolute; text-align: center; opacity: 0;
           font-family: {FONT}; font-weight: 800; font-size: 56px; letter-spacing: .04em; color: #fff; -webkit-text-stroke: 4px rgba(0,0,0,.7); paint-order: stroke fill;
           text-shadow: 0 2px 6px rgba(0,0,0,.8), 0 0 18px rgba(0,0,0,.45); }}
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

VO_DUR = 57.62
INDEX = f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Tangga Ampaian 2 in 1</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      .cam, .pz {{ position: absolute; inset: 0; transform-origin: 50% 40%; }}
      .cam video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #flash {{ position: absolute; inset: 0; background: #ffffff; opacity: 0; z-index: 40; pointer-events: none; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}"
      data-width="{W}" data-height="{H}">
      <!-- FOOTAGE: one silent clip cut to the voiceover -->
{chr(10).join(vids)}
      <div id="flash"></div>
      <!-- OVERLAYS (graphics) + CAPTIONS -->
{chr(10).join(hosts)}
      <!-- VOICEOVER (ElevenLabs, -16 LUFS) -->
      <audio id="vo" class="clip" src="assets/vo.wav" data-start="0" data-duration="{min(VO_DUR, TOTAL)}" data-volume="1" data-track-index="7"></audio>
      <!-- MUSIC -->
{bgm_tag}
      <!-- SFX -->
{chr(10).join(audio_tags)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cams_js)}
      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 0.9, duration: 0.1, ease: "power2.in" }}, {q(SHOT["two"][1] - 0.1)});
      tl.to("#flash", {{ opacity: 0, duration: 0.4, ease: "power2.out" }}, {q(SHOT["two"][1] + 0.02)});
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
    f.write(f"# Edit decision list\n\nTotal: {TOTAL:.2f}s. Voiceover assets/vo.wav (ElevenLabs), picture from one silent clip (assets/main.mp4).\n\n"
            "| # | Out | In (main) | Section | Line |\n|---|---|---|---|---|\n")
    for i, (sid, os_, od, clip, a, sec) in enumerate(timeline):
        line = " ".join(w["text"] for w in placed if w["seg"] == sid)
        f.write(f"| {i+1} | {os_:.2f}–{os_+od:.2f} | {a:.2f}–{a+od:.2f} | {sec} | {line} |\n")
print("TOTAL", TOTAL, "words", len(placed), "sfx", len(SFX), "bgm", bool(bgm_tag))
