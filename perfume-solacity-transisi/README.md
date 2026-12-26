# Perfume Solacity Dusk Anchor: transitions only

The user cut this video (77.8 s, 720x1280) and asked for suitable transitions. The cuts, length, colour and voice are unchanged; a quiet swish sits under
the bigger moves. Output is 1080x1920.

| Time | From / to | Transition |
|---|---|---|
| 5.93 | hook → "saya cakap wangi gila" | zoom in |
| 14.73 | talking → product shot | slide left |
| 25.30 | product shot → "Solacity Dusk Anchor ni" | slide right |
| 32.53 | bottle close-up → "karakter dia" | zoom out |
| 40.27 | → top notes | soft blur dissolve, like a spray |
| 45.63 | "mula-mula" → "lama-lama" | soft blur dissolve, no sound |
| 50.30 | → bottle close-up, "jenis EDP" | zoom in |
| 57.70 | → "lagi satu" | slide up |
| 63.50 | → two free 3 ml | small zoom in |
| 66.23 | → call to action | neutral light sweep |

`python3 -I tools/transitions.py <source clip> . renders/perfume-solacity-transisi.mp4` (renders are gitignored)

## Text layer (style telekung)
Added after the user asked for the usual text: hook "KESIAN ABANG-ABANG / selalu tertipu!", title "Solacity Dusk Anchor", 21 lines that follow what she says,
soft SFX and music. Colour stays as filmed.
```
python3 -I tools/build.py .
python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
tools/music.sh <raw MusicGen wav>
tools/render.sh
python3 -I tools/mix.py index.html mix.wav   # then mux with renders/video.mp4
```
