# Beg Organizer (style telekung)

TikTok affiliate edit, 35.5 s, music only (the source has no voice). Text covers only what is visible in the footage.

Rebuild:
```
tools/cut.sh            # needs assets/footage/src.MOV
python3 -I tools/build.py .
python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
tools/grade.sh          # re-run after every build.py
npx --yes hyperframes@0.10.43 check
```
Footage, music and renders are gitignored.
