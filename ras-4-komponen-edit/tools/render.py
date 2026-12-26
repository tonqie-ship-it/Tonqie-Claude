"""render.py <folder klip> <track.json> <keluar.mp4> <skala: 1=1080p, 2=4K> <bingkai mula> <bingkai tamat>   (video sahaja)
render.py ... still <png> <saat>  -> satu bingkai"""
import subprocess, sys, json, math, numpy as np, skia
from edl import *
SRC, TR, OUT, S, A, B = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
W, H = 1080 * S, 1920 * S
FD = "/usr/share/fonts/opentype/inter/"
TF = {k: skia.Typeface.MakeFromFile(FD + f"InterDisplay-{k}.otf") for k in ("ExtraBold", "Bold", "SemiBold", "Medium")}
WHITE = (255, 255, 255)
GRADE = ("hqdn3d=1.2:1:3:3,scale={w}:{h}:flags=lanczos:in_range=full:out_range=full:in_color_matrix=bt709,"
         "unsharp=7:7:0.55:5:5:0,curves=all='0/0 0.25/0.225 0.6/0.625 1/1',"
         "hue=s=1.04,huesaturation=saturation=-0.62:colors=g:strength=1,colortemperature=6100:mix=0.6,format=rgba")
col = lambda c, a=1.0: skia.Color(*c, int(255 * max(0, min(1, a))))
eo = lambda x: 1 - (1 - max(0, min(1, x))) ** 3
def env(t, a, b, i=.35, o=.25): return min(eo((t - a) / i), 1 - max(0, min(1, (t - (b - o)) / o))) if a <= t < b else 0

fr = lambda x: int(x * FPS + .5 + 1e-6)   # saat -> bingkai (0.5 ke atas)
def shot(t):
    for s in SHOTS:
        if fr(s[0]) <= round(t * FPS) < fr(s[1]): return s
    return SHOTS[-1]
def srcframe(s, t):
    return round((s[3] + (t - s[0]) * s[4]) * FPS)

class C:
    def __init__(s, cv): s.c = cv
    def text(s, x, y, txt, size, w="ExtraBold", c=WHITE, a=1, anchor="l", shadow=True, sp=0):
        f = skia.Font(TF[w], size); f.setSubpixel(True); tw = f.measureText(txt) + sp * (len(txt) - 1)
        x -= {"l": 0, "c": tw / 2, "r": tw}[anchor]
        def put(p):
            if not sp: return s.c.drawString(txt, x, y, f, p)
            xx = x
            for ch in txt: s.c.drawString(ch, xx, y, f, p); xx += f.measureText(ch) + sp
        if shadow: put(skia.Paint(AntiAlias=True, Color=col((0, 0, 0), .55 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7)))
        put(skia.Paint(AntiAlias=True, Color=col(c, a))); return tw
    def width(s, txt, size, w="ExtraBold"): return skia.Font(TF[w], size).measureText(txt)
    def rr(s, x, y, w, h, r, c, a): s.c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r, skia.Paint(AntiAlias=True, Color=col(c, a)))
    def num(s, x, y, r, n, a, k=1):
        r *= k
        s.c.drawCircle(x, y, r + 5, skia.Paint(AntiAlias=True, Color=col((0, 0, 0), .35 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8)))
        s.c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(CYAN, a)))
        s.text(x, y + r * .37, n, r * 1.08, c=(8, 28, 38), a=a, anchor="c", shadow=False)
    def scrim(s, y0, y1, a, top):
        cs = [skia.Color(0, 0, 0, int(255 * a)), skia.Color(0, 0, 0, 0)]
        s.c.drawRect(skia.Rect.MakeLTRB(0, y0, 1080, y1), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], cs if top else cs[::-1])))

def label(c, t, a, b, n, title, sub):
    e = env(t, a, b)
    if not e: return
    x, y = 64 - 40 * (1 - e), 1320
    w = 150 + max(c.width(title, 64), c.width(sub, 38, "Medium")) + 44
    c.rr(x, y, w, 158, 34, (9, 20, 27), .74 * e)
    c.num(x + 80, y + 79, 46, n, e)
    c.text(x + 150, y + 74, title, 64, a=e, shadow=False)
    c.text(x + 150, y + 126, sub, 38, "Medium", (206, 224, 232), e, shadow=False)

def chip(c, x, y, w, txt, a, on=1, n=None, size=40, h=84):
    c.rr(x, y, w, h, h * .3, (9, 20, 27), .78 * a)
    if n: c.num(x + 46, y + h / 2, 26, n, a); c.text(x + 86, y + h / 2 + size * .36, txt, size, "Bold", a=a, shadow=False)
    else: c.text(x + w / 2, y + h / 2 + size * .36, txt, size, "Bold", CYAN if on > .5 else (150, 168, 176), a, "c", False)

def tag(c, t, a, b, txt, clr):
    e = env(t, a, b, .3, .2)
    if e:
        w = c.width(txt, 44, "Bold") + 110; c.rr(64, 1206, w, 86, 26, (9, 20, 27), .74 * e)
        c.c.drawCircle(108, 1249, 13, skia.Paint(AntiAlias=True, Color=col(clr, e))); c.text(140, 1265, txt, 44, "Bold", a=e, shadow=False)

def tomap(s, p):   # koordinat klip 720x1280 -> kanvas 1080x1920
    z = s[5]; x0, y0 = (720 - 720 / z) * s[6], (1280 - 1280 / z) * s[7]
    return (p[0] - x0) * z * 1.5, (p[1] - y0) * z * 1.5

def flow(c, t, key):
    clip, sa, sb, a, b, clr, _ = FLOWS[key]
    if not a <= t < b: return
    s = shot(t); k = str(srcframe(s, t)); T = TR["flows"][key]
    if k not in T: return
    P = [np.array(tomap(s, p)) for p in T[k]]; seg = [np.linalg.norm(q - p) for p, q in zip(P, P[1:])]; L = sum(seg)
    sp, sz = 92, 25; e = 1 if key in ("balikB",) else eo((t - a) / .2)
    d = (t * 300) % sp
    while d < L:
        r = d
        for p, q, l in zip(P, P[1:], seg):
            if r <= l: break
            r -= l
        u = (q - p) / max(l, 1e-6); pt = p + u * r; v = np.array([-u[1], u[0]])
        if -60 < pt[0] < 1140 and -60 < pt[1] < 1980:
            al = e * min(1, d / 70 + .15, (L - d) / 70 + .15); pa = skia.Path()
            pa.moveTo(*(pt - u * sz * .55 + v * sz)); pa.lineTo(*(pt + u * sz * .55)); pa.lineTo(*(pt - u * sz * .55 - v * sz))
            for w, cc, aa in ((25, (5, 16, 22), .6), (14, clr, 1)):
                c.c.drawPath(pa, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=col(cc, al * aa), StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
        d += sp

def draw(cv, t):
    c = C(cv); s = shot(t)
    # 1 hook (teks sudah ada pada bingkai pertama = boleh jadi muka depan)
    if t < 4.35:
        e = 1 - max(0, (t - 4.1) / .25); c.scrim(0, 900, .62 * e, True)
        c.text(540, 330, "SIRI PEMBELAJARAN RAS", 36, "Bold", CYAN, e, "c", sp=4)
        c.text(540, 462, "4 KOMPONEN", 128, a=e, anchor="c"); c.text(540, 590, "UTAMA SISTEM RAS", 92, a=e, anchor="c")
        c.text(540, 664, "Recirculating Aquaculture System", 42, "Medium", (222, 234, 240), e, "c")
    for i in range(4):
        e = env(t, 6.3 + i * .32, 11.3)
        if e: c.num(540 + (i - 1.5) * 170, 1370, 58, str(i + 1), e, .6 + .4 * eo((t - 6.3 - i * .32) / .3))
    for k in FLOWS: flow(c, t, k)
    label(c, t, 12.25, 21.3, "1", "TANGKI IKAN", "Tempat ikan dibela")
    label(c, t, 22.2, 32.32, "2", "PENAPIS MEKANIKAL", "Tapis sisa pepejal")
    label(c, t, 33.35, 48.2, "3", "BIOFILTER", "Rumah bakteria baik")
    label(c, t, 49.3, 60.35, "4", "PAM AIR", "Gerakkan air satu pusingan")
    tag(c, t, 24.55, 29.85, "Air dari tangki ke penapis", AMBER)
    tag(c, t, 52.6, 58.0, "Air balik ke tangki", CYAN)
    # 4 nitrifikasi: berperingkat
    e = env(t, 42.3, 48.2)
    if e:
        c.scrim(0, 760, .55 * e, True)
        c.text(540, 300, "NITRIFIKASI", 50, "ExtraBold", WHITE, e, "c", sp=3)
        for i, (n, ti) in enumerate((("Ammonia", 42.6), ("Nitrit", 44.0), ("Nitrat", 45.3))):
            k = eo((t - ti) / .4); x = 70 + i * 325; chip(c, x, 340, 270, n, e * (.45 + .55 * k), k, size=48, h=100)
            if i:
                pa = skia.Path(); pa.moveTo(x - 38, 372); pa.lineTo(x - 18, 390); pa.lineTo(x - 38, 408)
                cv.drawPath(pa, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=9, Color=col(CYAN, e * (.2 + .8 * k)), StrokeCap=skia.Paint.kRound_Cap))
        c.text(855, 488, "kurang toksik", 36, "SemiBold", CYAN, e * eo((t - 45.5) / .4), "c")
        c.text(540, 560, "Berperingkat, bukan serta-merta", 40, "SemiBold", (230, 240, 244), e * eo((t - 46.2) / .4), "c")
    # 6 penutup
    if s[0] == 60.45:
        k = str(srcframe(s, t))
        for (n, ti, _, sa, sb), T in zip(MARKS, TR["marks"]):
            if t >= ti and k in T and sa - .01 <= int(k) / FPS <= sb + .01:
                x, y = tomap(s, T[k][0]); c.num(x, y, 50, n, eo((t - ti) / .25), .7 + .3 * eo((t - ti) / .3))
    if 63.9 < t < 71.35:
        for i, (n, ti, w) in enumerate((("Tangki ikan", 64.0, 350), ("Penapis mekanikal", 65.2, 480), ("Biofilter", 66.5, 350), ("Pam air", 67.7, 480))):
            e = env(t, ti, 71.3)
            if e: chip(c, 64 + (i % 2) * 366, 1290 + (i // 2) * 102 + 16 * (1 - e), w, n, e, n=str(i + 1), size=40, h=86)
    e = env(t, 71.75, 99)
    if e:
        y = 1320; w = c.width("PENAPIS MEKANIKAL", 64) + 88; c.rr(64 - 40 * (1 - e), y, w, 158, 34, (9, 20, 27), .78 * e)
        c.text(108 - 40 * (1 - e), y + 56, "VIDEO SETERUSNYA", 36, "Bold", CYAN, e, shadow=False, sp=3); c.text(108 - 40 * (1 - e), y + 126, "PENAPIS MEKANIKAL", 64, a=e, shadow=False)

def reader(s, f0, n):
    """bingkai tepat untuk satu syot, mula dari bingkai keluaran f0"""
    idx = [max(0, srcframe(s, (f0 + i) / FPS)) for i in range(n)]; lo, hi = min(idx), max(idx); z = s[5]
    crop = f"crop={round(720/z/2)*2}:{round(1280/z/2)*2}:{int((720-720/z)*s[6])}:{int((1280-1280/z)*s[7])}," if z != 1 else ""
    # klip dibaca dari bingkai lo hingga hi; syot undur dibaca berketul supaya memori tidak meletup
    def rd(a, b):
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{SRC}/{s[2]}.mp4", "-vf", f"trim=start_frame={a}:end_frame={b+1},setpts=PTS-STARTPTS," + crop + GRADE.format(w=W, h=H),
                              "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgba", "-"], stdout=subprocess.PIPE, bufsize=W * H * 4)
        last = None
        for i in range(a, b + 1):
            d = p.stdout.read(W * H * 4)
            if len(d) < W * H * 4: break
            last = np.frombuffer(d, np.uint8).reshape(H, W, 4); yield i, last
        p.stdout.close(); p.wait()
    if s[4] > 0:
        g = rd(lo, hi); cur = next(g)
        for k in idx:
            while cur[0] < k:
                nx = next(g, None)
                if nx is None: break
                cur = nx
            yield cur[1]
    else:
        ch = 24
        for j in range(0, n, ch):
            part = idx[j:j + ch]; d = dict(rd(min(part), max(part)))
            for k in part: yield d[k]

def frames(a, b):
    f = a
    while f < b:
        s = shot(f / FPS); n = min(b, fr(s[1])) - f
        for i, im in enumerate(reader(s, f, n)):
            im = im.copy(); sf = skia.Surface(im, colorType=skia.kRGBA_8888_ColorType); cv = sf.getCanvas(); cv.scale(S, S); draw(cv, (f + i) / FPS); sf.flushAndSubmit(); yield im
        f += n

if OUT.endswith(".png"):
    for im in frames(A, A + 1): skia.Image.fromarray(im, skia.kRGBA_8888_ColorType).save(OUT, skia.kPNG)
else:
    q = ["-crf", "20", "-maxrate", "18M", "-bufsize", "36M", "-preset", "faster"] if S == 2 else ["-crf", "20", "-maxrate", "10M", "-bufsize", "20M", "-preset", "veryfast"]
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                            "-c:v", "libx264", *q, "-g", "60", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", OUT], stdin=subprocess.PIPE)
    k = 0
    for im in frames(A, B): enc.stdin.write(im.tobytes()); k += 1
    enc.stdin.close(); assert enc.wait() == 0 and k == B - A, k
