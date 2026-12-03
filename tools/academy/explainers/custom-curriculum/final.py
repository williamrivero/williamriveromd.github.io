"""Concatenate rendered scenes, attach voice/captions, and write site media."""
from pathlib import Path
import os,json,subprocess
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[3];TMP=Path(os.environ.get('RCM_RENDER_DIR','/Volumes/Lexar/tmp/custom-curriculum-explainer'));FF='/opt/homebrew/bin/ffmpeg'
TL=json.loads((HERE/'timeline.json').read_text());out=ROOT/'videos/academy/custom-curriculum-explainer.mp4';out.parent.mkdir(exist_ok=True,parents=True)
(TMP/'concat.txt').write_text('\n'.join("file '"+str(TMP/f'scene{i}.mp4')+"'" for i in range(len(TL['scenes'])))+'\n')
subprocess.run([FF,'-y','-loglevel','error','-f','concat','-safe','0','-i',str(TMP/'concat.txt'),'-i',str(HERE/'voice.wav'),'-i',str(HERE/'captions.vtt'),'-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-af','volume=0.8','-c:a','aac','-b:a','128k','-c:s','mov_text','-metadata:s:s:0','language=eng','-metadata','title=Custom Curriculum Builder: Create a Learning Path for Your Team','-movflags','+faststart',str(out)],check=True,timeout=120)
# Poster: final selection, with all seven modules and the real 287-minute total.
t=next(sum(s['frames'] for s in TL['scenes'][:i])/30+12.3 for i in [3])
subprocess.run([FF,'-y','-loglevel','error','-ss',str(t),'-i',str(out),'-frames:v','1','-q:v','2',str(out.with_suffix('.jpg'))],check=True,timeout=30)
print(out)
