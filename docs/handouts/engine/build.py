#!/usr/bin/env python3
"""
Companion handout engine (December 1, 2026).

Reads  docs/handouts/src/<name>.html   (metadata JSON + a flat list of content blocks)
Writes downloads/<name>.html          (A4 pages, each .fl-page exactly one page)
then   python3 build_companion_pdfs.py <name>  renders the PDF.

Pagination is measured, not guessed: every block (and every table row / list item)
is laid out once by WeasyPrint at the real column width, then packed greedily into
pages. Tables split between rows (header row repeated), lists split between items,
everything else stays whole. Headings keep with the block that follows them.
The result is re-rendered and checked: page count must equal the number of pages
written and no page body may run into its footer.

Usage:
  python3 docs/handouts/engine/build.py <name> [<name> ...]     # build HTML only
  python3 docs/handouts/engine/build.py --pdf <name> ...         # also render PDF + check
"""
import sys, json, re, html as H, copy, subprocess, base64
from pathlib import Path
from lxml import html as LH, etree
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / 'docs/handouts/src'
import os
DL = Path(os.environ['HANDOUT_OUT']) if os.environ.get('HANDOUT_OUT') else ROOT / 'downloads'
SITE = 'https://renalcarematters.com'
MM = 25.4 / 96  # px -> mm
PAGE_H = 297.0
SPLIT_TAGS = ('fl-t', 'fl-cards', 'fl-ul', 'fl-ol', 'fl-refs', 'fl-callx')


def call_units(el):
    """Split points of a callout box (Dec 1 2026 gap pass): its heading (.ct) and each paragraph / list item."""
    ct, units = None, []
    for c in el:
        if not isinstance(c.tag, str):
            continue
        if 'ct' in (c.get('class') or '').split() and ct is None and not units:
            ct = c
        elif c.tag in ('ul', 'ol'):
            units.extend(li for li in c if isinstance(li.tag, str))
        else:
            units.append(c)
    return ct, units


try:
    import segno
except ImportError:
    segno = None


def qr_img(url):
    q = segno.make(url, error='m')
    svg = q.svg_inline(scale=1, border=2, dark='#0f1e2e', light='#ffffff', omitsize=True).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)  # img needs xmlns (Dec 8 2026)
    return ('<img class="rcm-qr" alt="QR code to %s" src="data:image/svg+xml;base64,%s">'
            % (H.escape(url), base64.b64encode(svg.encode()).decode()))


def exists(path):
    p = path.split('#')[0].split('?')[0].strip('/')
    if p in ('drugs', 'guides', 'academy', ''):
        return True
    return (ROOT / (p + '.html')).exists() or (ROOT / p).is_file() or (ROOT / p / 'index.html').exists()


def ser(el):
    return etree.tostring(el, encoding='unicode', method='html', with_tail=False)


def classes(el):
    return (el.get('class') or '').split()


# ---------------------------------------------------------------- chrome
def head(meta):
    kw = H.escape(meta.get('keywords', ''))
    return f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="UTF-8">
<title>{H.escape(meta['title'])}</title>
<meta name="author" content="renalcarematters.com">
<meta name="description" content="{H.escape(meta.get('subject', ''))}">
<meta name="keywords" content="{kw}">
<meta name="generator" content="renalcarematters.com companion engine (docs/handouts/engine/build.py)">
<meta name="dcterms.modified" content="{meta.get('reviewed_iso', '2026-12-01')}">
<link rel="stylesheet" href="_companion-style.css">
{('<style id="fl-dense">' + meta['extra_css'] + '</style>') if meta.get('extra_css') else ''}
</head>
'''


def strip(meta):
    return (f'<div class="top-strip"><table><tr><td>{H.escape(meta["doc_title"])}</td>'
            f'<td>renalcarematters.com · 2026</td></tr></table></div>')


def hero(meta):
    stats = meta.get('stats') or []
    band = ''
    if stats:
        cls = 'kn-band four' if len(stats) == 4 else 'kn-band'
        band = (f'<div class="{cls}"><table><tr>' + ''.join(
            f'<td><div class="kn-num">{s[0]}</div><div class="kn-label">{s[1]}</div></td>' for s in stats)
            + '</tr></table></div>')
    tag = meta.get('tag_color', 'teal')
    return (f'<div class="hero"><table><tr><td>'
            f'<div class="hero-tag {tag}">{meta["tag"]}</div>'
            f'<div class="hero-title">{meta["hero_title"]}</div>'
            f'<div class="hero-sub">{meta["hero_sub"]}</div></td>'
            f'<td class="hero-right"><div class="hero-mark">{meta.get("emoji", "🩺")}</div>'
            f'<div class="hero-url">renalcarematters.com</div></td></tr></table></div>' + band)


def runhdr(meta, title):
    return (f'<div class="page-hdr"><table><tr><td><div class="page-hdr-title">{title}</div>'
            f'<div class="page-hdr-sub">{H.escape(meta["doc_title"])}</div></td></tr></table></div>')


def footer(meta, i, n):
    g = SITE + '/' + meta['guide']
    return (f'<div class="doc-ftr fl-ftr"><table><tr><td><strong>For educational use only.</strong> '
            f'{meta.get("disclaimer", "This handout does not replace individualized advice from your own doctor or care team.")}'
            f'</td><td><a class="url" href="{g}">renalcarematters.com</a> · Page {i} of {n}</td></tr></table></div>')


def links_block(meta):
    g = SITE + '/' + meta['guide']
    tools = []
    for path, label in meta.get('tools', []):
        if exists(path):
            tools.append(f'<a href="{SITE}/{path}">{H.escape(label)}</a>')
        else:
            print('   ! tool page missing, skipped:', path)
    rows = [f'<div class="rcm-line"><b>Full guide:</b> <a href="{g}">{g.replace("https://", "")}</a></div>']
    if tools:
        rows.append('<div class="rcm-line"><b>Tools on the site:</b> ' + ' · '.join(tools) + '</div>')
    rows.append(f'<div class="rcm-reviewed">Last reviewed: {meta.get("reviewed", "December 1, 2026")} · Free to print for '
                f'personal and clinic use · <a href="{SITE}/terms">Terms of use</a></div>')
    return ('<div class="rcm-links" id="rcm-links"><table><tr>'
            f'<td class="rcm-qr-cell">{qr_img(g)}<div class="rcm-qr-cap">Scan to open the full guide</div></td>'
            '<td><div class="rcm-h">Keep learning on renalcarematters.com</div>' + ''.join(rows) +
            '</td></tr></table></div>')


# ---------------------------------------------------------------- blocks
class Block:
    def __init__(self, el):
        self.el = el
        c = classes(el)
        self.kind = next((k for k in SPLIT_TAGS if k in c), None)
        self.heading = el.tag in ('h2', 'h3') or 'fl-h' in c or 'fl-h3' in c
        self.pagebreak = 'fl-pagebreak' in c
        self.h = 0.0
        self.parts = []     # (child html, height) for splittable blocks
        self.head_h = 0.0   # thead height for tables


def fill_slots(raw):
    """<!-- VA-SLOT:<file> --> becomes a full-column (174 mm) figure once images/handouts/<file> exists (Dec 1 2026)."""
    imgdir = Path(__file__).resolve().parents[3] / 'images' / 'handouts'

    def fig(m):
        f = m.group(1)
        pj = 'print/' + f.rsplit('.', 1)[0] + '.jpg'
        if not (imgdir / f).is_file() and not (imgdir / pj).is_file():  # Dec 18 2026: the print copy alone is enough
            return m.group(0)
        if (imgdir / pj).is_file():
            f = pj  # ~300 dpi JPEG print copy at 174 mm (2055 px)
        if f.startswith('fastfood-'):
            return ('<figure class="fl-fig w174"><img src="../images/handouts/%s" alt="A kidney-smarter fast-food order next to a usual order">'
                    '<figcaption><b>Order smarter.</b> The same fast-food counter, a usual order and a kidney-smarter one.</figcaption></figure>' % f)
        return ('<figure class="fl-fig w174"><img src="../images/handouts/%s" alt="Visual abstract: the key messages of this handout at a glance">'
                '<figcaption><b>At a glance.</b> The key messages of this handout in one picture.</figcaption></figure>' % f)
    return re.sub(r'<!-- VA-SLOT:([\w.-]+) -->', fig, raw)


def load(name):
    raw = fill_slots((SRC / (name + '.html')).read_text())
    doc = LH.fromstring(raw)
    meta = json.loads(doc.xpath('//script[@id="meta"]')[0].text)
    main = doc.xpath('//main')[0]
    for el in main:
        if isinstance(el.tag, str) and el.tag == 'div' and 'fl-call' in classes(el) and len(call_units(el)[1]) >= 3:
            el.set('class', (el.get('class') or '') + ' fl-callx')
    blocks = [Block(el) for el in main if isinstance(el.tag, str) and _if_exists_ok(el)]
    return meta, blocks


def _if_exists_ok(el):
    """Added Dec 1 2026 (figure slots): a block carrying data-if-exists="images/handouts/x.png" is kept only
    once that file exists, so a figure slot fills itself when the art is placed."""
    need = el.get('data-if-exists')
    return not need or (ROOT / need).is_file()


def measure(meta, blocks, chrome):
    """Lay out everything once on a very tall page; return heights in mm."""
    kind = meta.get('kind', 'patient')
    parts = ['<body class="k-%s"><div class="m-chrome">' % kind]
    for k, v in chrome.items():
        parts.append(f'<div class="mb" id="c-{k}" style="display:flow-root">{v}</div>')
    parts.append('</div><div class="fl-body">')
    for i, b in enumerate(blocks):
        el = copy.deepcopy(b.el)
        if b.kind:
            if b.kind in ('fl-t', 'fl-cards'):
                for j, tr in enumerate(el.xpath('./tbody/tr|./tr')):
                    tr.set('data-m', f'b{i}r{j}')
                th = el.xpath('./thead')
                if th:
                    th[0].set('data-m', f'b{i}h')
            elif b.kind == 'fl-callx':
                ct, units = call_units(el)
                for j, u in enumerate(units):
                    u.set('data-m', f'b{i}r{j}')
                if ct is not None:
                    ct.set('data-m', f'b{i}h')
            else:
                for j, li in enumerate(el.xpath('./li')):
                    li.set('data-m', f'b{i}r{j}')
        parts.append(f'<div class="mb" data-m="b{i}" style="display:flow-root">{ser(el)}</div>')
    parts.append('</div></body>')
    doc = (head(meta).replace('</head>', '<style>@page{size:210mm 6000mm;margin:0}</style></head>')
           + ''.join(parts) + '</html>')
    rend = HTML(string=doc, base_url=str(DL) + '/').render()
    hs = {}

    def walk(box):
        el = getattr(box, 'element', None)
        if el is not None and getattr(box, 'element_tag', None):
            key = el.get('data-m') or (el.get('id') if (el.get('id') or '').startswith('c-') else None)
            if key and key not in hs and getattr(box, 'height', None) is not None:
                hs[key] = box.margin_height() * MM
        for c in getattr(box, 'children', []) or []:
            walk(c)
    for p in rend.pages:
        walk(p._page_box)
    for i, b in enumerate(blocks):
        b.h = hs.get(f'b{i}', 0)
        if b.kind:
            b.head_h = hs.get(f'b{i}h', 0)
            if b.kind == 'fl-callx':
                b.head_h += 8.5  # box padding, border and bottom margin
                kids = call_units(b.el)[1]
            else:
                kids = (b.el.xpath('./tbody/tr|./tr') if b.kind in ('fl-t', 'fl-cards') else b.el.xpath('./li'))
            b.parts = [(k, hs.get(f'b{i}r{j}', 0)) for j, k in enumerate(kids)]
            if b.kind == 'fl-refs' and 'column-count' in meta.get('extra_css', ''):
                b.parts = [(k, h / 2) for k, h in b.parts]  # Dec 18 2026: compact refs set in two columns
    return {k[2:]: v for k, v in hs.items() if k.startswith('c-')}


def sub_block(b, rows, start_index):
    if b.kind == 'fl-callx':
        ct, units = call_units(b.el)
        if len(rows) == len(units):
            return ser(b.el)
        box = etree.Element('div', dict(b.el.attrib))
        if ct is not None:
            c2 = copy.deepcopy(ct); c2.tail = None
            if start_index:
                c2.append(LH.fragment_fromstring('<span class="fl-cont"> (continued)</span>'))
            box.append(c2)
        cur = None
        for u in rows:
            par = u.getparent()
            if par is not b.el:
                if cur is None or cur[0] is not par:
                    lst = etree.SubElement(box, par.tag, dict(par.attrib))
                    if par.tag == 'ol':
                        lis = [x for x in par if isinstance(x.tag, str)]
                        lst.set('start', str(int(par.get('start') or 1) + lis.index(u)))
                    cur = (par, lst)
                c = copy.deepcopy(u); c.tail = None; cur[1].append(c)
            else:
                cur = None
                c = copy.deepcopy(u); c.tail = None; box.append(c)
        return ser(box)
    el = copy.deepcopy(b.el)
    if b.kind in ('fl-t', 'fl-cards'):
        body = el.xpath('./tbody')
        target = body[0] if body else el
        for tr in target.xpath('./tr'):
            target.remove(tr)
        for tr in rows:
            target.append(copy.deepcopy(tr))
    else:
        for li in el.xpath('./li'):
            el.remove(li)
        for li in rows:
            el.append(copy.deepcopy(li))
        if el.tag == 'ol' and start_index:
            el.set('start', str(start_index + 1))
    return ser(el)


NOTES_LANG = {  # one-language pages (e.g. the four-language anemia handout) get the box in that page's language
    'tagalog': ('Mga tala at tanong ko para sa aking care team',
                'Isulat ang gusto mong itanong o sabihin sa iyong doktor, nars o dietitian sa susunod na pagbisita.'),
    'cebuano': ('Akong mga nota ug pangutana para sa akong care team',
                'Isulat ang gusto nimong ipangutana o isulti sa imong doktor, nars o dietitian sa sunod nga bisita.'),
    'kapampangan': ('Deng tala ku at kutang para king care team ku',
                    'Isulat mo ing buri mung kutang o sabyan king doktor, nars o dietitian mu king susunod a bisita.'),
}


def notes_html(meta, h_mm, label=None, lang=None):
    """Write-in box that fills a page gap (Dec 1 2026 gap pass): 'My notes and questions for my care team'."""
    clin = meta.get('kind') == 'clin'
    label = label or ('Notes' if clin else 'My notes and questions for my care team')
    sub = '' if clin else ('<div class="fl-notes-sub">Write down what you want to ask or tell your doctor, nurse or '
                           'dietitian at your next visit.</div>')
    if lang in NOTES_LANG and not clin:
        label, s2 = NOTES_LANG[lang]
        sub = '<div class="fl-notes-sub">%s</div>' % s2
    n = max(1, int((h_mm - (17 if sub else 11)) // 8.5))
    return ('<div class="fl-notes" style="height:%.1fmm"><div class="ct">%s</div>%s%s</div>'
            % (h_mm, label, sub, '<div class="ln"></div>' * n))


def is_fig(b):
    return b.el.tag == 'figure' or 'fl-fig' in classes(b.el)


EST = {}


def paginate(meta, blocks, ch, safety):
    """Greedy packing with gap control (Dec 1 2026 gap pass):
    - headings never end a page (trailing headings move to the next page with their content);
    - a figure that does not fit floats to the top of the next page while later blocks fill the gap;
    - a hard page break that would leave a large gap gets a notes write-in box first."""
    ch = dict(ch); ch['ftr'] = max(ch['ftr'], 6.3)  # the footer is absolutely positioned (measures 0): reserve its 6 mm
    first_avail = PAGE_H - ch['hero'] - ch['strip'] - ch['ftr'] - 4 - safety
    cont_avail = PAGE_H - ch['hdr'] - ch['strip'] - ch['ftr'] - 4 - safety
    pages = [[]]
    st = {'rem': first_avail}
    queue = [(b, None) for b in blocks]
    titles = ['']
    deferred = []      # figures (with their heading) waiting for the next page
    GAP = 0.18 * cont_avail

    def has_body(pg):
        return any(not blk.heading for _, _, blk in pg)

    def put(frag, b, h):
        pages[-1].append(('html', frag, b))
        EST[frag] = h
        st['rem'] -= h
        if b.heading and b.el.tag == 'h2' and titles[-1] is None:
            titles[-1] = b.el.text_content().strip()

    def newpage(carry=True):
        moved = []
        if carry and has_body(pages[-1]):
            while pages[-1] and pages[-1][-1][2].heading:
                moved.insert(0, pages[-1].pop())
        pages.append([]); titles.append(None); st['rem'] = cont_avail
        while deferred and deferred[0][1] <= st['rem']:
            for frag, b in deferred.pop(0)[0]:
                put(frag, b, b.h)
        for t, frag, b in moved:
            put(frag, b, b.h)

    def defer_or_break(unit, h):
        """unit = [(frag, block)], total height h. Defer when it would leave a big gap, else start a new page."""
        if st['rem'] > GAP and has_body(pages[-1]) and h <= cont_avail:
            deferred.append((unit, h))
            return
        if pages[-1]:
            newpage()
        for frag, b in unit:
            put(frag, b, b.h)

    def page_lang():
        for _, _, blk in pages[-1]:
            if blk.el.tag == 'h2':
                w = blk.el.text_content().strip().split(' ')[0].lower()
                return w if w in NOTES_LANG else None
        return None

    def notes_fill():
        if st['rem'] > GAP and pages[-1]:
            hh = st['rem'] - 3
            frag = notes_html(meta, hh, lang=page_lang())
            nb = Block(LH.fragment_fromstring(frag)); nb.h = hh + 1
            put(frag, nb, nb.h)

    while queue:
        b, rows = queue.pop(0)
        if b.pagebreak:
            if meta.get('compact'):
                continue  # Dec 18 2026: compact (booklet) handouts flow on without a forced break
            if deferred:
                newpage(carry=False)
                while deferred:
                    newpage(carry=False)
            notes_fill()
            if pages[-1]:
                newpage(carry=False)
            continue
        if b.heading:
            nxt = queue[0][0] if queue else None
            if nxt is not None and is_fig(nxt) and queue[0][1] is None:
                if deferred or (b.h + nxt.h > st['rem'] and pages[-1]):
                    queue.pop(0)
                    defer_or_break([(ser(b.el), b), (ser(nxt.el), nxt)], b.h + nxt.h)
                    continue
                put(ser(b.el), b, b.h)
                continue
            need = b.h + (min(nxt.h, 25) if nxt and not nxt.kind else
                          (nxt.head_h + (nxt.parts[0][1] if nxt and nxt.parts else 0) + 3.3 if nxt else 0))
            if need > st['rem'] and pages[-1]:
                newpage()
            put(ser(b.el), b, b.h)
            continue
        if b.kind:
            items = rows if rows is not None else b.parts
            start = len(b.parts) - len(items)
            total = b.head_h + sum(h for _, h in items) + (3.3 if b.kind == 'fl-t' else 2)
            if total <= st['rem']:
                put(sub_block(b, [r for r, _ in items], start), b, total)
                continue
            used = b.head_h + (3.3 if b.kind == 'fl-t' else 2); k = 0
            while k < len(items) and used + items[k][1] <= st['rem']:
                used += items[k][1]; k += 1
            if k == 0 or (k == 1 and len(items) > 2 and st['rem'] < 0.12 * cont_avail):
                if pages[-1]:
                    newpage(); queue.insert(0, (b, items)); continue
                k = max(k, 1)
            put(sub_block(b, [r for r, _ in items[:k]], start), b, used)
            if k < len(items):
                queue.insert(0, (b, items[k:]))
            newpage()
            continue
        if is_fig(b) and rows is None:
            if deferred or (b.h > st['rem'] and pages[-1]):
                defer_or_break([(ser(b.el), b)], b.h)
                continue
        if b.h > st['rem'] and pages[-1]:
            newpage()
        if b.h > cont_avail:
            print(f'   ! block taller than a page ({b.h:.0f} mm): {b.el.text_content()[:60]!r}')
        put(ser(b.el), b, b.h)
    while deferred:
        if pages[-1] and deferred[0][1] <= st['rem']:
            for frag, b in deferred.pop(0)[0]:
                put(frag, b, b.h)
        else:
            newpage(carry=False)
    if not pages[-1]:
        pages.pop(); titles.pop()
    # a short final page gets a write-in box (before the links box when it sits there), so it is not left mostly blank
    if len(pages) > 1 and st['rem'] > 0.6 * cont_avail:
        hh = st['rem'] - 3
        frag = notes_html(meta, hh, None if meta.get('kind') == 'clin' else 'My questions for my next visit')
        nb = Block(LH.fragment_fromstring(frag)); nb.h = hh
        at = next((k for k, (_, f, blk) in enumerate(pages[-1]) if 'rcm-links' in classes(blk.el)), len(pages[-1]))
        pages[-1].insert(at, ('html', frag, nb))
    # running titles: carry the last h2 forward
    last = meta['doc_title']
    for k in range(len(titles)):
        if titles[k]:
            last = titles[k]
        else:
            titles[k] = last
    return pages, titles


def toc_html(meta, entries):
    lis = ''.join(f'<li><a href="#{a}">{t}</a> <span class="pg">p. {p}</span></li>' for a, t, p in entries)
    return f'<div class="fl-toc"><div class="ct">In this handout (tap a title to jump)</div><ol>{lis}</ol></div>'


def assemble(meta, pages, titles):
    n = len(pages)
    out = [head(meta), f'<body class="k-{meta.get("kind", "patient")}">']
    for i, (pg, title) in enumerate(zip(pages, titles), 1):
        out.append(f'<div class="fl-page" id="p{i}">' + strip(meta))
        out.append(hero(meta) if i == 1 else runhdr(meta, H.escape(title)))
        out.append('<div class="fl-body">')
        for _, frag, _b in pg:
            out.append(f'<div class="mb" style="display:flow-root">{frag}</div>')
        out.append('</div>' + footer(meta, i, n) + '</div>')
    out.append('</body></html>')
    return '\n'.join(out)


def check(path, n):
    rend = HTML(str(path)).render()
    bad = []
    for i, p in enumerate(rend.pages, 1):
        body_bottom = ftr_top = None

        def walk(box):
            nonlocal body_bottom, ftr_top
            el = getattr(box, 'element', None)
            if el is not None and getattr(box, 'element_tag', None) == 'div':
                c = (el.get('class') or '').split()
                if 'fl-body' in c:
                    body_bottom = (box.position_y + box.margin_height()) * MM
                if 'fl-ftr' in c:
                    ftr_top = box.position_y * MM
            for ch in getattr(box, 'children', []) or []:
                walk(ch)
        walk(p._page_box)
        if body_bottom and ftr_top and body_bottom > ftr_top + 0.5:
            bad.append((i, round(body_bottom - ftr_top, 1)))
    return len(rend.pages), bad


def build(name, pdf=False):
    meta, blocks = load(name)
    meta.setdefault('reviewed', 'December 1, 2026')
    # synthetic blocks: contents, links box, references
    secs = [b for b in blocks if b.el.tag == 'h2']
    for k, b in enumerate(secs, 1):
        b.el.set('id', f's{k}')
    extra = []
    links = LH.fragment_fromstring(links_block(meta))
    extra.append(Block(links))
    if meta.get('refs'):
        h = LH.fragment_fromstring('<h3 class="fl-h3">References (APA 7)</h3>')
        ol = LH.fragment_fromstring('<ol class="fl-refs">' + ''.join(f'<li>{r}</li>' for r in meta['refs']) + '</ol>')
        extra += [Block(h), Block(ol)]
    blocks = blocks + extra
    toc_block = None
    if len(secs) >= 3:
        fake = [(f's{k}', H.escape(b.el.text_content().strip()), 0) for k, b in enumerate(secs, 1)]
        toc_block = Block(LH.fragment_fromstring(toc_html(meta, fake)))
        blocks = [toc_block] + blocks
    chrome = {'strip': strip(meta), 'hero': hero(meta), 'hdr': runhdr(meta, 'Xg'), 'ftr': footer(meta, 9, 9)}
    ch = measure(meta, blocks, chrome)
    # Dec 1 2026 gap pass: card grids with very tall rows leave half-empty pages (a row cannot split), so tall rows
    # are restacked one card per row, full width; the content is unchanged.
    tall = PAGE_H * 0.24
    changed = False
    for b in blocks:
        if b.kind == 'fl-cards' and any(h > tall for _, h in b.parts):
            body = (b.el.xpath('./tbody') or [b.el])[0]
            ncol = max(len(tr.xpath('./td')) for tr in body.xpath('./tr'))
            for tr in list(body.xpath('./tr')):
                tds = tr.xpath('./td')
                if len(tds) < 2:
                    continue
                idx = body.index(tr)
                body.remove(tr)
                for k, td in enumerate(tds):
                    if not td.text_content().strip() and not len(td):
                        continue
                    ntr = etree.SubElement(body, 'tr'); body.remove(ntr); body.insert(idx + k, ntr)
                    td.set('colspan', str(ncol)); ntr.append(td)
            changed = True
    if changed:
        ch = measure(meta, blocks, chrome)
    out = DL / (name + '.html')
    # Dec 1 2026 gap pass: keep a small safety margin and correct the measurement where a page overflows (a table
    # split re-flows its columns, so its rows can grow), instead of shrinking every page.
    safety = int(os.environ.get('HANDOUT_SAFETY', 2))
    for attempt in range(10):
        pages, titles = paginate(meta, blocks, ch, safety)
        if toc_block is not None:
            where = {}
            for pi, pg in enumerate(pages, 1):
                for _, frag, b in pg:
                    if b.el.tag == 'h2' and b.el.get('id'):
                        where.setdefault(b.el.get('id'), pi)
            entries = [(f's{k}', H.escape(b.el.text_content().strip()), where.get(f's{k}', '?')) for k, b in enumerate(secs, 1)]
            new = toc_html(meta, entries)
            pages = [[(t, new if b is toc_block else f, b) for (t, f, b) in pg] for pg in pages]
        out.write_text(assemble(meta, pages, titles))
        n_pages, bad = check(out, len(pages))
        if os.environ.get('HANDOUT_DEBUG'):
            for pi, pg in enumerate(pages, 1):
                print(pi, [(blk.kind or blk.el.tag, round(EST.get(e[1], -1), 1)) for e in pg for blk in [e[2]]])
        if n_pages == len(pages) and not bad:
            break
        print(f'   retry {name}: rendered {n_pages} vs {len(pages)} pages, overflow {bad}')
        fixed = False
        for pi, over in bad:
            pg = pages[pi - 1]
            split = [(f, b) for (_, f, b) in pg if b.kind in ('fl-t', 'fl-cards', 'fl-callx', 'fl-ul', 'fl-ol')]
            est = sum(EST.get(f, 0) for f, _ in split)
            if est > 20:
                fac = 1 + (over + 1.5) / est
                for _, b in split:
                    b.parts = [(r, h * fac) for r, h in b.parts]
                    b.head_h *= fac
                fixed = True
        if not fixed:
            safety += 3
    print(f'{name}: {len(pages)} pages')
    if pdf:
        HTML(str(out)).write_pdf(str(out.with_suffix('.pdf')))
    return len(pages)


if __name__ == '__main__':
    args = sys.argv[1:]
    pdf = '--pdf' in args
    for a in [x for x in args if not x.startswith('--')]:
        build(a, pdf)
