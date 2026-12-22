"""Tagalog Kidney Kitchen pages (Phase 26). Called by seo_kitchen.py; never run alone.

build(recipes, TL, REF, seo) -> [(path, text)]
  tl/kidney-kitchen/<slug>.html  one static Tagalog page per COMPLETE translation in tools/kitchen/tl/<slug>.json
  tl/kidney-kitchen/index.html   the Tagalog hub (CollectionPage + ItemList of the Tagalog pages)
Each page is built from the generated English page's head and chrome (theme, nav, styles), with lang="tl",
a self-canonical, reciprocal en/tl hreflang (x-default = English, the full interactive version), a Tagalog
Recipe JSON-LD entity and BreadcrumbList, and a static body: ingredients, steps, nutrition per plate as written.
The interactive plate controls and Nutrition Facts label stay on the English page (the script is English-only),
so the Tagalog page links to it. No kitchen scripts are loaded here.
"""
import json, re, os

SITE = 'https://renalcarematters.com'
KITCHEN_SCRIPTS = re.compile(r'<script src="/assets/(?:ckd-nutrition-core|ckd-foods|ckd-filipino|kidney-kitchen-data|kidney-kitchen)\.js\?v=[^"]*" defer></script>\n?')
TL_PROFILES = {'sayote': 'sayote-para-sa-ckd', 'patola': 'patola-para-sa-ckd', 'bangus': 'bangus-para-sa-ckd',
               'ampalaya': 'ampalaya-para-sa-ckd', 'sitaw': 'sitaw-para-sa-ckd', 'pechay': 'pechay-para-sa-ckd'}
PROFILE_NAMES = {'sayote': 'Sayote at CKD', 'patola': 'Patola at CKD', 'bangus': 'Bangus at CKD', 'ampalaya': 'Ampalaya at CKD',
                 'sitaw': 'Sitaw at CKD', 'pechay': 'Pechay at CKD'}


def _head_swap(t, seo, title, desc, url, en_url, alt=None):
    E = seo.E
    t = t.replace('<html lang="en">', '<html lang="tl">', 1)
    t = re.sub(r'<title>[^<]*</title>', f'<title>{E(title)}</title>', t, count=1)
    t = seo.sub_meta(t, 'description', desc, 'name'); t = seo.sub_meta(t, 'og:description', desc)
    t = seo.sub_meta(t, 'og:title', title); t = seo.sub_meta(t, 'og:url', url); t = seo.sub_meta(t, 'og:locale', 'tl_PH')
    if alt: t = seo.sub_meta(t, 'og:image:alt', alt)
    t = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', t, count=1)
    t = re.sub(r'<!-- KK-HREFLANG -->.*?<!-- /KK-HREFLANG -->\n?', '', t, flags=re.S)
    t = t.replace('<link rel="canonical"', f'<!-- KK-HREFLANG --><link rel="alternate" hreflang="en" href="{en_url}"><link rel="alternate" hreflang="tl" href="{url}">'
                  f'<link rel="alternate" hreflang="x-default" href="{en_url}"><!-- /KK-HREFLANG -->\n<link rel="canonical"', 1)
    t = KITCHEN_SCRIPTS.sub('', t)
    t = t.replace('src="../assets/', 'src="/assets/')
    return t


def _crumbs_ld(items):
    return json.dumps({'@context': 'https://schema.org', '@type': 'BreadcrumbList',
                       'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': nm, 'item': u} for n, (nm, u) in enumerate(items)]}, ensure_ascii=False)


def _crumbs_nav(items):
    out = []
    for n, (nm, u) in enumerate(items):
        if n: out.append('<span aria-hidden="true">›</span>')
        out.append(f'<span aria-current="page">{nm}</span>' if n == len(items) - 1 else f'<a href="{u.replace(SITE, "") or "/"}">{nm}</a>')
    return '<nav class="rcm-crumbs" aria-label="Breadcrumb">' + ''.join(out) + '</nav>'


def _related(seo, r, tl):
    E = seo.E
    foods = []
    for i in r['ingredients']:
        f = i.get('food', '')
        key = 'patola' if f == 'rcm3498' else f
        if key in TL_PROFILES and key not in foods and os.path.exists(f'tl/{TL_PROFILES[key]}.html'): foods.append(key)
    lis = [f'<li><a href="/kidney-kitchen/{r["slug"]}" hreflang="en" lang="en">{E(r["title"])} (English)</a><span>Ang buong bersyon: piliin ang plato ninyo, ilang plato, at tingnan ang Nutrition Facts label at grocery list.</span></li>',
           '<li><a href="/tl/kidney-kitchen/">Lahat ng resipe sa Tagalog</a><span>Ang mga resipe ng Kidney Kitchen na naisalin na.</span></li>']
    if os.path.exists('tl/ckd-friendly-recipes.html'):
        lis.append('<li><a href="/tl/ckd-friendly-recipes">Mga lutong Pinoy para sa CKD</a><span>Gabay sa pagluluto ng ulam na mas mababa sa asin, potassium at phosphorus.</span></li>')
    for k in foods[:3]:
        lis.append(f'<li><a href="/tl/{TL_PROFILES[k]}">{PROFILE_NAMES[k]}</a><span>Gaano karami, paano ihanda, at ano ang laman nito.</span></li>')
    return '<section class="kk-sec kk-noprint" id="kk-related"><h2>Kaugnay na babasahin</h2><ul class="kk-rel">' + ''.join(lis) + '</ul></section>'


def recipe_page(r, tl, rec, seo, en_text):
    E = seo.E; slug = r['slug']
    url = f'{SITE}/tl/kidney-kitchen/{slug}'; en_url = f'{SITE}/kidney-kitchen/{slug}'
    title = f'{tl["title"]} para sa CKD at dialysis | Kidney Kitchen'
    t = _head_swap(en_text, seo, title, seo.trim(tl['summary']), url, en_url)
    # Recipe JSON-LD (Tagalog)
    ld = seo.recipe_ld(r, rec, 'tl', tl, url)
    ld['recipeYield'] = [str(r['servings']), f"{r['servings']} plato"]
    ld['keywords'] = ', '.join(x for x in ['pagkain para sa CKD', 'pagkain para sa may sakit sa bato', 'dialysis', 'mababa sa asin', r.get('title_tl') or '', tl['title']] if x)
    ld['nutrition']['servingSize'] = f"1 plato (mga {rec['serving_g']} g" + (f" + {rec['fluid_ml']} mL na sabaw o sarsa" if rec['fluid_ml'] else '') + '), ulam lang'
    ld['translationOfWork'] = {'@id': en_url + '#recipe'}
    t = seo.LD_RE.sub(lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', t, count=1)
    crumbs = [('Home', SITE + '/'), ('Kidney Kitchen', SITE + '/tl/kidney-kitchen/'), (tl['title'], url)]
    t = re.sub(r'(<script type="application/ld\+json" id="rcm-crumbs-ld">)[^<]*(</script>)', lambda m: m.group(1) + _crumbs_ld(crumbs) + m.group(2), t, count=1)
    # hero
    hm = re.search(r'<section class="hero">.*?</section>', t, flags=re.S)
    fig = re.search(r'<figure class="hero-figure[^"]*">.*?</figure>', hm.group(0), flags=re.S).group(0)
    tm = r['time']
    facts = (f'<div class="kk-facts"><span><b>Para sa</b> {r["servings"]} plato</span><span><b>Paghahanda</b> {tm["prep"]} min</span>'
             f'<span><b>Pagluluto</b> {tm["cook"]} min</span><span><b>Kailangan</b> {E(tl["equipment"])}</span></div>')
    hero = ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">' + _crumbs_nav(crumbs) +
            f'<div class="hero-tag">Kidney Kitchen · {E(tl["kicker"])}</div><h1>{E(tl["title"])}</h1><p class="hero-sub">{E(tl["summary"])}</p>' + facts +
            f'<p class="kk-small" style="margin-top:10px"><a href="/kidney-kitchen/{slug}" hreflang="en" lang="en">Read in English: {E(r["title"])}</a></p>'
            '</div>' + fig + '</div></div></section>')
    t = t.replace(hm.group(0), hero, 1)
    # body
    lis = seo.ing_static(r, 'tl', tl)
    if tl.get('extra_note'):
        lis += f'<li><span class="q">dialysis</span><span class="n">{E(tl["extra_note"])}</span></li>'
    steps = []
    for n, s in enumerate(tl['steps'], 1):
        x = f'<li id="step-{n}"><h3>{E(s["t"])}</h3><p>{E(s["d"])}</p>'
        if s.get('cue'): x += f'<p class="kk-cue"><b>Tingnan kung:</b> {E(s["cue"])}</p>'
        if s.get('kidney'): x += f'<p class="kk-note kid"><b>Para sa bato:</b> {E(s["kidney"])}</p>'
        steps.append(x + '</li>')
    main = (f'<main class="container kk" lang="tl"><div class="kk-sec kk-noprint" style="margin-bottom:8px"><p class="kk-small">Ang pahinang ito ay ang resipe ayon sa pagkakasulat, para sa {r["servings"]} na plato. '
            f'Para piliin ang inyong plato (hindi pa nagda-dialysis, nagda-dialysis, o pamilya), baguhin ang dami ng plato, at makita ang Nutrition Facts label at grocery list, buksan ang '
            f'<a href="/kidney-kitchen/{slug}" hreflang="en" lang="en">English na bersyon</a>.</p></div>'
            f'<section class="kk-sec"><h2>Mga sangkap</h2><ul class="kk-ing">{lis}</ul></section>'
            f'<section class="kk-sec"><h2>Paraan ng pagluluto</h2><ol class="kk-steps">{"".join(steps)}</ol></section>'
            + seo.nutrition_section(r, rec, 'tl') + _related(seo, r, tl) + '</main>')
    t = re.sub(r'<main class="container kk".*?</main>', lambda m: main, t, count=1, flags=re.S)
    # English-only "Related" tool cards: drop on the Tagalog page
    t = re.sub(r'\n?<div class="related-guides">.*?</div></div>\n(?=<footer)', '\n', t, count=1, flags=re.S)
    return t


def hub_page(recipes, TL, seo, tmpl):
    E = seo.E
    url = f'{SITE}/tl/kidney-kitchen/'; en_url = f'{SITE}/kidney-kitchen/'
    title = 'Kidney Kitchen sa Tagalog: mga resipe para sa CKD at dialysis'
    desc = 'Lutong Pinoy para sa may sakit sa bato: tinola, paksiw, misua, tortang talong at pinakbet, may sukat ng sangkap at nutrisyon bawat plato.'
    t = _head_swap(tmpl, seo, title, desc, url, en_url, alt='Mga lutong Pinoy ng Kidney Kitchen')
    t = seo.sub_meta(t, 'og:type', 'website')
    t = seo.sub_meta(t, 'og:image', f'{SITE}/images/og/kitchen/tinolang-manok-sayote.jpg'); t = seo.sub_meta(t, 'twitter:image', f'{SITE}/images/og/kitchen/tinolang-manok-sayote.jpg', 'name')
    order = [s for s in recipes if s in TL]
    order.sort(key=lambda s: ['tinolang-manok-sayote', 'paksiw-na-bangus', 'misua-patola-manok', 'tortang-talong', 'pinakbet-lower-potassium'].index(s)
               if s in ['tinolang-manok-sayote', 'paksiw-na-bangus', 'misua-patola-manok', 'tortang-talong', 'pinakbet-lower-potassium'] else 99)
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': title, 'description': desc, 'url': url, 'inLanguage': 'tl',
          'isPartOf': {'@type': 'WebSite', 'name': 'Renal Care Matters', 'url': SITE + '/'},
          'translationOfWork': {'@type': 'CollectionPage', 'url': en_url},
          'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(order), 'itemListOrder': 'https://schema.org/ItemListUnordered',
                         'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'url': f'{SITE}/tl/kidney-kitchen/{s}', 'name': TL[s]['title']} for n, s in enumerate(order)]}}
    t = seo.LD_RE.sub(lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', t, count=1)
    crumbs = [('Home', SITE + '/'), ('Kidney Kitchen sa Tagalog', url)]
    t = re.sub(r'(<script type="application/ld\+json" id="rcm-crumbs-ld">)[^<]*(</script>)', lambda m: m.group(1) + _crumbs_ld(crumbs) + m.group(2), t, count=1)
    hm = re.search(r'<section class="hero">.*?</section>', t, flags=re.S)
    hero = ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">' + _crumbs_nav(crumbs) +
            '<div class="hero-tag">Kidney Kitchen · Tagalog</div><h1>Kidney Kitchen sa Tagalog</h1>'
            '<p class="hero-sub">Mga lutong Pinoy para sa may chronic kidney disease (CKD) at nagda-dialysis. Bawat resipe ay may timbang ng sangkap, malinaw na paraan ng pagluluto, at nutrisyon bawat plato ayon sa pagkakasulat.</p>'
            f'<p class="kk-small" style="margin-top:10px"><a href="/kidney-kitchen/" hreflang="en" lang="en">All {len(recipes)} recipes in English</a></p></div></div></div></section>')
    t = t.replace(hm.group(0), hero, 1)
    cards = []
    for s in order:
        r = recipes[s]; tm = r['time']
        cards.append(f'<a class="kk-card" href="/tl/kidney-kitchen/{s}"><img src="/images/kitchen/{r["image"]}-800.webp" alt="" width="800" height="533" loading="lazy" decoding="async">'
                     f'<div class="kk-cb"><span class="kk-cmeta">{E(TL[s]["kicker"])}</span><h3>{E(TL[s]["title"])}</h3>'
                     f'<span class="kk-cmeta">{tm["prep"] + tm["cook"]} min · {r["servings"]} plato</span></div></a>')
    main = ('<main class="container kk" lang="tl"><section class="kk-sec"><h2>Mga resipe</h2>'
            '<p class="kk-small">Mas marami pang resipe ang isasalin. Ang buong listahan, ang pagpili ng plato at ang Nutrition Facts label ay nasa '
            '<a href="/kidney-kitchen/" hreflang="en" lang="en">English na Kidney Kitchen</a>.</p>'
            f'<div class="kk-cards">{"".join(cards)}</div></section>'
            '<section class="kk-sec"><h2>Paalala</h2><p>Iba-iba ang limit ng bawat tao sa sodium, potassium, phosphorus, protein at fluid ayon sa kidney function, lab results, dialysis at reseta. '
            'Sundin ang inyong nephrologist at dietitian.</p></section></main>')
    t = re.sub(r'<main class="container kk".*?</main>', lambda m: main, t, count=1, flags=re.S)
    return t


def build(recipes, TL, REF, seo):
    out = []
    first = None
    for slug, tl in TL.items():
        r = recipes.get(slug); en = f'kidney-kitchen/{slug}.html'
        if not r or not os.path.exists(en): continue
        en_text = open(en).read()
        first = first or en_text
        out.append((f'tl/kidney-kitchen/{slug}.html', recipe_page(r, tl, REF['recipes'][slug], seo, en_text)))
    if first:
        tmpl = open('kidney-kitchen/tinolang-manok-sayote.html').read() if 'tinolang-manok-sayote' in TL else first
        out.append(('tl/kidney-kitchen/index.html', hub_page(recipes, TL, seo, tmpl)))
    return out
