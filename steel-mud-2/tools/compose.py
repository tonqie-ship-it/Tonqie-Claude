#!/usr/bin/env python3
"""Picture: slow pushes, transitions, grade of the how-to clips, detail, on the cut from tools/cut.py. 1080x1920 in and out.
Usage: python3 -I tools/compose.py <cut.mp4> - <out.mp4> [first last]"""
import os, subprocess, sys
import numpy as np
import cv2
cv2.setNumThreads(1)
S, B, OUT = sys.argv[1:4]
SW, SH = 1080, 1920
W, H, OW, OH, TOTAL = 1080, 1920, 1080, 1920, 2469  # W, H: size the transitions are made at
PX = W / 720  # blur sizes below are for 720 px
A, Z = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, TOTAL)
GAP, DEMO = [(1086, 1279)], [(616, 938), (1023, 1086), (1279, 1979)]  # kitchen clips (own grade); all the rest is the user's outdoor footage: colour and light stay as filmed
CLOSE = [(324, 553), (938, 1023), (1979, 2256)]  # hands, tube and boxes close to the lens: push from the middle
SHOTS = [  # first frame, zoom at the start and end (talking shots are anchored near the top: the head stays in place)
    (0, 1.0, 1.04), (217, 1.04, 1.07), (324, 1.0, 1.03), (553, 1.0, 1.04),
    (616, 1.0, 1.04), (748, 1.03, 1.0), (846, 1.0, 1.03), (938, 1.0, 1.05), (1023, 1.0, 1.03), (1086, 1.0, 1.06), (1279, 1.04, 1.0), (1416, 1.0, 1.03), (1478, 1.0, 1.04), (1590, 1.0, 1.03), (1700, 1.0, 1.04), (1800, 1.04, 1.0), (1900, 1.0, 1.03), (1979, 1.0, 1.03), (2118, 1.0, 1.04), (2256, 1.0, 1.02),
]
CUTS = [  # first frame of the new shot, kind, half length
    (217, "zoom_in_s", 5), (324, "zoom_in", 7), (553, "zoom_out", 7),
    (616, "whip_left", 6), (748, "mist", 6), (846, "whip_right", 6), (938, "whip_left", 6), (1023, "zoom_in", 6), (1086, "whip_up", 6), (1279, "mist", 6), (1416, "whip_left", 6), (1478, "mist", 6), (1590, "mist", 6), (1700, "whip_up", 6), (1800, "mist", 6), (1900, "mist", 6), (1979, "whip_right", 6), (2118, "zoom_in_s", 5), (2256, "whip_right", 6),
]


def mirror(i, n):
    i = np.mod(i, 2 * n - 2); return np.where(i >= n, 2 * n - 2 - i, i)


def take(a, pos, ax):
    n = a.shape[ax]; f = np.floor(pos).astype(int); w = (pos - f).astype(np.float32)
    w = w[:, None, None] if ax == 0 else w[None, :, None]
    return np.take(a, mirror(f, n), ax) * (1 - w) + np.take(a, mirror(f + 1, n), ax) * w


def scale(a, s, cy=0.45):
    return take(take(a, (np.arange(H) - H * cy) / s + H * cy, 0), (np.arange(W) - W / 2) / s + W / 2, 1)


def zoom(a, s, blur):
    n = 1 if blur < 0.003 else int(8 + 110 * blur)
    return sum(scale(a, s * (1 + blur * (k / max(n - 1, 1) - 0.5))) for k in range(n)) / n


def box(a, k, ax):
    if k < 1: return a
    n = a.shape[ax]; b = np.take(a, mirror(np.arange(-k - 1, n + k), n), ax).cumsum(ax, dtype=np.float64)
    return ((np.take(b, np.arange(2 * k + 1, 2 * k + 1 + n), ax) - np.take(b, np.arange(n), ax)) / (2 * k + 1)).astype(np.float32)


def soft(a, k):
    for _ in range(2): a = box(box(a, k, 0), k, 1)
    return a


def slide(a, d, blur, ax):
    n = a.shape[ax]; return box(box(take(a, np.arange(n) + d, ax), int(blur / 2), ax), int(blur / 4), ax)


def screen(a, g): return 255 - (255 - a) * (1 - g)


def trans(kind, half, i, get, c):
    side = i >= 0; p = (half - 0.5 - abs(i + 0.5)) / (half - 0.5); e, v = p ** 3, p * p
    a = get(c + i)
    if kind.startswith("whip"):
        ax, sign = {"whip_left": (1, 1), "whip_right": (1, -1), "whip_up": (0, 1)}[kind]
        return slide(a, 0.55 * (W if ax else H * 0.6) * e * sign * (-1 if side else 1), 240 * PX * v, ax)
    if kind.startswith("zoom_in"):
        k = 0.55 if kind.endswith("_s") else 1.0
        return zoom(a, 1 - 0.16 * k * e if side else 1 + 0.42 * k * e, 0.22 * k * v)
    if kind == "zoom_out": return zoom(a, 1 + 0.38 * e if side else 1 - 0.14 * e, 0.2 * v)
    m = np.clip((i + 0.5) / 7 + 0.5, 0, 1); m = m * m * (3 - 2 * m)
    b = get(max(c, c + i)) * m + get(min(c - 1, c + i)) * (1 - m) if 0 < m < 1 else a
    return screen(soft(b.astype(np.float32), int(round(15 * PX * p ** 1.5))), 0.12 * p ** 1.5)


HERE = os.path.dirname(os.path.realpath(__file__))
LOOK = lambda f, on: f"lut3d={HERE}/{f}.cube:interp=tetrahedral:enable='{on}'"


class Clip:  # frames read in order, the last ones kept
    def __init__(self, f, ss, w, h, step, first=0):
        self.w, self.h, self.n, self.buf = w, h, first, {}; on = lambda w: "+".join(f"between(n,{a - first},{b - 1 - first})" for a, b in w); o, q = on(DEMO), on(GAP)
        self.p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{max(0, ss):.4f}", "-i", f, "-an", "-vf", f"select='not(mod(n,{step}))',scale=in_color_matrix=bt709:in_range=tv,format=gbrp10le,{LOOK('look_demo', o)},{LOOK('look_gap', q)}", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)

    def __getitem__(self, j):
        while j >= self.n:
            b = self.p.stdout.read(self.w * self.h * 3); assert len(b) == self.w * self.h * 3, self.n
            self.buf[self.n] = np.frombuffer(b, np.uint8).reshape(self.h, self.w, 3); self.n += 1
            for q in [q for q in self.buf if q < self.n - 17]: del self.buf[q]
        return self.buf[j]


lo = max(0, A - 20); src = Clip(S, lo / 30 - 0.01, SW, SH, 1, lo)


from functools import lru_cache
prod = lambda j: any(a <= j < b for a, b in GAP + DEMO)
close = lambda j: any(a <= j < b for a, b in CLOSE)
@lru_cache(4)
def shot(j):  # graded frame, zoom, anchor
    k = max(i for i, c in enumerate(SHOTS) if c[0] <= j); s, z0, z1 = SHOTS[k]; t = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else TOTAL
    a = src[j]
    return a, z0 + (z1 - z0) * (j - s) / (t - s), 0.5 if prod(j) or close(j) else 0.1


def draw(j, w, h):  # numpy picture, w x h
    a, z, cy = shot(j); h0, w0 = a.shape[:2]; x, y = w0 * 0.5 * (1 - 1 / z), h0 * cy * (1 - 1 / z)
    if w < w0: a = cv2.resize(a, (w0 // 2, h0 // 2), interpolation=cv2.INTER_AREA) if w0 >= 2 * w else a; k = a.shape[1] / w0; x, y, w0, h0 = x * k, y * k, w0 * k, h0 * k
    sx, sy = w0 / z / w, h0 / z / h  # source pixels per output pixel
    return cv2.warpAffine(a, np.array([[sx, 0, x + sx / 2 - 0.5], [0, sy, y + sy / 2 - 0.5]]), (w, h), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)


def crisp(im, prod):  # local contrast (takes the haze off) + fine detail, on brightness only; both limited so edges get no halo
    y = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY).astype(np.float32); h, w = y.shape
    s = cv2.resize(y, (w // 4, h // 4), interpolation=cv2.INTER_AREA); big = cv2.resize(cv2.GaussianBlur(s, (0, 0), 9), (w, h), interpolation=cv2.INTER_LINEAR)
    d1, d2 = y - cv2.GaussianBlur(y, (0, 0), 0.8), y - cv2.GaussianBlur(y, (0, 0), 2)
    c = CL[prod] * (y - big); np.clip(c, -16, 14, c); d = FINE[prod] * d1 + MID[prod] * d2; np.clip(d, -26, 20, d)
    red = cv2.subtract(im[..., 0], im[..., 1]); d *= 1 - 0.65 * np.clip((red.astype(np.float32) - 32) / 24, 0, 1)  # gentle on lips and warm skin
    d *= np.clip(y / 60, 0.35, 1)  # do not lift noise in the dark ceiling
    g = (c + d)[..., None] / np.maximum(y, 24)[..., None]; f = im.astype(np.float32); f += f * g * 0.6 + (c + d)[..., None] * 0.4
    m = f.mean(2, keepdims=True); f = m + (f - m) * SAT[prod]
    return np.clip(f + 0.5, 0, 255).astype(np.uint8)


CL, FINE, MID, SAT = (0, 0.14), (0.35, 0.6), (0.1, 0.28), (1, 1.03)  # outdoors, kitchen
get = lambda j: draw(j, W, H).astype(np.float32)
win = {c + i: (k, h, i, c) for c, k, h in CUTS for i in range(-h + 1, h - 1)}  # the first and last frame of a transition are untouched pictures
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", "30", "-i", "-", "-vf",
    "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-crf", "11", "-g", "30",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
for n in range(A, Z):
    if n in win:
        k, h, i, c = win[n]
        im = cv2.resize(np.clip(trans(k, h, i, get, c) + 0.5, 0, 255).astype(np.uint8), (OW, OH), interpolation=cv2.INTER_CUBIC)
    else: im = draw(n, OW, OH)
    enc.stdin.write(crisp(im, prod(n)).tobytes())
enc.stdin.close(); enc.wait(); src.p.kill(); print(A, Z, "done")
