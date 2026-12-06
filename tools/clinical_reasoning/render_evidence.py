"""Deterministic case plots and calibrated synthetic ECGs, never fake scans."""
from pathlib import Path
import sys,base64,html,json
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from tools.clinical_reasoning.evidence import EVIDENCE
OUT=ROOT/'images/clinical-reasoning/evidence';OUT.mkdir(exist_ok=True)
logo=base64.b64encode((ROOT/'brand/care-loop-v2/master/rcm-icon-192.png').read_bytes()).decode()
E=html.escape

def start(w,h,title):return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{E(title)}</title><desc>Teaching evidence for a fictional case; interpret before reading the explanation.</desc><rect width="100%" height="100%" fill="#fff"/>']
def text(p,x,y,t,size=23,color='#173346'):p.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" fill="{color}">{E(str(t))}</text>')
def end(p,w,h,name):
 p.append(f'<image x="22" y="{h-48}" width="30" height="30" href="data:image/png;base64,{logo}"/>');text(p,64,h-27,'RENAL CARE MATTERS · TEACHING EVIDENCE',15);p.append('</svg>');(OUT/name).write_text(''.join(p))
for file,title in [('urine-field','Microscopy field'),('access-model','External access inspection — AI-generated training model'),('effluent-model','Fluid appearance — AI-generated teaching simulation'),('catheter-anatomy','Tunneled right-IJV catheter · anatomical teaching illustration')]:
 p=start(900,710,title);text(p,28,40,title,22)
 data=base64.b64encode((OUT/(file+'.jpg')).read_bytes()).decode()
 p.append(f'<image x="25" y="65" width="850" height="575" preserveAspectRatio="xMidYMid meet" href="data:image/jpeg;base64,{data}"/>')
 end(p,900,710,file+'.svg')
for (i,j),e in EVIDENCE.items():
 if e['kind']!='chart':continue
 panels=e['data'];h=100+len(panels)*245;p=start(900,h,e['title']);text(p,30,40,e['title'],28)
 for k,(label,points) in enumerate(panels):
  y=75+k*245;text(p,30,y+15,label,22);top=y+40;bottom=y+170;maximum=max(v for _,v in points)*1.2
  for f in [0,.5,1]:
   yy=bottom-f*(bottom-top);p.append(f'<path d="M100 {yy}H840" stroke="#d2dedf"/>');text(p,30,yy+6,round(maximum*f,1),16)
  coords=[(150+n*600/max(1,len(points)-1),bottom-v/maximum*(bottom-top)) for n,(_,v) in enumerate(points)]
  if 'range' not in points[0][0]:p.append('<polyline points="'+' '.join(f'{x},{yy}' for x,yy in coords)+'" fill="none" stroke="#008c82" stroke-width="4"/>')
  for (label2,v),(x,yy) in zip(points,coords):
   p.append(f'<circle cx="{x}" cy="{yy}" r="6" fill="#008c82"/>');text(p,x-15,yy-12,v,22);text(p,max(95,x-75),bottom+30,label2,17)
 end(p,900,h,f'evidence-{i}-{j}.svg')

def strip(p,y,width,label):
 # 5 SVG units = 1 mm; 125 units = 1 second; 50 units = 1 mV.
 text(p,30,y+25,label,22)
 top=y+42;bottom=y+230;baseline=y+170
 for x in range(100,851,5):p.append(f'<path d="M{x} {top}V{bottom}" stroke="{("#e8a7b4" if (x-100)%25==0 else "#f6dfe5")}" stroke-width=".7"/>')
 for yy in range(top,bottom+1,5):p.append(f'<path d="M100 {yy}H850" stroke="{("#e8a7b4" if (yy-top)%25==0 else "#f6dfe5")}" stroke-width=".7"/>')
 p.append(f'<path d="M45 {baseline}h8v-50h25v50h8" fill="none" stroke="#182c38" stroke-width="2"/>')
 text(p,25,baseline+30,'1 mV',16)
 d=f'M100 {baseline}'
 for x in range(140,800,100):
  # QRS begins at x and ends at x+width. No hidden timing interpolation.
  d+=f' L{x-22} {baseline} Q{x-16} {baseline-8} {x-10} {baseline} L{x} {baseline} L{x+width*.15} {baseline+7} L{x+width*.45} {baseline-47} L{x+width*.72} {baseline+15} L{x+width} {baseline}'
  peak=43 if width==20 else 22
  d+=f' L{x+width+14} {baseline} Q{x+width+24} {baseline-peak*.15} {x+width+30} {baseline-peak} Q{x+width+36} {baseline-peak*.15} {x+width+46} {baseline}'
 d+=' L850 '+str(baseline)
 p.append(f'<path d="{d}" fill="none" stroke="#172632" stroke-width="2.2" stroke-linejoin="round"/>')
 text(p,100,bottom+26,'25 mm/s · 10 mm/mV · small square = 40 ms',17)
for paired,name in [(False,'ecg-before.svg'),(True,'ecg-pair.svg')]:
 h=710 if paired else 420;p=start(900,h,'Recorded sequence: synthetic rhythm-strip exercise');text(p,30,36,'CALIBRATED TEACHING SIMULATION · NOT A PATIENT ECG',20)
 strip(p,50,20,'A · Before initial treatment')
 if paired:strip(p,340,10,'B · After initial treatment')
 end(p,900,h,name)
# Explicit calibration ledger makes the synthetic measurement check reproducible.
(OUT/'ecg-calibration.json').write_text(json.dumps({'units_per_mm':5,'paper_speed_mm_s':25,'gain_mm_mV':10,'qrs_A_units':20,'qrs_B_units':10,'qrs_A_ms':160,'qrs_B_ms':80,'rr_units':100,'rate_per_min':75,'validation':'Geometry checked against stated scale; synthetic schematic, not a clinically validated waveform dataset.'},indent=2)+'\n')
print('Rendered evidence wrappers, case plots and calibrated ECG strips')
