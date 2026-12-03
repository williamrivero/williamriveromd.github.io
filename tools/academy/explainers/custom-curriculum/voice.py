"""Synthesize approved scene lines with the established Lessac voice, on the external drive."""
from pathlib import Path
import os,subprocess
ROOT=Path(__file__).resolve().parent
TMP=Path(os.environ.get('RCM_RENDER_DIR','/Volumes/Lexar/tmp/custom-curriculum-explainer'))
PIPER=TMP/'venv/bin/piper'; VOICE=TMP/'voice/en-us-lessac-medium.onnx'
for i,line in enumerate((ROOT/'script.txt').read_text().splitlines(),1):
 subprocess.run([str(PIPER),'--model',str(VOICE),'--output_file',str(TMP/f's{i}.wav')],input=line,text=True,check=True,timeout=90)
 print('Voiced',i,flush=True)
subprocess.run([str(TMP/'venv/bin/python'),str(ROOT/'tl.py')],cwd=TMP,check=True,timeout=60)
for name in ['timeline.json','voice.wav']:
 import shutil
 shutil.copy(TMP/name,ROOT/name)
