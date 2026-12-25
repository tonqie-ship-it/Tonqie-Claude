import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 54.133
TITLE_START = 6.15
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 6.3, 8.3, "dapat percuma <b>stiker nama</b>", 7.14),
    ("s2", 8.55, 12.1, "nak sampul <b>buku sekolah</b> anak", 10.36),
    ("s3", 12.42, 14.85, "buku sekolah <b>berlainan saiz</b>", 14.02),
    ("s4", 15.08, 18.4, "ada <b>kecil</b> · <b>sederhana</b> · <b>besar</b>", 17.56),
    ("s5", 18.66, 20.4, "kalau beli dengan <b>seller ni</b>", 19.42),
    ("s6", 20.7, 22.6, "saiz S · <b>10 keping</b>", 21.61),
    ("s7", 22.85, 25.5, "saiz M · <b>20 keping</b>", 24.09),
    ("s8", 25.75, 27.65, "saiz L · <b>10 keping</b>", 26.75),
    ("s9", 27.87, 31.2, "total <b>40 keping</b> · berlainan saiz", 28.69),
    ("s10", 31.6, 34.1, "senang guna · <b>jenis stiker</b>", 33.33),
    ("s11", 34.31, 36.2, "<b>cabut</b> je stiker dia", 34.7),
    ("s12", 36.4, 39.0, "terus <b>tampal</b> pada buku", 37.17),
    ("s13", 39.3, 41.75, "<b>jimat tenaga</b> · <b>jimat masa</b>", 40.67),
    ("s14", 42.3, 43.85, "korang mana <b>nak grab?</b>", 43.15),
    ("s15", 44.09, 46.7, "untuk <b>buku sekolah</b> anak", 45.69),
    ("s16", 46.99, 50.55, "jimat, memang <b>berbaloi sangat</b>", 49.63),
    ("s17", 50.83, 51.95, "<b>cepat</b> pilih saiz", None),
    ("s18", 52.08, None, "tengok sendiri <b>harga</b> dia", 53.5),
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
# lower band on her skirt: below her face, above y 1248 (TikTok/Reels/Shorts cover what is lower); a soft scrim keeps it readable over the white sheets.
for a, b in [
    ("top: 990px; width: 800px", "top: 1108px; width: 800px"),            # hook
    ("font-size: 44px; letter-spacing: 0.32em", "font-size: 34px; letter-spacing: 0.16em"),
    ("font-size: 116px; line-height: 1.1", "font-size: 86px; line-height: 1.1"),
    ("top: 1010px; width: 800px", "top: 1118px; width: 800px"),           # title
    ("font-size: 92px; line-height: 1", "font-size: 70px; line-height: 1"),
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
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{r(TOTAL)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "ingatkan dapat 30 keping saja, rupanya seller bagi extra 10 keping lagi" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="6.05" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">INGATKAN 30 KEPING JE</span><span id="hk-b" class="hk-b">dapat extra 10!</span></div>
    </div>

    <!-- TITLE (stays on) -->
    <div id="o-title" class="ov clip" data-start="{r(TITLE_START)}" data-duration="{r(TOTAL - TITLE_START)}" data-track-index="1">
      <div class="ttl">
        <span id="tt-b" class="ttl-b">Sampul Buku</span>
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
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 4.16);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 5.9);
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
