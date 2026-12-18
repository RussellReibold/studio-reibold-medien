#!/bin/bash
n=$1; W=$2; H=$3; D=$4
[ -f /tmp/bv/out/$n.mp4 ] && exit 0
node /tmp/bv/rv2.js /tmp/bv/$n.html /tmp/bv/fr-$n $W $H 25 $D || exit 1
ffmpeg -y -loglevel error -framerate 25 -i /tmp/bv/fr-$n/f%04d.jpg -i /tmp/bv/pad.m4a -t $D -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -af "afade=t=out:st=$((D-3)):d=3" -c:a aac -b:a 128k -shortest -movflags +faststart /tmp/bv/out/$n.mp4 && rm -rf /tmp/bv/fr-$n && echo done $n
