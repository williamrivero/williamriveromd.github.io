"""Academy module -> Atlas plates (used by patch_atlas_links.py): a plate qualifies when the module links a guide
that the plate lists (primary guide 2 points, others 1; at least 2) AND the module text uses the plate title's
distinctive words at least 4 times. Top 3 per module."""
import re,glob,json,random,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
ex=json.load(open(ROOT/'tools/atlas/atlas_extras.json'))['plates']
h=open(ROOT/'guides/nephrology-atlas-illustrations.html').read()
T={m.group(1):m.group(2).replace("\\'","'") for m in re.finditer(r"\{ id:'([a-z]+\d+)', num:'[^']+', title:'((?:[^'\\]|\\.)*)'",h)}
STOP=set("kidney kidneys renal mechanism diagram overview patterns pattern classification comparison management algorithm clinical anatomy where when what your their trial trials during after before versus through panel injury disease diseases system systems function functional chronic acute three seven single cross section render hybrid schematic modified getting views avoiding protocol advantages indications technique surgical approach insertion choices treatment treatments symptoms report protecting unwell friendly whole affects window street screen two-way first second spiral bidirectional integrated defense master regulator conversation producing organ the and with from into".split())
def kw(t):
    t=re.sub(r"[—–:&,()/]"," ",t.lower())
    return [w for w in re.findall(r"[a-z][a-z0-9\-]{3,}",t) if w not in STOP]
g2p={}
for pid,x in ex.items():
    for i,g in enumerate(x.get('guides',[])): g2p.setdefault(g,[]).append((i,pid))
def match(path, s=None):
    s=open(path).read() if s is None else s
    s=re.sub(r'<!-- ATLAS-LINKS-START -->.*?<!-- ATLAS-LINKS-END -->','',s,flags=re.S)
    if '<main' not in s: return []
    m=s[s.index('<main'):s.index('</main>')]
    text=re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',m,flags=re.S)).lower()
    gs=re.findall(r'(?:\.\./guides/|/guides/)([a-z0-9-]+?)(?:\.html)?["#]',m)
    sc={}
    for g in gs:
        for i,p in g2p.get(g,[]): sc[p]=sc.get(p,0)+(2 if i==0 else 1)
    out=[]
    for p,v in sc.items():
        ks=kw(T[p]); hits=sum(len(re.findall(r'\b'+re.escape(k)+r's?\b',text)) for k in ks)
        if v>=2 and hits>=6: out.append((v*2+min(hits,20)/5,p,hits))
    out.sort(key=lambda x:-x[0])
    return [p for _,p,_ in out[:3]]
