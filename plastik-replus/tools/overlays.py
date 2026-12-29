"""Text layer. Usage: python3 -I tools/overlays.py <project> <skill>/templates/overlays_aesthetic.html
Text sits top right on the cabinets (R), top left beside the packs on the table (L), or across the top (C); never over the face or the pack.
Only what is said on camera; the name and "Strong & Sturdy" are read off the pack."""
import sys
P = sys.argv[1]
TOTAL = 57.967
HEADS = [  # number, time of the number, time of the word, word, end
    ("1", 5.98, 6.54, "Saiz", 13.92), ("2", 14.28, 15.24, "Material", 21.4), ("3", 31.54, 32.36, "Cara guna", 41.25),
    ("", None, 44.26, "Lebih praktikal", 46.4), ("", None, 46.95, "Sekoplas RePlus", None),
]
PILLS = [  # id, start, end (None = hold), html, pulse time
    ("s1", 9.72, 13.85, "jangan <b>terlampau</b>", None),
    ("s2", 17.48, 19.02, "plastik yang <b>digunakan</b>", 18.42),
    ("s3", 19.22, 21.35, "<b>ciri-ciri</b> yang ada", None),
    ("s4", 34.48, 37.1, "jenis <b>bergulung</b>", 35.04),
    ("s5", 37.4, 39.82, "senang <b>koyakkan</b>", 38.6),
    ("s6", 40.02, 41.2, "<b>satu persatu</b>", 40.42),
    ("s7", 45.0, 46.35, "kegunaan <b>seharian</b>", 45.86),
    ("s8", 52.3, 55.7, "ada <b>pilihan saiz</b>", None),
    ("s9", 55.92, None, "tengok sendiri<br>dapat <b>harga berapa</b>", 57.24),
]
X = '<svg viewBox="0 0 24 24"><path d="M5 5 L19 19 M19 5 L5 19" stroke="#ff8d7a" stroke-width="4.4" stroke-linecap="round" fill="none"/></svg>'
CHIPS = [("c1", 10.4, 13.85, X + "kecil"), ("c2", 11.72, 13.85, X + "besar")]
SIZES = [("z1", 53.88, "S"), ("z2", 54.3, "M"), ("z3", 54.76, "L")]; SIZES_OUT = 55.7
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

for n, (num, a, b, word, end) in enumerate(HEADS):
    divs.append(clip(f"o-h{n}", (a or b) - 0.05, end + 0.18 if end else TOTAL, 1, "R", f'<div class="hd" id="h{n}">' + (f'<i id="n{n}">{num}</i>' if num else "") + f'<span id="w{n}"{' style="font-size:84px"' if len(word) > 14 else ''}>{word}</span></div>'))
    if num: show(f"#n{n}", a, "pop")
    show(f"#w{n}", b, "script")
    if end: hide(f"#h{n}", end)
for i, (pid, st, en, html, pu) in enumerate(PILLS):
    end = min(PILLS[i + 1][1] - 0.06, en + 0.18) if en else TOTAL
    divs.append(clip(f"o-{pid}", st - 0.05, end, 2, "R", f'<div class="sp"><span id="{pid}">{html}</span></div>'))
    show(f"#{pid}", st)
    if en: hide(f"#{pid}", en)
    if pu: pulse(f"#{pid}", max(pu, st + 0.32))
divs.append(clip("o-chips", CHIPS[0][1] - 0.05, 14.03, 4, "R", '<div class="ch" id="chw">' + "".join(f'<span id="{a}">{h}</span>' for a, _, _, h in CHIPS) + "</div>"))
for a, t, *_ in CHIPS: show(f"#{a}", t, "pop")
hide("#chw", 13.85)
divs.append(clip("o-size", SIZES[0][1] - 0.05, SIZES_OUT + 0.18, 4, "R", '<div class="sz" id="szw">' + "".join(f'<span id="{a}">{h}</span>' for a, _, h in SIZES) + "</div>"))
for a, t, _ in SIZES: show(f"#{a}", t, "pop")
hide("#szw", SIZES_OUT)
# "ada tiga perkara yang korang kena tengok dulu"
divs.append(clip("o-three", 2.72, 5.5, 2, "R", '<div class="th" id="th"><b id="th1">3</b><span id="th2">PERKARA</span><small id="th3">kena tengok<br>dulu</small></div>'))
show("#th1", 2.86, "pop"); show("#th2", 3.22); show("#th3", 4.32); hide("#th", 5.3)
# table: "untuk RePlus ni dia gunakan HDPE"; closer: "tak mudah koyak"; outdoors: "strong dan sturdy"
divs.append(clip("o-hdpe", 22.85, 25.85, 2, "L", '<div class="hp" id="hp"><small id="hp1">RePlus guna</small><b id="hp2">HDPE</b></div>'))
show("#hp1", 22.95); show("#hp2", 23.62, "pop"); hide("#hp", 25.66)
divs.append(clip("o-ss", 27.4, 29.38, 2, "C", '<div class="ss" id="ss"><span id="ss1" style="margin-right:0.22em">Strong</span><span id="ss2">&amp; Sturdy</span></div>'))
show("#ss1", 27.5, "script"); show("#ss2", 28.05, "script"); hide("#ss", 29.2)
divs.append(clip("o-ky", 29.66, 31.3, 2, "L", '<div class="sp"><span id="ky">tak mudah<br><b>koyak</b></span></div>'))
show("#ky", 29.74); pulse("#ky", 30.84); hide("#ky", 31.12)
SCRIMS = [("C", 0, 2.72), ("R", 2.72, 21.533), ("L", 22.6, 25.967), ("C", 27.2, 29.433), ("L", 29.5, 31.333), ("R", 31.333, 41.4), ("R", 43.967, TOTAL)]
scrims = [clip(f"o-scrim{n}", a, b, 3, p, '<div class="scrim"></div>') for n, (p, a, b) in enumerate(SCRIMS)]
head = open(sys.argv[2]).read().split('<div id="root"')[0]
SH = "text-shadow: 0 2px 5px rgba(0,0,0,0.6), 0 3px 18px rgba(0,0,0,0.65);"
css = f"""
    #root .hk {{ top: 136px; left: 90px; width: 900px; }} #root .hk-s {{ font-size: 46px; letter-spacing: 0.2em; margin-right: -0.2em; {SH} }} #root .hk-b {{ font-size: 122px; line-height: 0.95; {SH} }}
    #root .hd {{ position: absolute; right: 36px; top: 136px; display: flex; align-items: center; gap: 20px; white-space: nowrap; }}
    #root .hd span {{ font-family: "Great Vibes", cursive; font-size: 98px; line-height: 1.1; color: #fff; {SH} }}
    #root .hd i {{ font-style: normal; font-weight: 900; font-size: 50px; width: 82px; height: 82px; line-height: 82px; border-radius: 50%; text-align: center; background: #ffe7a8; color: #1d4f8f; box-shadow: 0 4px 16px rgba(0,0,0,0.35); }}
    #root .sp {{ left: auto; right: 36px; top: 262px; width: 520px; text-align: right; }}
    #root .sp span {{ font-size: 34px; line-height: 1.28; padding: 11px 24px; border-radius: 32px; text-align: center; background: rgba(18,20,26,0.72); transform-origin: 80% 50%; }}
    #root .ch, #root .sz {{ position: absolute; right: 36px; top: 342px; display: flex; gap: 12px; }}
    #root .ch span {{ display: inline-flex; align-items: center; gap: 9px; font-weight: 800; font-size: 33px; color: #ffe7a8; padding: 9px 20px 9px 15px; border-radius: 40px; background: rgba(18,20,26,0.72); border: 1.5px solid rgba(255,236,214,0.55); }} #root .ch svg {{ width: 28px; height: 28px; }}
    #root .sz {{ gap: 16px; top: 346px; }} #root .sz span {{ width: 88px; height: 88px; line-height: 88px; border-radius: 50%; text-align: center; font-weight: 900; font-size: 46px; background: #ffe7a8; color: #1d4f8f; box-shadow: 0 4px 16px rgba(0,0,0,0.35); }}
    #root .th {{ position: absolute; right: 18px; top: 132px; width: 290px; text-align: center; color: #fff; {SH} }} #root .th b {{ display: block; font-size: 220px; line-height: 0.95; font-weight: 900; color: #ffe7a8; }}
    #root .th span {{ display: block; font-size: 46px; font-weight: 900; letter-spacing: 0.06em; }} #root .th small {{ display: block; font-size: 34px; font-weight: 700; margin-top: 6px; }}
    #root .hp {{ position: absolute; left: 36px; top: 150px; width: 330px; color: #fff; {SH} }} #root .hp small {{ display: block; font-size: 38px; font-weight: 800; }} #root .hp b {{ display: block; font-size: 104px; line-height: 1; font-weight: 900; color: #ffe7a8; transform-origin: 0 50%; }}
    #root .ss {{ position: absolute; left: 0; width: 1080px; top: 150px; text-align: center; }} #root .ss span {{ display: inline-block; font-family: "Great Vibes", cursive; font-size: 128px; line-height: 1.1; color: #fff; {SH} }}
    #root .L .sp {{ left: 36px; right: auto; top: 160px; text-align: left; }} #root .L .sp span {{ font-size: 42px; transform-origin: 20% 50%; }}
    #root .scrim {{ left: 0; width: 1080px; top: 0; height: 640px; background: radial-gradient(55% 68% at 88% 32%, rgba(10,12,16,0.46) 0%, rgba(10,12,16,0.28) 55%, rgba(10,12,16,0) 100%); }}
    #root .L .scrim {{ background: radial-gradient(50% 62% at 10% 34%, rgba(10,12,16,0.55) 0%, rgba(10,12,16,0.3) 50%, rgba(10,12,16,0) 100%); }}
    #root .C .scrim {{ left: 0; width: 1080px; height: 480px; background: linear-gradient(180deg, rgba(10,12,16,0.55) 0%, rgba(10,12,16,0.42) 50%, rgba(10,12,16,0) 100%); }}
  </style>"""
assert head.count("</style>") == 1; head = head.replace("</style>", css.lstrip("\n"))
nl = "\n"
html = head + f'''<div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
{nl.join(scrims)}
    <!-- HOOK: "Sebelum korang beli plastik sampah" -->
    <div id="o-hook" class="ov clip" data-start="0" data-duration="2.7" data-track-index="0">
      <div class="hk"><span id="hk-s" class="hk-s">SEBELUM BELI</span><span id="hk-b" class="hk-b">plastik sampah</span></div>
    </div>
{nl.join(divs)}
  </div>

  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#hk-s", {{ opacity: 0, scale: 1.2, filter: "blur(6px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.05);
    tl.fromTo("#hk-b", {{ opacity: 0, y: 18, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }}, 0.3);
    tl.to("#hk-b", {{ scale: 1.07, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, 1.2);
    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 2.48);
{nl.join(js)}

    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(f"{P}/compositions/overlays.html", "w").write(html)
