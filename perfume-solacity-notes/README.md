# Perfume Solacity Dusk Anchor: top, middle and base note (68.6 s)

Soft aesthetic ("telekung") edit of a 4K clip that was already cut, with product b-roll from three DJI clips. Cuts, length and voice are unchanged.

- `tools/compose.sh <4K clip> <b-roll folder> <main4k.mp4>`: b-roll, zooms, transitions, grade (2160x3840) and a 1080p copy for checks
- `tools/build.py`, `tools/overlays.py`: `index.html` (audio) and the text layer
- `tools/music.sh <raw wav>`: music bed (MusicGen: non-commercial licence); `tools/mix.py index.html <mix.wav>`
- `tools/render4k.sh <main4k.mp4> <mix.wav> <no-music mix.wav>`: both 4K versions and a small preview
- `tools/thumb.py`, `thumbnail/`: cover at 2160x3840, closed mouth, same light and sharpness as the video
