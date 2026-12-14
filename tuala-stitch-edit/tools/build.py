"""Generate the HyperFrames project for the Stitch towel edit.

Source cut list -> output timeline, captions, overlays, SFX.
Run: python3 -I build.py <project_dir> <transcript.json>
"""
import json, sys, os, re, html

PROJ, TRANSCRIPT = sys.argv[1], sys.argv[2]
W, H = 1080, 1920

# ---------------------------------------------------------------- cut list
# (id, src_in, src_out, rate, framing)  framing: (scale, x, y) of the camera wrapper
SEGS = [
    ("hook",  0.80,  4.60, 1.0),   # Tak adalah tuala anak dengan mak asyik tertukar korang
    ("p1",   15.72, 18.45, 1.0),   # Korang yang mana ada anak ramai dekat rumah
    ("p2",   19.15, 20.80, 1.0),   # mesti asyik tertukar tuala kan?
    ("p3",   20.80, 24.30, 1.0),   # Kadang-kadang abang pakai tuala, adik-adik pakai tuala abang
    ("p4",   24.70, 27.25, 1.0),   # Kadang-kadang tuala kita pun dia pakai juga
    ("rev",  33.98, 37.40, 1.0),   # Yang ni korang, boleh dapatkan tuala cantik, warna ceria kan
    ("kar",  37.40, 42.48, 1.0),   # banyak lagi karakter kartun ... beg kuning
    ("suka", 43.85, 46.75, 1.0),   # Tunjuk dekat anak-anak, confirm anak-anak suka tau
    ("saiz", 46.80, 52.30, 1.0),   # saiz besar ... 70 x 140 cm
    ("mak",  53.05, 54.62, 1.0),   # Mak-mak pun boleh pakai
    ("demo", 55.85, 58.95, 1.0),   # Nampak tak korang? Kalau kita pakai dekat atas ni kan?
    ("dada", 59.65, 62.35, 1.0),   # Atas dada, sampai dekat lutut
    ("broll",63.00, 67.00, 2.0),   # silent demo, 2x
    ("ben1", 69.05, 70.45, 1.0),   # Yang ni korang, bila
    ("ben2", 70.98, 77.70, 1.0),   # anak-anak dah ada tuala sendiri ... berebut-rebut
    ("lipat",78.15, 84.95, 1.0),   # lipat ... colour striking
    ("cta1", 85.45, 87.30, 1.0),   # Mak-mak yang mana nak dapatkan tuala?
    ("cta2", 87.88, 89.90, 1.0),   # Tuala kartun macam ni kan?
    ("cta3", 90.35, 93.45, 1.0),   # Pergi grab laju-laju dekat beg kuning
    ("cta4", 93.85, 95.45, 1.0),   # Tengok korang dapat harga berapa
]
FPS = 30
def q(t):  # snap to frame grid
    return round(round(t * FPS) / FPS, 4)

timeline = []  # (id, out_start, out_dur, src_in, src_out, rate)
t = 0.0
for sid, a, b, r in SEGS:
    dur = q((b - a) / r)
    timeline.append((sid, q(t), dur, a, b, r))
    t = q(t + dur)
TOTAL = q(t)
SEG = {s[0]: s for s in timeline}

def out_time(src):
    """map a source time to output time (first segment that contains it)."""
    for sid, os_, od, a, b, r in timeline:
        if a - 1e-6 <= src <= b + 1e-6:
            return q(os_ + (src - a) / r)
    return None

def at(sid, off=0.0):
    return q(SEG[sid][1] + off)

def src_at(src):
    v = out_time(src)
    assert v is not None, src
    return v

# ---------------------------------------------------------------- words
FIX = {"kurang": "korang", "ialah": "adalah"}
raw = []
for s in json.load(open(TRANSCRIPT)):
    for w in s["words"]:
        raw.append([w["w"].strip(), w["s"], w["e"]])
# re-transcribed retake 33.98-37.4 (whisper merged it in the full pass)
raw = [w for w in raw if not (31.0 < w[1] < 37.3)]
raw += [["Yang", 33.98, 34.10], ["ni", 34.10, 34.24], ["korang,", 34.24, 34.54], ["boleh", 34.54, 34.70],
        ["dapatkan", 34.70, 35.18], ["tuala", 35.18, 35.62], ["cantik,", 35.62, 36.42],
        ["warna", 36.42, 36.88], ["striking", 36.88, 37.16], ["kan?", 37.16, 37.36]]
raw.sort(key=lambda w: w[1])
# merge hyphen halves ("Kadang" + "-kadang")
words = []
for w in raw:
    if w[0].startswith("-") and words:
        words[-1][0] += w[0]; words[-1][2] = w[2]
    else:
        words.append(list(w))
for w in words:
    base = re.sub(r"[^\w-]", "", w[0]).lower()
    if base in FIX:
        w[0] = w[0].lower().replace(base, FIX[base])
    if w[0] == "x": w[0] = "×"
    if w[0] == "cm.": w[0] = "cm"

# place each word on the output timeline (by midpoint)
placed = []
for txt, s, e in words:
    best = None
    for seg in timeline:
        if seg[0] == "broll":
            continue
        ov = min(e, seg[4]) - max(s, seg[3])
        if ov > 0 and (ov >= 0.1 or ov >= 0.5 * (e - s) or seg[3] < e <= seg[4]) and (best is None or ov > best[0]):
            best = (ov, seg)
    if best:
        sid, os_, od, a, b, r = best[1]
        ws = os_ + (max(s, a) - a) / r
        we = os_ + (min(e, b) - a) / r
        placed.append({"text": txt, "start": q(ws), "end": q(max(we, ws + 0.08)), "seg": sid})

KEY = {"tertukar", "tuala", "ramai", "abang", "adik-adik", "cantik", "ceria", "karakter", "kartun", "beg",
       "kuning", "suka", "besar", "70", "×", "140", "cm", "mak-mak", "dada", "lutut", "sendiri",
       "berebut-rebut", "corak", "striking-striking", "grab", "laju-laju", "harga", "berapa", "kita"}

def clean(t):
    return re.sub(r"[^\w×-]", "", t).lower()

# group: 2-4 words, break on punctuation, pause >= .15s, segment change
groups, cur = [], []
for i, w in enumerate(placed):
    cur.append(w)
    nxt = placed[i + 1] if i + 1 < len(placed) else None
    brk = (nxt is None or nxt["seg"] != w["seg"] or nxt["start"] - w["end"] >= 0.15
           or re.search(r"[.,?!]$", w["text"]) or len(cur) >= 3)
    if brk:
        groups.append(cur); cur = []

# ---------------------------------------------------------------- shared css
FONT = "'Montserrat', sans-serif"
YEL = "#FFD400"
PINK = "#E6007E"
BLUE = "#1E8BFF"

# ---------------------------------------------------------------- index.html
cam_moves = {
    # id: list of (time_offset_in_seg, scale, ease, dur, y)  first entry is the start state
    "hook":  [(0, 1.32, None, 0, 0), (0.0, 1.0, "expo.out", 0.75, 0), (2.25, 1.12, "power3.out", 0.25, 0)],
    "p1":    [(0, 1.0, None, 0, 0), (0.0, 1.06, "none", 2.7, 0)],
    "p2":    [(0, 1.22, None, 0, 0), (0.75, 1.3, "power3.out", 0.2, 0)],
    "p3":    [(0, 1.0, None, 0, 0), (1.55, 1.14, "power3.out", 0.22, 0)],
    "p4":    [(0, 1.2, None, 0, 0), (0.0, 1.26, "none", 2.5, 0)],
    "rev":   [(0, 1.45, None, 0, 0), (0.0, 1.0, "expo.out", 0.6, 0), (1.65, 1.1, "power3.out", 0.25, 0)],
    "kar":   [(0, 1.0, None, 0, 0), (0.0, 1.07, "none", 5.0, 0)],
    "suka":  [(0, 1.18, None, 0, 0), (1.3, 1.28, "power3.out", 0.2, 0)],
    "saiz":  [(0, 1.0, None, 0, 0), (3.85, 1.12, "power3.out", 0.22, 0)],
    "mak":   [(0, 1.2, None, 0, 0), (0.0, 1.26, "none", 1.5, 0)],
    "demo":  [(0, 1.0, None, 0, 0), (0.0, 1.05, "none", 3.0, 0)],
    "dada":  [(0, 1.0, None, 0, 0)],
    "broll": [(0, 1.12, None, 0, 0), (0.0, 1.0, "power2.inOut", 2.0, 0)],
    "ben1":  [(0, 1.18, None, 0, 0)],
    "ben2":  [(0, 1.0, None, 0, 0), (0.0, 1.06, "none", 6.7, 0)],
    "lipat": [(0, 1.15, None, 0, 0), (3.0, 1.0, "power3.out", 0.3, 0), (5.25, 1.12, "power3.out", 0.22, 0)],
    "cta1":  [(0, 1.0, None, 0, 0), (1.0, 1.1, "power3.out", 0.25, 0)],
    "cta2":  [(0, 1.22, None, 0, 0), (0.0, 1.3, "none", 2.0, 0)],
    "cta3":  [(0, 1.0, None, 0, 0), (0.0, 1.06, "none", 3.1, 0), (0.7, 1.12, "power3.out", 0.2, 0)],
    "cta4":  [(0, 1.2, None, 0, 0), (0.9, 1.3, "power3.out", 0.25, 0)],
}

GRADE = {"preset": "skin-soft", "intensity": 0.6,
         "adjust": {"exposure": -0.03, "contrast": 0.14, "highlights": -0.16, "shadows": 0.04,
                    "whites": 0.0, "blacks": -0.08, "temperature": 0.02, "tint": 0.02,
                    "vibrance": 0.06, "saturation": -0.02},
         "details": {"vignette": 0.24}}

vids, cams_js = [], []
for i, (sid, os_, od, a, b, r) in enumerate(timeline):
    audio_attr = 'muted' if sid == "broll" else 'data-has-audio="true"'
    rate_attr = f' data-playback-rate="{r}"' if r != 1 else ""
    vids.append(f'''      <div id="cam-{sid}" class="cam" style="z-index:{i + 1}"><div id="pz-{sid}" class="pz">
        <video id="v-{sid}" class="clip src" src="assets/footage.mp4" playsinline {audio_attr}
          data-start="{os_}" data-duration="{od}" data-media-start="{a}"{rate_attr} data-track-index="0"
          data-color-grading='{json.dumps(GRADE)}'></video>
      </div></div>''')
    moves = cam_moves[sid]
    s0 = moves[0][1]
    cams_js.append(f'      tl.set("#cam-{sid}", {{ scale: {s0} }}, {os_});')
    base = s0
    for off, sc, ease, d, y in moves[1:]:
        if ease == "power3.out" and d <= 0.3:   # punch-in on the inner layer
            cams_js.append(f'      tl.fromTo("#pz-{sid}", {{ scale: 1 }}, {{ scale: {round(sc / base, 3)}, duration: {d}, ease: "{ease}", immediateRender: false }}, {q(os_ + off)});')
        else:
            cams_js.append(f'      tl.to("#cam-{sid}", {{ scale: {sc}, duration: {d}, ease: "{ease}" }}, {q(os_ + off)});')
            base = sc

# ================================================================ v2: reference style
# Reference: one-word white captions, minimal premium graphics that track the product
# (angled wipe text, glowing blue neon lines, typed white label boxes, dashed rings,
# icon + big white word, round badge, promo card), white flash + red colour wash.
NEON = "#3DA9FF"

def T(src):  # source second -> output second
    return src_at(src)

# ---- SFX plan  (name, time, volume)
SFX = []
def sfx(name, t, vol=0.5):
    SFX.append((name, t, vol))
sfx("impact-bass-1", 0.03, 0.5)
sfx("whoosh-short", 0.30, 0.28)                    # title wipe
sfx("key-press", T(17.38), 0.45)                   # ANAK RAMAI label
sfx("key-press", T(19.86), 0.45)                   # ASYIK TERTUKAR label
sfx("key-press", T(21.32), 0.45)                   # ABANG
sfx("key-press", T(22.42), 0.45)                   # ADIK
sfx("whoosh-short", T(23.38), 0.25)                # neon swap arc
sfx("glitch-3", T(25.44), 0.2)                     # mak's towel too
sfx("whoosh-cinematic", at("rev") - 0.35, 0.4)     # white flash cut
sfx("sparkle", at("rev", 0.3), 0.32)               # icon + TUALA KARTUN
sfx("whoosh", T(38.64) - 0.05, 0.26)               # BANYAK KARAKTER wipe
sfx("key-press", T(41.88), 0.45)                   # BEG KUNING label
sfx("pop", T(45.6), 0.4)                           # ANAK SUKA badge
sfx("whoosh-short", T(48.3) - 0.05, 0.26)          # SAIZ BESAR
sfx("whoosh-short", T(49.66), 0.22)                # 70 line
sfx("key-press", T(49.9), 0.45)
sfx("whoosh-short", T(50.56), 0.22)                # 140 line
sfx("key-press", T(50.9), 0.45)
sfx("key-press", at("mak", 0.05), 0.45)            # MAK-MAK label
sfx("key-press", T(59.8), 0.45)                    # ATAS DADA
sfx("whoosh-short", T(60.3), 0.22)                 # neon bracket
sfx("key-press", T(61.5), 0.45)                    # SAMPAI LUTUT
sfx("whoosh-short", at("broll") - 0.04, 0.26)
sfx("pop", T(72.44), 0.36)                         # TUALA SENDIRI
sfx("pop", T(74.0), 0.36)                          # TAK TERTUKAR
sfx("pop", T(76.04), 0.36)                         # TAK BEREBUT
sfx("whoosh", T(81.32) - 0.05, 0.24)               # CORAK CANTIK wipe
sfx("sparkle", T(83.78), 0.28)                     # WARNA STRIKING
sfx("riser", at("cta1") - 1.6, 0.24)
sfx("impact-bass-2", at("cta1"), 0.4)              # red wash
sfx("pop", T(88.44), 0.38)                         # WAJIB ADA badge
sfx("notification", at("cta3", 0.15), 0.3)         # promo card
sfx("key-press", at("cta3", 2.0), 0.45)            # TENGOK HARGA label
sfx("chime", at("cta4", 0.6), 0.26)

MAN = json.load(open(f"{PROJ}/assets/sfx/manifest.json"))
audio_tags = []
for i, (n, tt, vol) in enumerate(SFX):
    st = q(max(tt, 0))
    audio_tags.append(f'      <audio id="sfx{i:02d}-{n}" class="clip" src="assets/sfx/{n}.mp3" data-start="{st}" '
                      f'data-duration="{min(MAN[n]["duration"], q(TOTAL - st))}" data-volume="{vol}" data-track-index="9"></audio>')

# ---- scene hosts
SCENES = []
def scene(sid, start, dur, kind="graphics"):
    SCENES.append((sid, q(start), q(dur), kind))
scene("hook-title", 0, at("p1"))
scene("pain", at("p1"), at("rev") - at("p1"))
scene("reveal", at("rev") - 0.2, at("kar") - at("rev") + 0.2)
scene("kartun", at("kar"), at("saiz") - at("kar"))
scene("size", at("saiz"), at("demo") - at("saiz") + 0.45)
scene("body", at("demo"), at("ben1") - at("demo"))
scene("benefit", at("ben1"), at("cta1") - at("ben1"))
scene("cta", at("cta1") - 0.2, TOTAL - at("cta1") + 0.2)
scene("captions", 0, TOTAL, "captions")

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
    <title>Tuala kartun</title>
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
      <!-- FOOTAGE: jump-cut edit, every clip is a trim of assets/footage.mp4 -->
{chr(10).join(vids)}
      <div id="flash"></div>
      <!-- OVERLAYS (graphics) + CAPTIONS -->
{chr(10).join(hosts)}
      <!-- SFX -->
{chr(10).join(audio_tags)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      // camera: punch-ins / zoom-outs on wrappers (never on the <video>)
{chr(10).join(cams_js)}
      // white flash into the reveal
      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, ease: "power2.in" }}, {q(at("rev") - 0.1)});
      tl.to("#flash", {{ opacity: 0, duration: 0.4, ease: "power2.out" }}, {q(at("rev") + 0.02)});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''

# ---------------------------------------------------------------- scene helper
BASE_CSS = f'''
    #root {{ position: absolute; inset: 0; pointer-events: none; font-family: {FONT}; }}
    .ab {{ position: absolute; }}
    .lbl {{ position: absolute; background: #fff; color: #0b0b0b; font-weight: 800; font-size: 34px; letter-spacing: .03em;
            padding: 6px 16px 5px; line-height: 1.15; white-space: nowrap; box-shadow: 0 6px 22px rgba(0,0,0,.35); }}
    .big {{ color: #fff; font-weight: 900; letter-spacing: -.01em; line-height: .98; text-transform: uppercase;
            text-shadow: 0 4px 26px rgba(0,0,0,.55), 0 1px 3px rgba(0,0,0,.6); }}
    .blu {{ color: #5BB6FF; -webkit-text-stroke: 2px #0a2c6e; paint-order: stroke fill;
            text-shadow: 0 3px 10px rgba(0,0,0,.85), 0 0 22px rgba(61,169,255,.75), 0 0 46px rgba(30,107,255,.5); }}
    .neon {{ filter: drop-shadow(0 0 6px {NEON}) drop-shadow(0 0 16px #1E6BFF); }}
    .ctr {{ position: absolute; left: 120px; width: 768px; text-align: center; }}
    .wipe {{ display: inline-block; }}
'''
TYPE_JS = '''
    const typeIn = (sel, t, dur) => {
      const el = document.querySelector(sel); const txt = el.dataset.txt; const o = { n: 0 };
      tl.fromTo(o, { n: 0 }, { n: txt.length, duration: dur, ease: "none", immediateRender: false,
        onUpdate: () => { el.textContent = txt.slice(0, Math.round(o.n)) || "\\u00a0"; } }, t);
    };
    const label = (sel, t, out) => {
      tl.fromTo(sel, { opacity: 0, scaleX: 0.2 }, { opacity: 1, scaleX: 1, duration: 0.14, ease: "power3.out", transformOrigin: "0% 50%" }, t);
      typeIn(sel, t + 0.06, Math.min(0.45, 0.035 * document.querySelector(sel).dataset.txt.length));
      if (out !== undefined) tl.to(sel, { opacity: 0, filter: "blur(6px)", duration: 0.16, ease: "power2.in" }, out - 0.16);
    };
    const wipeIn = (sel, t, dur) => tl.fromTo(sel, { clipPath: "inset(-20% 100% -20% 0%)" },
      { clipPath: "inset(-20% -15% -20% -15%)", duration: dur || 0.4, ease: "power3.out" }, t);
    const draw = (sel, t, dur) => tl.fromTo(sel, { attr: { "stroke-dashoffset": 1.1 } },
      { attr: { "stroke-dashoffset": 0 }, duration: dur || 0.5, ease: "power2.inOut" }, t);
    const blurOut = (sel, t) => tl.to(sel, { opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }, t - 0.18);
'''
def scene_file(sid, css, body, js, dur):
    return f'''<template>
  <style>{BASE_CSS}{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});{TYPE_JS}
{js}
    tl.set({{}}, {{}}, {dur});
    window.__timelines["{sid}"] = tl;
  </script>
</template>
'''

def rel(sid, t):
    st = next(s[1] for s in SCENES if s[0] == sid)
    return q(t - st)

def lbl(id_, txt, x, y, extra=""):
    return f'    <div id="{id_}" class="lbl" data-txt="{txt}" style="left:{x}px;top:{y}px;{extra}">&nbsp;</div>'

def neon_path(id_, d, w=8):
    return (f'<path id="{id_}" d="{d}" fill="none" stroke="{NEON}" stroke-width="{w}" stroke-linecap="round" '
            f'pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>')

SVG_OPEN = f'<svg class="ab neon" style="left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}" data-layout-ignore>'
STAR = f'<svg viewBox="0 0 100 100"><path d="M50 2 L61 39 L98 50 L61 61 L50 98 L39 61 L2 50 L39 39Z" fill="{NEON}"/></svg>'
CHECK = f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="none" stroke="{NEON}" stroke-width="8"/><path d="M28 52 L44 67 L73 35" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BAG = '<svg viewBox="0 0 100 100" style="width:34px;height:34px;vertical-align:-5px;margin-right:8px"><path d="M18 34 H82 L76 92 H24Z" fill="#FFD400" stroke="#0b0b0b" stroke-width="7" stroke-linejoin="round"/><path d="M34 40 V28 a16 16 0 0 1 32 0 V40" fill="none" stroke="#0b0b0b" stroke-width="7" stroke-linecap="round"/></svg>'

def badge(id_, l1, l2, cx, cy, r=130):
    return f'''    <div id="{id_}" class="ab" style="left:{cx - r}px;top:{cy - r}px;width:{2*r}px;height:{2*r}px">
      <svg id="{id_}-ring" class="ab neon" style="left:0;top:0" width="{2*r}" height="{2*r}" viewBox="0 0 200 200">
        <circle cx="100" cy="100" r="92" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="10 9"/>
        <circle cx="100" cy="100" r="78" fill="rgba(10,14,24,.55)" stroke="{NEON}" stroke-width="4"/></svg>
      <div class="ab big" style="left:0;top:0;width:{2*r}px;height:{2*r}px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:{int(r*0.3)}px;line-height:1.02">
        <span>{l1}</span><span class="blu">{l2}</span></div>
    </div>'''

def badge_js(id_, t, out=None):
    s = (f'    tl.fromTo("#{id_}", {{ scale: 0, rotation: -40, opacity: 0 }}, {{ scale: 1, rotation: 0, opacity: 1, duration: 0.45, ease: "back.out(1.7)" }}, {t});\n'
         f'    tl.fromTo("#{id_}-ring", {{ rotation: 0 }}, {{ rotation: 120, duration: 2.4, ease: "none" }}, {t});')
    if out is not None:
        s += f'\n    blurOut("#{id_}", {out});'
    return s

files = {}

# ---- hook: angled wipe title + neon arc (like "TARIK JE!")
sd = SCENES[0][2]
files["hook-title"] = scene_file("hook-title", f'''
    #ht {{ left: 120px; top: 300px; width: 768px; transform: rotate(-8deg); transform-origin: 50% 50%; text-align: center; }}
    #ht1 {{ font-size: 86px; }} #ht2 {{ font-size: 104px; }}
''', f'''
    <div id="ht" class="ab">
      <div><span id="ht1" class="wipe big">TUALA ASYIK</span></div>
      <div><span id="ht2" class="wipe big blu">TERTUKAR?</span></div>
    </div>
    {SVG_OPEN}{neon_path("harc", "M150 620 C 330 560, 700 520, 900 380", 9)}</svg>
''', f'''
    wipeIn("#ht1", 0.12, 0.38);
    wipeIn("#ht2", 0.42, 0.42);
    draw("#harc", 0.5, 0.55);
    tl.to("#harc", {{ attr: {{ "stroke-dashoffset": -1.1 }}, duration: 0.5, ease: "power2.in" }}, {q(sd - 0.75)});
    blurOut("#ht", {sd});
''', sd)

# ---- pain: typed labels, neon swap arc
sd = SCENES[1][2]; r = lambda t: rel("pain", t)
files["pain"] = scene_file("pain", "", f'''
{lbl("l-ramai", "ANAK RAMAI?", 170, 1010)}
{lbl("l-tukar", "ASYIK TERTUKAR", 170, 1010)}
{lbl("l-abang", "ABANG", 150, 930)}
{lbl("l-adik", "ADIK", 560, 1100)}
    {SVG_OPEN}{neon_path("swap", "M300 1000 C 420 1010, 520 1030, 580 1090", 7)}{neon_path("swap2", "M560 1160 C 450 1160, 330 1110, 270 1000", 7)}</svg>
{lbl("l-mak", "TUALA MAK PUN KENA!", 170, 1010)}
''', f'''
    label("#l-ramai", {r(T(17.38))}, {r(at("p2"))});
    label("#l-tukar", {r(T(19.86))}, {r(at("p3"))});
    label("#l-abang", {r(T(21.32))}, {r(at("p4"))});
    label("#l-adik", {r(T(22.42))}, {r(at("p4"))});
    draw("#swap", {r(T(23.3))}, 0.4);
    draw("#swap2", {r(T(23.55))}, 0.4);
    tl.to("#swap, #swap2", {{ opacity: 0, duration: 0.16 }}, {r(at("p4")) - 0.16});
    label("#l-mak", {r(T(25.44))}, {sd});
''', sd)

# ---- reveal: icon + big white word + dashed ring round the towel (like "SEMUA DEVICE")
sd = SCENES[2][2]; r = lambda t: rel("reveal", t)
files["reveal"] = scene_file("reveal", f'''
    #rv-ic {{ left: 490px; top: 290px; width: 100px; height: 100px; }}
    #rv-t {{ top: 400px; font-size: 96px; }}
''', f'''
    <div id="rv-ic" class="ab neon">{STAR}</div>
    <div id="rv-t" class="ctr big">TUALA <span class="blu">KARTUN</span></div>
    <svg id="rv-ring" class="ab" style="left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}" data-layout-ignore>
      <ellipse cx="560" cy="1220" rx="400" ry="560" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="18 16"
        stroke-linecap="round"/></svg>
''', f'''
    tl.fromTo("#rv-ic", {{ scale: 0, rotation: -90, opacity: 0 }}, {{ scale: 1, rotation: 0, opacity: 1, duration: 0.5, ease: "back.out(1.8)" }}, 0.32);
    tl.fromTo("#rv-t", {{ opacity: 0, filter: "blur(14px)", scale: 1.12 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.32, ease: "power4.out" }}, 0.4);
    tl.fromTo("#rv-ring", {{ opacity: 0, scale: 0.85, rotation: -8 }}, {{ opacity: 0.9, scale: 1, rotation: 0, duration: 0.6, ease: "power3.out", transformOrigin: "560px 1220px" }}, 0.5);
    tl.to("#rv-ring", {{ rotation: 6, duration: {q(sd - 1.2)}, ease: "none", transformOrigin: "560px 1220px" }}, 1.1);
    tl.to("#rv-ic", {{ scale: 1.15, duration: 0.15, ease: "power2.out" }}, {r(T(36.88))});
    tl.to("#rv-ic", {{ scale: 1, duration: 0.25, ease: "power2.out" }}, {r(T(36.88)) + 0.15});
    blurOut("#rv-ic, #rv-t, #rv-ring", {sd});
''', sd)

# ---- kartun: angled wipe text, BEG KUNING label, ANAK SUKA badge
sd = SCENES[3][2]; r = lambda t: rel("kartun", t)
files["kartun"] = scene_file("kartun", f'''
    #kt {{ left: 120px; top: 292px; width: 768px; transform: rotate(-6deg); text-align: center; }}
    #kt1 {{ font-size: 66px; }} #kt2 {{ font-size: 78px; }}
''', f'''
    <div id="kt" class="ab">
      <div><span id="kt1" class="wipe big">BANYAK LAGI</span></div>
      <div><span id="kt2" class="wipe big blu">KARAKTER</span></div>
    </div>
    {SVG_OPEN}{neon_path("kul", "M170 500 C 380 490, 620 450, 860 390", 7)}</svg>
    <div id="l-beg" class="lbl" data-txt="BEG KUNING" style="left:170px;top:1010px;padding-left:12px">&nbsp;</div>
    <div id="l-begi" class="ab" style="left:118px;top:1012px;width:46px;height:46px">{BAG.replace('style="width:34px;height:34px;vertical-align:-5px;margin-right:8px"', 'style="width:46px;height:46px"')}</div>
{badge("bsuka", "ANAK", "SUKA!", 600, 1020, 140)}
''', f'''
    wipeIn("#kt1", {r(T(38.3))}, 0.36);
    wipeIn("#kt2", {r(T(38.64))}, 0.4);
    draw("#kul", {r(T(38.8))}, 0.5);
    blurOut("#kt, #kul", {r(T(41.6))});
    label("#l-beg", {r(T(41.88))}, {r(at("suka"))});
    tl.fromTo("#l-begi", {{ scale: 0, rotation: -30 }}, {{ scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2)" }}, {r(T(41.88))});
    blurOut("#l-begi", {r(at("suka"))});
{badge_js("bsuka", r(T(45.6)), sd)}
''', sd)

# ---- size: glowing dimension lines + typed labels
sd = SCENES[4][2]; r = lambda t: rel("size", t)
files["size"] = scene_file("size", f'''
    #st {{ top: 300px; font-size: 88px; }}
''', f'''
    <div id="st" class="ctr big">SAIZ <span class="blu">BESAR</span></div>
    {SVG_OPEN}
      {neon_path("dh", "M170 860 L 900 860", 7)}{neon_path("dv", "M960 900 L 960 1720", 7)}
      <g id="dticks" stroke="{NEON}" stroke-width="7" stroke-linecap="round"><line x1="170" y1="835" x2="170" y2="885"/><line x1="900" y1="835" x2="900" y2="885"/>
      <line x1="935" y1="900" x2="985" y2="900"/><line x1="935" y1="1720" x2="985" y2="1720"/></g></svg>
{lbl("l70", "70 CM", 455, 790)}
{lbl("l140", "140 CM", 600, 1180)}
{lbl("l-mak", "MAK-MAK PUN BOLEH PAKAI", 170, 1010)}
''', f'''
    tl.fromTo("#st", {{ opacity: 0, filter: "blur(12px)", y: 20 }}, {{ opacity: 1, filter: "blur(0px)", y: 0, duration: 0.3, ease: "power4.out" }}, {r(T(48.3))});
    tl.fromTo("#dticks", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {r(T(49.66))});
    draw("#dh", {r(T(49.66))}, 0.45);
    label("#l70", {r(T(49.9))});
    draw("#dv", {r(T(50.56))}, 0.55);
    label("#l140", {r(T(50.9))});
    blurOut("#st, #dh, #dv, #dticks, #l70, #l140", {r(at("mak"))});
    label("#l-mak", {r(at("mak", 0.05))}, {sd});
''', sd)

# ---- body: neon bracket chest -> knee
sd = SCENES[5][2]; r = lambda t: rel("body", t)
files["body"] = scene_file("body", "", f'''
    {SVG_OPEN}{neon_path("br", "M560 880 C 520 880, 510 880, 510 920 L 510 1560 C 510 1600, 520 1600, 560 1600", 8)}</svg>
{lbl("l-dada", "ATAS DADA", 130, 850)}
{lbl("l-lutut", "SAMPAI LUTUT", 130, 1150)}
''', f'''
    label("#l-dada", {r(T(59.8))});
    draw("#br", {r(T(60.3))}, 1.2);
    label("#l-lutut", {r(T(61.5))});
    blurOut("#l-dada, #l-lutut, #br", {sd});
''', sd)

# ---- benefits: icon + big white word, one at a time; then CORAK CANTIK / WARNA STRIKING
sd = SCENES[6][2]; r = lambda t: rel("benefit", t)
bens = [("TUALA", "SENDIRI", T(72.44), T(74.0)), ("TAK", "TERTUKAR", T(74.0), T(76.04)), ("TAK", "BEREBUT", T(76.04), at("lipat"))]
b_html = "\n".join(f'    <div id="bt{i}" class="ctr big" style="top:300px;font-size:64px;display:flex;align-items:center;justify-content:center;gap:16px"><span class="neon" style="display:inline-block;width:72px;height:72px">{CHECK}</span><span>{a} <span class="blu">{b}</span></span></div>' for i, (a, b, _, _) in enumerate(bens))
b_js = "\n".join(
    f'    tl.fromTo("#bt{i}", {{ opacity: 0, filter: "blur(14px)", scale: 1.1 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.26, ease: "power4.out" }}, {r(s)});\n'
    f'    blurOut("#bt{i}", {r(e)});' for i, (_, _, s, e) in enumerate(bens))
files["benefit"] = scene_file("benefit", f'''
    #bic {{ left: 494px; top: 392px; width: 92px; height: 92px; }}
    #ct {{ left: 120px; top: 296px; width: 768px; transform: rotate(-6deg); text-align: center; white-space: nowrap; }}
    #ct1 {{ font-size: 62px; }} #ct2 {{ font-size: 70px; }}
''', f'''
{b_html}
    <div id="ct" class="ab">
      <div><span id="ct1" class="wipe big">CORAK CANTIK</span></div>
      <div><span id="ct2" class="wipe big blu">WARNA STRIKING</span></div>
    </div>
    {SVG_OPEN}{neon_path("carc", "M150 500 C 360 490, 640 450, 880 380", 8)}</svg>
''', f'''
{b_js}
    wipeIn("#ct1", {r(T(81.32))}, 0.38);
    wipeIn("#ct2", {r(T(83.78))}, 0.42);
    draw("#carc", {r(T(83.9))}, 0.5);
    blurOut("#ct, #carc", {sd});
''', sd)

# ---- CTA: red colour wash, WAJIB ADA badge, promo card, typed price label
sd = SCENES[7][2]; r = lambda t: rel("cta", t)
files["cta"] = scene_file("cta", f'''
    #wash {{ left: 0; top: 0; width: {W}px; height: {H}px;
             background: linear-gradient(90deg, rgba(255,40,30,0) 0%, rgba(230,20,20,.85) 30%, rgba(255,60,40,.9) 55%, rgba(255,40,30,0) 100%);
             mix-blend-mode: screen; }}
    #ctt {{ top: 300px; font-size: 84px; }}
    #card {{ left: 130px; top: 930px; width: 650px; height: 230px; border-radius: 34px; background: rgba(255,255,255,.96);
             box-shadow: 0 18px 50px rgba(0,0,0,.45); display: flex; align-items: center; gap: 22px; padding: 16px; }}
    #card img {{ width: 196px; height: 198px; object-fit: cover; border-radius: 22px; }}
    #card .ttl {{ font-weight: 900; font-size: 46px; color: #0b0b0b; line-height: 1; }}
    #card .sub {{ font-weight: 700; font-size: 30px; color: #4b4f58; margin-top: 8px; }}
    #card .pill {{ display: inline-flex; align-items: center; margin-top: 14px; background: #0b0b0b; color: #FFD400; font-weight: 900;
                   font-size: 28px; padding: 8px 18px; border-radius: 999px; }}
    #tag {{ left: 108px; top: 902px; background: #E8202A; color: #fff; font-weight: 900; font-size: 28px; padding: 6px 14px;
            border-radius: 12px; transform: rotate(-6deg); }}
''', f'''
    <div id="wash" class="ab" data-layout-ignore></div>
    <div id="ctt" class="ctr big">NAK TUALA <span class="blu">KARTUN?</span></div>
{badge("bwajib", "WAJIB", "ADA!", 600, 1030, 140)}
    <div id="card" class="ab">
      <img src="assets/towel-thumb.jpg" alt="" />
      <div><div class="ttl">TUALA<br/>KARTUN</div><div class="sub">70 × 140 cm</div>
        <div class="pill">{BAG}BEG KUNING</div></div>
    </div>
    <div id="tag" class="ab">PILIH CORAK</div>
{lbl("l-harga", "TENGOK HARGA SEKARANG", 170, 1185)}
''', f'''
    tl.fromTo("#wash", {{ x: -{W} }}, {{ x: {W}, duration: 0.55, ease: "power2.inOut" }}, 0.0);
    tl.fromTo("#ctt", {{ opacity: 0, filter: "blur(14px)", scale: 1.12 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.3, ease: "power4.out" }}, 0.32);
{badge_js("bwajib", r(T(88.44)), r(at("cta3")))}
    tl.fromTo("#card", {{ y: 120, opacity: 0, scale: 0.85 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.5)" }}, {r(at("cta3", 0.12))});
    tl.fromTo("#tag", {{ scale: 0, rotation: -30 }}, {{ scale: 1, rotation: -6, duration: 0.3, ease: "back.out(2.2)" }}, {r(at("cta3", 0.45))});
    label("#l-harga", {r(at("cta3", 2.0))});
    tl.to("#card", {{ scale: 1.04, duration: 0.16, ease: "power2.out" }}, {r(T(94.46))});
    tl.to("#card", {{ scale: 1, duration: 0.3, ease: "power2.out" }}, {r(T(94.46)) + 0.16});
''', sd)

# ---- captions: one word at a time, small white, ~69% down (like the reference)
cap_html, cap_js = [], []
words1 = placed
for i, w in enumerate(words1):
    s0 = w["start"]
    nxt = words1[i + 1]["start"] if i + 1 < len(words1) else TOTAL
    e0 = q(min(nxt, max(w["end"] + 0.25, s0 + 0.2), TOTAL))
    if e0 - s0 < 0.08:
        e0 = q(s0 + 0.08)
    txt = html.escape(w["text"].upper().strip(".,?!"))
    cap_html.append(f'    <div class="cw" id="cw{i}">{txt}</div>')
    cap_js.append(f'    tl.fromTo("#cw{i}", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.05, ease: "power2.out" }}, {max(q(s0 - 0.02), 0)});')
    cap_js.append(f'    tl.set("#cw{i}", {{ opacity: 0, visibility: "hidden" }}, {e0});')

files["captions"] = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cw {{ position: absolute; left: 120px; width: 660px; top: 1310px; text-align: center; opacity: 0;
           font-family: {FONT}; font-weight: 800; font-size: 40px; letter-spacing: .04em; color: #fff;
           text-shadow: 0 2px 6px rgba(0,0,0,.75), 0 0 18px rgba(0,0,0,.35); }}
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

# ---------------------------------------------------------------- write
os.makedirs(f"{PROJ}/compositions", exist_ok=True)
open(f"{PROJ}/index.html", "w").write(INDEX)
for k, v in files.items():
    open(f"{PROJ}/compositions/{k}.html", "w").write(v)

# edit decision list for the person
with open(f"{PROJ}/EDL.md", "w") as f:
    f.write(f"# Edit decision list\n\nTotal: {TOTAL:.2f}s (source 95.6s)\n\n| # | Out | Source | Rate | Line |\n|---|---|---|---|---|\n")
    for i, (sid, os_, od, a, b, rr) in enumerate(timeline):
        line = " ".join(w["text"] for w in placed if w["seg"] == sid) or "(b-roll, tanpa suara)"
        f.write(f"| {i+1} | {os_:.2f}–{os_+od:.2f} | {a:.2f}–{b:.2f} | {rr}x | {line} |\n")
print("TOTAL", TOTAL, "groups", len(groups), "sfx", len(SFX))
