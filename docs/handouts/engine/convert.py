#!/usr/bin/env python3
"""One-time converter: a fixed-page companion (downloads/<name>.html, legacy or shared
style) -> a flow source for the engine (docs/handouts/src/<name>.html).

The output is a starting point that is then edited by hand. It keeps every piece of
text, drops all inline styles and bespoke classes, and maps structures onto the shared
flow components: sections -> h2.fl-h, small headings -> h3.fl-h3, paragraphs -> p.fl-p,
boxes/tiles -> div.fl-call (tone from the old class names), data tables -> table.fl-t,
layout grids of boxes -> table.fl-cards, lists -> ul.fl-ul / ol.fl-ol, images -> figure.fl-fig.
"""
import sys, re, json, copy, html as H
from pathlib import Path
from lxml import html as LH, etree

ROOT = Path(__file__).resolve().parents[3]
DL = ROOT / 'downloads'
SRC = ROOT / 'docs/handouts/src'
INLINE = {'b', 'strong', 'em', 'i', 'br', 'a', 'sup', 'sub', 'span', 'small', 'u', 'mark', 'code', 'input'}
KEEP_INLINE = {'b', 'strong', 'em', 'i', 'br', 'a', 'sup', 'sub'}
BOXWORDS = re.compile(r'(box|alert|tile|card|zone|danger|warn|tip|note-box|myth|cond|sit|symp|cook|lbl|key|^pd|dial|inf|diet|job|step|type|chk-|panel|callout|ls-tile|tg-card|plate-box|pe-box|seq-box|qr-box|compare|wt-block|rec-item|icon-tile|gobag-tile|boost-tile|ms-lane)', re.I)
SKIP = re.compile(r'^(top-strip|hero|hero-.*|kn-band|stat-band.*|dr-badge|doc-ftr|page-hdr.*|rcm-links|rcm-toc-strip|rcm-page-title|rcm-page-sub|rcm-refs|divider|sec-num|kn-divider|hero-right|hero-left)$')


def tone(cls):
    c = ' '.join(cls).lower()
    if re.search(r'red|danger|avoid|bad|high|crit|vhigh|stop|warn-red|risk-hi|r-avoid|hm-cat-bad|ck-danger', c): return 'bad'
    if re.search(r'amber|yellow|limit|caution|mod|warn|orange|cau|ck-cau|ck-lim|r-limit|med\b', c): return 'mid'
    if re.search(r'green|good|safe|ok\b|low|tag-ok|r-good|ck-ok|hm-cat-good', c): return 'good'
    if re.search(r'teal|blue|navy|info|purple|tip|key', c): return 'info'
    return ''


def heat(c):
    c = ' '.join(c)
    if re.search(r'\b(fv-high|fv-red|ck-danger)\b', c): return 'hi'
    if re.search(r'\b(fv-mod|fv-amber|ck-cau|ck-lim)\b', c): return 'mid'
    if re.search(r'\b(fv-low|fv-green|ck-ok)\b', c): return 'lo'
    if re.search(r'\b(fv|ck-neu)\b', c): return 'neu'
    return ''


def cls(el):
    return (el.get('class') or '').split()


def inline_html(el):
    """Serialize the children of el as clean inline HTML."""
    out = [H.escape(el.text or '')]
    for c in el:
        if not isinstance(c.tag, str):
            out.append(H.escape(c.tail or '')); continue
        if c.tag in ('br',):
            out.append('<br>')
        elif c.tag in KEEP_INLINE:
            inner = inline_html(c)
            if c.tag == 'a' and c.get('href'):
                out.append(f'<a href="{H.escape(c.get("href"))}">{inner}</a>')
            elif inner.strip():
                t = 'b' if c.tag == 'strong' else c.tag
                out.append(f'<{t}>{inner}</{t}>')
        elif c.tag == 'input':
            out.append(etree.tostring(c, encoding='unicode', method='html', with_tail=False))
        elif c.tag == 'span' and re.search(r'\bhc-[hml]\b', c.get('class') or ''):
            lv = re.search(r'\bhc-([hml])\b', c.get('class')).group(1)
            out.append(f'<span class="hc hc-{lv}">{inline_html(c)}</span>')
        elif c.tag in ('img',):
            pass
        else:
            inner = inline_html(c)
            if inner.strip():
                out.append(inner + (' ' if c.tag in ('div', 'p', 'td', 'li') else ''))
        out.append(H.escape(c.tail or ''))
    s = ''.join(out)
    return re.sub(r'\s+', ' ', s).strip()


def text(el):
    return re.sub(r'\s+', ' ', el.text_content()).strip()


def is_layout_table(t):
    cells = t.xpath('./tr/td|./tbody/tr/td')
    if not cells or t.xpath('./tr/th|./thead/tr/th|./tbody/tr/th'):
        return False
    blocky = sum(1 for c in cells if c.xpath('./div|./table|./ul|./p|./h3|./h4'))
    return blocky >= 1


class Conv:
    def __init__(self):
        self.out = []
        self.secn = 0

    def emit(self, s):
        if s.strip():
            self.out.append(s)

    def callout(self, el):
        title = None
        kids = [c for c in el if isinstance(c.tag, str)]
        if kids:
            k0 = kids[0]
            kc = ' '.join(cls(k0))
            if k0.tag in ('h3', 'h4', 'h5', 'strong', 'b') or re.search(r'head|title|label|hd\b|name', kc):
                title = inline_html(k0); kids = kids[1:]
        body = []
        if title and kids is not None and len(el) and (el[0].tail or '').strip() and el[0] is not None:
            pass
        lead = H.escape((el.text or '').strip())
        if lead:
            body.append(f'<p>{lead}</p>')
        for k in kids:
            if k.tag in ('ul', 'ol'):
                body.append(f'<{k.tag}>' + ''.join(f'<li>{inline_html(li)}</li>' for li in k.xpath('./li')) + f'</{k.tag}>')
            elif k.tag == 'table':
                rows = k.xpath('.//tr')
                for r in rows:
                    t = ' · '.join(inline_html(td) for td in r.xpath('./td|./th') if text(td))
                    if t: body.append(f'<p>{t}</p>')
            else:
                t = inline_html(k)
                if t: body.append(f'<p>{t}</p>')
            if k.tail and k.tail.strip():
                body.append(f'<p>{H.escape(k.tail.strip())}</p>')
        k0 = next((c for c in el if isinstance(c.tag, str)), None)
        if title and k0 is not None and (k0.tail or '').strip():
            rest = H.escape(k0.tail.strip())
            sib = []
            for c in el[el.index(k0) + 1:]:
                if isinstance(c.tag, str) and c.tag in INLINE:
                    sib.append(etree.tostring(c, encoding='unicode', method='html'))
                elif isinstance(c.tag, str):
                    break
            if not body or not body[0].startswith('<p>' + rest[:20]):
                body.insert(0, f'<p>{rest}{"".join(sib)}</p>')
        tn = tone(cls(el))
        ct = f'<div class="ct">{title}</div>' if title else ''
        return f'<div class="fl-call {tn}">{ct}{"".join(body)}</div>'

    def table(self, t):
        if is_layout_table(t):
            cells_all = t.xpath('./tr/td|./tbody/tr/td')
            def one_box(td):
                ks = [c for c in td if isinstance(c.tag, str)]
                return len(ks) == 1 and ks[0].tag == 'div' and BOXWORDS.search(' '.join(cls(ks[0]))) and not ks[0].xpath('.//table')
            nonempty = [td for td in cells_all if text(td)]
            if not all(one_box(td) for td in nonempty):
                for td in cells_all:
                    if td.text and td.text.strip():
                        self.emit(f'<p class="fl-p">{H.escape(td.text.strip())}</p>')
                    for c in td:
                        self.walk(c)
                        if isinstance(c.tag, str) and c.tail and c.tail.strip():
                            self.emit(f'<p class="fl-p">{H.escape(c.tail.strip())}</p>')
                return
            cells = []
            for td in t.xpath('./tr/td|./tbody/tr/td'):
                inner = [c for c in td if isinstance(c.tag, str)]
                for c in inner:
                    if c.tag == 'div' and BOXWORDS.search(' '.join(cls(c))):
                        cells.append(self.callout(c))
                    elif c.tag == 'img':
                        continue
                    else:
                        sub = Conv(); sub.walk(c)
                        if sub.out:
                            cells.append('<div class="fl-call">' + ''.join(
                                re.sub(r'class="fl-[a-z0-9]+[^"]*"', '', x) for x in sub.out) + '</div>')
                if not inner and text(td):
                    cells.append(f'<div class="fl-call"><p>{inline_html(td)}</p></div>')
            if not cells:
                return
            rows = ['<tr>' + ''.join(f'<td>{c}</td>' for c in cells[i:i + 2]) + ('<td></td>' if len(cells[i:i + 2]) == 1 else '') + '</tr>'
                    for i in range(0, len(cells), 2)]
            self.emit('<table class="fl-cards"><tbody>' + ''.join(rows) + '</tbody></table>')
            return
        head = t.xpath('./thead/tr')
        body_rows = (t.xpath('./tbody/tr') or [r for r in t.xpath('./tr') if not r.xpath('./th')]) + t.xpath('./tfoot/tr')
        if not head:
            hr0 = [r for r in body_rows if any(re.search(r'hdr|head', ' '.join(cls(x))) for x in [r] + r.xpath('./td'))]
            if hr0 and hr0[0] is body_rows[0]:
                head = hr0[:1]; body_rows = body_rows[1:]
        if not head:
            hr = [r for r in t.xpath('./tr') if r.xpath('./th') and not r.xpath('./td')]
            head = hr[:1]
        h = ''
        ncol = 0
        pre_rows = []
        if len(head) > 1:
            pre_rows = head[:-1]; head = head[-1:]
        if head:
            ths = head[0].xpath('./th|./td')
            ncol = len(ths)
            h = '<thead><tr>' + ''.join(f'<th>{inline_html(th)}</th>' for th in ths) + '</tr></thead>'
        heat_tbl = [bool(re.search(r'hm-t|heat', ' '.join(cls(t)))) or bool(t.xpath('.//span[contains(@class,"hc-")]'))]
        rows = [f'<tr class="t-group"><td colspan="{max(ncol,1)}">{inline_html(r)}</td></tr>' for r in pre_rows if text(r)]
        for r in body_rows:
            tds = r.xpath('./td|./th')
            if not tds:
                continue
            rc = cls(r) + [c for td in tds[:1] for c in cls(td)]
            if len(tds) == 1 and (ncol > 1 or td_span(tds[0]) > 1):
                gt = tone(cls(r))
                rows.append(f'<tr class="t-group{(" g-" + gt) if gt in ("bad","mid","good") else ""}"><td colspan="{max(ncol, 1)}">{inline_html(tds[0])}</td></tr>')
                continue
            tn = tone(cls(r)) or tone([c for td in tds for c in cls(td) if re.search(r'^(r|hm|fv|ck|risk)-', c)])
            cells = []
            for td in tds:
                span = td_span(td)
                hv = heat(cls(td))
                if hv: heat_tbl[0] = True
                attrs = (f' colspan="{span}"' if span > 1 else '') + (f' class="h-{hv}"' if hv else '')
                cells.append(f'<td{attrs}>{inline_html(td)}</td>')
            rows.append(f'<tr{f" class={chr(34)}t-{tn}{chr(34)}" if tn in ("bad", "mid", "good") else ""}>' + ''.join(cells) + '</tr>')
        if rows:
            self.emit(f'<table class="fl-t{" heat" if heat_tbl[0] else ""}">{h}<tbody>' + ''.join(rows) + '</tbody></table>')

    def walk(self, el):
        if not isinstance(el.tag, str):
            return
        c = cls(el)
        cs = ' '.join(c)
        if 'page-hdr' in c:
            t = el.xpath('.//*[contains(@class,"page-hdr-title")]')
            if t and text(t[0]):
                self.emit(f'<h2 class="fl-h">{inline_html(t[0])}</h2>')
            return
        if (any(SKIP.match(x) for x in c) and 'sec' not in c) or el.tag in ('style', 'script', 'head'):
            return
        if 'sec' in c or 'sec-head' in c:
            title = el.xpath('.//*[contains(concat(" ",normalize-space(@class)," ")," sec-title ")]')
            if title:
                self.secn += 1
                self.emit(f'<h2 class="fl-h">{inline_html(title[0])}</h2>')
            for k in el:
                if isinstance(k.tag, str) and not ('sec-title' in cls(k) or 'sec-num' in cls(k)):
                    if 'sec-head' in cls(k):
                        continue
                    self.walk(k)
                if k.tail and k.tail.strip():
                    self.emit(f'<p class="fl-p">{H.escape(k.tail.strip())}</p>')
            return
        if el.tag in ('h1', 'h2'):
            self.emit(f'<h2 class="fl-h">{inline_html(el)}</h2>'); return
        if el.tag in ('h3', 'h4', 'h5'):
            self.emit(f'<h3 class="fl-h3">{inline_html(el)}</h3>'); return
        if el.tag == 'p':
            t = inline_html(el)
            if t:
                small = re.search(r'note|src|small|cap|fine', cs)
                self.emit(f'<p class="{"fl-note" if small else "fl-p"}">{t}</p>')
            return
        if el.tag in ('ul', 'ol'):
            lis = [inline_html(li) for li in el.xpath('./li')]
            k = 'fl-ul' if el.tag == 'ul' else 'fl-ol'
            if lis:
                two = ' cols-2' if len(lis) >= 6 and max(len(re.sub('<[^>]+>', '', x)) for x in lis) < 70 else ''
                self.emit(f'<{el.tag} class="{k}{two}">' + ''.join(f'<li>{x}</li>' for x in lis) + f'</{el.tag}>')
            return
        if el.tag == 'table':
            self.table(el); return
        if el.tag == 'img':
            src = el.get('src', '')
            self.emit(f'<figure class="fl-fig"><img src="{H.escape(src)}" alt="{H.escape(el.get("alt", ""))}"><figcaption></figcaption></figure>')
            return
        if el.tag == 'div' and el.xpath('./img') and len([k for k in el if isinstance(k.tag, str)]) <= 3:
            for k in el:
                self.walk(k)
            return
        if el.tag in ('div', 'section') and BOXWORDS.search(cs) and not el.xpath('.//table[.//th]') and len(text(el)) < 1500:
            self.emit(self.callout(el)); return
        # caption-like divs right after an image
        if el.tag == 'div' and re.match(r'\s*Fig\.', text(el)) and self.out and self.out[-1].startswith('<figure'):
            self.out[-1] = self.out[-1].replace('<figcaption></figcaption>', f'<figcaption>{inline_html(el)}</figcaption>')
            return
        kids = [k for k in el if isinstance(k.tag, str)]
        if not kids or all(k.tag in INLINE for k in kids):
            t0 = text(el)
            if t0 and len(t0) < 95 and (re.search(r'title|head|hdr|label|cap-h|sub-h', cs) or ('font-weight:700' in (el.get('style') or '') or 'font-weight:800' in (el.get('style') or ''))) and not re.search(r'Fig\.', t0):
                self.emit(f'<h3 class="fl-h3">{inline_html(el)}</h3>'); return
        if not kids:
            t = inline_html(el)
            if t:
                small = re.search(r'note|src|small|cap|fine|dis|ftr|foot', cs) or (el.get('style') or '').find('font-size:6') >= 0
                self.emit(f'<p class="{"fl-note" if small else "fl-p"}">{t}</p>')
            return
        if all(k.tag in INLINE for k in kids):
            t = inline_html(el)
            if t:
                small = re.search(r'note|src|small|cap|fine|dis|legend', cs)
                self.emit(f'<p class="{"fl-note" if small else "fl-p"}">{t}</p>')
            return
        if el.text and el.text.strip():
            self.emit(f'<p class="fl-p">{H.escape(el.text.strip())}</p>')
        for k in kids:
            self.walk(k)
            if k.tail and k.tail.strip():
                self.emit(f'<p class="fl-p">{H.escape(k.tail.strip())}</p>')


def td_span(td):
    try:
        return int(td.get('colspan', '1'))
    except ValueError:
        return 1


def meta_from(doc, name):
    g = lambda xp: (doc.xpath(xp) or [None])[0]
    ht = g('//*[contains(@class,"hero-title")]')
    hs = g('//*[contains(@class,"hero-sub")]')
    tg = g('//*[contains(@class,"hero-tag")]')
    em = g('//*[contains(@class,"dr-circle")]')
    stats = []
    for td in doc.xpath('(//*[contains(@class,"stat-band") or contains(@class,"kn-band")])[1]//td'):
        num = td.xpath('.//*[contains(@class,"stat-num") or contains(@class,"kn-num")]')
        lab = td.xpath('.//*[contains(@class,"stat-label") or contains(@class,"kn-label")]')
        if num:
            stats.append([inline_html(num[0]), inline_html(lab[0]) if lab else ''])
    title = text(g('//title')) if g('//title') is not None else name
    return {
        'title': title, 'doc_title': re.sub(r'\s*·\s*renalcarematters\.com.*$', '', title),
        'kind': 'patient', 'tag': inline_html(tg) if tg is not None else '',
        'hero_title': inline_html(ht) if ht is not None else title,
        'hero_sub': inline_html(hs) if hs is not None else '',
        'emoji': text(em) if em is not None else '🩺', 'stats': stats[:4],
    }


def convert(name, extra=None):
    doc = LH.fromstring((DL / (name + '.html')).read_text())
    meta = meta_from(doc, name)
    if extra:
        meta.update(extra)
    pages = doc.xpath('//div[contains(concat(" ",normalize-space(@class)," ")," page ") or contains(@class,"fl-page")]')
    conv = Conv()
    for p in pages:
        for k in p:
            conv.walk(k)
        conv.emit('<!--page-->')
    blocks = [b for b in conv.out if b != '<!--page-->']
    body = '\n'.join(blocks)
    k = [0]
    def chk(m):
        k[0] += 1
        return f'<input class="rcm-chk" type="checkbox" name="cx{k[0]}" style="width:9px;height:9px;display:inline-block;vertical-align:middle;">'
    body = re.sub(r'☐', chk, body)
    out = ('<!DOCTYPE html>\n<html lang="en-US"><head><meta charset="utf-8"><title>source</title></head><body>\n'
           '<script type="application/json" id="meta">\n' + json.dumps(meta, ensure_ascii=False, indent=1) +
           '\n</script>\n<main>\n' + body + '\n</main>\n</body></html>\n')
    SRC.mkdir(parents=True, exist_ok=True)
    (SRC / (name + '.html')).write_text(out)
    print(name, len(blocks), 'blocks')


if __name__ == '__main__':
    for a in sys.argv[1:]:
        convert(a)
