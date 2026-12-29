#!/usr/bin/env python3
"""Light touch-up under the eyes (like concealer): creases and shadow softened, skin texture and face shape kept.
Usage: python3 -I tools/undereye.py <finished 4K picture> <landmarks.npy> <out.mp4> <first> <last>   (landmarks: tools/landmarks.py on the 1080p copy)"""
import subprocess, sys
import cv2, numpy as np
cv2.setNumThreads(1)
CREASE, FINE, LIFT = 0.92, 0.3, 0.7  # how much of the creases, the finest lines and the shadow is taken away
DEEP = np.array([1.1, 1.5, 1.8, 1.9, 1.8, 1.5, 1.0, 0.6])[:, None]  # how far down the touch-up goes, less at the corners
EYES = [([25, 110, 24, 23, 22, 26, 112, 243], [31, 228, 229, 230, 231, 232, 233, 244], [111, 117, 118, 119, 120, 121, 128, 245], (33, 133)),
        ([255, 339, 254, 253, 252, 256, 341, 463], [261, 448, 449, 450, 451, 452, 453, 464], [340, 346, 347, 348, 349, 350, 357, 465], (263, 362))]


def track(P, runs, sigma=1.0):  # points smoothed inside each run of frames; strength fades only where the run says so
    Q, S = {}, {}
    for a, b, fin, fout in runs:
        X = P[a:b].astype(float); i = np.arange(b - a); ok = ~np.isnan(X[:, 0, 0]); j = np.flatnonzero(ok)
        X = np.stack([np.interp(i, j, X[ok, k, c]) for k in range(478) for c in (0, 1)], 1).reshape(-1, 478, 2)
        if j[-1] < i[-1]:  # points lost while the face leaves the picture: carried on at the last speed
            v = (X[j[-1]] - X[j[-1] - 5]).mean(0) / 5
            for k in range(j[-1] + 1, b - a): X[k] = X[j[-1]] + v * (k - j[-1])
        w = np.exp(-(i[:, None] - i[None]) ** 2 / (2 * sigma ** 2)); w /= w.sum(1, keepdims=True)
        X = (w @ X.reshape(len(i), -1)).reshape(X.shape)
        for k in i: Q[a + k], S[a + k] = X[k], min(1, (k + 1) / 4 if fin else 1, (b - a - k) / 4 if fout else 1)
    return Q, S


def retouch(im, p, strength):  # im: RGB uint8, changed in place; p: landmarks in its pixels
    for up, lo, ck, (c0, c1) in EYES:
        e = np.linalg.norm(p[c0] - p[c1]); v = p[ck] - p[lo]  # rows of points: lower lid, bag, cheek (outer to inner corner)
        top = p[up] + (p[lo] - p[up]) * 0.12; bot = p[lo] + v * DEEP; far = bot + v * np.array([1.0, 1.1, 1.2, 1.2, 1.1, 0.8, 0.4, 0.1])[:, None]
        x0, y0 = np.floor(np.r_[top, far].min(0) - 0.35 * e).astype(int); x1, y1 = np.ceil(np.r_[top, far].max(0) + 0.35 * e).astype(int)
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, im.shape[1]), min(y1, im.shape[0])
        if e < 40 or y1 < 60 or x1 - x0 < 40 or y1 - y0 < 40: continue
        a = im[y0:y1, x0:x1].astype(np.float32); poly = lambda u, d: cv2.fillPoly(np.zeros(a.shape[:2], np.float32), [np.r_[u, d[::-1]].astype(np.float32).round().astype(np.int32) - (x0, y0)], 1)
        g = lambda z, s: cv2.GaussianBlur(z, (0, 0), s)
        t = np.median(a[poly(bot, far) > 0], 0); lum = a.mean(2) - t.mean()  # cheek tone; anything unlike skin (jar, glasses, lashes, hijab) is left out
        chroma = np.abs((a - a.mean(2, keepdims=True)) - (t - t.mean())).max(2)
        skin = g((np.clip((105 - np.abs(lum)) / 25, 0, 1) * np.clip((58 - chroma) / 16, 0, 1)).astype(np.float32), 0.012 * e)
        W = poly(top, far) * skin + 1e-4; blur = lambda s: g(a * W[..., None], s) / g(W, s)[..., None]
        mid, low = blur(0.022 * e), blur(0.42 * e); m = g(poly(top, bot), 0.07 * e) * np.clip(g(poly(p[up], far), 0.012 * e) * 2 - 1, 0, 1) * skin * strength
        ck_w = poly(bot, far) * skin + 1e-4; wide = g(a * ck_w[..., None], 0.7 * e) / g(ck_w, 0.7 * e)[..., None]  # tone of the cheek just below
        d = -CREASE * (mid - low) - FINE * np.clip(a - mid, -14, 6) + LIFT * np.clip(wide - low, 0, 30)
        im[y0:y1, x0:x1] = np.clip(a + d * m[..., None] + 0.5, 0, 255).astype(np.uint8)
    return im


RUNS = [(0, 172, 0, 0), (179, 281, 0, 1), (328, 529, 1, 0), (536, 554, 0, 1), (602, 636, 1, 0), (639, 840, 0, 0), (1500, 1729, 0, 1)]  # first, last + 1, fade in, fade out: face in clear view (not behind the jar, not behind glasses)
if __name__ == "__main__":
    src, lm, out, A, Z = *sys.argv[1:4], int(sys.argv[4]), int(sys.argv[5])
    Q, S = track(np.load(lm), RUNS); N = 2160 * 3840 * 3
    dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{max(0, A / 30 - 0.01):.4f}", "-i", src, "-an", "-frames:v", str(Z - A), "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "2160x3840", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-crf", "12", "-g", "30", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], stdin=subprocess.PIPE)
    for n in range(A, Z):
        b = dec.stdout.read(N); assert len(b) == N, n
        if n in Q: b = retouch(np.frombuffer(b, np.uint8).reshape(3840, 2160, 3).copy(), Q[n] * 2, S[n]).tobytes()
        enc.stdin.write(b)
    enc.stdin.close(); enc.wait(); print(A, Z, "done")
