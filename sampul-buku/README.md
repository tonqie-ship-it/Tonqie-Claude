# Sampul Buku (style telekung)

TikTok affiliate edit, 54 s, cut by the user: the cuts and voice are kept; only motion text, transitions at the cuts, the grade, soft music and
the quiet soft SFX set are added. Every line on screen follows what she says.

Rebuild:
```
python3 -I tools/sfx.py . <hyperframes>/dist/skills/media-use/audio/assets/sfx
tools/cut.sh <source clip>
python3 -I tools/broll.py <b-roll clip> .
tools/music.sh <raw MusicGen wav>
python3 -I tools/build.py .
python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
tools/grade.sh          # re-run after every build.py
npx --yes hyperframes@0.10.43 check
```
Footage, voice, music and renders are gitignored.
