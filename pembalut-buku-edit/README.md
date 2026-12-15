# Pembalut Buku: UGC edit (HyperFrames)

Video TikTok Shop 9:16 (1080x1920, 30 fps), ~50 s, disusun semula daripada satu klip 4K (54.9 s).

- `index.html`: timeline utama (jump cut, gerakan kamera, color grade, flash, SFX)
- `compositions/`: overlay grafik (hook, masalah, penyelesaian, tawaran, saiz, CTA) + sarikata
- `tools/build.py` + `tools/helpers.py`: penjana projek; `tools/transcript.json`: transkrip whisper (masa sumber); `tools/edit_words.json`: masa perkataan audio yang sudah dipotong (untuk sarikata)
- `EDL.md`: senarai potongan

Footage (`assets/footage.mp4`) tidak dimasukkan ke dalam repo. Letakkan proksi 1080x1920 30 fps di situ, kemudian:

```
python3 -I tools/build.py . tools/transcript.json tools/edit_words.json
npx hyperframes render --quality draft -o preview.mp4
```

Muzik latar adalah pilihan: jika `assets/bgm.wav` ada, ia dimasukkan dengan ducking di bawah suara.

## Retouch bawah mata

`tools/eyebag.py` melembutkan beg mata pada bahagian bercakap ke kamera (saat 0–22.6 sumber) sebelum projek dibina:

```
python3 tools/eyebag.py footage_proxy.mp4 assets/footage.mp4 22.6 1.0
```

Ia perlukan `opencv-python-headless` dan model YuNet (`face_detection_yunet_2023mar.onnx`).
