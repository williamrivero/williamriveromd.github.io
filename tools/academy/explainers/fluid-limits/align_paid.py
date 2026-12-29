"""Trim long pauses, speed 1.08, and place words by the measured pauses."""
import json,subprocess
P="0 1.68;2.03 4.03;4.86 7.28;7.51 9.13;9.41 11.19;11.38 11.91;12.11 12.79;12.98 14.72;15.42 16.75;16.99 19.26;19.54 21.18;21.48 23.70;23.88 26.01;26.75 27.68;28.17 28.59;28.80 29.94;30.18 30.75;30.99 31.47;31.70 32.04;32.27 33.17;33.45 34.76;34.93 35.99;36.51 37.03;37.31 38.04;38.28 40.21;40.49 42.52;42.73 44.78;45.10 45.80;46.02 47.50;48.20 49.61;49.92 51.38;51.55 53.91;54.32 57.56;57.81 58.78;59.05 60.69"
P=[tuple(map(float,x.split())) for x in P.split(';')]
words=[w for l in open('script.txt') for w in l.strip().split('|',1)[1].split()]
N=[6,9,7,5,4,1,2,7,5,3,7,7,8,4,1,3,1,1,1,2,4,2,1,2,7,7,7,2,7,6,5,7,10,3,5]
assert len(N)==len(P),(len(N),len(P)); assert sum(N)==len(words),(sum(N),len(words))
S=1.0; MAX=.8; out=[]; seg=[]; t=0; k=0
for i,(a,b) in enumerate(P):
    if i:
        g=min(a-P[i-1][1],MAX)
        t+=g
    seg.append((a,b,t)); ws=words[k:k+N[i]]; k+=N[i]
    print(round(t/S,2),' '.join(ws))
    W=[24 if w=='250' else 11 if w=='mL.' or w=='mL' else len(w)+1.5 for w in ws]; q=t
    for w,x in zip(ws,W): d=(b-a)*x/sum(W); out.append({'w':w,'start':q/S,'end':(q+d)/S}); q+=d
    t+=b-a
json.dump(out,open('words-paid.json','w'),ensure_ascii=False)
# cut audio: keep half the capped pause either side
c=[];
for i,(a,b) in enumerate(P):
    l=min(a-P[i-1][1],MAX)/2 if i else 0; r=min(P[i+1][0]-b,MAX)/2 if i+1<len(P) else .25
    c.append((a-l,b+r))
f=''.join(f'[0]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.004,areverse,afade=t=in:d=0.004,areverse[s{i}];' for i,(a,b) in enumerate(c))
f+=''.join(f'[s{i}]' for i in range(len(c)))+f'concat=n={len(c)}:v=0:a=1,atempo={S},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]'
subprocess.run(['ffmpeg','-v','error','-y','-i','../p/voice.mp3','-filter_complex',f,'-map','[o]','voice-paid.wav'],check=True)
