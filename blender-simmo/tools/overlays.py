"""Text layer. Usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html"""
import sys
P = sys.argv[1]
TOTAL = 58.4
# where the text sits: "R" = on the dark blinds right of the head, "L" = top left in the blending shots, "Z" = far right while the blender is held close
PLACES = [("R", 0, 24.95), ("Z", 24.95, 28.6), ("L", 28.6, 49.87), ("R", 49.87, TOTAL)]
TITLES = [("R", 3.55, 8.3), ("R", 16.0, 24.75), ("L", 28.85, 49.75), ("R", 50.05, TOTAL)]  # "Blender Simmo"; off while the jars are held close
# id, start, end (None = hold), html, pulse time   (only what is said on camera; the blending shots repeat it)
PILLS = [
    ("s1", 3.62, 5.62, "seller <b>turunkan harga</b>", 4.45),
    ("s2", 5.98, 8.12, "korang dapat <b>3 bekas</b>", 7.24),
    ("s3", 16.3, 17.95, "<b>macam-macam</b> fungsi", 16.75),
    ("s4", 18.4, 21.05, "nak buat <b>juice</b> pun boleh", 18.7),
    ("s5", 22.0, 24.7, "kuasa motor <b>550 watt</b>", 23.4),
    ("s6", 29.05, 34.6, "bekas <b>1.6 liter</b>", None),
    ("s7", 35.2, 38.5, "bekas <b>0.7 liter</b>", None),
    ("s8", 38.8, 42.1, "<b>macam-macam</b> fungsi", None),
    ("s9", 42.9, 46.2, "kuasa motor <b>550 watt</b>", None),
    ("s10", 46.5, 49.6, "speed ada <b>sampai 5</b>", None),
    ("s11", 50.12, 51.95, "yang mana nak <b>jimat</b>", 50.66),
    ("s12", 52.15, 54.3, "blender <b>3-in-1</b>", 52.74),
    ("s13", 55.0, None, "tengok sendiri dapat <b>harga berapa</b>", 56.74),
]
TALLY = [("t1", 9.55, "<i>1</i>1.6 liter"), ("t2", 12.85, "<i>2</i>0.7 liter"), ("t3", 14.6, "<i>3</i>0.3 liter")]  # the three jars, as they are said
TALLY_OUT = 15.8
SPEED = (26.45, 28.3)  # "speed ada sampai 5"
def r(x): return f"{x:.3f}".rstrip("0").rstrip(".")
divs, js = [], []
place = lambda t: next(p for p, a, b in PLACES if a <= t < b)
clip = lambda i, a, b, tr, p, body: f'    <div id="{i}" class="ov clip" data-start="{r(a)}" data-duration="{r(b - a)}" data-track-index="{tr}"><div class="{p}">{body}</div></div>'
for i, (pid, st, en, html, pulse) in enumerate(PILLS):
    end = min(PILLS[i + 1][1] - 0.06, en + 0.2) if i + 1 < len(PILLS) else TOTAL
    divs.append(clip(f"o-{pid}", st - 0.05, end, 2, place(st), f'<div class="sp"><span id="{pid}">{html}</span></div>'))
    js.append(f'    tl.fromTo("#{pid}", {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }}, {r(st)});')
    if en is not None: js.append(f'    tl.to("#{pid}", {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, {r(en)});')
    if pulse is not None: js.append(f'    tl.to("#{pid}", {{ scale: 1.07, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, {r(max(pulse, st + 0.32))});')
divs.append(clip("o-tally", TALLY[0][1] - 0.05, TALLY_OUT + 0.2, 2, "R", '<div class="ty">' + "".join(f'<span id="{a}">{h}</span>' for a, _, h in TALLY) + "</div>"))
for a, t, _ in TALLY: js.append(f'    tl.fromTo("#{a}", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.34, ease: "back.out(1.8)" }}, {r(t)});')
js.append(f'    tl.to("#o-tally .ty", {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, {r(TALLY_OUT)});')
divs.append(clip("o-speed", SPEED[0] - 0.05, SPEED[1] + 0.2, 2, "Z", '<div class="nm" id="nm"><small>speed<br>sampai</small><b id="n5">5</b></div>'))
js.append(f'    tl.fromTo("#nm small", {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }}, {r(SPEED[0])});')
js.append(f'    tl.fromTo("#n5", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.36, ease: "back.out(2)" }}, 27.3);')
js.append(f'    tl.to("#nm", {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, {r(SPEED[1])});')
titles, scrims = [], []
SCRIMS = [("R", 0, 8.3), ("R", 9.4, 24.75), ("Z", 26.3, 28.55), ("L", 28.6, 49.87), ("R", 49.87, TOTAL)]
for n, (p, a, b) in enumerate(SCRIMS): scrims.append(clip(f"o-scrim{n}", a, b, 3, p, '<div class="scrim"></div>'))
for n, (p, a, b) in enumerate(TITLES):
    titles.append(clip(f"o-title{n}", a, b, 1, p, f'<div class="ttl"><span id="tt-{n}" class="ttl-b">Blender<br>Simmo</span></div>'))
    js.append(f'    tl.fromTo("#tt-{n}", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out" }}, {r(a + 0.02)});')
    if b < TOTAL: js.append(f'    tl.to("#tt-{n}", {{ opacity: 0, filter: "blur(6px)", duration: 0.18, ease: "power2.in" }}, {r(b - 0.2)});')
head = open(sys.argv[2]).read().split('<div id="root"')[0]
css = """
    #root .hk, #root .ttl, #root .sp, #root .ty { left: 688px; width: 372px; text-align: center; }
    #root .hk { top: 150px; left: 660px; width: 410px; } #root .hk-s { display: block; font-size: 52px; line-height: 1.12; letter-spacing: 0.05em; } #root .hk-b { display: block; font-size: 118px; line-height: 0.92; margin-top: 14px; }
    #root .ttl { top: 140px; } #root .ttl-b { display: block; font-size: 88px; line-height: 0.95; text-shadow: 0 2px 5px rgba(0,0,0,0.6), 0 3px 18px rgba(0,0,0,0.7); }
    #root .sp { top: 330px; } #root .sp span { display: inline-block; white-space: normal; max-width: 364px; font-size: 36px; line-height: 1.25; padding: 12px 24px; border-radius: 30px; background: rgba(20,16,14,0.7); }
    #root .sp span b { white-space: nowrap; }
    #root .L .ttl, #root .L .sp { left: 14px; } #root .L .ttl-b { text-shadow: 0 2px 4px rgba(0,0,0,0.75), 0 2px 12px rgba(0,0,0,0.75), 0 3px 26px rgba(0,0,0,0.6); }
    #root .scrim { left: 560px; right: auto; width: 520px; top: 0; height: 700px; background: linear-gradient(90deg, rgba(10,9,8,0) 0%, rgba(10,9,8,0.3) 38%, rgba(10,9,8,0.42) 100%); -webkit-mask-image: linear-gradient(180deg, #000 0%, #000 62%, transparent 100%); mask-image: linear-gradient(180deg, #000 0%, #000 62%, transparent 100%); }
    #root .L .scrim { left: 0; width: 560px; background: linear-gradient(270deg, rgba(10,9,8,0) 0%, rgba(10,9,8,0.36) 38%, rgba(10,9,8,0.46) 100%); }
    #root .Z .scrim { left: 720px; width: 360px; height: 560px; }
    #root .ty { position: absolute; top: 150px; display: flex; flex-direction: column; align-items: center; gap: 16px; }
    #root .ty span { display: inline-flex; align-items: center; gap: 14px; font-weight: 800; font-size: 42px; color: #ffe7a8; padding: 9px 26px 9px 10px; border-radius: 44px; background: rgba(20,16,14,0.72); border: 1.5px solid rgba(255,236,214,0.55); white-space: nowrap; }
    #root .ty i { font-style: normal; font-weight: 900; width: 52px; height: 52px; line-height: 52px; border-radius: 50%; background: #fff; color: #7d1f31; text-align: center; font-size: 32px; }
    #root .nm { position: absolute; left: 846px; width: 220px; top: 140px; text-align: center; color: #fff; text-shadow: 0 2px 5px rgba(0,0,0,0.65), 0 3px 18px rgba(0,0,0,0.7); }
    #root .nm small { display: block; font-size: 38px; line-height: 1.12; font-weight: 800; } #root .nm b { display: block; font-size: 190px; line-height: 1; font-weight: 900; color: #ffe7a8; }
  </style>"""
assert head.count("</style>") == 1; head = head.replace("</style>", css.lstrip("\n"))
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
{chr(10).join(scrims)}
    <!-- HOOK: "Blender Simmo 3-in-1 sekarang ni kan tengah murah" -->
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="3.45" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">BLENDER<br>3-IN-1</span><span id="hk-b" class="hk-b">tengah<br>murah!</span></div>
    </div>

    <!-- TITLE -->
{chr(10).join(titles)}

    <!-- SPEC LINES (one at a time) -->
{chr(10).join(divs)}
  </div>

  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hk-s", {{ opacity: 0, scale: 1.25, filter: "blur(6px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.08);
    tl.fromTo("#hk-b", {{ opacity: 0, y: 18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out" }}, 0.3);
    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 2.62);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 3.3);
{chr(10).join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
