#!/bin/bash
# Cibus explainer (Dec 12 2026). Needs piper + Lessac (en-us-lessac-medium.onnx from the rhasspy/piper v0.0.2 release) at $VOICE,
# ffmpeg, Playwright + Chrome, python-barcode + Pillow (labels), and the site served at http://localhost:8765 for capture.
# Usage: ./make.sh [labels|capture|voice|anim|render|final]   (no argument = all). Work folder /tmp/cibus.
set -e
HERE=$(cd "$(dirname "$0")" && pwd); D=/tmp/cibus; REPO=$(cd "$HERE/../../../.." && pwd)
VOICE=${VOICE:-/tmp/voice/en-us-lessac-medium.onnx}; OUT=${OUT:-$D/cibus-explainer}
mkdir -p "$D/img" "$D/labels"; cd "$D"; step=${1:-all}
if [ $step = all -o $step = labels ]; then python3 "$HERE/labels/make_labels.py" "$D/labels"
  for n in panel ing bc; do ffmpeg -y -loglevel error -loop 1 -i labels/${n}_photo.jpg -t 1 -r 10 -vf "scale=720:960,format=yuv420p" labels/$n.y4m; done; fi
if [ $step = all -o $step = capture ]; then python3 "$HERE/capture.py" "$D/img" "$D/labels"; fi
if [ $step = all -o $step = voice ]; then
  cp "$HERE/script.txt" "$HERE/tl.py" .; rm -f s*.wav; i=0
  while IFS= read -r l; do i=$((i+1)); echo "$l" | piper -m "$VOICE" --length_scale 0.92 -f s$i.wav 2>/dev/null; done < script.txt
  python3 tl.py; cp timeline.json "$HERE/"; fi
if [ $step = all -o $step = anim ]; then
  cp "$REPO/brand/care-loop-v2/master/rcm-horizontal-reverse.svg" img/logo.svg; cp "$REPO/brand/care-loop-v2/apps/cibus-icon.svg" img/
  { echo '<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#000}canvas{display:block;width:1920px;height:1080px}</style></head><body><canvas id="c" width="1920" height="1080"></canvas><script>';
    echo "var META = $(cat img/meta.json);"; cat "$HERE/anim.js"; echo '</script></body></html>'; } > anim.html; fi
if [ $step = all -o $step = render ]; then (cd "$HERE" && python3 render.py); fi
if [ $step = all -o $step = final ]; then
  n=$(python3 -c "import json;print(len(json.load(open('timeline.json'))['scenes']))")
  : > list.txt; for i in $(seq 0 $((n-1))); do echo "file 'scene$i.mp4'" >> list.txt; done
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy silent.mp4
  ffmpeg -y -loglevel error -i silent.mp4 -i voice.wav -map 0:v -map 1:a -af "loudnorm=I=-16:TP=-1.5:LRA=11" \
    -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 128k -ar 48000 -movflags +faststart -shortest "$OUT.mp4"
  ffmpeg -y -loglevel error -ss 3.2 -i "$OUT.mp4" -frames:v 1 -q:v 3 "$OUT.jpg"
  ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT.mp4"; fi
