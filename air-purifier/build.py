#!/usr/bin/env python3
"""Air purifier (tall white tower, 360 filter, touch panel, phone app): one TikTok edit over a minute, aesthetic style,
with a voiceover. The footage has no voice, so the VO is a Malay TTS guide track (_vo/<seg>.wav, made by tts_mms.py
from _vo/vo-tts.json); swap in the creator's own recording line by line with the same file names.

Usage: python3 build.py [video ...]      (no args = all)
Needs: _footage/<seg>_<j>.mp4 (cut by cut.py from cuts.json; raw v.mp4), _vo/*.wav and _music/music_air.wav.
No brand or price on screen (the brand is only on the product itself). "beg kuning" is spoken in the CTA, never on screen.
"""
import json, os, shutil, subprocess, sys

M = os.path.dirname(os.path.abspath(__file__))
BEG = os.path.join(os.path.dirname(M), "beg-sling")
MUSIC = os.environ.get("MUSIC", f"{M}/_music/music_air.wav")
CREATED = "2026-12-22T07:00:00.000Z"
CLIP_VOL, BGM_VOL, VO_VOL = 0.3, 0.22, 1.0  # fan/hand sounds low, music bed under the voice
W, H = 1080, 1920
CUTS = json.load(open(f"{M}/cuts.json"))  # seg -> [[file, in, out], ...]

VIDEOS = {
    "air-1-bulu-kucing": ["hook", "reveal", "buka", "filter", "dalam", "pasang", "panel", "sentuh",
                          "tarik", "sisi", "grill", "app1", "app2", "cta"],
}
TOP = 250       # portrait shots: above the product
LAND = 470      # landscape shots (buka..panel): in the blurred band above the picture
LOW = 1560      # phone-app shots: below the screen

# hook: (caps, script, top, punch(seg, piece, src))
HOOKS = {
    "air-1-bulu-kucing": ("ADA KUCING KAT RUMAH?", "bulu & habuk merata", 260, ("hook", 0, 1.0)),
}
HOOK_END = {"air-1-bulu-kucing": ("hook", 0, None)}
# VO line per segment: (offset after the segment starts); a line never starts before the previous one ends + GAP
VO = {"hook": 0.12, "reveal": 0.3, "buka": 0.25, "filter": 0.25, "dalam": 0.3, "pasang": 0.5, "panel": 0.6,
      "sentuh": 0.3, "tarik": 0.3, "sisi": 0.3, "grill": 0.3, "app1": 0.25, "app2": 0.2, "cta": 0.3}
GAP = 0.25
VO_TEMPO = 1.05  # the TTS guide reads a touch slow; set 1.0 for a real recording
PILLS = {
    "reveal": [(0, 3.1, "air purifier untuk <b>ruang tamu</b>", 1650)],
    "buka":   [(0, 10.5, "bawah <b>pusing & buka</b>", LAND)],
    "filter": [(0, 15.2, "filter bulat <b>360°</b>", LAND)],
    "dalam":  [(0, 20.0, "dalam <b>senang lap</b>", LAND)],
    "pasang": [(0, 29.0, "masuk balik · <b>siap</b>", LAND)],
    "panel":  [(0, 36.5, "panel <b>sentuh</b> di atas", LAND)],
    "sentuh": [(0, 43.0, "kipas · <b>auto</b> · <b>mod tidur</b>", TOP), (0, 47.0, "cincin lampu = <b>kualiti udara</b>", TOP)],
    "tarik":  [(0, 52.5, "tinggi · sesuai <b>ruang besar</b>", TOP)],
    "sisi":   [(0, 62.0, "ada <b>tempat pegang</b>", TOP, 64.0)],
    "grill":  [(0, 70.3, "udara masuk <b>keliling bawah</b>", TOP)],
    "app1":   [(0, 75.5, "kawal guna <b>app telefon</b>", LOW)],
    "app2":   [(0, 84.3, "<b>PM2.5</b> · hayat filter · <b>tutup lampu</b>", LOW)],
    "cta":    [(0, 56.2, "nak udara <b>lebih bersih?</b>", 200), (1, 72.1, "<b>tengok harga</b> sekarang", 200)],
}
CLOSE = set(CUTS)  # every shot is a product shot: zoom from the centre
SNAPS = [("hook", 0, 1.0)]
PROMO = {}
CLICK = [("panel", 0, 38.6), ("sentuh", 0, 44.0), ("app1", 0, 76.3)]
PING = []
GRADE = f"{M}/grade.json"
_ALL = sorted(f"{s}_{j}" for s in CUTS for j in range(len(CUTS[s])))
_IN = {f"{s}_{j}" for s, j, _ in SNAPS}


def zoom(cid):
    return (1.0, 1.06) if cid in _IN or _ALL.index(cid) % 2 == 0 else (1.12, 1.06)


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
    fc.append(f"{prev}atrim=0:{total + 0.3},afade=t=out:st={total - 1.5}:d=1.5,loudnorm=I=-16:TP=-1.5,aresample=48000[o]")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[o]", "-ac", "2", bgm], check=True)

    # ---- voiceover: one wav laid out on the timeline
    os.makedirs(f"{P}/assets/vo", exist_ok=True)
    vo_at, prev = [], 0.0
    for seg in order:
        if seg not in VO:
            continue
        f = f"{M}/_vo/{seg}.wav"
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                 capture_output=True, text=True).stdout) / VO_TEMPO
        st = round(max(seg_start[seg] + VO[seg], prev + GAP if prev else 0), 3)
        vo_at.append((seg, st, round(d, 3)))
        prev = st + d
    ins, fc = [], []
    for k, (seg, st, d) in enumerate(vo_at):
        ins += ["-i", f"{M}/_vo/{seg}.wav"]
        fc.append(f"[{k}:a]aresample=48000,pan=mono|c0=c0,atempo={VO_TEMPO},adelay={int(st * 1000)}:all=1[a{k}]")
    fc.append("".join(f"[a{k}]" for k in range(len(vo_at))) + f"amix=inputs={len(vo_at)}:normalize=0,"
              "highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=3,equalizer=f=220:t=q:w=1:g=1.5,"
              "acompressor=threshold=-20dB:ratio=3:attack=5:release=80,"
              f"apad,atrim=0:{total},loudnorm=I=-14:TP=-1.5,aresample=48000[o]")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[o]", "-ac", "2",
                    f"{P}/assets/vo/vo.wav"], check=True)
    for seg, st, d in vo_at:
        print(f"  vo {seg:7s} {st:6.2f} -> {st + d:6.2f}   seg {seg_start[seg]:6.2f} -> {seg_end(seg):6.2f}")

    # ---- index.html
    vids, js = [], []
    snapmeta = {}  # cid -> (output time, punch scale)
    for seg, j, s in SNAPS:
        if seg in order:
            cid = f"{seg}_{j}"
            snapmeta[cid] = (o(seg, j, s), 1.12 if zoom(cid)[0] == 1.0 else 1.2)
    for z, (cid, seg, j, st, du, _) in enumerate(clips, 1):
        vids.append(f'''      <div class="cam" id="cam-{cid}" style="z-index:{z}">
        <video id="v-{cid}" class="clip" src="assets/footage/{cid}.mp4" data-start="{r(st)}" data-duration="{r(du)}" data-track-index="0" data-has-audio="true" data-volume="{CLIP_VOL}" playsinline></video>
      </div>''')
        org = "50% 50%" if seg in CLOSE else "50% 28%"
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
    auds.append(f'      <audio id="vo" class="clip" src="assets/vo/vo.wav" data-start="0" data-duration="{r(total)}" data-volume="{VO_VOL}" data-track-index="8"></audio>')
    auds.append(f'      <audio id="bgm" class="clip" src="assets/bgm/track.wav" data-start="0" data-duration="{r(total)}" data-volume="{BGM_VOL}" data-fade-in="0.2" data-fade-out="1.2" data-track-index="9"></audio>')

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
        for j, s, html, top, *end in PILLS.get(seg, []):
            st = o(seg, j, s)
            if st < hook_end - 0.01:
                st = hook_end
            pills.append([st, o(seg, j, end[0]) if end else None, html, top, seg])
    for k, p in enumerate(pills):
        nxt = pills[k + 1][0] if k + 1 < len(pills) else total
        if p[1] is None:  # optional 5th field = source time the pill leaves (camera moves onto it)
            p[1] = min(nxt, seg_end(p[4])) if k + 1 < len(pills) else total
    # a pill ends at its segment end unless the next pill starts right there; close tiny gaps
    for k in range(len(pills) - 1):
        if pills[k + 1][0] - pills[k][1] < 0.6 and pills[k][1] >= seg_end(pills[k][4]) - 0.01:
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
    json.dump({"total": total, "clips": [list(c[:5]) + [*zoom(c[0]), 960 if c[1] in CLOSE else 538, *snapmeta.get(c[0], (None, None))] for c in clips], "pills": [p[:4] for p in pills], "hook_end": hd, "vo": vo_at},
              open(f"{P}/timing.json", "w"), indent=1)
    print(f"{name}: {total:.2f}s, {len(clips)} clips, {len(pills)} pills, hook to {hd}")


if __name__ == "__main__":
    for v in sys.argv[1:] or VIDEOS:
        build(v)
