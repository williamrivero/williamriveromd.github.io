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
    out += cookit(recipes)
    return out


# ── "Cook it in the Kidney Kitchen" strip on the Nutrition & Diet guides (William, Dec 20 2026) ──
# Three dishes per guide, picked by the guide's topic from the reference plate values
# (tools/kitchen/reference.json: 1 family plate as written, dish only). Rebuilt in place between KK-COOK markers.
import json as _json
SEA = {'shrimp', 'squid', 'crab', 'scallops', 'tuna', 'bangus', 'tilapia', 'salmon', 'pompano', 'mahimahi', 'galunggong', 'grouper', 'lapu_lapu'}
def _foods(r): return {i['food'] for i in r['ingredients']}
def _main(r): return r['meal'].split()[0].rstrip(',') in ('Lunch', 'Noche', 'Media', 'Light')
def _bfast(r): return r['meal'].startswith('Breakfast')
# guide -> (pool filter, sort key on (recipe, plate values), what to show)
COOK = {
    'sodium-salt-reduction-ckd': (_main, lambda r, p: p['sodium'], 'sodium'),
    'phosphorus-ckd': (_main, lambda r, p: p['phosphorus'], 'phosphorus'),
    'food-kidney-toxins': (_main, lambda r, p: p['phosphorus'], 'phosphorus'),
    'nutrition-labels-ckd': (_main, lambda r, p: p['sodium'] + p['phosphorus'], 'sodium'),
    'uremic-toxin-precursors': (lambda r: _main(r) and _foods(r) & {'tofu', 'chickpeas', 'lentils_ck', 'monggo_dry'}, lambda r, p: p['phosphorus'], 'phosphorus'),
    'plant-forward-renal-diet': (lambda r: _foods(r) & {'tofu', 'tofu_silken', 'chickpeas', 'lentils_ck', 'monggo_dry'}, lambda r, p: p['potassium'], 'potassium'),
    'microbiome-probiotics-health': (lambda r: _foods(r) & {'tofu', 'chickpeas', 'lentils_ck', 'monggo_dry', 'oats'}, lambda r, p: -(p.get('fiber') or 0), 'fiber'),
    'plant-milk-kidney-disease': (lambda r: _foods(r) & {'milk', 'tofu_silken', 'coconut_milk'}, lambda r, p: p['phosphorus'], 'phosphorus'),
    'cholesterol-diet-guide': (_main, lambda r, p: p.get('satfat') if p.get('satfat') is not None else 99, 'satfat'),
    'cooking-oils-fats-guide': (_main, lambda r, p: p.get('satfat') if p.get('satfat') is not None else 99, 'satfat'),
    'fiber-patient-education': (_main, lambda r, p: -(p.get('fiber') or 0), 'fiber'),
    'filipino-diabetic-diet': (_main, lambda r, p: p['carb'], 'carb'),
    'gdm-nutrition-nephrology': (_main, lambda r, p: p['carb'], 'carb'),
    'low-carb-diet-kidney': (_main, lambda r, p: p['carb'], 'carb'),
    'ketogenic-chrononutrition-ckd': (_main, lambda r, p: p['carb'], 'carb'),
    'sugar-control-kidney-disease': (_bfast, lambda r, p: p['carb'], 'carb'),
    'caffeine-ckd': (_bfast, lambda r, p: p['potassium'], 'potassium'),
    'potassium-hyperkalemia-ckd': (_main, lambda r, p: p['potassium'], 'potassium'),
    'gout-uric-acid': (lambda r: _main(r) and not (_foods(r) & SEA), lambda r, p: p['potassium'], 'potassium'),
    'fluid-management-dialysis': (_main, lambda r, p: (p['fluid_ml'], p['sodium']), 'fluid'),
    'eating-on-dialysis': (_main, lambda r, p: -p['protein'] + p['phosphorus'] / 50, 'protein'),
    'dialysis-not-a-free-pass': (_main, lambda r, p: -p['protein'] + p['potassium'] / 50, 'protein'),
    'understanding-iron': (_main, lambda r, p: -p['protein'], 'protein'),
    'kain-pa-rin': (lambda r: _main(r) and 'Filipino' in r.get('cuisine', ''), lambda r, p: p['potassium'] + p['phosphorus'], 'potassium'),
    'nutrition-kidney-patients': (lambda r: _main(r) and 'Filipino' in r.get('cuisine', ''), lambda r, p: p['sodium'] + p['potassium'], 'sodium'),
    'ketoanalogue-supplementation': (_main, lambda r, p: p['protein'], 'protein'),
    'hold-ketoanalogue-until-nephrology-review': (_main, lambda r, p: p['protein'], 'protein'),
    'surviving-fiestas-holidays-ckd': (lambda r: r['meal'].startswith(('Noche', 'Media')), lambda r, p: p['sodium'], 'sodium'),
    'meal-prep-fastfood-ckd': (lambda r: _main(r) and 'Air fry' in (r.get('method') or []), lambda r, p: p['sodium'], 'sodium'),
    'vinegar-acv-guide': (lambda r: 'vinegar' in _foods(r), lambda r, p: p['sodium'], 'sodium'),
    'buko-juice-alkaline-water-ckd': (lambda r: _foods(r) & {'coconut_water', 'coconut_meat'}, lambda r, p: p['potassium'], 'potassium'),
}
LBL = {'sodium': ('sodium', 'mg'), 'phosphorus': ('phosphorus', 'mg'), 'potassium': ('potassium', 'mg'), 'protein': ('protein', 'g'),
       'carb': ('carbohydrate', 'g'), 'fiber': ('fiber', 'g'), 'satfat': ('saturated fat', 'g'), 'fluid': ('fluid', 'mL')}
def cookit(recipes):
    ref = _json.load(open('tools/kitchen/reference.json', encoding='utf-8'))['recipes']
    out = []
    for g, (keep, key, show) in COOK.items():
        p = f'guides/{g}.html'
        if not os.path.exists(p): continue
        t = re.sub(r'<!-- KK-COOK -->.*?<!-- /KK-COOK -->\n?', '', open(p, encoding='utf-8').read(), flags=re.S)
        pool = []
        for s, r in recipes.items():
            v = ref.get(s)
            if not v or not keep(r): continue
            pv = dict(v['per_plate']); pv.update({k: x for k, x in (v.get('extra') or {}).items()}); pv['fluid_ml'] = v.get('fluid_ml') or 0
            pool.append((key(r, pv), s, pv))
        pool.sort(key=lambda x: (x[0], x[1]))
        pick = pool[:3]
        if len(pick) < 3: continue
        cards = ''
        for _, s, pv in pick:
            nm, u = LBL[show]; val = pv['fluid_ml'] if show == 'fluid' else pv.get(show)
            hl = f'{nm.capitalize()} {round(val) if u != "g" else round(val, 1)} {u} per plate. ' if val is not None else ''
            desc = f'{hl}Potassium {round(pv["potassium"])} mg, phosphorus {round(pv["phosphorus"])} mg, sodium {round(pv["sodium"])} mg.'
            cards += (f'<a class="related-card" href="/kidney-kitchen/{s}"><div class="related-card-tag">Recipe</div>'
                      f'<div class="related-card-title">{E(recipes[s]["title"])}</div><div class="related-card-desc">{E(desc)}</div></a>')
        block = ('<!-- KK-COOK --><section class="kk-cookit" style="max-width:1100px;margin:28px auto 8px;padding:0 24px">'
                 '<h2 style="margin:0 0 6px">Cook it in the Kidney Kitchen</h2>'
                 f'<p style="margin:0 0 14px;color:var(--text-mid,#475569)">Recipes that fit this guide, with a Nutrition Facts label for your own plate. Values are for one family plate, dish only. <a href="/kidney-kitchen/">See all {len(recipes)} recipes</a>.</p>'
                 f'<div class="related-cards" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px">{cards}</div></section><!-- /KK-COOK -->\n')
        i = t.find('<div class="related-guides"')
        if i < 0: continue
        out.append((p, t[:i] + block + t[i:]))
    return out
