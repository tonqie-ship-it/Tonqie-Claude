"""Edit specs for the two UGC cuts. Times are anchors: (beat, word[, nth[, offset]]), ("end", beat) or ("beat", beat, sec)."""

BAG_SVG = """<svg viewBox="0 0 120 130" class="bag"><path d="M38 44 V32 a22 22 0 0 1 44 0 V44" fill="none" stroke="#111" stroke-width="9" stroke-linecap="round"/><rect x="12" y="40" width="96" height="84" rx="16" fill="#FFD400" stroke="#111" stroke-width="7"/><circle cx="40" cy="62" r="5" fill="#111"/><circle cx="80" cy="62" r="5" fill="#111"/></svg>"""
ARROW_SVG = """<svg viewBox="0 0 100 120" class="arrow"><path d="M50 8 V96 M18 66 L50 100 L82 66" fill="none" stroke="currentColor" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></svg>"""
X_SVG = """<svg viewBox="0 0 40 40" class="ico"><circle cx="20" cy="20" r="19" fill="#FF3B30"/><path d="M13 13 L27 27 M27 13 L13 27" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>"""
def CHECK_SVG(fill="#22C55E", cls="ico"):
    return f"""<svg viewBox="0 0 40 40" class="{cls}"><circle cx="20" cy="20" r="19" fill="{fill}"/><path class="tick" d="M11 21 L17.5 27.5 L29.5 14" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>"""

# ======================================================================= DEAL
DEAL = {
    "order": ["a1-hook", "a2-problem", "a3-arginine", "a4-benefit", "a5-combo", "a6-stock", "a7-cta"],
    "frames": [1.0, 1.12],
    "punch": [("a1-hook", "harga", 1, 1.06), ("a1-hook", "akal", 1, 1.06), ("a2-problem", "gugur", 1, 1.06),
              ("a5-combo", "jimat", 1, 1.07), ("a6-stock", "stok", 1, 1.06), ("a7-cta", "kuning", 1, 1.07)],
    "group_max": 3,
    "caps_upper": True,
    "highlight": ["botol", "harga", "akal", "gugur", "patah", "Elseve", "L'Oréal", "arginine", "essence", "difokus",
                  "jimat", "berbaloi", "stok", "kuning", "laju-laju", "kombo"],
    "caption_css": """
    .cg { position: absolute; left: 120px; width: 660px; bottom: 740px; text-align: center; }
    .cg-in { display: inline-block; font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 74px; line-height: 1.04;
             color: #fff; -webkit-text-stroke: 12px #000; paint-order: stroke fill; letter-spacing: -0.01em;
             text-shadow: 0 7px 0 rgba(0,0,0,.45); }
    .w { display: inline-block; }
    .hl { color: #FFD400; }""",
    "caption_js": """
      tl.set(g, { opacity: 1, visibility: "visible" }, c.start);
      tl.fromTo(g.firstElementChild, { scale: 0.7 }, { scale: 1, duration: 0.2, ease: "back.out(2.4)" }, c.start);
      ws.forEach((w, i) => tl.fromTo(w, { y: 14, opacity: 0.6 }, { y: 0, opacity: 1, duration: 0.1, ease: "power2.out" }, Math.max(c.start, c.ws[i] - 0.03)));""",
    "gfx_css": """
    .tag { display: inline-block; font-family: "Archivo Black", sans-serif; text-transform: uppercase; line-height: 1; padding: 16px 30px 18px; border: 7px solid #111; border-radius: 18px; box-shadow: 0 10px 0 #111; }
    .yel { background: #FFD400; color: #111; }
    .red { background: #FF3B30; color: #fff; }
    .blk { background: #111; color: #FFD400; border-color: #FFD400; box-shadow: 0 10px 0 rgba(0,0,0,.5); }
    .chip { display: flex; align-items: center; gap: 18px; font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 46px; color: #111; background: #fff; border: 6px solid #111; border-radius: 999px; padding: 14px 32px 14px 16px; box-shadow: 0 8px 0 #111; width: max-content; }
    .ico { width: 58px; height: 58px; flex: none; }
    .bag { width: 150px; height: 160px; }
    .arrow { width: 90px; height: 108px; color: #FFD400; }""",
    "broll": [
        {"clip": "r-bottles", "start": ("a2-problem", "shampoo", 1, -0.05), "end": ("end", "a2-problem"), "enter": "whip"},
        {"clip": "r-label", "start": ("a3-arginine", "dia"), "end": ("end", "a3-arginine"), "enter": "zoom", "push": 1.12},
        {"clip": "r-pump", "start": ("a4-benefit", "untuk"), "end": ("a4-benefit", "dan"), "enter": "whip"},
        {"clip": "r-lather", "start": ("a4-benefit", "dan"), "end": ("end", "a4-benefit"), "enter": "zoom"},
    ],
    "gfx": [
        {"id": "g-hook", "start": 0, "end": ("a1-hook", "sangat", 1, 0.3),
         "marks": {"satu": ("a1-hook", "satu", 1, -0.03), "akal": ("a1-hook", "akal")},
         "css": "#hk { position: absolute; left: 0; right: 0; top: 300px; display: flex; flex-direction: column; align-items: center; gap: 14px; } #h1 { font-size: 96px; } #h2 { font-size: 70px; }",
         "html": '<div id="hk"><div class="tag yel" id="h1">2 BOTOL</div><div class="tag red" id="h2">SATU HARGA?!</div></div>',
         "js": """
    tl.fromTo("#h1", { scale: 1.12 }, { scale: 1, duration: 0.3, ease: "expo.out" }, 0);
    tl.fromTo("#h2", { scale: 2.6, opacity: 0, rotation: -16 }, { scale: 1, opacity: 1, rotation: -4, duration: 0.24, ease: "expo.out" }, {satu});
    tl.fromTo("#h2", { x: -14 }, { x: 0, duration: 0.4, ease: "elastic.out(1, 0.3)" , immediateRender: false }, {akal});
    tl.to("#hk", { y: -60, opacity: 0, duration: 0.18, ease: "power3.in" }, {DUR} - 0.2);"""},
        {"id": "g-chips", "start": ("a2-problem", "masalah", 1, -0.1), "end": ("a2-problem", "shampoo", 1, -0.06),
         "marks": {"gugur": ("a2-problem", "gugur", 1, -0.05), "patah": ("a2-problem", "patah", 1, -0.05)},
         "css": "#chips { position: absolute; left: 120px; top: 330px; display: flex; flex-direction: column; gap: 22px; }",
         "html": f'<div id="chips"><div class="chip" id="c1">{X_SVG}Rambut gugur</div><div class="chip" id="c2">{X_SVG}Rambut cepat patah</div></div>',
         "js": """
    tl.fromTo("#c1", { x: -120, opacity: 0 }, { x: 0, opacity: 1, duration: 0.3, ease: "back.out(1.6)" }, {gugur});
    tl.fromTo("#c2", { x: -120, opacity: 0 }, { x: 0, opacity: 1, duration: 0.3, ease: "back.out(1.6)" }, {patah});
    tl.to("#chips", { x: -80, opacity: 0, duration: 0.16, ease: "power3.in" }, {DUR} - 0.17);"""},
        {"id": "g-name", "start": ("a2-problem", "l'oréal", 1, -0.08), "end": ("end", "a2-problem"),
         "css": "#nm { position: absolute; left: 0; right: 0; top: 330px; display: flex; flex-direction: column; align-items: center; gap: 24px; } #n1 { font-size: 70px; } #n2 { font-size: 50px; }",
         "html": '<div id="nm"><div class="tag yel" id="n1">L\'ORÉAL ELSEVE</div><div class="tag blk" id="n2">FALL RESIST 3X</div></div>',
         "js": """
    tl.fromTo("#n1", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.32, ease: "power3.out" }, 0);
    tl.fromTo("#n2", { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.25, ease: "back.out(1.8)" }, 0.22);
    tl.to("#nm", { opacity: 0, duration: 0.12, ease: "power2.in" }, {DUR} - 0.13);"""},
        {"id": "g-arg", "start": ("a3-arginine", "arginine", 1, -0.1), "end": ("end", "a3-arginine"),
         "css": "#ag { position: absolute; left: 0; right: 0; top: 330px; display: flex; flex-direction: column; align-items: center; gap: 10px; } #a1 { font-size: 40px; } #a2 { font-size: 78px; }",
         "html": '<div id="ag"><div class="tag blk" id="a1">KANDUNGAN UTAMA</div><div class="tag yel" id="a2">ARGININE ESSENCE</div></div>',
         "js": """
    tl.fromTo("#a1", { y: -30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.22, ease: "expo.out" }, 0);
    tl.fromTo("#a2", { scale: 0.5, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }, 0.08);
    tl.to("#ag", { opacity: 0, duration: 0.1 }, {DUR} - 0.11);"""},
        {"id": "g-benefit", "start": ("a4-benefit", "bantu", 1, -0.05), "end": ("end", "a4-benefit"),
         "marks": {"gugur": ("a4-benefit", "gugur", 1, -0.05), "patah": ("a4-benefit", "patah", 1, -0.05)},
         "css": "#bf { position: absolute; left: 120px; top: 330px; display: flex; flex-direction: column; gap: 22px; } #bt { font-size: 44px; }",
         "html": f'<div id="bf"><div class="tag blk" id="bt">BANTU RAWAT</div><div class="chip" id="k1">{CHECK_SVG()}Rambut gugur</div><div class="chip" id="k2">{CHECK_SVG()}Rambut patah</div></div>',
         "js": """
    tl.fromTo("#bt", { x: -60, opacity: 0 }, { x: 0, opacity: 1, duration: 0.25, ease: "expo.out" }, 0);
    tl.fromTo("#k1", { x: -120, opacity: 0 }, { x: 0, opacity: 1, duration: 0.3, ease: "back.out(1.6)" }, {gugur});
    tl.fromTo("#k2", { x: -120, opacity: 0 }, { x: 0, opacity: 1, duration: 0.3, ease: "back.out(1.6)" }, {patah});
    tl.to("#bf", { x: -80, opacity: 0, duration: 0.14, ease: "power3.in" }, {DUR} - 0.15);"""},
        {"id": "g-combo", "start": ("a5-combo", "kombo", 1, -0.06), "end": ("end", "a5-combo"),
         "marks": {"jimat": ("a5-combo", "jimat", 1, -0.04), "baloi": ("a5-combo", "berbaloi", 1, -0.04)},
         "css": """#burst { position: absolute; left: 640px; top: 300px; width: 250px; height: 250px; }
    #burst svg { position: absolute; inset: 0; width: 100%; height: 100%; }
    #burst .t { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; font-family: "Archivo Black", sans-serif; color: #111; line-height: .95; text-align: center; }
    #burst .t b { font-size: 50px; } #burst .t i { font-style: normal; font-size: 34px; }
    #jm { position: absolute; left: 120px; top: 520px; font-size: 58px; } #bl { position: absolute; left: 120px; top: 640px; font-size: 58px; }""",
         "html": '<div id="burst"><svg viewBox="0 0 200 200"><polygon fill="#FFD400" stroke="#111" stroke-width="6" stroke-linejoin="round" points="100,4 118,40 156,22 152,64 194,70 164,100 194,130 152,136 156,178 118,160 100,196 82,160 44,178 48,136 6,130 36,100 6,70 48,64 44,22 82,40"/></svg><div class="t"><i>COMBO</i><b>2 IN 1</b></div></div><div class="tag red" id="jm">LAGI JIMAT</div><div class="tag yel" id="bl">LAGI BERBALOI</div>',
         "js": """
    tl.fromTo("#burst", { scale: 0, rotation: -40 }, { scale: 1, rotation: 8, duration: 0.36, ease: "back.out(2.2)" }, 0);
    tl.fromTo("#jm", { scale: 0.4, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2.4)" }, {jimat});
    tl.fromTo("#bl", { scale: 0.4, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2.4)" }, {baloi});
    tl.to(["#burst", "#jm", "#bl"], { scale: 0.6, opacity: 0, duration: 0.14, ease: "power3.in" }, {DUR} - 0.15);"""},
        {"id": "g-stock", "start": ("beat", "a6-stock", 0.04), "end": ("end", "a6-stock"),
         "marks": {"stok": ("a6-stock", "stok", 1, -0.04)},
         "css": """#sk { position: absolute; left: 0; right: 0; top: 296px; display: flex; flex-direction: column; align-items: center; gap: 16px; }
    #st { font-size: 70px; }
    #bar { width: 560px; height: 40px; border: 6px solid #111; border-radius: 999px; background: #fff; box-shadow: 0 8px 0 #111; overflow: hidden; }
    #fill { width: 100%; height: 100%; background: linear-gradient(90deg, #FF3B30, #FF8A00); transform-origin: 0 50%; }
    #lb { font-family: "Montserrat", sans-serif; font-weight: 900; font-size: 34px; color: #fff; -webkit-text-stroke: 7px #111; paint-order: stroke fill; }""",
         "html": '<div id="sk"><div class="tag red" id="st">STOK TERHAD!</div><div id="bar"><div id="fill"></div></div></div>',
         "js": """
    tl.fromTo("#st", { y: -80, opacity: 0 }, { y: 0, opacity: 1, duration: 0.28, ease: "back.out(1.8)" }, 0);
    tl.fromTo("#bar", { scaleX: 0.2, opacity: 0 }, { scaleX: 1, opacity: 1, duration: 0.25, ease: "expo.out" }, 0.1);
    tl.fromTo("#fill", { scaleX: 0.92 }, { scaleX: 0.14, duration: {DUR} - 0.5, ease: "power1.in" }, 0.3);
    tl.fromTo("#st", { scale: 1 }, { scale: 1.08, duration: 0.12, ease: "power2.out", yoyo: true, repeat: 3 , immediateRender: false }, {stok});
    tl.to("#sk", { y: -50, opacity: 0, duration: 0.14, ease: "power3.in" }, {DUR} - 0.15);"""},
        {"id": "g-cta", "start": ("a7-cta", "pergi", 1, -0.1), "end": ("end", "a7-cta"),
         "marks": {"bag": ("a7-cta", "bag", 1, -0.05)},
         "css": """#ct { position: absolute; left: 120px; right: 300px; top: 790px; display: flex; align-items: center; gap: 20px; }
    #ctx { font-size: 44px; line-height: 1.05; }
    #ar { position: absolute; left: 150px; top: 1000px; }""",
         "html": f'<div id="ct"><div id="bg">{BAG_SVG}</div><div class="tag yel" id="ctx">TEKAN BAG<br>KUNING!</div></div><div id="ar">{ARROW_SVG}</div>',
         "js": """
    tl.fromTo("#bg", { scale: 0, rotation: -30 }, { scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2.2)" }, 0);
    tl.fromTo("#ctx", { x: -40, opacity: 0 }, { x: 0, opacity: 1, duration: 0.25, ease: "expo.out" }, 0.12);
    tl.fromTo("#bg", { y: 0 }, { y: -26, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 3 , immediateRender: false }, {bag});
    tl.fromTo("#ar", { y: -30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.25, ease: "power3.out" }, {bag});
    tl.fromTo("#ar", { y: 0 }, { y: 24, duration: 0.2, ease: "sine.inOut", yoyo: true, repeat: 3 , immediateRender: false }, {bag} + 0.25);"""},
    ],
    "sfx": [
        {"file": "impact", "at": ("a1-hook", "satu", 1, -0.03), "dur": 0.9, "vol": 0.45},
        {"file": "pop-a", "at": ("a1-hook", "akal"), "dur": 0.12, "vol": 0.35},
        {"file": "pop-a", "at": ("a2-problem", "gugur", 1, -0.05), "dur": 0.12, "vol": 0.4},
        {"file": "pop-b", "at": ("a2-problem", "patah", 1, -0.05), "dur": 0.1, "vol": 0.4},
        {"file": "whoosh-a", "at": ("a2-problem", "shampoo", 1, -0.05), "lead": 0.24, "dur": 0.45, "vol": 0.45},
        {"file": "whoosh-c", "at": ("a3-arginine", "dia"), "lead": 0.3, "dur": 0.55, "vol": 0.45},
        {"file": "pop-b", "at": ("a3-arginine", "arginine", 1, -0.02), "dur": 0.1, "vol": 0.4},
        {"file": "whoosh-b", "at": ("a4-benefit", "untuk"), "lead": 0.12, "dur": 0.38, "vol": 0.45},
        {"file": "pop-a", "at": ("a4-benefit", "gugur", 1, -0.05), "dur": 0.12, "vol": 0.38},
        {"file": "whoosh-a", "at": ("a4-benefit", "dan"), "lead": 0.24, "dur": 0.45, "vol": 0.4},
        {"file": "pop-b", "at": ("a4-benefit", "patah", 1, -0.05), "dur": 0.1, "vol": 0.38},
        {"file": "pop-a", "at": ("a5-combo", "kombo", 1, -0.06), "dur": 0.12, "vol": 0.45},
        {"file": "pop-b", "at": ("a5-combo", "jimat", 1, -0.04), "dur": 0.1, "vol": 0.4},
        {"file": "pop-a", "at": ("a5-combo", "berbaloi", 1, -0.04), "dur": 0.12, "vol": 0.4},
        {"file": "whoosh-b", "at": ("beat", "a6-stock", 0.04), "lead": 0.1, "dur": 0.38, "vol": 0.4},
        {"file": "pop-a", "at": ("a7-cta", "pergi", 1, -0.1), "dur": 0.12, "vol": 0.45},
        {"file": "pop-b", "at": ("a7-cta", "bag", 1, -0.05), "dur": 0.1, "vol": 0.4},
    ],
}

# ======================================================================= PAIN
P_CSS = """
    .pf { font-family: "Poppins", sans-serif; font-weight: 800; }
    .serif { font-family: "Playfair Display", serif; font-style: italic; font-weight: 700; }
    .glass { background: rgba(58, 12, 20, .82); border: 2px solid rgba(242, 184, 162, .7); border-radius: 30px; box-shadow: 0 18px 50px rgba(0,0,0,.35); }
    .rose { color: #F2B8A2; } .cream { color: #FFF4EE; }
    .ico { width: 54px; height: 54px; flex: none; }
    .bag { width: 120px; height: 130px; }
    .arrow { width: 80px; height: 96px; color: #FFF4EE; }"""
PAIN = {
    "order": ["a1-hook", "a2-switch", "a3-product", "a4-arginine", "a5-benefit", "a6-deal", "a7-cta"],
    "frames": [1.0, 1.1],
    "punch": [("a1-hook", "penuh", 2, 1.05), ("a1-hook", "lantai", 1, 1.06), ("a2-switch", "tukar", 1, 1.08),
              ("a4-arginine", "arginine", 1, 1.06), ("a6-deal", "akal", 1, 1.07), ("a7-cta", "kuning", 1, 1.06)],
    "group_max": 4,
    "caps_upper": False,
    "highlight": ["mandi", "sikat", "lantai", "tukar", "shampoo", "Elseve", "L'Oréal", "arginine", "essence", "gugur", "patah",
                  "harga", "akal", "kuning", "dua", "botol"],
    "caption_css": """
    .cg { position: absolute; left: 120px; width: 660px; bottom: 740px; text-align: center; }
    .cg-in { display: inline-block; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 64px; line-height: 1.12; color: #fff;
             -webkit-text-stroke: 3px rgba(40, 6, 12, .9); paint-order: stroke fill; text-shadow: 0 4px 22px rgba(30, 4, 10, .85), 0 2px 4px rgba(0,0,0,.6); }
    .w { display: inline-block; }
    .hl { color: #F7C6B2; }""",
    "caption_js": """
      tl.set(g, { opacity: 1, visibility: "visible" }, c.start);
      tl.fromTo(g.firstElementChild, { y: 16, filter: "blur(6px)" }, { y: 0, filter: "blur(0px)", duration: 0.16, ease: "power4.out" }, c.start);
      ws.forEach((w, i) => tl.fromTo(w, { opacity: 0.62 }, { opacity: 1, duration: 0.08, ease: "none" }, Math.max(c.start, c.ws[i] - 0.03)));""",
    "gfx_css": P_CSS,
    "broll": [
        {"clip": "r-hero", "start": ("a2-switch", "shampoo", 1, -0.05), "end": ("end", "a2-switch"), "enter": "zoom", "push": 1.1},
        {"clip": "r-close", "start": ("a3-product", "l'oréal", 1, -0.06), "end": ("end", "a3-product"), "enter": "whip"},
        {"clip": "r-gel", "start": ("a5-benefit", "untuk"), "end": ("a5-benefit", "dan"), "enter": "whip"},
        {"clip": "r-foam", "start": ("a5-benefit", "dan"), "end": ("end", "a5-benefit"), "enter": "zoom"},
        {"clip": "r-duo", "start": ("beat", "a6-deal", 0.0), "end": ("a6-deal", "dengan", 1, -0.02), "enter": "zoom", "push": 1.12},
    ],
    "gfx": [
        {"id": "p-hook", "start": 0, "end": ("a1-hook", "penuh", 1, 0.1),
         "marks": {"mandi": ("a1-hook", "mandi", 1, -0.04)},
         "css": """#ph { position: absolute; left: 120px; right: 120px; top: 330px; text-align: center; }
    #ph1 { font-size: 84px; line-height: 1; color: #FFF4EE; text-shadow: 0 4px 24px rgba(30,4,10,.8); }
    #ph2 { display: inline-block; margin-top: 12px; font-size: 54px; padding: 10px 30px 12px; border-radius: 999px; background: #F2B8A2; color: #3A0C14; }""",
         "html": '<div id="ph"><div id="ph1" class="serif">Rambut gugur</div><div id="ph2" class="pf">setiap kali mandi?</div></div>',
         "js": """
    tl.fromTo("#ph1", { scale: 1.08 }, { scale: 1, duration: 0.4, ease: "expo.out" }, 0);
    tl.fromTo("#ph2", { scaleX: 0.3, opacity: 0.0 }, { scaleX: 1, opacity: 1, duration: 0.3, ease: "expo.out" }, {mandi});
    tl.to("#ph", { y: -40, opacity: 0, filter: "blur(8px)", duration: 0.2, ease: "power3.in" }, {DUR} - 0.21);"""},
        {"id": "p-switch", "start": ("a2-switch", "shampoo", 1, -0.05), "end": ("end", "a2-switch"),
         "css": """#sw { position: absolute; left: 120px; right: 120px; top: 320px; text-align: center; }
    #sw1 { font-size: 84px; line-height: 1; color: #FFF4EE; text-shadow: 0 4px 26px rgba(30,4,10,.85); }
    #swl { height: 10px; width: 430px; margin: 14px auto 0; background: #F2B8A2; border-radius: 10px; transform-origin: 0 50%; }""",
         "html": '<div id="sw"><div id="sw1" class="serif">Masa untuk tukar.</div><div id="swl"></div></div>',
         "js": """
    tl.fromTo("#sw1", { opacity: 0, filter: "blur(10px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.2, ease: "power4.out" }, 0);
    tl.fromTo("#swl", { scaleX: 0 }, { scaleX: 1, duration: 0.45, ease: "power3.inOut" }, 0.15);
    tl.to("#sw", { opacity: 0, duration: 0.12 }, {DUR} - 0.13);"""},
        {"id": "p-name", "start": ("a3-product", "l'oréal", 1, 0.05), "end": ("end", "a3-product"),
         "css": """#nm { position: absolute; left: 150px; right: 150px; top: 320px; padding: 30px 30px 34px; text-align: center; }
    #nm1 { font-size: 30px; letter-spacing: .34em; }
    #nm2 { font-size: 92px; line-height: 1.02; margin-top: 6px; }
    #nm3 { font-size: 34px; margin-top: 10px; letter-spacing: .08em; }""",
         "html": '<div id="nm" class="glass"><div id="nm1" class="pf rose">L\'ORÉAL PARIS</div><div id="nm2" class="serif cream">Elseve</div><div id="nm3" class="pf rose">FALL RESIST 3X</div></div>',
         "js": """
    tl.fromTo("#nm", { y: 40, opacity: 0, scale: 0.94 }, { y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "expo.out" }, 0);
    tl.fromTo(["#nm1", "#nm2", "#nm3"], { opacity: 0, filter: "blur(6px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.15, stagger: 0.08 }, 0.12);
    tl.to("#nm", { y: -30, opacity: 0, duration: 0.16, ease: "power3.in" }, {DUR} - 0.17);"""},
        {"id": "p-arg", "start": ("a4-arginine", "dia", 1, -0.05), "end": ("end", "a4-arginine"),
         "css": """#ar { position: absolute; left: 120px; top: 780px; display: flex; align-items: center; gap: 22px; padding: 22px 34px 22px 22px; }
    #drop { width: 96px; height: 96px; flex: none; }
    #ar1 { font-size: 28px; letter-spacing: .2em; } #ar2 { font-size: 64px; line-height: 1.02; }""",
         "html": '<div id="ar" class="glass"><svg id="drop" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#F2B8A2"/><path d="M50 20 C62 38 70 48 70 60 a20 20 0 0 1 -40 0 C30 48 38 38 50 20 Z" fill="#3A0C14"/><circle cx="43" cy="60" r="6" fill="#F2B8A2"/></svg><div><div id="ar1" class="pf rose">KANDUNGAN</div><div id="ar2" class="serif cream">Arginine Essence</div></div></div>',
         "js": """
    tl.fromTo("#ar", { x: -140, opacity: 0 }, { x: 0, opacity: 1, duration: 0.42, ease: "expo.out" }, 0);
    tl.fromTo("#drop", { scale: 0, rotation: -90 }, { scale: 1, rotation: 0, duration: 0.4, ease: "back.out(1.8)" }, 0.12);
    tl.to("#ar", { x: -100, opacity: 0, duration: 0.18, ease: "power3.in" }, {DUR} - 0.19);"""},
        {"id": "p-benefit", "start": ("a5-benefit", "bantu", 1, -0.05), "end": ("beat", "a6-deal", 0.75),
         "marks": {"gugur": ("a5-benefit", "gugur", 1, -0.05), "patah": ("a5-benefit", "patah", 1, -0.05)},
         "css": """#bf { position: absolute; left: 150px; right: 150px; top: 320px; padding: 28px 34px 30px; }
    #bh { font-size: 60px; margin-bottom: 14px; }
    .row { display: flex; align-items: center; gap: 18px; font-size: 44px; margin-top: 12px; }""",
         "html": f'<div id="bf" class="glass"><div id="bh" class="serif cream">Bantu rawat</div><div class="row pf cream" id="r1">{CHECK_SVG("#F2B8A2")}Rambut gugur</div><div class="row pf cream" id="r2">{CHECK_SVG("#F2B8A2")}Rambut cepat patah</div></div>',
         "js": """
    tl.fromTo("#bf", { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "expo.out" }, 0);
    tl.fromTo("#r1", { opacity: 0.3, x: -12 }, { opacity: 1, x: 0, duration: 0.25, ease: "expo.out" }, {gugur});
    tl.fromTo("#r1 .tick", { strokeDasharray: 40, strokeDashoffset: 40 }, { strokeDashoffset: 0, duration: 0.25, ease: "power2.out" }, {gugur} + 0.05);
    tl.fromTo("#r2", { opacity: 0.3, x: -12 }, { opacity: 1, x: 0, duration: 0.25, ease: "expo.out" }, {patah});
    tl.fromTo("#r2 .tick", { strokeDasharray: 40, strokeDashoffset: 40 }, { strokeDashoffset: 0, duration: 0.25, ease: "power2.out" }, {patah} + 0.05);
    tl.to("#bf", { opacity: 0, duration: 0.14 }, {DUR} - 0.15);"""},
        {"id": "p-deal", "start": ("a6-deal", "satu", 1, -0.1), "end": ("beat", "a7-cta", 0.5), "z": 25,
         "marks": {"akal": ("a6-deal", "akal")},
         "css": """#fl { position: absolute; inset: 0; background: #FFF4EE; }
    #dl { position: absolute; left: 120px; width: 660px; top: 720px; text-align: center; padding: 26px 20px 30px; }
    #dl1 { font-size: 42px; letter-spacing: .12em; } #dl2 { font-size: 100px; line-height: 1; margin-top: 4px; }
    #dl3 { display: inline-block; margin-top: 14px; font-size: 40px; padding: 8px 26px 10px; border-radius: 999px; background: #F2B8A2; color: #3A0C14; }""",
         "html": '<div id="fl" data-layout-ignore></div><div id="dl" class="glass"><div id="dl1" class="pf rose">2 BOTOL</div><div id="dl2" class="serif cream">1 harga</div></div>',
         "js": """
    tl.fromTo("#fl", { opacity: 0.85 }, { opacity: 0, duration: 0.28, ease: "power2.out" }, 0.08);
    tl.fromTo("#dl", { scale: 0.6, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.42, ease: "back.out(1.7)" }, 0.08);
    tl.fromTo("#dl2", { scale: 1 }, { scale: 1.08, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }, {akal});
    tl.to("#dl", { y: -40, opacity: 0, duration: 0.16, ease: "power3.in" }, {DUR} - 0.17);"""},
        {"id": "p-cta", "start": ("a7-cta", "pergi", 1, -0.1), "end": ("end", "a7-cta"),
         "marks": {"bag": ("a7-cta", "bag", 1, -0.05)},
         "css": """#ct { position: absolute; left: 120px; right: 300px; top: 800px; display: flex; align-items: center; gap: 22px; padding: 18px 30px 18px 18px; border-radius: 999px; }
    #ctt { font-size: 42px; line-height: 1.05; }
    #car { position: absolute; left: 150px; top: 1010px; }""",
         "html": f'<div id="ct" class="glass"><div id="cbg">{BAG_SVG}</div><div id="ctt" class="pf cream">Tekan <span class="rose">beg kuning</span></div></div><div id="car">{ARROW_SVG}</div>',
         "js": """
    tl.fromTo("#ct", { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "expo.out" }, 0);
    tl.fromTo("#cbg", { scale: 0, rotation: -25 }, { scale: 1, rotation: 0, duration: 0.42, ease: "back.out(2)" }, 0.08);
    tl.fromTo("#car", { y: -30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.25, ease: "power3.out" }, {bag});
    tl.fromTo("#car", { y: 0 }, { y: 22, duration: 0.22, ease: "sine.inOut", yoyo: true, repeat: 3 , immediateRender: false }, {bag} + 0.25);"""},
    ],
    "sfx": [
        {"file": "pop-b", "at": ("a1-hook", "mandi", 1, -0.04), "dur": 0.1, "vol": 0.35},
        {"file": "whoosh-c", "at": ("a1-hook", "penuh", 1, 0.1), "lead": 0.2, "dur": 0.55, "vol": 0.3},
        {"file": "whoosh-a", "at": ("a2-switch", "shampoo", 1, -0.05), "lead": 0.24, "dur": 0.45, "vol": 0.45},
        {"file": "whoosh-b", "at": ("a3-product", "l'oréal", 1, -0.06), "lead": 0.12, "dur": 0.38, "vol": 0.45},
        {"file": "pop-a", "at": ("a4-arginine", "dia", 1, -0.05), "dur": 0.12, "vol": 0.38},
        {"file": "whoosh-c", "at": ("a5-benefit", "untuk"), "lead": 0.3, "dur": 0.55, "vol": 0.42},
        {"file": "pop-b", "at": ("a5-benefit", "gugur", 1, -0.05), "dur": 0.1, "vol": 0.36},
        {"file": "whoosh-a", "at": ("a5-benefit", "dan"), "lead": 0.24, "dur": 0.45, "vol": 0.4},
        {"file": "pop-a", "at": ("a5-benefit", "patah", 1, -0.05), "dur": 0.12, "vol": 0.36},
        {"file": "whoosh-b", "at": ("beat", "a6-deal", 0.0), "lead": 0.0, "dur": 0.38, "vol": 0.4},
        {"file": "riser", "at": ("a6-deal", "satu", 1, -0.02), "lead": 1.15, "dur": 1.2, "vol": 0.3},
        {"file": "impact", "at": ("a6-deal", "satu", 1, -0.02), "dur": 0.9, "vol": 0.42, "track": 6},
        {"file": "pop-b", "at": ("a6-deal", "akal"), "dur": 0.1, "vol": 0.4},
        {"file": "pop-a", "at": ("a7-cta", "pergi", 1, -0.1), "dur": 0.12, "vol": 0.42},
    ],
}

SPECS = {"deal": DEAL, "pain": PAIN}
