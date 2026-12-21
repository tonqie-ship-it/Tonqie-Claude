"""Generate the HyperFrames project for the pond water-test edit (Ujian Air Kolam).

Source = one 63.2 s 1080x1920 60 fps phone clip with no speech (VAD found none): ambient water + air pump only.
So the story is carried by on-screen text, SFX and a music bed (assets/bgm.wav, tools/gen_music.py).
Cuts sit on a 120 BPM grid (0.5 s beats) so they land on the music.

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
# dropped: 5.0-9.4 (hand off-frame fumbling with the tube), 17.0-18.6 (bringing the card in), 23.5-26.6 (pipette repeat),
# 28.1-30.3 (swapping bottles), 37.0-38.0, 47-53 repeat fish shots, 55-57 walking, all the waiting time.
SEGS = [
    ("h1", None,                 41.60, 1.5, True),   # HOOK: fish frenzy, splashing
    ("h2", "drop_slow.mp4",       0.00, 1.5, False),  # HOOK: red reagent drop, 0.5x slow-mo (60 fps source)
    ("p1", None,                  3.45, 1.5, True),   # TEST 1 pH: dip the tube in the pond
    ("p2", None,                  9.40, 1.0, True),   # tube up with the sample
    ("p3", None,                 12.50, 1.5, True),   # reagent drops, water turns red
    ("p4", "ph_shake_2x.mp4",     0.00, 1.5, False),  # shake, red -> yellow (2x)
    ("p5", None,                 18.60, 2.0, True),   # hold against the pH card
    ("pf", "ph_freeze.mp4",       0.00, 2.5, False),  # FREEZE: zoom on the card, circle 6.4
    ("a1", None,                 22.00, 1.5, True),   # TEST 2 ammonia: pipette the sample in
    ("a2", None,                 26.60, 1.5, True),   # reagent 1
    ("a3", None,                 30.30, 1.5, True),   # reagent 2
    ("a4", "amm_shake_2x.mp4",    0.00, 1.5, False),  # shake (2x)
    ("a5", None,                 38.00, 1.5, True),   # hold against the ammonia card
    ("af", "amm_freeze.mp4",      0.00, 2.5, False),  # FREEZE: zoom on the card, circle 0.1-0.2
    ("o1", None,                  0.30, 2.5, True),   # fish frenzy + results recap
    ("o2", None,                 47.30, 1.5, True),   # fish swimming calm
    ("o3", None,                 53.60, 2.0, True),   # air pump
    ("o4", None,                 57.20, 1.5, True),   # tanks overview
    ("o5", None,                 60.20, 3.0, True),   # fish, CTA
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
          "a2": "55% 45%", "a3": "55% 50%", "a5": "50% 55%", "af": "50% 58%", "o3": "55% 45%"}
cam_moves = {
    "h1": [(0, 1.35, None, 0), (0.0, 1.12, "expo.out", 0.6)],                 # punch out from a crash zoom
    "h2": [(0, 1.25, None, 0), (0.0, 1.45, "none", 1.5)],                     # slow push on the drop
    "p1": [(0, 1.0, None, 0), (0.0, 1.08, "none", 1.5)],
    "p2": [(0, 1.15, None, 0), (0.0, 1.0, "power2.out", 1.0)],
    "p3": [(0, 1.2, None, 0), (0.0, 1.3, "none", 1.5), (0.75, 1.12, "power3.out", 0.18)],
    "p4": [(0, 1.1, None, 0), (0.0, 1.0, "none", 1.5)],
    "p5": [(0, 1.0, None, 0), (0.0, 1.12, "power1.inOut", 2.0)],
    "pf": [(0, 1.12, None, 0), (0.1, 1.75, "expo.inOut", 0.9)],               # freeze: zoom into the card
    "a1": [(0, 1.0, None, 0), (0.0, 1.08, "none", 1.5)],
    "a2": [(0, 1.15, None, 0), (0.0, 1.25, "none", 1.5)],
    "a3": [(0, 1.0, None, 0), (0.0, 1.1, "none", 1.5), (0.6, 1.1, "power3.out", 0.18)],
    "a4": [(0, 1.1, None, 0), (0.0, 1.0, "none", 1.5)],
    "a5": [(0, 1.0, None, 0), (0.0, 1.1, "power1.inOut", 1.5)],
    "af": [(0, 1.1, None, 0), (0.1, 1.6, "expo.inOut", 0.9)],
    "o1": [(0, 1.2, None, 0), (0.0, 1.05, "power2.out", 2.5)],
    "o2": [(0, 1.0, None, 0), (0.0, 1.08, "none", 1.5)],
    "o3": [(0, 1.0, None, 0), (0.0, 1.15, "none", 2.0)],
    "o4": [(0, 1.15, None, 0), (0.0, 1.0, "none", 1.5)],
    "o5": [(0, 1.0, None, 0), (0.0, 1.1, "none", 3.0)],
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
    audio = 'data-has-audio="true" data-volume="0.45" data-fade-in="0.03" data-fade-out="0.05"' if aud else "muted"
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

shake("#cam-h1 .pz", 0.0, 0.4, 16)
flash(at("h2"), 0.5, 0.25)
whip("h2", "p1")
flash(at("pf"), 0.95, 0.4)
cams_js.append(f'      tl.to("#ring-pf", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.45, ease: "power2.inOut" }}, {at("pf", 0.6)});')
whip("pf", "a1")
flash(at("af"), 0.95, 0.4)
cams_js.append(f'      tl.to("#ring-af", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.45, ease: "power2.inOut" }}, {at("af", 0.6)});')
whip("af", "o1")
shake("#cam-o1 .pz", at("o1"), 0.35, 10)
whip("o2", "o3")

# ---------------------------------------------------------------- SFX
SFX = []
def sfx(name, t, vol=0.5):
    SFX.append((name, q(max(t, 0)), vol))

sfx("impact-bass-1", 0.0, 0.55)
sfx("whoosh-short", at("h2") - 0.08, 0.3)
sfx("drip", at("h2", 0.4), 0.55)            # slow-mo drop lands
sfx("drip", at("h2", 1.3), 0.45)
sfx("whoosh-cinematic", at("p1") - 0.25, 0.3)
sfx("impact-bass-2", at("p1"), 0.4)
sfx("drip", at("p3", 0.15), 0.4)
sfx("drip", at("p3", 0.75), 0.4)
sfx("whoosh-short", at("p4"), 0.25)
sfx("click", at("pf"), 0.6)                  # shutter on the freeze
sfx("whoosh", at("pf", 0.1), 0.25)
sfx("sparkle", at("pf", 0.6), 0.35)
sfx("whoosh-cinematic", at("a1") - 0.25, 0.3)
sfx("impact-bass-2", at("a1"), 0.4)
sfx("drip", at("a2", 0.5), 0.4)
sfx("drip", at("a3", 0.5), 0.4)
sfx("whoosh-short", at("a4"), 0.25)
sfx("click", at("af"), 0.6)
sfx("whoosh", at("af", 0.1), 0.25)
sfx("sparkle", at("af", 0.6), 0.35)
sfx("whoosh-cinematic", at("o1") - 0.25, 0.3)
sfx("impact-bass-1", at("o1"), 0.4)
sfx("chime", at("o1", 0.5), 0.3)
sfx("whoosh-short", at("o3") - 0.1, 0.28)
sfx("pop", at("o3", 0.25), 0.3)
sfx("notification", at("o5", 0.1), 0.3)
sfx("pop", at("o5", 0.7), 0.3)

# ---------------------------------------------------------------- scenes (graphics compositions)
SCENES = []
def scene(sid, start, dur, kind="graphics"):
    SCENES.append((sid, q(start), q(dur), kind))

scene("hook", 0, at("p1"))
scene("ph", at("p1"), at("a1") - at("p1"))
scene("amm", at("a1"), at("o1") - at("a1"))
scene("outro", at("o1"), TOTAL - at("o1"))

exec(open(os.path.join(HERE, "helpers.py")).read())

TT = 290   # top text band: clear of the TikTok top bar, above the action in every shot
EXTRA_CSS = f'''
    .aq {{ color: {NEON}; -webkit-text-stroke: 2px #00313d; paint-order: stroke fill;
           text-shadow: 0 3px 10px rgba(0,0,0,.85), 0 0 22px rgba(57,213,255,.55); }}
    .chip {{ position: absolute; background: {NEON}; color: #00222b; font-weight: 900; font-size: 40px; letter-spacing: .08em;
             padding: 8px 22px 6px; border-radius: 14px; white-space: nowrap; box-shadow: 0 8px 26px rgba(0,0,0,.35); }}
    .card {{ position: absolute; left: 140px; width: 780px; border-radius: 34px; background: rgba(8,20,28,.72);
             border: 4px solid {NEON}; box-shadow: 0 18px 50px rgba(0,0,0,.4), 0 0 30px rgba(57,213,255,.35); padding: 26px 34px; }}
    .row {{ display: flex; align-items: center; justify-content: space-between; color: #fff; font-weight: 800; font-size: 46px;
            padding: 10px 0; border-top: 2px solid rgba(255,255,255,.15); }}
    .row b {{ color: #FFE066; font-weight: 900; font-size: 54px; }}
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
c1, b1 = title2("hk1", "IKAN NAMPAK", "SIHAT...", TT + 40, 84, 120, "big")
c2, b2 = title2("hk2", "TAPI AIR KOLAM", "SELAMAT KE?", TT + 40, 78, 120, "blu")
files["hook"] = scene_file("hook", EXTRA_CSS + c1 + c2 + '    #hk12 { color: #fff; }\n', f'''
{b1}
{b2}
''', f'''
    tl.fromTo("#hk1", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "expo.out" }}, 0.02);
    wipeIn("#hk11", 0.02, 0.25);
    wipeIn("#hk12", 0.3, 0.3);
    blurOut("#hk1", {r(at("h2"))});
    wipeIn("#hk21", {r(at("h2", 0.05))}, 0.28);
    wipeIn("#hk22", {r(at("h2", 0.4))}, 0.32);
{pop("#hk22", r(at("h2", 0.9)))}
    blurOut("#hk2", {sd});
''', sd)

# ---- 2 TEST 1: pH TEST
sd = SCENES[1][2]; r = lambda t: rel("ph", t)
cs, bs, js = section_card("s1", 1, "pH TEST", 0.0)
files["ph"] = scene_file("ph", EXTRA_CSS + cs + f'''
    #resph {{ top: {TT + 10}px; }}
    #resph .k {{ color: #fff; font-weight: 800; font-size: 40px; letter-spacing: .06em; }}
    #resph .v {{ color: #FFE066; font-weight: 900; font-size: 128px; line-height: 1; }}
''', f'''
{bs}
{lbl("l-amb", "AMBIL SAMPEL AIR KOLAM", 110, TT + 260, "font-size:38px")}
{lbl("l-ttk", "TITIS REAGEN pH", 110, TT + 30, "font-size:44px")}
{lbl("l-gnc", "GONCANG, TENGOK WARNA", 110, TT + 30, "font-size:44px")}
{lbl("l-bnd", "BANDINGKAN DENGAN KAD WARNA", 110, TT + 30, "font-size:34px")}
    <div id="resph" class="res ab"><div class="k">BACAAN pH</div><div class="v">{PH_READ}</div></div>
''', f'''
{js}
    label("#l-amb", 0.35, {r(at("p3"))});
    blurOut("#s1", {r(at("p3"))});
    label("#l-ttk", {r(at("p3", 0.05))}, {r(at("p4"))});
    label("#l-gnc", {r(at("p4", 0.05))}, {r(at("p5"))});
    label("#l-bnd", {r(at("p5", 0.1))}, {r(at("pf"))});
    tl.fromTo("#resph", {{ scale: 0, opacity: 0, rotation: -8 }}, {{ scale: 1, opacity: 1, rotation: -3, duration: 0.42, ease: "back.out(1.8)" }}, {r(at("pf", 0.7))});
{pop("#resph .v", r(at("pf", 1.15)))}
    blurOut("#resph", {sd});
''', sd)

# ---- 3 TEST 2: AMMONIA TEST
sd = SCENES[2][2]; r = lambda t: rel("amm", t)
cs, bs, js = section_card("s2", 2, "AMMONIA", 0.0)
files["amm"] = scene_file("amm", EXTRA_CSS + cs + f'''
    #s2n {{ font-size: 124px; }}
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
    label("#l-sam2", 0.35, {r(at("a2"))});
    blurOut("#s2", {r(at("a2"))});
    label("#l-r1", {r(at("a2", 0.05))}, {r(at("a3"))});
    label("#l-r2", {r(at("a3", 0.05))}, {r(at("a4"))});
    label("#l-gnc2", {r(at("a4", 0.05))}, {r(at("a5"))});
    label("#l-bnd2", {r(at("a5", 0.1))}, {r(at("af"))});
    tl.fromTo("#resam", {{ scale: 0, opacity: 0, rotation: -8 }}, {{ scale: 1, opacity: 1, rotation: -3, duration: 0.42, ease: "back.out(1.8)" }}, {r(at("af", 0.7))});
{pop("#resam .v", r(at("af", 1.15)))}
    blurOut("#resam", {sd});
''', sd)

# ---- 4 OUTRO: recap card, pump tip, CTA
sd = SCENES[3][2]; r = lambda t: rel("outro", t)
BOOKMARK = '<svg viewBox="0 0 100 100" style="width:62px;height:62px;vertical-align:-12px;margin-right:12px"><path d="M24 10 H76 V92 L50 72 L24 92Z" fill="#FFE066" stroke="#0b0b0b" stroke-width="6" stroke-linejoin="round"/></svg>'
c3, b3 = title2("ct", "SAVE VIDEO NI", "UNTUK RUJUKAN", TT + 30, 76, 68, "aq", rot=-3)
files["outro"] = scene_file("outro", EXTRA_CSS + c3 + f'''
    #recap {{ top: {TT}px; }}
    #recap .h {{ color: {NEON}; font-weight: 900; font-size: 44px; letter-spacing: .08em; padding-bottom: 12px; }}
    #ct1 svg {{ display: inline-block; }}
    #fol {{ left: 0; top: {TT + 300}px; width: {W}px; text-align: center; }}
    #fol span {{ display: inline-block; background: #fff; color: #0b0b0b; font-weight: 900; font-size: 36px; padding: 10px 24px; border-radius: 16px; line-height: 1.25; text-align: center;
                 box-shadow: 0 8px 26px rgba(0,0,0,.35); white-space: nowrap; }}
''', f'''
    <div id="recap" class="card">
      <div class="h">KEPUTUSAN UJIAN AIR</div>
      <div id="rw1" class="row"><span>pH</span><b>{PH_READ}</b></div>
      <div id="rw2" class="row"><span>AMMONIA</span><b>{AMM_READ} mg/L</b></div>
    </div>
{lbl("l-pam", "JANGAN LUPA PAM UDARA", 110, TT + 30, "font-size:46px")}
{lbl("l-oks", "OKSIGEN CUKUP, IKAN AKTIF", 110, TT + 110, "font-size:38px")}
{b3}
    <div id="fol" class="ab"><span>FOLLOW UNTUK TIPS<br>KOLAM SETERUSNYA</span></div>
''', f'''
    tl.fromTo("#recap", {{ y: -70, opacity: 0, scale: 0.88 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.6)" }}, 0.1);
    tl.fromTo("#rw1", {{ x: -80, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, 0.45);
    tl.fromTo("#rw2", {{ x: -80, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, 0.7);
    blurOut("#recap", {r(at("o3"))});
    label("#l-pam", {r(at("o3", 0.25))}, {r(at("o5"))});
    label("#l-oks", {r(at("o3", 0.7))}, {r(at("o5"))});
    wipeIn("#ct1", {r(at("o5", 0.1))}, 0.3);
    wipeIn("#ct2", {r(at("o5", 0.35))}, 0.32);
    tl.fromTo("#fol span", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2)" }}, {r(at("o5", 0.7))});
{pop("#ct2", r(at("o5", 1.4)))}
''', sd)

# ---------------------------------------------------------------- audio tags
MAN = json.load(open(f"{PROJ}/assets/sfx/manifest.json"))
SFX.sort(key=lambda s: s[1])
SFX_MAX = {"whoosh-cinematic": 1.3, "impact-bass-1": 1.6, "impact-bass-2": 1.6, "sparkle": 1.2, "chime": 1.6, "notification": 1.4}
audio_tags = [f'      <audio id="sfx{i:02d}-{n}" class="clip" src="assets/sfx/{n}.mp3" data-start="{st}" '
              f'data-duration="{min(MAN[n]["duration"], SFX_MAX.get(n, 9), q(TOTAL - st))}" data-volume="{vol}" data-track-index="{9 + i % 4}"></audio>'
              for i, (n, st, vol) in enumerate(SFX)]
bgm_tag = (f'      <audio id="bgm" class="clip" src="assets/bgm.wav" data-timeline-role="music" data-start="0" '
           f'data-duration="{TOTAL}" data-volume="0.5" data-fade-out="0.8" data-track-index="8"></audio>') if os.path.exists(f"{PROJ}/assets/bgm.wav") else ""

hosts = []
for sid, st, du, kind in SCENES:
    hosts.append(f'''      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html"
        data-start="{st}" data-duration="{du}" data-track-index="1" data-track-kind="{kind}"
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
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}"
      data-width="{W}" data-height="{H}">
      <!-- FOOTAGE: jump-cut edit of assets/footage.mp4 + slow-mo / 2x / freeze clips -->
{chr(10).join(vids)}
      <div id="flash"></div>
      <!-- OVERLAYS (graphics) -->
{chr(10).join(hosts)}
      <!-- MUSIC -->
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
open(f"{PROJ}/index.html", "w").write(INDEX)
for k, v in files.items():
    open(f"{PROJ}/compositions/{k}.html", "w").write(v)

with open(f"{PROJ}/EDL.md", "w") as f:
    f.write(f"# Edit decision list\n\nTotal: {TOTAL:.2f}s (source 63.25s, 1 clip, no speech)\n\n| # | Out | Source | Shot |\n|---|---|---|---|\n")
    notes = {"h1": "Hook: ikan berebut makan", "h2": "Hook: titisan reagen pH (slow-mo 0.5x)", "p1": "TEST 1 pH: ambil sampel",
             "p2": "Tabung berisi sampel", "p3": "Titis reagen pH", "p4": "Goncang, merah → kuning (2x)", "p5": "Banding kad pH",
             "pf": "Freeze + zoom kad, bulat 6.4", "a1": "TEST 2 Ammonia: pipet sampel", "a2": "Reagen 1", "a3": "Reagen 2",
             "a4": "Goncang (2x)", "a5": "Banding kad ammonia", "af": "Freeze + zoom kad, bulat 0.1–0.2", "o1": "Ikan + rumusan keputusan",
             "o2": "Ikan berenang", "o3": "Pam udara", "o4": "Setup kolam", "o5": "Ikan + CTA"}
    srcdur = {"drop_slow.mp4": (11.95, 0.5), "ph_shake_2x.mp4": (14.05, 2), "amm_shake_2x.mp4": (34.0, 2),
              "ph_freeze.mp4": (20.6, 0), "amm_freeze.mp4": (39.2, 0)}
    for i, (sid, src, ms, os_, od, aud) in enumerate(timeline):
        if src:
            a, sp = srcdur[src]
            s_txt = f"{a:.2f} (freeze)" if sp == 0 else f"{a:.2f}–{a + od * sp:.2f} ({'0.5x' if sp < 1 else '2x'})"
        else:
            s_txt = f"{ms:.2f}–{ms + od:.2f}"
        f.write(f"| {i+1} | {os_:.2f}–{os_+od:.2f} | {s_txt} | {notes[sid]} |\n")
print("TOTAL", TOTAL, "segs", len(timeline), "sfx", len(SFX))
