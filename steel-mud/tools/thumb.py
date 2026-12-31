#!/usr/bin/env python3
"""Cover picture at 4K, original colour, mild sharpening. Usage: python3 -I tools/thumb.py <clip e.mov>, then in thumbnail/:
npx hyperframes snapshot --at 0.5 --no-end --zoom 0,0,1080,1920 --zoom-scale 2 -o snap"""
import subprocess, sys
import cv2, numpy as np
src = open("tools/compose.py").read(); exec(src[src.index("def crisp("):src.index("CL, FINE")]); exec(next(l for l in src.splitlines() if l.startswith("CL, FINE")))
T0, N, Z, CX, Y0 = 27.0, 54, 1.36, 0.522, 0.022  # look at N frames from T0; zoom; centre and top of the crop
p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(T0), "-i", sys.argv[1], "-an", "-frames:v", str(N), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
F = np.frombuffer(p, np.uint8).reshape(-1, 3072, 1728, 3); s = [cv2.Laplacian(cv2.cvtColor(f[560:1000, 640:1040], cv2.COLOR_BGR2GRAY), cv2.CV_64F).var() for f in F]
i = int(np.argmax(s)); print("sharpest", round(T0 + i / 60, 2), [round(v) for v in s[::6]])
w, h = int(1728 / Z), int(3072 / Z); x, y = int(1728 * CX - w / 2), int(3072 * Y0)
a = cv2.resize(F[i][y:y + h, x:x + w], (2160, 3840), interpolation=cv2.INTER_LANCZOS4)
cv2.imwrite("thumbnail/assets/frame.png", cv2.cvtColor(crisp(cv2.cvtColor(a, cv2.COLOR_BGR2RGB), False), cv2.COLOR_RGB2BGR))
