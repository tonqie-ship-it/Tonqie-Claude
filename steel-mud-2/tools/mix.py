#!/usr/bin/env python3
"""Mixes the <audio> elements of index.html (same start, volume and fades). Usage: python3 -I tools/mix.py index.html out.wav   (run in the project folder)"""
import re, subprocess, sys, wave
import numpy as np
SR = 48000; TOTAL = 82.300
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
db = lambda x: round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1)
N = int(TOTAL*SR); parts = {k: np.zeros((N,2)) for k in ('voice','bgm','sfx')}
for t in re.findall(r'<audio [^>]*>', open(sys.argv[1]).read()):
    g = lambda k, d=None: (re.search(rf' {k}="([^"]*)"', t) or [0,d])[1]
    dur = float(g('data-duration')); x = load(g('src'))[:int(dur*SR)].copy(); n = len(x)
    e = np.ones(n); fi, fo = float(g('data-fade-in',0)), float(g('data-fade-out',0))
    if fi: k = int(fi*SR); e[:k] *= np.linspace(0,1,k)
    if fo: e *= np.clip((int(dur*SR)-np.arange(n))/int(fo*SR),0,1)
    a = int(float(g('data-start'))*SR); n = min(n,N-a)
    parts[g('id') if g('id') in parts else 'sfx'][a:a+n] += (x*e[:,None])[:n]*float(g('data-volume'))
o = sum(parts.values()) * 1.14; print('peak dB', round(20*np.log10(abs(o).max()),2), {k: db(v) for k,v in parts.items()})
for s in range(0,80,5): print(s, {k: db(v[s*SR:(s+5)*SR]) for k,v in parts.items()})
print('loudest sfx (50 ms)', max(db(parts['sfx'][i:i+2400]) for i in range(0,N-2400,2400)))
w = wave.open(sys.argv[2],'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes()); w.close()
