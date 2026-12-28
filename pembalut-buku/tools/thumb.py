#!/usr/bin/env python3
"""Cover pictures at 4K with the same light and sharpness as the video. Usage: python3 -I tools/thumb.py <4K frame.png> <composed book frame.png>, then in thumbnail/:
npx hyperframes snapshot --at 0.5 --no-end --zoom 0,0,1080,1920 --zoom-scale 2 -o snap"""
import sys
import cv2, numpy as np
src = open("tools/compose.py").read()
exec(src[src.index("def curve("):src.index("class Clip")]); exec(src[src.index("def crisp("):src.index("get = lambda")])
CL, FINE, MID, SAT = 0.22, (1.3, 1.5), 0.45, 1.05  # as in compose.py
read = lambda f: cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGB); save = lambda f, a: cv2.imwrite(f, cv2.cvtColor(a, cv2.COLOR_RGB2BGR))
a = lut(read(sys.argv[1]), GRADE["room"]); z = 1.2; w, h = int(2160 / z), int(3840 / z); x, y = 150, 110  # a little closer than the video
save("thumbnail/assets/frame.png", crisp(cv2.resize(a[y:y + h, x:x + w], (2160, 3840), interpolation=cv2.INTER_CUBIC), False))
p = read(sys.argv[2])  # a finished frame of the book from the video (already graded, name wiped)
save("thumbnail/assets/demo.png", p[190:190 + 2688, 480:480 + 1680])
# then: for f in frame demo: ffmpeg -vf lut3d=tools/cool.cube on thumbnail/assets/$f.png (same colour as the video)
