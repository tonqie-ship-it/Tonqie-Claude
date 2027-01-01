# tuala-coral

TikTok affiliate video for a coral fleece bath towel (70 x 140 cm), soft aesthetic ("style telekung") edit from five talking takes:
an absorbency test in the rain as the hook, then size and fit, tips, promo and CTA. No colour grade: the original colours of the files.

Rebuild:
```
tools/cut.sh                       # needs the source clips (paths in the script)
python3 -I tools/build.py . && python3 -I tools/overlays.py . ../.claude/skills/tiktok-affiliate-edit/templates/overlays_aesthetic.html
npx --yes hyperframes@0.10.43 check
```
See EDL.md for every cut. tools/grade.sh only confirms there is no grade. Thumbnail: thumbnail/ (frame v1 7.15 s, card v4 3.3 s wet hand), exported to ../thumbnail-tuala-coral.png.
