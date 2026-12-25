#!/bin/bash
# Re-apply after every tools/build.py run. Two looks: the living room (lifted a little, clean skin, white balance slightly cool: user, "terlalu warm, kasi white balance nak cool sikit") and the close-ups
# (black strap kept true black, shadows opened so the weave shows). Both share the same light vignette and grain.
cd "$(dirname "$0")/.." || exit 1
g() { npx --yes hyperframes@0.10.43 media-treatment --apply --selector "$1" --grading "$2" >/dev/null || echo "FAILED $1"; }
ROOM='{"adjust":{"exposure":0.05,"contrast":0.09,"highlights":-0.25,"shadows":0.05,"blacks":-0.04,"temperature":-0.5,"tint":0.06,"vibrance":0.02,"saturation":0.0},"details":{"vignette":0.12,"grain":0.03}}'
CLOSE='{"adjust":{"exposure":0.1,"contrast":0.1,"highlights":-0.2,"shadows":0.1,"blacks":-0.03,"temperature":-0.46,"tint":0.02,"vibrance":0.0,"saturation":-0.04},"details":{"vignette":0.12,"grain":0.03}}'
for c in c01_hook c02_ketat c03_elastik c04_harian c07_cta; do g "#v-$c" "$ROOM"; done
for c in c05_woven c06_saiz; do g "#v-$c" "$CLOSE"; done
echo "graded $(grep -c data-color-grading index.html) of $(grep -c '<video ' index.html)"
