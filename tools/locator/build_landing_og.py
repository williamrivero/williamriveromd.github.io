"""Build the editable 1200×630 landing share image; render SVG to JPG with the browser."""
import json, math, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def build():
 geo=json.loads((ROOT/'data/locator/hero-philippines.json').read_text());g=geo.get('geometry',geo)
 def xy(p):return (735+(p[0]-116)*32,65+(21-p[1])*29)
 path=''.join(''.join(('M' if i==0 else 'L')+','.join(f'{v:.1f}' for v in xy(p)) for i,p in enumerate(ring))+'Z' for poly in g['coordinates'] for ring in poly)
 logo=(ROOT/'brand/care-loop-v2/master/rcm-horizontal-reverse.svg').read_text();logo=re.sub(r'<\?xml[^>]*>','',logo);logo=re.sub(r'<svg\b', '<svg x="64" y="48" width="290" height="56"',logo,count=1);logo=re.sub(r' width="[^"]*"| height="[^"]*"','',logo,count=0) if False else logo
 # Original logo uses a viewBox only; explicit viewport keeps its proportions.
 pins=''.join(f'<g transform="translate({x},{y})"><circle r="24" fill="#8ad6ca" opacity=".14"/><path d="M0 16C-22-5-12-22 0-22S22-5 0 16" fill="#abe6d8"/><circle cy="-7" r="5" fill="#173c48"/></g>' for x,y in [xy(p) for p in [[120.98,14.6],[120.59,16.4],[123.9,10.3],[122.56,10.7],[125.61,7.1],[124.65,8.5]]])
 dots=''.join(f'<circle cx="{x}" cy="{y}" r="1.5" fill="#93dfd2" opacity="{.04+.12*math.exp(-((x-660)/55)**2):.3f}"/>' for x in range(580,730,9) for y in range(0,630,9))
 svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><defs><linearGradient id="bg"><stop stop-color="#101c31"/><stop offset=".6" stop-color="#0b1729"/><stop offset="1" stop-color="#123b40"/></linearGradient><linearGradient id="title"><stop stop-color="#edcb79"/><stop offset="1" stop-color="#9edbd5"/></linearGradient></defs><rect width="1200" height="630" fill="url(#bg)"/>{dots}{logo}<g font-family="Arial,Helvetica,sans-serif"><text x="64" y="187" font-size="14" letter-spacing="3" fill="#9edbd5">FIND CARE ACROSS THE PHILIPPINES</text><text x="60" y="286" font-size="72" font-weight="700" letter-spacing="-3" fill="#f3f6fa">Kidney care.</text><text x="60" y="367" font-size="72" font-weight="700" letter-spacing="-3" fill="url(#title)">Within reach.</text><rect x="64" y="404" width="70" height="4" rx="2" fill="#edcb79"/><text x="64" y="460" font-size="23" fill="#c0d0de">Dialysis · Transplant · Primary care</text><text x="64" y="497" font-size="23" fill="#c0d0de">Medicines · Blood services · Support</text><text x="64" y="577" font-size="17" fill="#9edbd5">renalcarematters.com/kidney-care/</text></g><path d="{path}" fill="#245561" stroke="#87c7ca" stroke-width=".7"/>{pins}</svg>'''
 out=ROOT/'images/og/kidney-care-landing.svg';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(svg)
if __name__=='__main__':build()
