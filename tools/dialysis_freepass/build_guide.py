#!/usr/bin/env python3
"""Build guides/dialysis-not-a-free-pass.html from tools/dialysis_freepass/content_*.py.

Asked by Dr. Rivero, Dec 8 2026 ("some eat with a vengeance like there is nothing anymore to hold
them back"). Copied from tools/loopdiuretics/build_guide.py. The page shell (head assets, header,
audience tabs, tail scripts) comes from guides/anti-gbm-disease.html, the current
dual-mode template; everything specific to this guide is generated here.

Figures render only when their image exists in images/ (so the live page never shows a
broken image). Re-run after images arrive, then run the per-guide patch pipeline
(/setup-guide steps). The references accordion is written by
patch_references_accordion.py from tools/dialysis_freepass/refs.json (wrapped per file for --overrides).

Usage: python3 tools/dialysis_freepass/build_guide.py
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

SLUG = "dialysis-not-a-free-pass"
OUT = os.path.join(ROOT, "guides", SLUG + ".html")
TEMPLATE = os.path.join(ROOT, "guides", "anti-gbm-disease.html")
LANGS = ("en", "tl", "ceb", "kap")
CANON = "https://renalcarematters.com/guides/" + SLUG
TITLE = "Dialysis Is Not a Free Pass: How to Eat After You Start"
DESC = ("Why the appetite and the sense of freedom that come after starting dialysis can lead to fluid overload, high potassium "
        "over the long weekend gap, and high phosphorus, why protein needs actually go up, and a Filipino weekly eating rhythm "
        "with practical swaps for fiesta food, lechon, sabaw, fruit and softdrinks.")
TW_DESC = ("Dialysis works 12 hours a week; your old kidneys worked 168. What builds up between sessions, why protein needs go up, "
           "and a Filipino weekly eating rhythm that keeps the weekend safe.")
KEYWORDS = ("eating after starting dialysis, dialysis diet Philippines, hemodialysis diet, peritoneal dialysis diet, interdialytic weight gain, "
            "long interdialytic interval, hyperkalemia dialysis weekend, phosphorus binders, protein-energy wasting, KDOQI 2020 nutrition, "
            "lechon, sinigang, buko juice, softdrinks, star fruit balimbing, fiesta dialysis")

FIGS = {  # id: (file stem, width, height, css variant)
    "f1": ("dialysis-not-a-free-pass-01-weekly-sawtooth", 1600, 900, ""),
    "o1": ("dialysis-not-a-free-pass-overview", 1536, 1024, ""),
    "o2": ("dialysis-not-a-free-pass-clinician-overview", 1024, 1536, "fp-fig-tall"),
    "p1": ("dialysis-not-a-free-pass-pt-freedom", 1024, 1024, "fp-fig-sq"),
    "p2": ("dialysis-not-a-free-pass-pt-water", 1024, 1024, "fp-fig-sq"),
    "p3": ("dialysis-not-a-free-pass-pt-potassium", 1024, 1024, "fp-fig-sq"),
    "p4": ("dialysis-not-a-free-pass-pt-phosphorus", 1024, 1024, "fp-fig-sq"),
    "p5": ("dialysis-not-a-free-pass-pt-protein", 1024, 1024, "fp-fig-sq"),
    "p6": ("dialysis-not-a-free-pass-pt-swaps", 1024, 1024, "fp-fig-sq"),
    "p7": ("dialysis-not-a-free-pass-pt-week", 1024, 1024, "fp-fig-sq"),
    "m1": ("dialysis-not-a-free-pass-md-physiology.svg", 1024, 1024, "fp-fig-sq"),
    "m2": ("dialysis-not-a-free-pass-md-targets", 1024, 1024, "fp-fig-sq"),
    "m3": ("dialysis-not-a-free-pass-md-potassium", 1024, 1024, "fp-fig-sq"),
    "m4": ("dialysis-not-a-free-pass-md-phosphorus", 1024, 1024, "fp-fig-sq"),
    "m5": ("dialysis-not-a-free-pass-md-pew", 1024, 1024, "fp-fig-sq"),
    "m6": ("dialysis-not-a-free-pass-md-counsel", 1024, 1024, "fp-fig-sq"),
    # SVG algorithms (tools/dialysis_freepass/make_algorithms.py)
    "a1": ("dialysis-not-a-free-pass-alg-morning-weight.svg", 900, 740, "fp-fig-alg"),
    "a2": ("dialysis-not-a-free-pass-alg-fiesta-day.svg", 900, 840, "fp-fig-alg"),
    "a3": ("dialysis-not-a-free-pass-alg-monday-review.svg", 960, 860, "fp-fig-alg"),
}
# Section lead images (the IgA nephropathy guide model): shown right under each section's h2.
SEC_IMG = {"p-freedom": "p1", "p-water": "p2", "p-potassium": "p3", "p-phosphorus": "p4", "p-protein": "p5",
           "p-filipino": "p6", "p-week": "p7", "md-overview": "o2", "md-physiology": "m1", "md-targets": "m2",
           "md-potassium": "m3", "md-phosphorus": "m4", "md-pew": "m5", "md-counsel": "m6"}


def L(t, tag="span"):
    """Four sibling spans for a (en, tl, ceb, kap) tuple."""
    out = []
    for lang, s in zip(LANGS, t):
        cls = "" if lang == "en" else ' class="lang-hidden"'
        out.append(f'<{tag} data-lang="{lang}"{cls}>{s}</{tag}>')
    return "".join(out)


def img_exists(stem):
    if stem.endswith(".svg"):
        return os.path.exists(os.path.join(ROOT, "images", stem))
    return os.path.exists(os.path.join(ROOT, "images", stem + ".png"))


def table(head, rows, cls="fp-table"):
    th = "".join(f"<th>{L(h)}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{L(c)}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def picture(stem, w, h, alt):
    if stem.endswith(".svg"):
        return (f'<img src="../images/{stem}" alt="{H.escape(alt, quote=True)}" width="{w}" height="{h}" '
                f'loading="lazy" decoding="async">')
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
    return (f'<figure class="fp-fig {cls}">{picture(stem, w, h, t["alt"])}<figcaption>'
            f'<p class="fig-desc">{L(t["desc"])}</p>{abbrevs(t["abbr"])}</figcaption></figure>')


def fig_clin(fid):
    stem, w, h, cls = FIGS[fid]
    if not img_exists(stem):
        return f"<!-- figure pending: {stem}.png -->"
    t = C.FIG_TEXT[fid]
    return (f'<figure class="fp-fig {cls}">{picture(stem, w, h, t["alt"])}<figcaption>'
            f'<p class="fig-desc">{t["desc"]}</p>{abbrevs(t["abbr"])}</figcaption></figure>')


def calc_card(href, title, desc):
    return (f'<a href="{href}" class="calc-card"><div class="calc-card-icon">⌬</div><div class="calc-card-body">'
            f'<div class="calc-card-title">{title}</div><div class="calc-card-desc">{desc}</div></div>'
            f'<span class="calc-card-arrow">Open →</span></a>')


def expand_clin(s):
    s = re.sub(r"\{\{fig:([a-z]\d+)\}\}", lambda m: fig_clin(m.group(1)), s)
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
        return '<ul class="fp-list">' + "".join(f"<li>{L(x)}</li>" for x in b[1]) + "</ul>"
    if k == "alert":
        _, color, icon, h4, p = b
        return (f'<div class="alert alert-{color}"><div class="alert-icon">{icon}</div><div class="alert-body">'
                f"<h4>{L(h4)}</h4><p>{L(p)}</p></div></div>")
    if k == "fig":
        return fig_patient(b[1])
    if k == "key":
        return f'<p class="key-rule">{L(b[1])}</p>'
    if k == "qlist":
        items = "".join(f'<li><label><input type="checkbox" class="fp-q"> {L(x)}</label></li>' for x in b[1])
        btn = ("Print my questions", "I-print ang aking mga tanong", "I-print ang akong mga pangutana", "I-print me ing kutang ku")
        return f'<ul class="fp-qlist">{items}</ul><button type="button" class="fp-btn" id="fp-print-qs">{L(btn)}</button>'
    if k == "table":
        return table(b[1], b[2])
    if k == "cards":
        _, label, cards = b
        inner = "".join(f'<a href="{h}" class="calc-card"><div class="calc-card-icon">{ic}</div><div class="calc-card-body">'
                        f'<div class="calc-card-title">{L(t)}</div><div class="calc-card-desc">{L(d)}</div></div>'
                        f'<span class="calc-card-arrow">Open →</span></a>' for h, ic, t, d in cards)
        return f'<div class="calc-cards-wrap"><div class="calc-cards-label">{L(label)}</div>{inner}</div>'
    if k == "faq":
        return "".join(f'<details class="qa-item"><summary class="qa-q">{L(q)}</summary><div class="qa-a">{L(a)}</div></details>'
                       for q, a in b[1])
    raise ValueError(k)


def patient_sections():
    out = []
    for s in P.SECTIONS:
        body = "\n".join(patient_block(b) for b in s["blocks"])
        lead = fig_patient(SEC_IMG[s["id"]]) + "\n" if s["id"] in SEC_IMG else ""
        out.append(f'<section class="section mode-patient" id="{s["id"]}">\n<div class="section-tag">{L(s["tag"])}</div>\n'
                   f'<h2>{L(s["h2"])}</h2>\n{lead}{body}\n</section>')
    return "\n\n".join(out)


def clinician_sections():
    out = []
    for s in C.SECTIONS:
        lead = fig_clin(SEC_IMG[s["id"]]) + "\n" if s["id"] in SEC_IMG else ""
        out.append(f'<section class="section mode-physician" id="{s["id"]}">\n<div class="section-tag">{s["tag"]}</div>\n'
                   f'<h2>{s["h2"]}</h2>\n{lead}{expand_clin(s["html"])}\n</section>')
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
    tag = P.HERO_TAG
    h1 = P.HERO_H1
    sub = P.HERO_SUB
    sub_md = C.HERO_SUB_MD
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
    c = P.CALL
    om = P.ONE_MINUTE
    items = "".join(f"<li>{L(x)}</li>" for x in om["items"])
    return (f'<div class="alert alert-red" id="fp-urgent"><div class="alert-icon">⛔</div><div class="alert-body"><h4>{L(u["h"])}</h4><p>{L(u["p"])}</p></div></div>\n'
            f'<div class="alert alert-amber" id="fp-call"><div class="alert-icon">⚠️</div><div class="alert-body"><h4>{L(c["h"])}</h4><p>{L(c["p"])}</p></div></div>\n'
            f'<div class="mode-patient"><div class="alert alert-teal" id="fp-one-minute"><div class="alert-icon">💡</div><div class="alert-body"><h4>{L(om["h"])}</h4><ul>{items}</ul></div></div>\n'
            f'<p class="fp-tnote">{L(P.TNOTE)}</p></div>')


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
         "about": [{"@type": "MedicalTherapy", "name": "Hemodialysis"}, {"@type": "MedicalTherapy", "name": "Peritoneal dialysis"},
                   {"@type": "Diet", "name": "Renal diet"},
                   {"@type": "MedicalCondition", "name": "Hyperkalemia"}, {"@type": "MedicalCondition", "name": "Protein-energy wasting"}],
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
    meta("property", "og:image:alt", "Dialysis Is Not a Free Pass: How to Eat After You Start — renalcarematters.com")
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
    pre = pre.replace("wgmr-antigbm-mode", "wgmr-freepass-mode")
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
                  'If you are breathless lying flat, have chest pain, a slow or irregular heartbeat, or sudden weakness, get help now; do not wait to finish reading. '
                  'Study figures describe groups of patients, not individuals. Your own fluid, potassium, phosphorus and protein targets come from your dialysis team.</p>', tail, flags=re.S)
    tail = tail.replace("wgmr-antigbm-mode", "wgmr-freepass-mode").replace("wgmr-antigbm-lang", "wgmr-freepass-lang")
    tail = tail.replace("ag-print-qs", "fp-print-qs").replace(".ag-qlist", ".fp-qlist").replace("ag-unchecked", "fp-unchecked")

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
