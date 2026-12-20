# Tangga Ampaian 2 in 1 — HyperFrames edit

Faceless demo 9:16 (1080x1920, 30 fps), 57.7 s: satu klip senyap (`1220 (1).mp4`, 4K) dipotong ikut VO ElevenLabs.

- `VO.md`: skrip VO.
- `assets/vo.wav`: VO ElevenLabs, `highpass=60`, `loudnorm I=-16 TP=-1.5 LRA=9`, mono 48 kHz.
- `vo_words.json`: transkripsi faster-whisper (large-v3) atas VO (masa = masa output).
- `tools/build.py <projek> vo_words.json`: jana index.html + compositions (shot, tajuk, sarikata, SFX).
- `EDL.md`: senarai potongan.

Footage (`assets/main.mp4`) tidak dimasukkan ke dalam repo. Buat proksi dulu:

```
ffmpeg -i "1220 (1).mp4" -an -vf "scale=1080:1920,fps=30" -c:v libx264 -crf 18 -pix_fmt yuv420p assets/main.mp4
python3 -I tools/build.py . vo_words.json
npx hyperframes render -o renders/tangga-ampaian.mp4
```

Muzik: tiada lagi. Letak `assets/bgm.wav` (berlesen) dan build semula — ducking automatik bawah suara.
