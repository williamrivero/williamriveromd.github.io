#!/usr/bin/env python3
"""Build guides/calc-kidney-balance-explorer.html (Normal Kidney Physiology course, P0 tools).

Takes the house calculator chrome from guides/calc-fena-feurea.html and swaps in this page's
head metadata, hero, nav, main content, related cards and script. The calculation core lives in
assets/kidney-balance-core.js (tested by tools/test_kidney_balance.cjs). Re-runnable.
After building, run the calculator pipeline (see CLAUDE.md): build_calc_app.py, add_calc_nav_pill.py,
patch_share_buttons.py, patch_guide_rail.py, patch_references_accordion.py --overrides, etc.
"""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / 'guides' / 'calc-fena-feurea.html'
OUT = ROOT / 'guides' / 'calc-kidney-balance-explorer.html'
SLUG = 'calc-kidney-balance-explorer'
TITLE = 'Kidney Balance Explorer: Filtered Load, Urine Volume and Free-Water Clearance'
SHORT = 'Kidney Balance Explorer'
DESC = ('See how a huge filtered load becomes a small urinary loss. Educational calculators for filtered load '
        'and tubular recovery, urine volume from osmoles, osmolar and free-water clearance, and indexed versus absolute GFR.')

s = SRC.read_text()

# ---------- head ----------
head_end = s.index('</head>')
head = s[:head_end]
head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, flags=re.S)
def meta(head, attr, key, val):
    pat = re.compile(r'<meta (?:name|property)="%s" content="[^"]*"\s*/?>' % re.escape(key))
    tag = f'<meta {attr}="{key}" content="{val}">'
    return pat.sub(tag, head, count=1) if pat.search(head) else head
head = meta(head, 'name', 'description', DESC)
head = meta(head, 'name', 'keywords', 'filtered load calculator, tubular reabsorption, glomerular filtration rate, urine osmolality urine volume, osmolar clearance, free water clearance, indexed GFR absolute GFR, BSA Mosteller, kidney physiology, renal physiology education')
head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="https://renalcarematters.com/guides/{SLUG}">', head)
head = re.sub(r'<meta property="article:published_time"[^>]*>\n', '', head)
head = re.sub(r'<meta property="article:modified_time"[^>]*>\n', '', head)
for k, v in [('og:title', SHORT), ('og:description', DESC), ('og:url', f'https://renalcarematters.com/guides/{SLUG}'),
             ('og:image', f'https://renalcarematters.com/images/og/{SLUG}-og.jpg'), ('og:image:width', '1200'), ('og:image:height', '630'),
             ('og:image:alt', f'{SHORT} — renalcarematters.com'), ('twitter:title', SHORT), ('twitter:description', DESC),
             ('twitter:image', f'https://renalcarematters.com/images/og/{SLUG}-og.jpg')]:
    head = meta(head, 'name' if k.startswith('twitter') else 'property', k, v)
head = re.sub(r'<script type="application/ld\+json">[\s\S]*?</script>\s*', '', head)
ld = {"@context": "https://schema.org", "@type": ["MedicalWebPage", "WebApplication"], "name": SHORT, "headline": SHORT,
      "description": DESC, "url": f"https://renalcarematters.com/guides/{SLUG}", "applicationCategory": "MedicalApplication",
      "operatingSystem": "Any", "isAccessibleForFree": True, "inLanguage": "en",
      "audience": {"@type": "MedicalAudience", "audienceType": "Students, clinicians, patients"},
      "about": {"@type": "MedicalSpecialty", "name": "Nephrology"},
      "author": {"@type": "Person", "name": "William Gregory M. Rivero, MD"},
      "publisher": {"@type": "Organization", "name": "renalcarematters.com", "logo": {"@type": "ImageObject", "url": "https://renalcarematters.com/brand/favicon.svg"}}}
EXTRA_CSS = (ROOT / 'tools' / 'physiology' / 'explorer.css').read_text()
head += ('<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n</script>\n'
         '<style id="kbx-style">\n' + EXTRA_CSS + '\n</style>\n')
s = head + s[head_end:]

# ---------- body pieces ----------
HERO = '''<section class="hero kbx-hero">
<div class="container">
<div class="hero-tag">Normal Kidney Physiology · Educational tool</div>
<h1>Kidney Balance <em>Explorer</em></h1>
<p class="hero-sub">Your kidneys filter far more than they keep. Four small calculators show how a very large filtered load becomes a small amount in the urine, why urine volume depends on solute as much as on water, and how to move between indexed and absolute GFR.</p>
<div class="hero-meta">
</div>
<div class="rcm-share-slot" aria-hidden="true"></div>
<p style="margin:14px 0 0;font-size:.9rem;"><a href="calculators.html" class="hero-xlink">← All calculators &amp; tools</a> &nbsp;·&nbsp; <a href="normal-kidney-physiology.html" class="hero-xlink">Normal Kidney Physiology course →</a></p>
</div>
</section>'''

NAV = '''<nav class="nav-strip">
<div class="nav-pills">
<a class="nav-pill" href="#start">Start here</a>
<a class="nav-pill" href="#load">Filtered load</a>
<a class="nav-pill" href="#water">Water and solute</a>
<a class="nav-pill" href="#clearance">Free-water clearance</a>
<a class="nav-pill" href="#index">Indexed GFR</a>
<a class="nav-pill" href="#evidence">Evidence</a>
</div>
</nav>'''

MAIN = (ROOT / 'tools' / 'physiology' / 'explorer_main.html').read_text()
SCRIPT = (ROOT / 'tools' / 'physiology' / 'explorer_ui.js').read_text()

RELATED = '''<!-- RELATED-GUIDES-START -->
<div class="related-guides" id="related-guides">
  <h2>Related Guides &amp; Calculators</h2>
  <div class="related-cards">
  <a class="related-card" href="normal-kidney-physiology-03-four-processes.html">
    <div class="related-card-tag">Course module</div>
    <div class="related-card-title">Module 3 · Four processes that make urine</div>
    <div class="related-card-desc">Filtration, reabsorption, secretion and excretion, with the mass-balance example this tool uses.</div>
    <div class="related-card-arrow">Read →</div></a>
  <a class="related-card" href="normal-kidney-physiology-06-water-and-concentration.html">
    <div class="related-card-tag">Course module</div>
    <div class="related-card-title">Module 6 · Water and urine concentration</div>
    <div class="related-card-desc">Vasopressin, the medullary gradient, and why urine volume follows solute.</div>
    <div class="related-card-arrow">Read →</div></a>
  <a class="related-card" href="calc-egfr-ckd-epi.html">
    <div class="related-card-tag">Calculator</div>
    <div class="related-card-title">eGFR (CKD-EPI 2021)</div>
    <div class="related-card-desc">Race-free creatinine-based estimate of indexed GFR.</div>
    <div class="related-card-arrow">Use →</div></a>
  <a class="related-card" href="calc-efw-clearance.html">
    <div class="related-card-tag">Calculator</div>
    <div class="related-card-title">Electrolyte-Free Water Clearance</div>
    <div class="related-card-desc">The electrolyte-based counterpart to solute-free water clearance.</div>
    <div class="related-card-arrow">Use →</div></a>
  </div>
</div>
<!-- RELATED-GUIDES-END -->'''

b0 = s.index('<section class="hero">')
nav_end = s.index('</nav>', s.index('<nav class="nav-strip">')) + len('</nav>')
s = s[:b0] + HERO + '\n\n' + NAV + s[nav_end:]
m0 = s.index('<main class="container">')
m1 = s.index('</main>') + len('</main>')
s = s[:m0] + '<main class="container">\n' + MAIN + '\n</main>' + s[m1:]
# drop old references accordion (rebuilt by patch_references_accordion.py --overrides)
s = re.sub(r'<!-- REFERENCES-ACC-START -->[\s\S]*?<!-- REFERENCES-ACC-END -->\n?', '', s)
s = re.sub(r'<!-- RELATED-GUIDES-START -->[\s\S]*?<!-- RELATED-GUIDES-END -->', RELATED, s)
# replace the page's own calculator script (the one holding unitState) with ours
NEW_SCRIPT = '<script src="../assets/kidney-balance-core.js"></script>\n<script>\n' + SCRIPT + '\n</script>'
s = re.sub(r'<script>\s*const unitState[\s\S]*?</script>', lambda m: NEW_SCRIPT, s, count=1)
s = re.sub(r'<script src="\.\./assets/kidney-balance-core\.js"></script>\n<script>[\s\S]*?</script>', lambda m: NEW_SCRIPT, s, count=1)
assert 'kidney-balance-core.js' in s, 'calculator script anchor not found'
OUT.write_text(s)
print('wrote', OUT.relative_to(ROOT), len(s))
