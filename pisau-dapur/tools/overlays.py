import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 57.1333
TITLE_START = 3.1333
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 3.35, 5.85, "potong <b>daging</b> · potong <b>ayam</b>", None),
    ("s2", 6.25, 10.25, "buah · sayur · <b>satu pisau je</b>", 9.06),
    ("s3", 10.7, 15, "<b>stainless steel</b> jenis martensitik", 12.74),
    ("s4", 15.35, 17.6, "sudut mata pisau <b>15 darjah</b>", 16.3),
    ("s5", 17.95, 20.9, "memang kena <b>hati-hati</b>", 18.9),
    ("s6", 21.25, 25.3333, "<b>daging</b> · <b>ayam</b> · guna pisau ni je", 24.7833),
    ("s7", 25.6833, 31.0333, "kerja potong di dapur · <b>satu pisau</b>", 29.6033),
    ("s8", 31.4333, 36.0333, "<b>jangan</b> sampai anak-anak pegang", 34.5833),
    ("s9", 36.3833, 39.4333, "siap basuh · <b>lap sampai kering</b>", 38.5633),
    ("s10", 39.7833, 45.2833, "simpan di <b>tempat selamat</b>", 41.1033),
    ("s11", 45.6833, 50.7833, "cari <b>pisau serbaguna</b> untuk dapur?", 47.2033),
    ("s12", 51.1333, 54.6833, "<b>bawah RM25</b> · memang jackpot", 53.0633),
    ("s13", 55.0333, None, "cepat <b>grab</b> · sementara ada stok", 55.3433),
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
    ("top: 990px; width: 800px", "top: 880px; width: 800px"),             # hook: on her chest, above the box she opens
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
    <!-- HOOK: "nak guna untuk pelbagai jenis masakan pun boleh" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="3.06" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">SATU PISAU JE?</span><span id="hk-b" class="hk-b">semua masakan!</span></div>
    </div>

    <!-- TITLE (stays on) -->
    <div id="o-title" class="ov clip" data-start="{r(TITLE_START)}" data-duration="{r(TOTAL - TITLE_START)}" data-track-index="1">
      <div class="ttl">
        <span id="tt-b" class="ttl-b">Pisau Serbaguna</span>
        <span id="tt-s" class="ttl-s">untuk dapur {STAR}</span>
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
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 1.76);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 2.93);
    // CTA (45.43 s on): she holds the box up at chest height, so the title + pill stack moves up onto its top edge, clear of the knife picture.
    tl.set(["#root .ttl", "#root .sp", "#scrim"], {{ y: -300 }}, 45.4333);
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
    tl.fromTo("#tt-s", {{ opacity: 0, filter: "blur(6px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "power2.out" }}, {r(TITLE_START + 0.26)});
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
