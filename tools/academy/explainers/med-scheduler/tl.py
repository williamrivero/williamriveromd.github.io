"""timeline.json + voice.wav from s1..sN.wav and a script of id|text lines. Usage: python3 tl.py script.txt"""
import json, wave, sys, numpy as np
fps=30
def load(f):
    w=wave.open(f); sr=w.getframerate(); d=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float); return d,sr
def amps(d,sr,frames,lead):
    spf=sr/fps; out=[]
    for i in range(frames):
        a=int((i/fps-lead)*sr); b=int(a+spf); seg=d[max(a,0):max(b,0)] if b>0 else np.array([])
        out.append(np.sqrt(np.mean(seg**2)) if len(seg) else 0.0)
    return np.array(out)
lines=[l.split('|',1) for l in open(sys.argv[1] if len(sys.argv)>1 else 'script.txt').read().strip().split('\n')]; scenes=[]; chunks=[]
for i,(sid,l) in enumerate(lines):
    d,sr=load(f's{i+1}.wav'); sp=len(d)/sr; tail=1.2 if i==len(lines)-1 else 0.55; fr=round((0.35+sp+tail)*fps)
    scenes.append(dict(id=sid,frames=fr,speech=round(sp,3),lead=0.35,text=l))
    buf=np.zeros(int(round(fr/fps*sr))); s0=int(0.35*sr); buf[s0:s0+len(d)]=d; chunks.append(buf)
json.dump(dict(scenes=scenes,fps=fps),open('timeline.json','w'))
w=wave.open('voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.concatenate(chunks).astype(np.int16).tobytes()); w.close()
print([s['frames'] for s in scenes], sum(s['frames'] for s in scenes)/fps)
