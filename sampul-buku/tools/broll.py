#!/usr/bin/env python3
"""B-roll (user's upload, 576x1024): wrapping demo laid over the talking shots; her voice keeps running underneath, its own sound is not used.
The pupil's name / class label and the school name on the covers are blurred (keyframes in half-size pixels, 288x512). Frame counts match BF in tools/build.py.
Usage: python3 -I tools/broll.py <b-roll clip> <project>"""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
S, D = sys.argv[1], sys.argv[2] + "/assets/footage"
W, H = 576, 1024
# the label while the book is held up: (frame, x, y)
HELD = [(0, 232, 165), (3, 232, 165), (42, 186, 110), (49, 192, 145), (56, 207, 105), (63, 187, 120), (70, 192, 122), (77, 200, 128), (84, 201, 138), (91, 204, 152), (94, 205, 156)]
DONE = [(0, 95, 222), (12, 95, 222), (17, 105, 205), (22, 98, 205), (27, 107, 212), (32, 105, 205), (37, 98, 185), (42, 120, 215), (47, 96, 208), (52, 72, 195), (57, 66, 190), (62, 66, 190), (65, 50, 178), (68, 44, 174)]
SPINE = [(56, 236, 204), (58, 232, 203), (60, 220, 204), (62, 235, 214), (64, 235, 228)]  # writing along the spine
SHOTS = {  # id: start, frames, [(keyframes, frame offset, dx, dy, rx, ry, first, last)], blur everything below y
    "b1_buku": (0.167, 64, [(HELD, 0, 0, 0, 28, 46, 0, 5), (HELD, 0, 0, 0, 26, 46, 38, 64), (SPINE, 0, 0, 0, 42, 13, 54, 64)], None),
    "b2_kecil": (2.30, 30, [(HELD, 64, 0, 0, 24, 46, 0, 30), (HELD, 64, 36, 116, 30, 10, 0, 30), (HELD, 64, -60, 123, 24, 8, 0, 30)], None),
    "b3_sederhana": (6.00, 34, [], 275),
    "b4_besar": (10.20, 40, [], None),
    "b5_cabut": (15.48, 55, [([(0, 186, 226), (55, 186, 226)], 0, 0, 0, 23, 34, 0, 55)], None),
    "b6_tekan": (17.36, 31, [], None),
    "b7_tampal": (26.28, 75, [], None),
    "b8_siap": (30.38, 68, [(DONE, 0, 0, 0, 27, 38, 9, 68)], None),
    "b9_sampul": (21.95, 66, [], None),
}
yy, xx = np.mgrid[0:H, 0:W] / 2.0


def box(a, k):
    for ax in (0, 1):
        p = np.pad(a, [(k + 1, k) if i == ax else (0, 0) for i in range(3)], mode="edge").cumsum(ax)
        n = a.shape[ax]
        a = (np.take(p, range(2 * k + 1, 2 * k + 1 + n), ax) - np.take(p, range(n), ax)) / (2 * k + 1)
    return a


def shot(item):
    name, (ss, n, marks, below) = item
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(ss), "-i", S, "-vf", "fps=30", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    assert len(f) == n, (name, len(f), n)
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
        "-vf", "hqdn3d=1.5:1.5:3:3,scale=1080:1920:flags=lanczos:out_color_matrix=bt709,unsharp=5:5:0.6:5:5:0,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-g", "15",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", f"{D}/{name}.mp4"], stdin=subprocess.PIPE)
    for i, fr in enumerate(f):
        m = np.zeros((H, W))
        for keys, off, dx, dy, rx, ry, a, b in marks:
            if a <= i < b:
                t = [k[0] for k in keys]
                cx, cy = np.interp(i + off, t, [k[1] for k in keys]) + dx, np.interp(i + off, t, [k[2] for k in keys]) + dy
                m = np.maximum(m, np.clip((1.25 - np.hypot((xx - cx) / rx, (yy - cy) / ry)) / 0.25, 0, 1))
        if below:
            m = np.maximum(m, np.clip((yy - below) / 14, 0, 1))
        if m.any():
            k = 14 if below else 9
            fr = fr.astype(float)
            fr = (fr * (1 - m[..., None]) + box(box(fr, k), k) * m[..., None]).round().astype(np.uint8)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    return f"{name} {n} frames"


with ThreadPoolExecutor(4) as ex:
    print("\n".join(ex.map(shot, SHOTS.items())))
