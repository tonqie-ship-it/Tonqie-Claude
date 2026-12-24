#!/usr/bin/env python3
"""Soft, quiet SFX for the spoon-rest edit (user: "tukar bunyi sound efek lain, jangan kuat sangat").
Three are synthesised here (deterministic): a wooden 'tok', a small 'bloop' and a soft air 'swish'.
Two come from the HyperFrames SFX library (Pixabay licence), low-passed so they sound rounder.
Usage: python3 -I tools/sfx.py <project_dir> <hyperframes sfx library dir>"""
import os, subprocess, sys, wave
import numpy as np

P, LIB = sys.argv[1], sys.argv[2]
O = f"{P}/assets/sfx"
SR = 48000


def save(name, x, lp):
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.5  # peak -6 dBFS before data-volume
    tmp = f"{O}/{name}.wav"
    with wave.open(tmp, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", tmp, "-af", f"lowpass=f={lp},afade=t=out:st={len(x)/SR-0.03:.3f}:d=0.03",
                    "-ac", "2", "-b:a", "192k", f"{O}/{name}.mp3"], check=True)
    os.remove(tmp)


t = lambda d: np.arange(int(SR * d)) / SR
rng = np.random.default_rng(7)

# wooden tok: two damped partials and a tiny click
a = t(0.22)
tok = (np.sin(2 * np.pi * 640 * a) + 0.45 * np.sin(2 * np.pi * 1480 * a)) * np.exp(-a * 38)
tok[: int(SR * 0.004)] += rng.normal(0, 0.6, int(SR * 0.004))
save("tok", tok, 4000)

# bloop: short upward sine glide with a soft decay
a = t(0.2)
f = 320 + 520 * (a / a[-1]) ** 0.6
bloop = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-a * 18) * np.minimum(1, a / 0.006)
save("bloop", bloop, 3000)

# swish: band-limited noise with a rise-and-fall envelope
a = t(0.5)
n = rng.normal(0, 1, len(a))
k = np.exp(-np.arange(-40, 41) ** 2 / 200.0); n = np.convolve(n, k / k.sum(), "same")  # gentle smoothing = softer top end
env = np.sin(np.pi * (a / a[-1]) ** 0.7) ** 2
save("swish", n * env, 5000)

# library sounds, rounded off
for src, dst, lp in [("chime", "chime-soft", 5000), ("notification", "notif-soft", 4500)]:
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{LIB}/{src}.mp3", "-af", f"lowpass=f={lp}",
                    "-b:a", "192k", f"{O}/{dst}.mp3"], check=True)
print("ok")
