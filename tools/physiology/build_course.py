#!/usr/bin/env python3
"""Build the Normal Kidney Physiology course: course home + module pages (guides/).

  python3 tools/physiology/build_course.py            # write pages + references JSON
  python3 tools/physiology/build_course.py --pipeline # also run the house patch pipeline on each page

Content lives in tools/physiology/content/*.py (dicts M01..M12). References: tools/physiology/refs.json.
Pages are regenerated from scratch each run; article:published_time is carried over from the old file.
Figures from Codex images appear only once the image file exists in images/ (no broken images).
"""
import importlib.util, json, re, sys, hashlib, html, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = ROOT / 'tools' / 'physiology'
sys.path.insert(0, str(HERE))
import course as C
import svgs
import figures as FG

REFS = json.loads((HERE / 'refs.json').read_text())
CSS = (HERE / 'course.css').read_text()

# ---------- shared assets ----------
def hashed_js():
    src = (HERE / 'kp-course.js').read_text()
    h = hashlib.sha1(src.encode()).hexdigest()[:10]
    for old in (ROOT / 'assets').glob('kp-course.*.js'):
        if old.name != f'kp-course.{h}.js':
            old.unlink()
    (ROOT / 'assets' / f'kp-course.{h}.js').write_text(src)
    return f'kp-course.{h}.js'

PILLS = {1: ['Homeostatic effector', 'Sensors & signals', 'Metabolic organ', 'Urine volume'], 2: ['Two circulations', 'Filtration barrier', 'Organ to cell', 'At the bedside'], 3: ['Mass balance', 'Net vs gross', 'Glomerulotubular balance', 'Reading results'], 4: ['Starling forces', 'Autoregulation', 'Whole-body signals', 'Creatinine vs GFR'], 5: ['Sodium & volume', 'Four doorways', 'Pressure natriuresis', 'Sodium results'], 6: ['Where water goes', 'Medullary gradient', 'Volume follows solute', 'Fluid intake'], 7: ['Internal balance', 'Distal secretion', 'Potassium switch', 'Potassium advice'], 8: ['Reclaim, regenerate', 'Ammonia', 'Liver–kidney', 'Urine acid–base'], 9: ['Calcium', 'Bone–kidney axis', 'Oxygen & EPO', 'Connecting labs'], 10: ['Glucose', 'Proteins', 'Secretion', 'Drug clearance'], 11: ['Four quantities', 'KDIGO 2024', 'Race-free equations', 'Kinds of number'], 12: ['Six cases', 'Course on a page', 'Not prescriptions']}

def pill_label(h, n=26):
    """Short nav-pill label from a section heading: first clause, then whole words up to n chars."""
    t = re.split(r'[,:;]| — | – ', h)[0].strip()
    if len(t) <= n: return t
    out = ''
    for w in t.split():
        if len(out) + len(w) + (1 if out else 0) > n: break
        out = (out + ' ' + w).strip()
    while out.split() and out.split()[-1].lower() in ('a','an','the','and','or','of','to','in','for','with','that','are','is','by','on'):
        out = out.rsplit(' ', 1)[0]
    return out

def load_modules():
    mods = {}
    for f in sorted((HERE / 'content').glob('m*.py')):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        for k, v in vars(m).items():
            if re.fullmatch(r'M\d\d', k) and isinstance(v, dict):
                mods[v['n']] = v
    return mods

def esc(s): return html.escape(s, quote=True)
def strip_tags(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()

# ---------- citations ----------
class Cites:
    def __init__(self): self.order = []
    def num(self, key):
        if key not in REFS: raise KeyError(f'unknown reference {key}')
        if key not in self.order: self.order.append(key)
        return self.order.index(key) + 1
    def sub(self, text):
        def rep(m):
            keys = re.findall(r'R\d+', m.group(0))
            return ''.join(f'<sup class="kp-cite"><a href="#ref-{self.num(k)}" aria-label="Reference {self.num(k)}">{self.num(k)}</a></sup>' for k in keys)
        return re.sub(r'(\[\[R\d+\]\])+', rep, text)

def nofig(t):
    return t.replace('__FIG_DUALROUTE__', '').replace('__FIG_FOURPROC__', '')

def figs(t, used):
    for key, svg in (('__FIG_DUALROUTE__', svgs.DUALROUTE), ('__FIG_FOURPROC__', svgs.FOURPROC)):
        if key in t:
            if key in used:  # same figure in both layers: give the second copy unique ids
                svg = re.sub(r'id="(f\w+-[td]|fig-[\w-]+|ar[-\w]*)"', lambda m: f'id="{m.group(1)}-2"', svg)
                svg = svg.replace('aria-labelledby="fdr-t fdr-d"', 'aria-labelledby="fdr-t-2 fdr-d-2"').replace('aria-labelledby="ffp-t ffp-d"', 'aria-labelledby="ffp-t-2 ffp-d-2"')
                svg = re.sub(r'url\(#(ar[-\w]*)\)', r'url(#\1-2)', svg)
            used.add(key)
            t = t.replace(key, svg, 1)
    return t

# ---------- chrome ----------
NAV = ('<nav class="header-nav"><a href="/academy/">ACADEMY</a><a href="normal-kidney-physiology.html" class="is-current">PHYSIOLOGY</a>'
       '<a href="nephrology-atlas.html">ATLAS</a><a href="/guides/">GUIDES</a><a href="/drugs/">DRUGS</a><a href="calculators.html">CALCULATORS</a><a href="/about.html">ABOUT</a></nav>')

def head(title, desc, keywords, slug, published, ld, og_img):
    url = f'https://renalcarematters.com/guides/{slug}'
    pub = f'<meta property="article:published_time" content="{published}">\n' if published else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{esc(title)}</title>
<link rel="canonical" href="{url}">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/svg+xml" href="/brand/favicon.svg">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#0f1e33">
<meta property="og:type" content="article">
{pub}<meta property="og:site_name" content="Renal Care Matters">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="https://renalcarematters.com/images/og/{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="{esc(title)} — renalcarematters.com">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_PH">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="https://renalcarematters.com/images/og/{og_img}">
<meta name="description" content="{esc(desc)}">
<meta name="keywords" content="{esc(keywords)}">
<meta name="author" content="W Rivero, MD, FPCP, DPSN">
<meta name="robots" content="index, follow">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&amp;family=Inter:wght@500;600;700;800&amp;family=Nunito+Sans:ital,wght@0,400;0,500;0,600;1,400&amp;display=swap" rel="stylesheet">
<style>
/* master CSS is written here by patch_master_css.py */
</style>
<style id="kp-course-css">
{CSS}
</style>
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
</head>
'''

DR_CARD = '''<!-- DR CARD -->
<div class="dr-card-wrap">
<div class="dr-card">
<div class="dr-avatar"><picture><source srcset="../images/avatar-128.webp" type="image/webp"><img decoding="async" src="../images/avatar-128.png" alt="Dr. W Rivero, MD" width="64" height="64" loading="lazy"></picture></div>
<div class="dr-card-body">
<h4><a href="https://renalcarematters.com" style="color:white;text-decoration:none;">W Rivero, MD, FPCP, DPSN</a></h4>
<p>Specialist in Internal Medicine, Nephrology, and Clinical Nutrition</p>
<p class="dr-creds"> &middot; <a href="https://www.seriousmd.com/doc/williamrivero" target="_blank" rel="noopener" style="color:rgba(255,255,255,.7);">Book an Appointment &rarr;</a></p>
</div>
</div>
</div>'''

TAIL_SCRIPTS = '''<button class="scroll-top-btn" id="scrollTopBtn" aria-label="Scroll to top" onclick="window.scrollTo({top:0,behavior:'smooth'})">
  <span class="p-tip">Back to top</span>
  <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="18 15 12 9 6 15"/></svg>
</button>
<button class="print-btn" onclick="window.print()" aria-label="Print this page"><span class="p-tip">Print / Save PDF</span><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/></svg></button>
__MODE_SCRIPT__
<script>
  const DARK_KEY='wgmr-dark';
  function applyDark(on){document.documentElement.setAttribute('data-theme',on?'dark':'light');var l=document.getElementById('darkLabel');if(l)l.textContent=on?'Light mode':'Dark mode';}
  function toggleDark(){const on=document.documentElement.getAttribute('data-theme')!=='dark';localStorage.setItem(DARK_KEY,on?'1':'0');applyDark(on);}
  (function(){if(localStorage.getItem(DARK_KEY)==='1')applyDark(true);})();
  (function(){var b=document.getElementById('scrollTopBtn');if(!b)return;window.addEventListener('scroll',function(){b.classList.toggle('visible',window.scrollY>600);},{passive:true});})();
</script>
<script src="../assets/image-lightbox.js" defer></script>
<div class="float-controls no-print">
  <button id="darkToggle" class="float-btn" type="button" onclick="toggleDark()" aria-label="Toggle dark mode" title="Switch to dark mode">
    <span class="float-tooltip" id="darkLabel">Dark mode</span>
    <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
  </button>
</div>
<script src="../assets/__KPJS__" defer></script>
</body>
</html>
'''

MODE_SCRIPT = '''<script>
const GMODE_KEY = 'wgmr-kidphys-mode';
function setMode(m) {
  localStorage.setItem(GMODE_KEY, m);
  document.body.classList.toggle('physician-mode', m === 'physician');
  var tabPt = document.getElementById('tab-pt');
  var tabMd = document.getElementById('tab-md');
  if (tabPt) { tabPt.classList.toggle('active', m === 'patient'); tabPt.setAttribute('aria-selected', String(m === 'patient')); }
  if (tabMd) { tabMd.classList.toggle('active', m === 'physician'); tabMd.setAttribute('aria-selected', String(m === 'physician')); }
  var aud = document.querySelector('.audience-tabs');
  if (aud) window.scrollTo({top: aud.offsetTop - 56, behavior: 'smooth'});
}
</script>'''

def glossary_block(abbr, terms):
    def dl(d):
        rows = ''.join(f'    <dt style="font-weight:700;color:var(--text);">{esc(k)}</dt><dd style="margin:0;">{esc(v)}</dd>\n' for k, v in sorted(d.items(), key=lambda x: x[0].lower()))
        return f'  <dl style="display:grid;grid-template-columns:max-content 1fr;column-gap:14px;row-gap:4px;margin:0 0 16px;">\n{rows}  </dl>\n'
    return ('<!-- GLOSSARY-START -->\n<section class="glossary-section" style="max-width:860px;margin:8px auto 0;padding:0 32px;">\n'
            '<details class="glossary-acc" style="border:1px solid var(--border);border-radius:12px;background:var(--white);overflow:hidden;">\n'
            '<summary style="cursor:pointer;list-style:none;padding:15px 20px;font-family:Inter,system-ui,sans-serif;font-weight:600;font-size:15px;color:var(--text);display:flex;align-items:center;gap:10px;">\n'
            '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>\n'
            '<span data-lang="en">Glossary &amp; abbreviations</span>\n'
            '<span style="margin-left:auto;font-weight:500;font-size:12px;color:var(--text-muted);">terms used in this module</span>\n</summary>\n'
            '<div style="padding:6px 26px 20px 26px;font-size:13.5px;line-height:1.7;color:var(--text-mid);">\n'
            '  <h4 style="font-family:Inter,system-ui,sans-serif;font-size:13px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--text-muted);margin:8px 0 4px;">Abbreviations</h4>\n'
            + dl(abbr) +
            '  <h4 style="font-family:Inter,system-ui,sans-serif;font-size:13px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--text-muted);margin:8px 0 4px;">Terms</h4>\n'
            + dl(terms) + '</div>\n</details>\n</section>\n<!-- GLOSSARY-END -->\n')

def related_block(items):
    cards = []
    for slug, tag, title, d in items:
        cards.append(f'  <a class="related-card" href="{slug}.html">\n    <div class="related-card-tag">{esc(tag)}</div>\n    <div class="related-card-title">{esc(title)}</div>\n    <div class="related-card-desc">{esc(d)}</div>\n    <div class="related-card-arrow">Read →</div></a>')
    return '<!-- RELATED-GUIDES-START -->\n<div class="related-guides">\n  <h2>Related Guides</h2>\n  <div class="related-cards">\n' + '\n'.join(cards) + '\n  </div>\n</div>\n<!-- RELATED-GUIDES-END -->'

FOOTER = '<footer class="guide-footer">\n<div class="footer-inner">\n<p class="rcm-attrib">© 2026 <a href="https://renalcarematters.com">renalcarematters.com</a> · <a href="/terms">Terms of use</a></p>\n</div>\n</footer>\n'

def guide_title(slug):
    p = ROOT / 'guides' / f'{slug}.html'
    if not p.exists(): return None
    m = re.search(r'<title>([^<]+)</title>', p.read_text(errors='ignore'))
    return html.unescape(m.group(1)).split(' · ')[0].split(' | ')[0].strip() if m else slug

def old_published(fname):
    p = ROOT / 'guides' / fname
    if p.exists():
        m = re.search(r'<meta property="article:published_time" content="([^"]+)"', p.read_text(errors='ignore'))
        if m: return m.group(1)
    return None

def figure_html(n, page_slug, sid):
    """Codex teaching figures for this section (tools/physiology/figures.py), only once the image files exist."""
    out = []
    for f in FG.FIGS:
        if f['n'] != n or f['section'] != sid: continue
        stem = f'{page_slug}-{f["key"]}'
        if not img_exists(stem): continue
        dl = ''
        if f['abbr']:
            dl = '<dl class="fig-abbrevs">' + ''.join(f'<dt>{esc(k)}</dt><dd>{esc(v)}</dd>' for k, v in f['abbr'].items()) + '</dl>'
        out.append(f'<figure class="kp-fig"><picture><source srcset="../images/{stem}.webp" type="image/webp">'
                   f'<img src="../images/{stem}.png" alt="{esc(f["alt"])}" width="1792" height="1024" loading="lazy" decoding="async"></picture>'
                   f'<figcaption><p class="fig-desc">{esc(f["desc"])}</p>{dl}</figcaption></figure>')
    return '\n'.join(out)

def img_exists(stem):
    return (ROOT / 'images' / f'{stem}.webp').exists() and (ROOT / 'images' / f'{stem}.png').exists()

# ---------- interactive bits ----------
def q_block(q, qid, cites, kind):
    opts = ''.join(f'<label class="kp-opt"><input type="radio" name="{qid}" value="{i}"> <span>{cites.sub(o)}</span></label>' for i, o in enumerate(q['options']))
    return (f'<fieldset class="kp-q" data-answer="{q["answer"]}"><legend>{cites.sub(q["q"])}</legend>{opts}'
            f'<button type="button" class="kp-check">{"Check my prediction" if kind == "predict" else "Check answer"}</button>'
            f'<div class="kp-why" aria-live="polite" data-why="{esc(cites.sub(q["why"]))}"></div></fieldset>')

def thennow_block(rows, cites):
    out = []
    for then, now, ev, keys in rows:
        cs = ''.join(f'[[{k}]]' for k in keys)
        out.append(f'<div class="kp-tn-row"><div class="kp-tn-then"><b>The older picture</b><p>{esc(then)}</p></div>'
                   f'<div class="kp-tn-arrow" aria-hidden="true"><span>→</span></div>'
                   f'<div class="kp-tn-now"><b>What we understand now</b><p>{cites.sub(now + cs)}</p><span class="kp-tn-ev">{esc(ev)}</span></div></div>')
    return '<div class="kp-tn">' + ''.join(out) + '</div>'

def coursebar(n, mods_by_n):
    segs = []
    for (mn, slug, short, title, *_rest) in C.MODULES:
        cls = 'cur' if mn == n else ''
        segs.append(f'<a href="{C.file_for(mn, slug)}" class="{cls}" data-kp-n="{mn}" title="Module {mn}: {esc(title)}"{" aria-current=\"page\"" if mn == n else ""}><span>Module {mn}: {esc(title)}</span></a>')
    return (f'<nav class="kp-coursebar" aria-label="Course progress"><a class="kp-cb-home" href="{C.COURSE_SLUG}.html">'
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/></svg>Normal Kidney Physiology</a>'
            f'<span class="kp-cb-of">Module {n} of 12</span><div class="kp-track">{"".join(segs)}</div></nav>')

def pager(n):
    idx = {m[0]: m for m in C.MODULES}
    prv, nxt = idx.get(n - 1), idx.get(n + 1)
    def card(m, d):
        cls = 'nx' if d == 'Next' else ''
        return f'<a class="{cls}" href="{C.file_for(m[0], m[1])}"><span class="dir">{d} module</span><span class="num">{m[0]:02d}</span><span class="ttl">{esc(m[3])}</span></a>'
    left = card(prv, 'Previous') if prv else '<span class="ph"></span>'
    right = card(nxt, 'Next') if nxt else f'<a class="nx" href="{C.COURSE_SLUG}.html"><span class="dir">Finished</span><span class="num">✓</span><span class="ttl">Back to the course home</span></a>'
    return f'<nav class="kp-pager" aria-label="Previous and next module">{left}{right}</nav>'

def emblem(n, icon):
    return (f'<figure class="hero-figure mode-patient kp-emblem" aria-hidden="true"><svg viewBox="0 0 200 200">'
            '<defs><linearGradient id="kpg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a6b72"/><stop offset="1" stop-color="#4338ca"/></linearGradient></defs>'
            '<circle cx="100" cy="100" r="92" fill="none" stroke="url(#kpg)" stroke-width="3" stroke-dasharray="4 7"/>'
            '<circle cx="100" cy="100" r="74" fill="url(#kpg)" opacity=".1"/>'
            f'<text x="100" y="96" text-anchor="middle" style="font:800 64px Inter,sans-serif;fill:#1a6b72">{n:02d}</text>'
            '<text x="100" y="128" text-anchor="middle" style="font:700 12px Inter,sans-serif;letter-spacing:.2em;fill:#4338ca">MODULE</text></svg></figure>')

# ---------- module page ----------
def clinical_abstract(M):
    first = re.search(r'<p>(.*?)</p>', M['c_sections'][0][4], re.S)
    bg = strip_tags(re.sub(r'\[\[R\d+\]\]', '', first.group(1))) if first else ''
    def plain(t): return strip_tags(re.sub(r'\[\[R\d+\]\]', '', t))
    now = ''.join(f'<li>{esc(t[0])} <strong>Now:</strong> {esc(plain(t[1]))}</li>' for t in M['thennow'])
    applied = [s for s in M['c_sections'] if s[3] == 'apply']
    practice = plain(applied[0][4]) if applied else ''
    ev = plain(M['evidence']['html'])
    parts = [f'<h4>Background</h4>\n<p>{esc(bg)}</p>',
             '<h4>Key mechanisms</h4>\n<ul>' + ''.join(f'<li>{esc(t)}</li>' for t in M['c_takehome']) + '</ul>',
             f'<h4>What we understand now</h4>\n<ul>{now}</ul>',
             f'<h4>Evidence</h4>\n<p>{esc(ev)}</p>',
             f'<h4>Practice</h4>\n<p>{esc(practice)}</p>',
             f'<h4>Bottom line</h4>\n<p class="ca-bottom">{esc(plain(M["c_summary"][-1][1]))}</p>']
    return '<template class="clinical-abstract">\n' + '\n'.join(parts) + '\n</template>'

def module_page(M, mods, kpjs):
    n, slug = M['n'], M['slug']
    fname = C.file_for(n, slug)
    page_slug = fname[:-5]
    cites = Cites()
    used = set()
    # ---- patient layer
    P = []
    P.append(f'<div class="kp-start mode-patient"><div class="kp-card"><h3>In one minute</h3><p>{cites.sub(M["overview"])}</p>'
             f'<div class="kp-meta"><span class="kp-chip u">Understand layer</span><span class="kp-chip">About {M["minutes"]} minutes</span></div></div>'
             '<div class="kp-card"><h3>By the end you can</h3><ul class="kp-obj">' + ''.join(f'<li>{esc(o)}</li>' for o in M['p_objectives']) + '</ul></div></div>')
    P.append(f'<div class="kp-picture mode-patient"><div class="p1"><b>The picture</b><p>{cites.sub(M["picture"][0])}</p></div>'
             f'<div class="p2"><b>Where the picture stops</b><p>{cites.sub(M["picture"][1])}</p></div></div>')
    for i, (sid, tag, h2, body) in enumerate(M['p_sections']):
        P.append(f'<section class="section mode-patient" id="{sid}">\n  <div class="section-tag">{esc(tag)}</div>\n  <h2>{esc(h2)}</h2>\n  {figs(cites.sub(body), used)}{figure_html(n, page_slug, sid)}\n</section>')
        if i == 0:
            P.append(f'<div class="kp-predict mode-patient" id="p-predict"><div class="k">Predict before you read on</div>{q_block(M["predict"], f"pp{n}", cites, "predict")}</div>')
    P.append(f'<aside class="kp-wonder mode-patient" aria-label="Stop and wonder"><div class="k">Stop and wonder</div><h3>{esc(M["wonder"][0])}</h3><p>{cites.sub(M["wonder"][1])}</p></aside>')
    P.append(f'<section class="section mode-patient" id="p-now"><div class="section-tag">Then → now</div><h2>What we understand now</h2>'
             f'<p>Science keeps refining the picture. Here is what has changed since many textbooks were written.</p>{thennow_block(M["thennow"], cites)}</section>')
    P.append('<div class="kp-take mode-patient" id="p-take"><h3>Take-home</h3><ol>' + ''.join(f'<li>{esc(t)}</li>' for t in M['takehome']) + '</ol>'
             f'<p class="kp-teach"><b>Teach it back:</b> {esc(M["teachback"])}</p></div>')
    P.append('<div class="kp-cross mode-patient"><p>Studying medicine, nursing or another health course? The Learn and Apply layers show the transporters, equations and evidence.</p>'
             '<button type="button" class="kp-btn pri" data-kp-layer="physician">Go deeper: Learn &amp; Apply</button></div>')
    # ---- clinician layer
    D = []
    D.append('<div class="kp-start mode-physician"><div class="kp-card"><h3>Learning objectives</h3><ul class="kp-obj">' + ''.join(f'<li>{cites.sub(o)}</li>' for o in M['objectives']) + '</ul>'
             f'<div class="kp-meta"><span class="kp-chip l">Learn</span><span class="kp-chip a">Apply</span><span class="kp-chip">About {M["minutes"] + 4} minutes</span></div></div>'
             f'<div class="kp-card"><h3>The picture, and where it stops</h3><p>{cites.sub(M["picture"][0])} {cites.sub(M["picture"][1])}</p></div></div>')
    for sid, tag, h2, kind, body in M['c_sections']:
        cls = 'section mode-physician' + (' kp-apply' if kind == 'apply' else '')
        chip = '<span class="kp-apply-chip">Apply</span>' if kind == 'apply' else ''
        D.append(f'<section class="{cls}" id="{sid}">\n  {chip}<div class="section-tag">{esc(tag)}</div>\n  <h2>{esc(h2)}</h2>\n  {figs(cites.sub(body), used)}{figure_html(n, page_slug, sid)}\n</section>')
    D.append(f'<section class="section mode-physician" id="md-now"><div class="section-tag">Then → now</div><h2>What we understand now</h2>{thennow_block(M["thennow"], cites)}'
             f'<div class="kp-now"><div class="k">What we know now · evidence</div><h3>{esc(M["evidence"]["title"])}</h3>{cites.sub(M["evidence"]["html"])}'
             f'<div class="kp-badges"><span class="kp-badge"><i>Design</i>{esc(M["evidence"]["design"])}</span><span class="kp-badge"><i>Population</i>{esc(M["evidence"]["population"])}</span><span class="kp-badge"><i>Limits</i>{esc(M["evidence"]["limits"])}</span></div></div></section>')
    D.append(f'<section class="section mode-physician" id="md-quiz"><div class="section-tag">Retrieval practice</div><h2>Three questions</h2>'
             '<div class="kp-quiz"><div class="k">Answer, then check the reasoning</div>' + ''.join(q_block(q, f'q{n}_{i}', cites, 'quiz') for i, q in enumerate(M['quiz'])) + '</div></section>')
    D.append('<div class="kp-take mode-physician" id="md-take"><h3>Rules to carry</h3><ol>' + ''.join(f'<li>{esc(t)}</li>' for t in M['c_takehome']) + '</ol></div>')
    D.append('<div class="kp-cross mode-physician"><p>Explaining this to a patient or family? The plain-language version uses the same physiology without the jargon.</p>'
             '<button type="button" class="kp-btn" data-kp-layer="patient">Plain-language version</button></div>')
    # ---- hero
    sc = M['scorecard']
    stats = '\n'.join(f'<div class="ov-stat"><span class="v">{esc(v)}{f"<span class=\"u\">{esc(u)}</span>" if u else ""}</span><span class="l">{esc(l)}</span></div>' for v, u, l in sc)
    aside = (f'<aside class="hero-cards mode-physician">\n<div class="ov-card">\n<div class="ov-head"><span class="ov-ico"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/></svg></span><span class="ov-title">Evidence Scorecard</span></div>\n'
             f'<div class="ov-list">\n{stats}\n</div>\n<div class="ov-src">{esc(M["scorecard_src"])}</div>\n<a class="ov-foot" href="#md-now">View evidence</a>\n</div>\n</aside>')
    summ = '\n'.join(f'      <p><strong>{esc(a)}</strong> {esc(b)}</p>' for a, b in M['c_summary'])
    hero_img = f'{page_slug}-vignette-hero'
    if img_exists(hero_img):
        figure = (f'<figure class="hero-figure mode-patient">\n      <div class="hero-vignette">\n        <picture>\n          <source srcset="../images/{hero_img}.webp" type="image/webp">\n'
                  f'          <img src="../images/{hero_img}.png" alt="{esc(FG.HEROES.get(n, {}).get("alt", M["title"]))}" width="1536" height="1536" fetchpriority="high" loading="eager" decoding="async">\n        </picture>\n      </div>\n    </figure>')
    else:
        figure = emblem(n, M['icon'])
    hero = f'''<section class="hero">
  <div class="container">
    <div class="hero-grid">
    {aside}
    <div class="hero-copy">
    <div class="hero-tag">Normal Kidney Physiology · Module {n}</div>
    <h1>{M['h1']}</h1>
    <p class="hero-sub">{esc(M['question'])}</p>
    <div class="hero-abstract mode-physician" role="note" aria-label="Summary">
      <div class="ha-label">Summary</div>
{summ}
    </div>
{clinical_abstract(M)}
    <div class="hero-meta">
    </div>
    </div>
    {figure}
  </div><!-- /hero-grid -->
  </div><!-- /container -->
</section>'''
    pills = ''.join(f'<a class="nav-pill mode-patient-pill" href="#{s[0]}">{esc(s[1])}</a>' for s in M['p_sections']) + \
            '<a class="nav-pill mode-patient-pill" href="#p-now">Then → now</a><a class="nav-pill mode-patient-pill" href="#p-take">Take-home</a>' + \
            ''.join(f'<a class="nav-pill mode-physician-pill" href="#{s[0]}">{esc(PILLS[n][i])}</a>' for i, s in enumerate(M['c_sections'])) + \
            '<a class="nav-pill mode-physician-pill" href="#md-now">Then → now</a><a class="nav-pill mode-physician-pill" href="#md-quiz">Questions</a>'
    nav = f'<nav class="nav-strip">\n  <div class="nav-pills">{pills}</div>\n</nav>'
    qband = f'<div class="kp-qband"><div class="kp-qk">The question for this module</div><div class="kp-qt">{esc(M["question"])}</div></div>'
    mark = f'<div class="kp-cross"><p>Finished this module? Your progress is kept on this device only.</p><button type="button" class="kp-btn kp-mark" data-n="{n}" aria-pressed="false"><span>Mark this module complete</span></button></div>'
    main = ('<main class="container">\n' + coursebar(n, mods) + '\n' + qband + '\n<!-- ═══ UNDERSTAND (Patients & Families) ═══ -->\n' + '\n'.join(P) +
            '\n<!-- ═══ LEARN + APPLY (Clinicians) ═══ -->\n' + '\n'.join(D) + '\n' + mark + '\n' + pager(n) + '\n</main>')
    calcs = ''
    if M.get('calcs'):
        calcs = ('<div class="calc-cards-wrap">\n  <div class="calc-cards-label"><span data-lang="en">Try the tools</span></div>\n' +
                 ''.join(f'  <a href="{c}.html" class="calc-card"><div class="calc-card-icon">⌬</div><div class="calc-card-body"><div class="calc-card-title">{esc(t)}</div><div class="calc-card-desc">{esc(d)}</div></div><span class="calc-card-arrow">Open →</span></a>\n' for c, t, d in M['calcs']) + '</div>\n')
    rel = []
    for s in M['related']:
        t = guide_title(s)
        if not t:
            mm = [m for m in C.MODULES if C.file_for(m[0], m[1]) == s + '.html']
            if mm: t = f'Module {mm[0][0]} · {mm[0][3]}'
            else: continue
        tag = 'Course module' if s.startswith(C.COURSE_SLUG) or s == 'kidney-physiology' else ('Calculator' if s.startswith('calc-') else 'Guide')
        if s == 'kidney-physiology': t = 'Module 0 · How your kidneys work: the guided tour'
        rel.append((s, tag, t, 'Part of the Normal Kidney Physiology course.' if tag == 'Course module' else 'Related reading on renalcarematters.com.'))
    title = f"{M['title']} · Normal Kidney Physiology"
    ld = {"@context": "https://schema.org", "@type": ["MedicalWebPage", "Article"], "headline": title, "name": title, "description": M['desc'],
          "url": f"https://renalcarematters.com/guides/{page_slug}", "inLanguage": "en", "isAccessibleForFree": True,
          "about": {"@type": "MedicalSpecialty", "name": "Nephrology"},
          "isPartOf": {"@type": "Course", "name": "Normal Kidney Physiology", "url": f"https://renalcarematters.com/guides/{C.COURSE_SLUG}",
                       "provider": {"@type": "Organization", "name": "renalcarematters.com"}},
          "author": {"@type": "Person", "name": "William Gregory M. Rivero, MD"},
          "publisher": {"@type": "Organization", "name": "renalcarematters.com", "logo": {"@type": "ImageObject", "url": "https://renalcarematters.com/brand/favicon.svg"}}}
    og = f'{page_slug}-og.jpg' if (ROOT / 'images' / 'og' / f'{page_slug}-og.jpg').exists() else f'{C.COURSE_SLUG}-og.jpg'
    doc = (head(title, M['desc'], M['keywords'], page_slug, old_published(fname), ld, og) +
           '<body>\n<header class="site-header">\n  <a href="https://renalcarematters.com" class="brand">HOME</a>\n  ' + NAV + '\n</header>\n'
           '<div class="audience-tabs">\n  <div class="tabs-inner" role="tablist" aria-label="Choose your reading level">\n'
           '    <button class="aud-tab active" id="tab-pt" role="tab" aria-selected="true" onclick="setMode(\'patient\')">Patients &amp; Families</button>\n'
           '    <button class="aud-tab" id="tab-md" role="tab" aria-selected="false" onclick="setMode(\'physician\')">Clinicians</button>\n  </div>\n</div>\n\n'
           + hero + '\n\n' + nav + '\n\n' + main + '\n\n' + calcs + glossary_block(M['abbr'], M['terms']) + DR_CARD + '\n\n' + related_block(rel) + '\n\n' + FOOTER + '\n' +
           TAIL_SCRIPTS.replace('__MODE_SCRIPT__', MODE_SCRIPT).replace('__KPJS__', kpjs))
    return fname, doc, [REFS[k] for k in cites.order]

# ---------- course home ----------
def home_page(mods, kpjs, all_refs_order):
    cards = []
    for (n, slug, short, title, q, mins, icon, routes) in C.MODULES:
        href = C.file_for(n, slug)
        ready = n == 0 or n in mods
        tile = f'images/{href[:-5]}-tile.webp'
        thumb = f'<img class="kp-mc-img" src="../{tile}" alt="" loading="lazy" decoding="async" width="640" height="360">' if (ROOT / tile).exists() else f'<div class="kp-mc-art" aria-hidden="true"><span>{n:02d}</span></div>'
        layers = '<span class="kp-chip u">Understand</span>' + ('<span class="kp-chip l">Learn</span><span class="kp-chip a">Apply</span>' if n else '')
        cards.append(f'<a class="kp-mc{"" if ready else " kp-soon"}" href="{href}" data-kp-n="{n}" data-kp-routes="{routes}">{thumb}'
                     f'<div class="kp-mc-body"><div class="kp-mc-k">Module {n} · {mins} min<span class="kp-done-lab" hidden> · ✓ done</span></div><div class="kp-mc-t">{esc(title)}</div>'
                     f'<div class="kp-mc-q">{esc(q)}</div><div class="kp-meta">{layers}</div></div></a>')
    tn_rows = []
    for n in sorted(mods):
        for then, now, ev, keys in mods[n]['thennow']:
            tn_rows.append(f'<tr><td><a href="{C.file_for(n, mods[n]["slug"])}">Module {n}</a></td><td>{esc(then)}</td><td>{esc(re.sub(r"<[^>]+>", "", now))}</td><td>{esc(ev)}</td></tr>')
    cites = Cites()
    for k in all_refs_order: cites.num(k)
    gl_abbr, gl_terms = {}, {}
    for n in sorted(mods): gl_abbr.update(mods[n]['abbr']); gl_terms.update(mods[n]['terms'])
    gl_abbr['CKD-EPI'] = 'Chronic Kidney Disease Epidemiology Collaboration (the eGFR equation group).'
    body = f'''<body class="single-mode kp-home">
<header class="site-header">
  <a href="https://renalcarematters.com" class="brand">HOME</a>
  {NAV}
</header>

<section class="hero kp-home-hero kph">
  <div class="kph-float" aria-hidden="true"></div>
  <div class="container">
    <div class="hero-grid">
    <div class="hero-copy">
    <div class="hero-tag">Course · {len(C.MODULES)} modules · free</div>
    <h1>Normal Kidney <em>Physiology</em></h1>
    <p class="hero-sub">{esc(C.SUBTITLE)}</p>
    <div class="hero-meta">
    </div>
    <div class="kph-stats"><span class="kph-stat"><b>{len(C.MODULES)}</b> modules</span><span class="kph-stat"><b>{sum(m[5] for m in C.MODULES)}</b> minutes</span><span class="kph-stat"><b>3</b> layers: understand, learn, apply</span><span class="kph-stat opt">Free · no account</span></div>
    <div class="kp-hero-cta"><a class="kp-btn pri" href="kidney-physiology.html">Start with Module 0</a><a class="kp-btn" href="#map">See the course map</a><a class="kp-btn" href="calc-kidney-balance-explorer.html">Balance Explorer</a></div>
    </div>
    <figure class="hero-figure kp-counter-fig" aria-label="Filtration counter">
      <div class="kp-counter" data-kp-counter role="status" aria-live="off">
        <div class="kp-ctr-k">Filtered by two kidneys since you opened this page</div>
        <div class="kp-ctr-v">0 mL</div>
        <div class="kp-ctr-s">At 125 mL a minute, a textbook adult example (not a target): about 180 liters a day, almost all of it returned to the blood.</div>
      </div>
    </figure>
  </div>
  </div>
</section>
<script>{KPH_JS}</script>

<nav class="nav-strip">
  <div class="nav-pills"><a class="nav-pill" href="#start">Start here</a><a class="nav-pill" href="#map">Course map</a><a class="nav-pill" href="#modules">Modules</a><a class="nav-pill" href="#now">Then → now</a><a class="nav-pill" href="#tools">Tools</a><a class="nav-pill" href="#how">How it is made</a></div>
</nav>

<main class="container">
<section class="section" id="start">
  <div class="section-tag">Start here</div>
  <h2>Follow the blood, and the fluid inside the kidney</h2>
  <p>Your kidneys do much more than make urine. Every minute, they adjust water, salt, potassium, acid and waste so that every cell in your body works in a stable environment. They also send signals that help set your blood pressure, make red blood cells and keep your bones strong. This course follows one simple sequence in every module: what the body needs, what the kidney senses, how the nephron responds, and what changes in blood and urine.</p>
  <p>Each module has two layers on the same page. <strong>Patients &amp; Families</strong> gives the plain-language picture. <strong>Clinicians</strong> adds the transporters, equations, evidence and practice points for students and health workers. Every module also shows what has changed since many textbooks were written.</p>
  <div class="kp-routes" role="group" aria-label="Choose a route">
    <button type="button" class="kp-btn" data-kp-route="s" aria-pressed="false" data-info="Short route, about 45 minutes: Modules 0, 1, 2, 3, 5, 6, 9 and 10 in the Patients &amp; Families layer.">Short route · patients &amp; families</button>
    <button type="button" class="kp-btn" data-kp-route="f" aria-pressed="false" data-info="Full course: every module in order, both layers.">Full course · students</button>
    <button type="button" class="kp-btn" data-kp-route="p" aria-pressed="false" data-info="Practitioner route: Module 0 as a refresher, then Modules 4 to 12 in the Clinicians layer.">Practitioner route</button>
    <button type="button" class="kp-btn" data-kp-route="all" aria-pressed="true" data-info="">Show all</button>
  </div>
  <p class="kp-route-info" data-kp-route-info aria-live="polite"></p>
</section>

<section class="section" id="map">
  <div class="section-tag">Course map</div>
  <h2>Thirteen stops along one nephron</h2>
  <p>The course is laid out like the journey of the filtrate itself, from the glomerulus to the collecting duct. Tap a station to open its module. <span data-kp-count></span></p>
  <div class="kp-mapwrap">{svgs.course_map(C.MODULES, C.file_for)}</div>
</section>

<section class="section" id="modules">
  <div class="section-tag">Modules</div>
  <h2>All modules</h2>
  <div class="kp-mcgrid">{''.join(cards)}</div>
</section>

<section class="section" id="now">
  <div class="section-tag">Then → now</div>
  <h2>What we understand about the normal kidney today</h2>
  <p>Many of the explanations you may have learned are still right, but some have been refined. This table collects the updates from every module, with the kind of evidence behind each.</p>
  <div class="table-wrap"><table class="kp-table"><thead><tr><th>Where</th><th>The older picture</th><th>What we understand now</th><th>Evidence</th></tr></thead><tbody>{''.join(tn_rows)}</tbody></table></div>
</section>

<section class="section" id="tools">
  <div class="section-tag">Tools</div>
  <h2>Try the numbers yourself</h2>
  <p>The <a href="calc-kidney-balance-explorer.html">Kidney Balance Explorer</a> shows how a large filtered load becomes a small urinary loss, why urine volume follows solute, and how to move between indexed and absolute glomerular filtration rate (GFR). For measuring kidney function, the library already has the <a href="calc-egfr-ckd-epi.html">Chronic Kidney Disease (CKD) Epidemiology Collaboration (CKD-EPI) 2021 estimated GFR (eGFR) calculator</a>, the <a href="calc-egfr-cystatin.html">cystatin C eGFR calculator</a> and <a href="calc-fena-feurea.html">FENa and FEUrea</a>.</p>
</section>

<section class="section" id="how">
  <div class="section-tag">How this course is made</div>
  <h2>Evidence, honesty and review</h2>
  <p>Every claim about a mechanism or a number links to its source. Established physiology is taught as such; results from animal studies, observational studies, reviews and randomized trials are labeled with their design and their limits. Teaching numbers are marked as scenarios, never as targets. Evidence search date: {C.SEARCH_DATE}.</p>
  <div class="alert alert-purple"><div class="alert-icon">🧭</div><div class="alert-body"><h4>Status</h4><p>This course is educational. It is written to the site's medical teaching standard and has not yet been through independent review by a nephrologist and a physiology educator; reviewer names will be added only after that review happens. Tagalog, Cebuano and Kapampangan versions will follow.</p></div></div>
</section>
</main>
'''
    title = 'Normal Kidney Physiology: A Free Course on How Healthy Kidneys Work'
    desc = 'A free 13-module course on how healthy kidneys keep water, salt, potassium, acid and minerals in balance, with plain-language and clinician layers, current research and interactive tools.'
    ld = {"@context": "https://schema.org", "@type": "Course", "name": "Normal Kidney Physiology", "description": desc,
          "url": f"https://renalcarematters.com/guides/{C.COURSE_SLUG}", "inLanguage": "en", "isAccessibleForFree": True,
          "provider": {"@type": "Organization", "name": "renalcarematters.com", "url": "https://renalcarematters.com"},
          "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "courseWorkload": "PT2H"}}
    rel = [('kidney-physiology', 'Course module', 'Module 0 · How your kidneys work: the guided tour', 'The immersive introduction to the course.'),
           ('understanding-ckd', 'Guide', guide_title('understanding-ckd') or 'Understanding CKD', 'What happens when kidney function is reduced.'),
           ('calc-kidney-balance-explorer', 'Calculator', 'Kidney Balance Explorer', 'Filtered load, urine volume and free-water clearance.')]
    fname = f'{C.COURSE_SLUG}.html'
    doc = (head(title, desc, 'kidney physiology course, renal physiology, how kidneys work, nephron, homeostasis, kidney education Philippines, free physiology course',
                C.COURSE_SLUG, old_published(fname), ld, f'{C.COURSE_SLUG}-og.jpg') + body +
           glossary_block(gl_abbr, gl_terms) + DR_CARD + '\n\n' + related_block(rel) + '\n\n' + FOOTER + '\n' +
           TAIL_SCRIPTS.replace('__MODE_SCRIPT__', '').replace('__KPJS__', kpjs))
    return fname, doc, [REFS[k] for k in cites.order]

KPH_JS = r"""
(function(){
  var wrap=document.querySelector('.kph-float'); if(!wrap)return;
  var still=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var WORDS=['Glomerular filtration','180 liters a day','Nephron','Sodium balance','Potassium','Water and ADH','Renin',
    'Aldosterone','Bicarbonate','Loop of Henle','Countercurrent','Tubuloglomerular feedback','Erythropoietin',
    'Vitamin D','Phosphate','Urea','Creatinine','eGFR','Osmolality','Acid-base','Reabsorption','Secretion'];
  var I='<svg viewBox="0 0 24 24" width="SZ" height="SZ">';
  var ICONS=[
    '<path d="M15 4c3.5 0 5 3.4 5 7.6S18 20 14.6 20c-2.4 0-3.2-1.7-3.2-3.4 0-1.4.9-2.3.9-3.9s-1-2.4-1-4.1C11.3 5.6 12.8 4 15 4z"/><path d="M11 12H6"/>',
    '<path d="M12 3s6 6.6 6 11a6 6 0 0 1-12 0c0-4.4 6-11 6-11z"/>',
    '<circle cx="7" cy="6" r="3"/><path d="M9.5 7.8C12 10 15 9 16 12s-1 5-3 5-3-2-1-4 6-1 7 3"/>',
    '<path d="M4 12h3l2-4 3 8 2-4h6"/>',
    '<circle cx="12" cy="12" r="2.5"/><circle cx="5" cy="7" r="1.5"/><circle cx="19" cy="7" r="1.5"/><circle cx="6" cy="18" r="1.5"/><circle cx="18" cy="17" r="1.5"/>',
    '<path d="M6 3h12M8 3v6l-4 9a2 2 0 0 0 2 3h12a2 2 0 0 0 2-3l-4-9V3"/>',
    '<path d="M3 17l5-6 4 4 4-7 5 9"/>',
    '<path d="M12 4v16M5 9l7-5 7 5M5 15l7 5 7-5"/>'
  ];
  function rnd(a,b){return a+Math.random()*(b-a);}
  var small=window.innerWidth<640, frag=document.createDocumentFragment(), i, el;
  var NW=small?8:15, NI=small?6:11;
  for(i=0;i<NW;i++){
    el=document.createElement('span'); el.className='kph-w kph-c'+(i%4);
    el.textContent=WORDS[Math.floor(Math.random()*WORDS.length)];
    el.style.fontSize=rnd(11,21).toFixed(1)+'px'; el.style.top=rnd(-2,96)+'%';
    var y0=rnd(-10,10);
    el.style.setProperty('--x0',rnd(-14,6)+'vw'); el.style.setProperty('--x1',rnd(88,118)+'vw');
    el.style.setProperty('--y0',y0+'px'); el.style.setProperty('--y1',(y0+rnd(-30,30))+'px');
    el.style.setProperty('--r',rnd(-5,5).toFixed(1)+'deg'); el.style.setProperty('--op',rnd(.11,.24).toFixed(2));
    var d=rnd(20,38); if(!still) el.style.animation='kph-drift '+d.toFixed(1)+'s '+(-rnd(0,d)).toFixed(1)+'s linear infinite';
    else el.style.transform='translate('+rnd(0,85)+'vw,0)';
    frag.appendChild(el);
  }
  for(i=0;i<NI;i++){
    el=document.createElement('span'); el.className='kph-i kph-c'+((i+1)%4);
    var sz=Math.round(rnd(18,40)); el.innerHTML=I.replace(/SZ/g,sz)+ICONS[i%ICONS.length]+'</svg>';
    el.style.top='100%'; var x=rnd(2,96);
    el.style.setProperty('--x0',x+'vw'); el.style.setProperty('--x1',(x+rnd(-6,6))+'vw');
    el.style.setProperty('--rise',-(rnd(320,520))+'px');
    el.style.setProperty('--r',rnd(-14,14).toFixed(0)+'deg'); el.style.setProperty('--r2',rnd(-14,14).toFixed(0)+'deg');
    el.style.setProperty('--op',rnd(.13,.26).toFixed(2));
    var dd=rnd(15,27); if(!still) el.style.animation='kph-rise '+dd.toFixed(1)+'s '+(-rnd(0,dd)).toFixed(1)+'s ease-in-out infinite';
    else { el.style.top=rnd(10,80)+'%'; el.style.transform='translate('+x+'vw,0)'; }
    frag.appendChild(el);
  }
  wrap.appendChild(frag);
})();
"""

HOME_CSS = '''
/* Animated course hero (Nov 30 2026, Dr. Rivero: "its own subtle animated hero like the other major sections").
   Dark rules use [data-theme~="dark"] so build_theme_dim.py does not regenerate the Dim CSS. */
body .hero.kph{position:relative;overflow:hidden;
  background:linear-gradient(135deg,#e3f1ef 0%,#eef0fb 46%,#fbf3e6 100%) !important;background-size:240% 240% !important;
  animation:kph-shift 28s ease-in-out infinite alternate}
@keyframes kph-shift{0%{background-position:0% 0%}50%{background-position:80% 45%}100%{background-position:100% 100%}}
.kph::before,.kph::after{display:none !important}
.kph > .container{position:relative;z-index:2}
.kph h1{color:#14213d !important}
.kph h1 em{color:#1a6b72 !important}
.kph-stats{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px}
.kph-stat{display:inline-flex;align-items:baseline;gap:6px;padding:6px 12px;border-radius:999px;font-size:.84rem;
  background:rgba(255,255,255,.86);border:1px solid rgba(26,107,114,.22);color:#33415c}
.kph-stat b{font-family:Inter,sans-serif;font-size:1rem;color:#14213d}
.kph-float{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:1}
.kph-w,.kph-i{position:absolute;top:0;left:0;opacity:0;will-change:transform,opacity}
.kph-w{font-family:Inter,sans-serif;font-weight:600;white-space:nowrap;letter-spacing:.01em}
.kph-i svg{display:block;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.kph-c0{color:#1a6b72}.kph-c1{color:#312e81}.kph-c2{color:#b45309}.kph-c3{color:#9d174d}
@keyframes kph-drift{0%{transform:translate(var(--x0),var(--y0)) rotate(var(--r));opacity:0}12%,88%{opacity:var(--op)}
  100%{transform:translate(var(--x1),var(--y1)) rotate(var(--r));opacity:0}}
@keyframes kph-rise{0%{transform:translate(var(--x0),0) rotate(var(--r));opacity:0}15%,80%{opacity:var(--op)}
  100%{transform:translate(var(--x1),var(--rise)) rotate(var(--r2));opacity:0}}
html[data-theme~="dark"] body .hero.kph{background:linear-gradient(135deg,#0c2624 0%,#1a1f38 50%,#2a2012 100%) !important}
html[data-theme~="dark"] .kph h1{color:#fff !important}
html[data-theme~="dark"] .kph h1 em{color:#7fd6c4 !important}
html[data-theme~="dark"] .kph-stat{background:rgba(20,26,40,.82);border-color:rgba(127,214,196,.25);color:rgba(236,242,248,.86)}
html[data-theme~="dark"] .kph-stat b{color:#fff}
html[data-theme~="dark"] .kph-c0{color:#7fd6c4}html[data-theme~="dark"] .kph-c1{color:#c7d2fe}
html[data-theme~="dark"] .kph-c2{color:#fcd34d}html[data-theme~="dark"] .kph-c3{color:#f9a8d4}
@media (max-width:640px){.kph-stat.opt{display:none}}
@media (prefers-reduced-motion:reduce){body .hero.kph{animation:none}.kph-w,.kph-i{animation:none !important;opacity:.08}}
@media print{.kph-float{display:none}body .hero.kph{background:#fff !important}}
.kp-home-hero .hero-grid{align-items:center}
body.kp-home figure.hero-figure.kp-counter-fig{position:relative!important;top:auto!important;left:auto!important;right:auto!important;width:auto!important;height:auto!important;transform:none!important;margin:0!important;max-width:none!important}
.kp-hero-cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.kp-counter{border-radius:24px;padding:26px 24px;background:radial-gradient(120% 140% at 100% 0%,#1d3a63 0%,#0f1e33 60%,#0b1626 100%);color:#e9eef7;border-top:3px solid #c9a227;box-shadow:0 18px 40px -18px rgba(15,30,51,.5);max-width:420px;margin-left:auto}
.kp-ctr-k{font:700 11.5px Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#f2cf63}
.kp-ctr-v{font:800 clamp(38px,6vw,58px)/1.05 Inter,sans-serif;color:#fff;margin:10px 0;font-variant-numeric:tabular-nums}
.kp-ctr-s{font-size:13.5px;line-height:1.55;color:#cdd7e6}
.kp-routes{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.kp-routes .kp-btn[aria-pressed="true"]{background:#0e4a50;border-color:#0e4a50;color:#fff}
.kp-route-info{font-size:14px;color:var(--text-mid);min-height:1.4em}
.kp-mapwrap{border:1px solid var(--border);border-radius:22px;background:linear-gradient(180deg,color-mix(in srgb,#1a6b72 6%,var(--white)),var(--white));padding:10px;overflow-x:auto}
.kp-map{width:100%;min-width:620px;height:auto;display:block}
.kp-map-glom{fill:color-mix(in srgb,#c0392b 12%,transparent);stroke:#c0392b;stroke-width:2.5;stroke-dasharray:3 5}
.kp-map-path{fill:none;stroke:color-mix(in srgb,#c9a227 35%,transparent);stroke-width:22;stroke-linecap:round;stroke-linejoin:round}
.kp-map-flow{fill:none;stroke:#c9a227;stroke-width:3;stroke-dasharray:2 12;stroke-linecap:round;animation:kpflow 3s linear infinite}
@keyframes kpflow{to{stroke-dashoffset:-56}}
.kp-st-c{fill:var(--white);stroke:#0e4a50;stroke-width:3;transition:fill .15s}
.kp-st:hover .kp-st-c,.kp-st:focus .kp-st-c{fill:#0e4a50}
.kp-st:hover .kp-st-n,.kp-st:focus .kp-st-n{fill:#fff}
.kp-st.done .kp-st-c{fill:#15803d;stroke:#15803d}.kp-st.done .kp-st-n{fill:#fff}
.kp-st-n{font:800 14px Inter,sans-serif;fill:#0e4a50}
.kp-st-l{font:700 12.5px Inter,sans-serif;fill:var(--text)}
.kp-st.kp-dim{opacity:.28}
[data-theme~="dark"] .kp-st-c{stroke:#5fc4bd}[data-theme~="dark"] .kp-st-n{fill:#5fc4bd}
.kp-mcgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin-top:10px}
.kp-mc{display:flex;flex-direction:column;border:1px solid var(--border);border-radius:18px;overflow:hidden;background:var(--white);text-decoration:none;color:var(--text);transition:transform .15s,border-color .15s,opacity .2s}
.kp-mc:hover,.kp-mc:focus-visible{transform:translateY(-3px);border-color:#1a6b72}
.kp-mc.kp-dim{opacity:.35}
.kp-mc.done{border-color:color-mix(in srgb,#15803d 50%,var(--border))}
.kp-mc-img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.kp-mc-art{aspect-ratio:16/9;display:grid;place-items:center;background:linear-gradient(135deg,#0e4a50,#312e81)}
.kp-mc-art span{font:800 44px Inter,sans-serif;color:rgba(255,255,255,.9)}
.kp-mc-body{padding:12px 14px 14px;display:flex;flex-direction:column;gap:6px;flex:1}
.kp-mc-k{font:700 11.5px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--text-muted)}
.kp-mc-t{font:800 16.5px/1.3 Inter,sans-serif}
.kp-mc-q{font-size:13.5px;line-height:1.45;color:var(--text-mid);flex:1}
.kp-mc.kp-soon{pointer-events:none;opacity:.55}
@media (max-width:820px){.kp-counter{margin:18px 0 0;max-width:none}}
@media (prefers-reduced-motion:reduce){.kp-map-flow{animation:none}}
'''

def main():
    pipeline = '--pipeline' in sys.argv
    kpjs = hashed_js()
    mods = load_modules()
    written, overrides, order = [], {}, []
    for n in sorted(mods):
        fname, doc, refs = module_page(mods[n], mods, kpjs)
        (ROOT / 'guides' / fname).write_text(doc)
        overrides[fname] = refs; written.append(fname)
        for k in [k for k, v in REFS.items() if v in refs]:
            if k not in order: order.append(k)
    global CSS
    base = CSS
    CSS = base + HOME_CSS
    fname, doc, refs = home_page(mods, kpjs, sorted(order, key=lambda k: int(k[1:])))
    CSS = base
    (ROOT / 'guides' / fname).write_text(doc)
    overrides[fname] = refs; written.append(fname)
    ov = HERE / 'refs_overrides.json'
    ov.write_text(json.dumps(overrides, ensure_ascii=False, indent=1))
    print('wrote', ', '.join(written))
    if pipeline:
        run_pipeline(written, ov)

def run_pipeline(files, ov):
    steps = ['patch_master_css.py', 'patch_font_link.py', 'patch_font_async.py', 'patch_image_lightbox.py', 'patch_symptom_widget.py', 'patch_share_buttons.py', 'patch_guide_rail.py',
             'patch_mode_cls.py', 'patch_mode_restore.py', 'patch_signature_position.py', 'patch_last_reviewed.py', 'patch_published_time.py',
             'patch_reading_time.py', ('patch_references_accordion.py', '--overrides', str(ov)), 'patch_hero_meta.py', 'patch_share_title.py',
             'patch_canonical_clean_urls.py', 'patch_share_slot.py']
    for f in files:
        for st in steps:
            args = list(st) if isinstance(st, tuple) else [st]
            if f == f'{C.COURSE_SLUG}.html' and args[0] in ('patch_mode_cls.py', 'patch_mode_restore.py'):
                continue
            cmd = ['python3', args[0], '--guide', f] + args[1:]
            if args[0] == 'patch_share_slot.py': continue
            r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            if r.returncode != 0:
                print('FAILED', ' '.join(cmd), r.stdout[-400:], r.stderr[-400:]); return
    # site-wide, idempotent: theme bootstrap (Auto/Light/Dim/Dark/E-paper), phone/desktop menu,
    # reading tools (Listen, Focus, bookmarks, tap-to-define glossary), footer terms link
    # 1) Reading tools on the course guides (Listen, bookmarks, Focus, tap-to-define glossary). These taggers also
    #    re-touch academy/ pages (tag order only), so academy/ and paratus/ are copied aside and put back unchanged.
    import shutil, tempfile
    keep = pathlib.Path(tempfile.mkdtemp(prefix='kp-keep-'))
    for d in ('academy', 'paratus'):
        if (ROOT / d).exists(): shutil.copytree(ROOT / d, keep / d)
    try:
        for cmd in (['tools/academy/apply_listen.py'], ['tools/academy/apply_notes.py'], ['tools/academy/apply_focus.py'],
                    ['tools/academy/apply_glossary_terms.py']):
            r = subprocess.run(['python3'] + cmd, cwd=ROOT, capture_output=True, text=True)
            if r.returncode != 0:
                print('FAILED', cmd, r.stdout[-400:], r.stderr[-400:]); return
    finally:
        for d in ('academy', 'paratus'):
            if (keep / d).exists():
                shutil.rmtree(ROOT / d); shutil.copytree(keep / d, ROOT / d)
        shutil.rmtree(keep, ignore_errors=True)
    # 2) Site-wide, idempotent: theme bootstrap (Auto/Light/Dim/Dark/E-paper), header menu, footer terms link.
    #    Run AFTER the restore above, so a new site-nav fingerprint reaches every page.
    for cmd in (['patch_theme_modes.py'], ['patch_site_nav.py'], ['patch_footer_attribution.py'], ['patch_hero_wash.py']):
        r = subprocess.run(['python3'] + cmd, cwd=ROOT, capture_output=True, text=True)
        if r.returncode != 0:
            print('FAILED', cmd, r.stdout[-400:], r.stderr[-400:]); return
    print('pipeline done for', len(files), 'pages')

if __name__ == '__main__':
    main()
