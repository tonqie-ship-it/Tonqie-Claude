"""Text layer. Usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
Talking shots: the face is near the top and the packs are in the middle, so the text sits one line at a time in a band below them (y 1070-1245, x 200-785);
close-ups and the kitchen demo: the same band at the top (y 262-450), so the nozzle and scraper stay visible. Clear of the caption, the product link, TikTok's side crop and right-hand icons.
Only words that are said, on camera or in the voice-over."""
import sys
P = sys.argv[1]
TOTAL = 82.300
HEADS = [  # time, end (None = hold), place, words
    (9.2, 10.62, "L", "Plastic Steel Mud"), (11.36, 18.28, "T", "Dapat satu set"), (42.73, 44.38, "L", "Cara guna"), (79.19, 80.67, "L", "Beli combo pack"),
]
PILLS = [  # id, start, end (None = hold), place, html, pulse time
    ("p0", 5.38, 7.05, "L", "boleh <b>baiki sendiri</b> je", 5.95),
    ("p3", 18.62, 20.36, "L", "cara guna <b>senang sangat</b>", 19.45),
    ("v1", 22.59, 24.58, "L", "<b>waterproof</b> &amp; <b>mold proof</b>", 23.33),
    ("v2", 25.99, 27.83, "L", "tahan <b>air</b> dan <b>kulat</b>", 27.17),
    ("v3", 29.09, 30.93, "T", "<b>sangat kuat</b> selepas mengeras", 29.89),
    ("v4", 31.61, 33.73, "T", "1 tub <b>125ml</b>", 32.23),
    ("v5", 34.87, 36.03, "L", "tak perlu <b>bancuh</b>", None),
    ("v6", 40.69, 42.13, "L", "<b>wajib kering</b> dulu", 41.19),
    ("v7", 44.65, 46.93, "L", "<u>1</u>cuci dulu", None),
    ("v8", 47.33, 48.98, "L", "<u>2</u>picit gam", None),
    ("v9", 49.75, 52.73, "T", "<u>3</u>ratakan dengan <b>scraper</b>", 50.93),
    ("va", 53.81, 56.33, "T", "comot? <b>boleh cuci</b>", 55.05),
    ("vb", 58.07, 59.83, "T", "bukan <b>mozek</b> sahaja", 58.99),
    ("vc", 60.53, 62.55, "L", "boleh juga guna dekat", None),
    ("vd", 71.19, 74.83, "L", "macam saya, <b>beli combo</b>", 72.29),
    ("p12", 75.65, 76.61, "L", "yang mana <b>nak grab?</b>", 76.21),
    ("p13", 76.75, 78.27, "L", "pergi grab <b>laju-laju</b>", 77.27),
]
CHIPS = [("cs", "T", 18.28, [("c1", 12.6, "1 tub <b>gam</b>"), ("c2", 16.4, "+ <b>scraper</b> sekali")]), ("cm", "L", 65.93, [("m1", 62.77, "kaca"), ("m2", 64.09, "logam"), ("m3", 64.89, "kayu"), ("m4", 65.21, "plastik")]),
    ("cj", "L", None, [("j1", 80.81, "lagi <b>jimat</b>"), ("j2", 81.19, "lagi <b>berbaloi</b>")])]
r = lambda x: f"{x:.3f}".rstrip("0").rstrip(".")
clip = lambda i, a, b, tr, p, body: f'    <div id="{i}" class="ov clip" data-start="{r(a)}" data-duration="{r(b - a)}" data-track-index="{tr}"><div class="{p}">{body}</div></div>'
divs, js = [], []
def show(i, t, kind="up"):
    f, to, d, e = {"up": ("opacity: 0, y: 10, filter: \"blur(6px)\"", "opacity: 1, y: 0, filter: \"blur(0px)\"", 0.3, "expo.out"),
        "pop": ("opacity: 0, scale: 0.5", "opacity: 1, scale: 1", 0.34, "back.out(1.9)"),
        "script": ("opacity: 0, y: 14, filter: \"blur(10px)\"", "opacity: 1, y: 0, filter: \"blur(0px)\"", 0.45, "expo.out")}[kind]
    js.append(f'    tl.fromTo("{i}", {{ {f} }}, {{ {to}, duration: {d}, ease: "{e}" }}, {r(t)});')
def hide(i, t): js.append(f'    tl.to("{i}", {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, {r(t)});')
def pulse(i, t, s=1.07): js.append(f'    tl.to("{i}", {{ scale: {s}, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, {r(t)});')

for n, (a, end, pl, word) in enumerate(HEADS):
    divs.append(clip(f"o-h{n}", a - 0.05, end + 0.18 if end else TOTAL, 1, pl, f'<div class="hd" id="h{n}"><span id="w{n}">{word}</span></div>'))
    show(f"#w{n}", a, "script")
    if end: hide(f"#h{n}", end)
for i, (pid, st, en, pl, html, pu) in enumerate(PILLS):
    end = min(PILLS[i + 1][1] - 0.06 if i + 1 < len(PILLS) else TOTAL, en + 0.18) if en else TOTAL
    solo = " solo" if pl == "T" else ""
    divs.append(clip(f"o-{pid}", st - 0.05, end, 2, pl, f'<div class="sp{solo}"><span id="{pid}">{html}</span></div>'))
    show(f"#{pid}", st)
    if en: hide(f"#{pid}", en)
    if pu: pulse(f"#{pid}", max(pu, st + 0.32))
for cid, pl, end, items in CHIPS:
    divs.append(clip(f"o-{cid}", items[0][1] - 0.05, end + 0.18 if end else TOTAL, 4, pl, f'<div class="sp ch" id="{cid}">' + "".join(f'<span id="{i}">{h}</span>' for i, _, h in items) + "</div>"))
    for i, t, _ in items: show(f"#{i}", t, "pop")
    if end: hide(f"#{cid}", end)
SCRIMS = [("L", 0, 7.2), ("L", 9.0, 10.75), ("T", 11.2, 18.4), ("L", 18.5, 20.5), ("L", 22.33, 28.03), ("T", 28.83, 33.88), ("L", 34.53, 49.18), ("T", 49.53, 60.03), ("L", 60.33, 66.13), ("L", 70.93, 75.08), ("L", 75.52, TOTAL)]
scrims = [clip(f"o-scrim{n}", a, b, 3, p, '<div class="scrim"></div>') for n, (p, a, b) in enumerate(SCRIMS)]
head = open(sys.argv[2]).read().split('<div id="root"')[0]
SH = "text-shadow: 0 2px 5px rgba(0,0,0,0.6), 0 3px 18px rgba(0,0,0,0.65);"
css = f"""
    #root .hk {{ top: 1068px; left: 95px; width: 800px; }} #root .hk-s {{ font-size: 58px; font-weight: 900; letter-spacing: 0.08em; margin-right: -0.08em; color: #ffe7a8; {SH} }} #root .hk-b {{ font-size: 76px; line-height: 1.15; {SH} }}
    #root .hd {{ position: absolute; left: 95px; width: 800px; top: 1140px; text-align: center; white-space: nowrap; }} #root .T .hd {{ left: 140px; top: 268px; }}
    #root .hd span {{ display: inline-block; font-family: "Great Vibes", cursive; font-size: 82px; line-height: 1.12; color: #fff; {SH} }} #root .T .hd span {{ font-size: 98px; }}
    #root .L .hd span, #root .hk-b {{ -webkit-text-stroke: 1.6px #fff; text-shadow: 0 0 5px rgba(0,0,0,0.85), 0 2px 12px rgba(0,0,0,0.85), 0 0 34px rgba(0,0,0,0.7); }}
    #root .sp {{ position: absolute; left: 95px; width: 800px; top: 1172px; text-align: center; }} #root .T .sp {{ left: 140px; top: 390px; }} #root .T .sp.solo {{ top: 300px; }}
    #root .ch {{ display: flex; justify-content: center; gap: 14px; }}
    #root .sp span {{ display: inline-block; font-weight: 700; color: #fff; white-space: nowrap; font-size: 36px; line-height: 1.2; padding: 11px 24px; border-radius: 44px; background: rgba(18,20,26,0.76); border: 1.5px solid rgba(255,236,214,0.55); }}
    #root .sp b {{ font-weight: 900; color: #ffe7a8; }} #root .solo span {{ font-size: 46px; }}
    #root .sp u {{ display: inline-block; text-decoration: none; font-weight: 900; width: 46px; height: 46px; line-height: 46px; margin: 0 14px 0 -12px; border-radius: 50%; text-align: center; background: #ffe7a8; color: #1d4f8f; }}
    #root .scrim {{ left: 0; width: 1080px; top: 920px; height: 480px; background: linear-gradient(180deg, rgba(10,12,16,0) 0%, rgba(10,12,16,0.28) 34%, rgba(10,12,16,0.28) 66%, rgba(10,12,16,0) 100%); }}
    #root .T .scrim {{ top: 0; height: 640px; background: linear-gradient(180deg, rgba(10,12,16,0.3) 0%, rgba(10,12,16,0.42) 45%, rgba(10,12,16,0.36) 66%, rgba(10,12,16,0) 100%); }}
  </style>"""
assert head.count("</style>") == 1; head = head.replace("</style>", css.lstrip("\n"))
nl = "\n"
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
{nl.join(scrims)}
    <!-- HOOK: "sinki bocor ... tak perlu panggil tukang dah" -->
    <div id="o-hook" class="ov clip" data-start="0" data-duration="5" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">SINKI BOCOR?</span><span id="hk-b" class="hk-b">tak perlu panggil tukang</span></div>
    </div>
{nl.join(divs)}
  </div>

  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hk-s", {{ opacity: 0, scale: 1.2, filter: "blur(6px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.05);
    tl.fromTo("#hk-b", {{ opacity: 0, y: 18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.3);
    tl.to("#hk-b", {{ scale: 1.07, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 4.04);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 4.78);
{nl.join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
