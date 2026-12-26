import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 65.767
TITLE_START = 6.1
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 6.3, 8.35, "bau macam <b>orang kaya-kaya</b>", 7.1),
    ("s2", 8.65, 10.7, "mari <b>tengok perfume</b> ni", 9.9),
    ("s3", 11.9, 14.7, "kalau tengok <b>gaya CEO</b> tu", 12.76),
    ("s4", 14.95, 16.6, "bau macam <b>mewah</b>", 15.6),
    ("s5", 16.82, 18.45, "mewah · <b>matang</b>", 17.14),
    ("s6", 18.62, 21.0, "mewah · matang · <b>maskulin</b>", 18.94),
    ("s7", 21.5, 23.9, "yang ada <b>karakter</b> macam tu", 22.68),
    ("s8", 24.5, 27.4, "untuk <b>Solacity Dusk Anchor</b> ni", 25.0),
    ("s9", 27.85, 30.4, "lebih kepada bau <b>fresh</b>", 29.82),
    ("s10", 30.65, 32.15, "ada sedikit <b>spicy</b>", 31.26),
    ("s11", 32.35, 33.95, "dan <b>bau kayu</b>", 32.88),
    ("s12", 34.15, 37.4, "tak sesuai kalau suka <b>bau manis</b>", 36.5),
    ("s13", 40.65, 42.15, "jenis <b>EDP</b>", 41.06),
    ("s14", 42.36, 46.5, "boleh tahan <b>8 sehingga 10 jam</b>", 44.68),
    ("s15", 47.15, 51.3, "kalau beli yang <b>100ml</b> macam ni", 48.98),
    ("s16", 51.6, 53.25, "dapat <b>free 2 botol</b> lagi", 52.62),
    ("s17", 53.42, 55.3, "free <b>2 botol</b> · saiz <b>3ml</b>", 53.84),
    ("c1", 55.72, 58.9, "nak cuba <b>bau mewah</b> macam ni?", 57.68),
    ("c2", 59.14, 61.3, "<b>klik</b> je kat bawah ni", 59.5),
    ("c3", 61.6, 62.72, "buat <b>pilihan saiz</b>", 62.36),
    ("c4", 62.92, None, "tengok dapat <b>harga berapa</b>", 63.62),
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
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{r(TOTAL)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "abang-abang, yang mana nak bau wangi macam ... CEO ... tu" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="6" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">ABANG-ABANG NAK WANGI</span><span id="hk-b" class="hk-b">macam CEO tu?</span></div>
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
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 2.62);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 5.75);
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
    tl.to("#tt-b", {{ scale: 1.08, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1 }}, 25.1);
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
