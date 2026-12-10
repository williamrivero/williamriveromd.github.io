#!/usr/bin/env python3
"""Render case-data teaching graphics and standalone SVG decision algorithms.
All measurements come from visual_data.py; no simulated imaging or interpolation.
PNG companions: node tools/clinical_reasoning/render_png.cjs (Playwright required).
"""
from pathlib import Path
import sys,html,base64,json
from PIL import ImageFont
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from tools.clinical_reasoning.content import CASES
from tools.clinical_reasoning.visual_data import VISUALS
from tools.clinical_reasoning.sources import EXTRA_REFS
NAVY='#071B42';TEAL='#008C82';IVORY='#FAF7F0';INK='#24384D';GRAY='#506073';LINE='#C4D2D3';SOFT='#E2F0EB';AMBER='#986026'
FONT=Path('/System/Library/Fonts/Supplemental/Arial.ttf')
BOLD=Path('/System/Library/Fonts/Supplemental/Arial Bold.ttf')
if not FONT.exists():  # Linux: Liberation Sans is metric-compatible with Arial, so wrapping is identical.
    FONT=Path('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf');BOLD=Path('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf')
# Canonical artwork is embedded, not redrawn.
LOGO=base64.b64encode((ROOT/'brand/care-loop-v2/master/rcm-icon-192.png').read_bytes()).decode()

def wrap(text,width,size,bold=False):
    font=ImageFont.truetype(str(BOLD if bold else FONT),size)
    lines=[];line=''
    for word in text.split():
        test=(line+' '+word).strip()
        if font.getlength(test)>width and line:lines.append(line);line=word
        else:line=test
    if line:lines.append(line)
    return lines
class Canvas:
    def __init__(self,w,h,title,desc):
        self.w=w;self.h=h;self.parts=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{html.escape(title)}</title><desc>{html.escape(desc)}</desc><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="{TEAL}"/></marker></defs>'];self.rect(0,0,w,h,IVORY,r=0)
    def rect(self,x,y,w,h,fill,stroke='none',r=16):self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>')
    def text(self,x,y,text,width,size=24,color=INK,bold=False,leading=None):
        lines=wrap(text,width,size,bold);lead=leading or size*1.3
        self.parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{700 if bold else 400}">'+''.join(f'<tspan x="{x}" dy="{0 if i==0 else lead}">{html.escape(line)}</tspan>' for i,line in enumerate(lines))+'</text>')
        return y+(len(lines)-1)*lead
    def path(self,d,arrow=True,stroke=TEAL):self.parts.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="3"'+(' marker-end="url(#arrow)"' if arrow else '')+'/>')
    def brand(self,x=46,y=30):
        self.parts.append(f'<image x="{x}" y="{y}" width="54" height="54" href="data:image/png;base64,{LOGO}"/>');self.text(x+72,y+24,'RENAL CARE MATTERS',self.w-x-130,18,NAVY,True);self.text(x+72,y+48,'RENAL ROUNDS · FICTIONAL TEACHING CASE',self.w-x-130,13,GRAY,True)
    def save(self,path):path.write_text(''.join(self.parts)+'</svg>')

def source_footer(s,c,y,size=16):
    s.text(46,y,'Teaching synthesis • Read the case and its primary references',s.w-92,size,NAVY,True)
    s.text(46,y+30,'renalcarematters.com/clinical-reasoning/',s.w-92,size,GRAY)
    s.text(46,y+54,c['slug'],s.w-92,size,GRAY)
    s.text(46,y+84,'© 2026 renalcarematters.com • Not a validated decision rule',s.w-92,size,GRAY)

def case_image(c,v,phone=False):
    w=800 if phone else 1200;h=1740 if phone else 1500;pad=46;cw=w-92
    s=Canvas(w,h,v['title'],v['caption']);s.brand()
    end=s.text(pad,143,v['title'],cw,38 if phone else 47,NAVY,True)
    s.text(pad,end+46,'CASE DATA / DISCUSSION AID',cw,18,TEAL,True)
    chart_y=end+80
    if v['chart']:
        axis,labels,values=v['chart'];s.rect(pad,chart_y,cw,400 if phone else 390,'#FFFFFF',LINE)
        s.text(pad+24,chart_y+40,axis,cw-48,22,NAVY,True)
        left=pad+80;right=w-pad-34;top=chart_y+75;bottom=chart_y+280
        maxval=max(values)*1.23
        for n in range(5):
            val=maxval*n/4;yy=bottom-(bottom-top)*n/4
            s.path(f'M {left} {yy} H {right}',False,LINE)
            s.text(pad+10,yy+5,f'{val:.0f}' if maxval>10 else f'{val:.1f}',65,14,GRAY)
        step=(right-left)/len(values);bar=min(100,step*.52)
        for j,(label,val) in enumerate(zip(labels,values)):
            x=left+step*(j+.5);hh=(bottom-top)*val/maxval
            s.rect(x-bar/2,bottom-hh,bar,hh,TEAL,r=5)
            s.text(x-bar/2,bottom-hh-12,f'{val:g}',step-8,21,NAVY,True)
            lab=wrap(label,step-12,16)
            for k,t in enumerate(lab):
                font=ImageFont.truetype(str(FONT),16);s.text(x-font.getlength(t)/2,bottom+28+k*20,t,step,16,GRAY)
        s.text(pad+24,chart_y+(378 if phone else 370),'Recorded observations • categorical spacing; no prediction',cw-48,15,GRAY)
        facts_y=chart_y+(422 if phone else 412)
    else:
        s.rect(pad,chart_y,cw,94,SOFT)
        s.text(pad+24,chart_y+35,'HOLD THESE FINDINGS TOGETHER',cw-48,20,TEAL,True)
        s.text(pad+24,chart_y+65,'A single result cannot select the whole treatment plan.',cw-48,20,INK)
        facts_y=chart_y+124
    cols=1 if phone else 2;gap=18;cardw=(cw-gap*(cols-1))/cols
    cardh=134 if phone else 160
    for j,(label,value) in enumerate(v['facts']):
        x=pad+(j%cols)*(cardw+gap);y=facts_y+(j//cols)*(cardh+gap)
        s.rect(x,y,cardw,cardh,'#FFFFFF',LINE)
        yy=s.text(x+22,y+33,label,cardw-44,18,TEAL,True)
        s.text(x+22,yy+34,value,cardw-44,25 if phone else 26,NAVY,True)
    below=facts_y+((len(v['facts'])+cols-1)//cols)*(cardh+gap)+15
    caption_h=70+(len(wrap(v['caption'],cw-48,19 if phone else 21))-1)*(26 if phone else 28)+24
    s.rect(pad,below,cw,caption_h,NAVY)
    s.text(pad+24,below+34,'INTERPRETATION & LIMIT',cw-48,18,'#9BD8CA',True)
    bottom=s.text(pad+24,below+70,v['caption'],cw-48,19 if phone else 21,'#FFFFFF',False,26 if phone else 28)
    # Keep a stable roomy footer; captions are checked against this boundary.
    if bottom>h-175:raise ValueError('Caption overflow '+c['slug'])
    source_footer(s,c,h-130,15)
    return s

def algorithm(c,v):
    s=Canvas(900,1800,v['title']+' — teaching algorithm',v['caption']);s.brand()
    s.text(46,135,v['title'],808,34,NAVY,True)
    s.text(46,221,'CLINICAL DECISION ALGORITHM · REASSESS AS THE CASE CHANGES',808,15,TEAL,True)
    def box(x,y,w,h,title,body,urgent=False):
        s.rect(x,y,w,h,'#FFF' if not urgent else '#FFF5E8',AMBER if urgent else LINE)
        yy=s.text(x+22,y+33,title,w-44,16,AMBER if urgent else TEAL,True)
        end=s.text(x+22,yy+34,body,w-44,22,NAVY,False,29)
        if end>y+h-15:raise ValueError('Algorithm overflow '+c['slug']+' '+title)
    box(160,260,580,128,'FIRST: LOOK FOR DANGER',v['condition'])
    s.path('M450 388 V412 H240 V448');s.path('M450 412 H660 V448')
    s.text(130,430,'YES',80,17,AMBER,True);s.text(716,430,'NO',80,17,TEAL,True)
    box(46,450,388,240,'IMMEDIATE CARE',v['urgent'],True)
    box(466,450,388,240,'ASSESS THE PRESENTATION',v['assess'])
    s.path('M240 690 V726 H450 V760');s.path('M660 690 V726 H450',False)
    s.text(475,749,'After stabilization / as appropriate',375,14,GRAY)
    box(160,762,580,172,'INTEGRATE & REASSESS',v['integrate'])
    s.path('M450 934 V978')
    box(160,980,580,145,'NEXT DECISION',v['decide'])
    s.path('M450 1125 V1152 H240 V1190');s.path('M450 1152 H660 V1190')
    s.text(130,1174,'YES',80,17,TEAL,True);s.text(716,1174,'NO',80,17,TEAL,True)
    box(46,1192,388,240,'PROCEED WITH REVIEW',v['proceed'])
    box(466,1192,388,240,'REVISE / ESCALATE',v['revise'])
    s.text(46,1476,'Every route requires repeat assessment and a named owner.',808,21,NAVY,True)
    s.text(46,1515,'No universal dose, treatment threshold or guaranteed local service is implied.',808,18,GRAY)
    # Source identifiers remain present even in the standalone downloaded file.
    from tools.clinical_reasoning.build import REFS
    labels={'ckd':'KDIGO CKD (2024)','aki':'KDIGO AKI (2012)','hd-fluid':'UKKA fluid in hemodialysis (2019)','ada':'ADA Standards of Care (2026)','glomerular':'KDIGO glomerular diseases (2021)','anca':'KDIGO ANCA vasculitis (2024)','sodium':'European hyponatremia guideline (2014)','sodium-review':'Martin-Grace et al., hyponatremia (2022)','hyperkalemia':'UKKA hyperkalemia (2026)','catheter':'IDSA catheter-related infection (2009)','vascular-access':'KDOQI vascular access, 2019 update (2020)','transplant':'KDIGO transplant recipients (2009)','pd':'ISPD peritonitis (2022)','nutrition':'ESPEN hospitalized kidney disease (2024)','heart-failure':'ESC acute heart failure messages (2021)','heart-failure-current':'ESC heart failure pocket guidelines (2026)'}
    from tools.clinical_reasoning.nutrition_cases import REF_LABELS
    labels.update(REF_LABELS)
    from tools.clinical_reasoning.role_cases import REF_LABELS as _RL
    labels.update(_RL)
    keys=[]
    for k in c['sources']:
        dest=REFS[k][1];keys.append((k,dest))
    sy=1550
    for k,dest in keys:
        url=dest if dest.startswith('https://') else 'https://doi.org/'+dest
        label=labels[k]+' • '+(dest if not dest.startswith('https://') else 'Open primary source')
        s.parts.append('<a href="'+html.escape(url,quote=True)+'">')
        sy=s.text(46,sy,label,808,14,GRAY)+21
        s.parts.append('</a>')
    if sy>1655:raise ValueError('References overflow '+c['slug'])
    source_footer(s,c,1662,14)
    return s

def main():
    out=ROOT/'images/clinical-reasoning';out.mkdir(exist_ok=True,parents=True)
    only=set(sys.argv[1:])  # optional slugs: render just these cases
    for c,v in zip(CASES,VISUALS):
        if only and c['slug'] not in only:continue
        case_image(c,v).save(out/(c['slug']+'-case.svg'))
        case_image(c,v,True).save(out/(c['slug']+'-phone.svg'))
        algorithm(c,v).save(out/(c['slug']+'-algorithm.svg'))
    print(f'Rendered teaching images, phone companions and SVG algorithms for {len(only) or len(CASES)} cases')
if __name__=='__main__':main()
