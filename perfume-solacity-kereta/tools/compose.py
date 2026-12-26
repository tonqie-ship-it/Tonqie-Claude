#!/usr/bin/env python3
"""Picture: the user's cut + product b-roll laid over it (the voice keeps running), a slow push on the talking shots, transitions, light grade.
Usage: python3 -I tools/compose.py <main clip> <folder with b1..b5.mp4 and cta.mp4> <out.mp4> [first last]"""
import subprocess, sys
import numpy as np
from PIL import Image
S, B, OUT = sys.argv[1:4]
W, H, OW, OH, TOTAL = 720, 1280, 1080, 1920, 1973  # 1664 frames of the main clip, then the call to action
A, Z = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, TOTAL)
BROLL = [  # first frame, end frame, clip, start in the clip (s), speed (the clips are 60 fps, so 0.5 = clean slow motion), push
    (266, 325, "b1", 3.2, 1.0, 0),       # "mari sini tengok perfume ni"
    (453, 504, "b4", 2.45, 0.5, 0.04),   # "mewah"
    (504, 555, "b3", 2.0, 0.5, 0.04),    # "matang"
    (722, 808, "b1", 11.6, 0.5, 0.04),   # "untuk Solacity Dusk Anchor ni"
    (1215, 1268, "b5", 7.4, 0.5, "up"),   # "jenis EDP": EAU DE PARFUM on the bottle, moved up so the title does not cover it
    (1455, 1523, "b5", 0.15, 1.0, 0),    # "beli yang 100ml"
    (1570, 1620, "b2", 3.95, 1.0, 0),    # "2 botol lagi": the two vials
    (1664, 1973, "cta", 0.65, 1.0, "cta"), # closing clip with its own voice; shot wider, so it is brought in to match the main clip
]
CUTS = [  # first frame of the new shot, kind, half length
    (266, "whip_left", 6), (325, "zoom_out", 6), (453, "zoom_in_s", 5), (504, "whip_up", 6), (555, "mist", 6), (722, "whip_left", 6), (808, "mist", 6),
    (910, "zoom_in_s", 5), (1008, "zoom_out", 6), (1115, "mist", 9), (1215, "zoom_in", 6), (1268, "mist", 6), (1396, "whip_up", 7), (1455, "whip_left", 6),
    (1523, "zoom_out", 6), (1570, "zoom_in", 6), (1620, "mist", 6),
    (1664, "whip_left", 7),
]
SRC_CUTS = [0, 325, 722, 910, 1008, 1115, 1396, 1523, 1664]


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
        return slide(a, 0.55 * (W if ax else H * 0.6) * e * sign * (-1 if side else 1), 240 * v, ax)
    if kind.startswith("zoom_in"):
        k = 0.55 if kind.endswith("_s") else 1.0
        return zoom(a, 1 - 0.16 * k * e if side else 1 + 0.42 * k * e, 0.22 * k * v)
    if kind == "zoom_out": return zoom(a, 1 + 0.38 * e if side else 1 - 0.14 * e, 0.2 * v)
    m = np.clip((i + 0.5) / 7 + 0.5, 0, 1); m = m * m * (3 - 2 * m)
    b = get(max(c, c + i)) * m + get(min(c - 1, c + i)) * (1 - m) if 0 < m < 1 else a
    return screen(soft(b.astype(np.float32), int(round(15 * p ** 1.5))), 0.12 * p ** 1.5)


def curve(gain, pts):
    x = np.arange(256) / 255; y = np.interp(x, *zip(*pts)); return [np.clip(y * 255 * g + 0.5, 0, 255).astype(np.uint8) for g in gain]
MAIN = curve((0.985, 1.0, 1.035), [(0, 0), (0.1, 0.085), (0.3, 0.31), (0.6, 0.63), (0.85, 0.86), (1, 0.985)])   # a touch cooler, clean skin, highlights held
PROD = curve((1.0, 0.985, 1.025), [(0, 0), (0.08, 0.075), (0.25, 0.28), (0.5, 0.56), (0.8, 0.84), (1, 0.99)])    # black bottle lifted so it reads


def lut(a, L): return np.stack([L[c][a[..., c]] for c in range(3)], -1)


def frames(f, ss, n, step, size=(W, H)):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(ss), "-i", f, "-vf", f"select='not(mod(n,{step}))'", "-fps_mode", "vfr", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    a = np.frombuffer(r, np.uint8).reshape(-1, H, W, 3); assert len(a) == n, (f, len(a), n); return a


br = {}
for s, t, f, ss, sp, push in BROLL:
    if t < A - 20 or s > Z + 20: continue
    fr = frames(f"{B}/{f}.mp4", ss, t - s, {0.5: 1, 1.0: 2}[sp])
    for k in range(t - s): br[s + k] = (fr[k], 1.12, H) if push == "up" else (fr[k], 1.14 + 0.05 * k / (t - s), H * 0.85) if push == "cta" else (fr[k], 1 + push * k / (t - s), H * 0.32)
lo = max(0, A - 20)
raw = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{max(0, lo / 30 - 0.01):.4f}", "-i", S, "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)
buf, nread = {}, lo


def src(j):
    global nread
    while j >= nread:
        b = raw.stdout.read(W * H * 3); assert len(b) == W * H * 3, nread
        buf[nread] = np.frombuffer(b, np.uint8).reshape(H, W, 3); nread += 1
    return buf[j]


def shot(j):  # graded frame and its push
    if j in br: a, z, cy = br[j]; return lut(a, MAIN if j >= 1664 else PROD), z, cy
    k = max(i for i, c in enumerate(SRC_CUTS) if c <= j); s, t = SRC_CUTS[k], SRC_CUTS[k + 1]; u = (j - s) / (t - s)
    return lut(src(j), MAIN), 1 + 0.05 * (u if k % 2 == 0 else 1 - u), H * 0.32


def draw(j, w, h):
    a, z, cy = shot(j); im = Image.fromarray(a); cx = W / 2
    return im.transform((w, h), Image.AFFINE, (W / w / z, 0, cx - cx / z, 0, H / h / z, cy - cy / z), Image.BICUBIC)


get = lambda j: np.asarray(draw(j, W, H)).astype(np.float32)
win = {c + i: (k, h, i, c) for c, k, h in CUTS for i in range(-h, h)}
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", "30", "-i", "-", "-vf",
    "scale=out_color_matrix=bt709:out_range=tv,unsharp=5:5:0.45:5:5:0,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-g", "30",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
for n in range(A, Z):
    if n in win:
        k, h, i, c = win[n]
        im = Image.fromarray(np.clip(trans(k, h, i, get, c) + 0.5, 0, 255).astype(np.uint8)).resize((OW, OH), Image.BICUBIC)
    else: im = draw(n, OW, OH)
    enc.stdin.write(im.tobytes())
    for q in [q for q in buf if q < n - 14]: del buf[q]
enc.stdin.close(); enc.wait(); raw.kill(); print(A, Z, "done")
