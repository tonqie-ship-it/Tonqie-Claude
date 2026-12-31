"""White balance + colour for the kitchen b-roll only (the user wants the talking footage exactly as filmed). Usage: python3 -I tools/grade.py -> tools/look_demo.cube
(kitchen demo clips: yellow cast off, marble and steel neutral, a little brighter); tools/look_gap.cube (the first demo clip, daylight from the window)"""
import numpy as np, os
P = os.path.dirname(os.path.realpath(__file__)) + "/"
L = np.array([.2126, .7152, .0722]); sm = lambda x: x * x * (3 - 2 * x)
DEMO = [(0, 0), (0.06, 0.05), (0.2, 0.215), (0.4, 0.45), (0.6, 0.665), (0.8, 0.85), (1, 0.98)]


def hsv(a):
    mx = a.max(-1); c = mx - a.min(-1); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return np.where(mx == r, ((g - b) / (c + 1e-6)) % 6, np.where(mx == g, (b - r) / (c + 1e-6) + 2, (r - g) / (c + 1e-6) + 4)) * 60, c / (mx + 1e-6)


bump = lambda x, l, p, q, u: sm(np.clip(np.minimum((x - l) / (p - l), (u - x) / (u - q)), 0, 1))


def look(rgb, light, gain):  # rgb 0..1 -> rgb 0..1
    rgb = np.interp(rgb, *zip(*light)); y0 = (rgb @ L)[..., None]
    a = rgb * np.array(gain); a *= (y0 + 1e-6) / ((a @ L)[..., None] + 1e-6); a = np.clip(a, 0, 1); y = (a @ L)[..., None]; h, s = hsv(a)
    # marble (dull yellow) calmer; the yellow tube (strong yellow) and skin stay
    k = 1 - 0.38 * bump(h, 22, 34, 62, 85) * sm(np.clip((0.55 - s) / 0.2, 0, 1)) - 0.08 * bump(h, 5, 12, 24, 32)
    return np.clip(y + (a - y) * k[..., None], 0, 1)


if __name__ == "__main__":
    n = 33; g = np.linspace(0, 1, n); B, G, R = np.meshgrid(g, g, g, indexing="ij"); c = np.stack([R, G, B], -1).reshape(-1, 3)
    for f, t in (("look_demo", look(c, DEMO, (0.955, 0.99, 1.085))), ("look_gap", look(c, DEMO, (0.975, 0.995, 1.04)))):
        open(P + f + ".cube", "w").write("LUT_3D_SIZE 33\n" + "\n".join("%.5f %.5f %.5f" % tuple(x) for x in t) + "\n")
