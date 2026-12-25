#!/bin/bash
# Re-apply after every tools/build.py run. Two looks: the living room (slightly lifted, a touch warm, white bulb kept white) and the night shots
# (deeper contrast and calmer highlights, so the dark stays dark and the lamp reads as bright). Both share the same light vignette and grain.
cd "$(dirname "$0")/.." || exit 1
g() { npx --yes hyperframes@0.10.43 media-treatment --apply --selector "$1" --grading "$2" >/dev/null || echo "FAILED $1"; }
ROOM='{"adjust":{"exposure":0.05,"contrast":0.09,"highlights":-0.22,"shadows":0.05,"blacks":-0.04,"temperature":0.04,"tint":0.03,"vibrance":0.08,"saturation":0.0},"wheels":{"highlights":{"hue":38,"amount":0.03,"level":0}},"details":{"vignette":0.12,"grain":0.03}}'
NIGHT='{"adjust":{"exposure":0.05,"contrast":0.12,"highlights":-0.3,"shadows":0.06,"blacks":-0.05,"temperature":0.03,"tint":0.0,"vibrance":0.1,"saturation":0.0},"wheels":{"shadows":{"hue":215,"amount":0.03,"level":0},"highlights":{"hue":38,"amount":0.03,"level":0}},"details":{"vignette":0.14,"grain":0.03}}'
for c in c01_hook c02_kos c08_consider c09_siap c10_watt c11_murah; do g "#v-$c" "$ROOM"; done
for c in c03_gelap c04_kandang c05_7meter c06_suis c07_nyala; do g "#v-$c" "$NIGHT"; done
echo "graded $(grep -c data-color-grading index.html) of $(grep -c '<video ' index.html)"
