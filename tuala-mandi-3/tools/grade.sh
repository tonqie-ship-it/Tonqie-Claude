#!/bin/bash
# Re-apply after every tools/build.py run. Outdoor talking grade from the skill, warm shift lowered so pink/teal stay true.
cd "$(dirname "$0")/.." && npx --yes hyperframes@0.10.43 media-treatment --selector 'video' --apply --grading '{"adjust":{"exposure":0.04,"contrast":0.08,"highlights":-0.3,"shadows":0.06,"blacks":-0.04,"temperature":0.05,"tint":0.02,"vibrance":0.05,"saturation":-0.03},"wheels":{"shadows":{"hue":220,"amount":0.03,"level":0},"highlights":{"hue":40,"amount":0.05,"level":0}},"details":{"vignette":0.12,"grain":0.04}}'
