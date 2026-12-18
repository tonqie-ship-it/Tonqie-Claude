#!/usr/bin/env python3
"""Print pauses (>= 0.16 s) in a 16 kHz mono WAV from 20 ms RMS. Usage: python3 -I silences.py a.wav [t0 t1]
With t0 t1 it prints the 20 ms dB profile of that window instead (pick a cut point on a dip)."""
import sys, wave, numpy as np
w = wave.open(sys.argv[1]); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
sr = w.getframerate(); hop = int(sr * 0.02)
db = lambda s: 20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-6)
if len(sys.argv) > 3:
    a, b = float(sys.argv[2]), float(sys.argv[3])
    print(" ".join(f"{t:.2f}:{db(x[int(t*sr):int(t*sr)+hop]):.0f}" for t in np.arange(a, b, 0.02))); sys.exit()
n = len(x) // hop; d = np.array([db(x[i*hop:(i+1)*hop]) for i in range(n)])
thr = np.percentile(d, 30) + 6; sil = d < thr; i = 0; out = []
while i < n:
    if sil[i]:
        j = i
        while j < n and sil[j]: j += 1
        if (j - i) * 0.02 >= 0.16: out.append(f"{i*0.02:.2f}-{j*0.02:.2f}")
        i = j
    else: i += 1
print("thr", round(thr, 1)); print(" ".join(out))
