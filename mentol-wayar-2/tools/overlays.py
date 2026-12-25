import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 59.2
TITLE_START = 4.84
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 5.0, 6.02, "nak <b>tambah lampu</b>?", None),
    ("s2", 6.2, 9.45, "fikir <b>kos wiring</b> memang pening", 7.64),
    ("s3", 10.3, 13.85, "stor · belakang rumah · <b>tepi rumah</b>", 12.64),
    ("s4", 14.2, 17.2, "pasang lampu baru · <b>kos upah</b>", 16.2),
    ("s5", 17.55, 19.9, "kurang <b>soket</b> berdekatan?", 18.8),
    ("s6", 20.1, 23.1, "tak semestinya perlu <b>wiring baru</b>", 21.88),
    ("s7", 23.65, 27.15, "siap dengan <b>wayar 7 meter</b>", 26.3),
    ("s8", 27.45, 29.35, "kalau kedudukan <b>soket</b> sesuai", None),
    ("s9", 29.6, 33.9, "guna <b>soket sedia ada</b> je", 30.4),
    ("s10", 34.7, 37.3, "sebelum panggil orang <b>wiring</b>", None),
    ("s11", 37.6, 40.1, "consider <b>mentol macam ni</b>", 39.06),
    ("s12", 40.5, 42.95, "wayar siap ada · <b>suis on/off</b>", 42.1),
    ("s13", 43.65, 46.65, "pilihan watt banyak · ni <b>60 watt</b>", 46.08),
    ("s14", 46.9, 48.75, "cahaya <b>sangat terang</b>", 47.6),
    ("s15", 48.95, 52.4, "nak grab <b>one set</b> macam ni?", 50.18),
    ("s16", 52.9, 55.35, "harga <b>murah</b> · mampu milik", 54.18),
    ("s17", 55.6, None, "<b>pilih watt</b> · tengok harga sendiri", 56.62),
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
tpl = open(sys.argv[2]).read()
head = tpl.split('<div id="root"')[0]
# one compact stack at the very top: title and pill sit on the wall and the top edge of her hijab, above her face, and the bulb (held from chin to
# waist, and lower in the later clips) stays completely clear. The title is one line so the stack ends before her forehead.
for a, b in [
    ("top: 990px; width: 800px", "top: 290px; width: 800px"),            # hook
    ("font-size: 44px; letter-spacing: 0.32em", "font-size: 32px; letter-spacing: 0.26em"),
    ("font-size: 116px; line-height: 1.1", "font-size: 80px; line-height: 1.1"),
    ("top: 1010px; width: 800px", "top: 290px; width: 800px"),           # title
    ("font-size: 92px; line-height: 1", "font-size: 66px; line-height: 1"),
    ("font-weight: 600; font-size: 34px", "font-weight: 600; font-size: 28px"),
    ("#root .ttl-s svg { width: 30px; height: 30px; }", "#root .ttl-s svg { width: 24px; height: 24px; }"),
    ("top: 1168px; width: 800px", "top: 366px; width: 800px"),           # pills
    ("font-size: 32px; color: #fff; padding: 10px 24px", "font-size: 28px; color: #fff; padding: 7px 20px"),
    ("top: 900px; width: 1080px; height: 420px", "top: 140px; width: 1080px; height: 420px"),  # scrim
    ("radial-gradient(70% 50% at 42% 50%, rgba(10,8,6,0.5) 0%, rgba(10,8,6,0.3) 55%, rgba(10,8,6,0) 100%)",  # softer and fades out before the frame edge, so no band shows on light walls
     "radial-gradient(42% 48% at 41% 50%, rgba(10,8,6,0.42) 0%, rgba(10,8,6,0.3) 35%, rgba(10,8,6,0.1) 72%, rgba(10,8,6,0) 100%)"),
    ("text-shadow: 0 3px 18px rgba(0,0,0,0.6), 0 0 24px rgba(255,236,214,0.4)", "text-shadow: 0 2px 5px rgba(0,0,0,0.55), 0 3px 18px rgba(0,0,0,0.65)"),
]:
    assert a in head, a
    head = head.replace(a, b)
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{r(TOTAL)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "mentol one set macam ni, tak perlu panggil orang untuk wiring" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="4.7" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">ADA MENTOL ONE SET NI</span><span id="hk-b" class="hk-b">tak perlu wiring baru!</span></div>
    </div>

    <!-- TITLE (stays on) -->
    <div id="o-title" class="ov clip" data-start="{r(TITLE_START)}" data-duration="{r(TOTAL - TITLE_START)}" data-track-index="1">
      <div class="ttl">
        <span id="tt-b" class="ttl-b">Mentol + Wayar</span>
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
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 2.66);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 4.58);
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
