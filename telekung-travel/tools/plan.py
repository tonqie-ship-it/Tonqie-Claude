#!/usr/bin/env python3
"""Writes the timeline (CLIPS, BROLL, SNAPS, SFX, FLASH) into tools/build.py and the pills into tools/overlays.py from the cut list below.
Source times match tools/cut.sh. Run: python3 -I tools/plan.py, then build.py and overlays.py."""
import re
def r(x): return round(x, 4)
# id, source in, dur, camera origin
clips=[("c01_hook",3.0,2.9667,"HAND"),("c02_set",1.3,3.9,"FACE"),("c03_ruang",0.3,5.8,"FACE"),("c04_tinggal",0.3,2.9667,"FACE"),
 ("c05_nour",0.6,4.2667,"HAND"),("c06_tapak",5.9,2.6,"HAND"),("c07_ringan",0.7,6.0667,"HAND"),("c08_material",0.366667,7.1,"FACE"),
 ("c09_lycra",11.733333,3.1333,"FACE"),("c10_border",0.6,4.8667,"FACE"),("c11_terbang",0.933333,2.7333,"FACE"),
 ("c12_cari",0.0,4.0,"HAND"),("c13_cta",4.9,5.8,"HAND")]
t=0; st={}; src={}; lines=[]
for cid,si,du,org in clips:
    st[cid]=r(t); src[cid]=si; lines.append(f'    ("{cid}", {r(t)}, {du}, {org}),'); t+=du
TOTAL=r(t)
def o(cid,s): return r(st[cid]+s-src[cid])
broll=[("x1_handbag",r(st["c06_tapak"]-1.6),2.5,'"... daripada Hiqmah" into "korang tengok eh" (covers the cut inside w07)'),
 ("x2_kain",r(st["c09_lycra"]-0.7),2.5,'"awning dia ni" into "tengok kain jenis lycra" (covers the cut inside w05)'),
 ("x3_lipat",r(st["c13_cta"]-1.0),3.6,'timelapse of the fold, ~8.9x: "boleh dapatkan" into "telekung daripada Hiqmah ni" (covers the cut inside w01)')]
B="\n".join(f'    ("{b}", {s}, {d}, FOOD),  # {c}' for b,s,d,c in broll)
e=lambda c:r(st[c]+0.25); end=lambda c:r(st[c]-0.2)
pills=[("s1",e("c02_set"),end("c03_ruang"),"bukan tisu · bukan sejadah · <b>telekung satu set</b>",o("c02_set",2.36)),
 ("s2",e("c03_ruang"),o("c03_ruang",3.8),"telekung biasa · <b>makan ruang</b>",o("c03_ruang",3.16)),
 ("s3",o("c03_ruang",3.95),end("c04_tinggal"),"masuk handbag · <b>tak muat</b>",o("c03_ruang",5.26)),
 ("s4",e("c04_tinggal"),end("c05_nour"),"last-last · <b>selalu tertinggal</b>",o("c04_tinggal",1.90)),
 ("s5",e("c05_nour"),end("c06_tapak"),"telekung travel · <b>Hiqmah</b>",o("c05_nour",4.22)),
 ("s6",e("c06_tapak"),end("c07_ringan"),"besar <b>tapak tangan</b> je",o("c06_tapak",7.26)),
 ("s7",e("c07_ringan"),o("c07_ringan",4.5),"ringan · lebih kurang <b>230 gram</b>",o("c07_ringan",3.08)),
 ("s8",o("c07_ringan",4.65),end("c08_material"),"siap ada <b>hook</b> untuk sangkut",o("c07_ringan",5.30)),
 ("s9",e("c08_material"),o("c08_material",5.5),"material · <b>nylon korea</b>",o("c08_material",3.76)),
 ("s10",o("c08_material",5.72),end("c09_lycra"),"bahagian muka · ada <b>awning</b>",o("c08_material",6.62)),
 ("s11",e("c09_lycra"),end("c10_border"),"kain <b>lycra</b> · sangat selesa",o("c09_lycra",13.0)),
 ("s12",e("c10_border"),o("c10_border",4.18),"hujung · <b>borderless</b> keliling",o("c10_border",1.82)),
 ("s13",o("c10_border",4.38),o("c11_terbang",1.7),"serius <b>memang cantik</b>",o("c10_border",4.66)),
 ("s14",o("c11_terbang",1.85),end("c12_cari"),"dia <b>anti terbang</b>",o("c11_terbang",2.74)),
 ("s15",e("c12_cari"),end("c13_cta"),"tengah cari <b>telekung travel</b>?",o("c12_cari",1.24)),
 ("s16",r(st["c13_cta"]+0.1),None,"buat pilihan <b>warna</b>",o("c13_cta",7.88))]
pills=[(a,r(b),(r(c) if c is not None else None),h,r(u)) for a,b,c,h,u in pills]
for p in pills: print(p, round((p[2] or TOTAL)-p[1],2))
P="\n".join(f'    ("{a}", {b}, {c}, "{h}", {u}),' for a,b,c,h,u in pills)
cuts=[st[c] for c,*_ in clips][1:]
big={st["c02_set"],st["c05_nour"],st["c08_material"],st["c12_cari"]}
sfx=[("sx-chime","chime-soft",0.15,2.5,0.2)]
for i,c in enumerate(cuts): sfx.append((f"sx-cut{i}","swish",r(c-0.1),0.5,0.14 if c in big else 0.1))
for i,(b,s,du,_) in enumerate(broll): sfx.append((f"sx-br{i}","swish",r(s-0.1),0.5,0.09))
for i,p in enumerate(pills): sfx.append((f"sx-p{i}","bloop" if i%2==0 else "tok",r(p[4]-0.02),0.24 if i%2==0 else 0.26,0.14))
sfx.append(("sx-notif","notif-soft",r(TOTAL-1.7),1.6,0.12))
S="\n".join(f'    ("{a}", "{b}", {c}, {e_}, {f}),' for a,b,c,e_,f in sfx)
fl=[(c,0.14 if c in big else 0.08) for c in cuts]
FL=", ".join(f'("fl{i+1}", {t_}, {op})' for i,(t_,op) in enumerate(fl))
snaps=f'[("c01_hook", 2.46, 1.1), ("c06_tapak", {o("c06_tapak",7.26)}, 1.1), ("c07_ringan", {o("c07_ringan",3.08)}, 1.1), ("c11_terbang", {o("c11_terbang",2.74)}, 1.1)]  # "ada apa", "tapak tangan", "230 gram", "anti terbang"'
new=f'''CLIPS = [  # id, out start, dur, origin   (source times in tools/cut.sh and EDL.md)
{chr(10).join(lines)}
]
TOTAL = {TOTAL}
BROLL = [  # cutaways over her voice, each on what she is saying
{B}
]
SNAPS = {snaps}
SFX = [  # id, file, start, dur, vol  -- the soft set (tools/sfx.py), kept low
{S}
]
FLASH = [{FL}]'''
p='tools/build.py'; s=open(p).read()
s=re.sub(r'CLIPS = \[.*?\n\]\nTOTAL.*?\nFLASH = \[.*?\]\n', new+'\n', s, flags=re.S)
open(p,'w').write(s)
p='tools/overlays.py'; s=open(p).read()
s=re.sub(r'TOTAL = [\d.]+', f'TOTAL = {TOTAL}', s)
s=re.sub(r'PILLS = \[.*?\n\]', 'PILLS = [\n'+P+'\n]', s, flags=re.S)
open(p,'w').write(s)
print("TOTAL", TOTAL)
