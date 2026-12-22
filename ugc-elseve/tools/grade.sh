#!/usr/bin/env bash
# Apply colour grade + lighting to every <video> in a project through HyperFrames media-treatment.
# usage: tools/grade.sh <project_dir> <deal|pain>
set -euo pipefail
cd "$1"
# reference look: dark, contrasty, crushed blacks, slightly cool, heavy vignette
AROLL='{"adjust":{"exposure":-0.04,"contrast":0.24,"highlights":-0.22,"shadows":0.06,"blacks":-0.14,"temperature":-0.03,"tint":-0.02,"vibrance":0.06,"saturation":-0.1},"details":{"vignette":0.34}}'
BROLL='{"adjust":{"exposure":0.02,"contrast":0.3,"highlights":-0.15,"shadows":-0.02,"blacks":-0.18,"temperature":-0.06,"vibrance":0.08,"saturation":-0.06},"details":{"vignette":0.4}}'
if [ "${2:-}" = "tuala" ] || [ "${2:-}" = "rak" ] || [ "${2:-}" = "karpet-v1" ] || [ "${2:-}" = "karpet-v2" ]; then
  # bright white room: keep it clean, add depth + gentle vignette, protect the white wall
  AROLL='{"adjust":{"exposure":-0.03,"contrast":0.2,"highlights":-0.25,"shadows":0.04,"blacks":-0.1,"temperature":-0.02,"vibrance":0.08,"saturation":0.02},"details":{"vignette":0.3}}'
  BROLL='{"adjust":{"exposure":0.0,"contrast":0.24,"highlights":-0.2,"blacks":-0.12,"temperature":-0.02,"vibrance":0.1},"details":{"vignette":0.32}}'
fi
for id in $(grep -o 'video id="v-[^"]*"' index.html | cut -d'"' -f2); do
  case "$id" in v-a*|v-b[0-9]*) G="$AROLL" ;; *) G="$BROLL" ;; esac
  hyperframes media-treatment --selector "#$id" --grading "$G" --apply --json | grep -q '"ok": true' && echo "graded $id"
done
