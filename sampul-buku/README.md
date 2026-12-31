# sampul-buku

TikTok affiliate video for school book covers (3 sizes, adhesive), soft aesthetic ("style telekung") edit over footage that arrives already cut.

Rebuild:
```
tools/cut.sh                       # needs the source clip (path in the script)
python3 -I tools/build.py . && python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
tools/grade.sh                     # always after build.py
npx --yes hyperframes@0.10.43 check
```
See EDL.md for every cut.
