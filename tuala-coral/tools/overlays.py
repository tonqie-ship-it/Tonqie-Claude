import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 66.1667
TITLE_START = 3.9
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 4.3, 6.6, "tengah hujan · jom kita <b>tes</b>", 6.5),
    ("s2", 7.1, 10.0667, "kita lap dengan <b>tuala ni</b>", 8.84),
    ("s3", 10.5667, 13.3, "sekali lap je · <b>dah kering</b>", 12.9134),
    ("s4", 13.8, 17.9667, "tes di tangan · <b>basah kena hujan</b>", 16.56),
    ("s5", 18.4667, 20.9334, "nampak? <b>kering dah</b>", 20.6067),
    ("s6", 21.4334, 28.3834, "coral fleece · <b>70 x 140 cm</b>", 24.7334),
    ("s7", 28.5834, 36.3667, "anak-anak & <b>orang dewasa</b> boleh pakai", 33.3134),
    ("s8", 36.8667, 39.5667, "atas dada · sampai <b>lutut</b>", 39.2067),
    ("s9", 40.0667, 43.1334, "tips untuk yang <b>dah beli</b>", 42.4067),
    ("s10", 43.6334, 45.9334, "sebelum guna · <b>basuh dulu</b>", 45.0667),
    ("s11", 46.4334, 50.9667, "senang kering · ada <b>penyangkut</b>", 49.8867),
    ("s12", 51.4667, 53.8, "tak tebal sangat · <b>tak nipis sangat</b>", 52.62),
    ("s13", 53.95, 55.5667, "<b>sesuai</b> dengan harga", 54.3),
    ("s14", 56.0667, 60.9, "tengah promo · beli <b>2 atau 3 pieces</b>", 58.7),
    ("s15", 61.2, None, "buat pilihan <b>warna</b>", 64.1533),
]
def r(x): return f"{x:.3f}".rstrip("0").rstrip(".")
# v5 shots (from 39.7667 s) frame her face high: the title fades out there and the pills move up into its place, so the text stays above her head.
UP_AT = 39.7667
UP = {pid for pid, st, *_ in PILLS if st >= UP_AT}
divs, js = [], []
for i, (pid, st, en, html, pulse) in enumerate(PILLS):
    end = (PILLS[i + 1][1] - 0.02) if i + 1 < len(PILLS) else TOTAL
    divs.append(f'    <div id="o-{pid}" class="ov clip" data-start="{r(st - 0.05)}" data-duration="{r(end - st + 0.05)}" data-track-index="2"><div class="sp{' up' if pid in UP else ''}"><span id="{pid}">{html}</span></div></div>')
    js.append(f'    tl.fromTo("#{pid}", {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }}, {r(st)});')
    if en is not None:
        js.append(f'    tl.to("#{pid}", {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, {r(en)});')
    if pulse is not None:
        js.append(f'    tl.to("#{pid}", {{ scale: 1.08, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, {r(max(pulse, st + 0.32))});')
STAR = '<svg viewBox="0 0 30 30"><path d="M15 2 L18 12 L28 15 L18 18 L15 28 L12 18 L2 15 L12 12 Z" fill="#ffe7a8"/></svg>'
tpl = open(sys.argv[2]).read()
head = tpl.split('<div id="root"')[0]
# smaller text in the top band, over the blinds above her head: her face and the pot she holds stay clear.
# Stack bottom sits just above y 1248, the lowest line TikTok/Reels/Shorts leave clear.
for a, b in [
    ("top: 990px; width: 800px", "top: 300px; width: 800px"),            # hook
    ("font-size: 44px; letter-spacing: 0.32em", "font-size: 34px; letter-spacing: 0.3em"),
    ("font-size: 116px; line-height: 1.1", "font-size: 86px; line-height: 1.1"),
    ("top: 1010px; width: 800px", "top: 300px; width: 800px"),           # title
    ("font-size: 92px; line-height: 1", "font-size: 70px; line-height: 1"),
    ("font-weight: 600; font-size: 34px", "font-weight: 600; font-size: 28px"),
    ("#root .ttl-s svg { width: 30px; height: 30px; }", "#root .ttl-s svg { width: 24px; height: 24px; }"),
    ("top: 1168px; width: 800px; text-align: center; }", "top: 410px; width: 800px; text-align: center; } #root .sp.up { top: 318px; }"),           # pills (.up: where the title was)
    ("font-size: 32px; color: #fff; padding: 10px 24px", "font-size: 28px; color: #fff; padding: 7px 20px"),
    ("top: 900px; width: 1080px; height: 420px", "top: 230px; width: 1080px; height: 300px"),  # scrim
]:
    assert a in head, a
    head = head.replace(a, b)
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{r(TOTAL)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "seller cakap super absorbent, dia serap air" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="3.85" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">SELLER CAKAP</span><span id="hk-b" class="hk-b">super absorbent!</span></div>
    </div>

    <!-- TITLE (stays on) -->
    <div id="o-title" class="ov clip" data-start="{r(TITLE_START)}" data-duration="{r(TOTAL - TITLE_START)}" data-track-index="1">
      <div class="ttl">
        <span id="tt-b" class="ttl-b">Tuala Mandi</span>
        <span id="tt-s" class="ttl-s">coral fleece · 70 x 140 cm {STAR}</span>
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
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 1.66);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 3.7);
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
    tl.fromTo("#tt-s", {{ opacity: 0, filter: "blur(6px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "power2.out" }}, {r(TITLE_START + 0.26)});
    tl.to(["#tt-b", "#tt-s"], {{ opacity: 0, filter: "blur(8px)", duration: 0.25, ease: "power2.in" }}, {r(UP_AT - 0.3)});
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
