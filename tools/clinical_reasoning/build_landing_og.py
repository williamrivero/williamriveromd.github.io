#!/usr/bin/env python3
"""Matching RCM Renal Rounds landing share card from verified library counts."""
from pathlib import Path
import sys
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from tools.clinical_reasoning.content import CASES
from tools.clinical_reasoning.evidence import QUESTION_TOTAL
from tools.clinical_reasoning.landing_composition import CATEGORIES
im=Image.new('RGB',(1200,630),'#0b1829');d=ImageDraw.Draw(im)
reg='/System/Library/Fonts/Supplemental/Arial.ttf';bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
import os
if not os.path.exists(reg):reg='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf';bold='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def text(x,y,s,size,fill='#eef7f7',b=False):d.text((x,y),s,font=ImageFont.truetype(bold if b else reg,size),fill=fill)
logo=Image.open(ROOT/'brand/care-loop-v2/master/rcm-icon-192.png').convert('RGBA');logo.thumbnail((68,68));im.paste(logo,(58,32),logo)
text(145,39,'RENAL CARE MATTERS',22,b=True);text(145,70,'BROADEN • PHILIPPINE NEPHROLOGY PRACTICE',14,'#9bd5c8')
text(58,138,'Renal Rounds',79,b=True);text(60,242,'A patient. New information. Your next decision.',29,'#badfd3')
text(60,299,f'{len(CASES)} fictional cases • {QUESTION_TOTAL} questions • Free, no account',22,'#a5bdcd')
for i,(_,label,_,indices,_) in enumerate(CATEGORIES):
 x=60+i*280;d.rounded_rectangle((x,378,x+253,488),radius=9,fill='#1b2d3e',outline='#40636b',width=1);d.line((x,433,x+253,433),fill='#0a1422',width=2)
 text(x+21,390,str(len(indices)),42,'#b5e4d4');text(x+21,450,label,17,'#d5e3ed')
text(60,540,'Case images • SVG algorithms • Linked tools and primary references',21,'#b8d3dc')
text(60,585,'renalcarematters.com/clinical-reasoning/',17,'#9fb8c7')
out=ROOT/'images/og/renal-rounds-landing.jpg';out.parent.mkdir(parents=True,exist_ok=True);im.save(out,quality=94,subsampling=0);print(out.relative_to(ROOT))
