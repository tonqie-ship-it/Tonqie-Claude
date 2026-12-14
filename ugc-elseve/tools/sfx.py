"""Synthesise a small, deterministic SFX kit (whoosh, pop, impact, riser) as 48 kHz WAV."""
import numpy as np, soundfile as sf, sys, os
from scipy.signal import butter, sosfilt
SR = 48000; out = sys.argv[1]; os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(7)
def norm(x, peak=-3):
    return x / (np.abs(x).max() + 1e-9) * 10 ** (peak / 20)
def env(n, a, d):  # attack/decay in samples
    e = np.ones(n); e[:a] = np.linspace(0, 1, a) ** 2; e[-d:] *= np.linspace(1, 0, d) ** 2; return e
def sweep_noise(dur, f0, f1, q=1.2):
    n = int(dur * SR); x = rng.standard_normal(n); y = np.zeros(n); blk = 512
    zi = None
    for i in range(0, n, blk):
        f = f0 * (f1 / f0) ** (i / n); lo, hi = f / (1 + 1 / q), min(f * (1 + 1 / q), SR / 2 - 100)
        sos = butter(2, [lo, hi], btype="band", fs=SR, output="sos")
        y[i:i + blk] = sosfilt(sos, x[i:i + blk])
    return y
def whoosh(dur, f0, f1, peak_at):
    n = int(dur * SR); y = sweep_noise(dur, f0, f1)
    t = np.linspace(0, 1, n); e = np.where(t < peak_at, (t / peak_at) ** 2.2, ((1 - t) / (1 - peak_at)) ** 1.6)
    st = y * e; return norm(np.stack([st * (0.6 + 0.4 * t), st * (1.0 - 0.4 * t)], 1), -4)
def pop(f=900, dur=0.12):
    n = int(dur * SR); t = np.arange(n) / SR
    fr = f * np.exp(-t * 18); ph = 2 * np.pi * np.cumsum(fr) / SR
    y = np.sin(ph) * np.exp(-t * 38) + 0.15 * rng.standard_normal(n) * np.exp(-t * 200)
    return norm(y * env(n, 24, 200), -5)
def impact(dur=0.9):
    n = int(dur * SR); t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * np.cumsum(55 + 70 * np.exp(-t * 25)) / SR) * np.exp(-t * 5)
    crack = sosfilt(butter(2, [1200, 6000], btype="band", fs=SR, output="sos"), rng.standard_normal(n)) * np.exp(-t * 45)
    body = sosfilt(butter(2, 400, fs=SR, output="sos"), rng.standard_normal(n)) * np.exp(-t * 12)
    y = sub * 1.0 + crack * 0.5 + body * 0.6
    return norm(y * env(n, 20, 2000), -2)
def riser(dur=1.2):
    n = int(dur * SR); t = np.linspace(0, 1, n); y = sweep_noise(dur, 300, 7000, 2.0) * t ** 2.5
    return norm(y * env(n, 100, 300), -6)
sf.write(f"{out}/whoosh-a.wav", whoosh(0.45, 400, 3200, 0.55), SR)
sf.write(f"{out}/whoosh-b.wav", whoosh(0.38, 2600, 500, 0.4), SR)
sf.write(f"{out}/whoosh-c.wav", whoosh(0.55, 250, 1800, 0.6), SR)
sf.write(f"{out}/pop-a.wav", pop(950), SR)
sf.write(f"{out}/pop-b.wav", pop(1250, 0.1), SR)
sf.write(f"{out}/impact.wav", impact(), SR)
sf.write(f"{out}/riser.wav", riser(), SR)
def tick():
    n = int(0.03 * SR); t = np.arange(n) / SR
    y = sosfilt(butter(2, 2500, btype="high", fs=SR, output="sos"), rng.standard_normal(n)) * np.exp(-t * 260)
    return norm(y, -6)
sf.write(f"{out}/tick.wav", tick(), SR)
print(sorted(os.listdir(out)))
