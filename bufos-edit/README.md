# Bufos 135 — racun rumpai (Glufosinate Ammonium 13.5%)

Video UGC menegak 1080x1920, 51.6 s, disunting dengan HyperFrames ikut VO kau sendiri (ElevenLabs "Tonqie").

## Struktur
- `tools/build.py` — jana `index.html`, `compositions/*.html` dan `EDL.md`. Ubah potongan (`CUTS`), teks, SFX di sini, kemudian `python3 -I tools/build.py .`
- `assets/vo/vo.wav` — VO penuh (satu take, mula 0 s)
- `assets/footage.mp4` — 7 klip DJI (A–G) digabung, proxy 1080x1920 30 fps (**tidak di-commit**, terlalu besar)
- `assets/bgm.wav` — muzik asal, jana semula: `python3 -I tools/gen_music.py assets/bgm.wav 51.65 "8.3,46.9"` (**tidak di-commit**)
- `assets/product-thumb.jpg` — gambar tong dari footage untuk kad CTA
- `vo_transcript.json` — transkrip VO (whisper), masa setiap perkataan

## Aliran
1. Hook (0–8.3 s): rumpai penuh, "RUMPAI DIBIARKAN / MAKIN PENUH!", "MAKAN MASA & TENAGA"
2. Produk (8.3–17.1 s): whip + flash ke tong Bufos 135, punch-in pada "Bufos", badge bahan aktif
3. Rumpai (17.1–33.5 s): chip rumput kerbau / sambau / parit / daun lebar, kemudian sawit / durian / tanaman buah
4. Label (33.5–42.1 s): amaran "tertakluk pada arahan label", "UPDATE KESAN SEMINGGU LAGI"
5. CTA (42.1–51.6 s): kad produk + "LINK DI BAWAH" + anak panah

## Perintah
```bash
npx --yes hyperframes@0.10.43 check
npx --yes hyperframes@0.10.43 render --quality draft -o preview/PREVIEW-bufos-135.mp4
npx --yes hyperframes@0.10.43 render --quality delivery -o final/Bufos-135-FINAL.mp4   # hanya bila OK
```
