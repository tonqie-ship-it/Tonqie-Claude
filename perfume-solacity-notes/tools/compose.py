#!/usr/bin/env python3
"""Picture: the user's cut + product b-roll laid over it (the voice keeps running), slow pushes, transitions, light grade. 2160x3840 in and out
(blurred transition frames are made at half size). Usage: python3 -I tools/compose.py <main clip> <b-roll folder> <out.mp4> [first last]"""
import subprocess, sys
import numpy as np
import cv2
cv2.setNumThreads(1)
S, B, OUT = sys.argv[1:4]
SW, SH = 2160, 3840
W, H, OW, OH, TOTAL = 1080, 1920, 2160, 3840, 2059  # W, H: size the transitions are made at
PX = W / 720  # blur sizes below are for 720 px
A, Z = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, TOTAL)
BROLL = [  # first frame, end frame, clip, start in the clip (s), speed (the clips are 60 fps, so 0.5 = clean slow motion), zoom at the start and end, anchor height
    (218, 293, "b2336", 0.5, 1.0, 1.0, 1.05, 0.7),      # "terus bau dia sama je sampai habis"
    (609, 667, "b2350", 0.3, 1.0, 1.0, 1.05, 0.6),      # "segar macam citrus"
    (868, 958, "b2336", 8.0, 1.0, 1.0, 1.04, 0.6),      # "bau tengah, yang ini lebih menyerlah"
    (1062, 1145, "b2419", 0.0, 0.5, 1.0, 1.04, 0.5),    # "segar dan sedikit floral"
    (1294, 1343, "b2419", 9.25, 0.5, 1.2, 1.24, 0.0),   # "perfume tu dah berkembang": anchored at the top so SOLACITY stays below the text; follows the bottle to the right
    (1440, 1541, "b2336", 11.6, 0.5, 1.0, 1.05, 0.6),   # "bau kayu ... yang lebih warm"
    (1790, 1876, "b2350", 2.5, 0.5, 1.05, 1.0, 0.6),    # "grab Solacity Dusk Anchor ni"
]
SHOTS = [  # talking shots: first frame, zoom at the start and end (anchored at the top: the head stays below the text)
    (0, 1.0, 1.02), (148, 1.04, 1.02), (293, 1.0, 1.03), (562, 1.02, 1.03), (667, 1.02, 1.03), (736, 1.03, 1.05), (958, 1.04, 1.02),
    (1145, 1.03, 1.05), (1343, 1.04, 1.02), (1541, 1.03, 1.05), (1670, 1.07, 1.09), (1876, 1.0, 1.03),  # 1670 is not a cut in the clip: closer on "yang tak menyengat"
]
CUTS = [  # first frame of the new shot, kind, half length
    (148, "whip_left", 6), (218, "zoom_in", 6), (293, "whip_up", 6), (562, "whip_left", 6), (609, "zoom_in_s", 5), (667, "whip_left", 6), (736, "zoom_out", 6),
    (868, "mist", 6), (958, "whip_left", 6), (1062, "whip_up", 6), (1145, "mist", 7), (1294, "zoom_in", 6), (1343, "zoom_out", 6), (1440, "mist", 6),
    (1541, "whip_left", 7), (1670, "zoom_in_s", 5), (1790, "zoom_in", 6), (1876, "whip_up", 6),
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


def curve(gain, pts):
    x = np.arange(256) / 255; y = np.interp(x, *zip(*pts)); return [np.clip(y * 255 * g + 0.5, 0, 255).astype(np.uint8) for g in gain]
GRADE = {
    "room": curve((0.985, 1.0, 1.03), [(0, 0), (0.08, 0.066), (0.2, 0.195), (0.45, 0.475), (0.65, 0.665), (0.85, 0.835), (1, 0.98)]),  # a touch cooler; bright skin held down so the face keeps its shape
    "prod": curve((1.0, 0.985, 1.025), [(0, 0), (0.08, 0.06), (0.25, 0.26), (0.5, 0.55), (0.8, 0.84), (1, 0.99)]),  # black bottle lifted so it reads
}


def lut(a, L): return cv2.LUT(a, np.stack(L, -1)[None])


class Clip:  # frames read in order, the last ones kept
    def __init__(self, f, ss, w, h, step, first=0):
        self.w, self.h, self.n, self.buf = w, h, first, {}
        self.p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{max(0, ss):.4f}", "-i", f, "-an", "-vf", f"select='not(mod(n,{step}))'", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)

    def __getitem__(self, j):
        while j >= self.n:
            b = self.p.stdout.read(self.w * self.h * 3); assert len(b) == self.w * self.h * 3, self.n
            self.buf[self.n] = np.frombuffer(b, np.uint8).reshape(self.h, self.w, 3); self.n += 1
            for q in [q for q in self.buf if q < self.n - 17]: del self.buf[q]
        return self.buf[j]


lo = max(0, A - 20); src = Clip(S, lo / 30 - 0.01, SW, SH, 1, lo); br = {}


from functools import lru_cache
@lru_cache(4)
def shot(j):  # graded frame, zoom, anchor
    for s, t, f, ss, sp, z0, z1, cy in BROLL:
        if s <= j < t:
            if s not in br: br[s] = Clip(f"{B}/{f}.mov", ss, 1728, 3072, {0.5: 1, 1.0: 2}[sp])
            return lut(br[s][j - s], GRADE["prod"]), z0 + (z1 - z0) * (j - s) / (t - s), cy
    k = max(i for i, c in enumerate(SHOTS) if c[0] <= j); s, z0, z1 = SHOTS[k]; t = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else TOTAL
    return lut(src[j], GRADE["room"]), z0 + (z1 - z0) * (j - s) / (t - s), 0


def draw(j, w, h):  # numpy picture, w x h
    a, z, cy = shot(j); h0, w0 = a.shape[:2]; x, y = w0 * (0.5 + 0.5 * (j - 1294) / 49 if 1294 <= j < 1343 else 0.5) * (1 - 1 / z), h0 * cy * (1 - 1 / z)
    if w < w0: a = cv2.resize(a, (w0 // 2, h0 // 2), interpolation=cv2.INTER_AREA) if w0 >= 2 * w else a; k = a.shape[1] / w0; x, y, w0, h0 = x * k, y * k, w0 * k, h0 * k
    sx, sy = w0 / z / w, h0 / z / h  # source pixels per output pixel
    return cv2.warpAffine(a, np.array([[sx, 0, x + sx / 2 - 0.5], [0, sy, y + sy / 2 - 0.5]]), (w, h), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)


def crisp(im, prod):  # local contrast (takes the haze off) + fine detail, on brightness only; both limited so edges get no halo
    y = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY).astype(np.float32); h, w = y.shape
    s = cv2.resize(y, (w // 8, h // 8), interpolation=cv2.INTER_AREA); big = cv2.resize(cv2.GaussianBlur(s, (0, 0), 9), (w, h), interpolation=cv2.INTER_LINEAR)
    d1, d2 = y - cv2.GaussianBlur(y, (0, 0), 1.6), y - cv2.GaussianBlur(y, (0, 0), 4)
    c = CL * (y - big); np.clip(c, -16, 14, c); d = FINE[prod] * d1 + MID * d2; np.clip(d, -26, 20, d)
    red = cv2.subtract(im[..., 0], im[..., 1]); d *= 1 - 0.65 * np.clip((red.astype(np.float32) - 32) / 24, 0, 1)  # gentle on lips and warm skin
    d *= np.clip(y / 60, 0.35, 1)  # do not lift noise in the dark ceiling
    g = (c + d)[..., None] / np.maximum(y, 24)[..., None]; f = im.astype(np.float32); f += f * g * 0.6 + (c + d)[..., None] * 0.4
    m = f.mean(2, keepdims=True); f = m + (f - m) * SAT
    return np.clip(f + 0.5, 0, 255).astype(np.uint8)


CL, FINE, MID, SAT = 0.22, (1.3, 1.5), 0.45, 1.05
get = lambda j: draw(j, W, H).astype(np.float32)
win = {c + i: (k, h, i, c) for c, k, h in CUTS for i in range(-h + 1, h - 1)}  # the first and last frame of a transition are untouched pictures
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", "30", "-i", "-", "-vf",
    "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-crf", "14", "-g", "30",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
for n in range(A, Z):
    if n in win:
        k, h, i, c = win[n]
        im = cv2.resize(np.clip(trans(k, h, i, get, c) + 0.5, 0, 255).astype(np.uint8), (OW, OH), interpolation=cv2.INTER_CUBIC)
    else: im = draw(n, OW, OH)
    enc.stdin.write(crisp(im, any(b[0] <= n < b[1] for b in BROLL)).tobytes())
    for q in [q for q in br if q < n - 120]: br.pop(q).p.kill()
enc.stdin.close(); enc.wait(); src.p.kill(); print(A, Z, "done")
