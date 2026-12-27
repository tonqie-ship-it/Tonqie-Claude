# Cadar KUN 2: "Jangan tersalah pilih set cadar KUN!" (57 s)

Soft aesthetic ("telekung") edit of a clip that was already cut. The cuts, length and voice are unchanged.

- `tools/compose.sh <clip>`: zooms, transitions and grade -> `assets/footage/main.mp4`
- `tools/build.py`, `tools/overlays.py`: `index.html` (audio and picture) and the text layer
- `tools/music.sh <raw wav>`: music bed (MusicGen: non-commercial licence)
- `tools/mix.py index.html <mix.wav>`, then `tools/render.sh <mix.wav>`: 1080x1920 master and a small preview
- 4K: `tools/compose.sh <4K clip> <main4k.mp4>`, then `tools/render4k.sh <main4k.mp4> <mix.wav> <no-music mix.wav>`. Use the clip from Google Drive: clips attached in chat arrive as 720x1280 at 2.5 Mbps
- `thumbnail/`: cover (closed mouth, eyes open)
