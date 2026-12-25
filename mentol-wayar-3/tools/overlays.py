import sys
P = sys.argv[1]  # usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
TOTAL = 55.4
TITLE_START = 7.28
# id, start, end(out tween time or None = hold), html, pulse time   (only what she says on camera)
PILLS = [
    ("s1", 7.5, 10.6, "mentol <b>besar</b>, bukan kecil", 9.66),
    ("s2", 10.9, 13.65, "beli <b>one set</b> macam ni", 12.1),
    ("s3", 13.85, 16.5, "dapat <b>wayar 7 meter</b>", 15.38),
    ("s4", 16.85, 19.4, "siap ada <b>suis</b>", 18.48),
    ("s5", 20.05, 22.75, "senang <b>kawal cahaya</b>", 21.64),
    ("s6", 26.0, 28.05, "boleh pasang dekat <b>outdoor</b>", 26.92),
    ("s7", 28.3, 30.65, "saya letak dekat <b>porch</b>", 30.08),
    ("s8", 30.86, 32.15, "dekat <b>belakang rumah</b>", 31.28),
    ("s9", 32.35, 34.45, "dekat kawasan <b>ternakan</b>", 33.02),
    ("s10", 34.95, 36.85, "tengah ada <b>promo</b>", 36.12),
    ("s11", 37.12, 39.35, "banyak <b>pilihan watt</b>", 38.02),
    ("s12", 39.55, 41.95, "rumah saya <b>60 watt</b>", 40.76),
    ("s13", 42.3, 45.5, "nak <b>mentol + wayar</b> ni?", 43.68),
    ("s14", 45.75, 47.8, "boleh <b>pilih watt</b>", 46.3),
    ("s15", 48.05, 50.6, "harga <b>mampu milik</b>", 49.7),
    ("s16", 50.95, 52.75, "<b>cepat-cepat</b> buat pilihan", None),
    ("s17", 52.95, None, "tengok sendiri <b>harga</b> dia", 54.4),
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
# compact stack top left, on the curtain and wall beside her head: her face and the bulb (which moves all over the lower frame) stay clear.
for a, b in [
    ("top: 990px; width: 800px", "top: 290px; width: 640px"),            # hook
    ("font-size: 44px; letter-spacing: 0.32em", "font-size: 30px; letter-spacing: 0.2em"),
    ("font-size: 116px; line-height: 1.1", "font-size: 84px; line-height: 1.1"),
    ("top: 1010px; width: 800px", "top: 290px; width: 616px"),           # title
    ("font-size: 92px; line-height: 1", "font-size: 66px; line-height: 1"),
    ("font-weight: 600; font-size: 34px", "font-weight: 600; font-size: 28px"),
    ("#root .ttl-s svg { width: 30px; height: 30px; }", "#root .ttl-s svg { width: 24px; height: 24px; }"),
    ("top: 1168px; width: 800px", "top: 366px; width: 616px"),           # pills
    ("font-size: 32px; color: #fff; padding: 10px 24px", "font-size: 28px; color: #fff; padding: 7px 20px"),
    ("top: 900px; width: 1080px; height: 420px", "top: 140px; width: 1080px; height: 420px"),  # scrim
    ("radial-gradient(70% 50% at 42% 50%, rgba(10,8,6,0.5) 0%, rgba(10,8,6,0.3) 55%, rgba(10,8,6,0) 100%)",  # softer and fades out before the frame edge, so no band shows on light walls
     "radial-gradient(38% 48% at 33% 50%, rgba(10,8,6,0.42) 0%, rgba(10,8,6,0.3) 35%, rgba(10,8,6,0.1) 72%, rgba(10,8,6,0) 100%)"),
    ("text-shadow: 0 3px 18px rgba(0,0,0,0.6), 0 0 24px rgba(255,236,214,0.4)", "text-shadow: 0 2px 5px rgba(0,0,0,0.55), 0 3px 18px rgba(0,0,0,0.65)"),
]:
    assert a in head, a
    head = head.replace(a, b)
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{r(TOTAL)}" data-track-index="3"><div id="scrim" class="scrim"></div></div>
    <!-- HOOK: "serius yang ini memang terang tau", held through her lamp on / off demo -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="7.15" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">MENTOL + WAYAR NI</span><span id="hk-b" class="hk-b">serius terang!</span></div>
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
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 2.8);
    tl.to("#hk-b", {{ scale: 1.12, duration: 0.12, ease: "power2.out", yoyo: true, repeat: 1 }}, 3.52);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 6.98);
    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {r(TITLE_START + 0.02)});
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
