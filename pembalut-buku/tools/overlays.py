"""Text layer. Usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html"""
import sys
P = sys.argv[1]
TOTAL = 77.6
# where the text sits: "low" = on the skirt / the empty table, "top" = over the stack of sheets, "cta" = one line above the head (the user's own listing picture fills the rest)
PLACES = [("low", 0, 49.07), ("top", 49.07, 57.33), ("low", 57.33, 70.53), ("cta", 70.53, 75.53), ("low", 75.53, TOTAL)]
TITLE_START = 6.85
# id, start, end(out tween time or None = hold), html, pulse time   (only what is said on camera)
PILLS = [
    ("s1", 7.0, 9.4, "musim <b>persekolahan</b> nak masuk", 8.55),
    ("s2", 9.66, 11.4, "<b>banyak modal</b> nak kena keluar", 10.3),
    ("s3", 11.72, 15.85, "baju sekolah · buku · <b>yuran</b>", 14.72),
    ("s4", 16.24, 18.7, "kalau dapat <b>harga murah</b> macam ni", 17.7),
    ("s5", 18.94, 21.15, "kenapa pilih yang <b>mahal</b>?", 20.66),
    ("s6", 21.6, 24.05, "korang akan dapat <b>30 keping</b>", 23.7),
    ("s7", 24.34, 29.0, "<b>percuma 10 keping</b> lagi · saiz M", 25.52),
    ("s8", 45.1, 46.85, "total <b>40 keping</b>", 45.86),
    ("s9", 47.08, 48.9, "memang <b>jimat</b> · berbaloi sangat", 47.48),
    ("s10", 50.3, 52.5, "nak sediakan <b>sampul buku</b>?", 51.6),
    ("s11", 52.68, 54.0, "elok beli <b>awal-awal</b>", 53.4),
    ("s12", 54.22, 56.2, "sementara tengah <b>harga murah</b>", 55.6),
    ("s13", 57.5, 58.85, "yang ini <b>senang nak guna</b>", 57.95),
    ("s14", 59.02, 60.95, "jenis <b>self-adhesive</b>", 60.3),
    ("s15", 61.12, 62.55, "lagi satu dia <b>transparent</b>", 61.9),
    ("s16", 62.74, 66.75, "nampak lagi <b>nama</b> &amp; <b>tajuk buku</b>", 65.0),
    ("s17", 67.0, 70.35, "dapat harga <b>bawah RM15</b>", 69.86),
    ("s18", 70.78, 73.35, "<b>grab</b> laju-laju", 72.02),
    ("s19", 73.56, 75.38, "buat <b>pilihan saiz</b> · beli kombo", 74.0),
    ("s20", 75.66, None, "lagi <b>jimat</b> · lagi <b>berbaloi</b>", 76.94),
]
TALLY = [("t1", 31.95, "<i>S</i>10"), ("t2", 34.1, "<i>M</i>10"), ("t3", 37.3, "<i>L</i>10"), ("t4", 41.86, "<i>M</i>+10 <b>percuma</b>")]  # sheets counted out as they are said
TALLY_OUT = 44.82
def r(x): return f"{x:.3f}".rstrip("0").rstrip(".")
divs, js = [], []
place = lambda t: next(p for p, a, b in PLACES if a <= t < b)
for i, (pid, st, en, html, pulse) in enumerate(PILLS):
    end = min(PILLS[i + 1][1] - 0.02, en + 0.2) if i + 1 < len(PILLS) else TOTAL
    divs.append(f'    <div id="o-{pid}" class="ov clip" data-start="{r(st - 0.05)}" data-duration="{r(end - st + 0.05)}" data-track-index="2"><div class="{place(st)}"><div class="sp"><span id="{pid}">{html}</span></div></div></div>')
    js.append(f'    tl.fromTo("#{pid}", {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }}, {r(st)});')
    if en is not None:
        js.append(f'    tl.to("#{pid}", {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, {r(en)});')
    if pulse is not None:
        js.append(f'    tl.to("#{pid}", {{ scale: 1.08, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, {r(max(pulse, st + 0.32))});')
divs.append(f'    <div id="o-tally" class="ov clip" data-start="{r(TALLY[0][1] - 0.05)}" data-duration="{r(TALLY_OUT + 0.2 - TALLY[0][1] + 0.05)}" data-track-index="2"><div class="low"><div class="ty">' + "".join(f'<span id="{a}">{h}</span>' for a, _, h in TALLY) + "</div></div></div>")
for a, t, _ in TALLY: js.append(f'    tl.fromTo("#{a}", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.34, ease: "back.out(1.8)" }}, {r(t)});')
js.append(f'    tl.to("#o-tally .ty", {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, {r(TALLY_OUT)});')
titles, scrims = [], []
for n, (p, a, b) in enumerate(PLACES):
    scrims.append(f'    <div id="o-scrim{n}" class="ov clip" data-start="{r(a)}" data-duration="{r(b - a)}" data-track-index="3"><div class="{p}"><div class="scrim"></div></div></div>')
    if p == "cta": continue
    a = max(a, TITLE_START)
    titles.append(f'    <div id="o-title{n}" class="ov clip" data-start="{r(a)}" data-duration="{r(b - a)}" data-track-index="1"><div class="{p}"><div class="ttl"><span id="tt-{n}" class="ttl-b">Pembalut Buku Sekolah</span></div></div></div>')
    js.append(f'    tl.fromTo("#tt-{n}", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out" }}, {r(a + 0.02)});')
STAR = '<svg viewBox="0 0 30 30"><path d="M15 2 L18 12 L28 15 L18 18 L15 28 L12 18 L2 15 L12 12 Z" fill="#ffe7a8"/></svg>'
tpl = open(sys.argv[2]).read()
head = tpl.split('<div id="root"')[0]
css = """
    #root .hk, #root .ttl, #root .sp, #root .ty { left: 40px; width: 860px; text-align: center; }
    #root .hk { top: 1312px; } #root .hk-s { font-size: 46px; letter-spacing: 0.12em; } #root .hk-b { font-size: 104px; line-height: 1.15; }
    #root .ttl-b { font-size: 80px; text-shadow: 0 2px 5px rgba(0,0,0,0.55), 0 3px 18px rgba(0,0,0,0.65); }
    #root .sp span { font-size: 35px; padding: 8px 24px; background: rgba(20,16,14,0.66); }
    #root .low .ttl { top: 1322px; } #root .low .sp { top: 1424px; }
    #root .low .scrim { top: 1130px; height: 790px; background: linear-gradient(180deg, rgba(12,10,8,0) 0%, rgba(12,10,8,0.27) 26%, rgba(12,10,8,0.34) 46%, rgba(12,10,8,0.14) 100%); }
    #root .top .ttl, #root .top .sp, #root .cta .sp { left: 40px; width: 1000px; }
    #root .top .ttl { top: 150px; } #root .top .sp { top: 250px; }
    #root .top .scrim { top: 0; height: 640px; background: linear-gradient(180deg, rgba(10,12,16,0.62) 0%, rgba(10,12,16,0.56) 48%, rgba(10,12,16,0.2) 78%, rgba(10,12,16,0) 100%); }
    #root .cta .sp { top: 112px; } #root .cta .sp span { font-size: 38px; }
    #root .cta .scrim { top: 0; height: 330px; background: linear-gradient(180deg, rgba(10,12,16,0.34) 0%, rgba(10,12,16,0.2) 55%, rgba(10,12,16,0) 100%); }
    #root .ty { position: absolute; top: 1424px; display: flex; justify-content: center; gap: 14px; }
    #root .ty span { display: inline-flex; align-items: center; gap: 12px; font-weight: 800; font-size: 36px; color: #fff; padding: 8px 20px 8px 10px; border-radius: 40px; background: rgba(20,16,14,0.7); border: 1.5px solid rgba(255,236,214,0.55); white-space: nowrap; }
    #root .ty i { font-style: normal; font-weight: 900; width: 46px; height: 46px; line-height: 46px; border-radius: 50%; background: #ffe7a8; color: #2a2018; text-align: center; font-size: 30px; }
    #root .ty b { color: #ffe7a8; font-weight: 900; }
  </style>"""
assert head.count("</style>") == 1; head = head.replace("</style>", css.lstrip("\n"))
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
{chr(10).join(scrims)}
    <!-- HOOK: "Alhamdulillah sis, memang rezeki sangat, sis dapat harga bawah RM15" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="6.72" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">HARGA BAWAH RM15</span><span id="hk-b" class="hk-b">memang rezeki sangat!</span></div>
    </div>

    <!-- TITLE -->
{chr(10).join(titles)}

    <!-- SPEC LINES (one at a time, only what is said on camera) -->
{chr(10).join(divs)}
  </div>

  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hk-s", {{ opacity: 0, scale: 1.25, filter: "blur(6px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.08);
    tl.fromTo("#hk-b", {{ opacity: 0, y: 18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out" }}, 0.3);
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 1.92);
    tl.to("#hk-s", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 3.72);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 6.52);
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
