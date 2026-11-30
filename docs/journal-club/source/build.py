"""Builds the Journal Club mock appraisal pages from entries.py (MOCK, Nov 30 2026)."""
import html, sys
sys.path.insert(0, "/home/claude/jc-build")
from entries import ENTRIES

CSS = open("/tmp/jc_css.html").read()
HEADER = open("/tmp/jc_header.html").read()
OUT = "/home/claude/jc-mock/journal-club/"
FONTS = '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&amp;family=Inter:wght@500;600;700;800&amp;family=Nunito+Sans:wght@400;600&amp;display=swap">\n'


def page(e):
    esc = html.escape
    url = "https://renalcarematters.com/journal-club/" + e["slug"]
    toc = "".join(f'<a href="#{a}">{t}</a>' for a, t in e["toc"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<!-- MOCK (Nov 30 2026): local preview only, not for deploy. -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{esc(e['short'])} · Journal Club · Renal Care Matters</title>
<meta name="description" content="{esc(e['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(e['short'])} · Journal Club">
<meta property="og:description" content="{esc(e['og'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://renalcarematters.com/images/og/journal-club-{e['slug']}.jpg">
<meta property="article:published_time" content="2026-11-30">
<meta property="og:locale" content="en_PH">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/svg+xml" href="/brand/favicon.svg">
{FONTS}{CSS}</head>
<body>
{HEADER}
<div class="mock-bar">MOCK · sample Journal Club appraisal · local preview, not published</div>

<section class="a-hero"><div class="in">
  <p class="crumb"><a href="./">Journal Club</a> › {e['topic']}</p>
  <div class="a-tags"><span class="tag">{e['design']}</span><span class="vd {e['vclass']}">{e['verdict']}</span></div>
  <h1>{e['title']}</h1>
  <p class="a-dek">{e['dek']}</p>
  <p class="a-meta">Appraised by Dr. William Gregory Rivero · November 30, 2026<br>{e['cite']}</p>
  <nav class="toc" aria-label="On this page">{toc}</nav>
</div></section>

<main class="a-main">
{e['body']}
  <a class="back" href="./">← All Journal Club appraisals</a>
</main>
<footer class="w-foot">&copy; 2026 renalcarematters.com &middot; <a href="/terms">Terms of use</a></footer>
</body>
</html>
"""


import re


def label_tables(s):
    """Tables with a <thead> stack into cards on phones: give each cell its column label."""
    def one(m):
        t = m.group(0)
        if "<thead>" not in t:
            return t
        heads = re.findall(r"<th[^>]*>(.*?)</th>", re.search(r"<thead>(.*?)</thead>", t, re.S).group(1))

        def row(r):
            cells = re.findall(r"<td([^>]*)>(.*?)</td>", r.group(1), re.S)
            out, i = [], 0
            for attrs, txt in cells:
                span = int(re.search(r'colspan="(\d)"', attrs).group(1)) if "colspan" in attrs else 1
                lab = re.sub("<.*?>", "", " / ".join(heads[i:i + span]))
                out.append(f'<td{attrs} data-label="{lab}">{txt}</td>')
                i += span
            return "<tr>" + "".join(out) + "</tr>"
        t = t.replace('<table class="t">', '<table class="t stack">')
        return re.sub(r"<tr>((?:(?!</tr>).)*?<td.*?)</tr>", row, t, flags=re.S)
    return re.sub(r'<table class="t">.*?</table>', one, s, flags=re.S)


for e in ENTRIES:
    open(OUT + e["slug"] + ".html", "w").write(label_tables(page(e)))
    print("wrote", e["slug"])
