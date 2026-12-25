import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 42.933
TITLE_START = 4.05
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 4.2, 5.92, "nak ketat? <b>terlampau ketat</b>", 5.3),
    ("s2", 6.1, 8.45, "nak longgar? <b>terlebih longgar</b>", 7.5),
    ("s3", 8.7, 11.2, "sudahnya <b>tak selesa</b> nak pakai", 9.86),
    ("s4", 11.5, 14.32, "suka jenis <b>elastik</b> macam ni", 13.4),
    ("s5", 14.65, 16.75, "sesuai untuk <b>kegunaan harian</b>", None),
    ("s6", 18.15, 20.4, "jenis <b>woven canvas elastic</b>", 19.52),
    ("s7", 20.65, 22.0, "nampak <b>kemas</b> sangat", None),
    ("s8", 22.2, 24.45, "material elastik · <b>boleh stretch</b>", 23.7),
    ("s9", 24.8, 26.7, "lelaki &amp; perempuan <b>boleh pakai</b>", None),
    ("s10", 26.88, 29.1, "ada <b>3 pilihan saiz</b>", 27.36),
    ("s11", 29.35, 33.45, "design <b>simple</b> · tak pening nak padankan", 30.14),
    ("s12", 34.5, 37.15, "sekarang tengah <b>promo</b>", 36.0),
    ("s13", 37.35, 39.95, "boleh dapat <b>bawah RM15</b>", 39.02),
    ("s14", 40.2, None, "jom <b>grab</b> · sementara ada stok", 40.5),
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
# lower band, same place as the first elastic-belt edit: her face and the buckle stay clear, the strap may hang behind the text.
# Stack bottom sits just above y 1248, the lowest line TikTok/Reels/Shorts leave clear.
for a, b in [
    ("top: 990px; width: 800px", "top: 1104px; width: 800px"),            # hook
    ("font-size: 44px; letter-spacing: 0.32em", "font-size: 34px; letter-spacing: 0.3em"),
    ("font-size: 116px; line-height: 1.1", "font-size: 86px; line-height: 1.1"),
    ("top: 1010px; width: 800px", "top: 1086px; width: 800px"),           # title
    ("font-size: 92px; line-height: 1", "font-size: 70px; line-height: 1"),
    ("font-weight: 600; font-size: 34px", "font-weight: 600; font-size: 28px"),
    ("#root .ttl-s svg { width: 30px; height: 30px; }", "#root .ttl-s svg { width: 24px; height: 24px; }"),
    ("top: 1168px; width: 800px", "top: 1194px; width: 800px"),           # pills
    ("font-size: 32px; color: #fff; padding: 10px 24px", "font-size: 28px; color: #fff; padding: 7px 20px"),
    ("top: 900px; width: 1080px; height: 420px", "top: 960px; width: 1080px; height: 420px"),  # scrim
    ("radial-gradient(70% 50% at 42% 50%, rgba(10,8,6,0.5) 0%, rgba(10,8,6,0.3) 55%, rgba(10,8,6,0) 100%)",  # softer and fades out before the frame edge, so no band shows on light walls
     "radial-gradient(42% 48% at 41% 50%, rgba(10,8,6,0.42) 0%, rgba(10,8,6,0.3) 35%, rgba(10,8,6,0.1) 72%, rgba(10,8,6,0) 100%)"),
    ("text-shadow: 0 3px 18px rgba(0,0,0,0.6), 0 0 24px rgba(255,236,214,0.4)", "text-shadow: 0 2px 5px rgba(0,0,0,0.55), 0 3px 18px rgba(0,0,0,0.65)"),
]:
    assert a in head, a
    head = head.replace(a, b)
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{r(TOTAL)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "pernah tak pakai tali pinggang tapi lubang dia tak ngam dengan pinggang korang" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="3.93" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">TALI PINGGANG</span><span id="hk-b" class="hk-b">lubang tak ngam?</span></div>
    </div>

    <!-- TITLE (stays on) -->
    <div id="o-title" class="ov clip" data-start="{r(TITLE_START)}" data-duration="{r(TOTAL - TITLE_START)}" data-track-index="1">
      <div class="ttl">
        <span id="tt-b" class="ttl-b">Tali Pinggang</span>
        <span id="tt-s" class="ttl-s">elastik · boleh stretch {STAR}</span>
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
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 2.36);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 3.78);
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
    tl.fromTo("#tt-s", {{ opacity: 0, filter: "blur(6px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "power2.out" }}, {r(TITLE_START + 0.26)});
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
