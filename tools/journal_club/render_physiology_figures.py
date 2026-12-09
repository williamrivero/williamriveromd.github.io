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
 assert cfg.get('layout_version')==2, 'Not approved for v2: '+cfg['slug']
 assert [len(r) for r in cfg['rows'][:3]] in ([1,2,1],[1,1,1])
 assert 1<=len(cfg['rows'][3])<=3
 for sentence in cfg.get('limitation_sources',[]): assert sentence in text
 for node in cfg['nodes']:
  assert node['tier'] in TIERS
  assert len(node['title'].split())<=4 and len(node['subtitle'].split())<=5
  assert node['source'] in text, node['id']
  for sentence in node.get('additional_sources',[]): assert sentence in text
  if cfg['design'] in ('observational','case','review','modeling','evidence-watch','preclinical'):
   assert node['tier']!='trial', 'Observational outcomes cannot say shown in trials'
   if node['tier']=='association': assert 'associat' in node['subtitle'].lower()

# Geometry follows physio-figs-approved-mockup.svg (680 × 470).
# All entry variation is content and node count; style never varies by entry.
PALETTE = {
 'intervention': ('#f3f4f6','#6b7280','#0f1e2e','#4b5563',False),
 'proposed': ('#f3f4f6','#6b7280','#0f1e2e','#4b5563',True),
 'unresolved': ('#f3f4f6','#6b7280','#0f1e2e','#4b5563',True),
 'surrogate': ('#fdf6e3','#b8860b','#5c4306','#7a5a0a',False),
 'trial': ('#eef6f7','#1a6b72','#0f4a50','#1a6b72',False),
 'association': ('#fdf6e3','#b8860b','#5c4306','#7a5a0a',False),
 'observation': ('#fdf6e3','#b8860b','#5c4306','#7a5a0a',False),
}

def render(cfg, phone=False):
 from PIL import ImageFont
 assert cfg.get('layout_version')==2, 'Only approved v2 configurations may render'
 width,height=(390,610) if phone else (680,470)
 outcome_legend='Observed association' if any(n['tier']=='association' for n in cfg['nodes']) else 'Shown in trials'
 measurement_legend=cfg.get('measurement_legend') or ('Measured observation' if any(n['tier']=='observation' for n in cfg['nodes']) else 'Measured surrogate')
 outcome_tier='association' if outcome_legend=='Observed association' else 'trial'
 fonts={weight:DATA/f'inter-{weight}.ttf' for weight in (400,600)}
 styles=[]
 for weight,p in fonts.items():
  encoded=base64.b64encode(p.read_bytes()).decode()
  styles.append(f"@font-face{{font-family:Inter;font-style:normal;font-weight:{weight};src:url(data:font/ttf;base64,{encoded}) format('truetype')}}")
 parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" font-family="Inter, sans-serif" role="img" aria-labelledby="title desc">',
  f'<title id="title">{esc(cfg["study"])} physiology-first flowchart</title><desc id="desc">{esc(cfg["alt"])}</desc>',
  '<style>'+''.join(styles)+'</style>',
  '<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="#6b7280" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>',
  f'<rect width="{width}" height="{height}" fill="#ffffff"/>']
 def text(value,x,y,size=12,weight=400,color='#4b5563',anchor='middle'):
  parts.append(f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-size="{size:g}" font-weight="{weight}" fill="{color}">{esc(value)}</text>')
 def arrow(path,dashed=False):
  parts.append(f'<path d="{path}" fill="none" stroke="#6b7280" stroke-width="1.5"'+(' stroke-dasharray="4 3"' if dashed else '')+' marker-end="url(#a)"/>')
 def node(n,x,y,w,h=56):
  fill,stroke,titlecolor,bodycolor,dashed=PALETTE[n['tier']]
  for value,size,weight in [(n['title'],14,600),(n['subtitle'],12,400)]:
   measured=ImageFont.truetype(str(fonts[weight]),size).getlength(value)
   assert measured<=w-14, f'Node text exceeds box: {value} ({measured} > {w-14})'
  parts.append(f'<g data-node="{esc(n["id"])}"><rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="0.75"'+(' stroke-dasharray="4 3"' if dashed else '')+'/>')
  text(n['title'],x+w/2,y+22,14,600,titlecolor)
  text(n['subtitle'],x+w/2,y+40,12,400,bodycolor)
  if n.get('harm'):
   assert n['id'] in cfg['rows'][3], 'Harm tag belongs on an outcome only'
   text(n['harm'],x+w-8,y+51,9,600,'#b91c1c','end')
  parts.append('</g>')
 nodes={n['id']:n for n in cfg['nodes']};rows=cfg['rows'];branches=[nodes[i] for i in rows[1]];outcomes=[nodes[i] for i in rows[3]]
 if not phone:
  node(nodes[rows[0][0]],240,30,200)
  if len(branches)==2:
   for i,n in enumerate(branches):
    cx=200+280*i;start=300+80*i
    arrow(f'M{start} 86 L{start} 108 L{cx} 108 L{cx} 128',n['tier'] in ('proposed','unresolved'))
    node(n,80+280*i,130,240)
    arrow('M230 186 L280 228' if i==0 else 'M450 186 L400 228',n['tier'] in ('proposed','unresolved'))
  else:
   arrow('M340 86 L340 128',branches[0]['tier'] in ('proposed','unresolved'));node(branches[0],220,130,240);arrow('M340 186 L340 228',branches[0]['tier'] in ('proposed','unresolved'))
  node(nodes[rows[2][0]],160,230,360)
  positions={1:[(240,200)],2:[(120,200),(360,200)],3:[(20,200),(240,200),(460,200)]}[len(outcomes)]
  for i,(n,(x,w)) in enumerate(zip(outcomes,positions)):
   if len(outcomes)==2:path='M300 286 L240 328' if i==0 else 'M380 286 L440 328'
   else:path=f'M{340+(i-(len(outcomes)-1)/2)*80:g} 286 L{x+w/2:g} 328'
   arrow(path,n['tier'] in ('proposed','unresolved'));node(n,x,330,w)
  legend_y=420;legend=[(90 if outcome_legend=='Shown in trials' else 65,outcome_tier,outcome_legend),(280,'surrogate',measurement_legend),(480,'proposed','Proposed mechanism')]
  for x,tier,label in legend:
   fill,stroke,*_,dashed=PALETTE[tier]
   parts.append(f'<rect x="{x}" y="{legend_y}" width="14" height="14" rx="3" fill="{fill}" stroke="{stroke}"'+(' stroke-dasharray="3 2"' if dashed else '')+'/>')
   text(label,x+22,431,12,anchor='start')
  if not cfg.get('brand_logo'): text('© renalcarematters.com',640,458,10,color='#0f1e2e',anchor='end')
  # Match the reference footer opacity, too.
  if not cfg.get('brand_logo'): parts[-1]=parts[-1].replace(' fill="#0f1e2e"',' fill="#0f1e2e" fill-opacity="0.7"')
 else:
  # Stagger branches vertically; separate side rails preserve topology.
  node(nodes[rows[0][0]],95,24,200)
  if len(branches)==2:
   arrow('M160 80 L160 102 L24 102 L24 158 L43 158',branches[0]['tier'] in ('proposed','unresolved'))
   arrow('M230 80 L230 102 L366 102 L366 254 L347 254',branches[1]['tier'] in ('proposed','unresolved'))
   node(branches[0],45,130,300);node(branches[1],45,226,300)
   arrow('M120 186 L120 206 L24 206 L24 320 L150 320 L150 344',branches[0]['tier'] in ('proposed','unresolved'))
   arrow('M240 282 L240 344',branches[1]['tier'] in ('proposed','unresolved'))
  else:
   arrow('M195 80 L195 128',branches[0]['tier'] in ('proposed','unresolved'));node(branches[0],45,130,300);arrow('M195 186 L195 344',branches[0]['tier'] in ('proposed','unresolved'))
  node(nodes[rows[2][0]],35,346,320)
  if len(outcomes)<=2:
   positions=[(95,430,200)] if len(outcomes)==1 else [(15,446,170),(205,446,170)]
  else:positions=[(95,430+80*i,200) for i in range(3)];height=780
  for i,(n,(x,y,w)) in enumerate(zip(outcomes,positions)):
   start=195 if len(outcomes)==1 else (155+80*i if len(outcomes)==2 else 195)
   if len(outcomes)==3:
    path=f'M{start} 402 L8 418 L8 {y+28} L{x-2} {y+28}'
   else:path=f'M{start} 402 L{x+w/2:g} {y-2}'
   arrow(path,n['tier'] in ('proposed','unresolved'));node(n,x,y,w)
  ly=height-54
  for x,tier,label in [(12,outcome_tier,outcome_legend),(124 if outcome_legend=='Shown in trials' else 146,'surrogate',measurement_legend),(258 if outcome_legend=='Shown in trials' else 280,'proposed','Proposed mechanism')]:
   fill,stroke,*_,dashed=PALETTE[tier];parts.append(f'<rect x="{x}" y="{ly}" width="10" height="10" rx="2" fill="{fill}" stroke="{stroke}"'+(' stroke-dasharray="3 2"' if dashed else '')+'/>');text(label,x+15,ly+8,8.5 if outcome_legend=='Shown in trials' else 7.5,anchor='start')
  if not cfg.get('brand_logo'): text('© renalcarematters.com',370,height-14,10,color='#0f1e2e',anchor='end')
 if cfg.get('brand_logo'):
  logo=(ROOT/'brand/care-loop-v2/master/rcm-symbol-color.svg').read_text()
  inner=re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', logo, flags=re.S)
  view=re.search(r'viewBox="([^"]+)"',logo).group(1)
  parts.append(f'<svg x="16" y="{height-30}" width="20" height="20" viewBox="{view}">{inner}</svg>')
  text('© renalcarematters.com',44,height-16,10,color='#0f1e2e',anchor='start')
 parts.append('</svg>')
 if phone and height!=610:
  parts[0]=parts[0].replace('height="610"','height="780"').replace('390 610','390 780');parts[4]=parts[4].replace('height="610"','height="780"')
 return '\n'.join(parts)+'\n'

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
 out.write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{esc(cfg["study"])} physiology preview</title><style>{css}</style><style id="jc-lb-css">{LB_CSS}</style></head><body><main><p>Approved FLOW v2 format · Physiology first</p>{section}</main><script src="/assets/image-lightbox.js?v={sha(ROOT/"assets/image-lightbox.js")[:12]}"></script></body></html>')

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
 ap.add_argument('--slugs',required=True,help='Comma-separated appraisals to render in the approved v2 format')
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
   if (ROOT/cfg['source_path']).exists():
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
