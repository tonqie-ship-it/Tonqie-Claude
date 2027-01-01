# telekung-travel

TikTok affiliate video for a travel telekung packed in a small quilted pouch (label "HIQMAH TELEKUNG"), soft aesthetic ("style telekung")
edit from twelve short takes. No colour grade: the original colours of the files.

Rebuild:
```
tools/cut.sh                       # needs the source clips (paths in the script)
python3 -I tools/plan.py           # timeline + pills from the cut list
python3 -I tools/build.py . && python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
npx --yes hyperframes@0.10.43 check
```
See EDL.md for every cut. tools/grade.sh only confirms there is no grade.
