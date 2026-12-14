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
        ["warna", 36.42, 36.88], ["ceria", 36.88, 37.16], ["kan?", 37.16, 37.36]]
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
         "adjust": {"exposure": 0.04, "contrast": 0.07, "highlights": -0.14, "shadows": 0.12,
                    "whites": 0.02, "blacks": -0.03, "temperature": 0.05, "tint": 0.02,
                    "vibrance": 0.06, "saturation": 0.04},
         "details": {"vignette": 0.12}}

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

# ---- SFX plan  (name, file, time, volume)
SFX = []
def sfx(name, t, vol=0.55, ms=0.0):
    SFX.append((name, t, vol, ms))
sfx("impact-bass-1", 0.03, 0.55)
sfx("whoosh-short", at("p1") - 0.06, 0.32)
sfx("pop", at("p3", 0.52), 0.42)            # ABANG chip
sfx("pop", at("p3", 1.62), 0.42)            # ADIK chip
sfx("glitch-3", at("p4", 0.75), 0.22)       # mak's towel too
sfx("whoosh-cinematic", at("rev") - 0.35, 0.42)
sfx("sparkle", at("rev", 1.65), 0.4)        # cantik
sfx("whoosh", at("kar") - 0.05, 0.3)
sfx("pop", at("kar", 3.15), 0.42)           # beg kuning chip
sfx("ping", at("suka", 1.3), 0.35)         # suka stamp
sfx("whoosh-short", at("saiz") - 0.05, 0.3)
sfx("click-soft", src_at(50.16) - 0.05, 0.5)  # 70
sfx("click-soft", src_at(51.0) - 0.05, 0.5)  # 140
sfx("pop", at("mak", 0.08), 0.42)
sfx("whoosh-short", at("broll") - 0.04, 0.3)
sfx("pop", at("ben2", 0.6), 0.4)
sfx("pop", at("ben2", 2.75), 0.4)
sfx("pop", at("ben2", 4.8), 0.4)
sfx("sparkle", at("lipat", 3.1), 0.32)
sfx("riser", at("cta1") - 1.6, 0.28)
sfx("impact-bass-2", at("cta1"), 0.42)
sfx("click", at("cta3", 0.7), 0.55)
sfx("pop", at("cta3", 1.6), 0.38)
sfx("chime", at("cta4", 0.9), 0.3)

MAN = json.load(open(f"{PROJ}/assets/sfx/manifest.json"))
audio_tags = []
for i, (n, tt, vol, ms) in enumerate(SFX):
    audio_tags.append(f'      <audio id="sfx{i:02d}-{n}" class="clip" src="assets/sfx/{n}.mp3" data-start="{q(max(tt,0))}" data-duration="{min(MAN[n]['duration'], q(TOTAL - max(tt,0)))}" '
                      f'data-volume="{vol}" data-track-index="9"></audio>')

# ---- scene hosts (overlay graphics)
SCENES = []  # (id, start, dur)
def scene(sid, start, dur, kind="graphics"):
    SCENES.append((sid, q(start), q(dur), kind))

scene("hook-title", 0, at("p1"))
scene("pain-chips", at("p1"), at("rev") - at("p1"))
scene("reveal", at("rev") - 0.2, at("kar") - at("rev") + 0.2)
scene("kartun", at("kar"), at("saiz") - at("kar"))
scene("size", at("saiz"), at("demo") - at("saiz") + 0.45)
scene("body", at("demo"), at("ben1") - at("demo"))
scene("benefit", at("ben1"), at("cta1") - at("ben1"))
scene("cta", at("cta1"), TOTAL - at("cta1"))
scene("captions", 0, TOTAL, "captions")
scene("progress", 0, TOTAL)

hosts = []
for i, (sid, st, du, kind) in enumerate(SCENES):
    track = 2 if kind == "captions" else (3 if sid == "progress" else 1)
    z = 60 if kind == "captions" else (70 if sid == "progress" else 50)
    hosts.append(f'''      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html"
        data-start="{st}" data-duration="{du}" data-track-index="{track}" data-track-kind="{kind}"
        data-width="{W}" data-height="{H}" style="z-index:{z}"></div>''')

INDEX = f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
      .cam, .pz {{ position: absolute; inset: 0; transform-origin: 50% 40%; }}
      .cam video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #flash {{ position: absolute; inset: 0; background: #fff8ea; opacity: 0; z-index: 40; pointer-events: none; }}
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
      // flash on the reveal cut and the CTA cut
      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 0.85, duration: 0.08, ease: "power2.in" }}, {q(at("rev") - 0.08)});
      tl.to("#flash", {{ opacity: 0, duration: 0.35, ease: "power2.out" }}, {q(at("rev") + 0.02)});
      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 0.7, duration: 0.07, ease: "power2.in", immediateRender: false }}, {q(at("cta1") - 0.07)});
      tl.to("#flash", {{ opacity: 0, duration: 0.3, ease: "power2.out" }}, {q(at("cta1") + 0.02)});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''

# ---------------------------------------------------------------- scene helper
def scene_file(sid, css, body, js, dur):
    return f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; font-family: {FONT}; }}
    .stk {{ position: absolute; left: 120px; width: 768px; text-align: center; }}
    .stk.lo {{ width: 660px; }}
    .word {{ display: inline-block; }}
    .out {{ color: #fff; -webkit-text-stroke: 10px #111; paint-order: stroke fill; }}
    .chip {{ display: inline-block; padding: 18px 34px; border-radius: 999px; font-weight: 900; font-size: 46px;
             letter-spacing: .01em; box-shadow: 0 10px 0 rgba(0,0,0,.28); }}
{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    tl.set({{}}, {{}}, {dur});
    window.__timelines["{sid}"] = tl;
  </script>
</template>
'''

def rel(sid, t):  # absolute -> scene local
    st = next(s[1] for s in SCENES if s[0] == sid)
    return q(t - st)

files = {}

# ---- hook title: "TUALA ASYIK TERTUKAR?"
sd = SCENES[0][2]
files["hook-title"] = scene_file("hook-title", f'''
    #h-wrap {{ top: 360px; }}
    #h-l1, #h-l2 {{ display:block; font-weight: 900; line-height: .98; text-transform: uppercase; }}
    #h-l1 {{ font-size: 82px; }}
    #h-l2 {{ font-size: 92px; color: {YEL}; }}
    #h-tag {{ position:absolute; top: 296px; left: 120px; width:768px; text-align:center; }}
    #h-tag span {{ background: {PINK}; color:#fff; font-size: 34px; padding: 8px 22px; border-radius: 12px;
                   font-weight: 800; display:inline-block; transform: rotate(-3deg); }}
''', f'''
    <div id="h-tag"><span id="h-tagi">MAK-MAK, RELATE TAK?</span></div>
    <div id="h-wrap" class="stk">
      <span id="h-l1" class="out"><span class="word" id="hw1">TUALA</span> <span class="word" id="hw2">ASYIK</span></span>
      <span id="h-l2" class="out"><span class="word" id="hw3">TERTUKAR?</span></span>
    </div>
''', f'''
    tl.fromTo("#hw1", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "expo.out" }}, 0.05);
    tl.fromTo("#hw2", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "expo.out" }}, 0.22);
    tl.fromTo("#hw3", {{ scale: 2.6, opacity: 0, rotation: -6 }}, {{ scale: 1, opacity: 1, rotation: -2, duration: 0.34, ease: "back.out(1.6)" }}, 0.42);
    tl.fromTo("#h-tagi", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power4.out" }}, 0.9);
    tl.to("#hw3", {{ x: -8, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }}, {rel("hook-title", src_at(3.1))});
    tl.to("#h-wrap, #h-tag", {{ opacity: 0, scale: 0.9, filter: "blur(8px)", duration: 0.2, ease: "power3.in" }}, {q(sd - 0.22)});
''', sd)

# ---- pain chips
sd = SCENES[1][2]
r = lambda t: rel("pain-chips", t)
files["pain-chips"] = scene_file("pain-chips", f'''
    #pc-q {{ top: 330px; }}
    #pc-q span {{ font-size: 64px; font-weight: 900; }}
    #pc-row {{ top: 360px; display:flex; justify-content:center; align-items:center; gap: 26px; }}
    #pc-a {{ background: {BLUE}; color:#fff; }}
    #pc-b {{ background: {PINK}; color:#fff; }}
    #pc-sw {{ width: 100px; height: 100px; }}
    #pc-mak {{ top: 380px; }}
    #pc-mak .chip {{ background: {YEL}; color:#111; font-size: 46px; transform: rotate(-3deg); }}
''', f'''
    <div id="pc-q" class="stk"><span class="out">ANAK RAMAI<br/>DEKAT RUMAH?</span></div>
    <div id="pc-row" class="stk">
      <span id="pc-a" class="chip">ABANG</span>
      <svg id="pc-sw" viewBox="0 0 100 100"><g fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">
        <path d="M20 38 H78 L64 24"/><path d="M80 62 H22 L36 76"/></g></svg>
      <span id="pc-b" class="chip">ADIK</span>
    </div>
    <div id="pc-mak" class="stk"><span class="chip" id="pc-maki">TUALA MAK PUN KENA!</span></div>
''', f'''
    tl.fromTo("#pc-q", {{ opacity: 0, filter: "blur(10px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.2, ease: "power4.out" }}, 0.1);
    tl.to("#pc-q", {{ opacity: 0, y: -30, duration: 0.18, ease: "power3.in" }}, {r(at("p3")) - 0.2});
    tl.fromTo("#pc-a", {{ scale: 0, rotation: -12 }}, {{ scale: 1, rotation: -4, duration: 0.4, ease: "back.out(2)" }}, {r(at("p3", 0.52))});
    tl.fromTo("#pc-sw", {{ opacity: 0, rotation: -180 }}, {{ opacity: 1, rotation: 0, duration: 0.5, ease: "power3.out" }}, {r(at("p3", 1.0))});
    tl.fromTo("#pc-b", {{ scale: 0, rotation: 12 }}, {{ scale: 1, rotation: 4, duration: 0.4, ease: "back.out(2)" }}, {r(at("p3", 1.62))});
    tl.to("#pc-sw", {{ rotation: 360, duration: 0.9, ease: "power2.inOut" }}, {r(at("p3", 2.4))});
    tl.to("#pc-row", {{ opacity: 0, scale: 0.8, duration: 0.18, ease: "power3.in" }}, {r(at("p4")) - 0.18});
    tl.fromTo("#pc-maki", {{ scale: 2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "expo.out" }}, {r(at("p4", 0.75))});
    tl.to("#pc-mak", {{ opacity: 0, duration: 0.15, ease: "power2.in" }}, {q(sd - 0.18)});
''', sd)

# ---- reveal
sd = SCENES[2][2]
r = lambda t: rel("reveal", t)
files["reveal"] = scene_file("reveal", f'''
    #rv-k {{ top: 300px; }}
    #rv-k span {{ font-size: 38px; font-weight: 800; color:#fff; background:#111; padding: 10px 26px; border-radius: 12px; display:inline-block; }}
    #rv-t {{ top: 358px; }}
    #rv-t span {{ font-size: 92px; font-weight: 900; line-height: .95; }}
    #rv-t .y {{ color: {YEL}; }}
    .spk {{ position:absolute; width: 70px; height: 70px; }}
''', f'''
    <div id="rv-k" class="stk"><span id="rv-ki">SOLUSINYA</span></div>
    <div id="rv-t" class="stk"><span class="out" id="rv-ti">TUALA<br/><span class="y">KARTUN</span></span></div>
    <svg id="sp1" class="spk" style="left:150px;top:330px" viewBox="0 0 100 100"><path d="M50 0 L60 40 L100 50 L60 60 L50 100 L40 60 L0 50 L40 40Z" fill="{YEL}"/></svg>
    <svg id="sp2" class="spk" style="left:790px;top:470px" viewBox="0 0 100 100"><path d="M50 0 L60 40 L100 50 L60 60 L50 100 L40 60 L0 50 L40 40Z" fill="#fff"/></svg>
''', f'''
    tl.fromTo("#rv-ki", {{ y: 40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power4.out" }}, 0.25);
    tl.fromTo("#rv-ti", {{ scale: 0.4, opacity: 0, filter: "blur(12px)" }}, {{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.32);
    tl.fromTo("#sp1, #sp2", {{ scale: 0, rotation: 0 }}, {{ scale: 1, rotation: 90, duration: 0.5, ease: "back.out(2)", stagger: 0.1 }}, {r(at("rev", 1.65))});
    tl.to("#sp1, #sp2", {{ scale: 0, duration: 0.25, ease: "power3.in" }}, {r(at("rev", 2.6))});
    tl.to("#rv-k, #rv-t", {{ opacity: 0, y: -40, duration: 0.2, ease: "power3.in" }}, {q(sd - 0.22)});
''', sd)

# ---- kartun + beg kuning
sd = SCENES[3][2]
r = lambda t: rel("kartun", t)
BAG = f'''<svg viewBox="0 0 100 100" class="bag"><path d="M18 34 H82 L76 92 H24Z" fill="{YEL}" stroke="#111" stroke-width="6" stroke-linejoin="round"/>
<path d="M34 40 V28 a16 16 0 0 1 32 0 V40" fill="none" stroke="#111" stroke-width="6" stroke-linecap="round"/></svg>'''
files["kartun"] = scene_file("kartun", f'''
    #k-t {{ top: 340px; }}
    #k-t span {{ font-size: 70px; font-weight: 900; line-height: 1; }}
    #k-bag {{ top: 380px; }}
    #k-bagi {{ display:inline-flex; align-items:center; gap: 18px; background:#111; color:#fff; padding: 18px 36px 18px 22px;
               border-radius: 999px; font-weight: 900; font-size: 40px; box-shadow: 0 10px 0 rgba(0,0,0,.25); }}
    #k-bagi .bag {{ width: 70px; height: 70px; }}
    #k-bagi b {{ color: {YEL}; }}
    #k-suka {{ top: 380px; }}
    #k-sukai {{ display:inline-block; border: 10px solid {PINK}; color: {PINK}; background: rgba(255,255,255,.92);
                font-weight: 900; font-size: 52px; padding: 6px 26px; border-radius: 20px; }}
''', f'''
    <div id="k-t" class="stk"><span class="out" id="k-ti">BANYAK LAGI<br/>KARAKTER LAIN!</span></div>
    <div id="k-bag" class="stk"><span id="k-bagi">{BAG}<span>PILIH DI <b>BEG KUNING</b></span></span></div>
    <div id="k-suka" class="stk"><span id="k-sukai">ANAK CONFIRM SUKA!</span></div>
''', f'''
    tl.fromTo("#k-ti", {{ opacity: 0, filter: "blur(10px)", scale: 1.15 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.3, ease: "power4.out" }}, 0.4);
    tl.to("#k-t", {{ opacity: 0, y: -30, duration: 0.18, ease: "power3.in" }}, {r(at("kar", 2.9))});
    tl.fromTo("#k-bagi", {{ scale: 0, rotation: -8 }}, {{ scale: 1, rotation: 0, duration: 0.42, ease: "back.out(1.8)" }}, {r(at("kar", 3.15))});
    tl.to("#k-bag", {{ opacity: 0, scale: 0.85, duration: 0.18, ease: "power3.in" }}, {r(at("suka")) - 0.05});
    tl.fromTo("#k-sukai", {{ scale: 2.4, opacity: 0, rotation: 0 }}, {{ scale: 1, opacity: 1, rotation: -6, duration: 0.25, ease: "power4.in" }}, {r(at("suka", 1.05))});
    tl.to("#k-suka", {{ opacity: 0, duration: 0.15, ease: "power2.in" }}, {q(sd - 0.18)});
''', sd)

# ---- size: 70 x 140 cm with dimension lines
sd = SCENES[4][2]
r = lambda t: rel("size", t)
files["size"] = scene_file("size", f'''
    #s-t {{ top: 300px; }}
    #s-t span {{ font-size: 82px; font-weight: 900; }}
    #s-t .y {{ color: {YEL}; }}
    #s-dim {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; }}
    #s-num {{ top: 400px; }}
    #s-num span {{ font-size: 88px; font-weight: 900; color: {YEL}; }}
    #s-mak {{ top: 390px; }}
    #s-mak .chip {{ background: {PINK}; color:#fff; font-size: 40px; transform: rotate(-3deg); }}
''', f'''
    <svg id="s-dim" viewBox="0 0 {W} {H}" data-layout-ignore>
      <g stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round">
        <line id="s-hl" x1="150" y1="830" x2="930" y2="830"/>
        <line x1="150" y1="805" x2="150" y2="855" id="s-hl1"/><line x1="930" y1="805" x2="930" y2="855" id="s-hl2"/>
        <line id="s-vl" x1="980" y1="880" x2="980" y2="1700"/>
        <line x1="955" y1="880" x2="1005" y2="880" id="s-vl1"/><line x1="955" y1="1700" x2="1005" y2="1700" id="s-vl2"/>
      </g>
    </svg>
    <div id="s-t" class="stk"><span class="out" id="s-ti">SAIZ <span class="y">BESAR!</span></span></div>
    <div id="s-num" class="stk"><span class="out"><span id="s-a">0</span> × <span id="s-b">0</span> cm</span></div>
    <div id="s-mak" class="stk"><span class="chip" id="s-maki">MAK-MAK PUN BOLEH PAKAI</span></div>
''', f'''
    tl.fromTo("#s-ti", {{ scale: 1.8, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "expo.out" }}, {r(src_at(48.3))});
    tl.fromTo("#s-hl", {{ attr: {{ x2: 150 }} }}, {{ attr: {{ x2: 930 }}, duration: 0.5, ease: "power3.out" }}, {r(src_at(49.6))});
    tl.fromTo("#s-hl1, #s-hl2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1 }}, {r(src_at(49.6))});
    tl.fromTo("#s-vl", {{ attr: {{ y2: 880 }} }}, {{ attr: {{ y2: 1700 }}, duration: 0.6, ease: "power3.out" }}, {r(src_at(50.5))});
    tl.fromTo("#s-vl1, #s-vl2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1 }}, {r(src_at(50.5))});
    tl.fromTo("#s-num", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power4.out" }}, {r(src_at(49.6))});
    const n = {{ a: 0, b: 0 }};
    tl.fromTo(n, {{ a: 0 }}, {{ a: 70, duration: 0.5, ease: "power2.out", onUpdate: () => {{ document.querySelector("#s-a").textContent = Math.round(n.a); }} }}, {r(src_at(49.66))});
    tl.fromTo(n, {{ b: 0 }}, {{ b: 140, duration: 0.6, ease: "power2.out", onUpdate: () => {{ document.querySelector("#s-b").textContent = Math.round(n.b); }} }}, {r(src_at(50.56))});
    tl.to("#s-t, #s-num, #s-dim", {{ opacity: 0, duration: 0.18, ease: "power2.in" }}, {r(at("mak")) - 0.18});
    tl.fromTo("#s-maki", {{ scale: 0, rotation: -12 }}, {{ scale: 1, rotation: -3, duration: 0.4, ease: "back.out(1.8)" }}, {r(at("mak", 0.08))});
    tl.to("#s-mak", {{ opacity: 0, duration: 0.15 }}, {q(sd - 0.18)});
''', sd)

# ---- body: atas dada -> lutut
sd = SCENES[5][2]
r = lambda t: rel("body", t)
files["body"] = scene_file("body", f'''
    #b-q {{ top: 340px; }}
    #b-q span {{ font-size: 76px; font-weight: 900; }}
    #b-br {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; }}
    .lbl {{ position:absolute; left: 120px; font-weight: 900; font-size: 38px; color:#111; background:{YEL};
            padding: 8px 24px; border-radius: 12px; }}
    #b-d {{ top: 850px; }}
    #b-l {{ top: 1150px; }}
''', f'''
    <div id="b-q" class="stk"><span class="out" id="b-qi">NAMPAK TAK?</span></div>
    <svg id="b-br" viewBox="0 0 {W} {H}" data-layout-ignore>
      <path id="b-path" d="M560 880 C 520 880, 510 880, 510 920 L 510 1560 C 510 1600, 520 1600, 560 1600"
        fill="none" stroke="{YEL}" stroke-width="10" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>
    </svg>
    <div id="b-d" class="lbl">ATAS DADA</div>
    <div id="b-l" class="lbl">↓ SAMPAI LUTUT</div>
''', f'''
    tl.fromTo("#b-qi", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.28, ease: "expo.out" }}, 0.5);
    tl.to("#b-q", {{ opacity: 0, duration: 0.18 }}, {r(src_at(58.0))});
    tl.fromTo("#b-d", {{ x: 60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power4.out" }}, {r(src_at(59.8))});
    tl.fromTo("#b-path", {{ attr: {{ "stroke-dashoffset": 1.1 }} }}, {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 1.4, ease: "power2.inOut" }}, {r(src_at(60.3))});
    tl.fromTo("#b-l", {{ x: 60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power4.out" }}, {r(src_at(61.5))});
    tl.to("#b-d, #b-l, #b-br", {{ opacity: 0, duration: 0.2 }}, {q(sd - 0.25)});
''', sd)

# ---- benefits checklist
sd = SCENES[6][2]
r = lambda t: rel("benefit", t)
items = [("TUALA SENDIRI", at("ben2", 0.6)), ("TAK TERTUKAR", at("ben2", 2.75)), ("TAK BEREBUT", at("ben2", 4.8))]
lis = "\n".join(f'      <div class="it" id="bi{i}"><span class="ck">✓</span>{t}</div>' for i, (t, _) in enumerate(items))
js = "\n".join(f'    tl.fromTo("#bi{i}", {{ x: -80, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "back.out(1.6)" }}, {r(tt)});' for i, (_, tt) in enumerate(items))
files["benefit"] = scene_file("benefit", f'''
    #bn {{ position:absolute; left: 130px; top: 296px; display:flex; flex-direction:column; align-items:flex-start; gap: 14px; }}
    .it {{ display:flex; align-items:center; gap: 22px; background: rgba(255,255,255,.95); color:#111; font-weight:900;
           font-size: 40px; padding: 10px 28px 10px 12px; border-radius: 20px; box-shadow: 0 10px 0 rgba(0,0,0,.22); }}
    .ck {{ width: 56px; height: 56px; border-radius: 50%; background: #12924A; color:#fff; display:flex; align-items:center;
           justify-content:center; font-size: 48px; }}
    #lp {{ top: 340px; }}
    #lp span {{ font-size: 70px; font-weight: 900; line-height: 1.02; }}
    #lp .y {{ color: {YEL}; }}
''', f'''
    <div id="bn">
{lis}
    </div>
    <div id="lp" class="stk"><span class="out" id="lpi">CORAK CANTIK<br/><span class="y">SENANG NAMPAK!</span></span></div>
''', js + f'''
    tl.to("#bn", {{ opacity: 0, x: -60, duration: 0.2, ease: "power3.in" }}, {r(at("lipat")) - 0.05});
    tl.fromTo("#lpi", {{ opacity: 0, filter: "blur(10px)", scale: 1.2 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.3, ease: "power4.out" }}, {r(at("lipat", 1.7))});
    tl.to("#lp", {{ opacity: 0, duration: 0.18 }}, {q(sd - 0.2)});
''', sd)

# ---- CTA
sd = SCENES[7][2]
r = lambda t: rel("cta", t)
files["cta"] = scene_file("cta", f'''
    #c-t {{ top: 300px; }}
    #c-t span {{ font-size: 82px; font-weight: 900; line-height: 1; }}
    #c-t .y {{ color: {YEL}; }}
    #c-btn {{ top: 960px; }}
    #c-btni {{ display:inline-flex; align-items:center; gap: 20px; background: {YEL}; color:#111; font-weight:900; font-size: 48px;
               padding: 20px 40px 20px 24px; border-radius: 999px; box-shadow: 0 12px 0 #b38f00, 0 20px 40px rgba(0,0,0,.35); }}
    #c-btni .bag {{ width: 76px; height: 76px; }}
    #c-arrow {{ position:absolute; left: 90px; top: 960px; width: 200px; height: 260px; }}
    #c-price {{ top: 478px; }}
    #c-pricei {{ display:inline-block; background:#111; color:#fff; font-weight:900; font-size: 42px; padding: 12px 30px; line-height: 1.15;
                 border-radius: 16px; transform: rotate(-2deg); }}
    #c-pricei b {{ color: {YEL}; }}
''', f'''
    <div id="c-t" class="stk"><span class="out" id="c-ti">NAK TUALA<br/><span class="y">KARTUN?</span></span></div>
    <div id="c-btn" class="stk lo"><span id="c-btni">{BAG}GRAB SEKARANG</span></div>
    <div id="c-price" class="stk"><span id="c-pricei">TENGOK HARGA<br/>DI <b>BEG KUNING</b></span></div>
''', f'''
    tl.fromTo("#c-ti", {{ scale: 1.8, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.32, ease: "expo.out" }}, 0.05);
    tl.fromTo("#c-btni", {{ y: 160, opacity: 0, scale: 0.7 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.5)" }}, {r(at("cta3", 0.1))});
    tl.to("#c-btni", {{ scale: 0.92, duration: 0.08, ease: "power2.in" }}, {r(at("cta3", 0.7))});
    tl.to("#c-btni", {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {r(at("cta3", 0.78))});
    tl.fromTo("#c-pricei", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power4.out" }}, {r(at("cta3", 1.6))});
    tl.to("#c-btni", {{ scale: 1.06, duration: 0.18, ease: "power2.out" }}, {r(at("cta4", 0.9))});
    tl.to("#c-btni", {{ scale: 1, duration: 0.3, ease: "power2.out" }}, {r(at("cta4", 1.08))});
''', sd)

# ---- progress bar (top, decorative)
files["progress"] = scene_file("progress", f'''
    #pg {{ position:absolute; left:0; top:0; width:{W}px; height:10px; background: rgba(255,255,255,.25); }}
    #pgf {{ width: 100%; height: 100%; background: {YEL}; transform-origin: 0 50%; }}
''', '''    <div id="pg" data-layout-ignore><div id="pgf"></div></div>''', f'''
    tl.fromTo("#pgf", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {TOTAL}, ease: "none" }}, 0);
''', TOTAL)

# ---- captions
cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    gs = g[0]["start"]; ge = g[-1]["end"]
    nxt = groups[gi + 1][0]["start"] if gi + 1 < len(groups) else TOTAL
    ge = q(min(max(ge + 0.12, gs + 0.45), nxt - 0.02))
    spans = []
    for wi, w in enumerate(g):
        k = clean(w["text"]) in KEY
        spans.append(f'<span class="cw{" k" if k else ""}" id="c{gi}w{wi}">{html.escape(w["text"].upper().rstrip(".,"))}</span>')
    cap_html.append(f'    <div class="cg" id="cg{gi}">{" ".join(spans)}</div>')
    cap_js.append(f'    tl.fromTo("#cg{gi}", {{ opacity: 0, scale: 0.86, y: 14 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.12, ease: "back.out(2)" }}, {max(q(gs - 0.04), 0)});')
    for wi, w in enumerate(g):
        if clean(w["text"]) in KEY:
            cap_js.append(f'    tl.fromTo("#c{gi}w{wi}", {{ scale: 1 }}, {{ scale: 1.14, duration: 0.1, ease: "power2.out" }}, {w["start"]});')
            cap_js.append(f'    tl.to("#c{gi}w{wi}", {{ scale: 1, duration: 0.18, ease: "power2.out" }}, {q(w["start"] + 0.1)});')
    cap_js.append(f'    tl.to("#cg{gi}", {{ opacity: 0, duration: 0.07, ease: "power2.in" }}, {q(ge - 0.1)});')
    cap_js.append(f'    tl.set("#cg{gi}", {{ opacity: 0, visibility: "hidden" }}, {ge});')

files["captions"] = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cg {{ position: absolute; left: 120px; width: 660px; bottom: 430px; text-align: center; opacity: 0; overflow: visible;
           font-family: {FONT}; font-weight: 900; font-size: 48px; line-height: 1.12; }}
    .cw {{ display: inline-block; color: #fff; -webkit-text-stroke: 8px #000; paint-order: stroke fill;
           text-shadow: 0 4px 10px rgba(0,0,0,.45); }}
    .cw.k {{ color: {YEL}; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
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
