#!/bin/bash
# Re-apply after every tools/build.py run. One look, the living room (lifted a little, clean skin, white balance slightly cool: user, "terlalu warm, kasi white balance nak cool sikit").
# White sheets keep their edges (highlights pulled). Light vignette and grain.
cd "$(dirname "$0")/.." || exit 1
g() { npx --yes hyperframes@0.10.43 media-treatment --apply --selector "$1" --grading "$2" >/dev/null || echo "FAILED $1"; }
ROOM='{"adjust":{"exposure":0.05,"contrast":0.09,"highlights":-0.25,"shadows":0.05,"blacks":-0.04,"temperature":-0.5,"tint":0.06,"vibrance":0.02,"saturation":0.0},"details":{"vignette":0.12,"grain":0.03}}'
for c in c01_hook c02_percuma c03_buku c04_beli c05_saiz c06_guna c07_grab c08_cta; do g "#v-$c" "$ROOM"; done
BROLL='{"adjust":{"exposure":0.06,"contrast":0.06,"highlights":-0.25,"shadows":0.08,"blacks":-0.02,"temperature":-0.25,"tint":0.03,"vibrance":0.04},"details":{"vignette":0.12,"grain":0.03}}'
for c in b1_buku b2_kecil b3_sederhana b4_besar b5_cabut b6_tekan b7_tampal b8_siap b9_sampul; do g "#v-$c" "$BROLL"; done
echo "graded $(grep -c data-color-grading index.html) of $(grep -c '<video ' index.html)"
