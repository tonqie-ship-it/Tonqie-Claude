# Plastic Steel Mud (gam sinki / mozek), 56.4 s, style telekung

Seven Drive clips (3K talking shots, 464-720 px kitchen demo), not cut beforehand. Order: masalah, produk, repeat order, isi set, cara guna, bila guna, jimat, promo, beg kuning (suara saja), ajak grab, combo.

- `tools/cut.py <clips> <upscaled demo> <cut.mp4>`: the cut at 4K; with `voice` as last word it writes the voice track (every piece at the same level)
- `tools/grade.py`: LUTs for the kitchen b-roll only; the talking footage keeps its original colour (asked for by the user)
- `tools/compose.sh <cut.mp4> - <main4k.mp4>`: slow pushes, transitions, grade, detail
- `tools/build.py .` and `tools/overlays.py . <template>`: sounds and text (all inside the area TikTok shows)
- `tools/music.sh <raw wav>`: music bed (MusicGen: non-commercial licence); `tools/mix.py index.html <mix.wav>`
- `tools/render4k.sh <main4k.mp4> <mix.wav> <mix without music.wav>`: 4K finals; `tools/render1080.sh` (same arguments): 1080p finals; `tools/preview.sh`: preview
- `tools/thumb.py <e.mov>` and `thumbnail/`: cover

Left out: false starts, director's chat between takes. The demo parts are upscaled (Real-ESRGAN general x4v3); send bigger demo clips for real detail.
