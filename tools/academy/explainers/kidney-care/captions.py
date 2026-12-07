"""Write <out>.en.vtt, <out>-transcript.txt and <out>-transcript.json from /tmp/kidney-care/timeline.json and part_scn.js.
Usage: python3 captions.py /path/to/videos/kidney-care/kidney-care-finder-explainer"""
import json, re, sys, textwrap, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]
TL = json.load(open('/tmp/kidney-care/timeline.json')); fps = TL['fps']
titles = re.findall(r"title:'([^']+)'", open(os.path.join(HERE, 'part_scn.js')).read())
def ts(t): h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60; return f'{h:02d}:{m:02d}:{s:06.3f}'
start = 0.0; scenes = []
for i, sc in enumerate(TL['scenes']):
    a = start + sc['lead']; b = a + sc['speech']
    scenes.append(dict(scene=i + 1, title=titles[i], start=round(a, 3), end=round(b, 3), text=sc['text']))
    start += sc['frames'] / fps
vtt = ['WEBVTT', '', 'NOTE Complete-scene cues timed to known narration WAV speech intervals; no word alignment.', '']
for s in scenes:
    vtt += [str(s['scene']), f"{ts(s['start'])} --> {ts(s['end'])}"] + textwrap.wrap(s['text'], 60) + ['']
open(OUT + '.en.vtt', 'w').write('\n'.join(vtt))
open(OUT + '-transcript.txt', 'w').write('\n\n'.join(f"{s['scene']}. {s['title']}\n{s['text']}" for s in scenes) + '\n')
json.dump(dict(duration_seconds=round(start, 1), scenes=scenes), open(OUT + '-transcript.json', 'w'), indent=2)
print(len(scenes), 'cues,', round(start, 1), 's')
