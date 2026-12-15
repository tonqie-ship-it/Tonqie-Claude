"""Transcribe the cut (edit-order) audio so caption word times match what is heard after every cut.
Usage: python3 -I edit_words.py <audio16k.wav> <build.py> <out.json>"""
import sys, re, json, ast
import numpy as np, wave
from faster_whisper import WhisperModel
wav, build, out = sys.argv[1:4]
src = open(build).read()
segs = ast.literal_eval(src[src.index("SEGS = [") + 7:src.index("]\nLAYOUT") + 1])
w = wave.open(wav); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
FPS = 30
q = lambda t: round(round(t * FPS) / FPS, 4)
OVR = json.loads(sys.argv[4]) if len(sys.argv) > 4 else {}   # sid -> [wav, duration]
def load(p):
    w_ = wave.open(p); return np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(np.float32) / 32768
parts = [load(OVR[sid][0])[:int(round(q(OVR[sid][1]) * 16000))] if sid in OVR else a[int(s * 16000):int(s * 16000) + int(round(q(e - s) * 16000))]
         for sid, s, e, _ in segs]
x = np.concatenate(parts)
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
res, _ = m.transcribe(x, language="ms", beam_size=5, word_timestamps=True,
                      initial_prompt="Mak ayah, pembalut buku. Seller baik hati. Size S, M dengan L. Tak perlu guna selotip. Buku teks bersaiz A4.")
words = [{"w": wd.word, "s": round(wd.start, 2), "e": round(wd.end, 2)} for s in res for wd in s.words]
json.dump(words, open(out, "w"), ensure_ascii=False)
print(" ".join(f'{d["w"].strip()}@{d["s"]:.2f}' for d in words))
