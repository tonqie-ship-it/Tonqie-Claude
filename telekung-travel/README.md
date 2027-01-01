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

Thumbnail (thumbnail/): frame from w12 at 7.45 s (closed-mouth smile, pouch label to camera), inset card from w04 at 7.5 s (wearing it),
"TELEKUNG TRAVEL / besar tapak tangan je!", card label "telekung satu set", chip "230 gram · nylon korea · anti terbang". No grade.
Export: `npx --yes hyperframes@0.10.43 snapshot --at 0.5 --no-end -o snap` in thumbnail/ -> ../thumbnail-telekung-travel.png
