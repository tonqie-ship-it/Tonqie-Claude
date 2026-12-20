# Tuala Mandi 4: style telekung + b-roll demo, HyperFrames

Versi keempat shoot tuala mandi. Talking head dari `1218.mp4`; footage folder Drive (`1216 (1).mp4` demo serap air,
DJI tuala atas kereta) jadi b-roll penuh skrin dan overlay PiP. Hook demo air dulu, lepas tu masalah → spec → promo → CTA. 44.1 s.

- `tools/cut.sh`: potong semua klip (laluan sumber dalam skrip) ke `assets/footage/` (tidak di-commit).
- `tools/build.py`: jana `index.html` (A-roll, B-roll, PiP, kamera, flash, SFX, muzik lane 9).
- `tools/overlays.py`: jana `compositions/overlays.html` (hook, tajuk, pill, label PiP; saiz kecil, band bawah atas garis 1248 px).
- `tools/grade.sh`: grade outdoor untuk talking + kereta, grade demo (sejuk sikit) untuk klip meja. **Jalankan selepas build.py.**
- `EDL.md`: senarai potongan.
- Muzik: MusicGen seed 11 yang sama dengan tuala-mandi-3, di-loop ke 44.5 s → `assets/bgm/track.wav` (tidak di-commit).

```
tools/cut.sh
python3 -I tools/build.py .
python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
tools/grade.sh
npx hyperframes@0.10.43 check
npx hyperframes@0.10.43 render --quality draft -o renders/preview.mp4
```
