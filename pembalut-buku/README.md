# Pembalut buku sekolah (77.6 s)

Soft aesthetic ("telekung") edit of a 4K clip that was already cut, with its own b-roll and listing picture. Cuts, length and voice are unchanged.

- `tools/compose.sh <4K clip> - <main4k.mp4>`: zooms, transitions, grade and detail at 2160x3840, plus a 1080p copy for checks
- `tools/cover_name.json`: where the handwritten name and class on the exercise book are, frame by frame; `compose.py` wipes them
- `tools/build.py`, `tools/overlays.py`: `index.html` (audio) and the text layer (`PLACES` = where the text sits per section)
- `tools/music.sh <raw wav>`: music bed (MusicGen: non-commercial licence); `tools/mix.py index.html <mix.wav>`
- `tools/render4k.sh <main4k.mp4> <mix.wav> <no-music mix.wav>`: both 4K versions and a 1080p preview
- `tools/thumb.py`, `thumbnail/`: cover at 2160x3840, closed mouth
- `tools/grade.py` -> `tools/cool.cube`: white balance and colour, applied in `render4k.sh`
