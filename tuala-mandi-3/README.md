# Tuala Mandi 3: style telekung (aesthetic), HyperFrames

Versi ketiga daripada shoot tuala mandi (pink + hijau), dari `1218.mp4`. Beza dengan `tuala-mandi-2`:
hook masalah dulu ("TUALA KORANG / dah lusuh?"), spec di tengah, promo + CTA di hujung. 43.3 s.

- `index.html`: timeline (jump cut, push/snap kamera, flash hangat, SFX lembut, muzik lane 9). Jana dengan `tools/build.py`.
- `compositions/overlays.html`: hook, tajuk Great Vibes, pill spec. Jana dengan `tools/overlays.py`.
- `tools/grade.sh`: colour grade semua video (outdoor talking, warm shift dikurangkan supaya pink/hijau kekal). **Jalankan semula selepas build.py.**
- `EDL.md`: senarai potongan (masa sumber ↔ output).
- Muzik: MusicGen (`musicgen-small`, seed 11), di-loop + `loudnorm I=-15` → `assets/bgm/track.wav` (tidak di-commit).

Footage tidak di-commit. Buat semula klip dari `1218.mp4` mengikut EDL (1080x1920, 30 fps, CRF 18, rantai audio skill), kemudian:

```
python3 -I tools/build.py .
python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
tools/grade.sh
npx hyperframes@0.10.43 check
npx hyperframes@0.10.43 render --quality draft -o renders/preview.mp4
```
