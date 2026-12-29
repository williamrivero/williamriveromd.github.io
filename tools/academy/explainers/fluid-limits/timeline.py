"""timeline.py [words.json] : script.txt + word times -> timeline.json. No arg = estimated times."""
import json,sys,re
L=[l.rstrip('\n').split('|',1) for l in open('script.txt') if l.strip()]
flat=[(i,w) for i,(s,t) in enumerate(L) for w in t.split()]
if len(sys.argv)>1:
    W=json.load(open(sys.argv[1])); assert len(W)==len(flat),(len(W),len(flat)); T=[(w['start'],w['end']) for w in W]
else:
    T=[];t=.2;p=0
    for i,w in flat:
        if i!=p: t+=.25;p=i
        d=.12+.055*len(w);T.append((t,t+d));t+=d
OFF=.25
rows=[[] for _ in L]
for (i,w),(s,e) in zip(flat,T): rows[i].append({'w':w,'s':round(s+OFF,3),'e':round(e+OFF,3)})
caps=[{'t0':r[0]['s'],'t1':(rows[i+1][0]['s']-.08 if i+1<len(rows) else r[-1]['e']+.5),'w':r} for i,r in enumerate(rows)]
sc=[0]+[next(rows[i][0]['s'] for i,(s,_) in enumerate(L) if s==str(k))-.18 for k in range(2,9)]
sc.append(rows[-1][-1]['e']+.55)
def cue(line,pat): return next(w['s'] for w in rows[line] if re.search(pat,w['w'],re.I))
cues=dict(timbang=cue(1,'timbang'),tubig=cue(3,'tubig'),kape=cue(4,'kape'),sabaw=cue(4,'sabaw'),yelo=cue(4,'yelo'),icecandy=cue(4,'^ice'),gamot=cue(5,'tubig'),
 ml=cue(6,'250|mL'),parang=cue(7,'parang'),litro=cue(8,'litro'),kilo=cue(9,'kilo'),patis=cue(12,'patis'),toyo=cue(12,'toyo'),tuyo=cue(12,'tuyo'),noodles=cue(12,'instant'),uhaw=cue(13,'uhaw'),
 allow=cue(14,'ilagay'),nagkape=cue(15,'nagkape'),humigop=cue(15,'humigop'),natitira=cue(17,'natitira'),itanong=cue(19,'itanong'),dibdib=cue(22,'dibdib'),agad=cue(24,'agad'))
D=sc[-1]+4.2
json.dump(dict(fps=30,frames=int(D*30),scenes=sc,cues=cues,caps=caps,off=OFF),open('timeline.json','w'),ensure_ascii=False)
print('dur',round(D,2),[round(x,1) for x in sc])
