import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 67.023
TITLE_START = 4.2
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera; no brand name on screen)
PILLS = [
    ("s1", 4.4, 6.45, "ingat beli <b>sabun yang sama</b>", None),
    ("s2", 6.75, 10.45, "tak tahu <b>betul ke tak</b>", 8.52),
    ("s3", 10.9, 14.2, "jangan tengok <b>murah je</b>", 13.72),
    ("s4", 14.5, 20.05, "seller · packaging · <b>maklumat produk</b>", 19.12),
    ("s5", 20.4, 24.0, "<b>niacinamide</b> skin brightening soap", 21.85),
    ("s6", 24.4, 27.9, "niacinamide · <b>tranexamic acid</b>", 25.8),
    ("s7", 28.2, 31.6, "glutathione · <b>alpha arbutin</b>", 30.65),
    ("s8", 32.0, 41.55, "bahan-bahan ni bantu <b>cerahkan kulit</b>", 36.75),
    ("s9", 42.0, 47.55, "tengah cari rutin <b>penjagaan kulit</b>?", None),
    ("s10", 47.9, 50.6, "jangan <b>tersilap beli</b> lepas ni", 48.79),
    ("s11", 50.9, 54.5, "sabun ni <b>NPRA notified</b>", 52.91),
    ("s12", 54.95, 59.0, "pergi ke <b>official shop</b>", 57.32),
    ("s13", 59.45, 63.3, "tengah promo · <b>bawah RM15</b>", 62.74),
    ("s14", 63.6, None, "jom <b>grab</b> laju-laju", 63.9),
]
def r(x): return f"{x:.3f}".rstrip("0").rstrip(".")
divs, js = [], []
for i, (pid, st, en, html, pulse) in enumerate(PILLS):
    end = (PILLS[i + 1][1] - 0.02) if i + 1 < len(PILLS) else TOTAL
    divs.append(f'    <div id="o-{pid}" class="ov clip" data-start="{r(st - 0.05)}" data-duration="{r(end - st + 0.05)}" data-track-index="2"><div class="sp"><span id="{pid}">{html}</span></div></div>')
    js.append(f'    tl.fromTo("#{pid}", {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }}, {r(st)});')
    if en is not None:
        js.append(f'    tl.to("#{pid}", {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, {r(en)});')
    if pulse is not None:
        js.append(f'    tl.to("#{pid}", {{ scale: 1.08, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, {r(max(pulse, st + 0.32))});')
STAR = '<svg viewBox="0 0 30 30"><path d="M15 2 L18 12 L28 15 L18 18 L15 28 L12 18 L2 15 L12 12 Z" fill="#ffe7a8"/></svg>'
tpl = open(sys.argv[2]).read()
head = tpl.split('<div id="root"')[0]
# smaller text in the top band, above her face: the soap (held at chest and face height) stays clear (user: "kecilkan sikit, turun bawah sedikit").
# Stack bottom sits just above y 1248, the lowest line TikTok/Reels/Shorts leave clear.
for a, b in [
    ("top: 990px; width: 800px", "top: 300px; width: 800px"),            # hook
    ("font-size: 44px; letter-spacing: 0.32em", "font-size: 34px; letter-spacing: 0.3em"),
    ("font-size: 116px; line-height: 1.1", "font-size: 86px; line-height: 1.1"),
    ("top: 1010px; width: 800px", "top: 300px; width: 800px"),           # title
    ("font-size: 92px; line-height: 1", "font-size: 70px; line-height: 1"),
    ("font-weight: 600; font-size: 34px", "font-weight: 600; font-size: 28px"),
    ("#root .ttl-s svg { width: 30px; height: 30px; }", "#root .ttl-s svg { width: 24px; height: 24px; }"),
    ("top: 1168px; width: 800px", "top: 410px; width: 800px"),           # pills
    ("font-size: 32px; color: #fff; padding: 10px 24px", "font-size: 28px; color: #fff; padding: 7px 20px"),
    ("top: 900px; width: 1080px; height: 420px", "top: 230px; width: 1080px; height: 300px"),  # scrim
]:
    assert a in head, a
    head = head.replace(a, b)
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{r(TOTAL)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "salam takziah untuk korang yang dah terbeli (brand) fake" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="4.1" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">TERBELI YANG FAKE?</span><span id="hk-b" class="hk-b">salam takziah!</span></div>
    </div>

    <!-- TITLE (stays on) -->
    <div id="o-title" class="ov clip" data-start="{r(TITLE_START)}" data-duration="{r(TOTAL - TITLE_START)}" data-track-index="1">
      <div class="ttl">
        <span id="tt-b" class="ttl-b">Sabun Niacinamide</span>
        <span id="tt-s" class="ttl-s">skin brightening soap {STAR}</span>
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
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 3.42);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 3.97);
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
    tl.fromTo("#tt-s", {{ opacity: 0, filter: "blur(6px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "power2.out" }}, {r(TITLE_START + 0.26)});
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
