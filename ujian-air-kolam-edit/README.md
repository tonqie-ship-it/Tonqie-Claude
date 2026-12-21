# Ujian Air Kolam — HyperFrames edit (preview, belum render final)

**Versi semasa (v2, 44.6 s): VO suara pemilik** (fail ElevenLabs "Tonqie", dipotong ikut jeda ke `assets/vo/v01–v10.wav`,
teks + masa sumber dalam `vo_script.json`). Susunan ikut VO: rutin pagi → TEST 1 pH → TEST 2 Ammonia → bagi makan →
sistem oksigen (RAS) → test kit + beg kuning. Bahagian penutup (selepas bacaan ammonia) tiada teks atas skrin.
Muzik diduck automatik di bawah VO. Versi v1 (tanpa VO, 33.5 s) ada dalam sejarah git.


Sumber: `1221.mp4` (63.2 s, 1080×1920 60 fps, Drive). **Tiada suara bercakap** — whisper large-v3 + VAD jumpa 0 s pertuturan,
cuma bunyi air/pam. Jadi "transkrip" diganti dengan shot log visual (lihat `EDL.md`), dan cerita dibawa oleh teks atas skrin, SFX dan muzik.

Struktur 33.5 s: HOOK (ikan berebut + titisan reagen slow-mo, "Ikan nampak sihat... tapi air kolam selamat ke?")
→ TEST 1 pH TEST → TEST 2 AMMONIA → rumusan keputusan → pam udara → CTA (save + follow).

- `index.html` + `compositions/` — edit (jump cut ikut beat 120 BPM, zoom/punch-in, slow-mo 0.5x, speed-up 2x, freeze frame + zoom kad, whip pan, flash, camera shake, grade, overlay, SFX, muzik).
- `EDL.md` — senarai potongan (masa output ↔ masa sumber).
- `tools/build.py` — jana semula projek: `python3 -I tools/build.py .`
  Bacaan atas skrin ada di atas fail (`PH_READ`, `AMM_READ`) — dibaca dari kad warna dalam footage, sila sahkan.
- `tools/gen_music.py` — muzik latar original (disintesis, bebas hak cipta) + SFX titisan air:
  `python3 -I tools/gen_music.py assets/bgm.wav 33.5 "3.0,13.0,23.0"`
  Nak guna lagu berlesen sendiri: ganti `assets/bgm.wav` dan build semula.

Tidak di-commit (besar / boleh dijana semula): `assets/footage.mp4`, `assets/bgm.wav`, `preview/`, `renders/`.

    ffmpeg -i 1221.mp4 -vf "scale=1080:1920,fps=30" -c:v libx264 -crf 18 -g 30 -pix_fmt yuv420p -c:a aac -b:a 192k assets/footage.mp4

Klip slow-mo / 2x / freeze dalam `assets/` dibuat dari fail asal (arahan ffmpeg dalam sejarah commit / build notes):
drop_slow = 11.95 s +0.75 s @0.5x (dari 60 fps asal), ph_shake_2x = 14.05 s +3 s @2x, amm_shake_2x = 34.0 s +3 s @2x,
ph_freeze = frame 20.6 s, amm_freeze = frame 39.2 s.
