# Tali Pinggang Elastik (style telekung)

TikTok affiliate edit, 56 s (asked for 50 s or more), talking head + close-ups with her own voice, soft music and the quiet soft SFX set. Every line on screen is something she says.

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
