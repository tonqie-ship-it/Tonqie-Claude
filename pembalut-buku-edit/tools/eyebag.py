"""Soften under-eye bags on the talking-head part of a 1080x1920 clip.
Eyes tracked with YuNet; under each eye the low-frequency tone is replaced by the cheek's
(just below), keeping the skin's own fine texture, through a feathered mask.
Usage: eyebag.py in.mp4 out.mp4 t_end [strength] [--test t1,t2,...]"""
import sys, subprocess, json
import numpy as np, cv2

src, dst, t_end = sys.argv[1], sys.argv[2], float(sys.argv[3])
strength = float(sys.argv[4]) if len(sys.argv) > 4 and not sys.argv[4].startswith("--") else 0.85
test = [float(x) for x in sys.argv[sys.argv.index("--test") + 1].split(",")] if "--test" in sys.argv else None
W, H, FPS = 1080, 1920, 30
det = cv2.FaceDetectorYN.create("/tmp/claude-0/s/735568616982/scratchpad/models/yunet.onnx", "", (540, 960), 0.6, 0.3, 50)

def eyes(frame):
    small = cv2.resize(frame, (540, 960))
    _, faces = det.detect(small)
    if faces is None or len(faces) == 0:
        return None
    f = max(faces, key=lambda r: r[2] * r[3])
    return np.array([f[4], f[5], f[6], f[7]]) * 2.0   # right eye (x,y), left eye (x,y) in full res

def retouch(img, e):
    out = img.astype(np.float32)
    io = float(np.hypot(e[2] - e[0], e[3] - e[1]))
    if io < 40:
        return img
    sig = max(io * 0.07, 3)
    mask = np.zeros(img.shape[:2], np.float32)
    shift = int(io * 0.34)
    for ex, ey in ((e[0], e[1]), (e[2], e[3])):
        c = (int(ex), int(ey + io * 0.29))
        cv2.ellipse(mask, c, (int(io * 0.34), int(io * 0.16)), 0, 0, 360, 1.0, -1)
    mask = cv2.GaussianBlur(mask, (0, 0), io * 0.07)
    # bounding box of the work area
    ys, xs = np.where(mask > 0.01)
    if len(ys) == 0:
        return img
    y0, y1 = max(ys.min() - 4, 0), min(ys.max() + shift + 4, H)
    x0, x1 = max(xs.min() - 4, 0), min(xs.max() + 4, W)
    roi = out[y0:y1, x0:x1]
    lf = cv2.GaussianBlur(roi, (0, 0), sig)
    below = np.empty_like(lf)
    below[:-shift] = lf[shift:]; below[-shift:] = lf[-1:]
    # only lift (bags are darker than the cheek), never darken
    delta = np.minimum(np.maximum(below - lf, 0), 30)
    b_, g_, r_ = below[..., 0], below[..., 1], below[..., 2]
    skin = ((r_ > g_) & (g_ > b_) & (r_ - b_ > 15) & (r_ - b_ < 100) & (r_ < 245)).astype(np.float32)
    skin = cv2.GaussianBlur(skin, (0, 0), sig)
    delta *= skin[..., None]   # cheek hidden (paper, hand): leave the eye alone
    m = mask[y0:y1, x0:x1, None] * strength
    roi += delta * m
    hf = roi - cv2.GaussianBlur(roi, (0, 0), sig * 0.8)
    roi -= np.minimum(hf, 0) * 0.55 * m   # soften the dark crease lines, keep pores/highlights
    out[y0:y1, x0:x1] = roi
    return np.clip(out, 0, 255).astype(np.uint8)

def frames_from(path, ss=0.0, n=None):
    cmd = ["ffmpeg", "-loglevel", "error", "-ss", str(ss), "-i", path]
    if n: cmd += ["-frames:v", str(n)]
    cmd += ["-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()

if test:
    for t in test:
        fr = next(frames_from(src, t, 1)); e = eyes(fr)
        r = retouch(fr, e) if e is not None else fr
        if e is not None:
            cx, cy = int((e[0] + e[2]) / 2), int((e[1] + e[3]) / 2); io = int(np.hypot(e[2] - e[0], e[3] - e[1]))
            a = fr[max(cy - io, 0):cy + io, max(cx - int(io * 1.2), 0):cx + int(io * 1.2)]
            b = r[max(cy - io, 0):cy + io, max(cx - int(io * 1.2), 0):cx + int(io * 1.2)]
            cv2.imwrite(f"{dst}_{t}.jpg", np.concatenate([a, b], 1))
        print(t, None if e is None else e.round(1))
    sys.exit()

# full pass: track (with smoothing), retouch frames < t_end, pass the rest through
n_end = int(round(t_end * FPS))
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "17", "-preset", "fast",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", dst], stdin=subprocess.PIPE)
prev, miss, i = None, 0, 0
for fr in frames_from(src):
    if i < n_end:
        e = eyes(fr)
        if e is not None and prev is not None and np.abs(e - prev).max() < 60:
            e = prev * 0.45 + e * 0.55          # light smoothing; scene cuts (big jumps) reset it
        if e is None and prev is not None and miss < 4:
            e, miss = prev, miss + 1
        elif e is not None:
            miss = 0
        prev = e
        if e is not None:
            fr = retouch(fr, e)
    enc.stdin.write(fr.tobytes()); i += 1
enc.stdin.close(); enc.wait()
print("frames", i)
