#!/usr/bin/env python3
"""Check development order, self-contained graphics, links and accessible question groups."""
from pathlib import Path
import sys,xml.etree.ElementTree as ET
from urllib.parse import urlsplit,unquote
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from tools.clinical_reasoning.content import CASES
questions=developments=0
for c in CASES:
 p=ROOT/'clinical-reasoning'/(c['slug']+'.html');s=BeautifulSoup(p.read_text(),'html.parser')
 ids=[x['id'] for x in s.select('[id]')];assert len(ids)==len(set(ids)),p
 groups=s.select('.rr-development');assert len(groups)==len(c['stages']),p
 for j,g in enumerate(groups):
  assert g.find('h2',recursive=False), 'Bookmarkable development heading missing'
  q=g.select('.rr-step');assert 1<=len(q)<=2
  expected=c['opening'] if j==0 else c['stages'][j-1][4]
  assert g.select_one('.rr-case-update').get_text()==expected,p
  assert list(g.children).index(g.select_one('.rr-case-update'))<list(g.children).index(q[0])
  for step in q:
   assert step.select_one('fieldset legend') and len(step.select('input[type=radio]'))==3
   assert expected not in step.select_one('.rr-answer').get_text()
  questions+=len(q);developments+=1
 assert s.select_one('#outcome p').get_text()==c['stages'][-1][4]
 assert len(s.select('.rr-resources'))==len(c['stages'])
 assert all(s.select_one(k) for k in ['.ref-section .ref-acc ol','.glossary-section .glossary-acc','nav.dd-toc','.hero-meta'])
 assert 'None' not in s.select_one('meta[property="article:published_time"]')['content']
 for e in s.select('[href], [src], source[srcset]'):
  href=e.get('href') or e.get('src') or e.get('srcset');u=urlsplit(href)
  if u.scheme or u.netloc or href.startswith('data:'):continue
  if not u.path:
   if u.fragment:assert unquote(u.fragment) in ids,(p,href)
   continue
  if u.path.startswith('/'):
   target=ROOT/unquote(u.path.lstrip('/'))
   assert target.is_file() or (target/'index.html').is_file() or target.with_suffix('.html').is_file(),(p,href)
 for kind in ['case','phone','algorithm']:
  svg=ROOT/'images/clinical-reasoning'/(c['slug']+'-'+kind+'.svg');tree=ET.parse(svg)
  assert tree.find('{http://www.w3.org/2000/svg}title') is not None
  assert tree.find('{http://www.w3.org/2000/svg}desc') is not None
  images=tree.findall('.//{http://www.w3.org/2000/svg}image');assert images and all(e.attrib['href'].startswith('data:image/png;base64,') for e in images)
  assert svg.with_suffix('.png').is_file(),svg
assert (developments,questions)==(50,62),(developments,questions)
print('PASS: 12 cases, 50 developments, 62 questions, ordered updates, primary references, study hooks, local links and 36 self-contained SVG / PNG pairs.')
