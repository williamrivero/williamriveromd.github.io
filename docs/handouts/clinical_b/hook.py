"""Hook for docs/handouts/new/build_new_handouts.py (agent B, Dec 1 2026).

wrap(BUILDERS) returns the builder list with:
  - the new "Know your CKD stage" handout added first (other handouts link to it),
  - for every slug in content.C: figure pages after page 1 (only for art that exists in images/handouts/),
    then the clinical-usefulness pages (numbers, help, teach-back, FAQ, notes, For your clinician),
    and the extra APA references (deduplicated)."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import content as CT  # noqa: E402
import render as RD  # noqa: E402
from refs_b import RB  # noqa: E402
import ckd_stage  # noqa: E402


MOVE = {'wgmr-av-fistula-graft-self-care': r'<div class="nh-box amber"><div class="nh-bh">Say it out loud.*?</div>.*?</div>'}


MM = 25.4 / 96
FILL_SAFETY = 6.0  # mm kept free above the pinned footer


def _measure(m, chunks):
    """Heights (mm) of body chunks laid out inside a .page, plus the running header height."""
    from common import head, runhdr
    from weasyprint import HTML
    from common import DL
    body = ''.join('<div class="mchunk" data-k="%d" style="display:flow-root">%s</div>' % (k, c) for k, c in enumerate(chunks))
    doc = (head(m).replace('</head>', '<style>@page{size:210mm 6000mm;margin:0}.nh .page{height:auto!important;overflow:visible!important}</style></head>')
           + '<div class="page"><div class="mhdr" style="display:flow-root">%s</div>%s</div></body></html>' % (runhdr(m, 'X'), body))
    rend = HTML(string=doc, base_url=str(DL) + '/').render()
    hs = {}

    def walk(bx):
        el = getattr(bx, 'element', None)
        if el is not None and getattr(bx, 'element_tag', None) == 'div':
            c = el.get('class') or ''
            if c == 'mchunk':
                hs[int(el.get('data-k'))] = bx.margin_height() * MM
            elif c == 'mhdr':
                hs['hdr'] = bx.margin_height() * MM
        for ch in getattr(bx, 'children', []) or []:
            walk(ch)
    for pg in rend.pages:
        walk(pg._page_box)
    return [hs.get(k, 0) for k in range(len(chunks))], hs.get('hdr', 20)


def _first(html):
    return html.replace('class="sec divider"', 'class="sec"', 1)


def pack(m, pages, secs, refs):
    """Pack our sections onto full pages (first-fit, order kept where possible): first into the space
    left on the last original page, then onto new pages. The last page also carries the links box and
    references; it keeps at least one section so it is never a bare links page."""
    from common import links_block
    chunks = [pages[-1][1]] + [h for _, h in secs]
    titles = [t for t, _ in pages] + [t for t, _ in secs]
    links = links_block(m, refs, titles)
    hs, hdr = _measure(m, chunks + [links])
    links_h = hs[-1]
    avail = 297 - 13 - hdr - FILL_SAFETY
    items = [(t, h, hh) for (t, h), hh in zip(secs, hs[1:-1])]
    notes = items.pop() if items and items[-1][0] == 'My Notes' else None
    out = list(pages[:-1])
    bins = [[pages[-1][0], pages[-1][1], hs[0], []]]
    def free(it):  # may be moved forward to fill a gap: anything but the clinician pieces
        return it[0] != 'For Your Clinician'
    queue = list(items)
    while queue:  # in order; a page under 2/3 full pulls a later movable section that fits
        it = queue[0]
        cur = bins[-1]
        if cur[2] + it[2] <= avail or not cur[1]:
            queue.pop(0)
            cur[1] += (_first(it[1]) if not cur[1] else it[1])
            cur[2] += it[2]
            cur[3].append(it)
            continue
        if cur[2] < 0.67 * avail:
            k = next((i for i, x in enumerate(queue[1:], 1) if free(x) and cur[2] + x[2] <= avail), None)
            if k is not None:
                x = queue.pop(k)
                cur[1] += x[1]
                cur[2] += x[2]
                cur[3].append(x)
                continue
        bins.append(['', '', 0.0, []])
        bins[-1][0] = it[0]
    # the final page: My Notes + the links box and references (never a bare links page)
    tail = [notes] if notes else []
    tail_h = sum(x[2] for x in tail) + links_h
    last = bins[-1]
    if last[2] + tail_h <= avail:
        last[1] += ''.join(x[1] for x in tail)
        last[2] += tail_h
    else:
        bins.append([tail[0][0] if tail else 'Keep Learning', _first(''.join(x[1] for x in tail)), tail_h, tail])
    for t, body, used, _ in bins:
        out.append((t, body))
    pack.fill = [round(b[2] / avail, 2) for b in bins]
    return out


def _wrap_one(b):
    def built():
        m, pages, refs = b()
        slug = m['slug']
        if slug not in CT.C:
            return m, pages, refs
        from common import Form
        pages = list(pages)
        start = sum(len(re.findall(r'class="sec-num', body or '')) for _, body in pages) + 1
        secs = RD.fig_sections_nh(slug) + RD.nh_pages(slug, Form(slug.replace('wgmr-', '')[:8] + 'B'), start)
        # page 1 can grow by the contents strip once a handout has 3+ pages: move a named box to our first section
        if slug in MOVE:
            t0, b0 = pages[0]
            mm = re.search(MOVE[slug], b0, re.S)
            if mm:
                pages[0] = (t0, b0.replace(mm.group(0), ''))
                k = next(i for i, (t, _) in enumerate(secs) if '<figure' not in _)
                secs[k] = (secs[k][0], mm.group(0) + secs[k][1])
        out = list(refs)
        for k in CT.C[slug].get('refs', []):
            r = RB[k]
            if r not in out:
                out.append(r)
        pages = pack(m, pages, secs, out)
        return m, pages, out
    built.__name__ = getattr(b, '__name__', 'builder') + '_b'
    return built


def wrap(builders):
    return [ckd_stage.build] + [_wrap_one(b) for b in builders]
