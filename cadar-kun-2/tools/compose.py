#!/usr/bin/env python3
"""Picture: the user's cut with a slow push per shot, transitions on the cuts and a light, clean grade.
Usage: python3 -I tools/compose.py <main clip> <out.mp4> [first last]
Works at the size of the clip: a 720x1280 clip gives 1080x1920, a 2160x3840 clip stays 2160x3840 (blurred transition frames are made at half size)."""
import subprocess, sys
import numpy as np
from PIL import Image
S, OUT = sys.argv[1:3]
SW, SH = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0:s=x", S], capture_output=True, text=True, check=True).stdout.strip().strip("x").split("x"))
UHD = SW >= 2160
W, H, OW, OH, TOTAL = (1080, 1920, 2160, 3840, 1713) if UHD else (720, 1280, 1080, 1920, 1713)  # W, H: size the transitions are made at
PX = W / 720  # blur sizes below are for 720 px
A, Z = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, TOTAL)
SHOTS = [  # first frame, zoom at the start, zoom at the end, anchor height, grade
    (0, 1.0, 1.04, 0.5, "room"), (135, 1.06, 1.02, 0.0, "room"), (328, 1.1, 1.14, 0.0, "room"),   # anchored at the top: her head stays below the text
    (526, 1.0, 1.05, 0.2, "room"), (659, 1.04, 1.0, 0.2, "room"), (891, 1.0, 1.05, 0.4, "room"), (973, 1.05, 1.0, 0.4, "room"),
    (1037, 1.0, 1.05, 0.3, "room"), (1131, 1.04, 1.0, 0.3, "room"), (1403, 1.1, 1.14, 0.3, "room"), (1530, 1.0, 1.05, 0.3, "room"),  # 1403 and 1530 are not cuts in the clip: a closer framing on a new sentence
]
CUTS = [  # first frame of the new shot, kind, half length
    (135, "whip_left", 6), (328, "zoom_in_s", 5), (526, "whip_left", 7), (659, "zoom_out", 6), (891, "whip_up", 7), (973, "whip_left", 6),
    (1037, "zoom_in", 6), (1131, "mist", 7), (1403, "zoom_in_s", 5), (1530, "zoom_out", 6),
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
    n = 1 if blur < 0.004 else 10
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
    "room": curve((1.0, 0.982, 1.012), [(0, 0), (0.1, 0.085), (0.3, 0.31), (0.6, 0.635), (0.85, 0.87), (1, 0.985)]),   # less green in the skin and walls, still cool
    "prod": curve((1.02, 0.99, 1.02), [(0, 0), (0.08, 0.07), (0.25, 0.27), (0.5, 0.58), (0.8, 0.87), (1, 0.99)]),      # darker close-ups lifted to match the pink in the other shots
}


def lut(a, L): return np.stack([L[c][a[..., c]] for c in range(3)], -1)


lo = max(0, A - 20)
raw = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{max(0, lo / 30 - 0.01):.4f}", "-i", S, "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)
buf, nread = {}, lo


def src(j):
    global nread
    while j >= nread:
        b = raw.stdout.read(SW * SH * 3); assert len(b) == SW * SH * 3, nread
        buf[nread] = np.frombuffer(b, np.uint8).reshape(SH, SW, 3); nread += 1
    return buf[j]


from functools import lru_cache
@lru_cache(4)
def shot(j):  # graded frame, zoom, anchor
    k = max(i for i, c in enumerate(SHOTS) if c[0] <= j); s, z0, z1, cy, g = SHOTS[k]; t = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else TOTAL
    return lut(src(j), GRADE[g]), z0 + (z1 - z0) * (j - s) / (t - s), SH * cy


def draw(j, w, h):
    a, z, cy = shot(j); im = Image.fromarray(a); cx = SW / 2
    if w < SW: return im.resize((w, h), Image.BOX if SW % w == 0 else Image.LANCZOS, (cx - cx / z, cy - cy / z, cx - cx / z + SW / z, cy - cy / z + SH / z))
    return im.transform((w, h), Image.AFFINE, (SW / w / z, 0, cx - cx / z, 0, SH / h / z, cy - cy / z), Image.BICUBIC)


get = lambda j: np.asarray(draw(j, W, H)).astype(np.float32)
win = {c + i: (k, h, i, c) for c, k, h in CUTS for i in range(-h + 1, h - 1)}  # the first and last frame of a transition are untouched pictures
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", "30", "-i", "-", "-vf",
    "scale=out_color_matrix=bt709:out_range=tv," + ("unsharp=5:5:0.2:5:5:0" if UHD else "unsharp=5:5:0.45:5:5:0") + ",format=yuv420p", "-c:v", "libx264", "-preset", "veryfast" if UHD else "fast", "-crf", "14" if UHD else "16", "-g", "30",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
for n in range(A, Z):
    if n in win:
        k, h, i, c = win[n]
        im = Image.fromarray(np.clip(trans(k, h, i, get, c) + 0.5, 0, 255).astype(np.uint8)).resize((OW, OH), Image.BICUBIC)
    else: im = draw(n, OW, OH)
    enc.stdin.write(im.tobytes())
    for q in [q for q in buf if q < n - 14]: del buf[q]
enc.stdin.close(); enc.wait(); raw.kill(); print(A, Z, "done")
