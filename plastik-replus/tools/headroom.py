#!/usr/bin/env python3
"""Room above the head, so the text fits inside what TikTok really shows (sides are cropped on tall phones, tabs cover the top).
The picture moves down SHIFT px (1080x1920 scale); the strip above the head (shelf, cabinets) is stretched to fill, nothing at head height or below is changed.
Usage: python3 -I tools/headroom.py <in.mp4> <out.mp4> [first last]   (any 9:16 size)"""
import subprocess, sys
import numpy as np, cv2
cv2.setNumThreads(1)
SHIFT, S = 170, 236  # S: source rows (from the top) that are stretched
SKIP = [(779, 883), (1242, 1319)]  # outdoors (room already there); hands high in the picture, no text
src, out = sys.argv[1:3]; A, Z = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 1739)
w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().split(","))
k = w // 1080; T = (SHIFT + S) * k; R = 90 * k                    # rows 0..T of the output come from rows 0..S of the source
ramp = np.concatenate([np.zeros(T - R), 0.5 - 0.5 * np.cos(np.pi * (np.arange(R) + 0.5) / R)])  # 0 = stretched, 1 = natural size
g = (S * k - ramp.sum()) / (1 - ramp).sum(); step = g * (1 - ramp) + ramp; pos = np.cumsum(step) - step / 2 - 0.5
mx, my = np.meshgrid(np.arange(w, dtype=np.float32), pos.astype(np.float32))
print("stretch x%.2f" % (1 / g)) if A == 0 else None
dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{max(0, A / 30 - 0.01):.4f}", "-i", src, "-an", "-frames:v", str(Z - A), "-f", "rawvideo", "-pix_fmt", "yuv444p", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv444p", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-vf", "format=yuv420p", "-c:v", "libx264", "-threads", "2", "-preset", "veryfast",
    "-crf", "13", "-g", "30", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], stdin=subprocess.PIPE)
for n in range(A, Z):
    b = dec.stdout.read(w * h * 3); assert len(b) == w * h * 3, n
    if any(a <= n < z for a, z in SKIP): enc.stdin.write(b); continue
    for p in np.frombuffer(b, np.uint8).reshape(3, h, w):
        enc.stdin.write(cv2.remap(p, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).tobytes()); enc.stdin.write(p[S * k:h - SHIFT * k].tobytes())
enc.stdin.close(); enc.wait(); print(A, Z, "done")
