#!/usr/bin/env python3
"""Shared, page-sourced physiology figures. Approved shared template; page-sourced batch rollout.

No result plots or paper artwork. Reuses the editorial renderer's bundled Inter
metrics; all layouts and certainty encodings are shared, never per-entry styles.
"""
import argparse
import base64
import hashlib
import html
import json
import re
import shutil
from pathlib import Path
import subprocess
from bs4 import BeautifulSoup
from render_editorial_abstracts import Canvas, FONTS, wrap

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).parent / 'physiology'
OUT = ROOT / 'images/journal-club/physiology'
INK = '#0f1e2e'
TIERS = {
 'intervention': (INK, '#edf1f4', 'Intervention', False),
 'proposed': ('#626971', '#f3f4f5', 'Proposed mechanism', True),
 'surrogate': ('#b8860b', '#fff8e6', 'Measured surrogate', False),
 'trial': ('#1a6b72', '#e8f3f2', 'Shown in trials', False),
 'association': ('#97700b', '#fff8e6', 'Association', False),
 'unresolved': ('#626971', '#f3f4f5', 'Not established', True),
 'observation': ('#97700b', '#fff8e6', 'Measured observation', False),
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def esc(t): return html.escape(str(t), quote=True)

def source_text(cfg):
 return subprocess.check_output(['git','show',f"{cfg['source_ref']}:{cfg['source_path']}"],cwd=ROOT,text=True)

def validate(cfg, source):
 text=BeautifulSoup(source,'html.parser').get_text(' ',strip=True)
 assert len(cfg['title'].split())<=4 and len(cfg['subtitle'].split())<=5
 ids=[n['id'] for n in cfg['nodes']]
 assert len(ids)==len(set(ids))
 assert sorted(ids)==sorted(i for row in cfg['rows'] for i in row)
 for sentence in cfg.get('limitation_sources',[]): assert sentence in text
 for node in cfg['nodes']:
  assert node['tier'] in TIERS
  assert len(node['title'].split())<=4 and len(node['subtitle'].split())<=5
  assert node['source'] in text, node['id']
  for sentence in node.get('additional_sources',[]): assert sentence in text
  if cfg['design'] in ('observational','case','review','modeling','evidence-watch','preclinical'):
   assert node['tier']!='trial', 'Observational outcomes cannot say shown in trials'
   if node['tier']=='association': assert 'associat' in node['subtitle'].lower()

class PhysiologyCanvas(Canvas):
 def finish(self,height,title,description):
  styles=[]
  for weight in (400,700):
   font=base64.b64encode((FONTS/f'sans-{weight}.ttf').read_bytes()).decode()
   styles.append(f"@font-face{{font-family:'RCM Sans';font-weight:{weight};src:url(data:font/ttf;base64,{font}) format('truetype')}}")
  for x,y,w,h,t in self.boxes:
   if x<0 or x+w>self.width+1 or y<0 or y+h>height+1: raise ValueError(f'Outside canvas: {t}')
  return '\n'.join([f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{height}" viewBox="0 0 {self.width} {height}" role="img" aria-labelledby="title desc">',f'<title id="title">{esc(title)}</title><desc id="desc">{esc(description)}</desc>','<style>'+''.join(styles)+'</style>',f'<rect width="{self.width}" height="{height}" fill="#fcfbf7"/>']+self.parts+['</svg>',''])

def render(cfg, phone=False):
 width=720 if phone else 1600
 c=PhysiologyCanvas(width)
 margin=30 if phone else 48
 size=32 if phone else 29
 body_size=32 if phone else 26
 usable=width-2*margin
 y=c.text(cfg['title'],margin,32,usable,44 if phone else 56,700,INK)+8
 y=c.text(cfg['subtitle'],margin,y,usable,28 if phone else 30,400,INK)+20
 # One-line legend with both border style and text cues, sized for a phone.
 legend=('Teal: trial · Amber: surrogate · Gray dashed: proposed' if phone else 'Solid teal: trial outcomes · Solid amber: surrogates · Dashed gray: proposed')
 c.text(legend,margin,y,usable,24 if phone else 23,400,INK)
 y+=48 if phone else 56
 nodes={n['id']:n for n in cfg['nodes']}
 for row_idx, ids in enumerate(cfg['rows']):
  if row_idx:
   # Links summarize hypotheses, never imply that mediation was demonstrated.
   c.line(width/2,y-32,width/2,y-8,'#626971',3,'7 6')
   c.parts.append(f'<path d="M {width/2-6} {y-16} L {width/2} {y-8} L {width/2+6} {y-16}" fill="none" stroke="#626971" stroke-width="3"/>')
  y=c.text(cfg['row_labels'][row_idx],margin,y,usable,23 if phone else 25,700,INK)+12
  # Phone follows a single reading column; desktop shares row height.
  groups=[[i] for i in ids] if phone else [ids]
  subtitle_size=26 if phone else 20
  for group in groups:
   gap=20
   boxw=(usable-gap*(len(group)-1))/len(group)
   heights=[]
   for i in group:
    n=nodes[i]
    heights.append(24+len(wrap(n['title'],boxw-40,size,700))*size*1.3+12+len(wrap(n['subtitle'],boxw-40,subtitle_size,700))*subtitle_size*1.3+16+len(wrap(n['body'],boxw-40,body_size))*body_size*1.3+24)
   height=max(heights)
   for col,i in enumerate(group):
    n=nodes[i];color,fill,label,dashed=TIERS[n['tier']]
    x=margin+col*(boxw+gap)
    c.parts.append(f'<rect x="{x}" y="{y}" width="{boxw}" height="{height}" fill="{fill}" stroke="{color}" stroke-width="3"'+(' stroke-dasharray="9 7"' if dashed else '')+'/>')
    yy=c.text(n['title'],x+20,y+24,boxw-40,size,700,INK)+12
    yy=c.text(n['subtitle'],x+20,yy,boxw-40,subtitle_size,700,'#805e08' if n['tier']=='surrogate' else color)+16
    c.text(n['body'],x+20,yy,boxw-40,body_size,400,INK)
   y+=height+16
  y+=44
 # The boundary is prominent and close to the clinical outcomes.
 c.line(margin,y-20,width-margin,y-20,INK,2)
 y=c.text(cfg['limitation'],margin,y,usable,27 if phone else 28,700,INK)+24
 y=c.text('© renalcarematters.com',margin,y,usable,20 if phone else 23,400,INK)+24
 return c.finish(round(y),cfg['title']+' — '+cfg['study'],cfg['alt'])

def figure(cfg):
 slug=cfg['slug']; base='/images/journal-club/physiology/'+slug
 def url(suffix):
  p=OUT/(slug+suffix)
  return base+suffix+'?v='+sha(p)[:12]
 desktop=BeautifulSoup((OUT/(slug+'.svg')).read_text(),'html.parser').svg
 abbrevs=''.join(f'<dt>{esc(k)}</dt><dd>{esc(v)}</dd>' for k,v in cfg.get('abbreviations',{}).items())
 return f'''<!-- PHYSIOLOGY-START -->
<figure class="jc-fig jc-physio" style="max-width:800px;margin:24px auto">
<picture>
<source media="(max-width:640px)" type="image/svg+xml" srcset="{url('-phone.svg')}">
<source type="image/svg+xml" srcset="{url('.svg')}">
<source media="(max-width:640px)" type="image/webp" srcset="{url('-phone.webp')}">
<source type="image/webp" srcset="{url('.webp')}">
<img src="{url('.jpg')}" alt="{esc(cfg['alt'])}" width="{desktop['width']}" height="{desktop['height']}" loading="lazy" style="width:100%;height:auto;display:block" data-lightbox-src="{url('.svg')}">
</picture>
<figcaption><p class="fig-desc">{esc(cfg['alt'])}</p>
<dl class="fig-abbrevs">{abbrevs}</dl>
<a href="{url('.svg')}" download>Download SVG</a> · <a href="{url('.jpg')}" download>Download JPEG</a></figcaption></figure>
<!-- PHYSIOLOGY-END -->'''

def preview(cfg, source):
 # Source section, after first paragraph; no unmerged appraisal/listing imported.
 from finalize import LB_CSS
 s=BeautifulSoup(source,'html.parser')
 section=physiology_section(s,cfg)
 section.select_one('p').insert_after(BeautifulSoup(figure(cfg),'html.parser'))
 out=ROOT/'previews'/('jc-physiology-flow.html' if cfg['slug']=='flow-semaglutide-kidney-incretins' else 'jc-physiology/'+cfg['slug']+'.html')
 out.parent.mkdir(exist_ok=True,parents=True)
 css='body{font-family:Inter,"RCM Sans",sans-serif;color:#0f1e2e;background:#fcfbf7;margin:0;padding:24px}main{max-width:900px;margin:auto}table{border-collapse:collapse;width:100%}th,td{border:1px solid #ccd4d9;padding:12px;text-align:left}p{line-height:1.6}img{max-width:100%}@media(max-width:640px){body{padding:16px}table,tbody,tr,td{display:block}thead{display:none}td:before{content:attr(data-label) ": ";font-weight:700}}'
 out.write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{esc(cfg["study"])} physiology preview</title><style>{css}</style><style id="jc-lb-css">{LB_CSS}</style></head><body><main><p>Approved template · Branch review</p>{section}</main><script src="/assets/image-lightbox.js?v={sha(ROOT/"assets/image-lightbox.js")[:12]}"></script></body></html>')

def physiology_section(s,cfg):
 section=s.select_one('#physiology')
 if section is None:
  section=BeautifulSoup('<section class="section" id="physiology"><h2>Physiology first: target and evidence</h2><p>'+esc(cfg['intro'])+'</p></section>','html.parser').section
 if section.find('p',recursive=False) is None:
  section.h2.insert_after(BeautifulSoup('<p>The figure separates the proposed pathways from the measured findings and clinical outcomes described below.</p>','html.parser'))
 return section

def wire(cfg):
 p=ROOT/cfg['source_path']; text=p.read_text()
 text=re.sub(r'<!-- PHYSIOLOGY-START -->.*?<!-- PHYSIOLOGY-END -->\s*','',text,flags=re.S)
 match=re.search(r'<section\b[^>]*id=["\']physiology["\'][^>]*>.*?</section>',text,re.S)
 if match:
  section=match.group()
  if not re.search(r'<p(?:\s[^>]*)?>',section):
   section=re.sub(r'(</h2>)',r'\1<p>The figure separates the proposed pathways from the measured findings and clinical outcomes described below.</p>',section,count=1)
  section=re.sub(r'(</p>)',lambda m:m.group()+"\n"+figure(cfg),section,count=1)
  text=text[:match.start()]+section+text[match.end():]
 else:
  section=str(physiology_section(BeautifulSoup(text,'html.parser'),cfg))
  section=section.replace('</p>','</p>\n'+figure(cfg),1)
  anchor=re.search(r'<section\b[^>]*id=["\']timeline["\']',text)
  assert anchor, 'No safe insertion point: '+cfg['slug']
  text=text[:anchor.start()]+section+'\n'+text[anchor.start():]
 p.write_text(text)

def ledger(cfg):
 lines=['# '+cfg['study']+' node-to-sentence ledger','',f"Source: `{cfg['source_ref']}:{cfg['source_path']}`.",'','Evidence type is separate from editorial certainty. Dashed links do not establish mediation.','']
 for n in cfg['nodes']:
  lines += [f"## {n['title']} — {n['subtitle']}",'',n['body'],'','Page sentence: '+n['source'],'']
  for sentence in n.get('additional_sources',[]): lines += ['Additional page evidence: '+sentence,'']
 lines += ['## Figure limitation','',cfg['limitation'],'']
 for sentence in cfg.get('limitation_sources',[]): lines += ['Page evidence: '+sentence,'']
 return '\n'.join(lines)

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--check',action='store_true')
 ap.add_argument('--slugs',help='Comma-separated slugs; default all approved data')
 ap.add_argument('--wire',action='store_true')
 ap.add_argument('--save-batch',type=Path)
 args=ap.parse_args()
 configs=[json.loads(p.read_text()) for p in sorted(DATA.glob('*.json')) if p.name not in ('manifest.json',)]
 configs=[c for c in configs if 'nodes' in c]
 if args.slugs:
  selected=args.slugs.split(',');configs=[c for c in configs if c['slug'] in selected]
  assert set(selected)=={c['slug'] for c in configs}
 OUT.mkdir(parents=True,exist_ok=True)
 manifest=json.loads((DATA/'manifest.json').read_text())
 for cfg in configs:
  source=source_text(cfg); validate(cfg,source)
  for phone in (False,True):
   p=OUT/(cfg['slug']+('-phone' if phone else '')+'.svg'); svg=render(cfg,phone)
   if args.check: assert p.read_text()==svg, 'Stale SVG: '+str(p)
   else: p.write_text(svg)
  if args.check:
   for p in OUT.glob(cfg['slug']+'*'): assert manifest[p.name]==sha(p), 'Stale asset: '+p.name
   ledger_path=DATA/('flow-ledger.md' if cfg['slug']=='flow-semaglutide-kidney-incretins' else cfg['slug']+'-ledger.md')
   assert ledger_path.read_text()==ledger(cfg), 'Stale ledger: '+cfg['slug']
   if cfg['slug']!='flow-semaglutide-kidney-incretins':
    page=BeautifulSoup((ROOT/cfg['source_path']).read_text(),'html.parser')
    figs=page.select('#physiology > figure.jc-physio')
    assert len(figs)==1, 'Missing or duplicate figure: '+cfg['slug']
    assert figs[0].find_previous_sibling('p')==page.select_one('#physiology > p'), 'Wrong placement: '+cfg['slug']
    assert figs[0].img['alt']==cfg['alt'], 'Stale alt: '+cfg['slug']
    assert '?v='+sha(OUT/(cfg['slug']+'.svg'))[:12] in figs[0].img['data-lightbox-src']
   continue
  subprocess.run(['node',str(DATA/'rasterize.cjs'),cfg['slug']],cwd=ROOT,check=True)
  preview(cfg,source)
  ledger_path=DATA/('flow-ledger.md' if cfg['slug']=='flow-semaglutide-kidney-incretins' else cfg['slug']+'-ledger.md')
  ledger_path.write_text(ledger(cfg))
  if args.wire and (ROOT/cfg['source_path']).exists(): wire(cfg)
  assets=list(OUT.glob(cfg['slug']+'*'))
  manifest.update({p.name:sha(p) for p in assets})
  if args.save_batch:
   args.save_batch.mkdir(parents=True,exist_ok=True)
   for p in assets+[ledger_path]:shutil.copy2(p,args.save_batch/p.name)
  print(('Verified ' if args.check else 'Rendered ')+cfg['slug'])
 if args.check: print(f'Verified {len(configs)} figures: sources, ledgers, geometry, hashes and placement.')
 if not args.check:(DATA/'manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')

if __name__=='__main__': main()
