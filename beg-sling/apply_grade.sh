#!/bin/bash
# Re-apply the colour grade to every video (regenerating index.html wipes it).
cd "$(dirname "$0")"
npx -y hyperframes@0.10.43 media-treatment --selector '#root video' --grading grade.json --apply 2>&1 | tail -3
