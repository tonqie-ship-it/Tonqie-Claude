import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 55.4001
TITLE_START = 3.9
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 4.1167, 7.5667, "bukan tisu · bukan sejadah · <b>telekung satu set</b>", 4.9267),
    ("s2", 8.0167, 11.2667, "telekung biasa · <b>makan ruang</b>", 10.6267),
    ("s3", 11.4167, 13.3667, "masuk handbag · <b>tak muat</b>", 12.7267),
    ("s4", 13.8167, 16.3334, "last-last · <b>selalu tertinggal</b>", 15.1667),
    ("s5", 16.7834, 20.6001, "telekung travel · <b>Hiqmah</b>", 20.1534),
    ("s6", 21.0501, 23.2001, "besar <b>tapak tangan</b> je", 22.1601),
    ("s7", 23.6501, 27.2001, "ringan · lebih kurang <b>230 gram</b>", 25.7801),
    ("s8", 27.3501, 29.2668, "siap ada <b>hook</b> untuk sangkut", 28.0001),
    ("s9", 29.7168, 34.6001, "material · <b>nylon korea</b>", 32.8601),
    ("s10", 34.8201, 36.3668, "bahagian muka · ada <b>awning</b>", 35.7201),
    ("s11", 36.8168, 39.5001, "kain <b>lycra</b> · sangat selesa", 37.8335),
    ("s12", 39.9501, 43.2801, "hujung · <b>borderless</b> keliling", 40.9201),
    ("s13", 43.4801, 45.3335, "serius <b>memang cantik</b>", 43.7601),
    ("s14", 45.4835, 47.1001, "dia <b>anti terbang</b>", 46.3735),
    ("s15", 47.5501, 49.4001, "tengah cari <b>telekung travel</b>?", 48.5401),
    ("s16", 49.7001, None, "buat pilihan <b>warna</b>", 52.5801),
]
def r(x): return f"{x:.3f}".rstrip("0").rstrip(".")
# Her face sits high in every take and the pouch fills the middle: no persistent title, one small pill at a time at y 318, over the hijab crown.
UP_AT = 0.0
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
    ("font-size: 116px; line-height: 1.1", "font-size: 76px; line-height: 1.1"),
    ("top: 1010px; width: 800px", "top: 300px; width: 800px"),           # title
    ("font-size: 92px; line-height: 1", "font-size: 70px; line-height: 1"),
    ("font-weight: 600; font-size: 34px", "font-weight: 600; font-size: 28px"),
    ("#root .ttl-s svg { width: 30px; height: 30px; }", "#root .ttl-s svg { width: 24px; height: 24px; }"),
    ("top: 1168px; width: 800px; text-align: center; }", "top: 410px; width: 800px; text-align: center; } #root .sp.up { top: 318px; }"),           # pills (.up: where the title was)
    ("font-size: 32px; color: #fff; padding: 10px 24px", "font-size: 28px; color: #fff; padding: 7px 20px"),
    ("top: 900px; width: 1080px; height: 420px", "top: 250px; width: 1080px; height: 200px"),  # scrim
]:
    assert a in head, a
    head = head.replace(a, b)
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{r(TOTAL)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "korang teka dalam beg kecil ni ada apa?" -->
    <div id="o-hook" class="ov clip" data-start="0.95" data-duration="2.85" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">DALAM BEG KECIL NI</span><span id="hk-b" class="hk-b">ada apa?</span></div>
    </div>

    <!-- SPEC LINES (one at a time, only what she says) -->
{chr(10).join(divs)}
  </div>

  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#scrim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power1.out" }}, 0.9);
    tl.fromTo("#hk-s", {{ opacity: 0, scale: 1.25, filter: "blur(6px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.98);
    tl.fromTo("#hk-b", {{ opacity: 0, y: 18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out" }}, 1.2);
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 3.36);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 3.64);
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
