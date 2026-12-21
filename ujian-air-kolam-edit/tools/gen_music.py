"""Original royalty-free music bed + water-drip SFX, synthesised with numpy (no samples).

120 BPM, I-V-vi-IV in C (one bar per chord), tropical-house style groove:
kick 4/4, clap 2&4, offbeat hats, 16th shaker, offbeat pluck chords, marimba arp, sub bass with sidechain.
Section accents (crash + snare roll riser) at the times given in --hits.
Run: python3 -I gen_music.py <out.wav> <seconds> [hit,hit,...] [drip.wav]
"""
import sys, wave
import numpy as np

SR = 44100
BPM = 120
BEAT = 60 / BPM
OUT, DUR = sys.argv[1], float(sys.argv[2])
HITS = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[3] else []
N = int(DUR * SR)
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)
KL = np.zeros(N); KR = np.zeros(N)   # kick bus (not sidechained)


def onepole_lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)):
        s = (1 - a) * x[i] + a * s; y[i] = s
    return y


def hp(x, fc):
    return x - onepole_lp(x, fc)


def add(buf, sig, t, gain=1.0):
    i = int(t * SR)
    if i >= N: return
    n = min(len(sig), N - i)
    buf[i:i + n] += sig[:n] * gain


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(t / max(a, 1e-4), 1) * np.exp(-t / d)


def mtof(m):
    return 440 * 2 ** ((m - 69) / 12)

# ---- instruments
def kick():
    n = int(0.45 * SR); t = np.arange(n) / SR
    f = 45 + 95 * np.exp(-t / 0.035)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t / 0.16) + 0.25 * rng.standard_normal(n) * np.exp(-t / 0.004)

NOISE = rng.standard_normal(SR)
CLAP = hp(onepole_lp(NOISE[:int(0.3 * SR)], 3500), 900)
def clap():
    n = len(CLAP); t = np.arange(n) / SR
    e = np.exp(-t / 0.07) + 0.6 * np.exp(-np.maximum(t - 0.012, 0) / 0.01) * (t > 0.012)
    return CLAP * e * 1.4
HAT = hp(NOISE[:int(0.12 * SR)], 7000)
def hat(d=0.03):
    t = np.arange(len(HAT)) / SR
    return HAT * np.exp(-t / d)

def pluck(freqs, dur=0.22, cut=1500):
    n = int(dur * 1.6 * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.12):
            ff = f * 2 ** (det / 12)
            s += 2 * ((t * ff) % 1.0) - 1
    s = onepole_lp(onepole_lp(s / (3 * len(freqs)), cut), cut)
    return s * env(n, 0.003, dur * 0.45)

def marimba(f, dur=0.5):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t / 0.22) + 0.35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t / 0.04)) * env(n, 0.002, 10)

def bass(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)
    rel = np.clip((dur - t) / 0.03, 0, 1)
    return s * np.minimum(t / 0.01, 1) * rel

def crash():
    n = int(1.8 * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 4000) * np.exp(-t / 0.5) * 0.5

def riser(d=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    s = onepole_lp(rng.standard_normal(n), 3000) * (t / d) ** 2
    return s

# ---- arrangement
CH = [  # (bass midi, chord midi)
    (36, [60, 64, 67]),   # C
    (43, [59, 62, 67]),   # G
    (45, [60, 64, 69]),   # Am
    (41, [60, 65, 69]),   # F
]
BAR = 4 * BEAT
nbars = int(np.ceil(DUR / BAR))
kick_s, clap_s = kick(), clap()
side = np.ones(N)    # sidechain envelope from the kick
for b in range(nbars):
    root, chord = CH[b % 4]
    for k in range(4):
        t = b * BAR + k * BEAT
        if t >= DUR - 0.05: break
        add(KL, kick_s, t, 0.9); add(KR, kick_s, t, 0.9)
        i = int(t * SR); n = min(int(0.22 * SR), N - i)
        side[i:i + n] = np.minimum(side[i:i + n], 0.35 + 0.65 * (np.arange(n) / n) ** 0.6)
        if k in (1, 3):
            add(L, clap_s, t, 0.3); add(R, clap_s, t + 0.008, 0.3)
        # offbeat hat + offbeat pluck chord (the "skank")
        add(L, hat(0.03), t + BEAT / 2, 0.14); add(R, hat(0.03), t + BEAT / 2, 0.16)
        pl = pluck([mtof(m) for m in chord], 0.2)
        add(L, pl, t + BEAT / 2, 0.55); add(R, pl, t + BEAT / 2 + 0.011, 0.55)
        # bass on the offbeat 8ths, octave pop on beat 4's "and"
        bm = root + (12 if k == 3 else 0)
        add(L, bass(mtof(bm), BEAT / 2 * 0.9), t + BEAT / 2, 0.42); add(R, bass(mtof(bm), BEAT / 2 * 0.9), t + BEAT / 2, 0.42)
        for s16 in range(4):   # shaker 16ths
            add(L, hat(0.012), t + s16 * BEAT / 4, 0.04 + 0.03 * (s16 % 2)); add(R, hat(0.012), t + s16 * BEAT / 4 + 0.004, 0.035 + 0.03 * (s16 % 2))
    # marimba arp: chord tones up two octaves, 8th-note pattern
    pat = [0, 1, 2, 1, 2, 0, 1, 2]
    for j, p in enumerate(pat):
        t = b * BAR + j * BEAT / 2
        if t >= DUR - 0.05: break
        f = mtof(chord[p] + 12)
        m = marimba(f)
        add(L, m, t, 0.16 if j % 2 else 0.2); add(R, m, t + 0.006, 0.18 if j % 2 else 0.14)

# section accents
for h in HITS:
    c = crash(); add(L, c, h, 0.5); add(R, c, h, 0.5)
    rz = riser(1.0); add(L, rz, h - 1.0, 0.35); add(R, rz, h - 1.0, 0.35)
    for k in range(8):   # snare roll into the hit
        add(L, clap_s, h - 1.0 + k * 0.125, 0.08 + 0.03 * k); add(R, clap_s, h - 1.0 + k * 0.125, 0.08 + 0.03 * k)

# sidechain everything but the kick a touch (cheap pump): apply to the whole mix lightly
mix = np.stack([L, R]) * (0.45 + 0.55 * side) + np.stack([KL, KR])
# outro fade (last 1.2 s) and soft clip / normalise
fo = np.ones(N); nf = int(1.2 * SR); fo[-nf:] = np.linspace(1, 0, nf) ** 1.5
mix *= fo
mix = np.tanh(mix * 1.1)
mix *= 10 ** (-16 / 20) / np.sqrt((mix ** 2).mean())
mix = np.clip(mix, -0.98, 0.98)
with wave.open(OUT, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix.T * 32767).astype(np.int16).tobytes())

# water drip SFX (two-tone bloop), written next to the music if asked
if len(sys.argv) > 4:
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 700 + 1300 * (1 - np.exp(-t / 0.03))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.05) * np.minimum(t / 0.002, 1)
    s2 = 0.4 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR) * np.exp(-np.maximum(t - 0.04, 0) / 0.04) * (t > 0.04)
    d = (s + s2) * 0.8
    with wave.open(sys.argv[4], "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((d * 32767).astype(np.int16).tobytes())
print("ok", DUR, nbars, "bars")
