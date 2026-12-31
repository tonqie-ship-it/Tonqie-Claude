"""Text layer. Usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
Talking shots: the face is near the top and the packs are in the middle, so the text sits one line at a time in a band below them (y 1070-1245, x 200-785);
close-ups and the kitchen demo: the same band at the top (y 262-450), so the nozzle and scraper stay visible. Clear of the caption, the product link, TikTok's side crop and right-hand icons.
Only what is said on camera, plus two short labels for what the hands do in the demo (picit gam, ratakan)."""
import sys
P = sys.argv[1]
TOTAL = 56.367
HEADS = [  # time, end (None = hold), place, words
    (8.92, 11.2, "L", "Plastic Steel Mud"), (17.02, 23.08, "T", "Dapat satu set"), (30.64, 31.96, "L", "Kalau ada masalah"),
    (39.3, 40.24, "L", "Nak jimat?"), (43.34, 44.74, "L", "Plastic Steel Mud"), (52.1, 53.66, "L", "Beli combo pack"),
]
PILLS = [  # id, start, end (None = hold), place, html, pulse time
    ("p0", 4.94, 6.68, "L", "boleh <b>baiki sendiri</b> je", 5.5),
    ("p1", 11.38, 13.4, "L", "2 tub <b>dah habis</b>", 12.72),
    ("p2", 14.16, 16.36, "L", "<b>repeat order</b> lagi", 14.7),
    ("p3", 23.45, 25.08, "L", "cara guna <b>senang sangat</b>", 24.4),
    ("p4", 25.45, 27.15, "T", "<u>1</u>picit <b>gam</b>", None),
    ("p5", 27.45, 29.1, "T", "<u>2</u>ratakan guna <b>scraper</b>", None),
    ("p6", 32.22, 33.3, "T", "sinki <b>bocor</b>", 32.46),
    ("p7", 33.66, 35.1, "T", "mozek <b>berlubang</b>", 34.5),
    ("p8", 35.46, 36.28, "T", "nak <b>tampal</b>", None),
    ("p9", 40.42, 41.9, "L", "tak nak bayar <b>upah tukang</b>", 41.46),
    ("p10", 44.92, 46.05, "L", "sekarang tengah <b>promo</b>", 45.6),
    ("p11", 46.3, 48.2, "L", "cepat-cepat buat <b>pilihan</b>", 47.3),
    ("p12", 48.6, 49.68, "L", "yang mana <b>nak grab?</b>", 49.25),
    ("p13", 49.86, 51.36, "L", "pergi grab <b>laju-laju</b>", 50.45),
]
CHIPS = [("cs", "T", 23.08, [("c1", 18.04, "1 tub <b>gam</b>"), ("c2", 21.46, "+ <b>scraper</b> sekali")]), ("cj", "L", None, [("j1", 53.83, "lagi <b>jimat</b>"), ("j2", 54.45, "lagi <b>berbaloi</b>")])]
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
SCRIMS = [("L", 0, 6.8), ("L", 8.8, 16.533), ("T", 16.9, 23.233), ("L", 23.4, 25.2), ("T", 25.3, 29.2), ("L", 30.5, 32.1), ("T", 32.15, 36.4), ("L", 39.2, TOTAL)]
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
    <div id="o-hook" class="ov clip" data-start="0" data-duration="4.75" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">SINKI BOCOR?</span><span id="hk-b" class="hk-b">tak perlu panggil tukang</span></div>
    </div>
{nl.join(divs)}
  </div>

  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hk-s", {{ opacity: 0, scale: 1.2, filter: "blur(6px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.05);
    tl.fromTo("#hk-b", {{ opacity: 0, y: 18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.3);
    tl.to("#hk-b", {{ scale: 1.07, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 3.8);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 4.52);
{nl.join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
