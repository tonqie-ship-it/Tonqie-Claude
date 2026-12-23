#!/usr/bin/env python3
"""Rust remover: silent product demo (one pre-cut clip, 1223 (3).mp4) edited in the Masaki aesthetic style.
No voice: the story is carried by the hook, the pills, music and the clip's own sound (spray, wipe).
Writes rust/<video>/ as a HyperFrames project, then re-applies the colour grade.

Usage: python3 build.py [video ...]   (no argument: all videos)
VO: the creator's ElevenLabs read of SKRIP-VO.md (_vo/elevenlabs-full.mp3), split at its pauses into
_vo/<line>.wav by VO_LINES below, each placed at its scene.
Needs: _footage/<seg>_<j>.mp4 (cut.py from cuts.json), _vo/elevenlabs-full.mp3 and _music/music_rust.wav.
The bottle, the rusty chrome and the shine fill most frames; text sits on the yellow wheel, the floor
or the sofa beside the bottle, never on the bottle or on the part being cleaned.
"""
import json, os, shutil, subprocess, sys

M = os.path.dirname(os.path.abspath(__file__))
BEG = os.path.join(os.path.dirname(M), "beg-sling")
MUSIC = os.path.join(M, "_music", "music_rust.wav")
CLIP_VOL, BGM_VOL, VO_VOL = 0.4, 0.28, 1.0
# VO lines per video: (name, source file in _vo/, in, out, scene, offset after the scene starts).
# A line never starts before the previous one ends + GAP. Split points are the quietest 30 ms between words.
EL1 = "elevenlabs-full.mp3"
VO_LINES = {
    "rust-1-karat-degil": [
        ("v1_hook", EL1, 0.0, 3.465, "hook", 0.1), ("v2_produk", EL1, 3.465, 8.365, "produk", 0.05),
        ("v3_pasang", EL1, 8.365, 13.985, "pasang", 0.1), ("v4_spray", EL1, 13.985, 17.305, "spray_a", 0.1),
        ("v5_lap", EL1, 17.305, 19.145, "lap_a", 0.1), ("v6_kilat", EL1, 19.145, 22.355, "after_a", -0.9),
        ("v7_ekzos", EL1, 22.355, 24.115, "ekzos", 0.1), ("v8_sprayb", EL1, 24.115, 25.935, "spray_b", 0.2),
        ("v9_lapb", EL1, 25.935, 28.755, "lap_b", 0.6), ("v10_cta", EL1, 28.755, 32.37, "hero", 0.3)],
    # V2: temporary Malay TTS guide (one file per line, tts_mms.py) until the ElevenLabs read of SKRIP-VO-V2.md arrives
    "rust-2-sebelum-selepas": [(n, f"v2_tts/{n}.wav", 0.0, None, seg, off) for n, seg, off in [
        ("l1_hook", "v2_hook", 0.1), ("l2_before", "v2_before", 0.1), ("l3_flat", "v2_flat", 0.1),
        ("l4_label", "v2_label", 0.1), ("l5_buka", "v2_buka", 0.2), ("l6_glove", "v2_glove", 0.1),
        ("l7_spray", "v2_spray", 0.1), ("l8_lap", "v2_lap", 0.1), ("l9_kilat", "v2_kilat", 0.2),
        ("l10_cta", "v2_cta", -0.5)]],
}
GAP = 0.15
W, H = 1080, 1920
CUTS = json.load(open(f"{M}/cuts.json"))  # seg -> [[file, in, out], ...]
VIDEOS = {"rust-1-karat-degil": ["hook", "produk", "pasang", "glove", "spray_a", "tunggu", "lap_a", "after_a",
                                 "ekzos", "spray_b", "lap_b", "after_b", "hero"],
          # V2: result first (shiny exhaust), then the rust before, the bottle, the swingarm demo, CTA
          "rust-2-sebelum-selepas": ["v2_hook", "v2_before", "v2_flat", "v2_label", "v2_buka", "v2_glove", "v2_spray",
                                     "v2_tunggu", "v2_lap", "v2_kilat", "v2_cta"]}

WHEEL = 1150
HOOKS = {"rust-1-karat-degil": ("KARAT DEGIL?", "spray, lap, siap!", 1080, ("hook", 0, 50.6)),
         "rust-2-sebelum-selepas": ("TADI BERKARAT", "sekarang berkilat!", 1250, ("v2_hook", 0, 113.0))}
HOOK_END = {"rust-1-karat-degil": ("hook", 0, None), "rust-2-sebelum-selepas": ("v2_hook", 0, None)}
# pills: (piece, src time, html, top[, centre x]). A pill holds until the next one (or the end of its segment).
PILLS = {
    "produk":  [(0, 4.0, "<b>rust remover</b>", 470, 180)],
    "glove":   [(0, 32.0, "pakai <b>sarung tangan</b>", 250, 230)],
    "spray_a": [(0, 38.8, "<b>spray</b> kat bahagian berkarat", WHEEL, 720)],
    "tunggu":  [(0, 44.4, "biar <b>sekejap</b>", WHEEL)],
    "lap_a":   [(0, 57.0, "lap dengan <b>kain</b>", WHEEL)],
    "after_a": [(0, 72.0, "<b>berkilat</b> semula!", WHEEL)],
    "ekzos":   [(0, 84.5, "ekzos berkarat pun <b>boleh</b>", 1250)],
    "after_b": [(0, 112.5, "kilat <b>macam baru</b>", WHEEL)],
    "hero":    [(0, 116.0, "<b>tengok harga</b> sekarang", 250, 360)],
    # V2
    "v2_before": [(0, 84.3, "<b>sebelum</b> · karat penuh", 1250)],
    "v2_flat":   [(0, 0.2, "<b>rust remover</b>", 560, 280)],
    "v2_label":  [(0, 12.4, "<b>tanpa rosak</b> permukaan", 250, 830)],
    "v2_buka":   [(1, 28.4, "pasang <b>picu</b>", 600, 170)],
    "v2_glove":  [(0, 33.4, "pakai <b>sarung tangan</b>", 250, 230), (0, 35.8, "elak <b>kaca & cat</b>", 250, 230)],
    "v2_spray":  [(0, 38.8, "<b>spray</b> terus kat karat", WHEEL, 720)],
    "v2_tunggu": [(0, 44.4, "biar <b>sekejap</b>", WHEEL)],
    "v2_lap":    [(0, 59.0, "lap guna <b>kain lembut</b>", WHEEL)],
    "v2_kilat":  [(0, 70.0, "<b>selepas</b> · berkilat!", WHEEL)],
    "v2_cta":    [(0, 116.0, "<b>tengok harga</b> sekarang", 250, 360)],
}
CLOSE = {seg for v in VIDEOS.values() for seg in v}
SNAPS = [("hook", 0, 50.6), ("after_a", 0, 73.0), ("after_b", 0, 113.3), ("v2_hook", 0, 113.0), ("v2_kilat", 0, 72.0)]
PROMO = {}
CLICK = []
PING = []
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

    # ---- voiceover: cut each line from the ElevenLabs read, lay them out on one wav
    os.makedirs(f"{M}/_vo", exist_ok=True)
    os.makedirs(f"{P}/assets/vo", exist_ok=True)
    vo_at, prev = [], 0.0
    for nm, src, a, b, seg, off in VO_LINES[name]:
        f = f"{M}/_vo/{nm}.wav"
        if b is None:
            b = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                      f"{M}/_vo/{src}"], capture_output=True, text=True).stdout)
        d = round(b - a, 3)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-i", f"{M}/_vo/{src}", "-t", str(d),
                        "-af", f"afade=t=in:d=0.01,afade=t=out:st={d - 0.02}:d=0.02", "-ar", "48000", "-ac", "1", f], check=True)
        st = round(max(seg_start[seg] + off, prev + GAP if prev else 0), 3)
        vo_at.append((nm, st, d))
        prev = st + d
    ins, fc = [], []
    for k, (nm, st, d) in enumerate(vo_at):
        ins += ["-i", f"{M}/_vo/{nm}.wav"]
        fc.append(f"[{k}:a]aresample=48000,adelay={int(st * 1000)}:all=1[a{k}]")
    fc.append("".join(f"[a{k}]" for k in range(len(vo_at))) + f"amix=inputs={len(vo_at)}:normalize=0,"
              "highpass=f=75,acompressor=threshold=-22dB:ratio=2.5:attack=5:release=90,"
              f"apad,atrim=0:{total},loudnorm=I=-14:TP=-1.5,aresample=48000[o]")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[o]", "-ac", "2",
                    f"{P}/assets/vo/vo.wav"], check=True)
    for nm, st, d in vo_at:
        print(f"  vo {nm:10s} {st:6.2f} -> {st + d:6.2f}")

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
