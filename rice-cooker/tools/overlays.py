import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 65.3
TITLE_START = 3.2
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 3.4, 6.3, "turun harga sehingga <b>60% off</b>", 4.2),
    ("s2", 6.65, 9.65, "cari pressure cooker <b>murah</b>?", 8.9),
    ("s3", 9.95, 11.9, "yang ni <b>boleh consider</b>", 11.12),
    ("s4", 12.35, 19.69, "saiz besar · <b>3 liter</b> & <b>4 liter</b>", 17.32),
    ("s5", 20.04, 21.4, "ada <b>2 pilihan warna</b>", 20.24),
    ("s6", 21.8, 26.1333, "saya <b>tertarik sangat</b> dengan periuk ni", 22.9467),
    ("s7", 26.7333, 29.2, "ini <b>Micro Pressure Cooker</b>", 27.08),
    ("s8", 29.35, 31.4, "ada teknologi <b>micro pressure</b>", 30.16),
    ("s9", 31.9, 35.5333, "penutup dia · <b>jenis lock</b>", 35.2133),
    ("s10", 36.0333, 38.8666, "penutup <b>kaca</b>", 37.84),
    ("s11", 39.3666, 42.8666, "boleh pilih <b>3 tahap pemanasan</b>", 41.3066),
    ("s12", 43.3666, 45.4666, "satu · dua · <b>tiga</b>", 45.0066),
    ("s13", 45.9666, 50.7333, "saiz <b>4 liter</b> · kuasa <b>1000 watt</b>", 47.7533),
    ("s14", 51.2333, 54.4333, "sesuai untuk yang <b>selalu memasak</b>", 53.0133),
    ("s15", 54.6833, 57.1166, "pergi <b>grab laju-laju</b>", 56.2066),
    ("s16", 57.3666, 60.0833, "harga murah · <b>jimat sangat</b>", 59.1533),
    ("s17", 60.3333, None, "pilih <b>saiz</b> · pilih <b>warna</b>", 62.16),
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
    ("top: 1168px; width: 800px", "top: 410px; width: 800px"),           # pills
    ("font-size: 32px; color: #fff; padding: 10px 24px", "font-size: 28px; color: #fff; padding: 7px 20px"),
    ("top: 900px; width: 1080px; height: 420px", "top: 230px; width: 1080px; height: 300px"),  # scrim
]:
    assert a in head, a
    head = head.replace(a, b)
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{r(TOTAL)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "pressure cooker ni sekarang tengah turun harga" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="3.15" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">PRESSURE COOKER NI</span><span id="hk-b" class="hk-b">tengah turun harga!</span></div>
    </div>

    <!-- TITLE (stays on) -->
    <div id="o-title" class="ov clip" data-start="{r(TITLE_START)}" data-duration="{r(TOTAL - TITLE_START)}" data-track-index="1">
      <div class="ttl">
        <span id="tt-b" class="ttl-b">Micro Pressure Cooker</span>
        <span id="tt-s" class="ttl-s">4 liter · 1000 watt {STAR}</span>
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
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 2.46);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 3.02);
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
    tl.fromTo("#tt-s", {{ opacity: 0, filter: "blur(6px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "power2.out" }}, {r(TITLE_START + 0.26)});
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
