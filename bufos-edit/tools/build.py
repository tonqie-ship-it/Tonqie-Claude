"""Generate the HyperFrames project for the Bufos 135 (glufosinate ammonium 13.5%) weed-killer edit.

Source = 7 DJI 4K portrait clips (A-G, 230 s) proxied + joined into assets/footage.mp4 (1080x1920 30 fps):
  A 0-16.57 weeds everywhere | B 16.57-27.30 Bufos 135 can + sprayer | C 27.30-54.60 measure into jug
  D 54.60-66.60 pour into the knapsack sprayer | E 66.60-136.34, F 136.34-154.64, G 154.64-229.91 spraying
Story = the owner's VO (ElevenLabs "Tonqie", assets/vo/vo.wav, one take, placed at 0): the edit is cut to it.
Every on-screen claim is a line of the VO.

Run: python3 -I tools/build.py .
"""
import json, os, sys, re, html

PROJ = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30

def q(t):
    return round(round(t * FPS) / FPS, 4)

# ---------------------------------------------------------------- VO words (whisper large-v3), first word after a pause moved to the pause end
SIL = [(4.93, 5.41), (7.84, 8.34), (11.41, 11.68), (16.73, 17.12), (25.38, 25.86), (29.42, 29.82), (33.42, 33.69),
       (35.38, 35.89), (36.87, 37.05), (39.03, 39.40), (44.55, 44.98), (46.87, 47.10), (48.56, 48.77), (49.61, 49.82)]
FIX = {"sembuh": "sembur", "sembuh,": "sembur,"}
words = []
for seg in json.load(open(f"{PROJ}/vo_transcript.json")):
    for w in seg["words"]:
        t = w["w"].strip()
        if words and re.fullmatch(r"\.\d+%?\.?", t):          # "13" ".5%." -> "13.5%."
            words[-1]["t"] += t; words[-1]["e"] = w["e"]; continue
        words.append({"t": FIX.get(t, t), "s": w["s"], "e": w["e"]})
for a, b in SIL:
    for w in words:
        if w["s"] >= a - 0.6 and w["s"] < b and w["e"] > b:
            w["s"] = b
            break
for i, w in enumerate(words):
    w["s"] = q(w["s"]); w["e"] = q(max(w["e"], w["s"] + 0.1))
def wt(txt, after=0.0):
    """start time of the first word matching txt at/after `after`"""
    for w in words:
        if w["s"] >= after - 1e-6 and w["t"].lower().strip(".,?!") == txt.lower().strip(".,?!"):
            return w["s"]
    raise KeyError(txt)

VO_LEN = 50.756
TOTAL = q(VO_LEN + 0.85)

# ---------------------------------------------------------------- cut list: (id, out_start, src_start)   durations run to the next cut
CUTS = [
    ("c01",  0.00,   0.30),   # A wall of weeds            "Rumpai jenis ni"
    ("c02",  1.10,   6.20),   # A weeds up the slope        "kalau dibiarkan"
    ("c03",  2.20,  12.30),   # A dense bush                "makin lama makin penuh"
    ("c04",  3.30,  14.00),   # A bush close                "kawasan rumah dan kebun"
    ("c05",  5.40,  74.00),   # E dense weeds + grass       "Nak bersihkan pun makan masa dan tenaga"
    ("c06",  8.30,  16.70),   # B Bufos 135 hero            "Jadi aku nak sembur pakai Bufos 135"
    ("c07", 10.30,  19.00),   # B label close
    ("c08", 11.60,  37.00),   # C pouring blue into the jug "racun rumpai dengan bahan aktif glufosinate"
    ("c09", 14.60,  46.00),   # C jug with the measure      "ammonium 13.5%"
    ("c10", 17.10,  56.50),   # D pour into the sprayer     "Ia digunakan untuk mengawal pelbagai jenis rumpai"
    ("c11", 20.30, 100.00),   # E spray grass               "rumput kerbau"
    ("c12", 21.30, 138.50),   # F spray                     "rumput sambau"
    ("c13", 22.30, 142.00),   # F spray                     "rumput parit"
    ("c14", 23.30, 112.00),   # E spray broadleaf           "dan beberapa jenis rumpai berdaun lebar"
    ("c15", 25.80, 189.00),   # G spray around small trees  "Sesuai untuk kawasan yang ada tanaman seperti rumah aku ni"
    ("c16", 29.40,  84.00),   # E spray bushes              "kebun sawit, durian ataupun tanaman buah"
    ("c17", 33.50,  24.30),   # B can + sprayer             "Tertakluk pada arahan label produk"
    ("c18", 35.60, 216.00),   # G spray bush                "Aku dah sembur ni"
    ("c19", 37.00, 128.00),   # E spray                     "Nanti seminggu aku update kesan dia"
    ("c20", 39.20, 106.00),   # E bush by the wall          "Kalau korang ada masalah rumpai ..."
    ("c21", 42.10, 200.00),   # G spray, trigger hand       "boleh tengok Bufos 135 ni"
    ("c22", 44.60,  22.50),   # B sprayer + can             "Pilih ikut kegunaan kawasan korang"
    ("c23", 46.90,  16.60),   # B hero + CTA card           "Aku dah sediakan link di bawah ..."
]
timeline = []
for i, (sid, st, ms) in enumerate(CUTS):
    en = CUTS[i + 1][1] if i + 1 < len(CUTS) else TOTAL
    timeline.append((sid, q(st), q(en - st), ms))
SEG = {s[0]: s for s in timeline}
def at(sid, off=0.0):
    return q(SEG[sid][1] + off)

# ---------------------------------------------------------------- look
FONT = "'Montserrat', sans-serif"
NEON = "#FFD400"   # label yellow
BLUE = "#1E7BEA"   # can blue
GRADE = {"preset": "skin-soft", "intensity": 0.25,
         "adjust": {"exposure": 0.02, "contrast": 0.14, "highlights": -0.18, "shadows": 0.08,
                    "whites": 0.0, "blacks": -0.06, "temperature": 0.01, "tint": 0.0,
                    "vibrance": 0.16, "saturation": 0.02},
         "details": {"vignette": 0.18}}

# camera per shot: base scale, end scale, ease; plus optional punch (offset) on the inner layer
CAM = {
    "c01": (1.35, 1.1, "expo.out"), "c02": (1.2, 1.05, "expo.out"), "c03": (1.25, 1.08, "expo.out"), "c04": (1.0, 1.12, "none"),
    "c05": (1.0, 1.1, "none"), "c06": (1.25, 1.0, "expo.out"), "c07": (1.15, 1.3, "none"), "c08": (1.0, 1.12, "none"),
    "c09": (1.1, 1.0, "power2.out"), "c10": (1.0, 1.1, "none"), "c11": (1.12, 1.0, "none"), "c12": (1.0, 1.12, "none"),
    "c13": (1.12, 1.0, "none"), "c14": (1.0, 1.1, "none"), "c15": (1.0, 1.12, "none"), "c16": (1.1, 1.0, "none"),
    "c17": (1.0, 1.1, "none"), "c18": (1.12, 1.0, "none"), "c19": (1.0, 1.1, "none"), "c20": (1.0, 1.1, "none"),
    "c21": (1.1, 1.0, "none"), "c22": (1.0, 1.08, "none"), "c23": (1.0, 1.08, "none"),
}
PUNCH = {"c06": wt("Bufos") - at("c06"), "c09": wt("13.5%.") - at("c09"), "c21": wt("Bufos", 42) - at("c21")}
ORIGIN = {"c06": "50% 45%", "c07": "50% 40%", "c09": "50% 55%", "c23": "50% 45%", "c17": "60% 60%"}

vids, js = [], []
for i, (sid, os_, od, ms) in enumerate(timeline):
    o = ORIGIN.get(sid, "50% 50%")
    vids.append(f'''      <div id="cam-{sid}" class="cam" style="z-index:{i + 1};transform-origin:{o}"><div id="pz-{sid}" class="pz" style="transform-origin:{o}">
        <video id="v-{sid}" class="clip src" src="assets/footage.mp4" playsinline data-has-audio="true" data-volume="0.22"
          data-fade-in="0.04" data-fade-out="0.06" data-start="{os_}" data-duration="{od}" data-media-start="{ms}" data-track-index="0"
          data-color-grading='{json.dumps(GRADE)}'></video>
      </div></div>''')
    s0, s1, ease = CAM[sid]
    js.append(f'      tl.fromTo("#cam-{sid}", {{ scale: {s0} }}, {{ scale: {s1}, duration: {min(od, 0.7) if ease == "expo.out" else od}, ease: "{ease}", immediateRender: false }}, {os_});')
    if sid in PUNCH:
        js.append(f'      tl.fromTo("#pz-{sid}", {{ scale: 1 }}, {{ scale: 1.12, duration: 0.18, ease: "power3.out", immediateRender: false }}, {q(os_ + PUNCH[sid])});')

def shake(sel, t, d=0.35, amp=14):
    pts = [(amp, -amp * 0.6), (-amp * 0.8, amp * 0.5), (amp * 0.5, amp * 0.7), (-amp * 0.4, -amp * 0.4), (amp * 0.2, amp * 0.1), (0, 0)]
    kf = ", ".join(f'{{ x: {round(x)}, y: {round(y)} }}' for x, y in pts)
    js.append(f'      tl.to("{sel}", {{ keyframes: [{kf}], duration: {d}, ease: "none" }}, {q(t)});')

def whip(sid_out, sid_in):
    t = at(sid_in)
    js.append(f'      tl.to("#pz-{sid_out}", {{ x: -260, scale: 1.3, filter: "blur(18px)", duration: 0.12, ease: "power2.in" }}, {q(t - 0.12)});')
    js.append(f'      tl.fromTo("#pz-{sid_in}", {{ x: 240, scale: 1.5, filter: "blur(22px)" }}, {{ x: 0, scale: 1, filter: "blur(0px)", duration: 0.22, ease: "power3.out", immediateRender: false }}, {t});')

def flash(t, peak=0.85, d=0.35):
    js.append(f'      tl.fromTo("#flash", {{ opacity: {peak} }}, {{ opacity: 0, duration: {d}, ease: "power2.out", immediateRender: false }}, {q(t)});')

shake("#cam-c01 .pz", 0.0, 0.4, 16)
for s in ("c02", "c03"):
    shake(f"#cam-{s} .pz", at(s), 0.25, 9)
whip("c05", "c06"); flash(at("c06"), 0.8, 0.35)
whip("c09", "c10")
whip("c14", "c15")
whip("c16", "c17")
whip("c20", "c21")
flash(at("c23"), 0.6, 0.3)

# ---------------------------------------------------------------- SFX
SFX = []
def sfx(name, t, vol=0.5):
    SFX.append((name, q(max(t, 0)), vol))

sfx("impact-bass-1", 0.0, 0.45)
sfx("whoosh-short", at("c02") - 0.06, 0.2)
sfx("whoosh-short", at("c03") - 0.06, 0.2)
sfx("riser", at("c06") - 1.2, 0.14)
sfx("whoosh-cinematic", at("c06") - 0.25, 0.25)
sfx("impact-bass-2", at("c06"), 0.3)
sfx("key-press", at("c08", 0.4), 0.3)
sfx("whoosh", at("c10") - 0.1, 0.18)
for k in ("kerbau,", "sambau,", "parit", "berdaun"):
    sfx("pop", wt(k), 0.24)
sfx("whoosh", at("c15") - 0.1, 0.18)
for k in ("sawit,", "durian", "tanaman"):
    sfx("pop", wt(k, 29.5), 0.22)
sfx("click", at("c17", 0.1), 0.3)
sfx("whoosh-short", at("c21") - 0.1, 0.18)
sfx("notification", at("c23", 0.15), 0.26)
sfx("pop", wt("link", 49), 0.24)

# ---------------------------------------------------------------- scenes
SCENES = []
def scene(sid, start, dur, kind="graphics"):
    SCENES.append((sid, q(start), q(dur), kind))
scene("hook", 0, at("c06"))
scene("produk", at("c06"), at("c10") - at("c06"))
scene("rumpai", at("c10"), at("c17") - at("c10"))
scene("label", at("c17"), at("c21") - at("c17"))
scene("cta", at("c21"), TOTAL - at("c21"))

exec(open(os.path.join(HERE, "helpers.py")).read())
TT = 290
EXTRA_CSS = f'''
    .blu {{ color: {NEON}; -webkit-text-stroke: 2px #3A2A00; paint-order: stroke fill;
            text-shadow: 0 3px 10px rgba(0,0,0,.85), 0 0 20px rgba(255,212,0,.5); }}
    .chip {{ position: absolute; background: {NEON}; color: #111; font-weight: 900; font-size: 44px; letter-spacing: .02em;
             padding: 10px 24px 8px; border-radius: 16px; white-space: nowrap; box-shadow: 0 8px 26px rgba(0,0,0,.35); }}
    .chip i {{ font-style: normal; color: {BLUE}; margin-right: 10px; }}
    .badge {{ position: absolute; left: 150px; width: 780px; text-align: center; border-radius: 30px; background: rgba(10,22,40,.8);
              border: 5px solid {NEON}; padding: 16px 20px 14px; box-shadow: 0 16px 44px rgba(0,0,0,.45); }}
    .badge .k {{ color: #fff; font-weight: 800; font-size: 36px; letter-spacing: .08em; }}
    .badge .v {{ color: {NEON}; font-weight: 900; font-size: 58px; line-height: 1.05; }}
    .warn {{ position: absolute; left: 110px; background: #111; color: {NEON}; font-weight: 900; font-size: 36px; padding: 12px 22px;
             border-radius: 14px; border: 4px solid {NEON}; white-space: nowrap; box-shadow: 0 8px 26px rgba(0,0,0,.4); }}
'''
files = {}

def title2(id_, l1, l2, top, s1, s2, cls2="blu", rot=-4):
    css = (f'    #{id_} {{ left: 110px; top: {top}px; width: 820px; transform: rotate({rot}deg); text-align: center; }}\n'
           f'    #{id_}1 {{ font-size: {s1}px; white-space: nowrap; }} #{id_}2 {{ font-size: {s2}px; white-space: nowrap; }}\n')
    body = (f'    <div id="{id_}" class="ab">\n      <div><span id="{id_}1" class="wipe big">{l1}</span></div>\n'
            f'      <div><span id="{id_}2" class="wipe big {cls2}">{l2}</span></div>\n    </div>')
    return css, body

def pop(sel, t):
    return (f'    tl.to("{sel}", {{ scale: 1.1, duration: 0.12, ease: "power2.out" }}, {q(t)});\n'
            f'    tl.to("{sel}", {{ scale: 1, duration: 0.22, ease: "power2.out" }}, {q(t + 0.13)});')

def chips(ids_txt, x, y0, gap=92):
    body = "\n".join(f'    <div id="{i}" class="chip" style="left:{x}px;top:{y0 + k * gap}px"><i>✓</i>{t}</div>' for k, (i, t, _) in enumerate(ids_txt))
    jsx = "\n".join(f'    tl.fromTo("#{i}", {{ x: -60, opacity: 0, scale: 0.8 }}, {{ x: 0, opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {tt});'
                    for i, _, tt in ids_txt)
    return body, jsx

# ---- 1 HOOK
sd = SCENES[0][2]; r = lambda t: rel("hook", t)
c1, b1 = title2("hk1", "RUMPAI DIBIARKAN", "MAKIN PENUH!", TT + 40, 68, 84, rot=-3)
c2, b2 = title2("hk2", "NAK BERSIHKAN", "MAKAN MASA &amp; TENAGA", TT + 40, 68, 66)
files["hook"] = scene_file("hook", EXTRA_CSS + c1 + c2, f'''
{b1}
{b2}
''', f'''
    tl.fromTo("#hk1", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "expo.out" }}, 0.02);
    wipeIn("#hk11", 0.02, 0.25);
    wipeIn("#hk12", {r(wt("makin"))}, 0.3);
{pop("#hk12", r(wt("penuh")))}
    blurOut("#hk1", {r(at("c05"))});
    wipeIn("#hk21", {r(at("c05", 0.02))}, 0.28);
    wipeIn("#hk22", {r(wt("makan"))}, 0.32);
    blurOut("#hk2", {sd});
''', sd)

# ---- 2 PRODUK
sd = SCENES[1][2]; r = lambda t: rel("produk", t)
c1, b1 = title2("pr", "SEMBUR PAKAI", "BUFOS 135", TT + 20, 70, 150, rot=-3)
files["produk"] = scene_file("produk", EXTRA_CSS + c1 + f'''
    #ai {{ top: {TT + 20}px; }}
''', f'''
{b1}
{lbl("l-rr", "RACUN RUMPAI", 110, TT + 30, "font-size:44px")}
    <div id="ai" class="badge"><div class="k">BAHAN AKTIF</div><div class="v">GLUFOSINATE<br>AMMONIUM 13.5%</div></div>
''', f'''
    wipeIn("#pr1", {r(wt("nak", 8))}, 0.3);
    wipeIn("#pr2", {r(wt("Bufos"))}, 0.34);
{pop("#pr2", r(wt("135,")))}
    blurOut("#pr", {r(at("c08"))});
    label("#l-rr", {r(at("c08"))}, {r(wt("bahan") - 0.05)});
    tl.fromTo("#ai", {{ y: -60, opacity: 0, scale: 0.85 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.42, ease: "back.out(1.7)" }}, {r(wt("bahan"))});
{pop("#ai .v", r(wt("13.5%.")))}
    blurOut("#ai", {sd});
''', sd)

# ---- 3 RUMPAI: kawal pelbagai jenis -> 4 chips; sesuai kawasan ada tanaman; sawit/durian/buah
sd = SCENES[2][2]; r = lambda t: rel("rumpai", t)
ch1, cj1 = chips([("k1", "RUMPUT KERBAU", r(wt("kerbau,"))), ("k2", "RUMPUT SAMBAU", r(wt("sambau,"))),
                  ("k3", "RUMPUT PARIT", r(wt("parit"))), ("k4", "RUMPAI DAUN LEBAR", r(wt("berdaun")))], 110, TT + 110)
ch2, cj2 = chips([("t1", "KEBUN SAWIT", r(wt("sawit,"))), ("t2", "DURIAN", r(wt("durian"))),
                  ("t3", "TANAMAN BUAH", r(wt("tanaman", 31)))], 110, TT + 110)
files["rumpai"] = scene_file("rumpai", EXTRA_CSS, f'''
{lbl("l-kaw", "KAWAL PELBAGAI JENIS RUMPAI", 110, TT, "font-size:40px")}
{ch1}
{lbl("l-ses", "SESUAI KAWASAN ADA TANAMAN", 110, TT, "font-size:36px")}
{ch2}
''', f'''
    label("#l-kaw", {r(wt("mengawal"))}, {r(at("c15"))});
{cj1}
    blurOut("#k1, #k2, #k3, #k4", {r(at("c15"))});
    label("#l-ses", {r(wt("Sesuai") + 0.05)}, {sd});
{cj2}
    blurOut("#t1, #t2, #t3", {sd});
''', sd)

# ---- 4 LABEL + update
sd = SCENES[3][2]; r = lambda t: rel("label", t)
c1, b1 = title2("up", "UPDATE KESAN", "SEMINGGU LAGI", TT + 30, 70, 104, rot=-3)
files["label"] = scene_file("label", EXTRA_CSS + c1, f'''
    <div id="wr" class="warn" style="top:{TT + 20}px">⚠ TERTAKLUK PADA ARAHAN LABEL PRODUK</div>
{b1}
''', f'''
    tl.fromTo("#wr", {{ scaleX: 0.2, opacity: 0 }}, {{ scaleX: 1, opacity: 1, duration: 0.25, ease: "power3.out", transformOrigin: "0% 50%" }}, {r(wt("Tertakluk"))});
    blurOut("#wr", {r(at("c18", 0.6))});
    wipeIn("#up1", {r(wt("update"))}, 0.3);
    wipeIn("#up2", {r(wt("seminggu") + 0.4)}, 0.34);
    blurOut("#up", {sd});
''', sd)

# ---- 5 CTA
sd = SCENES[4][2]; r = lambda t: rel("cta", t)
c1, b1 = title2("ms", "MASALAH RUMPAI?", "TENGOK BUFOS 135", TT + 30, 68, 84, rot=-3)
ARROW = '<svg viewBox="0 0 100 100" style="width:64px;height:64px"><path d="M50 12 V78 M22 52 L50 82 L78 52" fill="none" stroke="#111" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>'
files["cta"] = scene_file("cta", EXTRA_CSS + c1 + f'''
    #card {{ left: 110px; top: {TT}px; width: 800px; border-radius: 32px; background: rgba(255,255,255,.96);
             box-shadow: 0 18px 50px rgba(0,0,0,.35); display: flex; align-items: center; gap: 24px; padding: 16px; }}
    #card img {{ width: 200px; height: 200px; object-fit: cover; border-radius: 22px; }}
    #card .ttl {{ font-weight: 900; font-size: 50px; color: #0b0b0b; line-height: 1; }}
    #card .sub {{ font-weight: 700; font-size: 28px; color: #4b4f58; margin-top: 8px; }}
    #card .pill {{ display: inline-flex; align-items: center; margin-top: 14px; background: {NEON}; color: #111; font-weight: 900;
                   font-size: 32px; padding: 8px 20px; border-radius: 999px; }}
    #arw {{ left: 490px; top: {TT + 290}px; width: 100px; height: 100px; border-radius: 50%; background: {NEON};
            display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 26px rgba(0,0,0,.35); }}
''', f'''
{b1}
{lbl("l-pil", "PILIH IKUT KEGUNAAN KAWASAN KORANG", 110, TT + 30, "font-size:34px")}
    <div id="card" class="ab">
      <img src="assets/product-thumb.jpg" alt="" />
      <div><div class="ttl">BUFOS 135</div><div class="sub">Glufosinate Ammonium 13.5%</div>
        <div class="pill">LINK DI BAWAH</div></div>
    </div>
    <div id="arw" class="ab">{ARROW}</div>
''', f'''
    wipeIn("#ms1", {r(wt("Kalau", 39))}, 0.3);
    wipeIn("#ms2", {r(wt("tengok", 42))}, 0.34);
{pop("#ms2", r(wt("Bufos", 42)))}
    blurOut("#ms", {r(at("c22"))});
    label("#l-pil", {r(at("c22", 0.05))}, {r(at("c23"))});
    tl.fromTo("#card", {{ y: -80, opacity: 0, scale: 0.85 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.5)" }}, {r(at("c23"))});
    tl.fromTo("#arw", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2)" }}, {r(wt("link", 47))});
    tl.to("#arw", {{ keyframes: [{{ y: 18 }}, {{ y: 0 }}, {{ y: 18 }}, {{ y: 0 }}, {{ y: 18 }}, {{ y: 0 }}], duration: 2.4, ease: "sine.inOut" }}, {r(wt("link", 47) + 0.4)});
{pop("#card .pill", r(wt("link", 49)))}
''', sd)

# ---------------------------------------------------------------- captions: one word at a time, low centre
cap_html, cap_js = [], []
for i, w in enumerate(words):
    nxt = words[i + 1]["s"] if i + 1 < len(words) else TOTAL
    e0 = q(min(nxt - 0.034, max(w["e"] + 0.2, w["s"] + 0.25), TOTAL))
    e0 = max(e0, q(max(w["s"] - 0.02, 0) + 0.067))
    txt = html.escape(w["t"].upper().strip(".,?!"))
    if txt in ("PH",):
        txt = "pH"
    cap_html.append(f'    <div class="cw" id="cw{i}">{txt}</div>')
    cap_js.append(f'    tl.fromTo("#cw{i}", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.05, ease: "power2.out" }}, {max(q(w["s"] - 0.02), 0)});')
    cap_js.append(f'    tl.set("#cw{i}", {{ opacity: 0, visibility: "hidden" }}, {e0});')
files["captions"] = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cw {{ position: absolute; left: 140px; width: 800px; top: 1240px; text-align: center; opacity: 0;
           font-family: {FONT}; font-weight: 900; font-size: 64px; letter-spacing: .02em; color: #fff; -webkit-text-stroke: 4px rgba(0,0,0,.7); paint-order: stroke fill;
           text-shadow: 0 3px 8px rgba(0,0,0,.8), 0 0 22px rgba(0,0,0,.45); }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-caption-zone data-layout-allow-safe-zone>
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
SCENES.append(("captions", 0, TOTAL, "captions"))

# ---------------------------------------------------------------- audio
MAN = json.load(open(f"{PROJ}/assets/sfx/manifest.json"))
SFX.sort(key=lambda s: s[1])
SFX_MAX = {"whoosh-cinematic": 1.3, "impact-bass-1": 1.6, "impact-bass-2": 1.6, "sparkle": 1.2, "chime": 1.6, "notification": 1.4, "riser": 1.4}
audio_tags = [f'      <audio id="sfx{i:02d}-{n}" class="clip" src="assets/sfx/{n}.mp3" data-start="{st}" '
              f'data-duration="{min(MAN[n]["duration"], SFX_MAX.get(n, 9), q(TOTAL - st))}" data-volume="{vol}" data-track-index="{10 + i % 4}"></audio>'
              for i, (n, st, vol) in enumerate(SFX)]
vo_tag = (f'      <audio id="vo" class="clip" src="assets/vo/vo.wav" data-timeline-role="voiceover" data-start="0" '
          f'data-duration="{q(VO_LEN)}" data-volume="1.0" data-track-index="7"></audio>')
LOUD, DUCK = 0.42, 0.13
pts = [(0.0, DUCK)]
for a, b in SIL:
    if b - a >= 0.4:
        pts += [(q(a + 0.05), DUCK), (q(a + 0.15), LOUD * 0.75), (q(b - 0.12), LOUD * 0.75), (q(b - 0.02), DUCK)]
pts += [(q(VO_LEN), DUCK), (q(VO_LEN + 0.25), LOUD)]
auto = json.dumps({"version": 1, "lanes": [{"target": "volume", "points": [{"t": t_, "v": round(v, 3)} for t_, v in pts]}]})
bgm_tag = (f'      <audio id="bgm" class="clip" src="assets/bgm.wav" data-timeline-role="music" data-start="0" '
           f'data-duration="{TOTAL}" data-volume="{LOUD}" data-fade-out="1.0" data-track-index="8" data-automation=\'{auto}\'></audio>')

hosts = []
for sid, st, du, kind in SCENES:
    hosts.append(f'''      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html"
        data-start="{st}" data-duration="{du}" data-track-index="{2 if kind == 'captions' else 1}" data-track-kind="{kind}"
        data-width="{W}" data-height="{H}" style="z-index:{60 if kind == 'captions' else 50}"></div>''')

INDEX = f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Bufos 135</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      .cam, .pz {{ position: absolute; inset: 0; }}
      .cam video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #flash {{ position: absolute; inset: 0; background: #ffffff; opacity: 0; z-index: 40; pointer-events: none; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}"
      data-width="{W}" data-height="{H}">
      <!-- FOOTAGE: jump-cut edit of assets/footage.mp4 (7 clips joined) cut to the VO -->
{chr(10).join(vids)}
      <div id="flash"></div>
      <!-- OVERLAYS + CAPTIONS -->
{chr(10).join(hosts)}
      <!-- VOICEOVER -->
{vo_tag}
      <!-- MUSIC (ducked under VO) -->
{bgm_tag}
      <!-- SFX -->
{chr(10).join(audio_tags)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
      tl.set({{}}, {{}}, {TOTAL});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
os.makedirs(f"{PROJ}/compositions", exist_ok=True)
open(f"{PROJ}/index.html", "w").write(INDEX)
for k, v in files.items():
    open(f"{PROJ}/compositions/{k}.html", "w").write(v)

CLIPS = [("A", 0), ("B", 16.567), ("C", 27.3), ("D", 54.6), ("E", 66.6), ("F", 136.34), ("G", 154.64)]
def clip_of(t):
    n, o = [c for c in CLIPS if c[1] <= t + 1e-6][-1]
    return f"{n} {t - o:.2f}"
with open(f"{PROJ}/EDL.md", "w") as f:
    f.write(f"# Edit decision list\n\nTotal: {TOTAL:.2f}s · VO {VO_LEN:.2f}s (satu take, mula 0) · sumber 7 klip (A–G, 230 s)\n\n"
            "| # | Out | Klip + masa sumber | VO |\n|---|---|---|---|\n")
    for i, (sid, os_, od, ms) in enumerate(timeline):
        line = " ".join(w["t"] for w in words if os_ - 1e-6 <= w["s"] < os_ + od - 1e-6)
        f.write(f"| {i+1} | {os_:.2f}–{os_+od:.2f} | {clip_of(ms)}–{ms - [c for c in CLIPS if c[1] <= ms + 1e-6][-1][1] + od:.2f} | {line} |\n")
print("TOTAL", TOTAL, "cuts", len(timeline), "words", len(words), "sfx", len(SFX))
