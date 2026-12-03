"""Decode the entire final video and make timestamped review sheets, without loose frames."""
from pathlib import Path
import json,subprocess
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[3];TMP=Path('/Volumes/Lexar/tmp/custom-curriculum-explainer');FF='/opt/homebrew/bin/ffmpeg';video=ROOT/'videos/academy/custom-curriculum-explainer.mp4'
subprocess.run([FF,'-v','error','-i',str(video),'-f','null','-'],check=True,timeout=180)
pipe=subprocess.Popen([FF,'-v','error','-i',str(video),'-vf','fps=1/2,scale=426:240','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',16);frames=[];size=426*240*3
try:
 while True:
  raw=pipe.stdout.read(size)
  if not raw:break
  assert len(raw)==size;frames.append(Image.frombytes('RGB',(426,240),raw))
 assert pipe.wait(timeout=30)==0
finally:
 if pipe.poll() is None:pipe.terminate();pipe.wait(timeout=10)
for start in range(0,len(frames),15):
 board=Image.new('RGB',(1278,1320),'#eff3f1');d=ImageDraw.Draw(board)
 for n,im in enumerate(frames[start:start+15]):
  X=(n%3)*426;Y=(n//3)*264;board.paste(im,(X,Y));t=(start+n)*2;d.text((X+8,Y+242),f'{t//60:02}:{t%60:02}',font=font,fill='#1b2f55')
 board.save(TMP/f'review-sheet-{start//15+1}.jpg',quality=92)
print('Complete decode passed;',len(frames),'sampled frames across full video.')
