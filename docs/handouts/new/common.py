"""Shared chrome for the 15 new handouts (December 1, 2026).

Builds downloads/wgmr-<slug>.html in the house style (_companion-style.css)
plus the new-handout partial _companion-new.css. Run build_new_handouts.py.
"""
import base64
import html as H
from pathlib import Path

import segno

ROOT = Path(__file__).resolve().parents[3]
DL = ROOT / 'downloads'
SITE = 'https://renalcarematters.com'
REVIEWED = 'December 1, 2026'
REVIEWED_ISO = '2026-12-01'
CRED = 'renalcarematters.com · 2026'  # credit is the site only (Dr. Rivero, Dec 1 2026): no name, degrees or PRC


def exists(path):
    p = path.split('#')[0].split('?')[0].strip('/')
    if p in ('drugs', 'guides', 'academy', ''):
        return True
    return (ROOT / (p + '.html')).exists() or (ROOT / p / 'index.html').exists() or (ROOT / p).is_file()


def qr_img(url, cls='rcm-qr'):
    q = segno.make(url, error='m')
    svg = q.svg_inline(scale=1, border=2, dark='#0f1e2e', light='#ffffff', omitsize=True).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)  # img needs xmlns (Dec 8 2026)
    return ('<img class="%s" alt="QR code to %s" src="data:image/svg+xml;base64,%s">'
            % (cls, H.escape(url), base64.b64encode(svg.encode()).decode()))


class Form:
    """Unique AcroForm field names per document."""

    def __init__(self, prefix):
        self.prefix = prefix
        self.n = 0

    def _name(self, hint):
        self.n += 1
        return '%s_%s_%d' % (self.prefix, hint, self.n)

    def i(self, hint='f', w=None, extra=''):
        st = ' style="width:%s"' % w if w else ''
        return '<input type="text" class="rcm-in" name="%s"%s%s>' % (self._name(hint), st, extra)

    def c(self, hint='c', size='3.6mm'):
        return ('<input type="checkbox" class="rcm-chk" name="%s" style="width:%s;height:%s">'
                % (self._name(hint), size, size))

    def line(self, label, hint='f'):
        return ('<div class="nh-field"><table><tr><td>%s</td><td class="fill">%s</td></tr></table></div>'
                % (label, self.i(hint)))

    def row_inputs(self, ncols, hint='r', first=None):
        tds = []
        for k in range(ncols):
            if k == 0 and first is not None:
                tds.append('<td class="lbl">%s</td>' % first)
            else:
                tds.append('<td>%s</td>' % self.i(hint))
        return '<tr>' + ''.join(tds) + '</tr>'

    def chklist(self, items, cols2=False, hint='c'):
        cls = 'nh-chklist cols-2' if cols2 else 'nh-chklist'
        return ('<ul class="%s">' % cls + ''.join(
            '<li>%s %s</li>' % (self.c(hint), it) for it in items) + '</ul>')


def sec(num, title, body, color='', divider=True):
    cls = 'sec divider' if divider else 'sec'
    return ('<div class="%s"><div class="sec-head"><span class="sec-num %s">%s</span>'
            '<span class="sec-title">%s</span></div>%s</div>' % (cls, color, num, title, body))


def box(color, head, body):
    hh = '<div class="nh-bh">%s</div>' % head if head else ''
    return '<div class="nh-box %s">%s%s</div>' % (color, hh, body)


def ul(items, cols2=False):
    return '<ul class="nh-ul%s">' % (' cols-2' if cols2 else '') + ''.join('<li>%s</li>' % x for x in items) + '</ul>'


def ol(items):
    return '<ol class="nh-ol">' + ''.join('<li>%s</li>' % x for x in items) + '</ol>'


def p(t, cls='nh-p'):
    return '<p class="%s">%s</p>' % (cls, t)


def two(a, b):
    return '<table class="nh-2up"><tr><td>%s</td><td>%s</td></tr></table>' % (a, b)


def three(a, b, c):
    return '<table class="nh-3up"><tr><td>%s</td><td>%s</td><td>%s</td></tr></table>' % (a, b, c)


def steps(items, color=''):
    rows = ''.join('<tr><td class="n"><span class="dot %s">%d</span></td><td>%s</td></tr>' % (color, k + 1, t)
                   for k, t in enumerate(items))
    return '<table class="nh-steps">%s</table>' % rows


def lang4(en, tl, ceb, kap, heads=('ENGLISH', 'TAGALOG', 'CEBUANO (BISAYA)', 'KAPAMPANGAN')):
    cells = ['<span class="lh">%s</span>%s' % (h, c) for h, c in zip(heads, (en, tl, ceb, kap))]
    return ('<table class="nh-lang"><tr><td>%s</td><td>%s</td></tr><tr><td>%s</td><td>%s</td></tr></table>'
            % tuple(cells))


def imgph(fname, cls, note):
    """Commented placeholder until the Codex art is placed in images/handouts/."""
    return ('<!-- IMAGE PLACEHOLDER: %s (see docs/handouts/image-prompts/NEW-HANDOUTS.md). When the file is in '
            'images/handouts/, replace this comment with: <img class="%s" src="../images/handouts/%s" alt="%s"> -->'
            % (fname, cls, fname, H.escape(note)))


def card(inner, extra_cls=''):
    return '<div class="nh-card %s">%s</div>' % (extra_cls, inner)


def cardrow(left, right, fold=False):
    if fold:
        return ('<table class="nh-cardrow"><tr><td>%s</td><td>%s</td></tr></table>'
                '<div class="nh-foldtip">✂ Cut along the dashed line · fold on the dotted line · '
                'tape or laminate</div>' % (left, right))
    return ('<table class="nh-cardrow"><tr><td>%s</td><td class="nh-gap"></td><td>%s</td></tr></table>'
            % (left, right))


# ---------------------------------------------------------------- page chrome
def head(m):
    return '''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="UTF-8">
<title>{t} · renalcarematters.com</title>
<meta name="author" content="renalcarematters.com">
<meta name="description" content="{d}">
<meta name="keywords" content="{k}">
<meta name="generator" content="renalcarematters.com companion pipeline (docs/handouts/new/build_new_handouts.py)">
<meta name="dcterms.modified" content="{iso}">
<link rel="stylesheet" href="_companion-style.css">
<link rel="stylesheet" href="_companion-new.css">
</head>
<body class="nh">
'''.format(t=H.escape(m['title']), d=H.escape(m['subject']), k=H.escape(m['keywords']), iso=m.get('reviewed_iso', REVIEWED_ISO))


def strip(m):
    return ('<div class="top-strip"><table><tr><td>%s</td><td>%s</td></tr></table></div>'
            % (H.escape(m['doc_title']), CRED))


def hero(m):
    stats = m.get('stats') or []
    band = ''
    if stats:
        cls = 'kn-band four' if len(stats) == 4 else 'kn-band'
        band = ('<div class="%s"><table><tr>' % cls + ''.join(
            '<td><div class="kn-num">%s</div><div class="kn-label">%s</div></td>' % s for s in stats)
            + '</tr></table></div>')
    return ('<div class="hero"><table><tr><td>'
            '<div class="hero-tag %s">%s</div><div class="hero-title">%s</div><div class="hero-sub">%s</div></td>'
            '<td class="hero-right"><div class="hero-mark">%s</div>'
            '<div class="hero-url">renalcarematters.com</div></td></tr></table></div>%s'
            % (m.get('tag_color', 'teal'), m['tag'], m['hero_title'], m['hero_sub'], m.get('emoji', '🩺'), band))


def runhdr(m, title):
    return ('<div class="page-hdr"><table><tr><td><div class="page-hdr-title">%s</div>'
            '<div class="page-hdr-sub">%s</div></td></tr></table></div>' % (title, H.escape(m['doc_title'])))


def footer(m, i, n):
    g = SITE + '/' + m['guide']
    return ('<div class="doc-ftr"><table><tr><td><strong>For educational use only.</strong> %s '
            'Last reviewed: %s.</td><td><a class="url" href="%s">renalcarematters.com</a><br>Page %d of %d</td></tr></table></div>'
            % (m.get('disclaimer', 'This handout does not replace individualized advice from your own doctor or care team.'),
               m.get('reviewed', REVIEWED), g, i, n))


def links_block(m, refs, titles):
    g = SITE + '/' + m['guide']
    tools = []
    for path, label in m.get('tools', []):
        if exists(path):
            tools.append('<a href="%s/%s">%s</a>' % (SITE, path, H.escape(label)))
        else:
            raise SystemExit('tool page missing: %s (%s)' % (path, m['slug']))
    more = []
    for path, label in m.get('more_guides', []):
        if exists(path):
            more.append('<a href="%s/%s">%s</a>' % (SITE, path, H.escape(label)))
        else:
            raise SystemExit('guide page missing: %s (%s)' % (path, m['slug']))
    rows = ['<div class="rcm-line"><b>Full guide:</b> <a href="%s">%s</a></div>' % (g, g.replace('https://', ''))]
    if more:
        rows.append('<div class="rcm-line"><b>Also read:</b> ' + ' · '.join(more) + '</div>')
    if tools:
        rows.append('<div class="rcm-line"><b>Tools on the site:</b> ' + ' · '.join(tools) + '</div>')
    if len(titles) >= 3:
        pairs = [x if isinstance(x, tuple) else (k + 1, x) for k, x in enumerate(titles)]
        rows.append('<div class="rcm-line"><b>In this handout:</b> ' + ' · '.join(
            '<a href="#p%d">%d. %s</a>' % (j, j, H.escape(t)) for j, t in pairs) + '</div>')
    rows.append('<div class="rcm-reviewed">Last reviewed: %s · Free to print for personal and clinic use · '
                '<a href="%s/terms">Terms of use</a></div>' % (m.get('reviewed', REVIEWED), SITE))
    refs_html = ''
    if refs:
        refs_html = ('<div class="rcm-refs"><div class="rcm-refs-h">References (APA 7)</div><ol>'
                     + ''.join('<li>%s</li>' % r for r in refs) + '</ol></div>')
    # m['video'] (Dec 1 2026, Dr. Rivero): the handout's cartoon explainer, self-hosted at /watch/<name>; the PDF gets a
    # second QR code and a link, the HTML companion a thumbnail card (see assemble()).
    vcell = ''
    if m.get('video'):
        w = '%s/watch/%s' % (SITE, m['video'])
        rows.insert(1, '<div class="rcm-line"><b>Watch the how-to video:</b> <a href="%s">%s</a></div>' % (w, w.replace('https://', '')))
        vcell = '<td class="rcm-qr-cell">%s<div class="rcm-qr-cap">Scan to watch the how-to video</div></td>' % qr_img(w)
    return ('<div class="rcm-links" id="rcm-links"><table><tr><td class="rcm-qr-cell">%s'
            '<div class="rcm-qr-cap">Scan to open the full guide</div></td>%s<td>'
            '<div class="rcm-h">Keep learning on renalcarematters.com</div>%s</td></tr></table>%s</div>'
            % (qr_img(g), vcell, ''.join(rows), refs_html))


def _fig_src(f):
    """The print copy (images/handouts/print/<stem>.jpg, 2055 px) when it exists, else the source PNG."""
    stem = f.rsplit('.', 1)[0]
    return ('print/%s.jpg' % stem) if (ROOT / 'images' / 'handouts' / 'print' / (stem + '.jpg')).is_file() else f


def figure_page(fig):
    """A full-width figure page: 3:2 art placed at 174 mm wide, height auto (Dr. Rivero, Dec 1 2026: figures full-width)."""
    return ('<div class="fig-head"><div class="fig-title">%s</div><div class="fig-sub">%s</div></div>'
            '<div class="fig-grow"><img class="fig-img fig-page150" src="../images/handouts/%s" alt="%s">'
            '<div class="fig-cap">%s</div></div>' % (fig['title'], fig['sub'], _fig_src(fig['file']), H.escape(fig['alt']), fig['cap']))


def assemble(m, pages, refs):
    """pages: list of (title, body). Page 1 carries the hero; the last page ends with the links box.

    m['figure'] (optional): {file, title, sub, alt, cap}. When images/handouts/<file> exists, a
    full-page figure page is inserted before the last page; until then a placeholder comment
    marks the spot (prompt in docs/handouts/image-prompts/NEW-HANDOUTS.md)."""
    pages = list(pages)
    fig = m.get('figure')
    fig_at = None
    if fig and (ROOT / 'images' / 'handouts' / fig['file']).is_file():
        fig_at = len(pages) - 1
        pages.insert(fig_at, (fig['plain_title'], None))
    pages = reflow(m, pages, refs)
    n = len(pages)
    titles = [t for t, _ in pages]
    uniq = []  # (page number, title): a section that now spans pages is listed once
    for j, t in enumerate(titles, 1):
        if not uniq or uniq[-1][1] != t:
            uniq.append((j, t))
    out = [head(m)]
    for k, (title, body) in enumerate(pages):
        i = k + 1
        out.append('<!-- ===================== PAGE %d — %s ===================== -->' % (i, H.escape(title)))
        if body is None:
            out.append('<div class="page page-fig" id="p%d">' % i)
            out.append(figure_page(fig))
            out.append(footer(m, i, n))
            out.append('</div><!-- /page %d -->' % i)
            continue
        out.append('<div class="page" id="p%d">' % i)
        if i == n and fig and fig_at is None:
            out.append(imgph(fig['file'], 'fig-img fig-page150', fig['alt']).replace(
                'replace this comment with', 'rerun docs/handouts/new/build_new_handouts.py; it adds a full-page figure page with'))
        if i == 1:
            out.append(strip(m))
            out.append(hero(m))
            if n >= 3:
                out.append('<div class="rcm-toc-strip"><b>Contents:</b> ' + ' · '.join(
                    '<a href="#p%d">%d. %s</a>' % (j, j, H.escape(t)) for j, t in uniq) + '</div>')
            if m.get('video'):
                # screen only: the explainer card (explainer_embed.py; its CSS hides it in print, so the PDF is unchanged
                # here and carries the video QR code in the links box instead)
                import sys as _s
                _s.path.insert(0, str(ROOT))
                import explainer_embed as _xe
                out.append('<div class="sec">' + _xe.embed(m['video'], 'explainer') + '</div>')
        else:
            out.append(runhdr(m, title))
        out.append(body)
        if i == (m.get('links_page') or n):   # links_page (Dec 22 2026): keep the links box off a cut-out or reprinted last page
            out.append(links_block(m, refs, uniq))
        out.append(footer(m, i, n))
        out.append('</div><!-- /page %d -->' % i)
    out.append('</body>\n</html>\n')
    return '\n'.join(out)


def steps2(items, color=''):
    """Numbered steps split into two side-by-side columns."""
    h = (len(items) + 1) // 2

    def col(sub, start):
        return '<table class="nh-steps">%s</table>' % ''.join(
            '<tr><td class="n"><span class="dot %s">%d</span></td><td>%s</td></tr>' % (color, start + k, t)
            for k, t in enumerate(sub))
    return two(col(items[:h], 1), col(items[h:], h + 1))


# ---------------------------------------------------------------- reflow (Dec 1 2026 gap pass)
REFLOW_SAFETY = 4.0   # mm kept free above the pinned footer
FTR_H = 13.0          # .nh .page padding-bottom reserved for the footer
GAP_FRAC = 0.18       # a page left more than this empty gets a write-in box


def notes_box(h_mm, label='My notes and questions for my care team'):
    n = max(1, int((h_mm - 17) // 8.5))
    return ('<div class="sec rcm-notes-sec"><div class="fl-notes" style="height:%.1fmm"><div class="ct">%s</div>'
            '<div class="fl-notes-sub">Write down what you want to ask or tell your doctor, nurse or dietitian at your '
            'next visit.</div>%s</div></div>' % (h_mm, label, '<div class="ln"></div>' * n))


def _chunks(body):
    """Top-level blocks of a page body, as HTML strings (comments stay with the next block)."""
    from lxml import html as LH, etree
    frags = LH.fragments_fromstring(body)
    out, pend = [], ''
    for f in frags:
        if isinstance(f, str):
            pend += f
            continue
        h = etree.tostring(f, encoding='unicode', method='html', with_tail=True)
        if not isinstance(f.tag, str):  # comment
            pend += h
            continue
        out.append(pend + h)
        pend = ''
    if pend and out:
        out[-1] += pend
    elif pend:
        out.append(pend)
    return out


def _measure_reflow(m, chunks, chrome1, links):
    from weasyprint import HTML
    MMp = 25.4 / 96
    body = ''.join('<div class="mchunk" data-k="%d" style="display:flow-root">%s</div>' % (k, c)
                   for k, c in enumerate(chunks + [links]))
    css = ('<style>@page{size:210mm 6000mm;margin:0}.nh .page{height:auto!important;overflow:visible!important;'
           'padding-bottom:0!important}</style></head>')
    doc = (head(m).replace('</head>', css)
           + '<div class="page"><div class="mc1" style="display:flow-root">%s</div><div class="mhdr" '
             'style="display:flow-root">%s</div>%s</div></body></html>' % (chrome1, runhdr(m, 'X'), body))
    rend = HTML(string=doc, base_url=str(DL) + '/').render()
    hs = {}

    def walk(bx):
        el = getattr(bx, 'element', None)
        if el is not None and getattr(bx, 'element_tag', None) == 'div':
            c = el.get('class') or ''
            if c == 'mchunk':
                hs[int(el.get('data-k'))] = bx.margin_height() * MMp
            elif c in ('mc1', 'mhdr'):
                hs[c] = bx.margin_height() * MMp
        for ch in getattr(bx, 'children', []) or []:
            walk(ch)
    for pg in rend.pages:
        walk(pg._page_box)
    return [hs.get(k, 0) for k in range(len(chunks) + 1)], hs.get('mc1', 60), hs.get('mhdr', 20)


def reflow(m, pages, refs):
    """Re-pack the page bodies so no page is left with a large blank (Dec 1 2026 gap pass).
    Blocks keep their order, except that a figure block that does not fit may float to the top of the next page while
    later blocks fill the gap. Full-page figure pages (body None) stay where they are. Pages that still have a large
    gap get a 'My notes and questions' write-in box. m['no_reflow'] keeps the hand layout."""
    if m.get('no_reflow'):
        return pages
    items = []   # (orig page index, html or None)
    for k, (t, b) in enumerate(pages):
        if b is None:
            items.append((k, None))
        else:
            items.extend((k, c) for c in _chunks(b))
    texts = [c for _, c in items if c is not None]
    titles0 = [t for t, _ in pages]
    chrome1 = strip(m) + hero(m) + ('<div class="rcm-toc-strip"><b>Contents:</b> ' + ' · '.join(
        '<a>%d. %s</a>' % (j + 1, H.escape(t)) for j, t in enumerate(titles0)) + '</div>' if len(pages) >= 3 else '')
    links = links_block(m, refs, titles0)
    hs, c1, hdr = _measure_reflow(m, texts, chrome1, links)
    links_h = hs[-1]
    it = iter(hs[:-1])
    seq = [(k, c, (next(it) if c is not None else 0)) for k, c in items]
    avail1 = 297 - FTR_H - c1 - REFLOW_SAFETY - 3
    availn = 297 - FTR_H - hdr - REFLOW_SAFETY

    def is_fig(c):
        return c is not None and ('nh-figblk' in c[:200] or c.lstrip().startswith('<figure'))

    def binds_prev(c):
        return 'nh-foldtip' in c[:80]

    out = []          # [orig_index, [chunks], used, avail]
    cur = [None, [], 0.0, avail1]
    deferred = []
    queue = list(seq)

    def close():
        out.append(cur[:])

    def fresh():
        nonlocal cur
        cur = [None, [], 0.0, availn]
        while deferred and deferred[0][2] <= cur[3] - cur[2]:
            k, c, h = deferred.pop(0)
            add(k, c, h)

    def add(k, c, h):
        if cur[0] is None:
            cur[0] = k
            c = c.replace('class="sec divider"', 'class="sec"', 1)
        cur[1].append(c)
        cur[2] += h

    while queue:
        k, c, h = queue.pop(0)
        if c is None:   # full-page figure page: a barrier
            if cur[1]:
                close()
            while deferred:
                fresh(); close() if cur[1] else None
            out.append([k, None, 0, 0])
            cur = [None, [], 0.0, availn]
            continue
        group = [(k, c, h)]
        while queue and queue[0][1] is not None and binds_prev(queue[0][1]):
            group.append(queue.pop(0))
        gh = sum(x[2] for x in group)
        free = cur[3] - cur[2]
        if is_fig(c) and (deferred or (gh > free and cur[1])):
            if free > GAP_FRAC * cur[3] and cur[1] and gh <= availn:
                deferred.extend(group)
                continue
        while gh > cur[3] - cur[2] and cur[1]:
            close(); fresh()
        for x in group:
            add(*x)
    while deferred:
        if cur[1] and deferred[0][2] <= cur[3] - cur[2]:
            add(*deferred.pop(0))
        else:
            if cur[1]:
                close()
            fresh()
    # the links box (and references) on the last page
    if cur[1] and cur[2] + links_h <= cur[3]:
        cur[2] += links_h
        close()
    else:
        if cur[1]:
            close()
        out.append([out[-1][0] if out else 0, [], links_h, availn])
    # gap control: a write-in box on pages left largely blank
    n_notes = 0
    for j, pg in enumerate(out):
        if pg[1] is None:
            continue
        free = pg[3] - pg[2]
        last = j == len(out) - 1
        if (not last and free > GAP_FRAC * pg[3]) or (last and free > 0.6 * pg[3]):
            label = 'My notes and questions for my care team' if n_notes == 0 else 'More notes and questions'
            pg[1].append(notes_box(free - 7, label))
            n_notes += 1
    res = []
    for k, chunks, used, av in out:
        title = titles0[k] if k is not None else titles0[-1]
        res.append((title, None if chunks is None else ''.join(chunks)))
    return res
