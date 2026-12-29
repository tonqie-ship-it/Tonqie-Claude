#!/bin/bash
# Re-apply after every tools/build.py run. Soft outdoor grade: highlights pulled for the bright sky, pinks and mint kept true, light vignette and grain.
cd "$(dirname "$0")/.." || exit 1
npx --yes hyperframes@0.10.43 media-treatment --apply --selector 'video' --grading '{"adjust":{"exposure":0.03,"contrast":0.07,"highlights":-0.25,"shadows":0.05,"blacks":-0.03,"temperature":0.0,"tint":0.0,"vibrance":0.04,"saturation":-0.02},"details":{"vignette":0.1,"grain":0.03}}' >/dev/null
grep -c data-color-grading index.html
# Talking-head shots only: a gentle lift on mid-dark skin tones (softens the shadows under the eyes, user: "filter bawah mata bagi natural sikit").
# Wide soft keys and a small lift so it stays natural; luma floor at 0.32 keeps the dark wooden blinds out of the key.
SK='{"secondaries":[{"key":{"hue":{"center":22,"range":16,"softness":30},"saturation":{"min":0.15,"max":0.6,"softness":0.2},"luma":{"min":0.32,"max":0.62,"softness":0.22}},"correction":{"luma":0.07,"saturation":-0.05}}]}'
for v in c01_hook c02_masak c08_pesan c09_cta; do npx --yes hyperframes@0.10.43 media-treatment --apply --selector "#v-$v" --grading "$SK" >/dev/null; done
grep -c '&quot;secondaries&quot;:\[{' index.html
