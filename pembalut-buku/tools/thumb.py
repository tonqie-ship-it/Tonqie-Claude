#!/usr/bin/env python3
"""Cover pictures at 4K with the same light and sharpness as the video. Usage: python3 -I tools/thumb.py <4K frame.png> <product frame.png>, then in thumbnail/:
npx hyperframes snapshot --at 0.5 --no-end --zoom 0,0,1080,1920 --zoom-scale 2 -o snap"""
import sys
import cv2, numpy as np
src = open("tools/compose.py").read()
exec(src[src.index("def curve("):src.index("class Clip")]); exec(src[src.index("def crisp("):src.index("get = lambda")])
CL, FINE, MID, SAT = 0.22, (1.3, 1.5), 0.45, 1.05  # as in compose.py
read = lambda f: cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGB); save = lambda f, a: cv2.imwrite(f, cv2.cvtColor(a, cv2.COLOR_RGB2BGR))
a = read(sys.argv[1]); off = 500
b = a.astype(np.float32); m = np.zeros(a.shape[:2], np.float32)  # the black bottle: shadows lifted so the label reads
cv2.fillPoly(m, [np.array([(1230, 2010), (1330, 1860), (1720, 1860), (1760, 2060), (1690, 2700), (1130, 2960), (1100, 2800)])], 1); m = cv2.GaussianBlur(m, (0, 0), 40)[..., None]
y = b.mean(2, keepdims=True); b += m * np.clip((95 - y) / 95, 0, 1) * y * 0.55
a = crisp(lut(np.clip(b + 0.5, 0, 255).astype(np.uint8), GRADE["room"]), False)
o = np.zeros_like(a); o[off:] = a[:-off]; o[:off] = cv2.GaussianBlur(a[:off][::-1], (0, 0), 52)  # more ceiling above the head
s = cv2.GaussianBlur(o, (0, 0), 28).astype(np.float32); w = np.zeros((a.shape[0], 1, 1), np.float32); w[off - 120:off] = 1; w[off:off + 80, 0, 0] = np.linspace(1, 0, 80)
save("thumbnail/assets/frame.png", np.clip(o * (1 - w) + s * w + 0.5, 0, 255).astype(np.uint8))
p = read(sys.argv[2]); h, wd = p.shape[:2]; p = p[int(h * .2):int(h * .98), 60:60 + int(h * .78 * .625)]
save("thumbnail/assets/demo.png", crisp(cv2.resize(lut(p, GRADE["prod"]), (928, 1484), interpolation=cv2.INTER_AREA), True))
