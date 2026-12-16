# Tuala Serap Air — HyperFrames edit

Faceless demo: 4 klip senyap (main, b76, b77, b78) dipotong ikut voiceover (`f2863a12-1216_1.WAV`).

- `vo_cuts.json`: senarai potongan VO (saat sumber, ikut susunan funnel). VO dibina dengan ffmpeg:
  atrim setiap potongan + fade 12/15 ms, concat, mono, `afftdn=nr=10:nf=-40`, `highpass=80`,
  `loudnorm I=-16 TP=-1.5 LRA=9`, 48 kHz → `assets/vo.wav` (54.64 s).
- `vo_words.json`: transkripsi whisper atas VO yang dah dipotong (masa = masa output).
- `tools/build.py <projek> vo_words.json`: jana index.html + compositions (shot, tajuk, sarikata auto, SFX).
  Proxy klip: 1080x1920 30 fps tanpa audio, `assets/{main,b76,b77,b78}.mp4`.
- Muzik: tiada lagi. Letak `assets/bgm.wav` (berlesen) dan build semula — ducking automatik bawah suara.
