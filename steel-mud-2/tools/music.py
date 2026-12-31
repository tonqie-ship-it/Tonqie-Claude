#!/usr/bin/env python3
"""Extend a ~30 s MusicGen take to the full video length: finds the pair of points that sound most alike (spectrum + rhythm), joins them there
with an equal-power crossfade, and repeats. Usage: python3 -I tools/music.py <raw.wav> <out.wav> <seconds>"""
import sys, wave
import numpy as np
w = wave.open(sys.argv[1]); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
N = int(float(sys.argv[3]) * sr)
hop, win = sr // 50, 2048
fr = np.stack([x[i:i + win] * np.hanning(win) for i in range(0, len(x) - win, hop)])
S = np.log1p(50 * np.abs(np.fft.rfft(fr))); S = S[:, 2:400]
S = np.stack([S[:, i:i + 6].mean(1) for i in range(0, S.shape[1] - 5, 6)], 1); S -= S.mean(0)
F = np.concatenate([S, 3 * np.maximum(0, np.diff(S, axis=0, prepend=S[:1]))], 1)
K, best = 75, (-1, 0, 0)  # compare 1.5 s windows
for b in range(int(22 * 50), len(F) - K - 10):
    B = F[b:b + K].ravel(); nb = np.linalg.norm(B)
    for a in range(20, int(9 * 50)):
        A = F[a:a + K].ravel(); c = A @ B / (nb * np.linalg.norm(A) + 1e-9)
        if c > best[0]: best = (c, a, b)
c, a, b = best; a, b = a * hop, b * hop
r = np.arange(-hop, hop + 1); f = int(0.5 * sr)  # refine to the sample, then crossfade 0.5 s
s = max(r, key=lambda k: x[a + k:a + k + f] @ x[b:b + f]); a += s
up = np.sin(np.linspace(0, np.pi / 2, f)); dn = np.cos(np.linspace(0, np.pi / 2, f))
out = x[:b + f].copy()
while len(out) < N:
    out[-f:] = out[-f:] * dn + x[a:a + f] * up
    out = np.concatenate([out, x[a + f:b + f]])
out = out[:N]
with wave.open(sys.argv[2], "w") as o:
    o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
print(f"similarity {c:.2f}, loop {a/sr:.2f}-{b/sr:.2f} s, joins at", [round((b + k * (b - a)) / sr, 2) for k in range(3) if (b + k * (b - a)) < N])
