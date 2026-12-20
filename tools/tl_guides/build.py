"""Build the standalone Filipino patient guides (/tl/<slug>) in the English guide's page frame.

Run from the repo root:  python3 tools/tl_guides/build.py [--check] [slug ...]

Content source: tools/tl_guides/src/<slug>.html (the Filipino text, written as a plain page; edit text there).
Frame source:   guides/<slug>.html, the English guide named by the source page's hreflang="en" link. Every run takes
                the English page's current head assets, site header, hero picture, footer and floating controls, so the
                Filipino page keeps the same look, theme modes and navigation as its English guide (Dr. Rivero, Dec 20
                2026: "reformat, redesign and restyle the Filipino guides to be more consistent with the English version").

Kept exactly from the source page: <title>, description, canonical, hreflang alternates, og:/twitter: text, JSON-LD,
the URL and every word of the Filipino text. Added: the English guide's share image (og:image / twitter:image), since
the Filipino page had none. Not carried over from the English page: its Listen reader, notes, focus mode and floating
language switch (English-only or meant for the 4-language page), the clinician language lock and its own page scripts.

After building, run patch_theme_modes.py (the generator already refreshes each page's Dim ids) and the publish checks.
Idempotent: a second run writes nothing.
"""
import html, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = Path(__file__).resolve().parent / 'src'
sys.path.insert(0, str(ROOT))

SITE = 'https://renalcarematters.com'
# Scripts in the English page's tail that do not belong on a Filipino-only page.
DROP_SCRIPTS = ('cloudflareinsights', 'clinician-lang-lock', 'academy-focus', 'academy-notes', 'academy-listen',
                'lang-float', 'guide-language')
KEEP_INLINE = ('DARK_KEY', 'scrollTopBtn')          # theme / view toggles and back-to-top; drop page-specific scripts
HEAD_DROP = [r'<title>.*?</title>\s*', r'<meta name="(?:description|keywords|author|robots)"[^>]*>\s*',
             r'<meta property="(?:og|article):[^"]*"[^>]*>\s*', r'<meta name="twitter:[^"]*"[^>]*>\s*',
             r'<link rel="canonical"[^>]*>\s*', r'<link rel="alternate" hreflang[^>]*>\s*',
             r'<script type="application/ld\+json"[^>]*>.*?</script>\s*',
             r'<script[^>]*guide-language\.js[^>]*></script>\s*', r'<style id="lang-hdr-hide">.*?</style>\s*']

CSS = """<style id="tl-guide-css">
.tl-lang{display:flex;gap:4px;margin:12px 0 18px;flex-wrap:wrap}
.tl-lang a{display:inline-block;padding:9px 15px;border:1px solid var(--teal);border-radius:24px;font-size:.92rem;font-weight:700;text-decoration:none;color:var(--teal);background:var(--white)}
.tl-lang a[aria-current],.tl-lang a:hover{background:#165d63;color:#fff}
html[data-theme~="dark"] .tl-lang a{color:#8fd3d8;border-color:#8fd3d8;background:transparent}
html[data-theme~="dark"] .tl-lang a[aria-current],html[data-theme~="dark"] .tl-lang a:hover{background:#0e4a50;color:#fff;border-color:#0e4a50}
.tl-more{margin:30px 0 8px}
.tl-more a{display:inline-block;padding:11px 18px;border-radius:24px;background:#165d63;color:#fff;font-weight:700;text-decoration:none}
.tl-more a:hover{background:#0e4a50}
html .tl-more a,html[data-theme~="dark"] .tl-more a{color:#fff}
html[data-theme~="dark"] .tl-more a{background:#0e4a50}
.tl-note{font-size:.95rem;color:var(--text-muted);margin:8px 0 0}
.tl-refs li a{overflow-wrap:anywhere}
.related-guides .related-card-desc:empty{display:none}
@media print{.tl-lang,.tl-more,.nav-strip{display:none!important}}
</style>"""


def esc(t):
    return html.escape(t, quote=True)


def text_of(h):
    return html.unescape(re.sub(r'<[^>]+>', ' ', h))


def slugify(t):
    t = re.sub(r'[^a-z0-9]+', '-', text_of(t).lower()).strip('-')
    return t[:48].rstrip('-') or 'seksiyon'


def between(s, a, b, start=0):
    i = s.index(a, start)
    return s[i:s.index(b, i)]


def parse_source(s):
    """Split the plain Filipino page into its parts. Fails loudly if the shape changes."""
    head = s[s.index('<title>'):s.index('<style>')]
    body = s[s.index('<body>'):]
    en_url = re.search(r'hreflang="en" href="([^"]+)"', s).group(1)
    eyebrow = re.search(r'<small>(.*?)</small>', body).group(1)
    h1 = re.search(r'<h1>(.*?)</h1>', body, re.S).group(1)
    lede = re.search(r'</h1><p>(.*?)</p></div></header>', body, re.S).group(1)
    art = between(body, '<article>', '</article>')[len('<article>'):]
    asides = re.findall(r'<aside>(.*?)</aside>', art, re.S)
    # The closing link to the English guide (and any deep links before it) are rendered as buttons.
    links = re.findall(r'<p><a href="(/guides/[^"]+)">([^<]+)</a></p>', art)
    art = re.sub(r'\s*<p><a href="/guides/[^"]+">[^<]+</a></p>\s*', '\n', art)
    foot = between(body, '<footer>', '</footer>')
    refs = re.findall(r'<li><a href="([^"]+)">(.*?)</a></li>', between(foot, '<h2>Mga sanggunian</h2>', '</ul>'))
    rest = foot[foot.index('<h2>Iba pang gabay sa Filipino</h2>'):]
    disclaimer = re.search(r'<p>([^<]*)</p>\s*<a href="/guides/">([^<]*)</a>\s*$', rest)
    others = re.findall(r'<a href="(/tl/[^"]+)">(.*?)</a>', rest[:disclaimer.start()])
    return dict(head=head.strip(), en_url=en_url, eyebrow=eyebrow, h1=h1.strip(), lede=lede.strip(), article=art,
                asides=asides, links=links, refs=refs, others=others, disclaimer=disclaimer.group(1),
                all_guides=disclaimer.group(2))


def sections(art):
    """<aside> callouts and h2 groups -> the English guides' alert boxes and <section class="section"> blocks."""
    out, pills, seen = [], [], set()

    def alert(inner):
        urgent = re.search(r'agad|emergency|ambulansiya', text_of(inner), re.I)
        kind, icon = ('alert-amber', '⚠️') if urgent else ('alert-teal', 'ℹ️')
        return (f'<div class="alert {kind}">\n<div class="alert-icon" aria-hidden="true">{icon}</div>\n'
                f'<div class="alert-body"><p>{inner.strip()}</p></div>\n</div>')

    art = re.sub(r'<aside>(.*?)</aside>', lambda m: alert(m.group(1)), art, flags=re.S)
    parts = re.split(r'(<h2>.*?</h2>)', art, flags=re.S)
    lead = parts[0].strip()
    if lead:
        out.append(f'<section class="section" id="simula">\n{lead}\n</section>')
    for i in range(1, len(parts), 2):
        title = re.search(r'<h2>(.*?)</h2>', parts[i], re.S).group(1)
        sid = slugify(title)
        while sid in seen:
            sid += '-2'
        seen.add(sid)
        pills.append((sid, text_of(title).strip()))
        out.append(f'<section class="section" id="{sid}">\n<h2>{title}</h2>\n{parts[i + 1].strip()}\n</section>')
    return '\n'.join(out), pills


def en_frame(en_path):
    s = en_path.read_text()
    head = s[s.index('<head>') + 6:s.index('</head>')]
    for pat in HEAD_DROP:
        head = re.sub(pat, '', head, flags=re.S)
    # Keep the master stylesheet (first <style> after the fonts) but not the guide's own second block.
    styles = [m for m in re.finditer(r'<style>(.*?)</style>', head, re.S)]
    if len(styles) >= 2:
        extra = styles[1]
        head = head[:extra.start()] + head[extra.end():]
    og = re.findall(r'<meta (?:property="og:image[^"]*"|name="twitter:image[^"]*")[^>]*>', s)
    header = between(s, '<header class="site-header">', '</header>') + '</header>'
    header = re.sub(r'<div class="header-lang">.*?</div>', '', header, flags=re.S)
    header = re.sub(r'href="(?!/|https?:|#)([^"]+)"', r'href="/guides/\1"', header)
    fm = re.search(r'<figure class="hero-figure[^"]*">.*?</figure>', s, re.S)
    figure = re.sub(r'<figure class="hero-figure[^"]*">', '<figure class="hero-figure">', fm.group(0))
    crumbs = re.search(r'<nav class="rcm-crumbs".*?</nav>', s, re.S)
    crumbs = crumbs.group(0) if crumbs else ''
    tail = s[s.index('<footer class="guide-footer">'):s.rindex('</body>')]

    def keep(m):
        tag = m.group(0)
        if m.group(1) is not None:  # inline script
            return tag if any(k in tag for k in KEEP_INLINE) else ''
        return '' if any(k in tag for k in DROP_SCRIPTS) else tag
    tail = re.sub(r'<script(?:>(.*?)|[^>]*>.*?)</script>\s*', keep, tail, flags=re.S)
    tail = re.sub(r'<!--.*?-->\s*', '', tail, flags=re.S)
    cards = {}
    for m in re.finditer(r'<a class="related-card[^"]*" href="([^"]+)">(.*?)</a>', s, re.S):
        cards[m.group(1)] = m.group(2)
    return dict(head=head, og=og, header=header, figure=figure, crumbs=crumbs, tail=tail.strip())


def thumb(stem):
    p = f'images/{stem}-rg-thumb.webp'
    return p if (ROOT / p).exists() or _in_git(p) else ''


def _in_git(p):
    import subprocess
    return subprocess.run(['git', 'cat-file', '-e', 'HEAD:' + p], cwd=ROOT, capture_output=True).returncode == 0


def card(href, tag, title, stem):
    t = thumb(stem)
    img = (f'\n<img class="related-card-thumb" src="../{t}" alt="" loading="lazy" decoding="async" width="220" '
           f'height="160">') if t else ''
    cls = 'related-card has-thumb' if t else 'related-card'
    return (f'<a class="{cls}" href="{href}">\n<div class="related-card-tag">{tag}</div>\n'
            f'<div class="related-card-title">{title}</div>\n<div class="related-card-desc"></div>\n'
            f'<div class="related-card-arrow">Basahin →</div>{img}</a>')


def build(slug):
    src = parse_source((SRC / f'{slug}.html').read_text())
    en_route = src['en_url'].replace(SITE, '')
    en_stem = en_route.rsplit('/', 1)[1]
    f = en_frame(ROOT / 'guides' / f'{en_stem}.html')
    body, pills = sections(src['article'])
    words = len(text_of(src['h1'] + ' ' + src['lede'] + ' ' + body).split())
    minutes = max(1, round(words / 200))
    nref = len(src['refs'])
    chip = 'display:inline-block;border-radius:10px;padding:1px 8px;font-size:12px;letter-spacing:.02em;'
    meta = (f'<div class="hero-meta">\n<span class="hero-readtime"><strong>Oras ng pagbasa:</strong> '
            f'<time datetime="PT{minutes}M" style="{chip}background:rgba(184,150,46,.16);border:1px solid rgba(184,150,46,.5)">'
            f'~{minutes} min</time></span>\n<span class="hero-refcount"><strong>Mga Sanggunian:</strong> '
            f'<span style="{chip}background:rgba(120,134,150,.18);border:1px solid rgba(120,134,150,.5)">{nref}</span></span>\n</div>')
    topic = (f'<span aria-hidden="true">›</span><a href="{en_route}" lang="en">'
             f'{esc(text_of(f["crumbs"]).split("›")[-1].strip())}</a>') if f['crumbs'] else ''
    crumb = ('<nav class="rcm-crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span>'
             f'<a href="/guides/">Mga gabay</a>{topic}</nav>')
    switch = (f'<div class="tl-lang" role="group" aria-label="Wika"><a href="{en_route}" lang="en" hreflang="en">English</a>'
              f'<a href="/tl/{slug}" lang="tl" hreflang="tl" aria-current="page">Tagalog</a></div>')
    hero = (f'<section class="hero">\n<div class="container">\n<div class="hero-grid">\n<div class="hero-copy">\n{crumb}'
            f'<div class="hero-tag"><span data-lang="tl">{src["eyebrow"].strip().capitalize()}</span></div>\n'
            f'{switch}\n<h1>{src["h1"]}</h1>\n<p class="hero-sub">{src["lede"]}</p>\n{meta}\n'
            '<div class="rcm-share-slot" aria-hidden="true"></div><style id="rcm-share-slot-css">.rcm-share-slot:empty{display:block;margin:12px 0 0;height:34px}@media (max-width:420px){.rcm-share-slot:empty{height:74px}}@media (max-width:480px) and (hover:none){.rcm-share-slot:empty{height:74px}}.rcm-share+.rcm-share-slot:empty{display:none}@media print{.rcm-share-slot:empty{display:none}}</style>\n'
            f'</div>\n{f["figure"]}\n</div>\n</div>\n</section>')
    nav = '<nav class="nav-strip">\n<div class="nav-pills">\n' + ''.join(
        f'<a class="nav-pill" href="#{i}">{esc(t)}</a>\n' for i, t in pills) + '</div>\n</nav>'
    more = ''.join(f'<p class="tl-more"><a href="{h}" lang="tl">{esc(t)} →</a></p>\n' for h, t in src['links'])
    main = (f'<main class="container">\n{body}\n<section class="section" id="dagdag">\n{more}'
            f'<p class="tl-note">{src["disclaimer"]}</p>\n</section>\n</main>')
    refs = ''.join(f'<li><a href="{h}" rel="noopener">{t}</a></li>\n' for h, t in src['refs'])
    refsec = ('<section class="ref-section" style="max-width:860px;margin:8px auto 0;padding:0 32px;">\n'
              '<details class="ref-acc" style="border:1px solid var(--border);border-radius:12px;background:var(--white);overflow:hidden;">\n'
              '<summary style="cursor:pointer;list-style:none;padding:15px 20px;font-family:Inter,system-ui,sans-serif;font-weight:600;font-size:15px;color:var(--text);display:flex;align-items:center;gap:10px;">\n'
              '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex:none;color:var(--teal);"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>\n'
              f'Mga sanggunian\n<span style="margin-left:auto;font-weight:500;font-size:12px;color:var(--text-muted);">{nref} sanggunian</span>\n'
              f'</summary>\n<ol class="tl-refs" style="margin:0;padding:4px 26px 18px 44px;font-size:13.5px;line-height:1.75;color:var(--text-mid);">\n{refs}</ol>\n</details>\n</section>')
    cards = [card(en_route, 'Gabay sa Ingles', 'Ang mas detalyadong gabay sa Ingles', en_stem)]
    for h, t in src['others']:
        stem = Path(h).name
        cards.append(card(h, 'Gabay sa Filipino', t, stem))
    related = ('<div class="related-guides">\n<h2>Iba pang gabay sa Filipino</h2>\n<div class="related-cards">\n'
               + '\n'.join(cards) + f'\n</div>\n<p class="tl-note"><a href="/guides/">{src["all_guides"]}</a></p>\n</div>')
    head = src['head']
    og = '\n'.join(f['og'])
    out = (f'<!DOCTYPE html>\n<html lang="tl">\n<head>{f["head"].rstrip()}\n{head}\n{og}\n{CSS}\n</head>\n'
           f'<body>\n{f["header"]}\n{hero}\n{nav}\n{main}\n{refsec}\n{related}\n{f["tail"]}\n</body>\n</html>\n')
    import build_theme_dim
    out = build_theme_dim.refresh_dimg(ROOT / 'tl' / f'{slug}.html', out)
    return out


def main(argv):
    check = '--check' in argv
    slugs = [a for a in argv if not a.startswith('-')] or sorted(p.stem for p in SRC.glob('*.html'))
    stale = 0
    for slug in slugs:
        out = build(slug)
        dest = ROOT / 'tl' / f'{slug}.html'
        if dest.exists() and dest.read_text() == out:
            continue
        stale += 1
        print(('stale ' if check else 'wrote ') + str(dest.relative_to(ROOT)))
        if not check:
            dest.write_text(out)
    if check and stale:
        sys.exit(1)


if __name__ == '__main__':
    main(sys.argv[1:])
