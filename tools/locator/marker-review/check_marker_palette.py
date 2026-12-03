#!/usr/bin/env python3
"""Dependency-free WCAG + Machado 2009 severity-100 CVD / CIELAB ΔE76 audit."""
import json, math, pathlib, itertools, argparse
ROOT=pathlib.Path(__file__).resolve().parent
MATRICES={'deuteranopia':((.367322,.860646,-.227968),(.280085,.672501,.047413),(-.011820,.042940,.968881)), 'protanopia':((.152286,1.052583,-.204868),(.114503,.786281,.099216),(-.003882,-.048116,1.051998))}
def rgb(h): return [int(h[i:i+2],16)/255 for i in (1,3,5)]
def linear(x): return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
def encoded(x): return 12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055
def sim(h,mode):
 c=list(map(linear,rgb(h))); return '#'+''.join(f'{round(encoded(max(0,min(1,sum(a*b for a,b in zip(row,c)))))*255):02x}' for row in MATRICES[mode])
def lum(h): return sum(a*linear(b) for a,b in zip((.2126,.7152,.0722),rgb(h)))
def contrast(a,b):
 x,y=sorted((lum(a),lum(b))); return (y+.05)/(x+.05)
def lab(h):
 r,g,b=map(linear,rgb(h)); xyz=((.4124564*r+.3575761*g+.1804375*b)/.95047,.2126729*r+.7151522*g+.072175*b,(.0193339*r+.119192*g+.9503041*b)/1.08883)
 x,y,z=[v**(1/3) if v>216/24389 else (24389/27*v+16)/116 for v in xyz]; return (116*y-16,500*(x-y),200*(y-z))
def audit(p):
 result={'method':'Machado 2009 severity 100, linear sRGB, gamut clipping; CIELAB D65 ΔE76; threshold 12. Not a clinical vision assessment.', 'themes':{}}
 for theme in ['Light','Dim','Dark']:
  rows=p['markers']; colors={r['type']:r['color'][theme] for r in rows}; modes={}
  for mode in ['normal',*MATRICES]:
   labs={k:lab(sim(v,mode) if mode!='normal' else v) for k,v in colors.items()}; pairs=[]
   for a,b in itertools.combinations(labs,2):
    de=math.dist(labs[a],labs[b]); pairs.append({'a':a,'b':b,'delta_e':round(de,2)})
   modes[mode]={'minimum':min(pairs,key=lambda x:x['delta_e']),'flagged':[x for x in pairs if x['delta_e']<12]}
  result['themes'][theme]={'pairs':modes,'markers':{k:{'fill_vs_white':round(contrast('#ffffff',v),3),'glyph_vs_outline':round(contrast('#ffffff',next(r['outline'] for r in rows if r['type']==k)),3),'outline':next(r['outline'] for r in rows if r['type']==k),'map_contrast':{surface:round(contrast(v,bg),3) for surface,bg in p['basemap'][theme].items()}} for k,v in colors.items()}}
 return result
if __name__=='__main__':
 ap=argparse.ArgumentParser(); ap.add_argument('--write',action='store_true'); a=ap.parse_args(); p=json.loads((ROOT/'marker-palette.json').read_text()); report=audit(p)
 if a.write: (ROOT/'palette-report.json').write_text(json.dumps(report,indent=2)+'\n')
 for theme,t in report['themes'].items():
  print(theme, 'glyph/outline minimum',min(v['glyph_vs_outline'] for v in t['markers'].values()))
  for mode,v in t['pairs'].items(): print(' ',mode,'minimum',v['minimum'],'flags',len(v['flagged']))
  print('  Fill/map <3:', ', '.join(k for k,v in t['markers'].items() if min(v['map_contrast'].values())<3),'(dual rim required)')
 assert all(v['glyph_vs_outline']>=4.5 for t in report['themes'].values() for v in t['markers'].values()), 'White glyph/outline contrast failed'
 assert len(p['markers'])==17 and len({r['glyph'] for r in p['markers']})==17
 for r in p['markers']:
  v=report['themes']['Light']['markers'][r['type']]; print(r['type'],r['color']['Light'],v['outline'],'glyph/outline',v['glyph_vs_outline'],'fill/white',v['fill_vs_white'])
 print('PASS: 17 unique glyphs; all white/outline ratios >=4.5. CVD/map warnings remain review items, not a color-only pass.')
