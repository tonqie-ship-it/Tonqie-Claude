# RAS: Kenali 4 Komponen Utama (TikTok, 9:16)

Video pendidikan 77.6 s daripada 6 klip DJI (720p) + satu rakaman suara. Dirender terus dengan Python + skia + ffmpeg.

- `tools/edl.py`: senarai potongan, laluan aliran air dan penanda nombor (kedudukan bingkai kunci pada klip 720x1280)
- `tools/track.py`: jejak paip/tong antara bingkai kunci (aliran optik) supaya anak panah melekat pada paip
- `tools/render.py`: gred warna, naik taraf skala, label, anak panah, rajah nitrifikasi
- `tools/audio.py`: suara + bunyi air asal klip (ducking), -15 LUFS
- `tools/make.sh`: semua sekali
- `storyboard/index.html`: storyboard, skrip suara, arahan visual, prompt AI

```
pip install skia-python opencv-python-headless numpy    # Linux: apt install libegl1; fon Inter dalam /usr/share/fonts/opentype/inter
tools/make.sh <folder klip> <suara.mp3> <folder kerja> 2 final/RAS-4-Komponen-4K.mp4     # 1 = 1080p, 2 = 4K
```

Klip dinamakan ikut 8 aksara pertama nama muat naik (`d61e6ffe.mp4` = DJI 124738, `ef2a733e` = 124851, `eee8cf76` = 124935,
`9bdc1e10` = 125002, `ddabd154` = 125022, `a350249a` = 125037). Klip, suara dan video siap tidak dimasukkan ke dalam repo.

Klip sumber ialah 1280x720, jadi output 4K ialah hasil naik taraf skala. Kalau guna fail asal 4K, tukar saiz proksi kepada 720x1280 untuk `track.py`
dan buang had saiz dalam `reader()` (nilai `crop` mengandaikan 720x1280).
