import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 57.1
PACK = 4.5  # hook until here
LOW = 17.53  # until here the text stays above her head (she holds the pack at chest height); after it, below the face
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 4.65, 6.05, "banyak <b>pilihan set</b>", None),
    ("s2", 6.24, 8.7, "<b>3 dalam 1</b> · tanpa bedsheet", 6.56),
    ("s3", 8.88, 10.95, "<b>4 dalam 1</b> · tanpa bedsheet", 9.2),
    ("s4", 11.2, 14.3, "<b>4 dalam 1</b> · dengan <b>fitted bedsheet</b>", 13.0),
    ("s5", 14.55, 17.3, "ada juga <b>5 dalam 1</b>", 16.06),
    ("s6", 17.8, 19.75, "beza pada <b>jumlah sarung bantal</b>", 18.98),
    ("s7", 19.92, 22.0, "dan <b>kelengkapan</b> set", 20.26),
    ("s8", 22.35, 25.75, "saya ambil <b>5 dalam 1</b>", 24.28),
    ("s9", 25.98, 27.55, "korang <b>akan dapat</b>:", None),
    ("s10", 27.76, 29.75, "<b>1</b> · quilt comforter", 28.1),
    ("s11", 30.14, 32.35, "<b>2</b> · sarung bantal", 30.46),
    ("s12", 32.55, 34.5, "<b>1</b> · bantal peluk", 32.88),
    ("s13", 34.86, 37.5, "<b>1</b> · fitted bedsheet", 35.9),
    ("s14", 37.84, 39.3, "saiz pun <b>ada pilihan</b>", 38.46),
    ("s15", 39.5, 41.65, "<b>single</b> · <b>queen</b> · <b>king</b>", 40.86),
    ("s16", 41.86, 46.5, "tengah cari <b>cadar baru</b>?", 44.36),
    ("s17", 46.86, 48.7, "dapatkan <b>cadar KUN</b> ni", 48.26),
    ("s18", 48.9, 50.85, "memang <b>tak menyesal</b> beli", 49.88),
    ("s19", 51.06, 52.2, "tengah ada <b>promo</b>", 51.76),
    ("s20", 52.38, 54.15, "cepat pilih <b>saiz</b>", 53.48),
    ("s21", 54.36, 55.12, "pilih <b>corak</b>", 54.94),
    ("s22", 55.3, None, "tengok dapat <b>harga berapa</b>", 56.22),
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
    #root .top .hk { top: 270px; width: 1000px; }
    #root .top .hk-s { font-size: 40px; }
    #root .top .hk-b { font-size: 104px; }
    #root .top .ttl { top: 362px; width: 1000px; }
    #root .top .ttl-b { font-size: 96px; }
    #root .top .sp { top: 474px; width: 1000px; }
    #root .top .sp span { font-size: 34px; padding: 9px 24px; }
    #root .top .scrim { top: 0; left: 0; width: 1080px; height: 560px; background: linear-gradient(180deg, rgba(18,24,26,0.4) 0%, rgba(18,24,26,0.38) 48%, rgba(18,24,26,0.2) 72%, rgba(18,24,26,0) 100%); }  /* full-width shade: an oval looks like a stain on a white wall */
    #root .pk .ttl { top: 200px; }
    #root .pk .ttl-b { font-size: 80px; }
    #root .pk .sp { top: 294px; }
    #root .pk .scrim { height: 500px; }
  </style>"""
assert head.count("</style>") == 1
head = head.replace("</style>", top[1:])
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim0" class="ov clip top" data-start="0" data-duration="{r(PACK - 0.03)}" data-track-index="3"><div id="scrim0" class="scrim"></div></div>
    <div id="o-scrim1" class="ov clip top pk" data-start="{r(PACK)}" data-duration="{r(LOW - PACK - 0.03)}" data-track-index="3"><div id="scrim1" class="scrim"></div></div>
    <div id="o-scrim" class="ov clip" data-start="{r(LOW)}" data-duration="{r(TOTAL - LOW)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "korang jangan tersalah pilih set cadar daripada KUN ni" -->
    <div id="o-hook" class="ov clip top" data-start="0.05" data-duration="4.4" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">JANGAN TERSALAH PILIH</span><span id="hk-b" class="hk-b">set cadar KUN!</span></div>
    </div>

    <!-- TITLE (stays on) -->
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
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 0.98);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 4.2);
    tl.fromTo("#tt-c", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(PACK + 0.2)});
    tl.to("#tt-c", {{ opacity: 0, filter: "blur(8px)", duration: 0.15, ease: "power2.in" }}, {r(LOW - 0.2)});
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(LOW + 0.2)});
    tl.to("#tt-b", {{ scale: 1.08, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1 }}, 48.26);
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
