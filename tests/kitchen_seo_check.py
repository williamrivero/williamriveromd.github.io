#!/usr/bin/env python3
"""Kidney Kitchen search-visibility checks (Phase 26). Exits 1 on any failure.

  python3 tests/kitchen_seo_check.py            # static checks (no browser)
  python3 tests/kitchen_seo_check.py --browser  # + label parity in Chrome (needs a server on :8765 at the repo root)

Static: every recipe has a page linked from the hub with a plain <a href>; unique titles and descriptions; self-canonical
extensionless URLs; exactly one Recipe entity per recipe page with the required fields, none on the hub; JSON-LD nutrition
equals tools/kitchen/reference.json and the visible "Nutrition per plate" list; reciprocal en/tl hreflang; Tagalog pages are
lang="tl", load no kitchen scripts and have every step; internal links from Kitchen pages and KK-LINK blocks resolve;
grocery list is noindex.
Browser: window.RCMKitchen.compute(recipe, 'family', no rice) on each English page equals reference.json.
"""
import glob, html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
SITE = 'https://renalcarematters.com'
fails = []
def fail(m): fails.append(m)

REF = json.load(open('tools/kitchen/reference.json'))['recipes']
recipes = {json.load(open(f))['slug']: json.load(open(f)) for f in glob.glob('tools/kitchen/recipes/*.json')}
TL = {}
for f in glob.glob('tools/kitchen/tl/*.json'):
    t = json.load(open(f))
    if t.get('complete') is True: TL[t['slug']] = t

def lds(t): return [json.loads(x) for x in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', t, re.S)]
def meta(t, k, attr='property'):
    m = re.search(r'<meta %s="%s" content="([^"]*)"' % (attr, re.escape(k)), t); return html.unescape(m.group(1)) if m else None
def canon(t):
    m = re.search(r'<link rel="canonical" href="([^"]*)"', t); return m.group(1) if m else None
def hreflangs(t): return dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', t))

pages = {}
for p in sorted(glob.glob('kidney-kitchen/*.html') + [f'tl/kidney-kitchen/{x}.html' for x in list(TL) + (['index'] if TL else [])]):
    if os.path.basename(p).startswith('learn'):
        continue  # "Learn to cook" lessons: not recipes, checked separately below
    pages[p] = open(p).read()
for p in sorted(glob.glob('kidney-kitchen/learn*.html')):
    t = open(p).read()
    if any(d.get('@type') == 'Recipe' for d in lds(t)): fail(f'{p} (lesson) carries a Recipe entity')
    d = meta(t, 'description', 'name') or ''
    if len(d) > 160: print(f'note: {p} description is {len(d)} chars (lessons page; search engines may cut it)')

def url_of(p):
    u = SITE + '/' + p
    return u[:-len('index.html')] if u.endswith('index.html') else u[:-5]

# 1. coverage: every recipe page exists and is linked from the hub
hub = pages['kidney-kitchen/index.html']
linked = set(re.findall(r'<a class="kk-card" href="/kidney-kitchen/([a-z0-9-]+)"', hub))
for s in recipes:
    if f'kidney-kitchen/{s}.html' not in pages: fail(f'missing page for {s}')
    if s not in linked: fail(f'hub does not link {s}')
orph = [p for p in pages if p.startswith('kidney-kitchen/') and p.count('/') == 1 and p[15:-5] not in recipes and p[15:-5] not in ('index', 'grocery-list')]
if orph: fail(f'pages with no recipe JSON: {orph}')
tlhub = pages.get('tl/kidney-kitchen/index.html', '')
for s in TL:
    if f'href="/tl/kidney-kitchen/{s}"' not in tlhub: fail(f'Tagalog hub does not link {s}')

# 2. titles, descriptions, canonicals, robots
seen_t, seen_d = {}, {}
for p, t in pages.items():
    noindex = re.search(r'<meta name="robots" content="[^"]*noindex', t)
    if p.endswith('grocery-list.html'):
        if not noindex: fail('grocery list should be noindex')
        continue
    if noindex: fail(f'{p} is noindex')
    title = re.search(r'<title>([^<]*)</title>', t).group(1); desc = meta(t, 'description', 'name')
    if title in seen_t: fail(f'duplicate title {title!r}: {p} and {seen_t[title]}')
    if desc in seen_d: fail(f'duplicate description: {p} and {seen_d[desc]}')
    seen_t[title] = p; seen_d[desc] = p
    if not desc or len(desc) > 160: fail(f'{p} description missing or > 160 chars')
    c = canon(t)
    if c != url_of(p): fail(f'{p} canonical {c} != {url_of(p)}')
    if meta(t, 'og:url') != url_of(p): fail(f'{p} og:url mismatch')
    if not meta(t, 'og:image'): fail(f'{p} no og:image')
    elif meta(t, 'og:image').startswith(SITE + '/') and not os.path.exists(meta(t, 'og:image')[len(SITE) + 1:]): fail(f'{p} og:image file missing')

# 3. structured data
REQ = ('name', 'image', 'description', 'recipeIngredient', 'recipeInstructions', 'recipeYield', 'totalTime', 'nutrition', 'author')
for p, t in pages.items():
    if p.endswith('grocery-list.html'): continue
    ds = lds(t); recs = [d for d in ds if d.get('@type') == 'Recipe']
    slug = os.path.basename(p)[:-5]
    if slug == 'index':
        if recs: fail(f'{p} carries Recipe entities')
        cp = [d for d in ds if d.get('@type') == 'CollectionPage']
        if len(cp) != 1: fail(f'{p} should have one CollectionPage'); continue
        items = cp[0].get('mainEntity', {}).get('itemListElement', [])
        want = len(recipes) if p.startswith('kidney-kitchen') else len(TL)
        if len(items) != want: fail(f'{p} ItemList has {len(items)} items, want {want}')
        for it in items:
            u = it['url'][len(SITE) + 1:] + '.html'
            if not os.path.exists(u): fail(f'{p} ItemList url {it["url"]} has no file')
        continue
    if len(recs) != 1: fail(f'{p} has {len(recs)} Recipe entities'); continue
    rd = recs[0]
    for k in REQ:
        if not rd.get(k): fail(f'{p} Recipe missing {k}')
    if rd.get('@id') != url_of(p) + '#recipe': fail(f'{p} Recipe @id')
    for st in rd.get('recipeInstructions', []):
        if f'id="{st["url"].split("#")[1]}"' not in t: fail(f'{p} step anchor {st["url"]} missing')
    rec = REF[slug]['per_plate']
    n = rd['nutrition']
    for k, key in (('kcal', 'calories'), ('sodium', 'sodiumContent'), ('protein', 'proteinContent')):
        if rec[k] is None: continue
        v = float(n[key].split()[0])
        if abs(v - rec[k]) > 0.51: fail(f'{p} LD {key} {v} != reference {rec[k]}')
    vis = re.search(r'<ul class="kk-ing kk-refn">(.*?)</ul>', t, re.S)
    if not vis: fail(f'{p} no visible nutrition list'); continue
    vals = re.findall(r'<span class="q">([^<]*)</span>', vis.group(1))
    for k, ix in (('kcal', 0), ('sodium', 4), ('potassium', 5), ('phosphorus', 6)):
        if rec[k] is None: continue
        v = float(vals[ix].split()[0].replace(',', ''))
        if abs(v - rec[k]) > 0.51: fail(f'{p} visible {k} {v} != reference {rec[k]}')
    crumbs = [d for d in ds if d.get('@type') == 'BreadcrumbList']
    if len(crumbs) != 1: fail(f'{p} BreadcrumbList count {len(crumbs)}')
    elif crumbs[0]['itemListElement'][-1]['item'] != url_of(p): fail(f'{p} breadcrumb last item')
    if 'aria-current="page"' not in t: fail(f'{p} visible breadcrumb has no current item')

# 4. hreflang reciprocity + Tagalog page rules
for s, tl in TL.items():
    en, tp = f'kidney-kitchen/{s}.html', f'tl/kidney-kitchen/{s}.html'
    if tp not in pages: fail(f'missing Tagalog page {tp}'); continue
    he, ht = hreflangs(pages[en]), hreflangs(pages[tp])
    if he.get('tl') != url_of(tp) or ht.get('en') != url_of(en) or he.get('en') != url_of(en) or ht.get('tl') != url_of(tp): fail(f'{s} hreflang not reciprocal')
    if he.get('x-default') != url_of(en) or ht.get('x-default') != url_of(en): fail(f'{s} x-default')
    t = pages[tp]
    if '<html lang="tl">' not in t: fail(f'{tp} lang')
    if re.search(r'kidney-kitchen(?:-data)?\.js', t): fail(f'{tp} loads kitchen scripts')
    if len(re.findall(r'<li id="step-\d+"[ >]', t)) != len(recipes[s]['steps']): fail(f'{tp} step count')
    if t.count('<li><span class="q">') < len(recipes[s]['ingredients']): fail(f'{tp} ingredient count')
he, ht = hreflangs(hub), hreflangs(tlhub) if tlhub else {}
if TL and (he.get('tl') != SITE + '/tl/kidney-kitchen/' or ht.get('en') != SITE + '/kidney-kitchen/'): fail('hub hreflang not reciprocal')

# 5. internal links resolve
def resolves(href):
    h = href.split('#')[0].split('?')[0]
    if not h or not h.startswith('/'): return True
    if h.endswith('/'): return os.path.exists(h[1:] + 'index.html')
    return os.path.exists(h[1:]) or os.path.exists(h[1:] + '.html')
link_src = dict(pages)
for g in ('guides/ckd-friendly-recipes.html', 'guides/ckd-friendly-recipes-regional.html'):
    t = open(g).read(); link_src[g] = ''.join(re.findall(r'<!-- KK-LINK -->.*?<!-- /KK-LINK -->', t, re.S))
    if t.count('<!-- KK-LINK -->') < 5: fail(f'{g} has too few Kitchen links')
for p, t in link_src.items():
    for href in set(re.findall(r'href="(/[^"]*)"', t)):
        if href.startswith(('/assets/', '/images/', '/brand/', '/cdn-cgi/')): continue
        if not resolves(href): fail(f'{p}: broken link {href}')

# 6. browser parity
if '--browser' in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = b.new_page()
        pg.goto('http://localhost:8765/kidney-kitchen/tinolang-manok-sayote.html'); pg.wait_for_function('window.RCMKitchen && window.RCMKitchenData')
        res = pg.evaluate("""() => { const out = {}; const D = window.RCMKitchenData;
            const list = D.recipes || D.RECIPES || D;
            for (const r of (Array.isArray(list) ? list : Object.values(list))) { if (!r || !r.slug || !r.ingredients) continue;
              const c = window.RCMKitchen.compute(r, 'family', false); out[r.slug] = c.t; } return out; }""")
        b.close()
    if not res: fail('browser: no recipes found in RCMKitchenData')
    for s, t in res.items():
        rec = REF[s]['per_plate']
        for k in ('kcal', 'protein', 'sodium', 'potassium', 'phosphorus'):
            if rec[k] is not None and abs(t[k] - rec[k]) > 0.6: fail(f'browser parity {s} {k}: label {t[k]:.1f} vs reference {rec[k]}')
    print(f'browser parity: {len(res)} recipes compared')

print(f'{len(pages)} pages, {len(recipes)} recipes, {len(TL)} Tagalog')
if fails:
    print(f'FAIL ({len(fails)})'); [print(' -', f) for f in fails[:60]]; sys.exit(1)
print('PASS')
