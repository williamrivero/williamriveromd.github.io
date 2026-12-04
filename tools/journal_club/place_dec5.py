#!/usr/bin/env python3
"""Place approved December 5 share cards only; editorial abstracts use their renderer."""
import argparse, hashlib, re
from pathlib import Path
from PIL import Image, ImageOps
ROOT=Path(__file__).resolve().parents[2]
BOXES={'cefazolin-mssa-bacteremia-snap':(900,210,1460,770),'sglt2-inhibitors-hyperkalemia-raas':(830,90,1490,750)}
def main():
 p=argparse.ArgumentParser();p.add_argument('--src',type=Path,required=True);p.add_argument('--only',choices=BOXES,required=True);a=p.parse_args();slug=a.only
 im=Image.open(a.src/f'journal-club-{slug}.png').convert('RGB');assert im.size==(1536,1024)
 im.save(a.src/f'journal-club-{slug}.webp','WEBP',quality=94,method=6)
 card=ImageOps.fit(im,(1200,630),method=Image.Resampling.LANCZOS)
 out=ROOT/'images/og'/f'journal-club-{slug}.jpg';q=92
 while True:
  card.save(out,'JPEG',quality=q,optimize=True,progressive=True)
  if out.stat().st_size<=300000:break
  q-=3
 card.save(out.with_suffix('.webp'),'WEBP',quality=92,method=6);out.with_suffix('.final').write_text('final art placed (Codex, Dec 5 2026)\n')
 tile=im.crop(BOXES[slug]).resize((320,320),Image.Resampling.LANCZOS);tilepath=ROOT/'images/journal-club/tiles'/f'{slug}.webp';tilepath.parent.mkdir(parents=True,exist_ok=True);tile.save(tilepath,'WEBP',quality=90,method=6)
 h=hashlib.sha256(out.read_bytes()).hexdigest()[:10];tilehash=hashlib.sha256(tilepath.read_bytes()).hexdigest()[:10];page=ROOT/'journal-club'/f'{slug}.html';s=page.read_text();url=f'/images/og/journal-club-{slug}.jpg';s=re.sub(re.escape(url)+r'(?:\?v=[\w.-]+)?',url+'?v='+h,s);s=re.sub(r'(<meta property="og:image" content=")[^"]+',lambda m:m[1]+'https://renalcarematters.com'+url+'?v='+h,s);page.write_text(s)
 landing=ROOT/'journal-club/index.html';s=landing.read_text();pat=r'<a\b[^>]*href="(?:/journal-club/|\./)?'+re.escape(slug)+r'(?:\.html)?"[^>]*>.*?</a>'
 def fix(m):
  x=m[0];x=re.sub(r'(<img\b[^>]*src=")[^"]+',lambda n:n[1]+f'/images/journal-club/tiles/{slug}.webp?v='+tilehash,x);x=re.sub(r'(<img\b[^>]*alt=")[^"]*',lambda n:n[1],x);return x
 s,n=re.subn(pat,fix,s,flags=re.S);assert n==1,(slug,n);landing.write_text(s);print(slug,out.stat().st_size,'bytes; tile box',BOXES[slug])
if __name__=='__main__':main()
