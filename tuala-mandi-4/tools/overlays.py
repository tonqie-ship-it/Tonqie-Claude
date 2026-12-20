import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 44.13
TITLE_START = 3.02
# id, start, end(out tween time or None = hold), html, pulse time
PILLS = [
    ("s1", 3.07, 4.86, "tengah cari <b>tuala baru</b>?", None),
    ("s2", 5.13, 9.45, "tuala lama dah <b>lusuh</b>?", 7.39),
    ("s3", 9.72, 13.29, "saiz besar · <b>70 × 140 cm</b>", 11.81),
    ("s4", 13.56, 16.4, "<b>mak-mak</b> pun boleh pakai", None),
    ("s5", 16.62, 18.59, "atas dada · <b>sampai bawah lutut</b>", None),
    ("s6", 18.86, 22.33, "<b>lembut</b> · basuh <b>tak turun warna</b>", 21.53),
    ("s7", 22.6, 24.05, "<b>cepat kering</b>", None),
    ("s8", 24.32, 26.44, "banyak <b>pilihan warna</b> cantik", None),
    ("s9", 26.71, 31.4, "promosi <b>sehingga 50%</b>", 28.06),
    ("s10", 31.62, 33.64, "sekarang <b>beli 1 percuma 2</b>", 31.66),
    ("s11", 33.91, 37.0, "dapat <b>3 helai</b> · harga mampu milik", 34.34),
    ("s12", 37.27, None, "<b>payday sale</b> · pilih warna sendiri", 37.65),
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
# smaller text, lower band, so the towel stays visible (user: "kecilkan sikit, turun bawah sedikit").
# Stack bottom sits just above y 1248, the lowest line TikTok/Reels/Shorts leave clear.
for a, b in [
    ("top: 990px; width: 800px", "top: 1086px; width: 800px"),            # hook
    ("font-size: 44px; letter-spacing: 0.32em", "font-size: 34px; letter-spacing: 0.3em"),
    ("font-size: 116px; line-height: 1.1", "font-size: 86px; line-height: 1.1"),
    ("top: 1010px; width: 800px", "top: 1086px; width: 800px"),           # title
    ("font-size: 92px; line-height: 1", "font-size: 70px; line-height: 1"),
    ("font-weight: 600; font-size: 34px", "font-weight: 600; font-size: 28px"),
    ("#root .ttl-s svg { width: 30px; height: 30px; }", "#root .ttl-s svg { width: 24px; height: 24px; }"),
    ("top: 1168px; width: 800px", "top: 1194px; width: 800px"),           # pills
    ("font-size: 32px; color: #fff; padding: 10px 24px", "font-size: 28px; color: #fff; padding: 7px 20px"),
    ("top: 900px; width: 1080px; height: 420px", "top: 1030px; width: 1080px; height: 260px"),  # scrim
    ("  </style>", "    #root .pl { position: absolute; left: 105px; top: 788px; width: 300px; text-align: center; white-space: nowrap; }\n    #root .pl span { display: inline-block; font-weight: 700; font-size: 28px; color: #fff; padding: 6px 16px; border-radius: 30px;\n      background: rgba(20,16,14,0.6); border: 1.5px solid rgba(255,236,214,0.55); }\n    #root .pl b { font-weight: 900; color: #ffe7a8; }\n  </style>"),  # PiP label
]:
    assert a in head, a
    head = head.replace(a, b)
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{r(TOTAL)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK over the water demo: "yang ini kan serap air" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="2.95" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">TUALA MANDI NI</span><span id="hk-b" class="hk-b">serap air!</span></div>
    </div>

    <!-- TITLE (stays on) -->
    <div id="o-title" class="ov clip" data-start="{r(TITLE_START)}" data-duration="{r(TOTAL - TITLE_START)}" data-track-index="1">
      <div class="ttl">
        <span id="tt-b" class="ttl-b">Tuala Mandi</span>
        <span id="tt-s" class="ttl-s">serap air · lembut {STAR}</span>
      </div>
    </div>

    <!-- SPEC LINES (one at a time, only what she says) -->
{chr(10).join(divs)}

    <!-- label under the water-demo card (card itself is in index.html) -->
    <div id="o-piplbl" class="ov clip" data-start="26.7" data-duration="7.1" data-track-index="4"><div class="pl"><span id="pl">demo <b>serap air</b></span></div></div>
  </div>

  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power1.out" }}, 0);
    tl.fromTo("#hk-s", {{ opacity: 0, scale: 1.25, filter: "blur(6px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.08);
    tl.fromTo("#hk-b", {{ opacity: 0, y: 18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out" }}, 0.3);
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 2.28);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 2.8);
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
    tl.fromTo("#tt-s", {{ opacity: 0, filter: "blur(6px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "power2.out" }}, {r(TITLE_START + 0.26)});
{chr(10).join(js)}
    tl.fromTo("#pl", {{ opacity: 0, y: 8, filter: "blur(5px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }}, 26.95);
    tl.to("#pl", {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, 33.56);

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
