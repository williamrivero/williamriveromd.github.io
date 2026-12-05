"""Original procedural scores for Renal Arcade. No external recordings or samples."""
import argparse, math, random, wave, array
from pathlib import Path
RATE=22050
PROFILES={
 'words':{'title':'Letter Garden','bpm':78,'roots':[48,52,53,55],'melody':[24,28,31,26,28,33,31,28]},
 'knockdown':{'title':'Pocket Catapult','bpm':112,'roots':[43,48,50,43],'melody':[24,31,28,26,24,19,23,26]},
 'detective':{'title':'Quiet Clues','bpm':68,'roots':[52,55,48,47],'melody':[12,19,15,22,19,14,24,15]},
 'runner':{'title':'Tubule Express','bpm':128,'roots':[45,48,50,52],'melody':[24,27,31,36,34,31,27,22]}}
def render(profile,output):
 cfg=PROFILES[profile];beat=60/cfg['bpm'];duration=beat*64;count=round(RATE*duration);samples=[0.0]*count;rng=random.Random(profile)
 def note(midi,start,length,gain,kind):
  freq=440*2**((midi-69)/12);lo=max(0,round(start*RATE));hi=min(count,round((start+length)*RATE))
  for i in range(lo,hi):
   t=i/RATE-start;phase=2*math.pi*freq*t
   if kind=='pad':v=(math.sin(phase)+.3*math.sin(phase*2))/1.3;env=min(1,t/.18)*min(1,(length-t)/.22)*.55
   elif kind=='wood':v=(math.sin(phase)+.35*math.sin(phase*3)*math.exp(-t*16));env=min(1,t/.006)*math.exp(-t*6)*min(1,(length-t)/.04)
   elif kind=='pluck':v=(math.sin(phase)+.45*math.sin(phase*2)+.2*math.sin(phase*3))/1.65;env=min(1,t/.004)*math.exp(-t*10)*min(1,(length-t)/.035)
   elif kind=='chip':v=sum(math.sin(phase*h)/h for h in (1,3,5))/1.54;env=min(1,t/.01)*min(1,(length-t)/.04)*math.exp(-t*2.5)
   else:v=math.sin(phase);env=min(1,t/.01)*math.exp(-t*4)*min(1,(length-t)/.04)
   samples[i]+=v*max(0,env)*gain
 def drum(start,kind,gain):
  length=.13 if kind=='kick' else .07
  for i in range(max(0,round(start*RATE)),min(count,round((start+length)*RATE))):
   t=i/RATE-start
   v=math.sin(2*math.pi*(75*t-180*t*t)) if kind=='kick' else rng.uniform(-1,1)
   samples[i]+=v*math.exp(-t*(30 if kind=='kick' else 65))*gain
 for bar in range(16):
  root=cfg['roots'][bar%4];start=bar*4*beat;variant=(bar//4)%4
  if profile=='detective':
   for interval in (0,7,15):note(root+interval,start,beat*3.6,.04,'pad')
   for k in (0,3,5):note(root+cfg['melody'][(k+bar+variant)%8],start+k*.5*beat,1.1,.15,'pluck')
   note(root-12,start+beat*2.5,beat*1.2,.09,'bass')
  elif profile=='words':
   for interval in (0,4 if bar%4!=3 else 7,12):note(root+interval,start,beat*3.8,.055,'pad')
   note(root-12,start,beat*1.8,.15,'bass');note(root-5,start+beat*2,beat*1.5,.1,'bass')
   for k in (0,1,3,4,6):note(root+cfg['melody'][(k+bar)%8]+(12 if variant==2 and k==6 else 0),start+k*.5*beat,.65,.14,'wood')
  elif profile=='knockdown':
   for k in range(8):
    note(root+cfg['melody'][(k+variant*2+bar)%8],start+(k*.5+(.06 if k%2 else 0))*beat,.35,.13,'pluck')
   for k in (0,2):note(root-12,start+k*beat,.4,.18,'bass');drum(start+k*beat,'kick',.09)
   for k in (1,3):
    for interval in (12,16,19):note(root+interval,start+k*beat,.2,.045,'pluck')
    drum(start+k*beat,'snare',.035)
  else:
   for k in range(8):
    if not (variant==1 and k==7):note(root+cfg['melody'][(k+bar*2)%8],start+k*.5*beat,.2,.085,'chip')
    drum(start+k*.5*beat,'hat',.018)
   for k in range(4):note(root-12+(7 if k%2 else 0),start+k*beat,.32,.16,'bass')
   for k in (0,2):drum(start+k*beat,'kick',.12)
   for k in (1,3):drum(start+k*beat,'snare',.04)
 # Short, quiet reflections add space without importing any audio.
 delay=round(RATE*.17)
 if profile!='runner':
  for i in range(count-1,delay-1,-1):samples[i]+=samples[i-delay]*.12
 peak=max(map(abs,samples)) or 1
 pcm=array.array('h',(round(v/peak*.6*32767*min(1,i/(RATE*.015),(count-1-i)/(RATE*.025))) for i,v in enumerate(samples)))
 output=Path(output);output.parent.mkdir(parents=True,exist_ok=True)
 with wave.open(str(output),'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(RATE);f.writeframes(pcm.tobytes())
 print(cfg['title'],cfg['bpm'],'BPM',round(duration,2),'seconds',output)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--profile',choices=PROFILES,required=True);p.add_argument('--output',required=True);a=p.parse_args();render(a.profile,a.output)
