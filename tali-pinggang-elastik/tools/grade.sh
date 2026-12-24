#!/bin/bash
# Re-apply after every tools/build.py run. Soft living-room grade: highlights pulled for the warm window light, no warm shift (already warm), light vignette and grain.
cd "$(dirname "$0")/.." || exit 1
npx --yes hyperframes@0.10.43 media-treatment --apply --selector 'video' --grading '{"adjust":{"exposure":0.03,"contrast":0.07,"highlights":-0.25,"shadows":0.05,"blacks":-0.03,"temperature":0.0,"tint":0.0,"vibrance":0.04,"saturation":-0.02},"details":{"vignette":0.1,"grain":0.03}}' >/dev/null
grep -c data-color-grading index.html
