# Ironboard: UGC edit (HyperFrames)

Video TikTok Shop 9:16 (1080x1920, 30 fps), ~41 s, dipotong daripada satu klip 4K (58.8 s).

- `index.html`: timeline utama (jump cut, gerakan kamera, color grade, flash, SFX)
- `compositions/`: overlay grafik (hook, audience, pelapik, haba, rangka besi, CTA) + sarikata
- `tools/build.py` + `tools/helpers.py`: penjana projek; `tools/transcript.json`: transkrip whisper (masa sumber)
- `EDL.md`: senarai potongan

Footage (`assets/footage.mp4`) tidak dimasukkan ke dalam repo. Letakkan proksi 1080x1920 30 fps di situ, kemudian:

```
python3 -I tools/build.py . tools/transcript.json
npx hyperframes render --quality draft -o preview.mp4
```

Muzik latar adalah pilihan: jika `assets/bgm.wav` ada, ia dimasukkan dengan ducking di bawah suara.
