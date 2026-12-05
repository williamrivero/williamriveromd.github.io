#!/usr/bin/env python3
"""Build guides/cakut-congenital-kidney-anomalies.html from tools/cakut/content_*.py.

Blueprint: docs/cakut/GUIDE-BLUEPRINT-v2.md. The page shell (head assets, header,
audience tabs, tail scripts) comes from guides/anti-gbm-disease.html, the current
dual-mode template; everything specific to this guide is generated here.

Figures render only when their image exists in images/ (so the live page never shows a
broken image). Re-run after images arrive, then run the per-guide patch pipeline
(/setup-guide steps). The references accordion is written by
patch_references_accordion.py from tools/cakut/refs.json (wrapped per file for --overrides).

Usage: python3 tools/cakut/build_guide.py
"""
import html as H
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content_patient as P  # noqa: E402
import content_clinician as C  # noqa: E402

SLUG = "cakut-congenital-kidney-anomalies"
OUT = os.path.join(ROOT, "guides", SLUG + ".html")
TEMPLATE = os.path.join(ROOT, "guides", "anti-gbm-disease.html")
LANGS = ("en", "tl", "ceb", "kap")
CANON = "https://renalcarematters.com/guides/" + SLUG
TITLE = "CAKUT: From Childhood to Adult Kidneys"
DESC = ("Congenital anomalies of the kidney and urinary tract (CAKUT) are the leading cause of kidney failure in children and "
        "young adults. How the kidney forms, the kinds of CAKUT, reflux, one kidney, genetic testing and lifelong care.")
TW_DESC = ("Kidneys built differently before birth: why the teen years matter, what a gene test can show, and how to protect "
           "the kidneys into adult life.")
KEYWORDS = ("CAKUT, congenital anomalies of the kidney and urinary tract, renal hypodysplasia, solitary kidney, multicystic "
            "dysplastic kidney, vesicoureteral reflux, posterior urethral valves, reflux nephropathy, PAX2 renal coloboma, "
            "HNF1B, CAKUT genetic testing, whole-genome sequencing CAKUT, kidney failure young adults Philippines")

FIGS = {  # id: (file stem, width, height, css variant)
    "f1": ("cakut-01-built-before-birth", 1792, 1024, ""),
    "f2": ("cakut-02-anomaly-map", 1792, 1024, ""),
    "f3": ("cakut-03-life-course", 1792, 1024, ""),
    "f4": ("cakut-04-look-beyond-the-kidney", 1792, 1024, ""),
    "f5": ("cakut-05-reflux-then-and-now", 1792, 1024, ""),
    "f6": ("cakut-06-single-kidney-plan", 1536, 1152, "ck-fig-square"),
    "f7": ("cakut-07-care-checklist", 1536, 1152, "ck-fig-square"),
    "f8": ("cakut-08-nephrogenesis-mechanism", 1792, 1024, ""),
    "f9": ("cakut-09-adult-years", 1792, 1024, ""),
    "f10": ("cakut-10-testing-and-follow-up-algorithm", 1024, 1536, "ck-fig-portrait"),
}


def L(t, tag="span"):
    """Four sibling spans for a (en, tl, ceb, kap) tuple."""
    out = []
    for lang, s in zip(LANGS, t):
        cls = "" if lang == "en" else ' class="lang-hidden"'
        out.append(f'<{tag} data-lang="{lang}"{cls}>{s}</{tag}>')
    return "".join(out)


def img_exists(stem):
    return os.path.exists(os.path.join(ROOT, "images", stem + ".png"))


def picture(stem, w, h, alt):
    webp = os.path.exists(os.path.join(ROOT, "images", stem + ".webp"))
    src = f'<source srcset="../images/{stem}.webp" type="image/webp">' if webp else ""
    return (f'<picture>{src}<img src="../images/{stem}.png" alt="{H.escape(alt, quote=True)}" '
            f'width="{w}" height="{h}" loading="lazy" decoding="async"></picture>')


def abbrevs(pairs):
    if not pairs:
        return ""
    return '<dl class="fig-abbrevs">' + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in pairs) + "</dl>"


def fig_patient(fid):
    stem, w, h, cls = FIGS[fid]
    if not img_exists(stem):
        return f"<!-- figure pending: {stem}.png -->"
    t = P.FIG_TEXT[fid]
    return (f'<figure class="ck-fig {cls}">{picture(stem, w, h, t["alt"])}<figcaption>'
            f'<p class="fig-desc">{L(t["desc"])}</p>{abbrevs(t["abbr"])}</figcaption></figure>')


def fig_clin(fid):
    stem, w, h, cls = FIGS[fid]
    if not img_exists(stem):
        return f"<!-- figure pending: {stem}.png -->"
    t = C.FIG_TEXT[fid]
    return (f'<figure class="ck-fig {cls}">{picture(stem, w, h, t["alt"])}<figcaption>'
            f'<p class="fig-desc">{t["desc"]}</p>{abbrevs(t["abbr"])}</figcaption></figure>')


def calc_card(href, title, desc):
    return (f'<a href="{href}" class="calc-card"><div class="calc-card-icon">⌬</div><div class="calc-card-body">'
            f'<div class="calc-card-title">{title}</div><div class="calc-card-desc">{desc}</div></div>'
            f'<span class="calc-card-arrow">Open →</span></a>')


def expand_clin(s):
    s = re.sub(r"\{\{fig:(f\d+)\}\}", lambda m: fig_clin(m.group(1)), s)
    s = re.sub(r"\{\{calc:([^|]+)\|([^|]+)\|([^}]+)\}\}",
               lambda m: '<div class="calc-cards-wrap">' + calc_card(*m.groups()) + "</div>", s)
    return s.strip()


def patient_block(b):
    k = b[0]
    if k == "p":
        return f"<p>{L(b[1])}</p>"
    if k == "intro":
        return f'<div class="intro-callout"><p>{L(b[1])}</p></div>'
    if k == "ul":
        return '<ul class="ck-list">' + "".join(f"<li>{L(x)}</li>" for x in b[1]) + "</ul>"
    if k == "alert":
        _, color, icon, h4, p = b
        return (f'<div class="alert alert-{color}"><div class="alert-icon">{icon}</div><div class="alert-body">'
                f"<h4>{L(h4)}</h4><p>{L(p)}</p></div></div>")
    if k == "fig":
        return fig_patient(b[1])
    if k == "key":
        return f'<p class="key-rule">{L(b[1])}</p>'
    if k == "qlist":
        items = "".join(f'<li><label><input type="checkbox" class="ck-q"> {L(x)}</label></li>' for x in b[1])
        btn = ("Print my questions", "I-print ang aking mga tanong", "I-print ang akong mga pangutana", "I-print me ing kutang ku")
        return f'<ul class="ck-qlist">{items}</ul><button type="button" class="ck-btn" id="ck-print-qs">{L(btn)}</button>'
    if k == "faq":
        return "".join(f'<details class="qa-item"><summary class="qa-q">{L(q)}</summary><div class="qa-a">{L(a)}</div></details>'
                       for q, a in b[1])
    raise ValueError(k)


def patient_sections():
    out = []
    for s in P.SECTIONS:
        body = "\n".join(patient_block(b) for b in s["blocks"])
        out.append(f'<section class="section mode-patient" id="{s["id"]}">\n<div class="section-tag">{L(s["tag"])}</div>\n'
                   f'<h2>{L(s["h2"])}</h2>\n{body}\n</section>')
    return "\n\n".join(out)


def clinician_sections():
    out = []
    for s in C.SECTIONS:
        out.append(f'<section class="section mode-physician" id="{s["id"]}">\n<div class="section-tag">{s["tag"]}</div>\n'
                   f'<h2>{s["h2"]}</h2>\n{expand_clin(s["html"])}\n</section>')
    cards = "".join(calc_card(*c) for c in C.CALCS_END)
    out.append(f'<div class="calc-cards-wrap mode-physician"><div class="calc-cards-label">Try the calculators</div>{cards}</div>')
    return "\n\n".join(out)


ICON_BARS = ('<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
             '<line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>')
ICON_ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
              '<line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>')


def hero():
    stats = "\n".join(f'<div class="ov-stat"><span class="v">{v}</span><span class="l">{l}</span></div>' for v, l in C.SCORECARD)
    abstract = "\n".join(f"<p><strong>{a}</strong> {b}</p>" for a, b in C.HERO_SUMMARY)
    tag = ("Born With It", "Dala Mula Pagkapanganak", "Gikan Pa sa Pagkatawo", "Dala Manibat Pamibait")
    h1 = ("CAKUT: From Childhood <em>to Adult Kidneys</em>", "CAKUT: Mula Pagkabata <em>Hanggang sa Batong Adult</em>",
          "CAKUT: Gikan sa Pagkabata <em>Hangtod sa Kidney sa Adult</em>", "CAKUT: Manibat Pamagkaanak <em>Angga king Batu ning Adult</em>")
    sub = ("Some kidneys are built differently before birth. What that means for a child, why the teenage years matter, and how to keep the kidneys working into adult life.",
           "May mga batong iba ang pagkabuo bago ipanganak. Ano ang ibig sabihin nito para sa bata, bakit mahalaga ang teenage years, at paano mapapanatiling gumagana ang bato hanggang pagtanda.",
           "Ang ubang kidney lahi ang pagkaporma sa wala pa matawo. Unsay kahulugan niini alang sa bata, nganong importante ang teenage years, ug unsaon pagpadayon sa paglihok sa kidney hangtod sa pagkahamtong.",
           "Atin batung aliwa ing pamakabuo na bayu ya mibait. Nanu ing buri nang sabyan para king anak, bakit mahalaga ing teenage years, at makananu la panatilian a gagana deng batu angga king pamagin adult.")
    sub_md = ("One structural diagnosis followed across a lifetime: nephron endowment, the phenotypes that progress, who should have genetic testing "
              "(and what a 4.9% yield means), the retired diagnosis &ldquo;reflux nephropathy,&rdquo; and a life-course plan for adult care.")
    fig = ""
    if img_exists(SLUG + "-vignette-hero"):
        webp = f'<source srcset="../images/{SLUG}-vignette-hero.webp" type="image/webp">' if os.path.exists(os.path.join(ROOT, "images", SLUG + "-vignette-hero.webp")) else ""
        fig = (f'<figure class="hero-figure mode-patient"><div class="hero-vignette"><picture>{webp}'
               f'<img src="../images/{SLUG}-vignette-hero.png" alt="" width="2048" height="2048" fetchpriority="high" loading="eager" decoding="async">'
               f"</picture></div></figure>")
    return f"""<section class="hero">
  <div class="container">
    <div class="hero-grid">
    <aside class="hero-cards mode-physician">
    <div class="ov-card">
    <div class="ov-head"><span class="ov-ico">{ICON_BARS}</span><span class="ov-title">Evidence Scorecard</span></div>
    <div class="ov-list">
{stats}
</div>
<div class="ov-src">{C.SCORECARD_SRC}</div>
<a class="ov-foot" href="#md-evidence">View evidence {ICON_ARROW}</a>
    </div>
    </aside>
    <div class="hero-copy">
    <div class="hero-tag">{L(tag)}</div>
    <h1>{L(h1)}</h1>
    <p class="hero-sub mode-patient">{L(sub)}</p>
    <p class="hero-sub mode-physician">{sub_md}</p>
    <div class="hero-abstract mode-physician" role="note" aria-label="Summary">
      <div class="ha-label">Summary</div>
{abstract}
    </div>
<template class="clinical-abstract">{C.CLINICAL_ABSTRACT}</template>
<div class="hero-meta"></div>
    </div>
{fig}
  </div><!-- /hero-grid -->
  </div><!-- /container -->
</section>"""


def nav():
    pills = [f'<a class="nav-pill mode-patient-pill" href="#{s["id"]}">{s["pill"]}</a>' for s in P.SECTIONS]
    pills += [f'<a class="nav-pill mode-physician-pill" href="#{s["id"]}">{s["pill"]}</a>' for s in C.SECTIONS]
    return '<nav class="nav-strip">\n  <div class="nav-pills">\n    ' + "\n    ".join(pills) + "\n  </div>\n</nav>"


def top_alerts():
    u = P.URGENT
    om = P.ONE_MINUTE
    items = "".join(f"<li>{L(x)}</li>" for x in om["items"])
    return (f'<div class="alert alert-amber" id="ck-urgent"><div class="alert-icon">⚠️</div><div class="alert-body"><h4>{L(u["h"])}</h4><p>{L(u["p"])}</p></div></div>\n'
            f'<div class="mode-patient"><div class="alert alert-teal" id="ck-one-minute"><div class="alert-icon">💡</div><div class="alert-body"><h4>{L(om["h"])}</h4><ul>{items}</ul></div></div>\n'
            f'<p class="ck-tnote">{L(P.TNOTE)}</p></div>')


DT = 'style="font-weight:700;color:var(--text);"'
DD = 'style="margin:0;"'


def glossary():
    ab = "\n".join(f"    <dt {DT}>{a}</dt><dd {DD}>{b}</dd>" for a, b in C.GLOSSARY_ABBR)
    tm = "\n".join(f"    <dt {DT}>{a}</dt><dd {DD}>{b}</dd>" for a, b in C.GLOSSARY_TERMS)
    h4 = 'style="font-family:Inter,system-ui,sans-serif;font-size:13px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--text-muted);margin:8px 0 4px;"'
    dl = 'style="display:grid;grid-template-columns:max-content 1fr;column-gap:14px;row-gap:4px;margin:0 0 16px;"'
    return f"""<!-- GLOSSARY-START -->
<section class="glossary-section" style="max-width:860px;margin:8px auto 0;padding:0 32px;">
<details class="glossary-acc" style="border:1px solid var(--border);border-radius:12px;background:var(--white);overflow:hidden;">
<summary style="cursor:pointer;list-style:none;padding:15px 20px;font-family:Inter,system-ui,sans-serif;font-weight:600;font-size:15px;color:var(--text);display:flex;align-items:center;gap:10px;">
<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex:none;color:var(--teal);"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>
{L(C.GLOSS_HEAD)}
<span style="margin-left:auto;font-weight:500;font-size:12px;color:var(--text-muted);">terms used in this guide</span>
</summary>
<div style="padding:6px 26px 20px 26px;font-size:13.5px;line-height:1.7;color:var(--text-mid);">
  <h4 {h4}>Abbreviations</h4>
  <dl {dl}>
{ab}
  </dl>
  <h4 {h4}>Terms</h4>
  <dl {dl}>
{tm}
  </dl>
</div>
</details>
</section>
<!-- GLOSSARY-END -->"""


def related():
    cards = "\n".join(f'<a class="related-card" href="{h}"><div class="related-card-tag">{tg}</div>'
                      f'<div class="related-card-title">{ti}</div><div class="related-card-desc">{d}</div></a>'
                      for h, tg, ti, d in C.RELATED)
    return f"""<!-- RELATED-GUIDES-START -->
<div class="related-guides">
<div class="container">
<h2>Related Guides</h2>
<div class="related-cards">
{cards}
</div>
</div>
</div>
<!-- RELATED-GUIDES-END -->"""


CSS2 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "guide.css")).read()


def jsonld():
    a = {"@context": "https://schema.org", "@type": ["Article", "MedicalWebPage"], "headline": TITLE, "name": TITLE,
         "url": CANON, "@id": CANON, "description": DESC,
         "image": f"https://renalcarematters.com/images/og/{SLUG}-og.jpg",
         "author": {"@type": "Physician", "name": "William Gregory M. Rivero, MD, FPCP, DPSN", "url": "https://renalcarematters.com/"},
         "publisher": {"@type": "Organization", "name": "RenalCareMatters",
                       "logo": {"@type": "ImageObject", "url": "https://renalcarematters.com/android-chrome-512x512.png"}},
         "inLanguage": "en-PH",
         "about": [{"@type": "MedicalCondition", "name": "Congenital anomalies of the kidney and urinary tract",
                    "alternateName": ["CAKUT", "Renal hypodysplasia", "Congenital solitary functioning kidney"]},
                   {"@type": "MedicalCondition", "name": "Vesicoureteral reflux"},
                   {"@type": "MedicalCondition", "name": "Posterior urethral valves"}],
         "audience": [{"@type": "MedicalAudience", "audienceType": "patient"},
                      {"@type": "MedicalAudience", "audienceType": "https://schema.org/Clinician"}]}
    return '<script type="application/ld+json">\n' + json.dumps(a, indent=2, ensure_ascii=False) + "\n</script>"


def build():
    t = open(TEMPLATE, encoding="utf-8").read()
    head, body = t.split("<body", 1)
    head = re.sub(r"<title>.*?</title>", f"<title>{H.escape(TITLE)}</title>", head, flags=re.S)
    head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="{CANON}">', head)
    head = re.sub(r'\s*<meta property="article:(published|modified)_time"[^>]*>', "", head)

    def meta(attr, key, val):
        nonlocal head
        head = re.sub(rf'<meta {attr}="{re.escape(key)}" content="[^"]*">',
                      f'<meta {attr}="{key}" content="{H.escape(val, quote=True)}">', head)
    meta("property", "og:title", TITLE)
    meta("property", "og:description", DESC)
    meta("property", "og:url", CANON)
    meta("property", "og:image", f"https://renalcarematters.com/images/og/{SLUG}-og.jpg")
    meta("property", "og:image:alt", "CAKUT: From Childhood to Adult Kidneys — renalcarematters.com")
    meta("name", "twitter:title", TITLE)
    meta("name", "twitter:description", TW_DESC)
    meta("name", "twitter:image", f"https://renalcarematters.com/images/og/{SLUG}-og.jpg")
    meta("name", "description", DESC)
    meta("name", "keywords", KEYWORDS)
    # second (guide-specific) style block -> ours; drop vtrim (re-added by patch_vignette_trim.py)
    blocks = [m for m in re.finditer(r"<style>.*?</style>", head, flags=re.S)]
    second = blocks[1]
    head = head[:second.start()] + "<style>\n" + CSS2 + "\n</style>" + head[second.end():]
    head = re.sub(r'<style id="vtrim-css">.*?</style>', "", head, flags=re.S)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)
    head = head.replace("</head>", jsonld() + "\n</head>") if "</head>" in head else head + jsonld() + "\n"

    b = "<body" + body
    i_header = b.index('<header class="site-header">')
    pre = b[:i_header]
    pre = pre.replace("wgmr-antigbm-mode", "wgmr-cakut-mode")
    ids = json.dumps([s["id"] for s in C.SECTIONS])
    pre = re.sub(r'var ids=\[[^\]]*\]', "var ids=" + ids, pre)
    j_tabs_end = b.index("</div>\n</div>", b.index('<div class="audience-tabs">')) + len("</div>\n</div>")
    header_tabs = b[i_header:j_tabs_end]

    i_dr = b.index("<!-- DR CARD -->")
    i_rel = b.index("<!-- RELATED-GUIDES-START -->")
    i_rel_end = b.index("<!-- RELATED-GUIDES-END -->") + len("<!-- RELATED-GUIDES-END -->")
    drcard = b[i_dr:i_rel]
    tail = b[i_rel_end:]
    tail = re.sub(r'<p class="rcm-disclaimer">.*?</p>',
                  '<p class="rcm-disclaimer"><strong>Educational use only.</strong> This guide is not a substitute for personal medical advice. '
                  'A child with a known kidney difference and a fever needs a urine test the same day; do not wait to finish reading. '
                  'Study figures describe groups of patients, not individuals. Never start, stop, or change a medicine on your own.</p>', tail, flags=re.S)
    tail = tail.replace("wgmr-antigbm-mode", "wgmr-cakut-mode").replace("wgmr-antigbm-lang", "wgmr-cakut-lang")
    tail = tail.replace("ag-print-qs", "ck-print-qs").replace(".ag-qlist", ".ck-qlist").replace("ag-unchecked", "ck-unchecked")

    page = (head + pre + header_tabs + "\n\n" + hero() + "\n\n" + nav() + "\n\n<main class=\"container\">\n\n" + top_alerts()
            + "\n\n<!-- ═════════ PATIENT SECTIONS ═════════ -->\n" + patient_sections()
            + "\n\n<!-- ═════════ CLINICIAN SECTIONS ═════════ -->\n" + clinician_sections()
            + "\n\n</main>\n\n" + glossary() + "\n" + drcard + related() + tail)
    # preserve any patcher-written hero-meta from a previous build
    if os.path.exists(OUT):
        old = open(OUT, encoding="utf-8").read()
        m = re.search(r'<meta property="article:published_time" content="[^"]+">', old)
        if m:
            page = page.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="article">\n' + m.group(0), 1)
    open(OUT, "w", encoding="utf-8").write(page)
    print("wrote", os.path.relpath(OUT, ROOT), len(page), "bytes;",
          sum(1 for f in FIGS.values() if img_exists(f[0])), "of", len(FIGS), "figures present")


if __name__ == "__main__":
    build()
