#!/usr/bin/env python3
"""Sampul buku self-adhesive (40 keping): TikTok edit in the Masaki aesthetic style, from one talking-head clip.
Writes sampul-2/<video>/ as a HyperFrames project, then re-applies the colour grade.

Usage: python3 build.py
Needs: _footage/<seg>_<j>.mp4 (cut.py from cuts.json; raw v.mov), _sfx/ and ../masaki/_music/music_masaki.wav.
She sits on a sofa: face at 12-35 %, the covers on her lap or held at her chest (40-75 %).
Pills go low, on her skirt (about 1450-1500 px), clear of the covers.
"""
import json, os, shutil, subprocess, sys

M = os.path.dirname(os.path.abspath(__file__))
BEG = os.path.join(os.path.dirname(M), "beg-sling")
MUSIC = os.path.join(os.path.dirname(M), "masaki", "_music", "music_masaki.wav")
W, H = 1080, 1920
CUTS = json.load(open(f"{M}/cuts.json"))  # seg -> [[file, in, out], ...]
VIDEOS = {"sampul-2-40-keping": ["hook", "mudah", "cta"],
          # V2 (50 s): the sizes clip (h.mov, 720p) opens, then the 40 keping edit with one line shortened
          "sampul-2-3-saiz": ["tiga", "s", "m", "hook", "mudah2", "cta"]}

LAP, LOW = 1450, 1500
HOOKS = {"sampul-2-40-keping": ("DAPAT 40 KEPING!", "sampul buku sekolah", 1400, ("hook", 0, 21.22)),
         "sampul-2-3-saiz": ("SAMPUL BUKU", "ada 3 saiz!", 1400, ("tiga", 0, 0.64))}
HOOK_END = {"sampul-2-40-keping": ("hook", 0, 19.5), "sampul-2-3-saiz": ("tiga", 1, 4.45)}
# pills: (piece, src time, html, top[, centre x]). A pill holds until the next one (or the next segment).
PILLS = {
    "tiga":  [(1, 4.74, "3 saiz · <b>S, M & L</b>", LOW)],
    "s":     [(0, 8.68, "<b>size S</b> · buku latihan coklat", LOW)],
    "m":     [(0, 13.58, "<b>size M</b> · buku teks", LOW), (1, 17.4, "<b>bukan</b> untuk buku teks milik sekolah", LOW)],
    "mudah2": [(0, 0.84, "<b>self-adhesive</b> · mudah", LAP), (0, 2.94, "<b>jimat masa</b> & tenaga", LAP),
               (1, 8.7, "cabut pelekat · <b>tampal je</b>", LAP)],
    "hook":  [(0, 16.05, "kedai lain · <b>30 keping</b> je", LAP, 330), (0, 19.56, "seller ni · <b>40 keping</b>", LAP, 330), (0, 22.24, "<b>extra 10 keping</b> size M", LAP, 330),
              (0, 26.24, "total <b>40 keping</b>", LAP, 330)],
    "mudah": [(0, 0.84, "<b>self-adhesive</b> · mudah", LAP), (0, 2.94, "<b>jimat masa</b> & tenaga", LAP),
              (0, 8.7, "cabut pelekat · <b>tampal je</b>", LAP)],
    "cta":   [(0, 30.36, "tengah <b>promo</b>", LOW), (0, 35.54, "pilih saiz · <b>beli combo</b>", LOW),
              (0, 37.88, "<b>lagi jimat</b>, lagi berbaloi", LOW)],
}
CLOSE = set()
SNAPS = [("tiga", 0, 0.64), ("hook", 0, 21.22), ("mudah", 0, 10.7), ("cta", 0, 37.88)]
PROMO = {}
CLICK = [("mudah", 0, 9.42), ("mudah2", 1, 9.42)]
PING = [("cta", 0, 34.5)]  # "beg kuning" (spoken only, never on screen)
GRADE = f"{M}/grade.json"

# zoom per piece, the same in every video so one text position fits the shot everywhere.
# Pieces with a punch-in, and the CTA pieces, push in from 1.0 (less crop); the rest alternate.
_ALL = sorted(f"{s}_{j}" for s in CUTS for j in range(len(CUTS[s])))
_IN = {f"{s}_{j}" for s, j, _ in SNAPS} | {p for p in _ALL if p.startswith("cta")}


def zoom(cid):
    return (1.0, 1.06) if cid in _IN or _ALL.index(cid) % 2 == 0 else (1.14, 1.08)


def r(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def build(name):
    P = f"{M}/{name}"
    order = VIDEOS[name]
    # ---- clips back to back
    clips, t = [], 0.0  # (cid, seg, piece, start, dur, src_in)
    for seg in order:
        for j, (f, a, b) in enumerate(CUTS[seg]):
            clips.append((f"{seg}_{j}", seg, j, round(t, 3), round(b - a, 3), a))
            t += b - a
    total = round(t, 3)
    seg_start = {}
    for c in clips:
        seg_start.setdefault(c[1], c[3])

    def o(seg, j, src):
        c = next(c for c in clips if c[1] == seg and c[2] == j)
        return round(c[3] + src - c[5], 3)

    def clip_end(seg, j):
        c = next(c for c in clips if c[1] == seg and c[2] == j)
        return round(c[3] + c[4], 3)

    def seg_end(seg):
        return max(clip_end(c[1], c[2]) for c in clips if c[1] == seg)

    # ---- project skeleton
    os.makedirs(f"{P}/assets/footage", exist_ok=True)
    os.makedirs(f"{P}/assets/bgm", exist_ok=True)
    os.makedirs(f"{P}/compositions", exist_ok=True)
    for d in ("fonts", "sfx"):
        if not os.path.isdir(f"{P}/assets/{d}"):
            shutil.copytree(f"{BEG}/assets/{d}", f"{P}/assets/{d}")
    for fn in os.listdir(f"{M}/_sfx"):  # extra Pixabay SFX from the HyperFrames library (chime)
        shutil.copy(f"{M}/_sfx/{fn}", f"{P}/assets/sfx/{fn}")
    for fn in ("hyperframes.json", "CLAUDE.md", "AGENTS.md"):
        shutil.copy(f"{BEG}/{fn}", f"{P}/{fn}")
    pkg = json.load(open(f"{BEG}/package.json"))
    pkg["name"] = name
    json.dump(pkg, open(f"{P}/package.json", "w"), indent=2)
    json.dump({"id": name, "name": name, "createdAt": "2026-12-23T09:00:00.000Z"}, open(f"{P}/meta.json", "w"), indent=2)
    for c in clips:
        dst = f"{P}/assets/footage/{c[0]}.mp4"
        if not os.path.exists(dst):
            os.link(f"{M}/_footage/{c[0]}.mp4", dst)
    bgm = f"{P}/assets/bgm/track.wav"
    # loop the 30 s bed with a crossfade, trim to length, normalise
    src = MUSIC
    n = int(total // 27) + 1
    ins, fc, prev = [], [], "[0:a]"
    for k in range(n + 1):
        ins += ["-i", src]
    for k in range(1, n + 1):
        out = f"[x{k}]"
        fc.append(f"{prev}[{k}:a]acrossfade=d=2.5:c1=tri:c2=tri{out}")
        prev = out
    fc.append(f"{prev}atrim=0:{total + 0.3},afade=t=out:st={total - 1.5}:d=1.5,loudnorm=I=-15:TP=-1.5,aresample=48000[o]")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[o]", "-ac", "2", bgm], check=True)

    # ---- index.html
    vids, js = [], []
    snapmeta = {}  # cid -> (output time, punch scale)
    for seg, j, s in SNAPS:
        if seg in order:
            cid = f"{seg}_{j}"
            snapmeta[cid] = (o(seg, j, s), 1.12 if zoom(cid)[0] == 1.0 else 1.2)
    for z, (cid, seg, j, st, du, _) in enumerate(clips, 1):
        vids.append(f'''      <div class="cam" id="cam-{cid}" style="z-index:{z}">
        <video id="v-{cid}" class="clip" src="assets/footage/{cid}.mp4" data-start="{r(st)}" data-duration="{r(du)}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>
      </div>''')
        org = "50% 55%" if seg in CLOSE else "50% 28%"
        a, b = zoom(cid)
        sel = f"#cam-{cid}"
        if cid not in snapmeta:
            js.append(f'      tl.fromTo("{sel}", {{ scale: {a}, transformOrigin: "{org}" }}, {{ scale: {b}, duration: {r(du)}, ease: "power1.inOut" }}, {r(st)});')
        else:
            # push, punch on the key word, then settle: three back-to-back tweens, never overlapping (seek-safe)
            ts, sc = snapmeta[cid]
            m = round(a + (b - a) * (ts - st) / du, 4)
            js.append(f'      tl.fromTo("{sel}", {{ scale: {a}, transformOrigin: "{org}" }}, {{ scale: {m}, duration: {r(ts - st)}, ease: "none" }}, {r(st)});')
            js.append(f'      tl.fromTo("{sel}", {{ scale: {m} }}, {{ scale: {sc}, duration: 0.14, ease: "power3.out", immediateRender: false }}, {r(ts)});')
            js.append(f'      tl.fromTo("{sel}", {{ scale: {sc} }}, {{ scale: {b}, duration: {r(st + du - ts - 0.14)}, ease: "power2.out", immediateRender: false }}, {r(ts + 0.14)});')

    hs, hb, htop, (ps, pj, psrc) = HOOKS[name]
    punch = o(ps, pj, psrc)
    he = HOOK_END[name]
    hook_end = clip_end(he[0], he[1]) if he[2] is None else o(*he)
    flash = [(punch, 0.28)]
    for i, seg in enumerate(order[1:], 1):
        if i % 2 == 0 and not seg.startswith("cta"):
            flash.append((seg_start[seg], 0.22))
    for seg, (j, s) in PROMO.items():
        if seg in order:
            flash.append((o(seg, j, s), 0.28))
    flash_div = []
    for k, (ft, op) in enumerate(flash):
        flash_div.append(f'      <div id="fl{k}" class="flash"></div>')
        js.append(f'      tl.fromTo("#fl{k}", {{ opacity: 0 }}, {{ opacity: {op}, duration: 0.06 }}, {r(max(0, ft - 0.06))});')
        js.append(f'      tl.to("#fl{k}", {{ opacity: 0, duration: 0.35, ease: "power2.in" }}, {r(ft)});')

    # softer set (asked for other, quieter sounds): chime on the hook, a soft pop per cut, a low ping
    sfx = [("sx-spk", "chime", punch - 0.02, 2.0, 0.55)]
    for i, seg in enumerate(order[1:], 1):
        sfx.append((f"sx-w{i}", "pop", seg_start[seg] - 0.02, 0.5, 0.14))
    for k, (seg, j, s) in enumerate(CLICK):
        if seg in order:
            sfx.append((f"sx-k{k}", "click-soft", o(seg, j, s), 0.35, 0.32))
    for k, (seg, j, s) in enumerate(PING):
        if seg in order:
            sfx.append((f"sx-p{k}", "ping", o(seg, j, s), 0.8, 0.18))
    for seg, (j, s) in PROMO.items():
        if seg in order:
            pt = o(seg, j, s)
            sfx += [("sx-ris", "riser", pt - 3.47, 3.47, 0.1), ("sx-spk2", "sparkle", pt, 1.4, 0.26)]
    auds, lanes = [], {}
    for sid, f, st, du, vol in sorted(sfx, key=lambda x: x[2]):
        st = max(0.0, st)
        L = 3
        while any(not (st >= e or st + du <= s) for s, e in lanes.get(L, [])):
            L += 1
        lanes.setdefault(L, []).append((st, st + du))
        auds.append(f'      <audio id="{sid}" class="clip" src="assets/sfx/{f}.mp3" data-start="{r(st)}" data-duration="{r(du)}" data-volume="{vol}" data-fade-out="0.12" data-track-index="{L}"></audio>')
    auds.append(f'      <audio id="bgm" class="clip" src="assets/bgm/track.wav" data-start="0" data-duration="{r(total)}" data-volume="0.2" data-fade-in="0.2" data-fade-out="1.2" data-track-index="9"></audio>')

    index = f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #000; }}
      .cam {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; overflow: hidden; }}
      .cam video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      .flash {{ position: absolute; inset: 0; opacity: 0; pointer-events: none; z-index: 40; mix-blend-mode: screen;
        background: radial-gradient(110% 70% at 50% 35%, rgba(255,246,232,1) 0%, rgba(255,240,225,0.5) 50%, rgba(255,240,225,0) 85%); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{r(total)}" data-width="{W}" data-height="{H}">
{chr(10).join(vids)}
{chr(10).join(flash_div)}
      <div id="overlays" data-composition-id="overlays" data-composition-src="compositions/overlays.html" data-start="0" data-duration="{r(total)}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:50"></div>
{chr(10).join(auds)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
    open(f"{P}/index.html", "w").write(index)

    # ---- overlays: hook block, then one pill at a time
    pills = []
    for seg in order:
        for j, s, html, top, *cx in PILLS.get(seg, []):
            st = o(seg, j, s)
            if st < hook_end - 0.01:
                st = hook_end
            pills.append([st, None, html, top, seg, cx[0] if cx else 440])
    for k, p in enumerate(pills):
        nxt = pills[k + 1][0] if k + 1 < len(pills) else total
        p[1] = min(nxt, seg_end(p[4])) if k + 1 < len(pills) else total
    # a pill ends at its segment end unless the next pill starts right there; close tiny gaps
    for k in range(len(pills) - 1):
        if pills[k + 1][0] - pills[k][1] < 0.6:
            pills[k][1] = pills[k + 1][0]
    pills = [p for p in pills if p[1] > p[0] + 0.3]  # drop a pill the hook pushed onto the next one
    pill_div, pill_js = [], []
    promo_t = {o(seg, j, s) for seg, (j, s) in PROMO.items() if seg in order}
    for i, (s0, e, html, top, seg, cx) in enumerate(pills, 1):
        last = i == len(pills)
        dur = e - s0
        pill_div.append(f'    <div id="o-s{i}" class="ov clip" data-start="{r(s0)}" data-duration="{r(dur)}" data-track-index="2">'
                        f'<div id="sc{i}" class="scrim" style="top:{top - 170}px"></div><div class="sp" style="top:{top}px;left:{cx - 400}px"><span id="s{i}">{html}</span></div></div>')
        pill_js.append(f'    tl.fromTo("#sc{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power1.out" }}, {r(s0)});')
        pill_js.append(f'    tl.fromTo("#s{i}", {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }}, {r(s0 + 0.03)});')
        if not last:
            pill_js.append(f'    tl.to(["#s{i}", "#sc{i}"], {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, {r(e - 0.16)});')
        for pt in promo_t:
            if s0 <= pt < e:
                pill_js.append(f'    tl.to("#s{i}", {{ scale: 1.08, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, {r(pt)});')

    CSS = f"""
    @font-face {{ font-family: "Great Vibes"; src: url("assets/fonts/GreatVibes.woff2") format("woff2"); font-weight: 400; }}
    #root {{ position: absolute; inset: 0; font-family: "Montserrat", sans-serif; }}
    #root .ov {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: visible; }}
    #root .hk {{ position: absolute; left: 40px; top: {htop}px; width: 800px; text-align: center; }}
    #root .hk-s {{ display: block; font-weight: 800; font-size: 42px; letter-spacing: 0.32em; color: #fff; text-shadow: 0 3px 14px rgba(0,0,0,0.65); }}
    #root .hk-b {{ display: block; font-family: "Great Vibes", cursive; font-size: 104px; line-height: 1.1; color: #fff;
      text-shadow: 0 4px 22px rgba(0,0,0,0.6), 0 0 30px rgba(255,236,214,0.45); }}
    #root .sp {{ position: absolute; left: 40px; width: 800px; text-align: center; }}
    #root .sp span {{ display: inline-block; font-weight: 700; font-size: 34px; color: #fff; padding: 11px 26px; border-radius: 40px;
      background: rgba(20,16,14,0.55); border: 1.5px solid rgba(255,236,214,0.55); text-shadow: 0 2px 8px rgba(0,0,0,0.35); }}
    #root .sp b {{ font-weight: 900; color: #ffe7a8; }}
    #root .scrim {{ position: absolute; left: 0; width: 1080px; height: 400px;
      background: radial-gradient(70% 50% at 42% 50%, rgba(10,8,6,0.42) 0%, rgba(10,8,6,0.22) 55%, rgba(10,8,6,0) 100%); }}
"""
    NL = "\n"
    hd = round(hook_end, 3)
    ov = (
        "<template>\n  <style>" + CSS + "  </style>\n\n"
        '  <div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>\n'
        f'    <div id="o-hook" class="ov clip" data-start="0" data-duration="{r(hd)}" data-track-index="0">\n'
        f'      <div id="hsc" class="scrim" style="top:{htop - 110}px"></div>\n'
        f'      <div class="hk"><span id="hk-s" class="hk-s">{hs}</span><span id="hk-b" class="hk-b">{hb}</span></div>\n    </div>\n'
        + NL.join(pill_div) + "\n  </div>\n\n  <script>\n"
        "    const tl = gsap.timeline({ paused: true });\n"
        '    tl.fromTo("#hsc", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0);\n'
        '    tl.fromTo("#hk-s", { opacity: 0, scale: 1.25, filter: "blur(6px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }, 0.08);\n'
        '    tl.fromTo("#hk-b", { opacity: 0, y: 18, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out" }, 0.3);\n'
        f'    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, {r(punch)});\n'
        f'    tl.to(["#hk-s", "#hk-b", "#hsc"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, {r(hd - 0.18)});\n'
        + NL.join(pill_js) + "\n\n"
        '    window.__timelines["overlays"] = tl;\n  </script>\n</template>\n'
    )
    open(f"{P}/compositions/overlays.html", "w").write(ov)
    shutil.copy(GRADE, f"{P}/grade.json")
    subprocess.run(["npx", "-y", "hyperframes@0.10.43", "media-treatment", "--selector", "#root video", "--grading", "grade.json", "--apply"],
                   cwd=P, check=True, stdout=subprocess.DEVNULL)
    json.dump({"total": total, "clips": [list(c[:5]) + [*zoom(c[0]), 1056 if c[1] in CLOSE else 538, *snapmeta.get(c[0], (None, None))] for c in clips], "pills": [p[:4] for p in pills], "hook_end": hd},
              open(f"{P}/timing.json", "w"), indent=1)
    print(f"{name}: {total:.2f}s, {len(clips)} clips, {len(pills)} pills, hook to {hd}")


if __name__ == "__main__":
    for v in sys.argv[1:] or VIDEOS:
        build(v)
