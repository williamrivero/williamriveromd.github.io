#!/usr/bin/env python3
"""Full Tagalog Kidney Kitchen pages (Dec 20 2026, William chose "Full Tagalog Kitchen").

Each Tagalog page is the generated ENGLISH page, translated: same tools, same scripts, same numbers.
  static text  -> segment memory (tools/kitchen/tl/ui.json "seg" + tools/kitchen/tl/<slug>.json "seg")
  run-time text (what kidney-kitchen.js writes) -> ui.json "node"/"pat", inlined per page and applied by
                  assets/kidney-kitchen-tl.js (loaded before kidney-kitchen.js)
Pages built: every recipe whose tools/kitchen/tl/<slug>.json has "full": true.
Head: lang="tl", self canonical, en/tl hreflang, og:locale tl_PH; the Recipe + BreadcrumbList JSON-LD are taken
from the Tagalog page seo_kitchen.py wrote (seo_kitchen_tl.py), so run order is:
  ... seo_kitchen.py -> tl_build.py -> lang_switch.py -> patch_theme_modes.py

Clinical rule: a translation must carry exactly the same numbers as the English (checked here; a segment that
fails is left in English and reported). Medical terms, drug and food-table names stay English.
  python3 tools/kitchen/tl_build.py            build + report missing segments
  python3 tools/kitchen/tl_build.py --missing  also write tools/kitchen/tl/missing/<page>.json (to translate)
  python3 tools/kitchen/tl_build.py --check    exit 1 if a full page is stale or has missing/failed segments
"""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tl_segments as S

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
SITE = 'https://renalcarematters.com'
TLV = '20261221c'
E = html.escape
NUM = re.compile(r'\d+(?:[.,]\d+)*')

UI = json.load(open('tools/kitchen/tl/ui.json', encoding='utf-8'))
REC = {}
for f in sorted(glob.glob('tools/kitchen/tl/*.json')):
    if os.path.basename(f) == 'ui.json': continue
    d = json.load(open(f, encoding='utf-8'))
    REC[d['slug']] = d
FULL = sorted(s for s, d in REC.items() if d.get('full') and os.path.exists(f'kidney-kitchen/{s}.html'))


def nums(s):
    return sorted(NUM.findall(re.sub(r'<[^>]+>', ' ', s)))


def tagsig(s):
    return sorted(re.findall(r'<(/?[a-z]+)', s))


def sub_meta(t, prop, val, attr='property'):
    pat = re.compile(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(prop)))
    return pat.sub(lambda m: m.group(1) + E(val) + m.group(2), t, count=1)


PAGES_TL = {os.path.basename(p)[:-5] for p in glob.glob('tools/kitchen/tl/pages/*.json')
            if not os.path.basename(p).startswith('_') and json.load(open(p, encoding='utf-8')).get('full')}  # tl_pages.py output


def tl_href(path):
    """/kidney-kitchen/<x> -> Tagalog URL when that page is built in Tagalog."""
    m = re.match(r'/kidney-kitchen/([a-z0-9-]*)(#.*)?$', path)
    if not m: return None
    name = m.group(1) or 'index'
    if name in FULL or name == 'index' or name in PAGES_TL: return '/tl/kidney-kitchen/' + ('' if name == 'index' else name) + (m.group(2) or '')
    return None


PATS = [(re.compile('^' + a + '$'), b) for a, b in UI.get('pat', [])]
KEEP = [re.compile('^' + a + '$') for a in UI.get('keep', [])]  # stays English on purpose (references, URLs, site menu)


def tr_pat(k, node, depth=0):
    for rx, rep in PATS:
        m = rx.match(k)
        if m:  # \1..\9 take the captured text, itself translated when it is in memory or matches a pattern (egg phrases)
            def grp(q):
                g = m.group(int(q.group(1))) or ''
                v = node.get(g)
                if v is None and g and depth < 6 and g != k: v = tr_pat(g, node, depth + 1)
                return g if v is None else v
            return re.sub(r'\\(\d)', grp, rep)
    return None


def tr_node(k, node):
    if any(rx.match(k) for rx in KEEP): return k
    v = node.get(k)
    if v is None: v = tr_pat(k, node)
    return v


def translate_nodes(run, node, bad, missing):
    """Fallback: translate each text node of a run (word-level memory + patterns). Returns None if any node is missing."""
    parts = re.split(r'(<[^>]+>)', run); ok = True
    for i, p in enumerate(parts):
        if not p or p.startswith('<'): continue
        k = S.norm(html.unescape(p))
        if not S.LETTER.search(k): continue
        v = tr_node(k, node)
        if v is None: missing.add(k); ok = False; continue
        if nums(k) != nums(v): bad.append((k, v)); ok = False; continue
        lead = p[:len(p) - len(p.lstrip())]; tail = p[len(p.rstrip()):]
        parts[i] = lead + E(v, quote=False) + tail
    return ''.join(parts) if ok else None


def translate(t, mem, bad, missing, node=None):
    b = t.find('<body')
    spans = [(a, z, 'seg') for a, z in S.segments(t, b)] + [(a, z, 'attr') for a, z in S.attr_segments(t, b)]
    spans.sort()
    out, last = [], 0
    for a, z, kind in spans:
        if a < last: continue
        en = t[a:z]; k = S.norm(en)
        if k.startswith('<!-- KK-LANG') or 'class="kk-lang"' in k: continue
        v = mem.get(k)
        if v is None and node is not None:
            nm = set()
            v2 = translate_nodes(en if kind == 'seg' else html.unescape(en), node, bad, nm)
            if v2 is None:
                missing.update(nm); continue
            v = v2 if kind == 'seg' else html.unescape(v2)
            if kind == 'attr': v = E(v)
            out.append(t[last:a]); out.append(v); last = z
            continue
        if v is None:
            missing.add(k); continue
        if nums(k) != nums(v) or (kind == 'seg' and tagsig(k) != tagsig(v)):
            bad.append((k, v)); continue
        if kind == 'attr': v = E(v)
        out.append(t[last:a]); out.append(v); last = z
    out.append(t[last:])
    return ''.join(out)


def head(t, slug, title, desc):
    url = f'{SITE}/tl/kidney-kitchen/{slug}'; en_url = f'{SITE}/kidney-kitchen/{slug}'
    t = t.replace('<html lang="en">', '<html lang="tl">', 1)
    t = re.sub(r'<title>[^<]*</title>', f'<title>{E(title)}</title>', t, count=1)
    for p, a in (('description', 'name'), ('og:description', 'property'), ('twitter:description', 'name')): t = sub_meta(t, p, desc, a)
    for p, a in (('og:title', 'property'), ('twitter:title', 'name')): t = sub_meta(t, p, title, a)
    t = sub_meta(t, 'og:url', url); t = sub_meta(t, 'og:locale', 'tl_PH')
    t = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', t, count=1)
    t = re.sub(r'<!-- KK-HREFLANG -->.*?<!-- /KK-HREFLANG -->\n?', '', t, flags=re.S)
    t = t.replace('<link rel="canonical"', f'<!-- KK-HREFLANG --><link rel="alternate" hreflang="en" href="{en_url}"><link rel="alternate" hreflang="tl" href="{url}">'
                  f'<link rel="alternate" hreflang="x-default" href="{en_url}"><!-- /KK-HREFLANG -->\n<link rel="canonical"', 1)
    return t


LD_ANY = re.compile(r'<script type="application/ld\+json"( id="rcm-crumbs-ld")?>.*?</script>', re.S)


def take_ld(t, prev):
    """Swap the English JSON-LD blocks for the Tagalog ones on the page seo_kitchen.py wrote (or our own earlier output)."""
    if not prev: return t
    tl_blocks = {m.group(1) or '': m.group(0) for m in LD_ANY.finditer(prev)}
    return LD_ANY.sub(lambda m: tl_blocks.get(m.group(1) or '', m.group(0)), t)


def dict_for(mem_node, rec):
    node = dict(mem_node)
    for k, v in rec.get('seg', {}).items():  # plain-text recipe segments also show in cook mode, planner and grocery list
        if '<' not in k and '<' not in v: node[k] = v
    for k, v in rec.get('node', {}).items(): node[k] = v
    pats = [[a, re.sub(r'\\(\d)', r'$\1', b)] for a, b in UI.get('pat', [])]  # JS replacement syntax
    return {'node': node, 'pat': pats, 'tl': ['index'] + sorted(PAGES_TL - {'index'}) + FULL, 'sub': [[a, re.sub(r'\\(\d)', r'$\1', b)] for a, b in UI.get('sub', [])]}


def derive(slug, missing):
    """Recipes translated only through "node" (batches after the first 5): fill the fields seo_kitchen_tl.py reads
    (title, summary, kicker, equipment, ingredients, household, side, steps) from the node translations."""
    rec = REC[slug]
    if not rec.get('derive'): return
    r = json.load(open(f'tools/kitchen/recipes/{slug}.json', encoding='utf-8'))
    node = dict_for(UI.get('node', {}), rec)['node']
    def T(k):
        v = tr_node(k, node)
        if v is None: missing.add(k); return k
        return v
    rec['title'] = T(r['title']); rec['summary'] = T(r['summary']); rec['kicker'] = T(r['kicker'])
    rec['equipment'] = T(r['equipment'])
    rec['ingredients'] = [T(i['label']) for i in r['ingredients']]
    rec['household'] = {i['household']: T(i['household']) for i in r['ingredients'] if i.get('household')}
    if r.get('side'): rec['side'] = T(r['side']['label']) + ', kasabay ng ulam'
    rec['steps'] = [{k: T(st[k]) for k in ('t', 'd', 'cue', 'kidney') if st.get(k)} for st in r['steps']]
    rec['complete'] = not missing  # the hub and seo_kitchen_tl.py only list finished recipes
    json.dump(rec, open(f'tools/kitchen/tl/{slug}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def build_recipe(slug, bad, missing):
    rec = REC[slug]
    en = open(f'kidney-kitchen/{slug}.html', encoding='utf-8').read()
    out_p = f'tl/kidney-kitchen/{slug}.html'
    prev = open(out_p, encoding='utf-8').read() if os.path.exists(out_p) else ''
    title = f'{rec["title"]} para sa CKD at dialysis | Kidney Kitchen'
    desc = rec.get('desc') or rec['summary']
    if len(desc) > 158: desc = desc[:155].rsplit(' ', 1)[0] + '…'
    t = head(en, slug, title, desc)
    t = take_ld(t, prev)
    t = re.sub(r'<!-- KK-TL-LINK -->.*?<!-- /KK-TL-LINK -->', '', t, flags=re.S)
    mem = dict(UI['seg']); mem.update(rec.get('seg', {}))
    node = dict_for(UI.get('node', {}), rec)['node']
    t = translate(t, mem, bad, missing, node)
    # links to pages that exist in Tagalog
    t = re.sub(r'href="(/kidney-kitchen/[a-z0-9-]*(?:#[^"]*)?)"', lambda m: f'href="{tl_href(m.group(1)) or m.group(1)}"', t)
    # dictionary + runtime translator, before kidney-kitchen.js
    d = json.dumps(dict_for(UI.get('node', {}), rec), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    t = re.sub(r'<script id="kk-tl-dict" type="application/json">.*?</script>\n<script src="/assets/kidney-kitchen-tl\.js[^"]*" defer></script>\n', '', t, flags=re.S)
    t = re.sub(r'(<script src="/assets/kidney-kitchen\.js[^"]*" defer></script>)',
               lambda m: f'<script id="kk-tl-dict" type="application/json">{d}</script>\n<script src="/assets/kidney-kitchen-tl.js?v={TLV}" defer></script>\n' + m.group(1), t, count=1)
    t = t.replace('<main class="container kk"', '<main class="container kk" lang="tl"', 1) if 'class="container kk" lang="tl"' not in t else t
    return out_p, t, prev


def main():
    check = '--check' in sys.argv
    allbad, stale, report = [], [], {}
    only = next((a.split('=', 1)[1].split(',') for a in sys.argv if a.startswith('--only=')), None)
    for slug in FULL:
        if only and slug not in only: continue
        bad, missing = [], set()
        if not check: derive(slug, missing)
        p, t, prev = build_recipe(slug, bad, missing)
        report[slug] = (len(missing), len(bad))
        allbad += bad
        if '--missing' in sys.argv:
            os.makedirs('tools/kitchen/tl/missing', exist_ok=True)
            json.dump(sorted(missing), open(f'tools/kitchen/tl/missing/{slug}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        if check:  # compare as lang_switch.py would leave it
            import importlib.util
            spec = importlib.util.spec_from_file_location('ls', 'tools/kitchen/lang_switch.py'); ls = importlib.util.module_from_spec(spec); spec.loader.exec_module(ls)
            t = ls.apply(t, ls.switch_tl(os.path.basename(p)[:-5]), True)
        if missing and REC[slug].get('derive'):  # unfinished batch recipe: no page yet
            if os.path.exists(p) and not check: os.remove(p)
            continue
        if t != prev:
            stale.append(p)
            if not check: open(p, 'w', encoding='utf-8').write(t)
    for s, (m, b) in report.items(): print(f'{s}: {m} untranslated, {b} failed number/tag check')
    for k, v in allbad[:20]: print('  FAILED:', k[:90], '=>', v[:90])
    print(f'{"stale" if check else "written"}: {len(stale)} of {len(FULL)} full Tagalog recipe pages')
    if check and (stale or allbad or any(m for m, _ in report.values())): sys.exit(1)


if __name__ == '__main__':
    main()
