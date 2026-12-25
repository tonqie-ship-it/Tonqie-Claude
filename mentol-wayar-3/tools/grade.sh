#!/bin/bash
# Re-apply after every tools/build.py run. The room is slightly cool (the user finds warm too warm) with highlights pulled for the lit bulb; the night
# shots stay dark with calm highlights. Both share the same light vignette and grain.
cd "$(dirname "$0")/.." || exit 1
g() { npx --yes hyperframes@0.10.43 media-treatment --apply --selector "$1" --grading "$2" >/dev/null || echo "FAILED $1"; }
ROOM='{"adjust":{"exposure":0.0,"contrast":0.09,"highlights":-0.38,"shadows":0.04,"blacks":-0.04,"temperature":-0.28,"tint":0.06,"vibrance":0.03,"saturation":0.0},"details":{"vignette":0.12,"grain":0.03}}'
NIGHT='{"adjust":{"exposure":0.06,"contrast":0.1,"highlights":-0.3,"shadows":0.08,"blacks":-0.04,"temperature":-0.05,"tint":0.02,"vibrance":0.06,"saturation":0.0},"details":{"vignette":0.12,"grain":0.03}}'
for c in c01_hook c02_set c03_outdoor c08_promo c09_watt c10_pilih c11_cta; do g "#v-$c" "$ROOM"; done
for c in c04_suis c05_wayar c06_porch c07_ternakan; do g "#v-$c" "$NIGHT"; done
echo "graded $(grep -c data-color-grading index.html) of $(grep -c '<video ' index.html)"
