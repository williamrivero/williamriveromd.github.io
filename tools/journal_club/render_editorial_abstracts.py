#!/usr/bin/env python3
"""Render the approved evidence-poster identity as self-contained SVG masters.

Clinical facts remain in content.json / layout.json; editorial.json controls the
headline and graphic. Pillow is used only for bundled-font measurements. Every
text block is measured; charts share a zero origin or an explicit log ratio axis.
"""
import argparse
import base64
import hashlib
import html
import json
import math
import re
from functools import lru_cache
from pathlib import Path
from PIL import ImageFont

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).parent / 'visual_abstracts'
OUT = ROOT / 'images/journal-club/va'
FONTS = DATA / 'editorial-fonts'
INK, TEAL, PAPER, RED, MUTED = '#101C2B', '#007E83', '#F4F0E6', '#C9442F', '#45515D'
CONTENT = json.loads((DATA/'content.json').read_text())
LAYOUT = json.loads((DATA/'layout.json').read_text())
EDITORIAL = json.loads((DATA/'editorial.json').read_text())

@lru_cache(None)
def font(size, weight=400, display=False):
    return ImageFont.truetype(str(FONTS/('display.ttf' if display else f'sans-{weight}.ttf')), size)

def measure(text, size, weight=400, display=False):
    # Anton's en dash is visually hyphen-like. Use Inter Bold for that glyph only,
    # with the same advance widths used by the SVG fallback below.
    if display and '–' in text:
        return sum(font(size,weight,True).getlength(run) for run in text.split('–')) + text.count('–')*font(size,700,False).getlength('–')
    return font(size,weight,display).getlength(text)

def wrap(text, width, size, weight=400, display=False):
    lines=[]
    for para in str(text).split('\n'):
        line=''
        for word in re.findall(r'[^\s\u00a0]+(?:\u00a0[^\s\u00a0]+)*', para):
            candidate=(line+' '+word).strip()
            if measure(candidate,size,weight,display)>width and line:
                lines.append(line);line=word
            else:line=candidate
            if measure(line,size,weight,display)>width:
                raise ValueError(f'Unbreakable text exceeds {width}: {line}')
        lines.append(line)
    return lines

def escaped(s): return html.escape(str(s),quote=True)

def glyph_text(text, display=False):
    """Shared glyph fallback; keep every other character in the display face."""
    value = escaped(text)
    return value.replace('–', '<tspan font-family="RCM Sans" font-weight="700">–</tspan>') if display else value

class Canvas:
    def __init__(self,width): self.width=width;self.parts=[];self.boxes=[];self.scientific_italics=False
    def rect(self,x,y,w,h,fill,stroke=None):
        self.parts.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}"'+(f' stroke="{stroke}"' if stroke else '')+'/>')
    def line(self,x,y,x2,y2,color=INK,width=1,dash=None):
        self.parts.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{color}" stroke-width="{width}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def circle(self,x,y,r,color):self.parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{color}"/>')
    def text(self,text,x,y,width,size=27,weight=400,color=INK,display=False,leading=1.3):
        lines=wrap(text,width,size,weight,display)
        f=font(size,weight,display)
        # SVG uses a baseline. The actual glyph bounds keep all fonts aligned at top.
        baseline=y-f.getbbox('H',anchor='ls')[1]
        for i,line in enumerate(lines):
            rich=glyph_text(line,display)
            if not display and re.search(r'\b(Staphylococcus|aureus)\b',line):
                self.scientific_italics=True
                rich=re.sub(r'\b(Staphylococcus|aureus)\b',r'<tspan font-style="italic">\1</tspan>',rich)
            yy=baseline+i*size*leading
            self.parts.append(f'<text x="{x:.2f}" y="{yy:.2f}" font-family="{"RCM Display" if display else "RCM Sans"}" font-size="{size}" font-weight="{400 if display else weight}" fill="{color}">{rich}</text>')
            self.boxes.append([x,y+i*size*leading,measure(line,size,weight,display),size*leading,line])
        return y+len(lines)*size*leading
    def label(self,t,x,y,width,color=INK,size=23):return self.text(t.upper(),x,y,width,size,700,color,leading=1.2)
    def fitted(self,t,x,y,width,size=80,minsize=35,color=TEAL,display=True):
        while measure(t,size,900,display)>width and size>minsize:size-=1
        if measure(t,size,900,display)>width:raise ValueError(t)
        return self.text(t,x,y,width,size,900,color,display,1.15)
    def finish(self,height,title,description):
        styles=[]
        for name,weight,family in [('display.ttf',400,'RCM Display')]+[(f'sans-{w}.ttf',w,'RCM Sans') for w in (400,500,700,900)]:
            encoded=base64.b64encode((FONTS/name).read_bytes()).decode()
            styles.append(f"@font-face{{font-family:'{family}';font-style:normal;font-weight:{weight};src:url(data:font/ttf;base64,{encoded}) format('truetype')}}")
        if self.scientific_italics:
            encoded=base64.b64encode((FONTS/'sans-500-italic.ttf').read_bytes()).decode()
            styles.append(f"@font-face{{font-family:'RCM Sans';font-style:italic;font-weight:500;src:url(data:font/ttf;base64,{encoded}) format('truetype')}}")
        for x,y,w,h,t in self.boxes:
            if x<0 or x+w>self.width+1 or y<0 or y+h>height+1:raise ValueError(f'Outside canvas: {t}')
        return '\n'.join([f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{height}" viewBox="0 0 {self.width} {height}" role="img" aria-labelledby="title desc">',f'<title id="title">{escaped(title)}</title>',f'<desc id="desc">{escaped(description)}</desc>','<style>'+''.join(styles)+'</style>',f'<rect width="{self.width}" height="{height}" fill="{PAPER}"/>']+self.parts+['</svg>',''])

def chart(c,slug,x,y,w,phone):
    cfg=EDITORIAL[slug]['chart'];e=CONTENT[slug];kind=cfg['type']
    y=c.label(cfg['title'],x,y,w,size=22 if phone else 27)+10
    y=c.text(cfg['unit'],x,y,w,22 if phone else 25,color=MUTED)+25
    covered=[]
    if kind in ('bars','dual-bars'):
        groups=cfg.get('groups',[cfg]);labels=cfg['labels'];maxv=cfg.get('max',100)
        labelwidth=cfg.get("labelwidth",190 if phone else 205)
        barwidth=w-labelwidth-(115 if phone else 160)
        for group in groups:
            if kind=='dual-bars':y=c.text(group['title'],x,y,w,22,700)+12
            for i,(label,val,disp) in enumerate(zip(labels,group['values'],group['display'])):
                c.fitted(label,x,y+5,labelwidth-12,20 if phone else 24,minsize=17,color=INK,display=False)
                start=x+labelwidth
                c.rect(start,y,barwidth,40,PAPER)
                c.line(start,y+40,start+barwidth,y+40,MUTED,1)
                c.rect(start,y,barwidth*val/maxv,40,TEAL if i==0 else INK)
                c.fitted(disp,start+barwidth+12,y-3,w-labelwidth-barwidth-12,46 if phone else 52,minsize=26,color=TEAL if i==0 else INK)
                y+=66 if kind=='dual-bars' else (73 if len(labels)==3 else 88)
            # Explicit common axis scale for every comparison; no arbitrary truncation.
            c.text('0',x+labelwidth,y-16,40,16,color=MUTED)
            c.text(str(maxv)+('%' if '%' in group['display'][0] else ''),x+labelwidth+barwidth-43,y-16,70,16,color=MUTED)
            y+=16
        covered=[0,1] if kind=='dual-bars' else [0]
    elif kind=='forest':
        ids=cfg['indices'];f=LAYOUT[slug]['forests'];ratios=[f[str(i)] for i in ids]
        lo=min([.5]+[v[1]*.85 for v in ratios]);hi=max([1.5]+[v[2]*1.12 for v in ratios])
        axiswidth=w-(180 if phone else 300)
        def px(v):return x+axiswidth*(math.log(v)-math.log(lo))/(math.log(hi)-math.log(lo))
        top=y
        for label,(est,l,u) in zip(cfg['labels'],ratios):
            c.text(label,x,y,w,22 if phone else 25,700)
            yy=y+49
            c.line(px(l),yy,px(u),yy,TEAL,4);c.line(px(l),yy-7,px(l),yy+7,TEAL,2);c.line(px(u),yy-7,px(u),yy+7,TEAL,2)
            c.rect(px(est)-7,yy-7,14,14,TEAL)
            c.text(f'{est:.2f} ({l:.2f}–{u:.2f})',x+axiswidth+16,yy-16,w-axiswidth-16,19 if phone else 24,700)
            y+=91
        c.line(px(1),top+32,px(1),y-17,MUTED,1,'5 5')
        c.line(x,y-13,x+axiswidth,y-13,MUTED)
        for v in ([.5,1,2,4] if hi>3 else [.5,1,1.5,2,3]):
            if lo<=v<=hi:
                c.line(px(v),y-13,px(v),y-5,MUTED)
                c.text(str(v),px(v)-9,y,w-(px(v)-x),17,color=MUTED)
        y+=30;c.text('Log scale · Reference line at 1 = no association / effect',x,y,w,18,color=MUTED);y+=33
        covered=ids
    elif kind in ('timeline','alert'):
        red=RED if kind=='alert' else TEAL
        if kind=='alert':
            c.rect(x,y,w,60,RED);c.label('RETRACTED',x+16,y+13,w-32,PAPER,29);y+=83
        top=y+10
        for value,label in cfg['events']:
            c.circle(x+7,y+17,7,red)
            c.fitted(value,x+30,y,w-30,43,minsize=30,color=red)
            y=c.text(label,x+30,y+57,w-30,22)+25
        c.line(x+7,top,x+7,y-50,red,2)
        covered=[0,1,2] if kind=='timeline' else [0,1,2]
    elif kind=='mechanism':
        boxw=(w-35)/2
        rows=[]
        for i,(label,(col,row)) in enumerate(zip(cfg['nodes'],[(0,0),(1,0),(1,1),(0,1)])):
            xx=x+(boxw+35)*col;yy=y+row*115
            c.rect(xx,yy,boxw,85,INK if i==0 else TEAL)
            c.text(label,xx+16,yy+22,boxw-32,22 if phone else 28,700,PAPER)
            rows.append((xx,yy))
        # Directional arrows are vector geometry, not font-dependent glyphs.
        for ax,ay,bx,by in [(x+boxw+4,y+42,x+boxw+29,y+42),(x+w-18,y+88,x+w-18,y+110),(x+boxw+29,y+157,x+boxw+4,y+157),(x+18,y+110,x+18,y+88)]:
            c.line(ax,ay,bx,by,INK,2)
            dx,dy=bx-ax,by-ay;length=math.hypot(dx,dy);ux,uy=dx/length,dy/length
            c.line(bx,by,bx-ux*7-uy*4,by-uy*7+ux*4,INK,2)
            c.line(bx,by,bx-ux*7+uy*4,by-uy*7-ux*4,INK,2)
        y+=248;covered=[]
    elif kind=='debate':
        for i,(node,label) in enumerate(zip(cfg['nodes'],cfg['labels'])):
            c.rect(x,y,w,94,INK if i==0 else TEAL)
            c.text(node,x+18,y+14,w-36,33,700,PAPER)
            c.text(label,x+18,y+57,w-36,20,400,PAPER)
            y+=115
        covered=[]
    else:
        c.fitted(cfg['value'],x,y,w,104 if phone else 126,minsize=58)
        y+=130 if phone else 151
        y=c.text(cfg['label'],x,y,w,27 if phone else 33,700)+24
        if kind=='dots':
            gap=min(29,(w-20)/20)
            for i in range(100):c.circle(x+8+(i%20)*gap,y+(i//20)*gap,6,TEAL if i<5 else '#CDCFCB')
            y+=gap*5+12
        covered=[0]
        if slug=='genetic-bias-creatinine-cystatin-egfr':covered=[1]
        if slug=='dialysis-deserts-philippines':covered=[2]
        if slug=='trident-diabetic-nephropathy-classification':covered=[1]
        if slug=='testosterone-measured-gfr-men':covered=[]
    y=c.text(cfg['note'],x,y+10,w,21 if phone else 24,color=MUTED)+12
    return y,covered

def support(c,e,covered,x,y,w,phone,slug):
    rows=[(i,r) for i,r in enumerate(e['results']) if i not in covered]
    if not rows:return y
    c.line(x,y,x+w,y,INK,1);y+=22
    c.label('Also reported',x,y,w,color=MUTED,size=19);y+=35
    origin=y;bottom=y;columns=1 if phone else min(3,len(rows));cardwidth=(w-24*(columns-1))/columns
    for j,(i,r) in enumerate(rows):
        xx=x+(j%columns)*(cardwidth+24)
        yy=origin if not phone else y
        label=r['label']
        if slug=='bicaricu-2-bicarbonate-severe-acidemia' and i==2:
            label='Hodges–Lehmann estimate for the day-2 fluid-balance difference'
        if r['value']:
            yy=c.fitted(r['value'],xx,yy,cardwidth,45 if phone else 51,minsize=24)+8
        yy=c.text(label,xx,yy,cardwidth,21 if phone else 24)+22
        bottom=max(bottom,yy)
        if phone:y=yy
    return bottom

def render(slug,phone=False):
    e=CONTENT[slug];d=EDITORIAL[slug]
    width=720 if phone else 1600;margin=30 if phone else 42;usable=width-2*margin;c=Canvas(width)
    y=c.label('RENAL CARE MATTERS / JOURNAL CLUB',margin,24,usable,size=18 if phone else 26)+15
    c.line(margin,y,width-margin,y,INK,2);y+=22
    y=c.label(d['topic'],margin,y,usable,TEAL,size=18 if phone else 22)+14
    # Trial name is an identifier. The finding gets the strongest hierarchy.
    y=c.fitted(d['name'],margin+24,y,usable-24,39 if phone else 51,minsize=24)+15
    headtop=y
    headsize=49 if phone else 81
    for line in d['headline']:
        yy=c.text(line,margin+24,y,usable-24,headsize,400,INK,True,1.18);y=yy+5
    c.rect(margin,headtop-65,9,y-headtop+65,RED if d['chart']['type']=='alert' else TEAL)
    y+=33
    mainstart=y
    if phone:
        end,covered=chart(c,slug,margin,y,usable,True)
        y=end+23
        c.line(margin,y,width-margin,y,INK,2);y+=24
        y=c.label(d.get('context_label','The study'),margin,y,usable,TEAL,size=22)+19
        for fact in e['who']:
            if fact=='iohexol':continue
            y=c.text(fact,margin,y,usable,23,500)+17
        y=support(c,e,covered,margin,y+10,usable,True,slug)+12
    else:
        left=952;rightx=1050;rightw=width-margin-rightx
        end,covered=chart(c,slug,margin,y,left,False)
        ry=c.label(d.get('context_label','The study'),rightx,y,rightw,TEAL,size=24)+23
        for fact in e['who']:
            if fact=='iohexol':continue
            ry=c.text(fact,rightx,ry,rightw,25,500)+20
        y=max(end,ry)+22
        c.line(1020,mainstart,1020,y-22,INK,2)
        y=support(c,e,covered,margin,y,usable,False,slug)+12
    # A single high-contrast limitation belongs with the result, never hidden in fine print.
    c.line(margin,y,width-margin,y,INK,2);y+=22
    if phone:
        c.rect(margin,y,169,34,RED);c.label('THE LIMIT',margin+10,y+6,149,PAPER,size=22);y+=52
        y=c.text(d['limit'],margin,y,usable,25,500)+24
    else:
        c.rect(margin,y,174,36,RED);c.label('THE LIMIT',margin+12,y+7,150,PAPER,size=23)
        y=max(y+36,c.text(d['limit'],margin+202,y,usable-202,27,500))+25
    hide_verdict=d.get('hide_verdict',False)
    verdict=None
    if not hide_verdict:
        page=(ROOT/'journal-club'/f'{slug}.html').read_text()
        match=re.search(r'<span class="vd (?:chg|inf|pro|hyp|ew)"[^>]*>([^<]+)</span>',page)
        if not match:raise ValueError('Missing verdict '+slug)
        verdict=html.unescape(match.group(1))
        if d.get('split_verdicts'):
            verdict=' / '.join(dict.fromkeys(html.unescape(v) for v in re.findall(r'<span class="vd (?:chg|inf|pro|hyp|ew)"[^>]*>([^<]+)</span>',page)))
    bandy=y;bandparts=len(c.parts)
    if hide_verdict:
        y=c.text(e['meaning'],margin,bandy+25,usable,29 if phone else 34,700,PAPER)+30
    elif phone:
        y=c.label(verdict,margin,bandy+25,usable,'#61D4D0',23)+21
        y=c.text(e['meaning'],margin,y,usable,29,700,PAPER)+30
    else:
        labelw=350
        labelend=c.label(verdict,margin,bandy+29,labelw,'#61D4D0',25)
        y=max(labelend,c.text(e['meaning'],margin+labelw+25,bandy+25,usable-labelw-25,34,700,PAPER))+30
    # Insert the band behind its text.
    c.parts.insert(bandparts,f'<rect x="0" y="{bandy}" width="{width}" height="{y-bandy}" fill="{INK}"/>')
    y+=21
    y=c.text(e['citation'],margin,y,usable,18 if phone else 21,color=MUTED)+14
    y=c.text('Independent appraisal · Our design, not the publisher’s visual abstract.',margin,y,usable,17 if phone else 20,color=MUTED)+12
    if d.get('brand_logo'):
        logo=(ROOT/'brand/care-loop-v2/master/rcm-symbol-color.svg').read_text()
        inner=re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', logo, flags=re.S)
        view=re.search(r'viewBox="([^"]+)"',logo).group(1)
        c.parts.append(f'<svg x="{margin}" y="{y}" width="36" height="36" viewBox="{view}">{inner}</svg>')
        y=c.text('© renalcarematters.com',margin+48,y+7,usable-48,18 if phone else 22,500,MUTED)+24
    else:
        y=c.label('renalcarematters.com',margin,y,usable,TEAL,18 if phone else 22)+24
    height=math.ceil(y)
    desc=e['title']+' '+d['limit']+('' if hide_verdict else ' Verdict: '+verdict+'.')+' '+e['meaning']
    return c.finish(height,e['title'],desc),width,height,len(c.boxes)

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--check',action='store_true');ap.add_argument('--slug');args=ap.parse_args()
    if set(CONTENT)!=set(EDITORIAL):raise ValueError('The collection must cover every appraisal exactly once')
    OUT.mkdir(parents=True,exist_ok=True);manifest=[];changed=[]
    for slug in ([args.slug] if args.slug else CONTENT):
        row={'slug':slug,'headline':EDITORIAL[slug]['headline'],'graphic':EDITORIAL[slug]['chart']['type']}
        for phone in (False,True):
            svg,w,h,n=render(slug,phone);name=f'{slug}-editorial'+('-phone' if phone else '')+'.svg';p=OUT/name
            if not p.exists() or p.read_text()!=svg:
                changed.append(name)
                if not args.check:p.write_text(svg)
            row['phone' if phone else 'desktop']={'file':name,'width':w,'height':h,'textBlocks':n,'sha256':hashlib.sha256(svg.encode()).hexdigest()}
        manifest.append(row)
    if args.check and changed:raise SystemExit('Stale artwork: '+', '.join(changed))
    if not args.check and not args.slug:(DATA/'editorial-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'{len(manifest)} appraisals, {len(manifest)*2} vector compositions; {len(changed)} changed. Text fits checked.')

if __name__=='__main__':main()
