#!/bin/bash
# Vertical 9:16 Reels cut of the Cibus explainer (Dec 13 2026). Run after ./make.sh (needs /tmp/cibus img/, timeline.json, voice.wav).
# Usage: ./reel.sh [html|still SPEC...|render|final]. Outputs /tmp/cibus/cibus-reel-full.mp4 (whole video) and cibus-reel-60s.mp4 (short cut).
set -e
HERE=$(cd "$(dirname "$0")" && pwd); D=/tmp/cibus; cd "$D"; step=${1:-all}
SHORT="0 1 3 4 5 7 14"   # opening, targets, barcode, answer, kidney numbers, NOVA, ending (~58 s)
if [ $step = all -o $step = html ]; then
  { echo '<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#000}canvas{display:block;width:1080px;height:1920px}</style></head><body><canvas id="c" width="1080" height="1920"></canvas><script>';
    echo "var META = $(cat img/meta.json);"; cat "$HERE/anim.js"; cat "$HERE/reel.js"; echo '</script></body></html>'; } > anim-reel.html; fi
if [ $step = all -o $step = render ]; then python3 "$HERE/render_reel.py"; fi
if [ $step = all -o $step = final ]; then
  python3 - "$SHORT" <<'PY'
import json, sys, subprocess
TL = json.load(open('timeline.json')); short = [int(a) for a in sys.argv[1].split()]
n = len(TL['scenes']); starts = [0]
for s in TL['scenes']: starts.append(starts[-1] + s['frames'])
open('reel/full.txt', 'w').write(''.join(f"file 'scene{i}.mp4'\n" for i in range(n)))
open('reel/short.txt', 'w').write(''.join(f"file 'scene{i}.mp4'\n" for i in short))
# audio for the short cut: the same per-line slices of voice.wav
parts = []
for k, i in enumerate(short):
    a, b = starts[i] / 30, starts[i + 1] / 30
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'voice.wav', '-ss', f'{a:.4f}', '-to', f'{b:.4f}', '-c:a', 'pcm_s16le', f'reel/a{k}.wav'], check=True); parts.append(f"file 'a{k}.wav'\n")
open('reel/audio.txt', 'w').write(''.join(parts))
PY
  ffmpeg -y -loglevel error -f concat -safe 0 -i reel/audio.txt -c copy reel/short.wav
  for cut in full short; do
    ffmpeg -y -loglevel error -f concat -safe 0 -i reel/$cut.txt -c copy reel/silent-$cut.mp4
    a=voice.wav; [ $cut = short ] && a=reel/short.wav
    o=cibus-reel-full; [ $cut = short ] && o=cibus-reel-60s
    ffmpeg -y -loglevel error -i reel/silent-$cut.mp4 -i $a -map 0:v -map 1:a -af "loudnorm=I=-14:TP=-1.5:LRA=11" \
      -c:v libx264 -preset slow -crf 19 -profile:v high -pix_fmt yuv420p -r 30 -c:a aac -b:a 160k -ar 48000 -ac 2 -movflags +faststart -shortest $o.mp4
    ffprobe -v error -show_entries format=duration -of csv=p=0 $o.mp4
  done; fi
