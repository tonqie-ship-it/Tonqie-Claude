# Plastik sampah Sekoplas RePlus (58 s)

Soft aesthetic ("telekung") edit of a 4K clip that was already cut: "3 perkara kena tengok sebelum beli". Cuts, length and voice are unchanged.

- `tools/grade.py` -> `tools/look.cube`, `tools/look_out.cube`: neutral cabinets, shirt not yellow, skin and pack kept; the outdoor shot only lightly
- `tools/compose.sh <4K clip> - <main4k.mp4>`: zooms, transitions, colour, detail at 2160x3840 (also zooms away the thin black border of the table shots), plus a 1080p copy
- `tools/headroom.py <main4k.mp4> <main4k_v2.mp4>`: moves the picture down 170 px so the text fits above the head, inside what TikTok shows; use its result for `render4k.sh`
- `tools/voice.sh <clip>`: the clip's sound at an even level
- `tools/build.py`, `tools/overlays.py`: `index.html` (audio) and the text layer
- `tools/music.sh <raw wav>`: music bed (MusicGen: non-commercial licence); `tools/mix.py index.html <mix.wav>`
- `tools/render4k.sh <main4k.mp4> <mix.wav> <no-music mix.wav>`: both 4K versions and a 1080p preview
- `tools/thumb.py`, `thumbnail/`: cover at 2160x3840, closed mouth
