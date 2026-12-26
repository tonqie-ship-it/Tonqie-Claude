#!/bin/bash
# thumbs.sh <video siap> <folder storyboard>: bingkai untuk halaman storyboard
i=0; for row in "1 3.5 9" "13.5 17.3 20.5" "23.4 28.4 31.6" "34.5 39.5 47" "50.3 53.7 57.2" "65.9 68.3 76"; do i=$((i+1)); j=0
for t in $row; do j=$((j+1)); ffmpeg -v error -y -ss $t -i "$1" -frames:v 1 -vf scale=360:-1 -q:v 4 "$2/s$i-$j.jpg" </dev/null; done; done
