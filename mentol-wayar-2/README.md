# mentol-wayar-2

Second TikTok affiliate video for the bulb + 7 m wire set, soft aesthetic ("style telekung") edit: talking head with B-roll from a second clip.

Rebuild:
```
tools/cut.sh                       # needs the two source clips (paths in the script)
python3 -I tools/build.py . && python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
tools/grade.sh                     # always after build.py
npx --yes hyperframes@0.10.43 check
```
See EDL.md for every cut.
