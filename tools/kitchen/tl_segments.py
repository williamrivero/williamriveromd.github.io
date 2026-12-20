"""Segment Kidney Kitchen HTML into translatable runs (Dec 20 2026, full Tagalog Kitchen).

A run = maximal stretch of text + inline tags between block boundaries, outside <script>/<style>/<svg>/<template>
and outside elements marked translate="no". Attributes alt/title/aria-label/placeholder/content(meta description) are
separate segments. Keys are whitespace-normalized runs; replacement keeps everything else byte-exact.
"""
import re

INLINE = {'a', 'b', 'strong', 'em', 'i', 'small', 'span', 'sup', 'sub', 'abbr', 'mark', 'code', 'br', 'time', 'u', 's', 'kbd', 'q', 'cite', 'wbr', 'data'}
SKIP = {'script', 'style', 'svg', 'template', 'noscript', 'textarea', 'math'}
TOK = re.compile(r'<!--.*?-->|<![^>]*>|<(/?)([a-zA-Z][a-zA-Z0-9-]*)([^>]*)>|[^<]+', re.S)
ATTRS = re.compile(r'\b(alt|title|aria-label|placeholder|data-tl)="([^"]*)"')
LETTER = re.compile(r'[A-Za-z]{2,}')
WS = re.compile(r'\s+')


def norm(s):
    return WS.sub(' ', s).strip()


def runs(html, start=0, end=None):
    """Yield (a, b) spans of translatable runs within html[start:end]."""
    end = len(html) if end is None else end
    skip = 0; skipname = []; notr = []  # notr: stack depth markers for translate="no"
    depth = 0
    cur = None
    for m in TOK.finditer(html, start, end):
        close, name, attrs = m.group(1), (m.group(2) or '').lower(), m.group(3) or ''
        if name:
            if skip:
                if name == skipname[-1]:
                    if close: skip -= 1; skipname.pop()
                    elif not attrs.rstrip().endswith('/'): skip += 1; skipname.append(name)
                continue
            if name in SKIP and not close:
                if cur: yield cur; cur = None
                skip = 1; skipname = [name]; continue
            if 'translate="no"' in attrs and not close and name not in ('br', 'img', 'input', 'wbr'):
                if cur: yield cur; cur = None
                skip = 1; skipname = [name]; continue
            if name in INLINE:
                if cur: cur = (cur[0], m.end())
                else: cur = (m.start(), m.end())
                continue
            if cur: yield cur; cur = None
            continue
        if m.group(0).startswith('<'):
            if cur and not skip: yield cur; cur = None
            continue
        if skip: continue
        if cur: cur = (cur[0], m.end())
        else: cur = (m.start(), m.end())
    if cur: yield cur


def trim(html, a, b):
    """Shrink a run to start at its first text/opening-inline and drop leading/trailing whitespace and dangling close tags."""
    s = html[a:b]
    # strip leading closing inline tags and trailing opening inline tags
    while True:
        m = re.match(r'\s*</[a-z]+>', s)
        if m: a += m.end(); s = s[m.end():]; continue
        m = re.search(r'<[a-z][^>]*>\s*$', s)
        if m and not s[m.start():].startswith('<br'): b -= len(s) - m.start(); s = s[:m.start()]; continue
        break
    l = len(s) - len(s.lstrip()); r = len(s) - len(s.rstrip())
    return a + l, b - r


def segments(html, start=0, end=None):
    out = []
    for a, b in runs(html, start, end):
        a, b = trim(html, a, b)
        if b <= a: continue
        s = html[a:b]
        text = re.sub(r'<[^>]+>', '', s)
        if not LETTER.search(text): continue
        # balanced tags only
        opens = re.findall(r'<([a-z]+)[^>]*?(?<!/)>', s); closes = re.findall(r'</([a-z]+)>', s)
        opens = [o for o in opens if o not in ('br', 'wbr', 'img')]
        if sorted(opens) != sorted(closes): continue
        out.append((a, b))
    return out


def attr_segments(html, start=0, end=None):
    end = len(html) if end is None else end
    out = []
    for m in re.finditer(r'<(?!script|style)[a-zA-Z][^>]*>', html[start:end]):
        for am in ATTRS.finditer(m.group(0)):
            if LETTER.search(am.group(2)):
                a = start + m.start() + am.start(2); out.append((a, a + len(am.group(2))))
    return out
