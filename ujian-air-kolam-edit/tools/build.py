"""Generate the HyperFrames project for the pond water-test edit (Ujian Air Kolam), VO version.

Source = one 63.2 s 1080x1920 60 fps phone clip with no speech (VAD found none): ambient water + air pump only.
v2: the owner's own voiceover (ElevenLabs "Tonqie" file, cut at its pauses into assets/vo/v01-v10.wav, see vo_script.json)
tells the morning routine: pH test -> ammonia test -> feed the fish -> oxygen system -> test kit CTA (beg kuning).
Shots are sized to the VO. The outro (after the ammonia result) carries no on-screen text.

Run: python3 -I tools/build.py .
"""
import json, os, sys

PROJ = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30

# ---------------------------------------------------------------- readings (from the colour cards; confirm before final)
PH_READ = "±6.4"
AMM_READ = "±0.1–0.2"

# ---------------------------------------------------------------- cut list
# (id, src, media_start, duration, audio)   src None = assets/footage.mp4
SEGS = [
    ("h1", None,                 41.60, 1.8, True),   # HOOK: fish frenzy, splashing  ("Rutin pagi sebelum beri ikan makan")
    ("h2", "drop_slow.mp4",       0.00, 1.5, False),  # HOOK: red reagent drop, 0.5x slow-mo ("Jom, cek pH air dan ammonia")
    ("s1", None,                  3.45, 2.0, True),   # dip the tube in the pond
    ("s2", None,                  9.40, 1.0, True),   # tube up with the sample
    ("p3", None,                 11.40, 2.5, True),   # TEST 1 pH: reagent drops, water turns red  ("First test pH air")
    ("p4", "ph_shake_2x.mp4",     0.00, 1.5, False),  # shake, red -> yellow (2x)
    ("p5", None,                 18.60, 2.0, True),   # hold against the pH card
    ("pf", "ph_freeze.mp4",       0.00, 2.5, False),  # FREEZE: zoom on the card, circle 6.4  ("Dah dapat bacaan pH air,")
    ("a1", None,                 22.00, 2.5, True),   # TEST 2 ammonia: pipette  ("test pula kandungan ammonia dalam tangki ni")
    ("a2", None,                 26.50, 1.5, True),   # reagent 1
    ("a3", None,                 30.30, 1.5, True),   # reagent 2
    ("a4", "amm_shake_2x.mp4",    0.00, 1.5, False),  # shake (2x)
    ("a5", None,                 38.00, 1.5, True),   # hold against the ammonia card
    ("af", "amm_freeze.mp4",      0.00, 2.5, False),  # FREEZE: circle 0.1-0.2  ("Bacaan kedua-dua test ni ...")
    ("o1", None,                 47.30, 2.4, True),   # OUTRO (no text): calm fish  ("... kolam aku dalam keadaan stabil")
    ("o2", None,                  0.30, 2.7, True),   # feeding frenzy A  ("So, kita bagi ikan tilapia ni makan")
    ("o3", None,                 43.30, 2.5, True),   # feeding frenzy B, natural sound breathes
    ("o4", None,                 53.40, 3.5, True),   # air pump  ("Sistem oksigen sangat penting dalam sistem RAS ni")
    ("o5", None,                 56.90, 2.0, True),   # tanks overview  ("Korang yang mana ada pelihara ikan,")
    ("o6", None,                 16.90, 1.7, True),   # test kit: tube + pH card  ("test kit wajib ada di rumah")
    ("o7", None,                 60.20, 3.0, True),   # fish  ("Aku dah sediakan beg kuning di bawah ...")
    ("o8", "end_freeze.mp4",      0.00, 1.0, False),  # last frame held, fade to black
]

def q(t):
    return round(round(t * FPS) / FPS, 4)

timeline, t = [], 0.0
for sid, src, ms, d, aud in SEGS:
    timeline.append((sid, src, ms, q(t), q(d), aud))
    t = q(t + d)
TOTAL = q(t)
SEG = {s[0]: s for s in timeline}
def at(sid, off=0.0):
    return q(SEG[sid][3] + off)

# ---------------------------------------------------------------- voiceover: (line id, start)
VO_DUR = {}
import wave
for fn in sorted(os.listdir(f"{PROJ}/assets/vo")):
    if fn.endswith(".wav"):
        with wave.open(f"{PROJ}/assets/vo/{fn}") as w_:
            VO_DUR[fn[:-4]] = w_.getnframes() / w_.getframerate()
VO = [
    ("v01", 0.05),            # Rutin pagi sebelum beri ikan makan.
    ("v02", 2.40),            # Jom, cek pH air dan ammonia.
    ("v03", at("p3", 0.25)),  # First test pH air.
    ("v04", at("pf", 0.7)),   # Dah dapat bacaan pH air,
    ("v05", at("a1", 0.25)),  # test pula kandungan ammonia dalam tangki ni.
    ("v06", at("af", 0.9)),   # Bacaan kedua-dua test ni menunjukkan kolam aku dalam keadaan stabil.
    ("v07", at("o2", 0.15)),  # So, kita bagi ikan tilapia ni makan.
    ("v08", at("o4", 0.2)),   # Sistem oksigen sangat penting dalam sistem RAS ni.
    ("v09", at("o5", 0.1)),   # Korang yang mana ada pelihara ikan, test kit wajib ada di rumah.
    ("v10", at("o7", 0.15)),  # Aku dah sediakan beg kuning di bawah jika korang nak buat pembelian.
]
VO = [(i, q(s), q(VO_DUR[i])) for i, s in VO]
for (i, s, d), (j, s2, _) in zip(VO, VO[1:]):
    assert s + d <= s2 + 1e-6, f"VO overlap {i} -> {j}: {s + d:.2f} > {s2:.2f}"
assert VO[-1][1] + VO[-1][2] <= TOTAL - 0.3, "last VO line runs past the end"

# ---------------------------------------------------------------- look
FONT = "'Montserrat', sans-serif"
NEON = "#39D5FF"   # water aqua
GRADE = {"preset": "skin-soft", "intensity": 0.3,
         "adjust": {"exposure": 0.0, "contrast": 0.14, "highlights": -0.2, "shadows": 0.06,
                    "whites": -0.02, "blacks": -0.06, "temperature": 0.0, "tint": 0.0,
                    "vibrance": 0.18, "saturation": 0.02},
         "details": {"vignette": 0.2}}

# camera moves per shot: (offset, scale, ease, dur); first entry = base scale. Origins per shot (x%, y%).
ORIGIN = {"h1": "50% 60%", "h2": "50% 45%", "p3": "45% 55%", "p5": "50% 68%", "pf": "52% 69%",
          "a2": "55% 45%", "a3": "55% 50%", "a5": "50% 55%", "af": "50% 58%", "o4": "55% 45%", "o6": "45% 70%"}
cam_moves = {
    "h2": [(0, 1.25, None, 0), (0.0, 1.45, "none", 1.5)],                     # slow push on the drop
    "h1": [(0, 1.35, None, 0), (0.0, 1.12, "expo.out", 0.6)],
    "s1": [(0, 1.0, None, 0), (0.0, 1.08, "none", 2.0)],
    "s2": [(0, 1.15, None, 0), (0.0, 1.0, "power2.out", 1.0)],
    "p3": [(0, 1.2, None, 0), (0.0, 1.32, "none", 2.5), (1.2, 1.12, "power3.out", 0.18)],
    "p4": [(0, 1.1, None, 0), (0.0, 1.0, "none", 1.5)],
    "p5": [(0, 1.0, None, 0), (0.0, 1.12, "power1.inOut", 2.0)],
    "pf": [(0, 1.12, None, 0), (0.1, 1.75, "expo.inOut", 0.9)],               # freeze: zoom into the card
    "a1": [(0, 1.0, None, 0), (0.0, 1.1, "none", 2.5)],
    "a2": [(0, 1.15, None, 0), (0.0, 1.25, "none", 1.5)],
    "a3": [(0, 1.0, None, 0), (0.0, 1.1, "none", 1.5), (0.6, 1.1, "power3.out", 0.18)],
    "a4": [(0, 1.1, None, 0), (0.0, 1.0, "none", 1.5)],
    "a5": [(0, 1.0, None, 0), (0.0, 1.1, "power1.inOut", 1.5)],
    "af": [(0, 1.1, None, 0), (0.1, 1.6, "expo.inOut", 0.9)],
    "o1": [(0, 1.0, None, 0), (0.0, 1.1, "none", 2.4)],
    "o2": [(0, 1.2, None, 0), (0.0, 1.05, "power2.out", 2.7)],
    "o3": [(0, 1.05, None, 0), (0.0, 1.15, "none", 2.5), (0.9, 1.15, "power3.out", 0.18)],
    "o4": [(0, 1.0, None, 0), (0.0, 1.2, "none", 3.5)],
    "o5": [(0, 1.15, None, 0), (0.0, 1.0, "none", 2.0)],
    "o6": [(0, 1.0, None, 0), (0.0, 1.12, "power1.inOut", 1.7)],
    "o7": [(0, 1.0, None, 0), (0.0, 1.12, "none", 3.0)],
    "o8": [(0, 1.12, None, 0), (0.0, 1.16, "none", 1.0)],
}

# freeze-frame overlays live inside the zoomed camera so they track the zoom (freeze-frame pixel coordinates)
FREEZE_SVG = {
    "pf": f'''<svg class="fz" data-layout-ignore width="{W}" height="{H}" viewBox="0 0 {W} {H}">
          <path id="ring-pf" d="M490 1160 C 570 1160 590 1215 590 1268 C 590 1330 545 1362 488 1362 C 428 1362 392 1325 392 1266 C 392 1206 430 1160 492 1160"
            fill="none" stroke="#FFE066" stroke-width="10" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>''',
    "af": f'''<svg class="fz" data-layout-ignore width="{W}" height="{H}" viewBox="0 0 {W} {H}">
          <rect id="ring-af" x="352" y="1012" width="396" height="178" rx="89" fill="none" stroke="#FFE066" stroke-width="10"
            pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></svg>''',
}

vids, cams_js = [], []
for i, (sid, src, ms, os_, od, aud) in enumerate(timeline):
    path = f"assets/{src}" if src else "assets/footage.mp4"
    audio = 'data-has-audio="true" data-volume="0.28" data-fade-in="0.04" data-fade-out="0.06"' if aud else "muted"
    vids.append(f'''      <div id="cam-{sid}" class="cam" style="z-index:{i + 1};transform-origin:{ORIGIN.get(sid, '50% 50%')}"><div id="pz-{sid}" class="pz" style="transform-origin:{ORIGIN.get(sid, '50% 50%')}">
        <video id="v-{sid}" class="clip src" src="{path}" playsinline {audio}
          data-start="{os_}" data-duration="{od}" data-media-start="{ms}" data-track-index="0"
          data-color-grading='{json.dumps(GRADE)}'></video>
        {FREEZE_SVG.get(sid, '')}
      </div></div>''')
    moves = cam_moves[sid]
    base = moves[0][1]
    cams_js.append(f'      tl.set("#cam-{sid}", {{ scale: {base} }}, {os_});')
    for off, sc, ease, d in moves[1:]:
        if ease == "power3.out" and d <= 0.3:     # punch-in on the inner layer
            cams_js.append(f'      tl.fromTo("#pz-{sid}", {{ scale: 1 }}, {{ scale: {round(sc / base, 3)}, duration: {d}, ease: "{ease}", immediateRender: false }}, {q(os_ + off)});')
        else:
            cams_js.append(f'      tl.to("#cam-{sid}", {{ scale: {sc}, duration: {d}, ease: "{ease}" }}, {q(os_ + off)});')
            base = sc

def shake(sel, t, d=0.35, amp=14):
    """deterministic camera shake (seek-safe keyframes)"""
    pts = [(amp, -amp * 0.6), (-amp * 0.8, amp * 0.5), (amp * 0.5, amp * 0.7), (-amp * 0.4, -amp * 0.4), (amp * 0.2, amp * 0.1), (0, 0)]
    kf = ", ".join(f'{{ x: {round(x)}, y: {round(y)} }}' for x, y in pts)
    cams_js.append(f'      tl.to("{sel}", {{ keyframes: [{kf}], duration: {d}, ease: "none" }}, {q(t)});')

def whip(sid_out, sid_in):
    """whip-pan transition: outgoing shot slides + blurs out, incoming slides in from the other side"""
    t = at(sid_in)
    cams_js.append(f'      tl.to("#pz-{sid_out}", {{ x: -260, scale: 1.3, filter: "blur(18px)", duration: 0.12, ease: "power2.in" }}, {q(t - 0.12)});')
    cams_js.append(f'      tl.fromTo("#pz-{sid_in}", {{ x: 240, scale: 1.5, filter: "blur(22px)" }}, {{ x: 0, scale: 1, filter: "blur(0px)", duration: 0.22, ease: "power3.out", immediateRender: false }}, {t});')

def flash(t, peak=0.85, d=0.35):
    cams_js.append(f'      tl.fromTo("#flash", {{ opacity: {peak} }}, {{ opacity: 0, duration: {d}, ease: "power2.out", immediateRender: false }}, {q(t)});')

def dip(t, d=0.5):
    """soft dip-to-white between story beats (warmer than a whip, fits the vlog part)"""
    cams_js.append(f'      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 0.55, duration: {d / 2}, ease: "power1.in", immediateRender: false }}, {q(t - d / 2)});')
    cams_js.append(f'      tl.to("#flash", {{ opacity: 0, duration: {d / 2}, ease: "power1.out" }}, {q(t)});')

shake("#cam-h1 .pz", 0.0, 0.4, 16)
flash(at("h2"), 0.5, 0.25)
whip("h2", "s1")
whip("s2", "p3")
flash(at("pf"), 0.95, 0.4)
cams_js.append(f'      tl.to("#ring-pf", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.45, ease: "power2.inOut" }}, {at("pf", 0.6)});')
whip("pf", "a1")
flash(at("af"), 0.95, 0.4)
cams_js.append(f'      tl.to("#ring-af", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.45, ease: "power2.inOut" }}, {at("af", 0.6)});')
dip(at("o1"))
dip(at("o4"))
dip(at("o7"))
cams_js.append(f'      tl.fromTo("#fade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.8, ease: "power1.in", immediateRender: false }}, {q(TOTAL - 0.8)});')

# ---------------------------------------------------------------- SFX (kept light under the VO)
SFX = []
def sfx(name, t, vol=0.5):
    SFX.append((name, q(max(t, 0)), vol))

sfx("impact-bass-1", 0.0, 0.5)
sfx("whoosh-short", at("h2") - 0.08, 0.25)
sfx("drip", at("h2", 0.4), 0.45)            # slow-mo drop lands
sfx("drip", at("h2", 1.3), 0.35)
sfx("whoosh-short", at("s1") - 0.1, 0.2)
sfx("whoosh-cinematic", at("p3") - 0.25, 0.25)
sfx("impact-bass-2", at("p3"), 0.32)
sfx("drip", at("p3", 0.75), 0.3)
sfx("drip", at("p3", 1.25), 0.3)
sfx("whoosh-short", at("p4"), 0.2)
sfx("click", at("pf"), 0.5)                  # shutter on the freeze
sfx("sparkle", at("pf", 0.6), 0.28)
sfx("whoosh-cinematic", at("a1") - 0.25, 0.25)
sfx("impact-bass-2", at("a1"), 0.32)
sfx("drip", at("a2", 0.5), 0.3)
sfx("drip", at("a3", 0.5), 0.3)
sfx("whoosh-short", at("a4"), 0.2)
sfx("click", at("af"), 0.5)
sfx("sparkle", at("af", 0.6), 0.28)
sfx("chime", at("o1", 0.1), 0.2)
sfx("whoosh-short", at("o4") - 0.1, 0.18)
sfx("pop", at("o6", 0.2), 0.2)

# ---------------------------------------------------------------- scenes (graphics compositions)
SCENES = []
def scene(sid, start, dur, kind="graphics"):
    SCENES.append((sid, q(start), q(dur), kind))

scene("hook", 0, 4.9)
scene("sampel", at("s1"), at("p3") - at("s1"))
scene("ph", at("p3"), at("a1") - at("p3"))
scene("amm", at("a1"), at("o1", 0.6) - at("a1"))
# outro (o1-o8) carries no on-screen text: the VO tells it

exec(open(os.path.join(HERE, "helpers.py")).read())

TT = 290   # top text band: clear of the TikTok top bar, above the action in every shot
EXTRA_CSS = f'''
    .aq {{ color: {NEON}; -webkit-text-stroke: 2px #00313d; paint-order: stroke fill;
           text-shadow: 0 3px 10px rgba(0,0,0,.85), 0 0 22px rgba(57,213,255,.55); }}
    .chip {{ position: absolute; background: {NEON}; color: #00222b; font-weight: 900; font-size: 40px; letter-spacing: .08em;
             padding: 8px 22px 6px; border-radius: 14px; white-space: nowrap; box-shadow: 0 8px 26px rgba(0,0,0,.35); }}
    .res {{ position: absolute; left: 140px; width: 800px; text-align: center; border-radius: 30px; background: rgba(8,20,28,.78);
            border: 5px solid #FFE066; padding: 16px 20px 14px; box-shadow: 0 16px 44px rgba(0,0,0,.45), 0 0 28px rgba(255,224,102,.4); }}
'''
files = {}

def title2(id_, l1, l2, top, s1, s2, cls2="blu", rot=-4):
    css = (f'    #{id_} {{ left: 40px; top: {top}px; width: 1000px; transform: rotate({rot}deg); text-align: center; }}\n'
           f'    #{id_}1 {{ font-size: {s1}px; white-space: nowrap; }} #{id_}2 {{ font-size: {s2}px; white-space: nowrap; }}\n')
    body = (f'    <div id="{id_}" class="ab">\n      <div><span id="{id_}1" class="wipe big">{l1}</span></div>\n'
            f'      <div><span id="{id_}2" class="wipe big {cls2}">{l2}</span></div>\n    </div>')
    return css, body

def pop(sel, t):
    return (f'    tl.to("{sel}", {{ scale: 1.1, duration: 0.12, ease: "power2.out" }}, {q(t)});\n'
            f'    tl.to("{sel}", {{ scale: 1, duration: 0.22, ease: "power2.out" }}, {q(t + 0.13)});')

def section_card(id_, num, name, t0):
    """TEST n chip + big test name, slam in on the beat"""
    css = (f'    #{id_} {{ left: 0; top: {TT}px; width: {W}px; text-align: center; }}\n'
           f'    #{id_}c {{ position: relative; display: inline-block; }}\n'
           f'    #{id_}n {{ font-size: 132px; white-space: nowrap; margin-top: 18px; text-transform: none; }}\n')
    body = (f'    <div id="{id_}" class="ab">\n      <div id="{id_}c" class="chip" style="position:relative">TEST {num}</div>\n'
            f'      <div id="{id_}n" class="big aq">{name}</div>\n    </div>')
    js = (f'    tl.fromTo("#{id_}c", {{ y: -60, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {q(t0)});\n'
          f'    tl.fromTo("#{id_}n", {{ scale: 2.4, opacity: 0, filter: "blur(14px)" }}, {{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.32, ease: "expo.out" }}, {q(t0 + 0.06)});')
    return css, body, js

# ---- 1 HOOK: IKAN NAMPAK SIHAT... / TAPI AIR KOLAM SELAMAT KE?
sd = SCENES[0][2]; r = lambda t: rel("hook", t)
c1, b1 = title2("hk1", "RUTIN PAGI", "SEBELUM BAGI MAKAN", TT + 40, 120, 72, "big")
c2, b2 = title2("hk2", "JOM CEK", "pH &amp; AMMONIA", TT + 40, 84, 112, "blu")
files["hook"] = scene_file("hook", EXTRA_CSS + c1 + c2 + '    #hk12 { color: #fff; }\n    #hk22 { text-transform: none; }\n', f'''
{b1}
{b2}
''', f'''
    tl.fromTo("#hk1", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "expo.out" }}, 0.02);
    wipeIn("#hk11", 0.02, 0.25);
    wipeIn("#hk12", 0.3, 0.3);
    blurOut("#hk1", {r(2.4)});
    wipeIn("#hk21", {r(2.4)}, 0.28);
    wipeIn("#hk22", {r(2.75)}, 0.32);
{pop("#hk22", r(3.5))}
    blurOut("#hk2", {sd});
''', sd)

# ---- 2 SAMPEL: label only
sd = SCENES[1][2]; r = lambda t: rel("sampel", t)
files["sampel"] = scene_file("sampel", EXTRA_CSS, f'''
{lbl("l-amb", "AMBIL SAMPEL AIR KOLAM", 110, TT + 330, "font-size:42px")}
''', f'''
    label("#l-amb", 0.25, {sd});
''', sd)

# ---- 3 TEST 1: pH TEST
sd = SCENES[2][2]; r = lambda t: rel("ph", t)
cs, bs, js = section_card("t1", 1, "pH TEST", 0.0)
files["ph"] = scene_file("ph", EXTRA_CSS + cs + f'''
    #resph {{ top: {TT + 10}px; }}
    #resph .k {{ color: #fff; font-weight: 800; font-size: 40px; letter-spacing: .06em; }}
    #resph .v {{ color: #FFE066; font-weight: 900; font-size: 128px; line-height: 1; }}
''', f'''
{bs}
{lbl("l-ttk", "TITIS REAGEN pH", 110, TT + 30, "font-size:44px")}
{lbl("l-gnc", "GONCANG, TENGOK WARNA", 110, TT + 30, "font-size:44px")}
{lbl("l-bnd", "BANDINGKAN DENGAN KAD WARNA", 110, TT + 30, "font-size:34px")}
    <div id="resph" class="res ab"><div class="k">BACAAN pH</div><div class="v">{PH_READ}</div></div>
''', f'''
{js}
    blurOut("#t1", {r(at("p3", 1.05))});
    label("#l-ttk", {r(at("p3", 1.05))}, {r(at("p4"))});
    label("#l-gnc", {r(at("p4", 0.05))}, {r(at("p5"))});
    label("#l-bnd", {r(at("p5", 0.1))}, {r(at("pf"))});
    tl.fromTo("#resph", {{ scale: 0, opacity: 0, rotation: -8 }}, {{ scale: 1, opacity: 1, rotation: -3, duration: 0.42, ease: "back.out(1.8)" }}, {r(at("pf", 0.7))});
{pop("#resph .v", r(at("pf", 1.15)))}
    blurOut("#resph", {sd});
''', sd)

# ---- 4 TEST 2: AMMONIA TEST
sd = SCENES[3][2]; r = lambda t: rel("amm", t)
cs, bs, js = section_card("t2", 2, "AMMONIA", 0.0)
files["amm"] = scene_file("amm", EXTRA_CSS + cs + f'''
    #t2n {{ font-size: 124px; }}
    #resam {{ top: {TT + 10}px; }}
    #resam .k {{ color: #fff; font-weight: 800; font-size: 40px; letter-spacing: .06em; }}
    #resam .v {{ color: #FFE066; font-weight: 900; font-size: 104px; line-height: 1; white-space: nowrap; }}
    #resam .u {{ font-size: 52px; }}
''', f'''
{bs}
{lbl("l-sam2", "MASUKKAN SAMPEL AIR", 110, TT + 260, "font-size:38px")}
{lbl("l-r1", "TITIS REAGEN 1", 110, TT + 30, "font-size:44px")}
{lbl("l-r2", "TITIS REAGEN 2", 110, TT + 30, "font-size:44px")}
{lbl("l-gnc2", "GONCANG, TENGOK WARNA", 110, TT + 30, "font-size:44px")}
{lbl("l-bnd2", "BANDINGKAN DENGAN KAD WARNA", 110, TT + 30, "font-size:34px")}
    <div id="resam" class="res ab"><div class="k">BACAAN AMMONIA</div><div class="v">{AMM_READ} <span class="u">mg/L</span></div></div>
''', f'''
{js}
    label("#l-sam2", 0.9, {r(at("a2"))});
    blurOut("#t2", {r(at("a2"))});
    label("#l-r1", {r(at("a2", 0.05))}, {r(at("a3"))});
    label("#l-r2", {r(at("a3", 0.05))}, {r(at("a4"))});
    label("#l-gnc2", {r(at("a4", 0.05))}, {r(at("a5"))});
    label("#l-bnd2", {r(at("a5", 0.1))}, {r(at("af"))});
    tl.fromTo("#resam", {{ scale: 0, opacity: 0, rotation: -8 }}, {{ scale: 1, opacity: 1, rotation: -3, duration: 0.42, ease: "back.out(1.8)" }}, {r(at("af", 0.7))});
{pop("#resam .v", r(at("af", 1.15)))}
    blurOut("#resam", {sd});
''', sd)

# ---------------------------------------------------------------- audio tags
MAN = json.load(open(f"{PROJ}/assets/sfx/manifest.json"))
SFX.sort(key=lambda s: s[1])
SFX_MAX = {"whoosh-cinematic": 1.3, "impact-bass-1": 1.6, "impact-bass-2": 1.6, "sparkle": 1.2, "chime": 1.6, "notification": 1.4}
audio_tags = [f'      <audio id="sfx{i:02d}-{n}" class="clip" src="assets/sfx/{n}.mp3" data-start="{st}" '
              f'data-duration="{min(MAN[n]["duration"], SFX_MAX.get(n, 9), q(TOTAL - st))}" data-volume="{vol}" data-track-index="{10 + i % 4}"></audio>'
              for i, (n, st, vol) in enumerate(SFX)]
vo_tags = [f'      <audio id="vo-{i}" class="clip" src="assets/vo/{i}.wav" data-timeline-role="voiceover" data-start="{s}" '
           f'data-duration="{d}" data-volume="1.0" data-track-index="7"></audio>' for i, s, d in VO]

# music bed ducked under the VO: open up only in gaps >= 0.6 s
LOUD, DUCK = 0.45, 0.13
pts = [(0.0, DUCK)]
for (i, s, d), nxt in zip(VO, VO[1:] + [(None, TOTAL + 1, 0)]):
    g0, g1 = s + d, nxt[1]
    if g1 - g0 >= 0.6:
        pts += [(q(g0 + 0.05), DUCK), (q(g0 + 0.25), LOUD), (q(min(g1, TOTAL) - 0.25), LOUD), (q(min(g1, TOTAL) - 0.05), DUCK)]
pts = [p for p in pts if p[0] <= TOTAL]
auto = json.dumps({"version": 1, "lanes": [{"target": "volume", "points": [{"t": t_, "v": round(v, 3)} for t_, v in pts]}]})
bgm_tag = (f'      <audio id="bgm" class="clip" src="assets/bgm.wav" data-timeline-role="music" data-start="0" '
           f'data-duration="{TOTAL}" data-volume="{LOUD}" data-fade-out="1.2" data-track-index="8" data-automation=\'{auto}\'></audio>')

hosts = []
for sid, st, du, kind in SCENES:
    hosts.append(f'''      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html"
        data-start="{st}" data-duration="{du}" data-track-index="{2 if sid == 'hook' else 1}" data-track-kind="{kind}"
        data-width="{W}" data-height="{H}" style="z-index:50"></div>''')

INDEX = f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Ujian Air Kolam</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      .cam, .pz {{ position: absolute; inset: 0; }}
      .cam video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      .fz {{ position: absolute; left: 0; top: 0; }}
      #flash {{ position: absolute; inset: 0; background: #ffffff; opacity: 0; z-index: 40; pointer-events: none; }}
      #fade {{ position: absolute; inset: 0; background: #000; opacity: 0; z-index: 90; pointer-events: none; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}"
      data-width="{W}" data-height="{H}">
      <!-- FOOTAGE: jump-cut edit of assets/footage.mp4 + slow-mo / 2x / freeze clips -->
{chr(10).join(vids)}
      <div id="flash"></div>
      <div id="fade"></div>
      <!-- OVERLAYS (graphics) -->
{chr(10).join(hosts)}
      <!-- VOICEOVER -->
{chr(10).join(vo_tags)}
      <!-- MUSIC (ducked under VO) -->
{bgm_tag}
      <!-- SFX -->
{chr(10).join(audio_tags)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cams_js)}
      tl.set({{}}, {{}}, {TOTAL});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''

os.makedirs(f"{PROJ}/compositions", exist_ok=True)
for fn in os.listdir(f"{PROJ}/compositions"):
    if fn.endswith(".html") and fn[:-5] not in files:
        os.remove(f"{PROJ}/compositions/{fn}")
open(f"{PROJ}/index.html", "w").write(INDEX)
for k, v in files.items():
    open(f"{PROJ}/compositions/{k}.html", "w").write(v)

VO_TXT = {l["id"]: l["text"] for l in json.load(open(f"{PROJ}/vo_script.json"))["lines"]}
with open(f"{PROJ}/EDL.md", "w") as f:
    f.write(f"# Edit decision list (versi VO)\n\nTotal: {TOTAL:.2f}s (source 63.25s, 1 clip, no speech; VO TTS)\n\n"
            "| # | Out | Source | Shot |\n|---|---|---|---|\n")
    notes = {"h1": "Hook: ikan berebut makan", "h2": "Hook: titisan reagen pH (slow-mo 0.5x)",
             "s1": "Ambil sampel", "s2": "Tabung berisi sampel",
             "p3": "TEST 1 pH: titis reagen", "p4": "Goncang, merah → kuning (2x)", "p5": "Banding kad pH",
             "pf": "Freeze + zoom kad, bulat 6.4", "a1": "TEST 2 Ammonia: pipet sampel", "a2": "Reagen 1", "a3": "Reagen 2",
             "a4": "Goncang (2x)", "a5": "Banding kad ammonia", "af": "Freeze + zoom kad, bulat 0.1–0.2",
             "o1": "Ikan tenang (tiada teks)", "o2": "Bagi makan, ikan berebut (tiada teks)", "o3": "Ikan berebut (tiada teks)",
             "o4": "Pam udara / sistem oksigen (tiada teks)", "o5": "Setup kolam RAS (tiada teks)", "o6": "Test kit: tabung + kad pH (tiada teks)",
             "o7": "Ikan, CTA beg kuning (tiada teks)", "o8": "Frame akhir ditahan, fade hitam"}
    srcdur = {"drop_slow.mp4": (11.95, 0.5), "ph_shake_2x.mp4": (14.05, 2), "amm_shake_2x.mp4": (34.0, 2),
              "ph_freeze.mp4": (20.6, 0), "amm_freeze.mp4": (39.2, 0), "end_freeze.mp4": (63.15, 0)}
    for i, (sid, src, ms, os_, od, aud) in enumerate(timeline):
        if src:
            a, sp = srcdur[src]
            s_txt = f"{a:.2f} (freeze)" if sp == 0 else f"{a:.2f}–{a + od * sp:.2f} ({'0.5x' if sp < 1 else '2x'})"
        else:
            s_txt = f"{ms:.2f}–{ms + od:.2f}"
        f.write(f"| {i+1} | {os_:.2f}–{os_+od:.2f} | {s_txt} | {notes[sid]} |\n")
    f.write("\n## Voiceover\n\n| Out | Line |\n|---|---|\n")
    for i, s, d in VO:
        f.write(f"| {s:.2f}–{s + d:.2f} | {VO_TXT[i]} |\n")
print("TOTAL", TOTAL, "segs", len(timeline), "sfx", len(SFX), "vo", len(VO))
for i, s, d in VO:
    print(f"  {i} {s:6.2f}-{s + d:6.2f}")
