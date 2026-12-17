# Sampul Buku — HyperFrames edit

Satu klip 45.6 s (talking head 0–14.7 s, demo atas meja selepas itu), proxy 1080x1920 30 fps → `assets/footage.mp4`.

- `transcript.json`: transkripsi sumber (faster-whisper large-v3).
- `tools/build.py <projek> transcript.json edit_words.json`: jana index.html + compositions.
  Senarai potongan dalam `SEGS`. Dibuang: ulangan pertama "saiz S, M, L" + "So saiz dia memang berbeza" (9.29–14.74) dan jeda.
- `tools/edit_words.py`: transkripsi audio yang dah dipotong (masa sarikata = masa output).
- Muzik: tiada lagi. Letak `assets/bgm.wav` (berlesen) dan build semula — ducking automatik.
