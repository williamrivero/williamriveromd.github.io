"""Per-page check for fixed-page handouts: lowest content box vs the pinned footer top (mm). Usage: python3 check_overlap.py <slug> ..."""
import sys
from weasyprint import HTML
MM=25.4/96
def check(path):
    doc=HTML(path).render(); res=[]
    for i,p in enumerate(doc.pages,1):
        ftr=[None]; low=[0.0,'']
        def walk(b, in_ftr=False):
            el=getattr(b,'element',None)
            cls=(el.get('class') or '').split() if el is not None else []
            if 'doc-ftr' in cls:
                ftr[0]=b.position_y*MM; return
            if el is not None and el.tag not in ('html','body') and 'page' not in cls and b.margin_height()>0 :
                bot=(b.position_y+b.margin_height())*MM
                if bot>low[0]: low[0]=bot; low[1]=el.tag+' '+' '.join(cls)
            for c in getattr(b,'children',[]) or []: walk(c)
        walk(p._page_box)
        res.append((i, round(low[0],1), round(ftr[0],1) if ftr[0] else None, low[1]))
    return res
for s in sys.argv[1:]:
    r=check(str(__import__('pathlib').Path(__file__).resolve().parents[3] / 'downloads' / ('%s.html'))%s)
    bad=[x for x in r if x[2] and x[1]>x[2]-0.3]
    print(s, 'pages',len(r), 'BAD' if bad else 'ok', bad, 'min gap mm', min((x[2]-x[1]) for x in r if x[2]))
