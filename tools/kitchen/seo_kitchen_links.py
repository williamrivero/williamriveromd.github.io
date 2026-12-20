"""Kidney Kitchen contextual links from the two established recipe guides (Phase 26, Dec 20 2026).
Called by seo_kitchen.py; returns [(path, new_text)]. Every insert sits between KK-LINK markers and is rebuilt
in place, so a second run changes nothing. Only dishes that are the same dish (or its direct kidney version)
get a link; the guides keep their own recipes, canonicals and language spans."""
import re, html, os
E = html.escape

# guide card -> Kitchen slug
MAIN = {'tinola': 'tinolang-manok-sayote', 'sinigang': 'sinigang-na-isda-sampalok', 'lugaw': 'arroz-caldo-manok',
        'paksiw': 'paksiw-na-bangus', 'sinangag': 'egg-fried-rice-cabbage'}
REGIONAL = {'CKD Kare-Kare ng Pampanga': 'chicken-kare-kare', 'Sigsig Manok (CKD Chicken Sisig)': 'chicken-sisig-calamansi',
            'Pinakbet Ilocano (CKD Version)': 'pinakbet-lower-potassium', 'Bacolod Chicken Inasal (CKD Version)': 'chicken-inasal',
            'Pansit Bihon Guisado (CKD Version)': 'pancit-bihon-manok', 'Arroz Caldo ng Lola (CKD Version)': 'arroz-caldo-manok',
            'Lumpiang Sariwa (Fresh Spring Rolls, CKD)': 'lumpiang-sariwa'}

def card_link(slug, title, tl_slug=None):
    tl_href = f'/tl/kidney-kitchen/{slug}' if tl_slug else f'/kidney-kitchen/{slug}'
    a = f'<a href="/kidney-kitchen/{slug}">{E(title)}</a>'
    a_tl = f'<a href="{tl_href}">{E(title)}</a>'
    return ('<!-- KK-LINK --><p class="kk-xlink" style="margin:.5rem 0 0;font-size:.95em">'
            f'<span lang="en" data-lang="en">Step by step, with a Nutrition Facts label for each plate: {a} in <a href="/kidney-kitchen/">Kidney Kitchen</a>.</span>'
            f'<span lang="tl" data-lang="tl" class="lang-hidden">Sunod-sunod na pagluluto, may Nutrition Facts label bawat plato: {a_tl} sa <a href="/kidney-kitchen/">Kidney Kitchen</a>.</span>'
            f'<span lang="ceb" data-lang="ceb" class="lang-hidden">Lakang-lakang nga pagluto, adunay Nutrition Facts label matag plato: {a} sa <a href="/kidney-kitchen/">Kidney Kitchen</a>.</span>'
            f'<span lang="pam" data-lang="kap" class="lang-hidden">Step by step a pamaglutu, atin Nutrition Facts label balang plato: {a} king <a href="/kidney-kitchen/">Kidney Kitchen</a>.</span>'
            '</p><!-- /KK-LINK -->')

def strip(t): return re.sub(r'<!-- KK-LINK -->.*?<!-- /KK-LINK -->', '', t, flags=re.S)

def build(recipes, TL):
    out = []
    p = 'guides/ckd-friendly-recipes.html'
    if os.path.exists(p):
        t = strip(open(p).read())
        for cid, slug in MAIN.items():
            m = re.search(r'<div class="recipe-card" id="%s">.*?<p class="tagline">.*?</p>' % re.escape(cid), t, re.S)
            if m and slug in recipes:
                t = t[:m.end()] + card_link(slug, recipes[slug]['title'], slug in TL) + t[m.end():]
        names = ', '.join(f'<a href="/kidney-kitchen/{s}">{E(recipes[s]["title"])}</a>' for s in ['tinolang-manok-sayote', 'sinigang-na-isda-sampalok', 'paksiw-na-bangus', 'tortang-talong', 'misua-patola-manok'] if s in recipes)
        en = (f'<!-- KK-LINK --><p>Want every step, a Nutrition Facts label for your plate and a market list? <a href="/kidney-kitchen/">Kidney Kitchen</a> has {len(recipes)} recipes, including {names}.</p><!-- /KK-LINK -->')
        tl_hub = '/tl/kidney-kitchen/' if TL else '/kidney-kitchen/'
        tl = (f'<!-- KK-LINK --><p><a href="{tl_hub}">Kidney Kitchen: mga resipe na sunod-sunod ang pagluluto, may Nutrition Facts label bawat plato</a></p><!-- /KK-LINK -->')
        t = t.replace('<p><a href="/guides/filipino-ckd-meal-plan#menu">Open the 7-day Filipino meal planner →</a></p>', en + '<p><a href="/guides/filipino-ckd-meal-plan#menu">Open the 7-day Filipino meal planner →</a></p>', 1)
        t = t.replace('<p><a href="/tl/pagkain-para-sa-ckd#menu">Magplano ng pagkain para sa pitong araw →</a></p>\n</nav>', tl + '<p><a href="/tl/pagkain-para-sa-ckd#menu">Magplano ng pagkain para sa pitong araw →</a></p>\n</nav>', 1)
        out.append((p, t))
    p = 'guides/ckd-friendly-recipes-regional.html'
    if os.path.exists(p):
        t = strip(open(p).read())
        for name, slug in REGIONAL.items():
            m = re.search(r'<div class="recipe-name">%s</div>\s*<div class="recipe-tagline">.*?</div>' % re.escape(E(name, quote=False)), t, re.S)
            if m and slug in recipes:
                t = t[:m.end()] + card_link(slug, recipes[slug]['title'], slug in TL) + t[m.end():]
        out.append((p, t))
    return out
