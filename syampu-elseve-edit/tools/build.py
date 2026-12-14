"""Generate the HyperFrames project for the Elseve shampoo UGC edit.

Source = 4 DJI clips concatenated (A 0-20.67, B 20.67-68.23, C 68.23-115.62 b-roll, D 115.62-138.06 b-roll).
Run: python3 -I build.py <project_dir> <transcript.json>
"""
import json, sys, os, re, html

PROJ, TRANSCRIPT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
FPS = 30

# ---------------------------------------------------------------- cut list (funnel order)
SEGS = [
    ("hook",  26.95, 31.80),  # Akak-akak, kalau korang ada masalah rambut gugur, rambut cepat patah kan,
    ("p1",    49.88, 52.65),  # Kalau setiap kali mandi ataupun sikat rambut,
    ("p2",    53.08, 59.35),  # penuh rambut pada sikat ... atas lantai kan, korang patut tukar tau syampu dekat rumah tu.
    ("sol",   32.05, 35.60),  # korang boleh try guna syampu L'Oreal Elseve yang ni tau.
    ("ess",   36.95, 39.46),  # Dalam ni korang, dia ada arginine essence.
    ("fok",   42.84, 49.24),  # (So) yang ni memang difokus tau untuk bantu rawat masalah rambut gugur dan rambut yang cepat patah.
    ("dua",   21.40, 26.62),  # Dua botol macam ni dengan satu harga memang tak masuk akal sangat.
    ("hrg1",   1.08,  1.84),  # Harga ni
    ("hrg2",   2.22,  6.97),  # saya rasa memang sangat berbaloi. ... bukan dapat botol kecil, yang ni dapat botol besar.
    ("saiz",   7.12,  9.58),  # Saiz dia 620ml.
    ("lama",   9.95, 11.54),  # So boleh tahan lama tau.
    ("cta",   12.00, 17.70),  # Yang mana nak grab, pergi cepat-cepat tau. Tengok dekat beg kuning, sementara masih ada stok.
]
# b-roll cutaways laid OVER the talking track (picture only; her voice keeps playing)
BROLL = [
    # id, at (source time of the talking track where it starts), src_in, dur
    ("br-pour",   32.55, 118.0, 1.9),   # "...guna syampu" -> shampoo poured into her palm
    ("br-shelf",  57.30,  84.2, 1.8),   # "patut tukar syampu" -> the two bottles, second angle
    ("br-two",    22.85,  80.2, 2.6),   # "dengan satu harga" -> two bottles
]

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
FIX = {"berbala": "berbaloi", "stop": "stok", "selantai": "lantai"}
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
    if w[0].lower().startswith("l'oreal"):
        w[0] = "L'Oréal"
    if w[0] == "atas.":
        w[0] = "atas"

# whisper word clocks run early/late by up to ~0.3 s on this file: place by overlap with the kept range
placed = []
for txt, s, e in words:
    best = None
    for seg in timeline:
        ov = min(e, seg[4]) - max(s, seg[3])
        if ov > 0 and (ov >= 0.12 or ov >= 0.5 * (e - s) or (seg[3] <= e <= seg[4] and ov >= 0.06)) and (best is None or ov > best[0]):
            best = (ov, seg)
    if best:
        sid, os_, od, a, b = best[1]
        ws = os_ + (max(s, a) - a)
        we = os_ + (min(e, b) - a)
        placed.append({"text": txt, "start": q(ws), "end": q(max(we, ws + 0.08)), "seg": sid})
# the "So" that starts the dropped false start after "essence"
placed = [w for w in placed if not (w["seg"] == "ess" and w["text"].lower() == "so")
          and not w["text"].lower().startswith("620")]   # the big 620ML graphic carries that word

# ---------------------------------------------------------------- look
FONT = "'Montserrat', sans-serif"
NEON = "#E9A882"   # rose gold, matched to the pump caps
GRADE = {"preset": "skin-soft", "intensity": 0.5,
         "adjust": {"exposure": -0.02, "contrast": 0.12, "highlights": -0.14, "shadows": 0.03,
                    "whites": -0.02, "blacks": -0.07, "temperature": 0.015, "tint": 0.0,
                    "vibrance": 0.05, "saturation": -0.05},
         "details": {"vignette": 0.2}}

# camera: (offset, scale, ease, dur); first entry = start state. Short power3.out moves = punch-ins (inner layer)
cam_moves = {
    "hook": [(0, 1.28, None, 0), (0.0, 1.0, "expo.out", 0.7), (2.45, 1.1, "power3.out", 0.22)],
    "p1":   [(0, 1.0, None, 0), (0.0, 1.06, "none", 2.7)],
    "p2":   [(0, 1.16, None, 0), (0.25, 1.24, "power3.out", 0.2)],
    "sol":  [(0, 1.32, None, 0), (0.0, 1.0, "expo.out", 0.6)],
    "ess":  [(0, 1.0, None, 0), (1.5, 1.12, "power3.out", 0.22)],
    "fok":  [(0, 1.0, None, 0), (0.0, 1.07, "none", 6.4)],
    "dua":  [(0, 1.14, None, 0), (0.0, 1.0, "power2.out", 1.4)],
    "hrg1": [(0, 1.18, None, 0)],
    "hrg2": [(0, 1.0, None, 0), (0.45, 1.1, "power3.out", 0.22)],
    "saiz": [(0, 1.0, None, 0), (0.45, 1.08, "power3.out", 0.2)],
    "lama": [(0, 1.15, None, 0), (0.0, 1.2, "none", 1.55)],
    "cta":  [(0, 1.0, None, 0), (0.0, 1.06, "none", 5.6), (1.0, 1.1, "power3.out", 0.2)],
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

scene("hook-title", 0, at("p1"))
scene("pain", at("p1"), at("sol") - at("p1"))
scene("reveal", at("sol") - 0.2, at("fok") - at("sol") + 0.2)
scene("focus", at("fok"), at("dua") - at("fok"))
scene("offer", at("dua"), at("saiz") - at("dua"))
scene("size", at("saiz"), at("cta") - at("saiz"))
scene("cta", at("cta") - 0.2, TOTAL - at("cta") + 0.2)
scene("captions", 0, TOTAL, "captions")

exec(open(os.path.join(HERE, "helpers.py")).read())

files = {}
TOP = 150   # title band: above her head (head top ~ y 280-550 across the talking shots)
LOW = 1712  # label band: over the blouse, below hands and bottles

# ---- 1 hook: angled wipe title + neon arc
sd = SCENES[0][2]
files["hook-title"] = scene_file("hook-title", f'''
    #ht {{ left: 90px; top: {TOP}px; width: 900px; transform: rotate(-6deg); text-align: center; }}
    #ht1 {{ font-size: 92px; white-space: nowrap; }} #ht2 {{ font-size: 56px; white-space: nowrap; }}
''', f'''
    <div id="ht" class="ab">
      <div><span id="ht1" class="wipe big blu">RAMBUT GUGUR?</span></div>
      <div><span id="ht2" class="wipe big">RAMBUT CEPAT PATAH?</span></div>
    </div>
    {SVG_OPEN}{neon_path("harc", "M130 410 C 380 395, 700 360, 950 300", 8)}</svg>
''', f'''
    wipeIn("#ht1", 0.1, 0.38);
    draw("#harc", 0.4, 0.5);
    wipeIn("#ht2", {T(30.30)}, 0.38);
    tl.to("#harc", {{ attr: {{ "stroke-dashoffset": -1.1 }}, duration: 0.45, ease: "power2.in" }}, {q(sd - 0.6)});
    blurOut("#ht", {sd});
''', sd)
sfx("impact-bass-1", 0.03, 0.45)
sfx("whoosh-short", 0.08, 0.28)
sfx("whoosh-short", T(30.30), 0.22)

# ---- 2 pain: comb / floor / change shampoo
sd = SCENES[1][2]; r = lambda t: rel("pain", t)
files["pain"] = scene_file("pain", f'''
    #pt {{ left: 90px; top: {TOP}px; width: 900px; transform: rotate(-6deg); text-align: center; }}
    #pt1 {{ font-size: 64px; }} #pt2 {{ font-size: 84px; }}
    #sw {{ top: {TOP + 20}px; font-size: 84px; display:flex; align-items:center; justify-content:center; gap: 18px; }}
''', f'''
{lbl("l-mandi", "SETIAP KALI MANDI / SIKAT", 150, LOW)}
    <div id="pt" class="ab">
      <div><span id="pt1" class="wipe big">PENUH RAMBUT</span></div>
      <div><span id="pt2" class="wipe big blu">PADA SIKAT</span></div>
    </div>
{lbl("l-lantai", "LANTAI PUN PENUH", 150, LOW)}
    <div id="sw" class="ctr big" style="left:60px;width:960px"><span class="neon" style="display:inline-block;width:86px;height:86px">
      <svg viewBox="0 0 100 100"><path d="M18 38 H76 L62 24 M82 62 H24 L38 76" fill="none" stroke="{NEON}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      <span>TUKAR <span class="blu">SYAMPU</span></span></div>
''', f'''
    label("#l-mandi", {r(T(50.30))}, {r(at("p2"))});
    wipeIn("#pt1", {r(at("p2", 0.05))}, 0.36);
    wipeIn("#pt2", {r(T(53.85))}, 0.38);
    blurOut("#pt", {r(T(57.35))});
    label("#l-lantai", {r(T(55.15))}, {r(T(56.62))});
    tl.fromTo("#sw", {{ opacity: 0, filter: "blur(14px)", scale: 1.12 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.3, ease: "power4.out" }}, {r(T(57.40))});
    blurOut("#sw", {sd});
''', sd)
sfx("key-press", T(50.30), 0.42)
sfx("whoosh-short", at("p2", 0.02), 0.24)
sfx("key-press", T(55.15), 0.42)
sfx("glitch-2", T(57.40), 0.18)

# ---- 3 reveal + ingredient: white flash, star + product name, ARGININE ESSENCE
sd = SCENES[2][2]; r = lambda t: rel("reveal", t)
files["reveal"] = scene_file("reveal", f'''
    #rv-ic {{ left: 490px; top: {TOP - 10}px; width: 100px; height: 100px; }}
    #rv-t {{ top: {TOP + 100}px; font-size: 84px; left: 60px; width: 960px; }}
    #es-ic {{ left: 494px; top: {TOP - 10}px; width: 92px; height: 92px; }}
    #es-t {{ top: {TOP + 92}px; left: 60px; width: 960px; font-size: 72px; }}
''', f'''
    <div id="rv-ic" class="ab neon">{STAR}</div>
    <div id="rv-t" class="ctr big">SYAMPU <span class="blu">ELSEVE</span></div>
    <div id="es-ic" class="ab neon"><svg viewBox="0 0 100 100"><path d="M50 6 C 50 6, 18 44, 18 64 a32 32 0 0 0 64 0 C 82 44, 50 6, 50 6Z" fill="none" stroke="{NEON}" stroke-width="8"/><path d="M36 66 a14 14 0 0 0 14 14" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg></div>
    <div id="es-t" class="ctr big">ARGININE <span class="blu">ESSENCE</span></div>
''', f'''
    tl.fromTo("#rv-ic", {{ scale: 0, rotation: -90, opacity: 0 }}, {{ scale: 1, rotation: 0, opacity: 1, duration: 0.5, ease: "back.out(1.8)" }}, 0.3);
    tl.fromTo("#rv-t", {{ opacity: 0, filter: "blur(14px)", scale: 1.12 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.32, ease: "power4.out" }}, 0.38);
    blurOut("#rv-ic, #rv-t", {r(at("ess"))});
    tl.fromTo("#es-ic", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: "back.out(1.8)" }}, {r(T(38.45))});
    tl.fromTo("#es-t", {{ opacity: 0, filter: "blur(14px)", scale: 1.12 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.3, ease: "power4.out" }}, {r(T(38.55))});
    blurOut("#es-ic, #es-t", {sd});
''', sd)
sfx("whoosh-cinematic", at("sol") - 0.35, 0.38)
sfx("sparkle", at("sol", 0.3), 0.3)
sfx("whoosh-short", BR["br-pour"][0] - 0.04, 0.22)
sfx("pop", T(38.45), 0.36)

# ---- 4 focus: her words "difokus untuk bantu rawat" -> two checks
sd = SCENES[3][2]; r = lambda t: rel("focus", t)
rows = [("RAMBUT", "GUGUR", T(46.40)), ("RAMBUT", "CEPAT PATAH", T(47.60))]
r_html = "\n".join(f'    <div id="fk{i}" class="ctr big" style="left:60px;width:960px;top:{TOP + 80 + i * 96}px;font-size:66px;display:flex;align-items:center;justify-content:center;gap:16px"><span class="neon" style="display:inline-block;width:70px;height:70px">{CHECK}</span><span>{a} <span class="blu">{b}</span></span></div>' for i, (a, b, _) in enumerate(rows))
r_js = "\n".join(f'    tl.fromTo("#fk{i}", {{ opacity: 0, x: -40, filter: "blur(10px)" }}, {{ opacity: 1, x: 0, filter: "blur(0px)", duration: 0.28, ease: "power4.out" }}, {r(s)});' for i, (_, _, s) in enumerate(rows))
files["focus"] = scene_file("focus", "", f'''
{lbl("l-fok", "DIFOKUS UNTUK BANTU RAWAT", 228, TOP)}
{r_html}
''', f'''
    label("#l-fok", {r(T(44.40))});
{r_js}
    blurOut("#l-fok, #fk0, #fk1", {sd});
''', sd)
sfx("key-press", T(44.40), 0.42)
sfx("pop", T(46.40), 0.34)
sfx("pop", T(47.60), 0.34)

# ---- 5 offer: 2 botol 1 harga, berbaloi, botol besar
sd = SCENES[4][2]; r = lambda t: rel("offer", t)
files["offer"] = scene_file("offer", f'''
    #ot {{ left: 90px; top: {TOP}px; width: 900px; transform: rotate(-6deg); text-align: center; }}
    #ot1 {{ font-size: 92px; }} #ot2 {{ font-size: 92px; }}
    #bt {{ left: 90px; top: {TOP}px; width: 900px; transform: rotate(-6deg); text-align: center; }}
    #bt1 {{ font-size: 70px; }} #bt2 {{ font-size: 96px; }}
''', f'''
    <div id="ot" class="ab">
      <div><span id="ot1" class="wipe big">2 BOTOL</span></div>
      <div><span id="ot2" class="wipe big blu">1 HARGA</span></div>
    </div>
{lbl("l-akal", "TAK MASUK AKAL!", 150, LOW)}
    <div id="bt" class="ab">
      <div><span id="bt1" class="wipe big">SANGAT</span></div>
      <div><span id="bt2" class="wipe big blu">BERBALOI</span></div>
    </div>
    {SVG_OPEN}{neon_path("barc", "M110 420 C 330 410, 700 380, 960 290", 8)}</svg>
{lbl("l-kecil", "BUKAN BOTOL KECIL", 150, TOP + 40)}
{lbl("l-besar", "BOTOL BESAR!", 150, TOP + 40)}
''', f'''
    wipeIn("#ot1", {r(T(21.45))}, 0.36);
    wipeIn("#ot2", {r(T(23.25))}, 0.38);
    label("#l-akal", {r(T(24.60))}, {r(at("hrg1"))});
    blurOut("#ot", {r(at("hrg1"))});
    wipeIn("#bt1", {r(T(2.75))}, 0.34);
    wipeIn("#bt2", {r(T(3.05))}, 0.4);
    draw("#barc", {r(T(3.15))}, 0.5);
    blurOut("#bt, #barc", {r(T(4.45))});
    label("#l-kecil", {r(T(4.55))}, {r(T(5.80))});
    label("#l-besar", {r(T(5.90))}, {sd});
''', sd)
sfx("whoosh-short", T(21.45), 0.24)
sfx("whoosh-short", BR["br-two"][0] - 0.04, 0.2)
sfx("pop", T(23.25), 0.34)
sfx("key-press", T(24.60), 0.42)
sfx("whoosh", T(2.75), 0.24)
sfx("sparkle", T(3.15), 0.24)
sfx("key-press", T(4.55), 0.42)
sfx("key-press", T(5.90), 0.42)

# ---- 6 size: 620ML lower-left (her hand + bottle fill the right side here), TAHAN LAMA
sd = SCENES[5][2]; r = lambda t: rel("size", t)
files["size"] = scene_file("size", f'''
    #sz {{ left: 70px; top: 1650px; width: 520px; text-align: left; font-size: 120px; }}
''', f'''
    <div id="sz" class="ab big">620<span class="blu">ML</span></div>
    {SVG_OPEN}{neon_path("szl", "M74 1790 L 520 1790", 7)}</svg>
{lbl("l-lama", "BOLEH TAHAN LAMA", 150, LOW)}
''', f'''
    tl.fromTo("#sz", {{ opacity: 0, scale: 1.25, filter: "blur(12px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.3, ease: "power4.out", transformOrigin: "0% 50%" }}, {r(T(7.70))});
    draw("#szl", {r(T(7.85))}, 0.45);
    blurOut("#sz, #szl", {r(at("lama"))});
    label("#l-lama", {r(at("lama", 0.1))}, {sd});
''', sd)
sfx("impact-bass-2", T(7.70), 0.3)
sfx("whoosh-short", T(7.85), 0.2)
sfx("key-press", at("lama", 0.1), 0.42)

# ---- 7 CTA: red wash, PERGI CEPAT-CEPAT, promo card with BEG KUNING
sd = SCENES[6][2]; r = lambda t: rel("cta", t)
files["cta"] = scene_file("cta", f'''
    #wash {{ left: 0; top: 0; width: {W}px; height: {H}px;
             background: linear-gradient(90deg, rgba(255,40,30,0) 0%, rgba(230,20,20,.85) 30%, rgba(255,60,40,.9) 55%, rgba(255,40,30,0) 100%);
             mix-blend-mode: screen; }}
    #ct {{ left: 90px; top: {TOP}px; width: 900px; transform: rotate(-6deg); text-align: center; }}
    #ct1 {{ font-size: 76px; }} #ct2 {{ font-size: 96px; }}
    #card {{ left: 150px; top: 1700px; width: 780px; height: 190px; border-radius: 32px; background: rgba(255,255,255,.96);
             box-shadow: 0 18px 50px rgba(0,0,0,.45); display: flex; align-items: center; gap: 22px; padding: 14px; }}
    #card img {{ width: 136px; height: 162px; object-fit: cover; border-radius: 22px; }}
    #card .ttl {{ font-weight: 900; font-size: 44px; color: #0b0b0b; line-height: 1; }}
    #card .sub {{ font-weight: 700; font-size: 28px; color: #4b4f58; margin-top: 8px; }}
    #card .pill {{ display: inline-flex; align-items: center; margin-top: 12px; background: #0b0b0b; color: #FFD400; font-weight: 900;
                   font-size: 28px; padding: 8px 18px; border-radius: 999px; }}
    #tag {{ left: 500px; top: 1672px; background: #E8202A; color: #fff; font-weight: 900; font-size: 28px; padding: 6px 14px;
            border-radius: 12px; transform: rotate(-4deg); white-space: nowrap; }}
''', f'''
    <div id="wash" class="ab" data-layout-ignore></div>
    <div id="ct" class="ab">
      <div><span id="ct1" class="wipe big">PERGI</span></div>
      <div><span id="ct2" class="wipe big blu">CEPAT-CEPAT!</span></div>
    </div>
    <div id="card" class="ab">
      <img src="assets/product-thumb.jpg" alt="" />
      <div><div class="ttl">SYAMPU ELSEVE</div><div class="sub">620 ml · 2 botol</div>
        <div class="pill">{BAG}BEG KUNING</div></div>
    </div>
    <div id="tag" class="ab">SEMENTARA MASIH ADA STOK</div>
''', f'''
    tl.fromTo("#wash", {{ x: -{W} }}, {{ x: {W}, duration: 0.55, ease: "power2.inOut" }}, 0.0);
    wipeIn("#ct1", {r(T(12.90))}, 0.32);
    wipeIn("#ct2", {r(T(13.25))}, 0.38);
    blurOut("#ct", {r(T(14.05))});
    tl.fromTo("#card", {{ y: 120, opacity: 0, scale: 0.85 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.5)" }}, {r(T(14.05))});
    tl.to("#card", {{ scale: 1.04, duration: 0.16, ease: "power2.out" }}, {r(T(14.62))});
    tl.to("#card", {{ scale: 1, duration: 0.3, ease: "power2.out" }}, {r(T(14.62)) + 0.16});
    tl.fromTo("#tag", {{ scale: 0, rotation: -24 }}, {{ scale: 1, rotation: -4, duration: 0.3, ease: "back.out(2.2)" }}, {r(T(15.30))});
''', sd)
sfx("riser", at("cta") - 1.4, 0.22)
sfx("impact-bass-2", at("cta"), 0.36)
sfx("whoosh-short", T(12.90), 0.22)
sfx("notification", T(14.05), 0.3)
sfx("pop", T(15.30), 0.34)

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
    skin = ((r > 95) & (g > 45) & (b > 25) & (r > g) & (g > b) & ((r - g) >= 12) & ((r - g) <= 75)
            & ((g - b) >= 6) & ((g - b) <= 70) & ((img.max(-1) - img.min(-1)) < 130))
    v = img.max(-1)
    bottle = (v < 130) & (v > 18) & (r > g * 1.5) & (g >= b * 0.85)
    m = (skin | bottle).astype(np.uint8)
    # drop speckle (scarf print, highlights): keep a pixel only if most of its 3x3 neighbourhood agrees
    p = np.pad(m, 1)
    nb = sum(p[1 + dy:SH + 1 + dy, 1 + dx:SW + 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1))
    return nb >= 6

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
CANDS = [(1580, "c"), (1620, "c"), (1660, "c"), (1500, "c"), (1580, "l"), (1580, "r"), (1620, "l"), (1620, "r"),
         (1740, "c"), (1660, "l"), (1660, "r"), (1500, "l"), (1500, "r"), (1800, "c"), (1800, "l"), (1800, "r")]
LABEL_TIMES = [(T(50.30), at("p2")), (T(55.15), T(56.62)), (T(24.60), at("hrg1")), 
               (T(7.70), at("lama")), (at("lama"), at("cta")), (T(14.05), TOTAL)]   # (start, end) when a lower-band label / card is up: keep the caption off y>=1640
def cap_box(y, side, txtw):
    w = txtw + 40
    x = {"c": (W - w) / 2, "l": 70, "r": W - 70 - w}[side]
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
            or n["start"] - w["end"] >= 0.3 or re.search(r"[.,?!]$", w["text"]) or len(cur) >= 5):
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
    for k, (y, side) in enumerate(CANDS):
        if ph[0]["low"] and y + 64 > 1690:
            continue
        x, yy, bw, bh = cap_box(y, side, txtw)
        cov = max(coverage(w, x, yy, bw) for w in ph)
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
           font-family: {FONT}; font-weight: 800; font-size: 44px; letter-spacing: .04em; color: #fff;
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
    <title>Syampu Elseve</title>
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
      <!-- FOOTAGE: jump-cut edit of assets/footage.mp4 (4 clips joined) -->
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
      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, ease: "power2.in" }}, {q(at("sol") - 0.1)});
      tl.to("#flash", {{ opacity: 0, duration: 0.4, ease: "power2.out" }}, {q(at("sol") + 0.02)});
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
    f.write(f"# Edit decision list\n\nTotal: {TOTAL:.2f}s (source 138.06s, 4 clips)\n\n| # | Out | Source | Line |\n|---|---|---|---|\n")
    for i, (sid, os_, od, a, b) in enumerate(timeline):
        line = " ".join(w["text"] for w in placed if w["seg"] == sid)
        f.write(f"| {i+1} | {os_:.2f}–{os_+od:.2f} | {a:.2f}–{b:.2f} | {line} |\n")
    f.write("\n## B-roll (gambar sahaja, suara terus)\n\n")
    for bid, at_src, s_in, d in BROLL:
        f.write(f"- {bid}: out {T(at_src):.2f}–{T(at_src)+d:.2f}, source {s_in:.2f}–{s_in+d:.2f}\n")
print("phrases", len(phrases)); print("cover>4%:", [(w["text"], w["pos"]) for w in placed if w["pos"][2] > 0.04])
print("TOTAL", TOTAL, "words", len(placed), "sfx", len(SFX), "bgm", bool(bgm_tag))
