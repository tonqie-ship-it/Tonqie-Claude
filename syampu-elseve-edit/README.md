# Syampu Elseve: UGC edit (HyperFrames)

Edit 46.9 s daripada 4 klip DJI (138 s). Struktur: hook → masalah → solusi → bahan → offer → CTA.
Semua teks atas skrin guna ayat dia sendiri sahaja (tiada claim tambahan).

- `index.html`: timeline utama (jump-cut, b-roll, kamera, flash, SFX, muzik bila ada)
- `compositions/`: overlay setiap babak + sarikata
- `EDL.md`: senarai potongan (masa output ↔ masa sumber)
- `tools/build.py`: penjana projek (`python3 -I tools/build.py . tools/transcript.json`)

Sarikata diletak per frasa di tempat yang tiada tangan/botol (dikesan pada frame sebenar).

`assets/footage.mp4` tidak di-commit: 4 klip asal disambung (A→B→C→D) dan dikecilkan ke 1080×1920 30fps.
