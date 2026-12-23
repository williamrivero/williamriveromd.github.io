#!/usr/bin/env python3
"""Tagalog versions of the Kidney Kitchen non-recipe pages (Dec 21 2026, full Tagalog Kitchen, helper thread).

Same method as tl_build.py (recipes): each Tagalog page is the generated ENGLISH page, translated, so every tool
and script still works. Page memory lives in tools/kitchen/tl/pages/<name>.json:
  {"name": ..., "full": true, "title": <TL <title>>, "desc": <TL meta description>, "node": {EN: TL, ...}}
Static text is translated run by run (ui.json "seg" + page "seg"), falling back to text-node memory
(ui.json "node" + page "node" + ui "pat"). The same node memory is inlined as #kk-tl-dict so
assets/kidney-kitchen-tl.js translates what kidney-kitchen.js / -learn.js / -week.js write at run time.
Clinical rule (same as recipes): a translation must carry exactly the same numbers as the English, or the
segment stays English and is reported.

Run order: ... seo_kitchen.py -> tl_build.py -> tl_pages.py -> lang_switch.py -> patch_theme_modes.py
  python3 tools/kitchen/tl_pages.py                 build pages with "full": true
  python3 tools/kitchen/tl_pages.py --missing       also write tools/kitchen/tl/missing/page-<name>.json
  python3 tools/kitchen/tl_pages.py --only=dairy    limit to some pages
  python3 tools/kitchen/tl_pages.py --check         exit 1 if a page is stale or has missing/failed segments
Output: tl/kidney-kitchen/<name>.html
"""
import html, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tl_build as B  # chdirs to repo root
import page_cards

PAGES = ['index', 'learn', 'learn-basics', 'learn-caregivers', 'learn-flavor', 'learn-mealprep', 'learn-preserve', 'learn-prep', 'learn-skills', 'learn-portions', 'learn-techniques', 'dairy',
         'fruits-drinks', 'beverages', 'rice-swaps', 'sample-week', 'before-you-start', 'grocery-list']


def load():
    out = {}
    for f in sorted(glob.glob('tools/kitchen/tl/pages/*.json')):
        d = json.load(open(f, encoding='utf-8'))
        out[d['name']] = d
    return out


def common():
    """Shared page memory: tl/pages/_common.json (strings on several pages) + Tagalog recipe titles from tl/<slug>.json."""
    node = {}
    for slug, rec in B.REC.items():  # recipe memory first (card text on the landing), page memory wins below
        for k, v in rec.get('node', {}).items(): node.setdefault(k, v)
        for k, v in rec.get('seg', {}).items():
            if '<' not in k and '<' not in v: node.setdefault(k, v)
    node.update(P.get('_common', {}).get('node', {}))
    for slug, rec in B.REC.items():
        if rec.get('title') and os.path.exists(f'tools/kitchen/recipes/{slug}.json'):
            en = json.load(open(f'tools/kitchen/recipes/{slug}.json', encoding='utf-8'))['title']
            node[en] = rec['title']  # a translated recipe's own title wins
    return node


_tr_node = B.tr_node
_SENT = re.compile(r"\b(the|and|your|you|of|with|for|this|is|are|to|each|from)\b", re.I)
_REF = re.compile(r'Journal|\(\d{4}[a-z]?\)\.|\(n\.d\.\)|https?://|\(\d{4}, reviewed')


def tr_node(k, node):
    """Pages: an explicit page translation wins over ui.json "keep"; body sentences that only mention a source
    ("Values from USDA FoodData Central ...") are reported as missing instead of kept English. References stay English."""
    if k in node: return node[k]
    if any(rx.match(k) for rx in B.KEEP) and len(_SENT.findall(k)) >= 2 and not _REF.search(k): return None
    return _tr_node(k, node)


B.tr_node = tr_node  # used by B.translate_nodes within this process only (tl_build.py runs separately)
P = load()
COMMON = common()
FULLP = [n for n in PAGES if P.get(n, {}).get('full')]


def tl_href(path):
    m = re.match(r'/kidney-kitchen/([a-z0-9-]*)(#.*)?$', path)
    if m and m.group(1) in FULLP:
        return '/tl/kidney-kitchen/' + m.group(1) + (m.group(2) or '')
    return B.tl_href(path)


def build_page(name, bad, missing):
    pg = P[name]
    en = open(f'kidney-kitchen/{name}.html', encoding='utf-8').read()
    out_p = f'tl/kidney-kitchen/{name}.html'
    prev = open(out_p, encoding='utf-8').read() if os.path.exists(out_p) else ''
    title = pg.get('title') or name
    desc = pg.get('desc') or ''
    if len(desc) > 158: desc = desc[:155].rsplit(' ', 1)[0] + '…'
    t = B.head(en, name, title, desc)
    if name in page_cards.CARDS: t = page_cards.set_tags(t, name, 'tl')
    if name == 'index':  # the landing lives at /tl/kidney-kitchen/, not /tl/kidney-kitchen/index
        t = re.sub(r'(/kidney-kitchen/)index(?=")', r'\1', t)
    # JSON-LD stays English (names/URLs); BreadcrumbList names are translated via node memory below if present
    mem = dict(B.UI['seg']); mem.update(pg.get('seg', {}))
    d = B.dict_for(B.UI.get('node', {}), {'seg': pg.get('seg', {}), 'node': {**COMMON, **pg.get('node', {})}})
    d['pat'] = [[a, re.sub(r'\\(\d)', r'$\1', b)] for a, b in pg.get('pat', [])] + d['pat']  # page run-time patterns first
    node = d['node']
    t = B.translate(t, mem, bad, missing, node)
    # phone table labels (data-label) use the same memory as the column heads
    t = re.sub(r'data-label="([^"]*)"', lambda m: 'data-label="' + html.escape(node.get(html.unescape(m.group(1)), html.unescape(m.group(1)))) + '"', t)
    t = re.sub(r'href="(/kidney-kitchen/[a-z0-9-]*(?:#[^"]*)?)"', lambda m: f'href="{tl_href(m.group(1)) or m.group(1)}"', t)
    dj = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    t = re.sub(r'<script id="kk-tl-dict" type="application/json">.*?</script>\n<script src="/assets/kidney-kitchen-tl\.js[^"]*"( defer)?></script>\n', '', t, flags=re.S)
    # before kidney-kitchen.js, loaded the same way (sample-week loads it without defer)
    t = re.sub(r'(<script src="/assets/kidney-kitchen\.js[^"]*"( defer)?></script>)',
               lambda m: f'<script id="kk-tl-dict" type="application/json">{dj}</script>\n<script src="/assets/kidney-kitchen-tl.js?v={B.TLV}"{m.group(2) or ""}></script>\n' + m.group(1), t, count=1)
    t = re.sub(r'<main class="(container kk[^"]*)"(?! lang="tl")', r'<main class="\1" lang="tl"', t, count=1)
    return out_p, t, prev


def main():
    check = '--check' in sys.argv
    only = next((a.split('=', 1)[1].split(',') for a in sys.argv if a.startswith('--only=')), None)
    allbad, stale, report = [], [], {}
    for name in FULLP:
        if only and name not in only: continue
        bad, missing = [], set()
        p, t, prev = build_page(name, bad, missing)
        report[name] = (len(missing), len(bad)); allbad += bad
        if '--missing' in sys.argv:
            os.makedirs('tools/kitchen/tl/missing', exist_ok=True)
            json.dump(sorted(missing), open(f'tools/kitchen/tl/missing/page-{name}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        if check:
            import importlib.util
            spec = importlib.util.spec_from_file_location('ls', 'tools/kitchen/lang_switch.py'); ls = importlib.util.module_from_spec(spec); spec.loader.exec_module(ls)
            t = ls.apply(t, ls.switch_tl(name), True)
        if t != prev:
            stale.append(p)
            if not check:
                os.makedirs(os.path.dirname(p), exist_ok=True)
                open(p, 'w', encoding='utf-8').write(t)
    for s, (m, b) in report.items(): print(f'{s}: {m} untranslated, {b} failed number/tag check')
    for k, v in allbad[:20]: print('  FAILED:', k[:90], '=>', v[:90])
    print(f'{"stale" if check else "written"}: {len(stale)} of {len(FULLP)} Tagalog Kitchen pages')
    if check and (stale or allbad or any(m for m, _ in report.values())): sys.exit(1)


if __name__ == '__main__':
    main()
