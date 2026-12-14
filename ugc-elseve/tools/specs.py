"""Edit specs for the two UGC cuts, in the reference style:
one-word captions, in-world neon titles (blue glow + swoosh), white typewriter label boxes,
neon arc labels, glow rings, dashed product circles, check 'WAJIB' label, promo card,
red / white flash transitions, dark contrasty grade, tight VO pacing.
Times are anchors: (beat, word[, nth[, offset]]), ("end", beat), ("beat", beat, sec) or ("_shift", anchor, sec)."""

ACC = "#2F7BFF"      # neon accent (reference: electric blue)
GLOW = "0 0 6px rgba(255,255,255,.55), 0 0 18px rgba(47,123,255,.95), 0 0 42px rgba(47,123,255,.75)"

BASE_CSS = f"""
    .gt {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; }}
    .gt-in {{ position: relative; text-align: center; }}
    .gt-t {{ display: inline-block; font-family: "Montserrat", sans-serif; font-weight: 900; font-style: italic; color: #fff;
             text-transform: uppercase; letter-spacing: -0.01em; line-height: 1; text-shadow: {GLOW}; white-space: nowrap; padding: 0 20px; }}
    .gt-t b {{ color: {ACC}; font-weight: 900; text-shadow: 0 0 10px rgba(47,123,255,.9), 0 0 30px rgba(47,123,255,.7); }}
    .sw {{ position: absolute; left: -6%; width: 112%; height: 90px; bottom: -58px; overflow: visible; filter: drop-shadow(0 0 8px {ACC}) drop-shadow(0 0 18px {ACC}); }}
    .bl {{ position: absolute; display: flex; align-items: center; background: #fff; color: #0b0b0b; font-family: "Inter", sans-serif; font-weight: 800;
           letter-spacing: .02em; line-height: 1; padding: 12px 22px 14px; border-radius: 6px; box-shadow: 0 6px 24px rgba(0,0,0,.45); white-space: nowrap; }}
    .cur {{ display: inline-block; width: 5px; height: 1em; margin-left: 8px; background: #0b0b0b; }}
    .arc {{ position: absolute; left: 0; width: 1080px; height: 300px; overflow: visible; }}
    .arc svg.line {{ position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; filter: drop-shadow(0 0 6px {ACC}) drop-shadow(0 0 16px {ACC}); }}
    .arc .lab {{ position: absolute; left: 0; right: 0; top: 30px; text-align: center; font-family: "Inter", sans-serif; font-weight: 700; color: #fff;
                 font-size: 40px; text-shadow: 0 0 10px rgba(255,255,255,.5), 0 2px 10px rgba(0,0,0,.7); }}
    .arc .ic {{ display: block; margin: 0 auto 8px; width: 40px; height: 40px; }}
    .ring {{ position: absolute; border-radius: 50%; border: 16px solid rgba(47,123,255,.9);
             box-shadow: 0 0 30px rgba(47,123,255,.9), inset 0 0 30px rgba(47,123,255,.8), 0 0 80px rgba(47,123,255,.5); }}
    .ring-ic {{ position: absolute; width: 80px; height: 80px; filter: drop-shadow(0 0 10px #fff); }}
    .dash {{ position: absolute; overflow: visible; }}
    .chk {{ position: absolute; display: flex; align-items: center; }}
    .chk .cc {{ width: 84px; height: 84px; border-radius: 50%; background: rgba(10,20,10,.75); border: 7px solid #3BE07A; box-shadow: 0 0 22px rgba(59,224,122,.9);
                display: flex; align-items: center; justify-content: center; flex: none; }}
    .chk .bx {{ margin-left: -10px; background: #fff; color: #0b0b0b; font-family: "Inter", sans-serif; font-weight: 900; font-size: 50px; line-height: 1;
                padding: 12px 22px 14px 26px; border-radius: 6px; white-space: nowrap; }}
    .promo {{ position: absolute; width: 640px; height: 250px; background: #fff; border-radius: 28px; box-shadow: 0 18px 50px rgba(0,0,0,.5);
              display: flex; align-items: center; gap: 22px; padding: 22px; }}
    .promo img {{ width: 206px; height: 206px; border-radius: 18px; object-fit: cover; flex: none; }}
    .promo .bd {{ position: absolute; left: -16px; top: -24px; background: #E5192C; color: #fff; font-family: "Inter", sans-serif; font-weight: 900; font-size: 32px;
                  padding: 8px 16px; border-radius: 12px; box-shadow: 0 6px 16px rgba(0,0,0,.35); }}
    .promo .t1 {{ font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 50px; line-height: .95; color: #0b0b0b; }}
    .promo .t2 {{ font-family: "Inter", sans-serif; font-weight: 700; font-size: 28px; color: #666; margin-top: 6px; letter-spacing: .08em; }}
    .promo .t3 {{ font-family: "Inter", sans-serif; font-weight: 900; font-size: 36px; color: #D9480F; margin-top: 12px; }}
    .promo .t4 {{ font-family: "Inter", sans-serif; font-weight: 800; font-size: 28px; color: #B50F22; margin-top: 6px; }}
    .fl {{ position: absolute; inset: 0; }}"""

BOLT = '<svg viewBox="0 0 40 40" class="ic"><path d="M23 2 L8 23 H19 L16 38 L32 15 H21 Z" fill="#fff"/></svg>'
DROP = '<svg viewBox="0 0 40 40" class="ic"><path d="M20 3 C27 13 32 19 32 26 a12 12 0 0 1 -24 0 C8 19 13 13 20 3 Z" fill="#fff"/></svg>'
SPARK = '<svg viewBox="0 0 40 40" class="ic"><path d="M20 2 L24 16 L38 20 L24 24 L20 38 L16 24 L2 20 L16 16 Z" fill="#fff"/></svg>'
CHECK = '<svg viewBox="0 0 40 40" width="46" height="46"><path class="tk" d="M9 21 L17 29 L32 12" fill="none" stroke="#3BE07A" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def glow_title(id, start, end, html, top, size=110, rot=-5, ry=-14, swoosh=True):
    sw = ('<svg class="sw" viewBox="0 0 1000 90" preserveAspectRatio="none"><path class="swp" d="M10 70 C 260 20, 620 95, 990 18" fill="none" '
          f'stroke="{ACC}" stroke-width="10" stroke-linecap="round"/></svg>') if swoosh else ""
    js = f"""
    tl.fromTo("#{id} .gt-t", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.32, ease: "power3.out" }}, 0);
    tl.fromTo("#{id}", {{ scale: 1.25, opacity: 0.4 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "expo.out" }}, 0);"""
    if swoosh:
        js += f"""
    tl.fromTo("#{id} .swp", {{ strokeDasharray: 1100, strokeDashoffset: 1100 }}, {{ strokeDashoffset: 0, duration: 0.45, ease: "power2.out" }}, 0.08);"""
    js += f"""
    tl.to("#{id}", {{ opacity: 0, scale: 1.1, filter: "blur(8px)", duration: 0.14, ease: "power2.in" }}, {{DUR}} - 0.15);"""
    return {"id": id, "start": start, "end": end,
            "html": f'<div class="gt" id="{id}" style="top:{top}px"><div class="gt-in" style="transform: perspective(800px) rotateY({ry}deg) rotate({rot}deg)"><span class="gt-t" style="font-size:{size}px">{html}</span>{sw}</div></div>',
            "js": js}


def box_label(id, start, end, text, top, left=None, size=46):
    n = len(text)
    pos = f"left:{left}px" if left is not None else f"left:{int(540 - (n * size * 0.36 + 30))}px"
    js = f"""
    tl.fromTo("#{id}", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: {round(0.045 * n, 3)}, ease: "steps({n})" }}, 0);
    tl.fromTo("#{id} .cur", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.01 }}, {round(0.045 * n + 0.25, 3)});
    tl.to("#{id}", {{ clipPath: "inset(0 0% 0 100%)", duration: 0.14, ease: "power3.in" }}, {{DUR}} - 0.15);"""
    return {"id": id, "start": start, "end": end,
            "html": f'<div class="bl" id="{id}" style="top:{top}px; {pos}; font-size:{size}px">{text}<span class="cur"></span></div>',
            "js": js}


def arc_label(id, start, end, text, top, icon=BOLT, curve=-120):
    js = f"""
    tl.fromTo("#{id} .ap", {{ strokeDasharray: 1300, strokeDashoffset: 1300 }}, {{ strokeDashoffset: 0, duration: 0.5, ease: "power2.inOut" }}, 0);
    tl.fromTo("#{id} .lab", {{ opacity: 0, filter: "blur(8px)", y: 14 }}, {{ opacity: 1, filter: "blur(0px)", y: 0, duration: 0.3, ease: "power3.out" }}, 0.2);
    tl.to("#{id}", {{ opacity: 0, duration: 0.14 }}, {{DUR}} - 0.15);"""
    return {"id": id, "start": start, "end": end,
            "html": f'<div class="arc" id="{id}" style="top:{top}px"><svg class="line" viewBox="0 0 1080 300"><path class="ap" d="M -20 280 Q 540 {curve} 1100 280" fill="none" stroke="{ACC}" stroke-width="9" stroke-linecap="round"/></svg><div class="lab">{icon}{text}</div></div>',
            "js": js}


def glow_ring(id, start, end, text, cx=540, cy=880, r=300, icon=BOLT, size=96):
    d = 2 * r
    js = f"""
    tl.fromTo("#{id} .ring", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "expo.out" }}, 0);
    tl.fromTo("#{id} .ring-ic", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, 0.1);
    tl.fromTo("#{id} .gt-t", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.35, ease: "power3.out" }}, 0.25);
    tl.to("#{id}", {{ opacity: 0, scale: 1.08, duration: 0.15, ease: "power2.in" }}, {{DUR}} - 0.16);"""
    icon_svg = icon.replace('class="ic"', 'class="ring-ic" style="left:%dpx; top:%dpx"' % (cx - 40, cy - r - 120))
    return {"id": id, "start": start, "end": end,
            "html": f'<div id="{id}" style="position:absolute; inset:0"><div class="ring" style="left:{cx - r}px; top:{cy - r}px; width:{d}px; height:{d}px"></div>{icon_svg}'
                    f'<div class="gt" style="top:{cy + int(r * 0.25)}px"><div class="gt-in" style="transform: perspective(800px) rotateY(-12deg) rotate(-4deg)"><span class="gt-t" style="font-size:{size}px">{text}</span></div></div></div>',
            "js": js}


def dashed(id, start, end, cx, cy, rx, ry, extra_html="", extra_js="", arc_only=False):
    w, h = 2 * rx + 40, 2 * ry + 40
    if arc_only:
        shape = f'<path d="M 20 {ry + 20} A {rx} {ry} 0 0 1 {2 * rx + 20} {ry + 20}" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="30 22" stroke-linecap="round"/>'
    else:
        shape = f'<ellipse cx="{rx + 20}" cy="{ry + 20}" rx="{rx}" ry="{ry}" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="30 22" stroke-linecap="round"/>'
    js = f"""
    tl.fromTo("#{id}-d", {{ scale: 0.6, opacity: 0, rotation: -25 }}, {{ scale: 1, opacity: 1, rotation: 0, duration: 0.4, ease: "expo.out" }}, 0);
    tl.fromTo("#{id}-d", {{ rotation: 0 }}, {{ rotation: {12 if arc_only else 28}, duration: {{DUR}} - 0.4, ease: "none", immediateRender: false }}, 0.4);{extra_js}
    tl.to("#{id}", {{ opacity: 0, duration: 0.14 }}, {{DUR}} - 0.15);"""
    return {"id": id, "start": start, "end": end,
            "html": f'<div id="{id}" style="position:absolute; inset:0"><svg id="{id}-d" class="dash" style="left:{cx - rx - 20}px; top:{cy - ry - 20}px; width:{w}px; height:{h}px; filter: drop-shadow(0 0 6px rgba(255,255,255,.7))" viewBox="0 0 {w} {h}">{shape}</svg>{extra_html}</div>',
            "js": js}


def check_label(id, start, end, text, x, y, cx, cy, rx, ry):
    return dashed(id, start, end, cx, cy, rx, ry, arc_only=True,
                  extra_html=f'<div class="chk" id="{id}-c" style="left:{x}px; top:{y}px"><div class="cc">{CHECK}</div><div class="bx" style="transform: rotate(-10deg)">{text}</div></div>',
                  extra_js=f"""
    tl.fromTo("#{id}-c .cc", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.4)" }}, 0.15);
    tl.fromTo("#{id}-c .tk", {{ strokeDasharray: 40, strokeDashoffset: 40 }}, {{ strokeDashoffset: 0, duration: 0.25, ease: "power2.out" }}, 0.35);
    tl.fromTo("#{id}-c .bx", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.3, ease: "power3.out" }}, 0.3);""")


def promo(id, start, end, left, top, badge, t1, t2, t3, t4, rot=-4):
    js = f"""
    tl.fromTo("#{id}", {{ scale: 0.2, opacity: 0, rotation: -20 }}, {{ scale: 1, opacity: 1, rotation: {rot}, duration: 0.42, ease: "back.out(1.8)" }}, 0);
    tl.fromTo("#{id} .bd", {{ scale: 0 }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)" }}, 0.3);
    tl.fromTo("#{id} .t3", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.2, ease: "power3.out" }}, 0.4);
    tl.to("#{id}", {{ scale: 0.6, opacity: 0, duration: 0.15, ease: "power3.in" }}, {{DUR}} - 0.16);"""
    return {"id": id, "start": start, "end": end,
            "html": f'<div class="promo" id="{id}" style="left:{left}px; top:{top}px"><div class="bd">{badge}</div><img src="assets/thumb.jpg" alt=""><div><div class="t1">{t1}</div><div class="t2">{t2}</div><div class="t3">{t3}</div><div class="t4">{t4}</div></div></div>',
            "js": js}


def flash(id, at, color="#E5192C", peak=0.85, dur=0.4):
    return {"id": id, "start": ("_shift", at, -0.04), "end": ("_shift", at, dur), "z": 40,
            "html": f'<div class="fl" id="{id}" data-layout-ignore style="background:{color}"></div>',
            "js": f"""
    tl.fromTo("#{id}", {{ opacity: 0 }}, {{ opacity: {peak}, duration: 0.05, ease: "none" }}, 0);
    tl.to("#{id}", {{ opacity: 0, duration: {round(dur - 0.07, 3)}, ease: "power2.out" }}, 0.06);"""}


def tint(id, start, end, color="#8E0A16", peak=0.6):
    return {"id": id, "start": start, "end": end, "z": 15,
            "html": f'<div class="fl" id="{id}" data-layout-ignore style="background: radial-gradient(ellipse at 50% 45%, rgba(255,255,255,0) 15%, {color} 85%); mix-blend-mode: multiply"></div>',
            "js": f"""
    tl.fromTo("#{id}", {{ opacity: 0 }}, {{ opacity: {peak}, duration: 0.2 }}, 0);
    tl.to("#{id}", {{ opacity: 0, duration: 0.15 }}, {{DUR}} - 0.16);"""}


CAPTION_CSS = """
    .cg { position: absolute; left: 0; right: 0; bottom: 684px; text-align: center; }
    .cg-in { display: inline-block; font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 48px; line-height: 1; color: #fff;
             letter-spacing: .03em; text-shadow: 0 2px 10px rgba(0,0,0,.75), 0 0 2px rgba(0,0,0,.9); }
    .w { display: inline-block; }"""
CAPTION_JS = """
      tl.set(g, { opacity: 1, visibility: "visible" }, c.start);
      tl.fromTo(g.firstElementChild, { scale: 1.12 }, { scale: 1, duration: 0.08, ease: "power2.out" }, c.start);"""


def whoosh(at, k, vol=0.4):
    f = ["whoosh-a", "whoosh-b", "whoosh-c"][k % 3]
    return {"file": f, "at": at, "lead": {"whoosh-a": 0.24, "whoosh-b": 0.12, "whoosh-c": 0.3}[f], "dur": {"whoosh-a": 0.45, "whoosh-b": 0.38, "whoosh-c": 0.55}[f], "vol": vol, "track": 9}


def ticks(at, n=3, vol=0.25):
    return [{"file": "tick", "at": ("_shift", at, round(0.09 * i, 3)), "dur": 0.05, "vol": vol, "track": 8} for i in range(n)]


COMMON = {"tail": 0.7, "rate": 1.08, "group_max": 1, "caps_upper": True, "highlight": [], "caption_css": CAPTION_CSS,
          "caption_js": CAPTION_JS, "gfx_css": BASE_CSS, "frames": [1.0, 1.15]}

# ======================================================================= V1: DEAL (B-roll heavy, closest to the reference)
DEAL = dict(COMMON)
DEAL.update({
    "order": ["a1-hook", "a2-problem", "a3-arginine", "a4-benefit", "a5-combo", "a6-stock", "a7-cta"],
    "punch": [("a1-hook", "tak", 1, 1.08), ("a2-problem", "gugur", 1, 1.06), ("a5-combo", "jimat", 1, 1.07),
              ("a6-stock", "stok", 1, 1.06), ("a7-cta", "grab", 1, 1.06)],
    "broll": [
        {"clip": "r-duo", "start": ("a1-hook", "satu", 1, -0.03), "end": ("a1-hook", "memang", 1, -0.02), "enter": "punch"},
        {"clip": "r-bottles", "start": ("a2-problem", "shampoo", 1, -0.04), "end": ("end", "a2-problem"), "enter": "cut"},
        {"clip": "r-label", "start": ("beat", "a3-arginine", 0), "end": ("end", "a3-arginine"), "enter": "punch", "push": 1.1},
        {"clip": "r-pump", "start": ("beat", "a4-benefit", 0), "end": ("a4-benefit", "rawat", 1, -0.03), "enter": "cut"},
        {"clip": "r-gel", "start": ("a4-benefit", "rawat", 1, -0.03), "end": ("a4-benefit", "dan", 1, -0.03), "enter": "cut"},
        {"clip": "r-lather", "start": ("a4-benefit", "dan", 1, -0.03), "end": ("end", "a4-benefit"), "enter": "punch"},
        {"clip": "r-hero", "start": ("beat", "a5-combo", 0), "end": ("a5-combo", "lagi", 1, -0.03), "enter": "cut"},
        {"clip": "r-touch", "start": ("a7-cta", "pergi", 1, -0.04), "end": ("_shift", ("end", "a7-cta"), 0.7), "enter": "cut"},
    ],
    "gfx": [
        glow_title("t-2botol", 0, ("a1-hook", "satu", 1, -0.03), '<b>2</b> BOTOL', top=360, size=132, swoosh=False),
        flash("f1", ("a1-hook", "satu", 1, -0.03)),
        box_label("b-harga", ("a1-hook", "satu", 1, 0.02), ("a1-hook", "memang", 1, -0.02), "SATU HARGA", top=640, size=54),
        glow_title("t-akal", ("a1-hook", "memang", 1, -0.02), ("end", "a1-hook"), "TAK MASUK AKAL", top=340, size=82),
        box_label("b-gugur", ("a2-problem", "rambut", 1, -0.03), ("a2-problem", "rambut", 2, -0.03), "RAMBUT GUGUR", top=820, left=140),
        box_label("b-patah", ("a2-problem", "rambut", 2, -0.03), ("a2-problem", "shampoo", 1, -0.06), "CEPAT PATAH", top=820, left=140),
        flash("f2", ("a2-problem", "shampoo", 1, -0.04), color="#fff", peak=0.9, dur=0.3),
        arc_label("a-elseve", ("a2-problem", "l'oréal", 1, -0.05), ("end", "a2-problem"), "L'Oréal Elseve · Fall Resist 3x", top=300, icon=SPARK),
        dashed("d-arg", ("a3-arginine", "dia", 1, -0.05), ("end", "a3-arginine"), 540, 1060, 360, 150,
               extra_html='<div class="gt" id="d-arg-t" style="top:740px"><div class="gt-in" style="transform: perspective(800px) rotateY(-12deg) rotate(-4deg)"><span class="gt-t" style="font-size:62px">ARGININE <b>ESSENCE</b></span></div></div>',
               extra_js="""
    tl.fromTo("#d-arg-t .gt-t", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.32, ease: "power3.out" }, 0.15);"""),
        glow_ring("r-hairfall", ("a4-benefit", "rawat", 1, -0.03), ("end", "a4-benefit"), "ANTI-HAIRFALL", cy=860, r=290, icon=DROP, size=64),
        glow_title("t-jimat", ("a5-combo", "lagi", 1, -0.03), ("end", "a5-combo"), "LAGI <b>JIMAT</b>", top=330, size=110),
        promo("p-card", ("a5-combo", "kombo", 1, -0.05), ("end", "a6-stock"), 150, 800, "PROMO", "ELSEVE", "FALL RESIST 3X", "2 BOTOL 1 HARGA", "STOK TERHAD"),
        tint("tn-stok", ("beat", "a6-stock", 0.0), ("end", "a6-stock")),
        flash("f3", ("beat", "a6-stock", 0.0), dur=0.35),
        flash("f4", ("a7-cta", "pergi", 1, -0.04), dur=0.35),
        check_label("c-wajib", ("a7-cta", "pergi", 1, 0.05), ("_shift", ("end", "a7-cta"), 0.7), "WAJIB CUBA", 150, 620, 540, 1000, 330, 300),
    ],
})
DEAL["sfx"] = [
    {"file": "impact", "at": ("a1-hook", "satu", 1, -0.03), "dur": 0.9, "vol": 0.45},
    *ticks(("a1-hook", "satu", 1, 0.02), 4),
    whoosh(("a1-hook", "memang", 1, -0.02), 0),
    *ticks(("a2-problem", "rambut", 1, -0.03), 3), *ticks(("a2-problem", "rambut", 2, -0.03), 3),
    {"file": "impact", "at": ("a2-problem", "shampoo", 1, -0.04), "dur": 0.9, "vol": 0.3, "track": 6},
    whoosh(("beat", "a3-arginine", 0), 1),
    whoosh(("beat", "a4-benefit", 0), 2), whoosh(("a4-benefit", "rawat", 1, -0.03), 0), whoosh(("a4-benefit", "dan", 1, -0.03), 1),
    whoosh(("beat", "a5-combo", 0), 2), {"file": "pop-a", "at": ("a5-combo", "kombo", 1, -0.05), "dur": 0.12, "vol": 0.45, "track": 6},
    {"file": "impact", "at": ("beat", "a6-stock", 0.0), "dur": 0.9, "vol": 0.38, "track": 7},
    {"file": "impact", "at": ("a7-cta", "pergi", 1, -0.04), "dur": 0.9, "vol": 0.35, "track": 6},
    {"file": "pop-b", "at": ("a7-cta", "pergi", 1, 0.2), "dur": 0.1, "vol": 0.4},
]

# ======================================================================= V2: PAIN (talking-head led, same graphic language)
PAIN = dict(COMMON)
PAIN.update({
    "order": ["a1-hook", "a2-switch", "a3-product", "a4-arginine", "a5-benefit", "a6-deal", "a7-cta"],
    "punch": [("a1-hook", "penuh", 2, 1.06), ("a1-hook", "lantai", 1, 1.06), ("a2-switch", "tukar", 1, 1.08),
              ("a6-deal", "akal", 1, 1.07), ("a7-cta", "grab", 1, 1.06)],
    "broll": [
        {"clip": "r-hero", "start": ("a2-switch", "shampoo", 1, -0.04), "end": ("end", "a2-switch"), "enter": "punch"},
        {"clip": "r-close", "start": ("a3-product", "shampoo", 1, -0.04), "end": ("end", "a3-product"), "enter": "cut"},
        {"clip": "r-label", "start": ("a4-arginine", "dia", 1, -0.04), "end": ("end", "a4-arginine"), "enter": "punch", "push": 1.1},
        {"clip": "r-pump", "start": ("beat", "a5-benefit", 0), "end": ("a5-benefit", "rawat", 1, -0.03), "enter": "cut"},
        {"clip": "r-gel", "start": ("a5-benefit", "rawat", 1, -0.03), "end": ("a5-benefit", "dan", 1, -0.03), "enter": "cut"},
        {"clip": "r-foam", "start": ("a5-benefit", "dan", 1, -0.03), "end": ("end", "a5-benefit"), "enter": "punch"},
        {"clip": "r-duo", "start": ("beat", "a6-deal", 0), "end": ("a6-deal", "satu", 1, -0.03), "enter": "cut"},
        {"clip": "r-touch", "start": ("a7-cta", "pergi", 1, -0.04), "end": ("_shift", ("end", "a7-cta"), 0.7), "enter": "cut"},
    ],
    "gfx": [
        glow_title("t-gugur", 0, ("a1-hook", "penuh", 1, -0.03), "RAMBUT <b>GUGUR?</b>", top=360, size=76),
        box_label("b-sikat", ("a1-hook", "sikat", 2, -0.03), ("beat", "a2-switch", 0.45), "PENUH DI SIKAT", top=800, left=140),
        box_label("b-lantai", ("a1-hook", "lantai", 1, -0.04), ("beat", "a2-switch", 0.45), "PENUH DI LANTAI", top=900, left=140),
        flash("f1", ("a2-switch", "shampoo", 1, -0.04), color="#fff", peak=0.9, dur=0.3),
        glow_title("t-tukar", ("a2-switch", "shampoo", 1, -0.04), ("end", "a2-switch"), "TUKAR <b>SHAMPOO</b>", top=380, size=78),
        dashed("d-prod", ("a3-product", "shampoo", 1, 0.0), ("end", "a3-product"), 540, 1000, 420, 520,
               extra_html=arc_label("d-prod-a", 0, 0, "L'Oréal Elseve · Fall Resist 3x", top=270, icon=SPARK)["html"],
               extra_js="""
    tl.fromTo("#d-prod-a .ap", { strokeDasharray: 1300, strokeDashoffset: 1300 }, { strokeDashoffset: 0, duration: 0.5, ease: "power2.inOut" }, 0.1);
    tl.fromTo("#d-prod-a .lab", { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.3 }, 0.3);"""),
        box_label("b-arg", ("a4-arginine", "arginine", 1, -0.05), ("end", "a4-arginine"), "ARGININE ESSENCE", top=600, size=52),
        glow_ring("r-hairfall", ("a5-benefit", "rawat", 1, -0.03), ("end", "a5-benefit"), "ANTI-HAIRFALL", cy=860, r=290, icon=DROP, size=64),
        flash("f2", ("beat", "a6-deal", 0.0), dur=0.35),
        glow_title("t-2botol", ("beat", "a6-deal", 0.02), ("a6-deal", "satu", 1, -0.03), '<b>2</b> BOTOL', top=360, size=132, swoosh=False),
        box_label("b-harga", ("a6-deal", "satu", 1, -0.02), ("a6-deal", "memang", 1, -0.03), "SATU HARGA", top=330, size=60),
        promo("p-card", ("a6-deal", "memang", 1, -0.03), ("beat", "a7-cta", 0.9), 150, 800, "PROMO", "ELSEVE", "FALL RESIST 3X", "2 BOTOL 1 HARGA", "STOK TERHAD"),
        flash("f3", ("a7-cta", "pergi", 1, -0.04), dur=0.35),
        check_label("c-wajib", ("a7-cta", "pergi", 1, 0.05), ("_shift", ("end", "a7-cta"), 0.7), "WAJIB CUBA", 150, 620, 540, 1000, 330, 300),
    ],
})
PAIN["sfx"] = [
    {"file": "impact", "at": 0.0, "dur": 0.9, "vol": 0.3},
    *ticks(("a1-hook", "sikat", 2, -0.03), 4), *ticks(("a1-hook", "lantai", 1, -0.04), 4),
    whoosh(("a2-switch", "shampoo", 1, -0.04), 0),
    whoosh(("a3-product", "shampoo", 1, -0.04), 1),
    whoosh(("a4-arginine", "dia", 1, -0.04), 2), *ticks(("a4-arginine", "arginine", 1, -0.05), 4),
    whoosh(("beat", "a5-benefit", 0), 0), whoosh(("a5-benefit", "rawat", 1, -0.03), 1), whoosh(("a5-benefit", "dan", 1, -0.03), 2),
    {"file": "impact", "at": ("beat", "a6-deal", 0.0), "dur": 0.9, "vol": 0.4, "track": 6},
    *ticks(("a6-deal", "satu", 1, -0.02), 4),
    {"file": "pop-a", "at": ("a6-deal", "memang", 1, -0.03), "dur": 0.12, "vol": 0.45, "track": 6},
    {"file": "impact", "at": ("a7-cta", "pergi", 1, -0.04), "dur": 0.9, "vol": 0.35, "track": 7},
    {"file": "pop-b", "at": ("a7-cta", "pergi", 1, 0.2), "dur": 0.1, "vol": 0.4},
]

SPECS = {"deal": DEAL, "pain": PAIN}
