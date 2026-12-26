#!/usr/bin/env python3
"""Adds transitions at the user's own cuts. Nothing else changes: same length, same cuts, same colour, same voice.
There is no spare footage at the cuts, so each transition moves/blurs the last frames of one shot and the first frames of the next, around the cut.
Usage: python3 -I tools/transitions.py <source clip> <project> <out.mp4>"""
import subprocess, sys
import numpy as np
S, P, OUT = sys.argv[1:4]
W, H, FPS, SR = 720, 1280, 30, 48000
CUTS = [  # first frame of the new shot, kind, half length in frames, swish volume, why
    (178, "zoom_in", 7, 0.13),    # 5.93  "saya cakap wangi gila"
    (442, "whip_left", 7, 0.15),  # 14.73 talking -> product shot
    (759, "whip_right", 7, 0.15), # 25.30 product shot -> talking
    (976, "zoom_out", 7, 0.12),   # 32.53 bottle close-up -> "karakter dia"
    (1208, "mist", 9, 0.07),      # 40.27 -> top notes: soft bloom, like a spray
    (1369, "mist", 8, 0.0),       # 45.63 "mula-mula" -> "lama-lama": gentle, she is mid explanation
    (1509, "zoom_in", 7, 0.13),   # 50.30 -> bottle close-up, "yang ini jenis EDP"
    (1731, "whip_up", 7, 0.13),   # 57.70 "lagi satu"
    (1905, "zoom_in_s", 5, 0.08), # 63.50 -> the two free 3 ml
    (1987, "sweep", 8, 0.12),     # 66.23 -> call to action
]


def mirror(i, n):
    i = np.mod(i, 2 * n - 2)
    return np.where(i >= n, 2 * n - 2 - i, i)


def take(a, pos, ax):  # linear sampling along one axis, edges mirrored
    n = a.shape[ax]; f = np.floor(pos).astype(int); w = (pos - f).astype(np.float32)
    w = w[:, None, None] if ax == 0 else w[None, :, None]
    return np.take(a, mirror(f, n), ax) * (1 - w) + np.take(a, mirror(f + 1, n), ax) * w


def scale(a, s, cy=0.45):
    ys, xs = (np.arange(H) - H * cy) / s + H * cy, (np.arange(W) - W / 2) / s + W / 2
    return take(take(a, ys, 0), xs, 1)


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


def screen(a, g):
    return 255 - (255 - a) * (1 - g)


def render(kind, half, i, get, c):
    """i = frame index relative to the cut (-half .. half-1)"""
    side = i >= 0
    p = (half - 0.5 - abs(i + 0.5)) / (half - 0.5)   # 0 at the edges of the transition, 1 at the cut
    e = p * p * p                                       # position: slow, then fast into the cut and the reverse after it
    v = p * p
    a = get(c + i)
    if kind.startswith("whip"):
        ax, sign = {"whip_left": (1, 1), "whip_right": (1, -1), "whip_up": (0, 1)}[kind]
        d = 0.55 * (W if ax else H * 0.6) * e * sign * (-1 if side else 1)
        return slide(a, d, 240 * v, ax)
    if kind.startswith("zoom_in"):
        k = 0.55 if kind.endswith("_s") else 1.0
        return zoom(a, 1 - 0.16 * k * e if side else 1 + 0.42 * k * e, 0.22 * k * v)
    if kind == "zoom_out":
        return zoom(a, 1 + 0.38 * e if side else 1 - 0.14 * e, 0.2 * v)
    if kind == "mist":                                  # both shots blur, melt into each other and bloom a little
        m = np.clip((i + 0.5) / 7 + 0.5, 0, 1); m = m * m * (3 - 2 * m)
        b = get(max(c, c + i)) * m + get(min(c - 1, c + i)) * (1 - m) if 0 < m < 1 else a
        return screen(soft(b.astype(np.float32), int(round(15 * p ** 1.5))), 0.2 * p ** 1.5)
    if kind == "sweep":                                 # a neutral light leak passes over the cut, with a small push
        x, y = np.arange(W)[None, :, None], np.arange(H)[:, None, None]
        pos = (i + 0.5) / half
        g = np.exp(-(((x + 0.18 * (y - H / 2)) - (W / 2 + pos * W * 1.05)) / (W * 0.36)) ** 2) * (0.25 + 0.6 * p)
        return screen(zoom(a, 1 + 0.07 * e, 0.06 * v), g.astype(np.float32))


raw = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", S, "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf",
    "scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-g", "30",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT + ".v.mp4"], stdin=subprocess.PIPE)
win = {c + i: (k, h, i, c) for c, k, h, _ in CUTS for i in range(-h, h)}
buf, nread, done = {}, 0, False


def read():
    global nread, done
    b = raw.stdout.read(W * H * 3)
    if len(b) < W * H * 3: done = True; return
    buf[nread] = np.frombuffer(b, np.uint8).reshape(H, W, 3); nread += 1


def get(j):
    while j >= nread and not done: read()
    return buf[j].astype(np.float32)


n = 0
while True:
    while n >= nread and not done: read()
    if n not in buf: break
    if n in win:
        k, h, i, c = win[n]
        enc.stdin.write(np.clip(render(k, h, i, get, c) + 0.5, 0, 255).astype(np.uint8).tobytes())
    else:
        enc.stdin.write(buf[n].tobytes())
    buf.pop(n - 12, None); n += 1
enc.stdin.close(); enc.wait(); print(n, "frames")


def load(f): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()


a, sw = load(S), load(f"{P}/assets/sfx/swish.mp3")
pk = int(np.abs(sw).max(1).argmax())                    # the swish peaks on the cut
for c, k, h, vol in CUTS:
    s = int(c / FPS * SR) - pk; o = max(0, -s); m = min(len(sw), len(a) - s)
    a[s + o:s + m] += sw[o:m] * vol
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", OUT + ".v.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
    "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", OUT], input=np.clip(a, -0.98, 0.98).tobytes(), check=True)
subprocess.run(["rm", OUT + ".v.mp4"])
