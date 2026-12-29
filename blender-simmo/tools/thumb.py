#!/usr/bin/env python3
"""Cover picture at 4K with the same colour and sharpness as the video. Usage: python3 -I tools/thumb.py <4K frame.png> (from the source clip), then in thumbnail/:
npx hyperframes snapshot --at 0.5 --no-end --zoom 0,0,1080,1920 --zoom-scale 2 -o snap"""
import os, subprocess, sys
import cv2, numpy as np
src = open("tools/compose.py").read(); exec(src[src.index("def crisp("):src.index("get = lambda")])
exec(next(l for l in src.splitlines() if l.startswith("CL, FINE")))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", sys.argv[1], "-vf", "lut3d=tools/look.cube:interp=tetrahedral", "-update", "1", "thumbnail/assets/frame.png"], check=True)
a = cv2.cvtColor(cv2.imread("thumbnail/assets/frame.png"), cv2.COLOR_BGR2RGB)
cv2.imwrite("thumbnail/assets/frame.png", cv2.cvtColor(crisp(a, False), cv2.COLOR_RGB2BGR))
# then: under-eye touch-up on thumbnail/assets/frame.png with retouch() from tools/undereye.py (landmarks of frame 5)
