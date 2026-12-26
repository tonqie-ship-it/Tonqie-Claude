import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 72.767
TITLE_START = 6.2
PACK = 18.67  # flat shot of the two packs: text stays at the very top, clear of the KUN labels
LOW = 24.0  # until here she sits far from the camera with the packs in the middle, so the text goes above her head; after it, below the face
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 6.35, 10.8, "sekarang <b>macam-macam jenama</b> cadar", 8.92),
    ("s2", 11.15, 13.0, "bukan <b>tak nak tukar</b> cadar", 12.14),
    ("s3", 13.25, 15.32, "nak yang <b>betul-betul selesa</b>", 14.36),
    ("s4", 15.55, 18.4, "<b>cantik</b> · <b>mampu milik</b>", 17.4),
    ("s5", 19.5, 22.2, "yang ni <b>KUN AirySoft</b>", 21.12),
    ("s6", 22.42, 23.78, "edisi <b>Christmas Special</b>", 22.8),
    ("s7", 24.4, 27.35, "kombinasi <b>pink</b> + <b>hijau lembut</b>", 25.92),
    ("s8", 27.55, 29.7, "memang nampak <b>manis</b>", 28.28),
    ("s9", 30.6, 33.6, "guna teknologi <b>AirySoft</b>", 32.56),
    ("s10", 33.82, 36.0, "ciri <b>breathable</b> · <b>airy flow</b>", 34.22),
    ("s11", 36.3, 39.6, "pilihan set · <b>3 dalam 1</b>", 38.32),
    ("s12", 39.84, 42.2, "<b>4 dalam 1</b> · <b>5 dalam 1</b>", 41.02),
    ("s13", 42.42, 46.1, "saya pilih siap <b>fitted bedsheet</b>", 44.78),
    ("s14", 46.6, 50.25, "untuk yang nak <b>tukar cadar</b>", 48.6),
    ("s15", 50.45, 52.4, "atau pasangan <b>baru kahwin</b>", 51.7),
    ("s16", 53.0, 56.15, "dah sampai <b>sejuta lebih</b> terjual", 53.9),
    ("s17", 56.38, 59.8, "memang <b>ramai sangat suka</b>", 57.46),
    ("s18", 60.25, 62.15, "sekarang tengah ada <b>promo</b>", 61.56),
    ("s19", 62.35, 65.5, "nak dapatkan <b>cadar KUN</b> ni?", 64.02),
    ("s20", 65.7, 68.3, "buat pilihan <b>corak</b>", 67.36),
    ("s21", 68.5, 70.0, "pilih <b>saiz</b>", 69.26),
    ("s22", 70.22, None, "tengok dapat <b>harga berapa</b>", 71.34),
]
def r(x): return f"{x:.3f}".rstrip("0").rstrip(".")
divs, js = [], []
for i, (pid, st, en, html, pulse) in enumerate(PILLS):
    end = min(PILLS[i + 1][1] - 0.02, en + 0.2) if i + 1 < len(PILLS) else TOTAL
    divs.append(f'    <div id="o-{pid}" class="ov clip{" top" if st < PACK else " top pk" if st < LOW else ""}" data-start="{r(st - 0.05)}" data-duration="{r(end - st + 0.05)}" data-track-index="2"><div class="sp"><span id="{pid}">{html}</span></div></div>')
    js.append(f'    tl.fromTo("#{pid}", {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }}, {r(st)});')
    if en is not None:
        js.append(f'    tl.to("#{pid}", {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, {r(en)});')
    if pulse is not None:
        js.append(f'    tl.to("#{pid}", {{ scale: 1.08, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, {r(max(pulse, st + 0.32))});')
STAR = '<svg viewBox="0 0 30 30"><path d="M15 2 L18 12 L28 15 L18 18 L15 28 L12 18 L2 15 L12 12 Z" fill="#ffe7a8"/></svg>'
tpl = open(sys.argv[2]).read()
head = tpl.split('<div id="root"')[0]
# lower band: below her face, above y 1248 (TikTok/Reels/Shorts cover what is lower); a soft scrim keeps it readable over the box and hands.
for a, b in [
    ("top: 990px; width: 800px", "top: 1108px; width: 800px"),            # hook
    ("font-size: 44px; letter-spacing: 0.32em", "font-size: 34px; letter-spacing: 0.16em"),
    ("font-size: 116px; line-height: 1.1", "font-size: 86px; line-height: 1.1"),
    ("top: 1010px; width: 800px", "top: 1118px; width: 800px"),           # title
    ("font-size: 92px; line-height: 1", "font-size: 68px; line-height: 1"),
    ("font-weight: 600; font-size: 34px", "font-weight: 600; font-size: 28px"),
    ("#root .ttl-s svg { width: 30px; height: 30px; }", "#root .ttl-s svg { width: 24px; height: 24px; }"),
    ("top: 1168px; width: 800px", "top: 1200px; width: 800px"),           # pills
    ("font-size: 32px; color: #fff; padding: 10px 24px", "font-size: 28px; color: #fff; padding: 7px 20px"),
    ("top: 900px; width: 1080px; height: 420px", "top: 972px; width: 1080px; height: 420px"),  # scrim
    ("radial-gradient(70% 50% at 42% 50%, rgba(10,8,6,0.5) 0%, rgba(10,8,6,0.3) 55%, rgba(10,8,6,0) 100%)",  # softer and fades out before the frame edge, so no band shows on light walls
     "radial-gradient(42% 44% at 41% 48%, rgba(10,8,6,0.62) 0%, rgba(10,8,6,0.46) 35%, rgba(10,8,6,0.1) 72%, rgba(10,8,6,0) 100%)"),
    ("text-shadow: 0 3px 18px rgba(0,0,0,0.6), 0 0 24px rgba(255,236,214,0.4)", "text-shadow: 0 2px 5px rgba(0,0,0,0.55), 0 3px 18px rgba(0,0,0,0.65)"),
]:
    assert a in head, a
    head = head.replace(a, b)
top = """
    #root .top .hk { top: 330px; width: 1000px; }
    #root .top .hk-s { font-size: 44px; }
    #root .top .hk-b { font-size: 118px; }
    #root .top .ttl { top: 362px; width: 1000px; }
    #root .top .ttl-b { font-size: 96px; }
    #root .top .sp { top: 474px; width: 1000px; }
    #root .top .sp span { font-size: 34px; padding: 9px 24px; }
    #root .top .scrim { top: 220px; background: radial-gradient(48% 46% at 50% 48%, rgba(10,8,6,0.55) 0%, rgba(10,8,6,0.4) 35%, rgba(10,8,6,0.1) 72%, rgba(10,8,6,0) 100%); }
    #root .pk .ttl { top: 186px; }
    #root .pk .ttl-b { font-size: 80px; }
    #root .pk .sp { top: 280px; }
    #root .pk .scrim { top: 30px; }
  </style>"""
assert head.count("</style>") == 1
head = head.replace("</style>", top[1:])
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim0" class="ov clip top" data-start="0" data-duration="{r(PACK - 0.03)}" data-track-index="3"><div id="scrim0" class="scrim"></div></div>
    <div id="o-scrim1" class="ov clip top pk" data-start="{r(PACK)}" data-duration="{r(LOW - PACK - 0.03)}" data-track-index="3"><div id="scrim1" class="scrim"></div></div>
    <div id="o-scrim" class="ov clip" data-start="{r(LOW)}" data-duration="{r(TOTAL - LOW)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "patutlah korang, cadar KUN kan, dia dah terjual lebih 1.5 juta" -->
    <div id="o-hook" class="ov clip top" data-start="0.05" data-duration="6" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">PATUTLAH CADAR KUN</span><span id="hk-b" class="hk-b">1.5 juta terjual!</span></div>
    </div>

    <!-- TITLE (stays on) -->
    <div id="o-title0" class="ov clip top" data-start="{r(TITLE_START)}" data-duration="{r(PACK - 0.03 - TITLE_START)}" data-track-index="1">
      <div class="ttl"><span id="tt-a" class="ttl-b">Cadar KUN</span></div>
    </div>
    <div id="o-title1" class="ov clip top pk" data-start="{r(PACK + 0.1)}" data-duration="{r(LOW - PACK - 0.13)}" data-track-index="1">
      <div class="ttl"><span id="tt-c" class="ttl-b">Cadar KUN</span></div>
    </div>
    <div id="o-title" class="ov clip" data-start="{r(LOW + 0.1)}" data-duration="{r(TOTAL - LOW - 0.1)}" data-track-index="1">
      <div class="ttl"><span id="tt-b" class="ttl-b">Cadar KUN</span></div>
    </div>

    <!-- SPEC LINES (one at a time, only what she says) -->
{chr(10).join(divs)}
  </div>

  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#scrim0", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power1.out" }}, 0);
    tl.to("#scrim0", {{ opacity: 0, duration: 0.12, ease: "power1.in" }}, {r(PACK - 0.18)});
    tl.fromTo("#scrim1", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power1.out" }}, {r(PACK + 0.05)});
    tl.to("#scrim1", {{ opacity: 0, duration: 0.12, ease: "power1.in" }}, {r(LOW - 0.18)});
    tl.fromTo("#scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power1.out" }}, {r(LOW + 0.05)});
    tl.fromTo("#hk-s", {{ opacity: 0, scale: 1.25, filter: "blur(6px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.08);
    tl.fromTo("#hk-b", {{ opacity: 0, y: 18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out" }}, 0.3);
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 2.98);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 5.75);
    tl.fromTo("#tt-a", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
    tl.to("#tt-a", {{ opacity: 0, filter: "blur(8px)", duration: 0.15, ease: "power2.in" }}, {r(PACK - 0.2)});
    tl.fromTo("#tt-c", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(PACK + 0.2)});
    tl.to("#tt-c", {{ opacity: 0, filter: "blur(8px)", duration: 0.15, ease: "power2.in" }}, {r(LOW - 0.2)});
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(LOW + 0.2)});
    tl.to("#tt-c", {{ scale: 1.08, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1 }}, 21.12);
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
