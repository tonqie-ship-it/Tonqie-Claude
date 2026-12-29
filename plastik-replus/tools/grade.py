"""White balance + colour: grey-blue cabinets to neutral, clean light, cream jacket not yellow, skin warm, the blue/orange pack kept.
Usage: python3 -I tools/grade.py -> tools/look.cube (kitchen, table) and tools/look_out.cube (the outdoor shot, already bright)"""
import numpy as np, os
P = os.path.dirname(os.path.realpath(__file__)) + "/"
L = np.array([.2126, .7152, .0722]); sm = lambda x: x * x * (3 - 2 * x)
KITCHEN = [(0, 0), (0.06, 0.05), (0.2, 0.225), (0.4, 0.47), (0.6, 0.69), (0.8, 0.86), (1, 0.985)]
OUT = [(0, 0), (0.06, 0.05), (0.2, 0.2), (0.4, 0.41), (0.6, 0.6), (0.8, 0.775), (1, 0.955)]


def hsv(a):
    mx = a.max(-1); c = mx - a.min(-1); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return np.where(mx == r, ((g - b) / (c + 1e-6)) % 6, np.where(mx == g, (b - r) / (c + 1e-6) + 2, (r - g) / (c + 1e-6) + 4)) * 60, c / (mx + 1e-6)


def look(rgb, light=KITCHEN, out=False):  # rgb 0..1 -> rgb 0..1
    rgb = np.interp(rgb, *zip(*light)); h, s = hsv(rgb); d = np.where(h > 180, h - 360, h)
    skin = (sm(np.clip((d + 30) / 12, 0, 1)) * sm(np.clip((36 - d) / 14, 0, 1)) * sm(np.clip((s - 0.05) / 0.07, 0, 1)))[..., None]
    if out: return np.clip(rgb, 0, 1)
    pale = sm(np.clip((0.42 - s) / 0.2, 0, 1))[..., None]                                   # cabinets, shirt: white balance; strong colours stay
    a = rgb * (1 + (np.array([1.018, 0.998, 0.972]) - 1) * pale * (1 - skin)); a *= ((rgb @ L)[..., None] + 1e-6) / ((a @ L)[..., None] + 1e-6)
    a = np.clip(a, 0, 1); y = (a @ L)[..., None]; h, s = hsv(a)
    bump = lambda x, l, p, q, u: np.clip(np.minimum((x - l) / (p - l), (u - x) / (u - q)), 0, 1)
    yel = sm(bump(h, 14, 34, 62, 90)) * sm(np.clip((0.44 - s) / 0.14, 0, 1)); blu = sm(bump(h, 195, 212, 275, 300)) * sm(np.clip((0.36 - s) / 0.14, 0, 1))
    hij = sm(bump(h, 24, 34, 50, 62)) * sm(np.clip((s - 0.4) / 0.15, 0, 1))                 # mustard hijab: a little calmer
    k = 1 + 0.05 * skin[..., 0] - 0.5 * yel * (1 - skin[..., 0]) - 0.55 * blu - 0.06 * hij
    return np.clip(y + (a - y) * k[..., None], 0, 1)


if __name__ == "__main__":
    n = 33; g = np.linspace(0, 1, n); B, G, R = np.meshgrid(g, g, g, indexing="ij"); c = np.stack([R, G, B], -1).reshape(-1, 3)
    for f, t in (("look", look(c)), ("look_out", look(c, OUT, True))):
        open(P + f + ".cube", "w").write("LUT_3D_SIZE 33\n" + "\n".join("%.5f %.5f %.5f" % tuple(x) for x in t) + "\n")
