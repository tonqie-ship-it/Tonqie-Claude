# rice-cooker

TikTok affiliate video for a 3 L / 4 L rice cooker, with B-roll of fish in banana leaf cooked in it, soft aesthetic ("style telekung") edit from one talking take plus a B-roll folder.

Rebuild:
```
tools/cut.sh                       # needs the source clip (path in the script)
python3 -I tools/build.py . && python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
tools/grade.sh                     # no grade on this video (original colours); kept so the steps match
npx --yes hyperframes@0.10.43 check
```
See EDL.md for every cut.
