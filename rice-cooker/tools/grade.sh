#!/bin/bash
# No colour grade on this video: the user asked for the original colours of the files ("ikut color original file").
# tools/build.py writes index.html without any grade, so nothing to apply. Left in place so the rebuild steps stay the same.
cd "$(dirname "$0")/.." || exit 1
grep -c data-color-grading index.html || true
