#!/bin/bash
# final.sh <dir> <timeline> <voice.wav> <scene prefix> <out base> <LUFS>: concat scenes + voice, loudnorm, H.264/AAC, poster
set -e; cd "$1"; n=$(python3 -c "import json;print(len(json.load(open('$2'))['scenes']))")
: > list.txt; for i in $(seq 0 $((n-1))); do echo "file '$4$i.mp4'" >> list.txt; done
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy silent.mp4
ffmpeg -y -loglevel error -i silent.mp4 -i "$3" -map 0:v -map 1:a -af "loudnorm=I=$6:TP=-1.5:LRA=11" \
  -c:v libx264 -preset slow -crf 19 -profile:v high -pix_fmt yuv420p -r 30 -c:a aac -b:a 160k -ar 48000 -ac 2 -movflags +faststart -shortest "$5.mp4"
ffmpeg -y -loglevel error -ss 4.6 -i "$5.mp4" -frames:v 1 -q:v 3 "$5.jpg"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$5.mp4"
