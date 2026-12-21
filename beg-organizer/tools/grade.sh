#!/bin/bash
# Re-apply after every tools/build.py run. Skill's product/soft-light grade, no warm shift: the sunlit floor is already warm
# and the maroon must stay true; highlights pulled down a little for the sun stripes (more turned the floor olive).
cd "$(dirname "$0")/.." || exit 1
npx --yes hyperframes@0.10.43 media-treatment --apply --selector 'video' --grading '{"adjust":{"exposure":0.03,"contrast":0.06,"highlights":-0.18,"shadows":0.05,"blacks":-0.02,"temperature":-0.04,"tint":0.0,"vibrance":0.03,"saturation":-0.02},"details":{"vignette":0.12,"grain":0.04}}' >/dev/null
grep -c data-color-grading index.html
