import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 68.633
TITLE_START = 4.93
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 5.36, 9.6, "bau dia <b>bukan sama je</b> sampai habis", 8.02),
    ("s2", 10.04, 12.3, "yang pertama · <b>top note</b>", 11.24),
    ("s3", 12.75, 15.8, "<b>first time</b> bila korang spray", 14.58),
    ("s4", 19.95, 22.1, "bau dia <b>segar</b> macam <b>citrus</b>", 21.58),
    ("s5", 22.56, 24.8, "yang kedua · <b>middle note</b>", 23.9),
    ("s6", 25.14, 27.65, "bau first tadi <b>dah berkurang</b>", 26.94),
    ("s7", 27.86, 30.05, "naik pula <b>bau tengah</b>", 29.3),
    ("s8", 30.22, 31.8, "yang ini lebih <b>menyerlah</b>", 31.08),
    ("s9", 34.38, 36.1, "korang akan bau <b>segar</b>", 35.56),
    ("s10", 36.28, 38.0, "dan sedikit <b>floral</b>", 36.88),
    ("s11", 38.76, 40.75, "yang last · <b>base note</b>", 40.02),
    ("s12", 41.0, 42.4, "ini bau yang <b>tinggal</b>", 41.74),
    ("s13", 42.56, 44.65, "lepas perfume dah <b>berkembang</b>", 43.54),
    ("s14", 45.46, 47.1, "untuk <b>Dusk Anchor</b> ni", 45.8),
    ("s15", 47.32, 49.4, "ada karakter <b>bau kayu</b>", 48.38),
    ("s16", 49.98, 51.25, "yang lebih <b>warm</b>", 50.78),
    ("s17", 51.62, 55.2, "suka bau yang <b>berubah-ubah</b>?", 54.0),
    ("s18", 55.8, 58.1, "<b>tak menyengat</b> sangat", 56.5),
    ("s19", 58.3, 59.35, "boleh <b>consider</b> tau", 58.76),
    ("s20", 59.52, 62.4, "grab <b>Dusk Anchor</b> ni", 60.72),
    ("s21", 64.5, 65.95, "buat <b>pilihan saiz</b>", 64.8),
    ("s22", 66.22, None, "tengok dapat <b>harga berapa</b>", 67.72),
]
def r(x): return f"{x:.3f}".rstrip("0").rstrip(".")
divs, js = [], []
for i, (pid, st, en, html, pulse) in enumerate(PILLS):
    end = min(PILLS[i + 1][1] - 0.02, en + 0.2) if i + 1 < len(PILLS) else TOTAL
    divs.append(f'    <div id="o-{pid}" class="ov clip" data-start="{r(st - 0.05)}" data-duration="{r(end - st + 0.05)}" data-track-index="2"><div class="sp"><span id="{pid}">{html}</span></div></div>')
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
    #root .hk, #root .ttl, #root .sp { left: 40px; width: 1000px; text-align: center; }
    #root .hk { top: 162px; } #root .hk-s { font-size: 34px; } #root .hk-b { font-size: 88px; }
    #root .ttl { top: 148px; } #root .ttl-b { font-size: 68px; }
    #root .sp { top: 221px; } #root .sp span { font-size: 32px; padding: 7px 22px; }
    #root .scrim { top: 0; left: 0; width: 1080px; height: 490px; background: linear-gradient(180deg, rgba(10,12,16,0.5) 0%, rgba(10,12,16,0.42) 50%, rgba(10,12,16,0.16) 78%, rgba(10,12,16,0) 100%); }
  </style>"""  # the text sits on the dark car ceiling above the head: the products are held where the lower band would be
assert head.count("</style>") == 1; head = head.replace("</style>", top.lstrip("\n"))
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{r(TOTAL)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "abang-abang tahu tak, perfume ni sebenarnya kan dia ada beberapa tahap bau" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="4.82" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">ABANG-ABANG TAHU TAK?</span><span id="hk-b" class="hk-b">perfume ada tahap bau</span></div>
    </div>

    <!-- TITLE (stays on) -->
    <div id="o-title" class="ov clip" data-start="{r(TITLE_START)}" data-duration="{r(TOTAL - TITLE_START)}" data-track-index="1">
      <div class="ttl">
        <span id="tt-b" class="ttl-b">Solacity Dusk Anchor</span>
      </div>
    </div>

    <!-- SPEC LINES (one at a time, only what she says) -->
{chr(10).join(divs)}
  </div>

  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power1.out" }}, 0);
    tl.fromTo("#hk-s", {{ opacity: 0, scale: 1.25, filter: "blur(6px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.08);
    tl.fromTo("#hk-b", {{ opacity: 0, y: 18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out" }}, 0.3);
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 3.66);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 4.7);
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
    tl.to("#tt-b", {{ scale: 1.08, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1 }}, 45.8);
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
