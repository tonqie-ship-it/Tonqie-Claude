# Blender Simmo 3-in-1 (58.4 s)

Soft aesthetic ("telekung") edit of a 4K clip that was already cut. Cuts, length and voice are unchanged.

- `tools/grade.py` -> `tools/look.cube`: colour (wall neutral, beige less yellow, skin and the red blender kept)
- `tools/compose.sh <4K clip> - <main4k.mp4>`: zooms, transitions, colour and detail at 2160x3840, plus a 1080p copy for checks
- `tools/voice.sh <clip>`: the clip's sound, blender noise turned down in the two blending shots
- `tools/build.py`, `tools/overlays.py`: `index.html` (audio) and the text layer (text on the blinds beside the head, off the face and the blender)
- `tools/music.sh <raw wav>`: music bed (MusicGen: non-commercial licence); `tools/mix.py index.html <mix.wav>`
- `tools/render4k.sh <main4k.mp4> <mix.wav> <no-music mix.wav>`: both 4K versions and a 1080p preview
- `tools/thumb.py`, `thumbnail/`: cover at 2160x3840, closed mouth
- `tools/landmarks.py`, `tools/undereye.sh <main4k.mp4> <landmarks.npy> <out.mp4>`: light touch-up under the eyes (asked for by the creator), before `render4k.sh`
