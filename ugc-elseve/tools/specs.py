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
    .gt-in.scrim {{ padding: 70px 90px; margin: -70px -90px; background: radial-gradient(ellipse at center, rgba(0,0,0,.62) 0%, rgba(0,0,0,.35) 45%, rgba(0,0,0,0) 72%); }}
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


def glow_title(id, start, end, html, top, size=110, rot=-5, ry=-14, swoosh=True, scrim=False):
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
            "html": f'<div class="gt" id="{id}" style="top:{top}px"><div class="gt-in{' scrim' if scrim else ''}" style="transform: perspective(800px) rotateY({ry}deg) rotate({rot}deg)"><span class="gt-t" style="font-size:{size}px">{html}</span>{sw}</div></div>',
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


def glow_ring(id, start, end, text, cx=540, cy=880, r=300, icon=BOLT, size=96, scrim=False):
    d = 2 * r
    js = f"""
    tl.fromTo("#{id} .ring", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "expo.out" }}, 0);
    tl.fromTo("#{id} .ring-ic", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, 0.1);
    tl.fromTo("#{id} .gt-t", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.35, ease: "power3.out" }}, 0.25);
    tl.to("#{id}", {{ opacity: 0, scale: 1.08, duration: 0.15, ease: "power2.in" }}, {{DUR}} - 0.16);"""
    icon_svg = icon.replace('class="ic"', 'class="ring-ic" style="left:%dpx; top:%dpx"' % (cx - 40, cy - r - 120))
    return {"id": id, "start": start, "end": end,
            "html": f'<div id="{id}" style="position:absolute; inset:0"><div class="ring" style="left:{cx - r}px; top:{cy - r}px; width:{d}px; height:{d}px"></div>{icon_svg}'
                    f'<div class="gt" style="top:{cy + int(r * 0.25)}px"><div class="gt-in{' scrim' if scrim else ''}" style="transform: perspective(800px) rotateY(-12deg) rotate(-4deg)"><span class="gt-t" style="font-size:{size}px">{text}</span></div></div></div>',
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


def promo(id, start, end, left, top, badge, t1, t2, t3, t4, rot=-4, thumb="assets/thumb.jpg"):
    js = f"""
    tl.fromTo("#{id}", {{ scale: 0.2, opacity: 0, rotation: -20 }}, {{ scale: 1, opacity: 1, rotation: {rot}, duration: 0.42, ease: "back.out(1.8)" }}, 0);
    tl.fromTo("#{id} .bd", {{ scale: 0 }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)" }}, 0.3);
    tl.fromTo("#{id} .t3", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.2, ease: "power3.out" }}, 0.4);
    tl.to("#{id}", {{ scale: 0.6, opacity: 0, duration: 0.15, ease: "power3.in" }}, {{DUR}} - 0.16);"""
    return {"id": id, "start": start, "end": end,
            "html": f'<div class="promo" id="{id}" style="left:{left}px; top:{top}px"><div class="bd">{badge}</div><img src="{thumb}" alt=""><div><div class="t1">{t1}</div><div class="t2">{t2}</div><div class="t3">{t3}</div><div class="t4">{t4}</div></div></div>',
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



SUN = '<svg viewBox="0 0 40 40" class="ic"><circle cx="20" cy="20" r="8" fill="#fff"/><g stroke="#fff" stroke-width="3.5" stroke-linecap="round"><path d="M20 2v6M20 32v6M2 20h6M32 20h6M7 7l4 4M29 29l4 4M7 33l4-4M29 11l4-4"/></g></svg>'
RULER = '<svg viewBox="0 0 40 40" class="ic"><rect x="3" y="13" width="34" height="14" rx="2" fill="none" stroke="#fff" stroke-width="3"/><path d="M10 13v6M17 13v8M24 13v6M31 13v8" stroke="#fff" stroke-width="3"/></svg>'

# ======================================================================= TUALA (kids' microfiber towel, single take)
B = lambda n: "b%02d" % n
TUALA = dict(COMMON)
TUALA.update({
    "caption_css": CAPTION_CSS.replace("letter-spacing: .03em;", "letter-spacing: .03em; -webkit-text-stroke: 2px #000; paint-order: stroke fill;"),
    "tail": 1.4,
    "caption_offset": 0.1, "frames": [1.0, 1.2],
    "order": ["b01-hook", "b02-price", "b03-size", "b04-material", "b05-trip", "b06-kids", "b07-design", "b08-color", "b09-dry", "b10-cta", "b11-end"],
    "punch": [("b02-price", "rm15", 1, 1.1), ("b03-size", "70", 1, 1.08), ("b06-kids", "suka", 1, 1.08), ("b08-color", "tak", 1, 1.08),
              ("b10-cta", "rm15", 1, 1.08), ("b11-end", "banyak", 1, 1.08)],
    "broll": [
        {"clip": "r-full", "start": ("b07-design", "karakter", 1, -0.05), "end": ("end", "b07-design"), "enter": "punch", "push": 1.06},
        {"clip": "r-texture", "start": ("beat", "b09-dry", 0), "end": ("end", "b09-dry"), "enter": "punch", "push": 1.12},
    ],
    "gfx": [
        glow_title("t-tuala", 0, ("b01-hook", "tak", 1, 0.0), "TUALA <b>ANAK</b>", top=800, size=112, swoosh=False, scrim=True),
        box_label("b-bajet", ("b01-hook", "tak", 1, 0.0), ("end", "b01-hook"), "TAK PERLU BAJET MAHAL", top=820, size=40),
        flash("f1", ("b02-price", "harga", 1, -0.03)),
        glow_title("t-rm15", ("b02-price", "harga", 1, -0.03), ("end", "b02-price"), "BAWAH <b>RM15</b>", top=780, size=88, scrim=True),
        glow_title("t-saiz", ("beat", "b03-size", 0.0), ("b03-size", "70", 1, -0.05), "SAIZ <b>BESAR</b>", top=800, size=110, scrim=True),
        arc_label("a-saiz", ("b03-size", "70", 1, -0.05), ("_shift", ("end", "b03-size"), 0.3), "Muat satu badan", top=640, icon=RULER),
        box_label("b-saiz", ("b03-size", "70", 1, 0.1), ("_shift", ("end", "b03-size"), 0.3), "70 × 140 CM", top=980, size=60),
        dashed("d-fiber", ("b04-material", "material", 1, -0.05), ("b04-material", "serap", 1, -0.05), 540, 980, 360, 360,
               extra_html='<div class="gt" id="d-fiber-t" style="top:900px"><div class="gt-in scrim" style="transform: perspective(800px) rotateY(-12deg) rotate(-4deg)"><span class="gt-t" style="font-size:74px">MICRO<b>FIBER</b></span></div></div>',
               extra_js="""
    tl.fromTo("#d-fiber-t .gt-t", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.32, ease: "power3.out" }, 0.15);"""),
        glow_ring("r-serap", ("b04-material", "serap", 1, -0.05), ("_shift", ("end", "b04-material"), 0.25), "SERAP AIR", cy=880, r=280, icon=DROP, size=92),
        box_label("b-cuti", ("b05-trip", "bercuti", 1, -0.03), ("end", "b05-trip"), "BERCUTI", top=880, left=140, size=52),
        box_label("b-pool", ("b05-trip", "swimming", 1, -0.03), ("end", "b05-trip"), "SWIMMING POOL", top=980, left=140, size=52),
        glow_title("t-cantik", ("b06-kids", "tuala", 1, -0.03), ("b06-kids", "serius", 1, -0.03), "CANTIK <b>GILA</b>", top=820, size=108, scrim=True),
        check_label("c-suka", ("b06-kids", "serius", 1, -0.03), ("end", "b06-kids"), "ANAK SUKA!", 150, 700, 540, 1120, 330, 280),
        arc_label("a-karakter", ("b07-design", "karakter", 1, 0.05), ("end", "b07-design"), "Banyak lagi karakter comel", top=330, icon=SPARK),
        box_label("b-beg", ("b07-design", "comel-comel", 1, 0.2), ("_shift", ("end", "b07-design"), 0.6), "DALAM BEG KUNING", top=1000, size=52),
        box_label("b-warna", ("b08-color", "cantik", 1, -0.05), ("b08-color", "basuh", 1, -0.05), "WARNA STRIKING", top=880, size=54),
        glow_title("t-luntur", ("b08-color", "basuh", 1, -0.05), ("_shift", ("end", "b08-color"), 0.0), "TAK TURUN <b>WARNA</b>", top=800, size=72, scrim=True),
        glow_ring("r-kering", ("beat", "b09-dry", 0.05), ("end", "b09-dry"), "CEPAT KERING", cy=880, r=280, icon=SUN, size=74, scrim=True),
        flash("f2", ("beat", "b10-cta", 0.0), dur=0.35),
        promo("p-card", ("b10-cta", "grab", 1, -0.05), ("end", "b10-cta"), 150, 760, "BEG KUNING", "TUALA ANAK", "MICROFIBER 70×140", "BAWAH RM15", "CEPAT CHECK OUT", thumb="assets/thumb.jpg"),
        box_label("b-jangan", ("beat", "b11-end", 0.0), ("b11-end", "sebab", 1, -0.05), "JANGAN BELI SATU", top=1060, size=54),
        glow_title("t-banyak", ("b11-end", "banyak", 1, -0.03), ("b11-end", "jimat", 1, -0.05), "BELI <b>BANYAK</b>", top=760, size=94, scrim=True),
        flash("f3", ("b11-end", "jimat", 1, -0.05), dur=0.35),
        check_label("c-jimat", ("b11-end", "jimat", 1, -0.05), ("_shift", ("end", "b11-end"), 1.4), "LAGI JIMAT", 150, 700, 540, 1120, 330, 280),
    ],
})
TUALA["sfx"] = [
    {"file": "impact", "at": 0.0, "dur": 0.9, "vol": 0.3},
    *ticks(("b01-hook", "tak", 1, 0.0), 5),
    {"file": "impact", "at": ("b02-price", "harga", 1, -0.03), "dur": 0.9, "vol": 0.45, "track": 6},
    whoosh(("beat", "b03-size", 0.0), 0), *ticks(("b03-size", "70", 1, 0.1), 4),
    whoosh(("b04-material", "material", 1, -0.05), 1), {"file": "pop-a", "at": ("b04-material", "serap", 1, -0.05), "dur": 0.12, "vol": 0.4},
    *ticks(("b05-trip", "bercuti", 1, -0.03), 3), *ticks(("b05-trip", "swimming", 1, -0.03), 4),
    whoosh(("b06-kids", "tuala", 1, -0.03), 2), {"file": "pop-b", "at": ("b06-kids", "serius", 1, 0.12), "dur": 0.1, "vol": 0.4},
    whoosh(("b07-design", "karakter", 1, -0.05), 0), *ticks(("b07-design", "comel-comel", 1, 0.2), 4),
    *ticks(("b08-color", "cantik", 1, -0.05), 4), whoosh(("b08-color", "basuh", 1, -0.05), 1),
    whoosh(("beat", "b09-dry", 0.0), 2),
    {"file": "impact", "at": ("beat", "b10-cta", 0.0), "dur": 0.9, "vol": 0.38, "track": 6}, {"file": "pop-a", "at": ("b10-cta", "grab", 1, -0.05), "dur": 0.12, "vol": 0.45},
    *ticks(("beat", "b11-end", 0.0), 4), whoosh(("b11-end", "banyak", 1, -0.03), 0),
    {"file": "impact", "at": ("b11-end", "jimat", 1, -0.05), "dur": 0.9, "vol": 0.35, "track": 7},
]

# yellow accent: the blue glow vanishes against the blue towel print
for g in TUALA["gfx"]:
    if "html" in g:
        g["html"] = g["html"].replace("<b>", '<b style="color:#FFD43B; text-shadow: 0 0 10px rgba(0,0,0,.6), 0 0 26px rgba(255,190,0,.55)">')

# ======================================================================= RAK (stackable cabinet, single take)
RAK = dict(COMMON)
RAK.update({
    "rate": 1.12, "tail": 1.4, "caption_offset": 0.05, "frames": [1.0, 1.15], "cam_origin": "62% 28%",
    "order": ["b01-hook", "b02-repeat", "b03-before", "b04-space", "b05-sizes", "b06-small", "b07-uses", "b08-tidy", "b09-promo", "b10-cta"],
    "punch": [("b01-hook", "berselerak", 1, 1.1), ("b03-before", "6", 1, 1.08), ("b05-sizes", "80cm", 1, 1.08), ("b06-small", "70cm", 1, 1.08),
              ("b08-tidy", "senang", 1, 1.1), ("b09-promo", "promo", 1, 1.08), ("b10-cta", "grab", 2, 1.08)],
    "broll": [
        {"clip": "r-yopen", "start": ("b04-space", "ruang", 1, -0.05), "end": ("b04-space", "dia", 2, -0.03), "enter": "whip", "push": 1.08},
        {"clip": "r-tall", "start": ("b05-sizes", "jenis", 1, -0.05), "end": ("b05-sizes", "yang", 3, -0.03), "enter": "punch", "push": 1.06},
        {"clip": "r-white", "start": ("b07-uses", "keperluan", 1, -0.05), "end": ("b07-uses", "nak", 3, -0.03), "enter": "whip", "push": 1.1},
    ],
    "gfx": [
        flash("f0", 0, color="#fff", peak=0.7, dur=0.3),
        box_label("b-barang", 0, ("b01-hook", "berselerak", 1, -0.05), "RUMAH BANYAK BARANG?", top=820, size=48),
        glow_title("t-selerak", ("b01-hook", "berselerak", 1, -0.05), ("end", "b01-hook"), "TAK <b>BERSELERAK</b>", top=800, size=80, scrim=True),
        check_label("c-repeat", ("beat", "b02-repeat", 0.0), ("b02-repeat", "jenis", 1, -0.05), "REPEAT ORDER!", 140, 760, 360, 1100, 300, 260),
        glow_title("t-rak", ("b02-repeat", "jenis", 1, -0.05), ("end", "b02-repeat"), "RAK <b>BERTINGKAT</b>", top=800, size=82, scrim=True),
        arc_label("a-before", ("b03-before", "saya", 1, -0.05), ("b03-before", "6", 1, -0.05), "Sebelum ni beli yang besar", top=330, icon=SPARK),
        glow_ring("r-6", ("b03-before", "6", 1, -0.05), ("_shift", ("end", "b03-before"), 0.15), "6 LAYER", cy=900, r=270, icon=BOLT, size=92, scrim=True),
        dashed("d-ruang", ("b04-space", "ruang", 1, -0.05), ("b04-space", "dia", 2, -0.03), 540, 960, 360, 360,
               extra_html='<div class="gt" id="d-ruang-t" style="top:900px"><div class="gt-in scrim" style="transform: perspective(800px) rotateY(-12deg) rotate(-4deg)"><span class="gt-t" style="font-size:74px">RUANG <b>BESAR</b></span></div></div>',
               extra_js="""
    tl.fromTo("#d-ruang-t .gt-t", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.32, ease: "power3.out" }, 0.15);"""),
        box_label("b-pintu", ("b04-space", "2", 1, -0.05), ("_shift", ("end", "b04-space"), 0.2), "2 PINTU", top=880, size=60),
        glow_title("t-saiz", ("beat", "b05-sizes", 0.0), ("b05-sizes", "jenis", 1, -0.05), "BANYAK <b>PILIHAN SAIZ</b>", top=800, size=66, scrim=True),
        arc_label("a-besar", ("b05-sizes", "jenis", 1, -0.05), ("b05-sizes", "yang", 3, -0.03), "Saiz besar", top=330, icon=RULER),
        box_label("b-80", ("b05-sizes", "80cm", 1, -0.05), ("end", "b05-sizes"), "80 CM · 6 LAYER", top=880, size=58),
        arc_label("a-kecil", ("b06-small", "kecil", 1, -0.1), ("b06-small", "70cm", 1, -0.05), "Saiz kecil", top=330, icon=RULER),
        box_label("b-70", ("b06-small", "70cm", 1, -0.05), ("end", "b06-small"), "70 CM · 5 LAYER", top=880, size=58),
        box_label("l-anak", ("b07-uses", "barang", 1, -0.05), ("end", "b07-uses"), "✓ BARANG ANAK", top=760, left=130, size=50),
        box_label("l-rumah", ("b07-uses", "keperluan", 1, -0.05), ("end", "b07-uses"), "✓ KEPERLUAN RUMAH", top=850, left=130, size=50),
        box_label("l-dapur", ("b07-uses", "dapur", 1, -0.05), ("end", "b07-uses"), "✓ DAPUR", top=940, left=130, size=50),
        box_label("l-masak", ("b07-uses", "bahan-bahan", 1, -0.05), ("end", "b07-uses"), "✓ BAHAN MASAKAN", top=1030, left=130, size=50),
        glow_title("t-senang", ("b08-tidy", "senang", 1, -0.05), ("end", "b08-tidy"), "SENANG <b>SANGAT</b>", top=800, size=86, scrim=True),
        flash("f1", ("b09-promo", "promo", 1, -0.03)),
        glow_title("t-promo", ("b09-promo", "promo", 1, -0.03), ("b09-promo", "seller", 1, -0.05), "PROMO <b>HARI GAJI</b>", top=800, size=78, scrim=True),
        box_label("b-turun", ("b09-promo", "turunkan", 1, -0.05), ("end", "b09-promo"), "HARGA TURUN!", top=880, size=60),
        flash("f2", ("beat", "b10-cta", 0.0), dur=0.35),
        promo("p-card", ("b10-cta", "grab", 1, -0.05), ("b10-cta", "sementara", 1, -0.05), 150, 760, "PROMO GAJI", "RAK BERTINGKAT", "2 PINTU", "HARGA TURUN", "GRAB SEKARANG"),
        check_label("c-stok", ("b10-cta", "sementara", 1, -0.05), ("_shift", ("end", "b10-cta"), 1.4), "STOK TERHAD", 140, 760, 540, 1120, 330, 280),
    ],
})
# bright cream room: give titles a dark lift and a sticker-style accent so they hold on light walls
for g in RAK["gfx"]:
    if "html" in g:
        g["html"] = g["html"].replace('class="gt-t" style="', 'class="gt-t" style="text-shadow: 0 0 10px rgba(255,255,255,.45), 0 4px 16px rgba(0,0,0,.8), 0 0 34px rgba(47,123,255,.7); ')
        g["html"] = g["html"].replace("<b>", '<b style="color:#1F6FFF; -webkit-text-stroke: 5px #fff; paint-order: stroke fill; text-shadow: 0 4px 16px rgba(0,0,0,.6), 0 0 24px rgba(47,123,255,.8)">')
# warm accent for the cream room: orange that matches the cabinet handles instead of the reference blue
def _warm(x):
    for o, n in (("#2F7BFF", "#FF8A1F"), ("#1F6FFF", "#FF7A00"), ("rgba(47,123,255", "rgba(255,138,31")):
        x = x.replace(o, n)
    return x
for g in RAK["gfx"]:
    for k in ("html", "js"):
        if k in g: g[k] = _warm(g[k])
RAK["gfx_css"] = _warm(BASE_CSS)
RAK["caption_css"] = CAPTION_CSS.replace("letter-spacing: .03em;", "letter-spacing: .03em; -webkit-text-stroke: 2px #000; paint-order: stroke fill;")
RAK["sfx"] = [
    {"file": "impact", "at": 0.0, "dur": 0.9, "vol": 0.3}, *ticks(0.05, 5),
    whoosh(("b01-hook", "berselerak", 1, -0.05), 0),
    {"file": "pop-a", "at": ("beat", "b02-repeat", 0.2), "dur": 0.12, "vol": 0.4}, whoosh(("b02-repeat", "jenis", 1, -0.05), 1),
    *ticks(("b03-before", "saya", 1, -0.05), 3), {"file": "impact", "at": ("b03-before", "6", 1, -0.05), "dur": 0.9, "vol": 0.3, "track": 6},
    whoosh(("b04-space", "ruang", 1, -0.05), 2), *ticks(("b04-space", "2", 1, -0.05), 3),
    whoosh(("beat", "b05-sizes", 0.0), 0), *ticks(("b05-sizes", "80cm", 1, -0.05), 5),
    {"file": "pop-b", "at": ("b06-small", "kecil", 1, 0.0), "dur": 0.1, "vol": 0.4}, *ticks(("b06-small", "70cm", 1, -0.05), 5),
    {"file": "pop-a", "at": ("b07-uses", "barang", 1, -0.05), "dur": 0.12, "vol": 0.35}, {"file": "pop-b", "at": ("b07-uses", "keperluan", 1, -0.05), "dur": 0.1, "vol": 0.35},
    {"file": "pop-a", "at": ("b07-uses", "dapur", 1, -0.05), "dur": 0.12, "vol": 0.35}, {"file": "pop-b", "at": ("b07-uses", "bahan-bahan", 1, -0.05), "dur": 0.1, "vol": 0.35},
    whoosh(("b08-tidy", "senang", 1, -0.05), 1),
    {"file": "impact", "at": ("b09-promo", "promo", 1, -0.03), "dur": 0.9, "vol": 0.42, "track": 6}, *ticks(("b09-promo", "turunkan", 1, -0.05), 4),
    {"file": "impact", "at": ("beat", "b10-cta", 0.0), "dur": 0.9, "vol": 0.35, "track": 7}, {"file": "pop-a", "at": ("b10-cta", "grab", 1, -0.05), "dur": 0.12, "vol": 0.45},
    whoosh(("b10-cta", "sementara", 1, -0.05), 2),
]

# ======================================================================= shared look for bright rooms
def bright_room(spec, acc, acc_dark, rgb):
    """Recolour the reference blue to `acc`, give titles a dark lift and a white-stroked accent, outline captions."""
    def rc(x):
        for o, n in (("#2F7BFF", acc), ("#1F6FFF", acc_dark), ("rgba(47,123,255", f"rgba({rgb}")):
            x = x.replace(o, n)
        return x
    for g in spec["gfx"]:
        if "html" in g:
            g["html"] = g["html"].replace('class="gt-t" style="', 'class="gt-t" style="text-shadow: 0 0 10px rgba(255,255,255,.45), 0 4px 16px rgba(0,0,0,.8), 0 0 34px rgba(47,123,255,.7); ')
            g["html"] = g["html"].replace("<b>", '<b style="color:#1F6FFF; -webkit-text-stroke: 5px #fff; paint-order: stroke fill; text-shadow: 0 4px 16px rgba(0,0,0,.6), 0 0 24px rgba(47,123,255,.8)">')
        for k in ("html", "js"):
            if k in g: g[k] = rc(g[k])
    spec["gfx_css"] = rc(BASE_CSS)
    spec["caption_css"] = CAPTION_CSS.replace("letter-spacing: .03em;", "letter-spacing: .03em; -webkit-text-stroke: 2px #000; paint-order: stroke fill;")
    return spec


def tuala_look(spec):
    """The towel edit's look: reference blue neon kept, yellow accent words with a dark glow, outlined captions."""
    for g in spec["gfx"]:
        if "html" in g:
            g["html"] = g["html"].replace("<b>", '<b style="color:#FFD43B; text-shadow: 0 0 10px rgba(0,0,0,.6), 0 0 26px rgba(255,190,0,.55)">')
    spec["caption_css"] = CAPTION_CSS.replace("letter-spacing: .03em;", "letter-spacing: .03em; -webkit-text-stroke: 2px #000; paint-order: stroke fill;")
    return spec


# ======================================================================= KARPET V1 — makeover angle
KV1 = dict(COMMON)
KV1.update({
    "rate": 1.12, "tail": 1.4, "caption_offset": 0.05, "frames": [1.0, 1.15], "cam_origin": "50% 26%",
    "order": ["b01-hook", "b02-corak", "b04-lembut", "b05-cantik", "b06-murah", "b07-payday", "b08-cta"],
    "punch": [("b01-hook", "cantik", 1, 1.1), ("b02-corak", "bukan", 1, 1.08), ("b05-cantik", "eksklusif", 1, 1.1),
              ("b06-murah", "seller", 1, 1.08), ("b07-payday", "40%", 1, 1.12), ("b08-cta", "6xxl", 1, 1.08)],
    "broll": [
        {"clip": "r-room1", "start": ("b01-hook", "ruang", 1, -0.05), "end": ("end", "b01-hook"), "enter": "whip", "push": 1.08},
        {"clip": "r-fur", "start": ("b02-corak", "corak", 2, -0.05), "end": ("b02-corak", "yang", 2, -0.03), "enter": "punch", "push": 1.1},
        {"clip": "r-texture", "start": ("b04-lembut", "lembut", 1, -0.05), "end": ("b04-lembut", "pijak", 1, -0.05), "enter": "whip", "push": 1.08},
        {"clip": "r-walk", "start": ("b04-lembut", "pijak", 1, -0.05), "end": ("end", "b04-lembut"), "enter": "cut", "push": 1.06},
        {"clip": "r-room2", "start": ("b05-cantik", "letak", 1, -0.05), "end": ("b05-cantik", "nampak", 2, -0.03), "enter": "whip", "push": 1.08},
        {"clip": "r-cat", "start": ("beat", "b06-murah", 0.0), "end": ("b06-murah", "hari", 1, -0.03), "enter": "punch", "push": 1.06},
    ],
    "gfx": [
        flash("f0", 0, color="#fff", peak=0.7, dur=0.3),
        box_label("b-bajet", 0, ("b01-hook", "korang", 1, -0.05), "TAK PERLU BAJET MAHAL", top=820, size=46),
        glow_title("t-ruang", ("b01-hook", "korang", 1, -0.05), ("end", "b01-hook"), "TERUS <b>CANTIK!</b>", top=800, size=100, scrim=True),
        glow_title("t-kash", ("b02-corak", "karpet", 1, -0.05), ("b02-corak", "corak", 2, -0.05), "KARPET <b>KASHMIRI</b>", top=800, size=88, scrim=True),
        dashed("d-timbul", ("b02-corak", "corak", 2, -0.05), ("b02-corak", "yang", 2, -0.03), 540, 960, 360, 360,
               extra_html='<div class="gt" id="d-timbul-t" style="top:900px"><div class="gt-in scrim" style="transform: perspective(800px) rotateY(-12deg) rotate(-4deg)"><span class="gt-t" style="font-size:78px">CORAK <b>TIMBUL</b></span></div></div>',
               extra_js="""
    tl.fromTo("#d-timbul-t .gt-t", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.32, ease: "power3.out" }, 0.15);"""),
        box_label("b-printed", ("b02-corak", "bukan", 1, -0.05), ("end", "b02-corak"), "BUKAN PRINTED ✗", top=880, size=58),
        glow_ring("r-lembut", ("b04-lembut", "lembut", 1, -0.05), ("b04-lembut", "pijak", 1, -0.05), "LEMBUT", cy=900, r=260, icon=SPARK, size=96, scrim=True),
        box_label("b-selesa", ("b04-lembut", "pijak", 1, -0.05), ("_shift", ("end", "b04-lembut"), 0.2), "SELESA DIPIJAK", top=880, size=58),
        arc_label("a-terus", ("b05-cantik", "terus", 1, -0.05), ("b05-cantik", "nampak", 2, -0.05), "Terus cantik ruang tamu", top=330, icon=SPARK),
        glow_title("t-eks", ("b05-cantik", "nampak", 2, -0.05), ("end", "b05-cantik"), "NAMPAK <b>EKSKLUSIF</b>", top=800, size=84, scrim=True),
        arc_label("a-sangka", ("beat", "b06-murah", 0.0), ("b06-murah", "murah", 1, -0.05), "Tak sangka…", top=330, icon=SPARK),
        glow_title("t-murah", ("b06-murah", "murah", 1, -0.05), ("b06-murah", "seller", 1, -0.05), "MURAH <b>SANGAT</b>", top=800, size=92, scrim=True),
        box_label("b-seller", ("b06-murah", "seller", 1, -0.05), ("end", "b06-murah"), "SELLER TURUN HARGA!", top=880, size=54),
        flash("f1", ("b07-payday", "payday", 1, -0.03)),
        glow_title("t-payday", ("b07-payday", "payday", 1, -0.03), ("b07-payday", "diskaun", 1, -0.05), "PAYDAY <b>SALE</b>", top=800, size=86, scrim=True),
        glow_ring("r-40", ("b07-payday", "diskaun", 1, -0.05), ("_shift", ("end", "b07-payday"), 0.15), "DISKAUN 40%", cy=900, r=280, icon=BOLT, size=74, scrim=True),
        box_label("b-design", ("beat", "b08-cta", 0.0), ("b08-cta", "paling", 1, -0.05), "BANYAK PILIHAN DESIGN", top=880, size=50),
        glow_title("t-6xxl", ("b08-cta", "paling", 1, -0.05), ("b08-cta", "sekarang", 1, -0.05), "SAIZ SAMPAI <b>6XXL</b>", top=800, size=70, scrim=True),
        flash("f2", ("b08-cta", "sekarang", 1, -0.03), dur=0.35),
        promo("p-card", ("b08-cta", "sekarang", 1, -0.03), ("b08-cta", "tengok", 1, -0.05), 150, 760, "PAYDAY SALE", "KARPET KASHMIRI", "CORAK TIMBUL", "DISKAUN 40%", "CHECK BEG KUNING"),
        check_label("c-beg", ("b08-cta", "tengok", 1, -0.05), ("_shift", ("end", "b08-cta"), 1.4), "CHECK BEG KUNING", 140, 760, 540, 1120, 330, 280),
    ],
})
KV1["sfx"] = [
    {"file": "impact", "at": 0.0, "dur": 0.9, "vol": 0.3}, *ticks(0.05, 5),
    whoosh(("b01-hook", "korang", 1, -0.05), 0), whoosh(("b01-hook", "ruang", 1, -0.05), 1),
    whoosh(("b02-corak", "karpet", 1, -0.05), 2), {"file": "pop-a", "at": ("b02-corak", "corak", 2, 0.0), "dur": 0.12, "vol": 0.4}, *ticks(("b02-corak", "bukan", 1, -0.05), 4),
    {"file": "pop-b", "at": ("b04-lembut", "lembut", 1, 0.0), "dur": 0.1, "vol": 0.4}, *ticks(("b04-lembut", "pijak", 1, -0.05), 4),
    whoosh(("b05-cantik", "letak", 1, -0.05), 0), {"file": "impact", "at": ("b05-cantik", "nampak", 2, -0.05), "dur": 0.9, "vol": 0.3, "track": 6},
    {"file": "pop-a", "at": ("beat", "b06-murah", 0.1), "dur": 0.12, "vol": 0.35}, whoosh(("b06-murah", "murah", 1, -0.05), 1), *ticks(("b06-murah", "seller", 1, -0.05), 5),
    {"file": "impact", "at": ("b07-payday", "payday", 1, -0.03), "dur": 0.9, "vol": 0.42, "track": 6}, {"file": "pop-b", "at": ("b07-payday", "diskaun", 1, 0.1), "dur": 0.1, "vol": 0.4},
    *ticks(("beat", "b08-cta", 0.0), 5), whoosh(("b08-cta", "paling", 1, -0.05), 2),
    {"file": "impact", "at": ("b08-cta", "sekarang", 1, -0.03), "dur": 0.9, "vol": 0.38, "track": 7}, whoosh(("b08-cta", "tengok", 1, -0.05), 0),
]
tuala_look(KV1)

# ======================================================================= KARPET V2 — anti-slip angle
KV2 = dict(COMMON)
KV2.update({
    "rate": 1.14, "tail": 1.4, "caption_offset": 0.05, "frames": [1.0, 1.15], "cam_origin": "50% 24%",
    "order": ["b01-hook", "b02-belakang", "b03a-silikon", "b03b-antislip", "b04-berlari", "b07-saiz", "b08-cta", "b09-end"],
    "punch": [("b01-hook", "bergerak-gerak", 1, 1.12), ("b02-belakang", "jangan", 1, 1.08),
              ("b03b-antislip", "grip", 1, 1.1), ("b07-saiz", "6xxl", 1, 1.1)],
    "broll": [
        {"clip": "r-room", "start": ("b02-belakang", "sebab", 2, -0.05), "end": ("b02-belakang", "korang", 2, -0.03), "enter": "whip", "push": 1.06},
        {"clip": "r-back1", "start": ("b02-belakang", "belakang", 1, -0.05), "end": ("end", "b02-belakang"), "enter": "punch", "push": 1.1},
        {"clip": "r-back2", "start": ("b03a-silikon", "nampak", 1, -0.05), "end": ("end", "b03a-silikon"), "enter": "whip", "push": 1.1},
        {"clip": "r-push", "start": ("b03b-antislip", "letak", 1, -0.05), "end": ("b03b-antislip", "dia", 2, -0.03), "enter": "whip", "push": 1.06},
        {"clip": "r-walk", "start": ("b04-berlari", "anak-anak", 1, -0.05), "end": ("b04-berlari", "dia", 1, -0.03), "enter": "punch", "push": 1.08},
        {"clip": "r-cat", "start": ("b08-cta", "harga", 1, -0.05), "end": ("end", "b08-cta"), "enter": "cut", "push": 1.06},
    ],
    "gfx": [
        flash("f0", 0, color="#fff", peak=0.7, dur=0.3),
        box_label("b-pernah", 0, ("b01-hook", "cantik", 1, -0.05), "KORANG PERNAH TAK?", top=820, size=50),
        glow_title("t-tapi", ("b01-hook", "cantik", 1, -0.05), ("b01-hook", "bentang", 1, -0.05), "CANTIK <b>TAPI…</b>", top=800, size=86, scrim=True),
        flash("f1", ("b01-hook", "bergerak-gerak", 1, -0.05)),
        glow_title("t-gerak", ("b01-hook", "bentang", 1, -0.05), ("end", "b01-hook"), "KARPET <b>BERGERAK?!</b>", top=800, size=80, scrim=True),
        box_label("b-sebelum", ("b02-belakang", "benda", 1, -0.05), ("b02-belakang", "jangan", 1, -0.05), "PERHATI SEBELUM BELI", top=880, size=46),
        glow_title("t-atas", ("b02-belakang", "jangan", 1, -0.05), ("b02-belakang", "korang", 2, -0.05), "JANGAN TENGOK <b>ATAS JE</b>", top=800, size=66, scrim=True),
        glow_title("t-belakang", ("b02-belakang", "korang", 2, -0.05), ("end", "b02-belakang"), "TENGOK <b>BELAKANG</b>", top=800, size=86, scrim=True),
        arc_label("a-kash", ("b03a-silikon", "karpet", 1, -0.05), ("b03a-silikon", "belakang", 1, -0.05), "Karpet Kashmiri", top=330, icon=SPARK),
        glow_ring("r-silikon", ("b03a-silikon", "belakang", 1, -0.05), ("b03a-silikon", "nampak", 1, -0.05), "SILIKON", cy=900, r=270, icon=DROP, size=92, scrim=True),
        dashed("d-bintik", ("b03a-silikon", "nampak", 1, -0.05), ("end", "b03a-silikon"), 540, 960, 340, 340,
               extra_html='<div class="gt" id="d-bintik-t" style="top:900px"><div class="gt-in scrim" style="transform: perspective(800px) rotateY(-12deg) rotate(-4deg)"><span class="gt-t" style="font-size:74px">BINTIK <b>GETAH</b></span></div></div>',
               extra_js="""
    tl.fromTo("#d-bintik-t .gt-t", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.32, ease: "power3.out" }, 0.15);"""),
        check_label("c-anti", ("beat", "b03b-antislip", 0.0), ("b03b-antislip", "letak", 1, -0.05), "ANTI-SLIP", 140, 760, 540, 1120, 330, 280),
        box_label("b-lantai", ("b03b-antislip", "lantai", 1, -0.05), ("b03b-antislip", "grip", 1, -0.05), "LANTAI / SIMEN", top=880, size=58),
        glow_title("t-grip", ("b03b-antislip", "grip", 1, -0.05), ("_shift", ("end", "b03b-antislip"), 0.1), "GRIP <b>ELOK!</b>", top=800, size=90, scrim=True),
        box_label("b-lari", ("b04-berlari", "anak-anak", 1, -0.05), ("b04-berlari", "dia", 1, -0.05), "ANAK BERLARI PUN OK", top=880, size=52),
        glow_title("t-takgerak", ("b04-berlari", "dia", 1, -0.05), ("end", "b04-berlari"), "TAK <b>BERGERAK</b>", top=800, size=96, scrim=True),
        box_label("b-corak", ("beat", "b07-saiz", 0.0), ("b07-saiz", "saiz", 1, -0.05), "BANYAK PILIHAN CORAK", top=880, size=50),
        glow_title("t-6xxl", ("b07-saiz", "saiz", 1, -0.05), ("_shift", ("end", "b07-saiz"), 0.1), "SAIZ SAMPAI <b>6XXL</b>", top=800, size=70, scrim=True),
        flash("f2", ("beat", "b08-cta", 0.0), dur=0.35),
        glow_title("t-promo", ("beat", "b08-cta", 0.0), ("b08-cta", "pergi", 1, -0.05), "PAYDAY <b>PROMO</b>", top=800, size=82, scrim=True),
        promo("p-card", ("b08-cta", "pergi", 1, -0.05), ("end", "b08-cta"), 150, 760, "PAYDAY SALE", "KARPET KASHMIRI", "ANTI-SLIP", "HARGA MURAH", "PILIH DESIGN & SAIZ"),
        check_label("c-stok", ("beat", "b09-end", 0.0), ("_shift", ("end", "b09-end"), 1.4), "GRAB CEPAT!", 140, 760, 540, 1120, 330, 280),
    ],
})
KV2["sfx"] = [
    {"file": "impact", "at": 0.0, "dur": 0.9, "vol": 0.3}, *ticks(0.05, 5),
    whoosh(("b01-hook", "cantik", 1, -0.05), 0), {"file": "impact", "at": ("b01-hook", "bergerak-gerak", 1, -0.05), "dur": 0.9, "vol": 0.42, "track": 6},
    *ticks(("b02-belakang", "benda", 1, -0.05), 4), whoosh(("b02-belakang", "jangan", 1, -0.05), 1), whoosh(("b02-belakang", "belakang", 1, -0.05), 2),
    {"file": "pop-a", "at": ("b03a-silikon", "silikon", 1, 0.0), "dur": 0.12, "vol": 0.4}, whoosh(("b03a-silikon", "nampak", 1, -0.05), 0),
    {"file": "pop-b", "at": ("beat", "b03b-antislip", 0.2), "dur": 0.1, "vol": 0.4}, *ticks(("b03b-antislip", "lantai", 1, -0.05), 4),
    {"file": "impact", "at": ("b03b-antislip", "grip", 1, -0.05), "dur": 0.9, "vol": 0.32, "track": 7},
    whoosh(("b04-berlari", "anak-anak", 1, -0.05), 1), whoosh(("b04-berlari", "dia", 1, -0.05), 2),
    *ticks(("beat", "b07-saiz", 0.0), 5), whoosh(("b07-saiz", "saiz", 1, -0.05), 0),
    {"file": "impact", "at": ("beat", "b08-cta", 0.0), "dur": 0.9, "vol": 0.38, "track": 6}, {"file": "pop-a", "at": ("b08-cta", "pergi", 1, -0.05), "dur": 0.12, "vol": 0.45},
    whoosh(("beat", "b09-end", 0.0), 1),
]
tuala_look(KV2)

SPECS = {"deal": DEAL, "pain": PAIN, "tuala": TUALA, "rak": RAK, "karpet-v1": KV1, "karpet-v2": KV2}
