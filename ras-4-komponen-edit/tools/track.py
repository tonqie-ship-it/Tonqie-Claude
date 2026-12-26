"""Jejak titik antara bingkai kunci (aliran optik ke depan + ke belakang, diadun). track.py <folder klip> <keluar.json>"""
import cv2, json, sys, numpy as np
from edl import *
SRC, OUT = sys.argv[1:3]
def load(name, a, b):
    c = cv2.VideoCapture(f"{SRC}/{name}.mp4"); c.set(cv2.CAP_PROP_ORIENTATION_AUTO, 1); out = {}; i = 0
    while True:
        ok, f = c.read()
        if not ok or i > b: break
        if i >= a:
            assert f.shape[:2] == (1280, 720), f.shape
            out[i] = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        i += 1
    return out
def step(g0, g1, pts):
    """gerakan (similarity) kawasan sekitar titik dari g0 ke g1"""
    m = np.zeros_like(g0); P = np.array(pts, np.float32)
    for p, q in zip(P[:-1], P[1:]) if len(P) > 1 else [(P[0], P[0])]:
        cv2.line(m, tuple(int(v) for v in p), tuple(int(v) for v in q), 255, 190 if len(P) > 1 else 260)
    f = cv2.goodFeaturesToTrack(g0, 250, .01, 8, mask=m)
    if f is None or len(f) < 8: return np.float32([[1, 0, 0], [0, 1, 0]])
    n, st, _ = cv2.calcOpticalFlowPyrLK(g0, g1, f, None, winSize=(31, 31), maxLevel=5)
    k = st.ravel() == 1
    if k.sum() < 6: return np.float32([[1, 0, 0], [0, 1, 0]])
    M, _ = cv2.estimateAffinePartial2D(f[k], n[k], ransacReprojThreshold=3)
    return np.float32([[1, 0, 0], [0, 1, 0]]) if M is None else M
ap = lambda M, P: P @ M[:, :2].T + M[:, 2]
def track(name, keys, a, b):
    K = {round(t * FPS): np.atleast_2d(np.array(p, float)) for t, p in keys.items()}
    a, b = min(round(a * FPS), min(K)), max(round(b * FPS), max(K)); G = load(name, a, b); b = min(b, max(G)); ks = sorted(K); res = {}
    def run(s, e):
        P = K[s]; d = 1 if e > s else -1; o = {s: P}
        for i in range(s, e, d): P = ap(step(G[i], G[i + d], P), P); o[i + d] = P
        return o
    res.update(run(ks[0], a)); res.update(run(ks[-1], b))
    for s, e in zip(ks, ks[1:]):
        F, B = run(s, e), run(e, s)
        for i in range(s, e + 1): w = (i - s) / (e - s); res[i] = F[i] * (1 - w) + B[i] * w
    return {i: np.round(p, 1).tolist() for i, p in res.items()}
out = {"flows": {k: track(v[0], v[6], v[1], v[2]) for k, v in FLOWS.items()},
       "marks": [track("d61e6ffe", m[2], m[3], m[4]) for m in MARKS]}
json.dump(out, open(OUT, "w")); print({k: len(v) for k, v in out["flows"].items()})
