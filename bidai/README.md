# Bidai / Timber Blinds (style telekung)

TikTok affiliate edit, 70 s, talking head with her own voice and soft music under it. Every line on screen is something she says.

Rebuild:
```
tools/cut.sh            # needs the six source clips (path at the top of the script)
python3 -I tools/build.py .
python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
tools/grade.sh          # re-run after every build.py
npx --yes hyperframes@0.10.43 check
```
Footage, music and renders are gitignored.
