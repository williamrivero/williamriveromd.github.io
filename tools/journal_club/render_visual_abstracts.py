#!/usr/bin/env python3
"""Render all Journal Club graphics using the house's calm, light-only template.

python3 tools/journal_club/render_visual_abstracts.py
Content is intentionally separate from presentation in visual_abstracts/content.json.
Use --check to verify reproducibility without writing. The four full-text SVG paths
remain stable; other pages receive -calm.svg. A stacked version supports phones.
"""
import argparse
import base64
import html
import json
import math
import re
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).resolve().parent / 'visual_abstracts'
VA = ROOT / 'images/journal-club/va'
FULLTEXT = {'achieve-alchemist-spironolactone-dialysis', 'bproad-esprit-intensive-blood-pressure',
            'dialize-outcomes-szc-hemodialysis', 'pig-kidney-xenotransplant-bridge'}
METRICS = json.loads((DATA / 'font-metrics.json').read_text())
NAVY, TEAL, GRAY, LINE = '#1e2a38', '#1A6B72', '#5b6678', '#dde3ec'
PURPLE, LIGHT, TLIGHT, CORAL = '#4B3280', '#efeaf8', '#e3f1f0', '#c45c45'
TYPE = {'title':(46,700), 'header':(34,700), 'label':(24,700), 'number':(34,800), 'body':(21,500), 'arm':(21,700), 'small':(18,500)}
FOOTER = "Our summary and design. Not the publisher's visual abstract."


def measure(s, size, weight=400):
    m = METRICS[str(weight)]
    return sum(m['widths'].get(str(ord(c)), m['widths']['32']) for c in s) * size / m['units']


def wrap(s, width, size, weight=400):
    lines, line = [], ''
    for word in s.split():
        trial = f'{line} {word}' if line else word
        if measure(trial, size, weight) <= width - 5:
            line = trial
            continue
        if line:
            lines.append(line)
            line = ''
        # Citations can contain a DOI longer than one line; retain every character.
        while measure(word, size, weight) > width - 5:
            n = 1
            while n < len(word) and measure(word[:n + 1], size, weight) <= width - 5:
                n += 1
            lines.append(word[:n])
            word = word[n:]
        line = word
    if line:
        lines.append(line)
    return lines


@lru_cache(maxsize=1)
def font_css():
    return ''.join("@font-face{font-family:Inter;src:url(data:font/woff2;base64," +
                   base64.b64encode((DATA / f'inter-{w}.woff2').read_bytes()).decode() +
                   f") format('woff2');font-weight:{w};font-style:normal;}}" for w in [500, 700, 800])


def paragraph(out, text, x, y, width, size=21, weight=500, color=NAVY, leading=None):
    leading = leading or size * 1.35
    lines = wrap(text, width, size, weight)
    out.append(f'<g data-copy="{html.escape(text, quote=True)}">')
    for line in lines:
        out.append(f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" font-weight="{weight}" fill="{color}">{html.escape(line)}</text>')
        y += leading
    out.append('</g>')
    return y



def drawing(kind,x,y):
 if kind=='philippines':
  polys=json.loads((DATA/'philippines.geojson').read_text())['geometry']['coordinates'];points=[p for poly in polys for ring in poly for p in ring];xs=[p[0] for p in points];ys=[p[1] for p in points];scale=80/(max(ys)-min(ys));paths=[]
  for poly in polys:
   for ring in poly:
    paths.append('M'+' L'.join(f'{(p[0]-min(xs))*scale:.2f},{(max(ys)-p[1])*scale:.2f}' for p in ring)+'Z')
  shape='<path d="'+' '.join(paths)+f'" fill="#fbece6" stroke="{CORAL}" stroke-width="1.5"/>'
 else:
  shapes={
   'chair':f'<path d="M12 14v29a9 9 0 0 0 9 9h33l15 19M12 31h18l12 14h15M21 53v18M54 53v18" stroke="{CORAL}" stroke-width="5"/><circle cx="29" cy="12" r="8" fill="#fbece6" stroke="{CORAL}"/><path d="m27 25 14 12h17" stroke="{CORAL}" stroke-width="5"/><rect x="82" y="8" width="32" height="49" rx="5" fill="#e3f1f0"/><path d="M89 17h18v15H89ZM82 40q-13 0-13-14M89 57v14M106 57v14"/>',
   'people':f'<circle cx="25" cy="14" r="10" fill="#fbece6" stroke="{CORAL}"/><path d="M7 69V46a18 18 0 0 1 36 0v23Z" fill="#fbece6" stroke="{CORAL}"/><circle cx="66" cy="24" r="9" fill="#e3f1f0"/><path d="M51 69V52a15 15 0 0 1 30 0v17Z" fill="#e3f1f0"/>',
   'sachets':f'<g stroke="{CORAL}"><path d="M12 6h31v59H12ZM12 12h31M12 59h31" fill="#fbece6"/><path d="M20 29h1m7 8h1m-9 9h1m11 4h1"/></g><path d="M67 6v60" stroke="#4B3280"/><path d="M97 6h31v59H97ZM97 12h31M97 59h31" fill="#e3f1f0"/><path d="M105 29h1m7 8h1m-9 9h1m11 4h1"/>',
   'capsules':f'<g stroke="{CORAL}"><rect x="12" y="5" width="30" height="61" rx="15" fill="#fbece6"/><path d="M13 35h28"/></g><path d="M67 6v60" stroke="#4B3280"/><rect x="97" y="5" width="30" height="61" rx="15" fill="#e3f1f0"/><path d="M98 35h28"/>',
   'fishoil':f'<g stroke="{CORAL}"><rect x="12" y="5" width="30" height="61" rx="15" fill="#fbece6"/><path d="M13 35h28M18 19q7-7 14 0l5-4v9l-5-2q-7 7-14-3Z"/></g><path d="M67 6v60" stroke="#4B3280"/><rect x="97" y="5" width="30" height="61" rx="15" fill="#e3f1f0"/><path d="M98 35h28M111 14q-12 14 0 14 12 0 0-14Z"/>',
   'gauges':f'<g stroke="{CORAL}"><circle cx="28" cy="28" r="24" fill="#fbece6"/><path d="M28 28 14 20M10 64h36V49H10ZM28 52V42"/></g><path d="M73 6v60" stroke="#4B3280"/><circle cx="116" cy="28" r="24" fill="#e3f1f0"/><path d="M116 28 130 16M98 64h36V49H98ZM116 52V42"/>',
   'grid':f'<rect x="8" y="5" width="88" height="62" rx="4" fill="#e3f1f0"/><path d="M30 5v62M52 5v62M74 5v62M8 26h88M8 47h88" stroke="#1A6B72" stroke-width="1"/><path d="M19 55H41V34H74V16" stroke="{CORAL}" stroke-width="4"/>'}
  shape=shapes[kind]
 return f'<g class="study-pictogram" data-topic="{kind}" transform="translate({x} {y})" stroke="{TEAL}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none">{shape}</g>'

def simple(a,kind,x,y,scale=1):
 shapes={
 'book':'<path d="M5 6q18-6 36 0v43q-18-6-36 0ZM41 6q18-6 36 0v43q-18-6-36 0ZM13 17h19m-19 10h19m18-10h19m-19 10h19"/>',
 'calendar':'<rect x="4" y="8" width="60" height="46" rx="5" fill="#fbece6"/><path d="M4 21h60M19 2v13M49 2v13M16 31h8m9 0h8m9 0h5M16 42h8m9 0h8"/>',
 'terrain':'<path d="m3 45 25-35 20 24 12-15 22 26ZM17 26l11 4 9-7"/>',
 'road':'<path d="M12 3 3 53h60L54 3M33 4v9m0 8v9m0 8v11"/>',
 'river':'<path d="M9 2q45 10 14 25T43 54M24 2q45 10 14 25T58 54"/>',
 'homepd':'<path d="m4 25 27-23 27 23M11 21v37h40V21M23 58V40h16v18"/><rect x="69" y="12" width="22" height="29" rx="4"/><path d="M80 3v9M80 41v13q0 9-13 9H51"/>'}
 a.append(f'<g class="study-pictogram" data-topic="{kind}" transform="translate({x} {y}) scale({scale})" stroke="{CORAL}" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round" fill="none">{shapes[kind]}</g>')


def copy(out, value, x, y, width, role='body', color=None, mobile=False):
    size, weight = TYPE[role]
    if mobile and role in ('title','header'): size = {'title':38,'header':30}[role]
    color = color or (PURPLE if role in ('label','header') else TEAL if role=='number' else NAVY)
    out.append(f'<g data-role="{role}">')
    end = paragraph(out,value,x,y,width,size,weight,color,size*1.35)
    out.append('</g>')
    return end


def block(out, label, x, y, width, color=LIGHT):
    height=46
    out.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{color}"/>')
    copy(out,label,x+16,y+32,width-32,'header')
    return y+height


def arm_icon(topic, index, x, y, color):
    fill = '#fbece6' if color==CORAL else TLIGHT if color==TEAL else LIGHT
    if topic in ('sachets',):
        shape=f'<path d="M12 4h42v68H12ZM12 13h42M12 64h42" fill="{fill}"/><path d="M23 29h1m11 9h1m-12 12h1"/>'
    elif topic in ('pill','fishoil','infusion-pill') and not (topic=='infusion-pill' and index==0):
        shape=f'<rect x="14" y="3" width="37" height="69" rx="18" fill="{fill}"/><path d="M15 38h35"/>'
        if topic=='fishoil':shape+=('<path d="M20 23q9-9 18 0l7-5v10l-7-3q-9 9-18-2Z"/>' if index==0 else '<path d="M32 12q-14 18 0 18 14 0 0-18Z"/>')
    elif topic in ('drip','infusion-pill'):
        shape=f'<path d="M34 0v11M34 65v14q0 13 19 13"/><rect x="14" y="11" width="40" height="54" rx="5" fill="{fill}"/><path d="M20 39h28"/>'
        if topic=='drip' and index==1:shape+='<path d="M8 72 62 8" stroke-width="4"/>'
    elif topic in ('gauges','cuff'):
        shape=f'<circle cx="34" cy="27" r="25" fill="{fill}"/><path d="M15 60h39v15H15ZM34 52v8M34 27 '+('19 18' if index==0 else '50 13')+'"/>'
    elif topic in ('dialysis','filter'):
        shape=f'<rect x="17" y="8" width="40" height="59" rx="7" fill="{fill}"/><path d="M25 16v43M33 16v43M41 16v43M49 16v43M17 20H3v50h14M57 55h14V3H57"/>'
        if topic=='filter':shape+=f'<path d="M{3 if index==0 else 71} {8 if index==0 else 72}v22m-5-5 5 5 5-5" stroke-width="3"/>'
        else:shape+=('<path d="M3 38h14m40-12h14" stroke-dasharray="3 4"/>' if index==0 else '<path d="M3 38h14m40-12h14"/>')
    elif topic=='assays':
        if index==0:shape=f'<path d="M29 3h15v73H29Z" fill="{fill}"/><path d="M29 17h15M29 31h15M29 45h15M29 59h15"/>'
        elif index==1:shape=f'<path d="M20 75h48M29 65h31M40 65V44M20 42h39M42 4l21 12-8 14-21-12ZM57 31q24 29-7 34"/>'
        else:shape=f'<path d="M21 3h28M26 3v57a9 9 0 0 0 18 0V3M27 40h16" fill="{fill}"/>'
    elif topic=='sodium':
        shape=f'<circle cx="34" cy="35" r="29" fill="{fill}"/><path d="M34 13v22l{16 if index==0 else 8} {-9 if index==0 else 9}" stroke-width="3"/>'
    else:
        shape=f'<rect x="8" y="10" width="55" height="53" rx="5" fill="{fill}"/><circle cx="35" cy="36" r="13"/><path d="M24 36h22"/>'
    return f'<g class="study-pictogram" data-topic="{topic}-arm" transform="translate({x} {y})" fill="none" stroke="{color}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">{shape}</g>'


def topic_icon(topic, x, y):
    if topic in ('philippines','grid','people','chair'):return drawing(topic,x,y)
    shapes={
      'dna':'<path d="M12 3c0 31 62 39 62 70M74 3c0 31-62 39-62 70M17 14h52M27 29h32M27 46h32M17 62h52"/>',
      'slide':'<rect x="4" y="16" width="90" height="49" rx="5" fill="#fbece6"/><path d="M26 16v49"/><circle cx="59" cy="40" r="15"/><circle cx="54" cy="38" r="3"/><circle cx="65" cy="45" r="4"/>',
      'assays':'<path d="M15 3h23M19 3v55a8 8 0 0 0 16 0V3M20 33h14M58 3h23M62 3v55a8 8 0 0 0 16 0V3M63 43h14"/>',
      'gut':'<path d="M13 9h55q19 0 19 15T67 39H28q-13 0-13 13t16 13h43M13 9Q0 9 0 28t22 19M74 65v15"/><path d="M94 12q18 25 0 51m-3-10 3 10 9-5" stroke="#1A6B72"/>',
      'pig':'<path d="M9 43q0-24 31-24h18l16-12 4 24q17 4 17 17v17H20ZM24 64v15M73 64v15" fill="#fbece6"/><ellipse cx="85" cy="47" rx="15" ry="11"/><path d="M81 44v6M91 44v6"/><circle cx="64" cy="35" r="2"/>',
      'document':'<path d="M13 3h51l18 18v59H13ZM64 3v18h18M25 34h43M25 47h43M25 60h31"/>'}
    if topic not in shapes:return arm_icon(topic,0,x,y,CORAL)
    return f'<g class="study-pictogram" data-topic="{topic}" transform="translate({x} {y})" fill="none" stroke="{CORAL}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">{shapes[topic]}</g>'


def participant_panel(e,s,x,y,width,mobile):
    a=[];simple(a,'calendar' if s['kind']=='model' else 'book',x+width/2-30,y+16,.8)
    y+=104
    design=s['design']
    for i in design:y=copy(a,e['who'][i],x+20,y,width-40,'label',NAVY,mobile)+15
    if not design:y=copy(a,{'case':'Case report','watch':'Evidence review'}.get(s['kind'],'Study design'),x+20,y,width-40,'label',NAVY,mobile)+15
    if s['population']:
        y+=5;kind='philippines' if s['kind']=='model' else 'chair' if 'hemodialysis' in ' '.join(e['who'][i] for i in s['population']) else 'people'
        if s['kind']=='case':
            a.append(f'<g class="study-pictogram" data-topic="patient" transform="translate({x+width/2-30} {y})" fill="#fbece6" stroke="{CORAL}" stroke-width="2.8"><circle cx="28" cy="13" r="12"/><path d="M6 78V49a22 22 0 0 1 44 0v29Z"/></g>')
        else:a.append(topic_icon(kind,x+width/2-40,y))
        y+=112
        for i in s['population']:y=copy(a,e['who'][i],x+20,y,width-40,'label',NAVY,mobile)+16
    for value in s.get('population_supplement',[]):y=copy(a,value,x+20,y,width-40,'body',NAVY,mobile)+15
    return a,y+7


def analysis_panel(e,s,x,y,width,mobile):
    a=[];arms=s['arms'];kind=s['kind']
    if arms:
        heading={'trials':'Each trial compared:','meta-trial':'Included trials compared:','crossover':'Randomized crossover: both treatments','review':'Strategies discussed:','cohort':'Measures compared:','meta-observational':'Observed correction rates:'}.get(kind,'Participants randomly assigned to:')
        y=copy(a,heading,x+20,y+32,width-40,'label',NAVY,mobile)+8
        n=len(arms);centers=[x+width*(i+.5)/n for i in range(n)];fork=kind not in ('cohort','meta-observational')
        if fork:
            stem=x+width/2
            a.append(f'<path d="M{stem} {y}v20" stroke="{CORAL}" stroke-width="9" fill="none"/>')
            for cx in centers:
                a.append(f'<path d="M{stem} {y+20}Q{stem} {y+40} {cx} {y+66}" stroke="{CORAL}" stroke-width="9" fill="none"/><path d="m{cx-11} {y+54} 11 20 11-20" fill="{CORAL}"/>')
            y+=95
        else:y+=14
        for i,cx in enumerate(centers):
            if kind=='three-arm' and i==0:
                a.append(arm_icon(s['topic'],i,cx-56,y,CORAL));a.append(arm_icon(s['topic'],i,cx-20,y+10,CORAL))
            else:a.append(arm_icon(s['topic'],i,cx-36,y,[CORAL,TEAL,PURPLE][i%3]))
        y+=117;ends=[]
        for i,cx in enumerate(centers):
            if mobile and n==3:
                yy=y if not ends else ends[-1]+6
                ends.append(copy(a,arms[i],x+20,yy,width-40,'arm',[CORAL,TEAL,PURPLE][i%3],mobile))
            else:ends.append(copy(a,arms[i],cx-width/n/2+6,y,width/n-12,'arm',[CORAL,TEAL,PURPLE][i%3],mobile))
        y=max(ends)+20
        if kind=='crossover':
            a.append(f'<path d="M{x+width*.28} {y}H{x+width*.72}m-8-5 8 5-8 5M{x+width*.28+8} {y-5}l-8 5 8 5" stroke="{PURPLE}" stroke-width="2" fill="none"/>');y+=26
        if e.get('illustration_label'):y=copy(a,e['illustration_label'],x+20,y+8,width-40,'small',PURPLE,mobile)+8
    else:
        title={'model':'Travel-time model','case':'Clinical course','case-series':'Kidney-biopsy assessment','mechanism':'Mechanism experiments','watch':'Evidence chronology','single-arm':'Single-arm intervention'}.get(kind,'Analysis / exposure')
        y=copy(a,title,x+20,y+32,width-40,'label',PURPLE,mobile)+10
        a.append(topic_icon('grid' if kind=='model' else s['topic'],x+width/2-45,y));y+=116
    if kind=='model':
        y=copy(a,'Exposure = travel time to the nearest accredited facility',x+20,y,width-40,'body',mobile=mobile)+18
        y=copy(a,'Model inputs',x+20,y,width-40,'label',mobile=mobile)+7
        for icon,label in [('terrain','Terrain'),('road','Roads'),('river','Rivers'),('people','Population')]:
            if icon=='people':a.append(topic_icon(icon,x+25,y))
            else:simple(a,icon,x+25,y,.65)
            end=copy(a,label,x+125,y+30,width-145,'body',mobile=mobile);y=max(y+85,end+10)
    for i in s['analysis']:y=copy(a,e['who'][i],x+20,y,width-40,mobile=mobile)+15
    if s['timing'] or s.get('supplement'):
        simple(a,'calendar',x+width/2-24,y+1,.7);y+=86
        for value in [e['who'][i] for i in s['timing']]+s.get('supplement',[]):y=copy(a,value,x+20,y,width-40,mobile=mobile)+15
    return a,y+8


def result_card(e,s,item,index,x,y,width,mobile):
    a=[];top=y;pad=15;tx=x+pad;tw=width-2*pad
    # The original value string is retained exactly; units never disappear into a chart.
    y=copy(a,item['value'],tx,y+43,tw,'number',mobile=mobile) if item['value'] else y+19
    pair=re.fullmatch(r'([\d.]+)%? vs ([\d.]+)(%?)(.*)',item['value'])
    if pair:
        v1,v2=float(pair[1]),float(pair[2]);scale=(tw-4)/max(v1,v2) if max(v1,v2) else 0
        semantic = item['value']=='17.5% vs 43%' or s['kind'] not in ('trial','trials','three-arm','crossover','meta-trial','review') or e['title'].startswith('Can an arm') and index==2 or e['title'].startswith('Does starting') and index==2
        c1,c2=(PURPLE,PURPLE) if semantic else (CORAL,TEAL)
        a.append(f'<g class="paired-bars" data-values="{v1},{v2}" data-scale="{scale}"><path d="M{tx} {y-4}v34" stroke="#9eacb5"/><rect x="{tx+1}" y="{y-3}" width="{v1*scale}" height="10" fill="{LIGHT if semantic else c1}" stroke="{c1}" stroke-width="1"/><rect x="{tx+1}" y="{y+14}" width="{v2*scale}" height="10" fill="{c2}"/></g>');y+=54
    if str(index) in s.get('forests',{}):
        hr,lo,hi=s['forests'][str(index)];plotwidth=tw*.62
        values=list(s['forests'].values());domain=(min(.8,min(v[1] for v in values))*.8,max(1.05,max(v[2] for v in values))*1.1)
        def xp(q):return tx+plotwidth*math.log(q/domain[0])/math.log(domain[1]/domain[0])
        yy=y+12;ref=xp(1)
        a.append(f'<g class="forest-row" data-hr="{hr}" data-ci="{lo},{hi}" data-plot-width="{plotwidth}" data-log-domain="{domain[0]},{domain[1]}"><path d="M{ref} {yy-15}v30" stroke="#8795a2" stroke-dasharray="3 3"/><path d="M{xp(lo)} {yy}H{xp(hi)}M{xp(lo)} {yy-5}v10M{xp(hi)} {yy-5}v10" stroke="{TEAL}" stroke-width="2.5"/><rect x="{xp(hr)-5}" y="{yy-5}" width="10" height="10" fill="{TEAL}"/></g>')
        copy(a,f'{lo:.2f}–{hi:.2f}',tx+plotwidth+16,yy+6,tw-plotwidth-16,'small',mobile=mobile);y+=48
        y=copy(a,'95% CI; dashed line: no effect',tx,y,tw,'small',PURPLE,mobile)+10
    y=copy(a,item['label'],tx,y+2,tw,'body',mobile=mobile)+8
    a.insert(0,f'<rect x="{x}" y="{top}" width="{width}" height="{y-top}" rx="12" fill="{TLIGHT}"/>')
    return a,y


def outcome_panel(e,s,x,y,width,mobile):
    a=[];y=copy(a,s['outcome'],x+18,y+32,width-36,'label',NAVY,mobile)+18
    if s['kind']=='model':
        ends=[];cw=(width-48)/2
        for i in range(2):
            cx=x+16+i*(cw+16);a.append(topic_icon('chair',cx+cw/2-45,y) if i==0 else '')
            if i==1:simple(a,'homepd',cx+cw/2-45,y,.9)
            yy=copy(a,'Hemodialysis' if i==0 else 'Peritoneal dialysis',cx,y+112,cw,'body',PURPLE,mobile)+8
            yy=copy(a,e['results'][i]['value'],cx,yy,cw,'number',mobile=mobile);val=float(e['results'][i]['value'].rstrip('%'))
            a.append(f'<rect x="{cx}" y="{yy}" width="{cw}" height="10" fill="#eef2f7"/><rect class="coverage-bar" data-percent="{val}" x="{cx}" y="{yy}" width="{cw*val/100}" height="10" fill="{TEAL}"/>')
            yy=copy(a,e['results'][i]['label'],cx,yy+43,cw,mobile=mobile)+12;ends.append(yy)
        y=max(ends)+10
        z,y=result_card(e,s,e['results'][2],2,x+12,y,width-24,mobile);a+=z
    else:
        order=[1,0,2] if e['title'].startswith('Does lowering potassium') else range(len(e['results']))
        for i in order:
            z,y=result_card(e,s,e['results'][i],i,x+12,y,width-24,mobile);a+=z;y+=16
    for value in s.get('notes',[]):y=copy(a,value,x+18,y+10,width-36,'small',NAVY,mobile)+10
    return a,y+4


def verdict(slug):
    page=(ROOT/'journal-club'/f'{slug}.html').read_text()
    m=re.search(r'<span class="vd (chg|inf|pro|hyp|ew)">([^<]+)</span>',page)
    if not m:raise ValueError(f'No page verdict: {slug}')
    return m.groups()


def render(entry,mobile=False,slug=None):
    s=LAYOUT[slug];a=[];width=480 if mobile else 1600;margin=18 if mobile else 30
    usable=width-2*margin;code,label=verdict(slug);bg,fg={'chg':('#dcfce7','#14532d'),'inf':('#dbeafe','#1e3a8a'),'pro':('#fef3c7','#713f12'),'hyp':('#ede9fe','#4c1d95'),'ew':('#fee2e2','#7f1d1d')}[code]
    header=[];y=copy(header,entry.get('eyebrow','JOURNAL CLUB · VISUAL ABSTRACT'),margin+20,46,usable-(40 if mobile else 320),'small',PURPLE,mobile)+8
    if mobile:
        by=y;badgewidth=measure(label,18,700)+28;header.append(f'<rect x="{margin+20}" y="{by-21}" width="{badgewidth}" height="31" rx="15" fill="{bg}"/>');paragraph(header,label,margin+34,by,usable-50,18,700,fg,24.3);y+=43
    else:
        badgewidth=measure(label,18,700)+28;bx=width-margin-20-badgewidth;header.append(f'<rect x="{bx}" y="25" width="{badgewidth}" height="31" rx="15" fill="{bg}"/>');paragraph(header,label,bx+14,47,badgewidth-20,18,700,fg,24.3)
    y=copy(header,entry['title'],margin+20,y+35,usable-40,'title',NAVY,mobile)+15
    if entry['status'] and entry['status']!=label:y=copy(header,entry['status'],margin+20,y,usable-40,'small',fg,mobile)+7
    a.append(f'<rect x="{margin}" y="14" width="{usable}" height="{y-14}" rx="12" fill="{LIGHT}"/><path d="M{margin} 8H{width-margin}" stroke="{PURPLE}" stroke-width="5"/>');a+=header;y+=18
    names=['Setting & Participants' if s['kind'] in ('model','cohort','meta-observational','case','case-series','mechanism','watch') else 'Participants','Intervention' if s['kind'] in ('trial','trials','three-arm','crossover','single-arm','meta-trial') else 'Analysis / Model' if s['kind']=='model' else 'Analysis / exposure','Results' if s['kind'] not in ('trial','trials','three-arm','crossover') else 'Outcome']
    funcs=[participant_panel,analysis_panel,outcome_panel]
    if mobile:
        for i,(name,func) in enumerate(zip(names,funcs),1):
            start=y;h=[];end=copy(h,name,margin+16,y+35,usable-32,'header',mobile=True)+10
            a.append(f'<rect x="{margin}" y="{start}" width="{usable}" height="{end-start}" fill="{LIGHT if i!=2 else "#dfd7f0"}"/>');a+=h
            z,y=func(entry,s,margin,end,usable,True)
            if i==2:a.append(f'<rect x="{margin}" y="{end}" width="{usable}" height="{y-end}" fill="#f8f5fc"/>')
            a+=z;y+=20
    else:
        xs=[30,445,925];ws=[415,480,645];head=[];headends=[]
        for i,(x,cw,name) in enumerate(zip(xs,ws,names),1):
            headends.append(copy(head,name,x+17,y+39,cw-34,'header'))
        hy=max(headends)+9
        for i,(x,cw) in enumerate(zip(xs,ws),1):a.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{hy-y}" fill="{LIGHT if i!=2 else "#dfd7f0"}"/>')
        a+=head;panels=[func(entry,s,x,hy,cw,False) for func,x,cw in zip(funcs,xs,ws)];bottom=max(z[1] for z in panels)
        a.append(f'<rect x="445" y="{hy}" width="480" height="{bottom-hy}" fill="#f8f5fc"/><path d="M445 {hy}V{bottom}M925 {hy}V{bottom}" stroke="{LINE}"/>')
        for z,_ in panels:a+=z
        y=bottom+22
    if entry['trust']:
        a.append(f'<path d="M{margin} {y}H{width-margin}" stroke="{PURPLE}" stroke-width="1.5"/>');y=copy(a,'TRUST',margin+16,y+31,usable-32,'small',PURPLE,mobile)+12
        trustends=[];cw=usable if mobile else usable/len(entry['trust'])
        for i,t in enumerate(entry['trust']):
            tx=margin+16 if mobile else margin+12+i*cw;ty=y
            positive=i in s['trust_checks']
            if positive:a.append(f'<path d="m{tx} {ty-6} 5 5 9-12" stroke="{TEAL}" stroke-width="2.5" fill="none"/>')
            else:a.append(f'<path d="m{tx} {ty-1} 8-14 8 14Z" stroke="{PURPLE}" stroke-width="1.7" fill="{LIGHT}"/>')
            end=copy(a,t,tx+24,ty,cw-52,'small',NAVY,mobile)+10;trustends.append(end)
            if mobile:y=end+5
        y=max(trustends)+14
    conclusion=[];cy=y;y=copy(conclusion,'CONCLUSION · WHAT IT MEANS',margin+20,y+33,usable-40,'label',PURPLE,mobile)+8;y=copy(conclusion,entry['meaning'],margin+20,y,usable-40,'body',NAVY,mobile)+14
    a.append(f'<rect x="{margin}" y="{cy}" width="{usable}" height="{y-cy}" rx="12" fill="#fff" stroke="{CORAL}" stroke-width="3"/>');a+=conclusion
    y=copy(a,entry['citation'],margin+10,y+31,usable-20,'small',GRAY,mobile)+9;y=copy(a,FOOTER,margin+10,y,usable-20 if mobile else usable-310,'small',GRAY,mobile)+6
    if mobile:
        a.append(f'<text x="{width-margin-10}" y="{y+10}" text-anchor="end" font-size="18" font-weight="500" fill="{TEAL}" opacity=".7">© renalcarematters.com</text>');y+=40
    else:a.append(f'<text x="{width-margin-10}" y="{y-30.3}" text-anchor="end" font-size="18" font-weight="500" fill="{TEAL}" opacity=".7">© renalcarematters.com</text>')
    height=math.ceil(y+5)
    doc=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">',f'<title id="title">{html.escape(entry["title"])}</title>','<!-- Own summary and editable vector artwork. Embedded Inter: SIL OFL 1.1. -->',f'<style>{font_css()}text{{font-family:Inter,sans-serif}}</style>',f'<rect width="{width}" height="{height}" fill="#fff"/>']
    return '\n'.join(doc+a+['</svg>','']),(width,height)


def desktop_name(slug):return f'{slug}-fulltext.svg' if slug in FULLTEXT else f'{slug}-calm.svg'


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--check',action='store_true');args=ap.parse_args();content=json.loads((DATA/'content.json').read_text());changed=[]
    for slug,e in content.items():
        for mobile in (False,True):
            svg,_=render(e,mobile,slug);p=VA/(f'{slug}-calm-mobile.svg' if mobile else desktop_name(slug))
            if not p.exists() or p.read_text()!=svg:
                changed.append(p.name)
                if not args.check:p.write_text(svg)
    if args.check and changed:raise SystemExit('Stale graphics: '+', '.join(changed))
    print(f'Approved visual abstracts: {len(content)} desktop + {len(content)} stacked phone; {len(changed)} changed.')


LAYOUT=json.loads((DATA/'layout.json').read_text())
if __name__=='__main__':main()
