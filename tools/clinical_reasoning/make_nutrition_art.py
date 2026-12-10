#!/usr/bin/env python3
"""Editorial card art for the renal nutrition cases (Dec 10 2026).
Illustrated, not photographic: the original twelve cards use AI-generated photos made on the Mac;
these flat illustrations stand in until photo art is commissioned. Same 900 x 506 frame."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from tools.clinical_reasoning.render_tiles import icons
from tools.clinical_reasoning.render_visuals import Canvas,LOGO
from tools.clinical_reasoning.content import CASES
SCENES={'ckd-stage-4-plant-forward-plate':('plate','kidney','#2E6B3E'),
        'hemodialysis-wasting-filipino-plate':('plate','machine','#21565B'),
        'pd-diabetes-weight-semaglutide':('bag','plate','#3B4E8C')}
out=ROOT/'images/clinical-reasoning'
for n,c in enumerate(CASES):
    if c['slug'] not in SCENES:continue
    a,b,tint=SCENES[c['slug']]
    s=Canvas(900,506,c['topic']+' — fictional editorial illustration','Flat editorial illustration for a fictional renal nutrition teaching case; not a patient photograph or diagnostic image.')
    s.parts.append(f'<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#102941"/><stop offset="1" stop-color="{tint}"/></linearGradient></defs><rect width="900" height="506" fill="url(#bg)"/><circle cx="640" cy="200" r="260" fill="#F2D58A" opacity=".07"/><circle cx="230" cy="290" r="190" fill="#9ED9C7" opacity=".09"/>')
    s.parts.append('<path d="M80 372H820" stroke="#A6DBCF" stroke-opacity=".2" stroke-width="2"/>')
    s.parts.append(f'<g transform="translate(200 95) scale(1.15)">{icons[a]}</g><g transform="translate(560 140) scale(.82)">{icons[b]}</g>')
    s.parts.append('<path d="M440 246h62m-14-14 14 14-14 14" fill="none" stroke="#F2D58A" stroke-width="5" stroke-linecap="round"/>')
    s.text(45,440,c['topic'].upper(),810,22,'#E9F3EC',True)
    s.text(45,476,'RENAL ROUNDS  /  '+str(n+1).zfill(2)+'  /  RENAL NUTRITION',810,16,'#B9D3CF')
    s.rect(40,30,62,62,'#FAF7F0',r=12)
    s.parts.append(f'<image x="48" y="38" width="46" height="46" href="data:image/png;base64,{LOGO}"/>')
    s.save(out/(c['slug']+'-editorial.svg'))
    print('wrote',c['slug'])
