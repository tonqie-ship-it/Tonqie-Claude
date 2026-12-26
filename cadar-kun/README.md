# Cadar KUN AirySoft (72.8 s, style telekung)

The user cut this clip (720x1280, 30 fps). Cuts, length and words are unchanged. Added: transitions, a slow push per shot, light grade (less green cast, the darker
close-ups lifted so the pink matches), text that follows what she says, soft SFX, music, thumbnail.

Text position: above her head while she sits far from the camera with the packs (0-18.67 s), at the top in the flat shot of the packs (18.67-24 s, clear of the KUN labels),
then below the face.

```
tools/compose.sh <main clip>          # picture
tools/music.sh <raw MusicGen wav>
python3 -I tools/build.py .
python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
python3 -I tools/mix.py index.html mix.wav
tools/render.sh mix.wav               # renders/cadar-kun.mp4 and cadar-kun-preview.mp4
```
