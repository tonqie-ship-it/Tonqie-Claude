# Tuala Stitch — HyperFrames edit (preview, belum render final)

- `index.html` + `compositions/` — edit (jump cut, zoom, grade, overlay, sarikata, SFX).
- `EDL.md` — senarai potongan (masa sumber vs masa output).
- `tools/build.py` — jana semula projek dari `tools/transcript.json`.
- `assets/footage.mp4` tidak di-commit (terlalu besar). Buat semula dari fail asal di Drive:

      ffmpeg -i dji_export_20261211_224816_0.f_compose_0.MOV -vf "scale=1080:1920,fps=30" -c:v libx264 -crf 18 -g 30 -pix_fmt yuv420p -c:a aac -b:a 192k assets/footage.mp4
