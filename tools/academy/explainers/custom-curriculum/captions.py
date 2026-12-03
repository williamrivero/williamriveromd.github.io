"""Use the house sentence-based caption timing, identical to part_caption.js."""
from pathlib import Path
import json,re
p=Path(__file__).resolve().parent;tl=json.loads((p/'timeline.json').read_text());start=0;cues=[]
def stamp(t):
 ms=round(t*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02}.{ms%1000:03}'
for sc in tl['scenes']:
 sentences=re.findall(r'[^.!?]+[.!?]+',sc['text']) or [sc['text']];total=sum(map(len,sentences));acc=0
 for s in sentences:
  a=start+sc['lead']+sc['speech']*acc/total;acc+=len(s);b=start+sc['lead']+sc['speech']*acc/total
  cues.append(f'{stamp(a)} --> {stamp(b)}\n{s.strip()}')
 start+=sc['frames']/tl['fps']
(p/'captions.vtt').write_text('WEBVTT\n\n'+'\n\n'.join(cues)+'\n')
(p/'transcript.txt').write_text('Custom Curriculum Builder: Create a Learning Path for Your Team\n\n'+'\n\n'.join(s['text'] for s in tl['scenes'])+'\n')
