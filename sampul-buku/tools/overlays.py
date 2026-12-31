import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 55.6667
TITLE_START = 3.1
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 3.3, 5.85, "seller lain biasa dapat <b>30 keping</b>", 5.34),
    ("s2", 6.2, 8.4, "seller ni bagi <b>40 keping</b>", 7.18),
    ("s3", 8.75, 11.0, "<b>extra 10 keping</b> untuk saiz M", 9.02),
    ("s4", 11.35, 15.2, "dapat 3 saiz · <b>S · M · L</b>", 13.0),
    ("s5", 15.85, 19.45, "<b>sampul buku sekolah</b> anak", 17.35),
    ("s6", 19.8, 24.15, "yang ni <b>senang nak guna</b>", 22.09),
    ("s7", 24.6, 27.65, "saiz S · buku <b>exercise</b> coklat", 26.45),
    ("s8", 28.0, 31.6, "saiz M · <b>buku teks aktiviti</b>", 30.89),
    ("s9", 31.95, 33.85, "buku teks hak milik sekolah · <b>tak boleh</b>", 33.45),
    ("s10", 34.2, 36.95, "saiz L · buku teks <b>saiz A4</b>", 36.39),
    ("s11", 37.3, 41.0, "sampul biasa · <b>koyak</b> · tercabut", 38.81),
    ("s12", 41.35, 43.1, "jenis <b>adhesive</b> · tampal je terus", 42.51),
    ("s13", 43.45, 45.6, "<b>tak perlu selotape</b> · lekat kemas", 43.69),
    ("s14", 45.95, 48.45, "plastik <b>jernih &amp; tebal</b> · jelas tulis nama", 46.75),
    ("s15", 48.8, 52.75, "nak <b>sampul buku</b> ni?", 49.67),
    ("s16", 53.1, None, "memang <b>berbaloi sangat</b>", 53.83),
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
# smaller text in the lower band (the towel layout the user approved): her face and most of the towels stay clear (user: "kecilkan sikit, turun bawah sedikit").
# Stack bottom sits just above y 1248, the lowest line TikTok/Reels/Shorts leave clear.
for a, b in [
    ("top: 990px; width: 800px", "top: 1080px; width: 800px"),            # hook: lower band, on her chest
    ("font-size: 44px; letter-spacing: 0.32em", "font-size: 34px; letter-spacing: 0.3em"),
    ("font-size: 116px; line-height: 1.1", "font-size: 86px; line-height: 1.1"),
    ("top: 1010px; width: 800px", "top: 1086px; width: 800px"),           # title
    ("font-size: 92px; line-height: 1", "font-size: 70px; line-height: 1"),
    ("font-weight: 600; font-size: 34px", "font-weight: 600; font-size: 28px"),
    ("#root .ttl-s svg { width: 30px; height: 30px; }", "#root .ttl-s svg { width: 24px; height: 24px; }"),
    ("top: 1168px; width: 800px", "top: 1194px; width: 800px"),           # pills
    ("font-size: 32px; color: #fff; padding: 10px 24px", "font-size: 28px; color: #fff; padding: 7px 20px"),
    ("top: 900px; width: 1080px; height: 420px", "top: 1030px; width: 1080px; height: 260px"),  # scrim
]:
    assert a in head, a
    head = head.replace(a, b)
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{r(TOTAL)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "sampul buku ni memang tengah murah tau" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="3.0" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">SAMPUL BUKU SEKOLAH</span><span id="hk-b" class="hk-b">tengah murah tau!</span></div>
    </div>

    <!-- TITLE (stays on) -->
    <div id="o-title" class="ov clip" data-start="{r(TITLE_START)}" data-duration="{r(TOTAL - TITLE_START)}" data-track-index="1">
      <div class="ttl">
        <span id="tt-b" class="ttl-b">Sampul Buku</span>
        <span id="tt-s" class="ttl-s">3 saiz · S M L {STAR}</span>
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
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 2.44);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 2.86);
    // CTA (45.43 s on): she holds the box up at chest height, so the title + pill stack moves up onto its top edge, clear of the knife picture.
    // demo shots (hands on the table): the stack moves to the top band so the book and the cover being stuck on stay clear; back down for the CTA
    // car shots: the text sits left of centre, over her arm, so the stack of covers she holds on the right stays clear
    tl.set(["#root .ttl", "#root .sp"], {{ x: -130 }}, 0);
    tl.set("#root .hk", {{ x: -40 }}, 0);  // the letter-spaced hook is wider: a smaller shift keeps it inside x 120
    tl.set(["#root .ttl", "#root .sp", "#scrim"], {{ x: 0, y: -786 }}, 24.4667);
    tl.set(["#root .ttl", "#root .sp", "#scrim"], {{ x: -130, y: 0 }}, 48.6);
    tl.set("#scrim", {{ x: 0 }}, 48.6);
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
    tl.fromTo("#tt-s", {{ opacity: 0, filter: "blur(6px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "power2.out" }}, {r(TITLE_START + 0.26)});
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
