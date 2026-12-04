#!/usr/bin/env python3
"""Reading the Numbers: data-driven cards inside the existing Journal Club page shell.

No new template. The first build copies the existing appraisal shell, removing its
appraisal-specific content. Subsequent builds replace only the reference main.
apply_study_tools.py calls build_page so entries stay synchronized with STATS.
"""
import html,json,re
from pathlib import Path
from glossary_data import STATS
ROOT=Path(__file__).resolve().parents[2]
PAGE=ROOT/'journal-club/reading-the-numbers.html'
GROUPS=('Study design','Outcomes','Effect size','Uncertainty and certainty')
FIELDS=(('meaning','What it means'),('why','Why it matters'),('read','How to read it'),('watch','Watch out'))

def slug(t):
    return re.sub(r'[^a-z0-9]+','-',t['label'].lower()).strip('-')

def js_pattern(t):
    # The browser handles short aliases with exact-case matching separately.
    # Remove their exact Python scoped-case group without truncating nested groups.
    pattern = t['pattern']
    if t['forms']:
        alias_group = '|(?-i:' + '|'.join(r'\b' + re.escape(f) + r'\b' for f in t['forms']) + ')'
        pattern = pattern.replace(alias_group, '')
    # P symbols need a case-insensitive browser equivalent, not the Python flag group.
    return pattern.replace('(?-i:', '(?:')

def lines(t):
    return ''.join(f'<p><strong>{label}.</strong> {html.escape(t[key])}</p>' for key,label in FIELDS)

CSS='''
.jc-numbers{margin:28px 0;scroll-margin-top:72px;}
.jc-numbers details{border:1px solid var(--border);border-radius:12px;background:var(--card);}
.jc-numbers summary{padding:15px 20px;cursor:pointer;font-weight:700;}
.jc-numbers-body{padding:4px 20px 18px;}
.jc-numbers-body dl{margin:0;}
.jc-numbers-body dt{font-weight:800;color:var(--text);margin:20px 0 6px;scroll-margin-top:80px;}
.jc-numbers-body dd{margin:0 0 20px;}
.jc-numbers-body p,.rcm-pane .jc-numbers-body p{font-size:14px;line-height:1.6;margin:0 0 8px;}
.jc-number-card{border:1px solid var(--border);border-radius:12px;background:var(--card);padding:18px 20px;margin:16px 0;break-inside:avoid;scroll-margin-top:80px;}
.a-main .jc-number-card h3{margin:0 0 12px;}
.a-main .jc-number-card p{font-size:16px;margin:0 0 10px;}
.jc-number-card p:last-child{margin-bottom:0;}
.jc-number-alias{display:block;scroll-margin-top:80px;}
.a-main .jc-number-also{font-size:14px;color:var(--muted);}
.jc-number-index{display:flex;flex-wrap:wrap;gap:8px 16px;margin:16px 0 24px;}
.jc-number-index a{font-size:14px;}
@media print{html.rcm-rail-on .jc-numbers{display:block!important;}.jc-numbers details>div{display:block!important;}.jc-number-card{background:#fff;color:#000;box-shadow:none;}.jc-number-card p,.jc-number-card h3{color:#000!important;}.jc-number-index{display:none;}}
'''

def numbers_html(page_text):
    used=[t for t in STATS if re.search(t['pattern'],page_text,re.I)]
    if not used:return ''
    body=''
    for t in sorted(used,key=lambda t:t['label'].lower()):
        attrs=f'data-stats-pattern="{html.escape(js_pattern(t),quote=True)}" data-stats-forms="{html.escape(json.dumps(t["forms"]),quote=True)}"'
        body+=f'<dt id="numbers-{slug(t)}" {attrs}>{html.escape(t["label"])}</dt><dd>{lines(t)}<a href="/journal-club/reading-the-numbers#{slug(t)}">Full reference →</a></dd>'
    return ('<!-- JC-NUMBERS-START -->\n<style>'+CSS+'</style><section class="jc-numbers" aria-label="Reading the Numbers">'
            f'<details><summary>Reading the Numbers · {len(used)} terms used in this appraisal</summary>'
            '<div class="jc-numbers-body"><p>Statistical terms in this appraisal. <a href="/journal-club/reading-the-numbers">Show all →</a></p>'
            f'<dl>{body}</dl></div></details></section>\n<!-- JC-NUMBERS-END -->\n')

def content():
    out='<section class="section" id="intro"><h2>Read the result before trusting the headline</h2><p>A number needs a question, a comparison and a time horizon. Use this reference to check what a statistical term means, why it matters and where interpretation can go wrong.</p><p>These are the statistical, epidemiological and trial-design terms used in our active Journal Club papers and appraisal checklist. Tap a dotted-underlined term in an appraisal for its definition. On a wide screen, open <strong>Numbers</strong> beside Glossary in the side rail. Glossary keeps clinical abbreviations and basic descriptive terms such as mean, median, interquartile range, quartile, variance and denominator. Each statistical term has one definition location.</p><p>Estimated glomerular filtration rate (eGFR) is a measure used in the kidney-function outcomes below. Definitions are neutral teaching aids, not clinical recommendations. Certainty still depends on the methods and the outcome being assessed.</p></section>'
    for group in GROUPS:
        gid=re.sub(r'[^a-z]+','-',group.lower())
        terms=sorted([t for t in STATS if t['group']==group],key=lambda t:t['label'].lower())
        out+=f'<section class="section" id="{gid}"><h2>{group}</h2><div class="jc-number-index">'+''.join(f'<a href="#{slug(t)}">{html.escape(t["label"])}</a>' for t in terms)+'</div>'
        for t in terms:
            aliases=t.get('aliases', [])
            anchors=''.join(f'<span id="{slug({"label": a})}" class="jc-number-alias" aria-hidden="true"></span>' for a in aliases if slug({"label": a}) != slug(t))
            note=('<p class="jc-number-also">Also covers: '+html.escape('; '.join(aliases))+'.</p>') if aliases else ''
            out+=f'<article class="jc-number-card" id="{slug(t)}">{anchors}<h3>{html.escape(t["label"])}</h3>{note}{lines(t)}</article>'
        out+='</section>'
    out+='<p class="ref">Definitions support critical reading; each linked appraisal supplies its own evidence and limitations. This reference does not assign new clinical verdicts or certainty ratings.</p><a class="back" href="/journal-club/">← All Journal Club appraisals</a>'
    return out

def build_page():
    if PAGE.exists():
        s=PAGE.read_text().replace('Statistical reference · Prepared for Dr. William Gregory Rivero’s review',
                                   'Statistical reference · Dr. William Gregory Rivero · December 5, 2026')
    else:
        s=(ROOT/'journal-club/pre-vs-post-filter-hdf-children.html').read_text()
        for a,b in [('JC-TOOLS-HEAD',''),('JC-TOOLS','')]:
            s=re.sub(r'<!-- '+a+r'-START -->.*?<!-- '+a+r'-END -->\n?','',s,flags=re.S)
        s=re.sub(r'<style id="jc-lb-css">.*?</style>\n?','',s,flags=re.S)
        s=re.sub(r'<script[^>]+image-lightbox[^>]*></script>\n?','',s)
        title='Reading the Numbers · Journal Club · Renal Care Matters'
        desc='A plain-language reference for statistical terms used in the Journal Club: what they mean, why they matter, how to read them and common traps.'
        s=re.sub(r'<title>.*?</title>','<title>'+title+'</title>',s)
        s=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*',r'\g<1>'+desc,s)
        s=re.sub(r'(<meta property="og:title" content=")[^"]*',r'\g<1>'+title,s)
        s=s.replace('pre-vs-post-filter-hdf-children','reading-the-numbers')
        s=re.sub(r'<meta property="article:published_time"[^>]*>\n?','',s)
        hero='<section class="a-hero hero"><div class="in"><p class="crumb"><a href="/journal-club/">Journal Club</a> › Reference</p><div class="a-tags"><span class="tag">Statistical terms</span></div><h1>Reading the Numbers</h1><p class="a-dek hero-tagline">What the terms mean. Why they matter. How to read them. What to watch for.</p><p class="a-meta hero-meta">Statistical reference · Dr. William Gregory Rivero · December 5, 2026</p><div class="rcm-share-slot" aria-hidden="true"></div></div></section>'
        s=re.sub(r'<section class="a-hero hero">.*?</section>',hero,s,count=1,flags=re.S)
        s=re.sub(r'<nav class="toc".*?</nav>','<nav class="toc" aria-label="On this page">'+''.join(f'<a href="#{g.lower().replace(" ","-")}">{g}</a>' for g in GROUPS)+'</nav>',s,count=1,flags=re.S)
    if '<nav class="toc"' not in s:
        toc='<nav class="toc" aria-label="On this page">'+''.join(f'<a href="#{g.lower().replace(chr(32),chr(45))}">{g}</a>' for g in GROUPS)+'</nav>'
        s=s.replace('</div></section>\n\n<main',toc+'</div></section>\n\n<main',1)
    s=s.replace('<span class="tag">Statistical terms</span>', '<div class="a-tags"><span class="tag">Statistical terms</span></div>') if '<div class="a-tags">' not in s else s
    s=re.sub(r'(<main\b[^>]*>).*?(</main>)',lambda m:m[1]+'\n'+content()+'\n'+m[2],s,count=1,flags=re.S)
    s=re.sub(r'<style id="jc-numbers-css">.*?</style>\n?','',s,flags=re.S)
    return s.replace('</head>','<style id="jc-numbers-css">'+CSS+'</style>\n</head>',1)

if __name__=='__main__':
    PAGE.write_text(build_page())
    print(f'Reading the Numbers: {len(STATS)} entries')
