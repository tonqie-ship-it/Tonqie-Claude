#!/usr/bin/env python3
"""Spice rack (rak rempah 3 tingkat): two TikTok edits in the aesthetic style ("style telekung") from one shoot.
Writes one HyperFrames project per video (rak-dapur/<video>/), then re-applies the colour grade.

Usage: python3 build.py [video ...]      (no args = both)
Needs: _footage/<seg>_<j>.mp4 (cut by cut.py from cuts.json) and _music/music_rak.wav.
One text block at a time (hook, then one pill). Talking-head shots: text low, over the dress.
Rack close-ups: the rack fills the frame, so the pill sits high, over the blinds / top tier, clear of the feature shown.
The brand name is only spoken (not verified on the product), never on screen; "beg kuning" likewise.
"""
import json, os, shutil, subprocess, sys

M = os.path.dirname(os.path.abspath(__file__))
BEG = os.path.join(os.path.dirname(M), "beg-sling")
MUSIC = f"{M}/_music/music_rak.wav"
CREATED = "2026-12-21T09:00:00.000Z"
W, H = 1080, 1920
CUTS = json.load(open(f"{M}/cuts.json"))  # seg -> [[file, in, out], ...]

VIDEOS = {
    "rak-1-hilang-mood":      ["hookA", "tempat", "jumpa", "compact", "tingkat", "capai", "penyangkut", "sudu", "ctaA"],
    "rak-2-rempah-bersepah":  ["hookB", "jumpa", "besi", "compact", "tingkat2", "papan", "sudu2", "sangkut", "capai", "ctaB"],
}
TOPC, LOW, CTA = 240, 1400, 1440

# hook: (caps, script, top, punch(seg, piece, src))
HOOKS = {
    "rak-1-hilang-mood":     ("DAPUR BERSEPAH?", "hilang mood nak masak", 1380, ("hookA", 0, 10.78)),
    "rak-2-rempah-bersepah": ("REMPAH BERSEPAH?", "lambat nak masak", 1380, ("hookB", 0, 10.36)),
}
HOOK_END = {"rak-1-hilang-mood": ("hookA", 0, None), "rak-2-rempah-bersepah": ("hookB", 0, None)}
PILLS = {
    "hookA":      [(1, 12.48, "rempah <b>bersepah</b> atas meja", 1540)],
    "tempat":     [(0, 5.10, "dapur kena ada <b>tempat khas</b>", TOPC)],
    "jumpa":      [(0, 15.55, "<b>spice rack</b> untuk dapur", TOPC)],
    "compact":    [(0, 17.83, "saiz <b>compact</b>", TOPC)],
    "tingkat":    [(0, 21.38, "pilihan <b>2 atau 3 tingkat</b>", TOPC)],
    "capai":      [(0, 26.33, "tersusun · <b>senang capai</b>", TOPC)],
    "penyangkut": [(0, 0.36, "siap ada <b>penyangkut</b> · kain / tisu", TOPC)],
    "sudu":       [(0, 14.58, "bekas <b>sudu, garpu & pisau</b>", TOPC)],
    "ctaA":       [(0, 2.08, "tak perlu <b>bajet besar</b>", CTA), (0, 5.76, "dapur <b>kemas & teratur</b>", CTA),
                   (1, 9.88, "<b>payday sale</b> · tengok harga", CTA)],
    "besi":       [(0, 3.10, "<b>besi kukuh</b> · semua besi", TOPC)],
    "tingkat2":   [(0, 6.72, "pilihan <b>2 atau 3 tingkat</b>", TOPC)],
    "papan":      [(0, 12.40, "slot <b>papan pemotong</b>", TOPC)],
    "sudu2":      [(0, 17.58, "bekas <b>sudu & garpu</b>", TOPC)],
    "sangkut":    [(0, 21.30, "<b>penyangkut</b> kain pengelap", TOPC)],
    "ctaB":       [(0, 2.32, "dapur <b>tersusun & kemas</b>", CTA), (1, 6.62, "tak perlu <b>selongkar</b> cari barang", CTA),
                   (2, 11.52, "tengah promo · <b>tengok harga</b>", CTA)],
}
CLOSE = {"tempat", "jumpa", "compact", "tingkat", "capai", "penyangkut", "sudu", "besi", "tingkat2", "papan", "sudu2", "sangkut"}
SNAPS = [("hookA", 0, 10.78), ("hookB", 0, 10.36), ("capai", 0, 29.62), ("ctaA", 1, 10.88), ("ctaB", 2, 12.30)]
PROMO = {"ctaA": (1, 10.88), "ctaB": (2, 12.30)}  # sparkle + flash + pill pulse
CLICK = [("penyangkut", 0, 1.88), ("sudu", 0, 15.84), ("papan", 0, 15.70), ("sudu2", 0, 19.14), ("sangkut", 0, 21.82)]
PING = [("ctaB", 2, 17.54)]  # "beg kuning" (spoken only, never on screen)
GRADE = f"{M}/grade.json"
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
    for fn in ("hyperframes.json", "CLAUDE.md", "AGENTS.md"):
        shutil.copy(f"{BEG}/{fn}", f"{P}/{fn}")
    pkg = json.load(open(f"{BEG}/package.json"))
    pkg["name"] = name
    json.dump(pkg, open(f"{P}/package.json", "w"), indent=2)
    json.dump({"id": name, "name": name, "createdAt": CREATED}, open(f"{P}/meta.json", "w"), indent=2)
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

    sfx = [("sx-spk", "sparkle", punch - 0.02, 1.6, 0.3)]
    for i, seg in enumerate(order[1:], 1):
        sfx.append((f"sx-w{i}", "whoosh-short", seg_start[seg] - 0.04, 0.55, 0.14))
    for k, (seg, j, s) in enumerate(CLICK):
        if seg in order:
            sfx.append((f"sx-k{k}", "click-soft", o(seg, j, s), 0.35, 0.32))
    for k, (seg, j, s) in enumerate(PING):
        if seg in order:
            sfx.append((f"sx-p{k}", "ping", o(seg, j, s), 0.8, 0.28))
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
        for j, s, html, top in PILLS.get(seg, []):
            st = o(seg, j, s)
            if st < hook_end - 0.01:
                st = hook_end
            pills.append([st, None, html, top, seg])
    for k, p in enumerate(pills):
        nxt = pills[k + 1][0] if k + 1 < len(pills) else total
        p[1] = min(nxt, seg_end(p[4])) if k + 1 < len(pills) else total
    # a pill ends at its segment end unless the next pill starts right there; close tiny gaps
    for k in range(len(pills) - 1):
        if pills[k + 1][0] - pills[k][1] < 0.6:
            pills[k][1] = pills[k + 1][0]
    pill_div, pill_js = [], []
    promo_t = {o(seg, j, s) for seg, (j, s) in PROMO.items() if seg in order}
    for i, (s0, e, html, top, seg) in enumerate(pills, 1):
        last = i == len(pills)
        dur = e - s0
        pill_div.append(f'    <div id="o-s{i}" class="ov clip" data-start="{r(s0)}" data-duration="{r(dur)}" data-track-index="2">'
                        f'<div id="sc{i}" class="scrim" style="top:{top - 170}px"></div><div class="sp" style="top:{top}px"><span id="s{i}">{html}</span></div></div>')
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
