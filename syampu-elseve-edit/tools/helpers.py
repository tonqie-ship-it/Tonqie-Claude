# ---------------------------------------------------------------- scene helper
BASE_CSS = f'''
    #root {{ position: absolute; inset: 0; pointer-events: none; font-family: {FONT}; }}
    .ab {{ position: absolute; }}
    .lbl {{ position: absolute; background: #fff; color: #0b0b0b; font-weight: 800; font-size: 34px; letter-spacing: .03em;
            padding: 6px 16px 5px; line-height: 1.15; white-space: nowrap; box-shadow: 0 6px 22px rgba(0,0,0,.35); }}
    .big {{ color: #fff; font-weight: 900; letter-spacing: -.01em; line-height: .98; text-transform: uppercase;
            text-shadow: 0 4px 26px rgba(0,0,0,.55), 0 1px 3px rgba(0,0,0,.6); }}
    .blu {{ color: #F6C3A0; -webkit-text-stroke: 2px #4A1418; paint-order: stroke fill;
            text-shadow: 0 3px 10px rgba(0,0,0,.85), 0 0 20px rgba(232,160,120,.55), 0 0 42px rgba(160,70,50,.4); }}
    .neon {{ filter: drop-shadow(0 0 6px {NEON}) drop-shadow(0 0 14px #A8503A); }}
    .ctr {{ position: absolute; left: 120px; width: 768px; text-align: center; }}
    .wipe {{ display: inline-block; }}
'''
TYPE_JS = '''
    const typeIn = (sel, t, dur) => {
      const el = document.querySelector(sel); const txt = el.dataset.txt; const o = { n: 0 };
      tl.fromTo(o, { n: 0 }, { n: txt.length, duration: dur, ease: "none", immediateRender: false,
        onUpdate: () => { el.textContent = txt.slice(0, Math.round(o.n)) || "\\u00a0"; } }, t);
    };
    const label = (sel, t, out) => {
      tl.fromTo(sel, { opacity: 0, scaleX: 0.2 }, { opacity: 1, scaleX: 1, duration: 0.14, ease: "power3.out", transformOrigin: "0% 50%" }, t);
      typeIn(sel, t + 0.06, Math.min(0.45, 0.035 * document.querySelector(sel).dataset.txt.length));
      if (out !== undefined) tl.to(sel, { opacity: 0, filter: "blur(6px)", duration: 0.16, ease: "power2.in" }, out - 0.16);
    };
    const wipeIn = (sel, t, dur) => tl.fromTo(sel, { clipPath: "inset(-20% 100% -20% 0%)" },
      { clipPath: "inset(-20% -15% -20% -15%)", duration: dur || 0.4, ease: "power3.out" }, t);
    const draw = (sel, t, dur) => tl.fromTo(sel, { attr: { "stroke-dashoffset": 1.1 } },
      { attr: { "stroke-dashoffset": 0 }, duration: dur || 0.5, ease: "power2.inOut" }, t);
    const blurOut = (sel, t) => tl.to(sel, { opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }, t - 0.18);
'''
def scene_file(sid, css, body, js, dur):
    return f'''<template>
  <style>{BASE_CSS}{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});{TYPE_JS}
{js}
    tl.set({{}}, {{}}, {dur});
    window.__timelines["{sid}"] = tl;
  </script>
</template>
'''

def rel(sid, t):
    st = next(s[1] for s in SCENES if s[0] == sid)
    return q(t - st)

def lbl(id_, txt, x, y, extra=""):
    return f'    <div id="{id_}" class="lbl" data-txt="{txt}" style="left:{x}px;top:{y}px;{extra}">&nbsp;</div>'

def neon_path(id_, d, w=8):
    return (f'<path id="{id_}" d="{d}" fill="none" stroke="{NEON}" stroke-width="{w}" stroke-linecap="round" '
            f'pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>')

SVG_OPEN = f'<svg class="ab neon" style="left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}" data-layout-ignore>'
STAR = f'<svg viewBox="0 0 100 100"><path d="M50 2 L61 39 L98 50 L61 61 L50 98 L39 61 L2 50 L39 39Z" fill="{NEON}"/></svg>'
CHECK = f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="none" stroke="{NEON}" stroke-width="8"/><path d="M28 52 L44 67 L73 35" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BAG = '<svg viewBox="0 0 100 100" style="width:34px;height:34px;vertical-align:-5px;margin-right:8px"><path d="M18 34 H82 L76 92 H24Z" fill="#FFD400" stroke="#0b0b0b" stroke-width="7" stroke-linejoin="round"/><path d="M34 40 V28 a16 16 0 0 1 32 0 V40" fill="none" stroke="#0b0b0b" stroke-width="7" stroke-linecap="round"/></svg>'

def badge(id_, l1, l2, cx, cy, r=130):
    return f'''    <div id="{id_}" class="ab" style="left:{cx - r}px;top:{cy - r}px;width:{2*r}px;height:{2*r}px">
      <svg id="{id_}-ring" class="ab neon" style="left:0;top:0" width="{2*r}" height="{2*r}" viewBox="0 0 200 200">
        <circle cx="100" cy="100" r="92" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="10 9"/>
        <circle cx="100" cy="100" r="78" fill="rgba(10,14,24,.55)" stroke="{NEON}" stroke-width="4"/></svg>
      <div class="ab big" style="left:0;top:0;width:{2*r}px;height:{2*r}px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:{int(r*0.3)}px;line-height:1.02">
        <span>{l1}</span><span class="blu">{l2}</span></div>
    </div>'''

def badge_js(id_, t, out=None):
    s = (f'    tl.fromTo("#{id_}", {{ scale: 0, rotation: -40, opacity: 0 }}, {{ scale: 1, rotation: 0, opacity: 1, duration: 0.45, ease: "back.out(1.7)" }}, {t});\n'
         f'    tl.fromTo("#{id_}-ring", {{ rotation: 0 }}, {{ rotation: 120, duration: 2.4, ease: "none" }}, {t});')
    if out is not None:
        s += f'\n    blurOut("#{id_}", {out});'
    return s

