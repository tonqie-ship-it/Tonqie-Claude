# Tuala Mandi 6 (style telekung)

TikTok affiliate edit, 47 s, cut by the user herself: her cuts and voice are kept; only motion text, transitions at her cuts, the grade, soft music and the quiet soft SFX set are added. Every line on screen is something she says.

Rebuild:
```
python3 -I tools/sfx.py . <hyperframes>/dist/skills/media-use/audio/assets/sfx
tools/cut.sh            # needs the source clip (path at the top of the script)
python3 -I tools/build.py .
python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
tools/grade.sh          # re-run after every build.py
npx --yes hyperframes@0.10.43 check
```
Footage, music and renders are gitignored.
