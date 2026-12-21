#!/bin/bash
# Kidney Kitchen explainer + two Reels (Dec 21 2026). Needs piper + Lessac (en-us-lessac-medium.onnx from the rhasspy/piper
# v0.0.2 GitHub release) at $VOICE, ffmpeg, numpy, Playwright + Chrome, the site at http://localhost:8765 for capture.
# Usage: ./make.sh capture | ./make.sh <main|reel|reel2> [voice|anim|render|final]   (no step = all steps for that cut)
set -e
HERE=$(cd "$(dirname "$0")" && pwd); K=/tmp/kkx; REPO=$(cd "$HERE/../../../.." && pwd)
VOICE=${VOICE:-/tmp/voice/en-us-lessac-medium.onnx}
if [ "$1" = capture ]; then mkdir -p $K/img; python3 "$HERE/capture.py" $K/img
  for f in logo:rcm-primary-color logo-h:rcm-horizontal-reverse; do s="$REPO/brand/care-loop-v2/master/${f#*:}.svg"; vb=$(grep -o 'viewBox="0 0 [0-9.]* [0-9.]*"' "$s" | head -1 | tr -d '"' | cut -d' ' -f3,4)
    sed "0,/<svg /s//<svg width=\"${vb% *}\" height=\"${vb#* }\" /" "$s" > "$K/img/${f%%:*}.svg"; done; exit; fi
V=$1; step=${2:-all}; D=$K/$V; mkdir -p "$D" "$REPO/videos/tools"; cd "$D"; ln -sfn $K/img img
case $V in main) SCRIPT=script.txt; OUT=$REPO/videos/tools/kidney-kitchen-explainer; FS=26;;
  reel) SCRIPT=script-reel.txt; OUT=$REPO/videos/tools/kidney-kitchen-reel; FS=28;;
  reel2) SCRIPT=script-reel2.txt; OUT=$REPO/videos/tools/kidney-kitchen-reel-captions; FS=28;; esac
if [ $step = all -o $step = voice ]; then
  cp "$HERE/$SCRIPT" script.txt; cp "$HERE/tl.py" .; rm -f s*.wav; i=0
  while IFS= read -r l; do i=$((i+1)); echo "$l" | piper -m "$VOICE" --length-scale 1.0 --noise-scale 0.33 --noise-w-scale 0.4 -f s$i.wav 2>/dev/null; done < script.txt
  python3 tl.py; fi
if [ $step = all -o $step = anim ]; then
  { cat "$HERE"/part_head.js; echo "var META = $(cat img/meta.json);"; cat "$HERE"/part_guide.js "$HERE"/part_caption.js "$HERE"/part_helpers.js "$HERE"/part_shots.js "$HERE"/part_scenes.js "$HERE"/tail.js; } > anim.html; fi
if [ $step = all -o $step = render ]; then python3 "$HERE/render.py" $V; fi
if [ $step = all -o $step = final ]; then
  n=$(python3 -c "import json;print(len(json.load(open('timeline.json'))['scenes']))")
  : > list.txt; for i in $(seq 0 $((n-1))); do echo "file 'scene$i.mp4'" >> list.txt; done
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy silent.mp4
  AUD=voice.wav
  if [ $V = reel2 ]; then  # original synthesized music bed, ducked under the voice
    dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 silent.mp4); python3 "$HERE/music.py" music.wav "$dur"
    ffmpeg -y -loglevel error -i voice.wav -i music.wav -filter_complex "[0:a]asplit[v][sc];[1:a]volume=0.07[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[v][md]amix=inputs=2:duration=longest:normalize=0[a]" -map "[a]" mix.wav
    AUD=mix.wav; fi
  ffmpeg -y -loglevel error -i silent.mp4 -i $AUD -map 0:v -map 1:a \
    -vf "drawtext=text='© renalcarematters.com':x=w-tw-30:y=10:fontsize=$FS:fontcolor=white@0.9:box=1:boxcolor=0x1f3864@0.55:boxborderw=8" \
    -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -c:a aac -b:a 128k -af loudnorm=I=-16:TP=-1.5 -movflags +faststart -shortest "$OUT.mp4"
  # Cloudflare Pages refuses any file over 25 MiB: re-encode two-pass to about 22 MB when needed
  if [ $(stat -c %s "$OUT.mp4") -gt 23000000 ]; then
    d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT.mp4"); vb=$(python3 -c "print(int(22e6*8/$d/1000)-110)")
    ffmpeg -y -loglevel error -i "$OUT.mp4" -c:v libx264 -preset slow -b:v ${vb}k -pass 1 -passlogfile p2 -an -f null /dev/null
    ffmpeg -y -loglevel error -i "$OUT.mp4" -c:v libx264 -preset slow -b:v ${vb}k -pass 2 -passlogfile p2 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart small.mp4
    mv small.mp4 "$OUT.mp4"; rm -f p2*; fi
  ffmpeg -y -loglevel error -ss 2.5 -i "$OUT.mp4" -frames:v 1 -q:v 3 "$OUT.jpg"
  ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT.mp4"; fi
