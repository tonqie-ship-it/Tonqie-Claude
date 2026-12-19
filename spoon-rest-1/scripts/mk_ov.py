#!/usr/bin/env python3
"""Build overlays.html: mk_ov.py <spec.json> <out.html>. spec: total, hook{caps,script,start,end,pulses[]}, title{big,small,start}, pills[[start,html,out|null]], pulses[[id,t]]"""
import json, sys
sp = json.load(open(sys.argv[1]))
style = open('/tmp/claude-0/s/534275981232/scratchpad/v10/style_top.html').read()
star = '<svg viewBox="0 0 30 30"><path d="M15 2 L18 12 L28 15 L18 18 L15 28 L12 18 L2 15 L12 12 Z" fill="#ffe7a8"/></svg>'
T = sp['total']; h = sp['hook']; t = sp['title']
b = f'''  <div id="root" data-composition-id="overlays" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="o-scrim" class="ov clip" data-start="0" data-duration="{T}" data-track-index="3"><div id="scrim" class="scrim"></div><div id="scrim-low" class="scrim" style="top:1180px;height:400px;opacity:0"></div></div>
    <div id="o-hook" class="ov clip" data-start="0.05" data-duration="{round(h['end']-0.05,2)}" data-track-index="0">
      <div class="hk"{' style="top:%spx"' % h['top'] if 'top' in h else ''}><span id="hk-s" class="hk-s">{h['caps']}</span><span id="hk-b" class="hk-b">{h['script']}</span></div>
    </div>
    <div id="o-title" class="ov clip" data-start="{t['start']}" data-duration="{round(T-t['start'],2)}" data-track-index="1">
      <div class="ttl"><span id="tt-b" class="ttl-b">{t['big']}</span><span id="tt-s" class="ttl-s">{t['small']} {star}</span></div>
    </div>
'''
for i, (a, txt, o, *lw) in enumerate(sp['pills'], 1):
    st = round(a - 0.05, 2); en = (o + 0.2) if o else T
    sty = ' style="top:1340px"' if lw else ''
    b += f'    <div id="o-s{i}" class="ov clip" data-start="{st}" data-duration="{round(en-st,2)}" data-track-index="2"><div class="sp"{sty}><span id="s{i}">{txt}</span></div></div>\n'
b += '''  </div>

  <script>
    const tl = gsap.timeline({ paused: true });
    tl.fromTo("#scrim", { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power1.out" }, 0);
    tl.fromTo("#hk-s", { opacity: 0, scale: 1.25, filter: "blur(6px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out" }, 0.08);
    tl.fromTo("#hk-b", { opacity: 0, y: 18, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out" }, 0.3);
'''
for p in h.get('pulses', []):
    b += f'    tl.to("#hk-b", {{ scale: 1.1, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, {p});\n'
b += f'    tl.to(["#hk-s", "#hk-b"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, {round(h["end"]-0.2,2)});\n'
b += f'    tl.fromTo("#tt-b", {{ opacity: 0, y: 14, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }}, {t["start"]+0.02});\n'
b += f'    tl.fromTo("#tt-s", {{ opacity: 0, filter: "blur(6px)" }}, {{ opacity: 1, filter: "blur(0px)", duration: 0.45, ease: "power2.out" }}, {round(t["start"]+0.26,2)});\n'
for i, (a, txt, o, *lw) in enumerate(sp['pills'], 1):
    b += f'    tl.fromTo("#s{i}", {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out" }}, {a});\n'
    if o: b += f'    tl.to("#s{i}", {{ opacity: 0, filter: "blur(5px)", duration: 0.16, ease: "power2.in" }}, {o});\n'
for w0, w1 in sp.get('low', []):
    tg = '["#tt-b", "#tt-s", "#scrim"]' if w0 > t['start'] else '"#scrim"'
    b += f'    tl.to({tg}, {{ opacity: 0, duration: 0.2, ease: "power2.in" }}, {round(w0-0.1,2)});\n'
    b += f'    tl.to("#scrim-low", {{ opacity: 1, duration: 0.25, ease: "power1.out" }}, {round(w0-0.1,2)});\n'
    if w1 < T - 0.3:
        b += f'    tl.to({tg}, {{ opacity: 1, duration: 0.3, ease: "power1.out" }}, {round(w1,2)});\n'
        b += f'    tl.to("#scrim-low", {{ opacity: 0, duration: 0.25, ease: "power1.in" }}, {round(w1,2)});\n'
for pid, pt in sp.get('pulses', []):
    b += f'    tl.to("#{pid}", {{ scale: 1.08, duration: 0.09, ease: "power2.out", yoyo: true, repeat: 1 }}, {pt});\n'
b += '''
    window.__timelines["overlays"] = tl;
  </script>
</template>
'''
open(sys.argv[2], 'w').write(style + b)
