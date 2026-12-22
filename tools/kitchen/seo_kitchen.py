#!/usr/bin/env python3
"""Kidney Kitchen search visibility (Phase 26, Dec 20 2026). Post-processor: run LAST.

Run order:  python3 tools/kitchen/build_kitchen.py   (recipe thread)
            python3 tools/kitchen/build_lessons.py   (lessons thread, when present)
            node tools/kitchen/reference_nutrition.cjs
            python3 tools/kitchen/seo_kitchen.py      (this script)

It never edits build_kitchen.py or assets/kidney-kitchen.js. It patches the generated pages in place,
idempotently (a second run changes nothing; --check exits 1 when a run would change something):
  recipe pages  - static ingredient list in #kk-ing (the script still replaces it), a "Nutrition per plate,
                  as written" section from tools/kitchen/reference.json (the same engine as the label), a
                  per-dish share image and description, one complete Recipe JSON-LD entity, visible breadcrumb
                  current item, en/tl hreflang + "Basahin sa Tagalog" where a Tagalog page exists
  landing       - CollectionPage JSON-LD with an ordered ItemList of linked recipes (no partial Recipe entities)
  grocery list  - noindex,follow (a personal tool view; kept out of the sitemap)
  /tl/kidney-kitchen/ - Tagalog recipe pages from tools/kitchen/tl/<slug>.json (complete translations only)
  guides        - KK-LINKS blocks in the two ckd-friendly-recipes guides and the patola profiles
Share images: images/og/kitchen/<slug>.jpg (1200x630, from the dish photo; made only when missing).
"""
import json, re, os, sys, glob, html, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
E = html.escape
CHECK = '--check' in sys.argv
SITE = 'https://renalcarematters.com'
REF = json.load(open('tools/kitchen/reference.json'))
recipes = {}
for f in sorted(glob.glob('tools/kitchen/recipes/*.json')):
    r = json.load(open(f)); recipes[r['slug']] = r
TL = {}
for f in sorted(glob.glob('tools/kitchen/tl/*.json')):
    t = json.load(open(f))
    # only complete translations are built and linked
    if t.get('complete') is True:
        TL[t['slug']] = t
changed = []

def write(path, text):
    old = open(path).read() if os.path.exists(path) else None
    if old == text: return
    changed.append(path)
    if not CHECK:
        os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
        open(path, 'w').write(text)

def n0(x): return f'{round(x):,}'
def g1(x): return (f'{x:.1f}'.rstrip('0').rstrip('.') if x < 10 else f'{round(x):,}')

def trim(s, n=155):
    s = ' '.join(s.split())
    if len(s) <= n: return s
    cut = s[:n]
    p = max(cut.rfind('. '), cut.rfind('; '))
    if p > 80: return cut[:p + 1]
    return cut[:cut.rfind(' ')].rstrip(',;:') + '…'

MEALCAT = {'Lunch or dinner': 'Main course', 'Breakfast': 'Breakfast', 'Merienda': 'Snack', 'Dessert': 'Dessert'}
def category(r):
    m = r.get('meal', '')
    for k, v in MEALCAT.items():
        if m.startswith(k): return v
    return m or 'Main course'

# ── Eggs by count beside grams (display only; nutrients and costs stay on grams). Same rule as eggCount() in
# assets/kidney-kitchen.js. USDA SR Legacy weights for one LARGE egg without the shell: whole 50 g, white 33 g, yolk 17 g.
EGG_G = {'egg': 50, 'egg_white': 33, 'egg_yolk': 17}
EGG_W = {'en': {'egg': ('egg', 'eggs'), 'egg_white': ('egg white', 'egg whites'), 'egg_yolk': ('egg yolk', 'egg yolks')},
         'tl': {'egg': ('itlog', 'itlog'), 'egg_white': ('puti ng itlog', 'puti ng itlog'), 'egg_yolk': ('pula ng itlog', 'pula ng itlog')}}
def qfrac(n):
    w = int(n + 1e-9); f = round((n - w) * 4)
    if f == 4: w, f = w + 1, 0
    return (str(w) if w or not f else '') + ['', '¼', '½', '¾'][f]
def egg_count(food, g, lang='en'):
    each = EGG_G.get(food)
    if not each or not g or g <= 0: return None
    n = g / each; q = round(n * 4) / 4 or 0.25
    return (('mga ' if lang == 'tl' else 'about ') if abs(n - q) > 0.03 else '') + qfrac(q) + ' ' + EGG_W[lang][food][1 if q > 1 else 0]
COUNT_ONLY = re.compile(r'^(about\s+)?[\d½¼¾⅓⅔\s/.]+(large\s+|medium\s+)?(eggs?|egg whites?|whites?|egg yolks?|yolks?)?$', re.I)

# ── Static ingredient list: same numbers the script shows at the recipe's own plate count ──
def ing_static(r, lang='en', tl=None):
    out = []
    labels = (tl or {}).get('ingredients') or []
    for ix, i in enumerate(r['ingredients']):
        label = labels[ix] if lang == 'tl' and ix < len(labels) else i['label']
        if i.get('plate'):
            g = i['plate']['family'] * r['servings']
            q = f"{round(g / (1 - (i.get('refuse') or 0)) / 10) * 10} g" + ((' binili' if lang == 'tl' else ' as bought') if i.get('refuse') else '')
            if lang == 'tl':
                sub = f"Bigat na kinakain {round(g)} g: {i['plate']['hd']} g sa plato ng nagda-dialysis o ng pamilya, {i['plate']['nd']} g sa plato ng hindi pa nagda-dialysis"
            else:
                sub = f"Edible weight {round(g)} g: " + (f"{i['plate']['hd']} g on a dialysis or family plate, " if i['plate']['family'] == i['plate']['hd'] else f"{i['plate']['family']} g on a family plate, {i['plate']['hd']} g on a dialysis plate, ") + f"{i['plate']['nd']} g on a pre-dialysis plate" + (f". Bone is about {round(i['refuse'] * 100)}% of the weight ({E(i['refuse_src'])})" if i.get('refuse') else '')
        elif i.get('liquid'):
            q = f"{round(i['g'])} mL"; sub = (tl or {}).get('household', {}).get(i.get('household', ''), i.get('household', '')) if lang == 'tl' else i.get('household', '')
        else:
            g = i['g']; q = (f"{round(g * 10) / 10:g}" if g < 20 else f"{round(g)}") + ' g'
            hh = i.get('household', '')
            sub = (tl or {}).get('household', {}).get(hh, hh) if lang == 'tl' else hh
        eg_g = i['plate']['family'] * r['servings'] if i.get('plate') else i.get('g')
        ec = (egg_count(i['food'], eg_g, lang) if eg_g else ('bawat plato' if lang == 'tl' else 'per plate')) if i['food'] in EGG_G else None
        if ec:
            T = lang == 'tl'
            def eg(x): return f"{egg_count(i['food'], x, lang)} ({x} g)" if x else ('wala' if T else 'none')
            gg = round(i['plate']['family'] * r['servings'] if i.get('plate') else i['g'])
            if i.get('plate'):
                P = i['plate']; head = (f"{gg} g kung walang balat: " if T else f"{gg} g without the shell: ") if gg else ''
                if T: mid = f"{eg(P['hd'])} sa plato ng nagda-dialysis o ng pamilya, " if P['family'] == P['hd'] else f"{eg(P['family'])} sa plato ng pamilya, {eg(P['hd'])} sa plato ng nagda-dialysis, "
                else: mid = f"{eg(P['hd'])} on a dialysis or family plate, " if P['family'] == P['hd'] else f"{eg(P['family'])} on a family plate, {eg(P['hd'])} on a dialysis plate, "
                sub = head + mid + (f"{eg(P['nd'])} sa plato ng hindi pa nagda-dialysis. Medium hanggang large na itlog ang bilang (timbang ng USDA para sa large)" if T else f"{eg(P['nd'])} on a pre-dialysis plate. Counted as medium to large eggs (USDA large-egg weights)")
            else:
                hh = sub if sub and not COUNT_ONLY.match(i.get('household', '').strip()) else ''
                sub = (hh + '. ' if hh else '') + (f"{gg} g kung walang balat, medium hanggang large na itlog ang bilang (USDA large: {EGG_G[i['food']]} g bawat isa)" if T else
                       f"{gg} g without the shell, counted from medium to large eggs (USDA large: {EGG_G[i['food']]} g each)")
            q = ec.replace('about ', '~').replace('mga ', '~')
        out.append(f'<li><span class="q">{q}</span><span class="n">{E(label)}' + (f'<small>{sub if i.get("plate") else E(sub)}</small>' if sub else '') + '</span></li>')
    if r.get('side'):
        side = (tl or {}).get('side') if lang == 'tl' else r['side']['label'] + ' to serve'
        out.append(f'<li><span class="q">{"bawat plato" if lang == "tl" else "per plate"}</span><span class="n">{E(side or r["side"]["label"])}</span></li>')
    return ''.join(out)

# ── Reference nutrition section (EN) ──
def nutrition_section(r, rec, lang='en'):
    p = rec['per_plate']; T = lang == 'tl'
    rows = [('Calories' if not T else 'Calories', p['kcal'], 'kcal'), ('Protein', p['protein'], 'g'), ('Carbohydrate' if not T else 'Carbohydrate', p['carb'], 'g'),
            ('Total fat' if not T else 'Taba (fat)', p['fat'], 'g'), ('Sodium', p['sodium'], 'mg'), ('Potassium', p['potassium'], 'mg'), ('Phosphorus', p['phosphorus'], 'mg')]
    def val(v, u):
        if v is None: return 'hindi alam' if T else 'not known'
        return (n0(v) if u in ('mg', 'kcal') else g1(v)) + ' ' + u
    lis = ''.join(f'<li><span class="q">{val(v, u)}</span><span class="n">{E(lab)}</span></li>' for lab, v, u in rows)
    serv = f"about {rec['serving_g']} g of food" + (f" + {rec['fluid_ml']} mL broth or sauce" if rec['fluid_ml'] else '')
    rs = rec.get('rice_side'); c = rec['cost']
    amount = f'₱{c["per_plate_php"]:.2f}'
    if c['upper_php'] - c['per_plate_php'] >= 0.5:
        amount += (' hanggang ' if T else ' to ') + f'₱{c["upper_php"]:.2f}'
    missing = E(', '.join(c['not_priced']))
    if T:
        serv = f"mga {rec['serving_g']} g na pagkain" + (f" + {rec['fluid_ml']} mL na sabaw o sarsa" if rec['fluid_ml'] else '')
        head = '<h2>Nutrisyon bawat plato, ayon sa resipe</h2>'
        lead = f'<p class="kk-lead">Ang isang plato ay 1 sa {r["servings"]} na plato ng resipeng ito ({serv}), ulam lang, walang kanin.</p>'
        rice = (f'<p>Kung may 1 tasang lutong puting kanin ({rs["g"]} g), dagdagan ng mga {rs["kcal"]} kcal, {g1(rs["protein"])} g protein, {rs["carb"]} g carbohydrate, {rs["potassium"]} mg potassium, {rs["phosphorus"]} mg phosphorus at {rs["sodium"]} mg sodium.</p>' if rs else '')
        cost = (f'<p><b>Tantiyang gastos:</b> {amount} bawat plato para sa pamilya' + (' kasama ang kanin' if c['includes_rice'] else '') +
                f'. Batay sa presyo sa NCR at mga tindahan, {E(REF["price_week"].replace("December", "Disyembre"))}.' +
                (f' Hindi kasama ang {missing}.' if missing else '') + '</p>')
        lim = ('<p class="kk-small">Galing sa USDA FoodData Central SR Legacy (at DOST-FNRI PhilFCT para sa patola) ang mga value para sa hilaw na sangkap. Hindi binilang ang nababawas sa pagluluto o pagbababad. '
               'Iba-iba ang limit ng bawat tao ayon sa kidney function, lab results at reseta; itanong sa inyong nephrologist o dietitian. Ang Nutrition Facts label sa English na pahina ay nagbabago ayon sa inyong plato.</p>')
        return f'<section class="kk-sec" id="nutrition">{head}{lead}<ul class="kk-ing kk-refn">{lis}</ul>{rice}{cost}{lim}</section>'
    lead = (f'<p class="kk-lead">One plate as written is 1 of the {r["servings"]} plates this recipe makes ({serv}), dish only, without rice. '
            'These are the fixed reference values for this recipe. The Nutrition Facts label on this page changes with the plate you choose, rice and the number of plates; your own limits come from your profile.</p>')
    rice = (f'<p>With {E(rs["label"])} ({rs["g"]} g), add about {rs["kcal"]} kcal, {g1(rs["protein"])} g protein, {rs["carb"]} g carbohydrate, {rs["potassium"]} mg potassium, {rs["phosphorus"]} mg phosphorus and {rs["sodium"]} mg sodium.</p>' if rs else '')
    cost = (f'<p><b>Estimated cost:</b> {amount} per family-size plate' + (' with 1 cup of rice' if c['includes_rice'] else '') +
            f', based on <a href="{E(REF["price_url"])}" target="_blank" rel="noopener">NCR market prices</a> ({E(REF["price_week"])}), PSA data and retail listings.' +
            (f' Excludes {missing}.' if missing else '') + '</p>')
    prox = (' ' + ' '.join(E(x) for x in rec['proxies'])) if rec['proxies'] else ''
    if any(i['food'] == 'potato_leached' for i in r['ingredients']): prox = ' The exception is the leached potato: its potassium is counted at half the raw value.' + prox
    lim = ('<p class="kk-small">Values are computed from USDA FoodData Central SR Legacy raw-ingredient values (DOST-FNRI Philippine Food Composition Table for patola). '
           'Cooking losses, leaching and brand differences are not counted, so treat them as estimates.' + prox +
           ' Limits differ from person to person with kidney function, lab results, dialysis and prescription: follow your nephrologist and dietitian.</p>')
    return f'<section class="kk-sec" id="nutrition"><h2>Nutrition per plate, as written</h2>{lead}<ul class="kk-ing kk-refn">{lis}</ul>{rice}{cost}{lim}</section>'

def nutrition_ld(rec):
    p = rec['per_plate']
    n = {'@type': 'NutritionInformation', 'servingSize': f"1 plate (about {rec['serving_g']} g" + (f" + {rec['fluid_ml']} mL broth or sauce" if rec['fluid_ml'] else '') + '), dish only'}
    for k, key, u in (('kcal', 'calories', 'calories'), ('protein', 'proteinContent', 'g'), ('carb', 'carbohydrateContent', 'g'), ('fat', 'fatContent', 'g'), ('sodium', 'sodiumContent', 'mg')):
        if p[k] is not None:
            n[key] = f"{round(p[k])} {u}" if u in ('calories', 'mg') else f"{g1(p[k])} {u}"
    x = rec.get('extra') or {}
    for k, key, u in (('satfat', 'saturatedFatContent', 'g'), ('fiber', 'fiberContent', 'g'), ('sugar', 'sugarContent', 'g'), ('chol', 'cholesterolContent', 'mg')):
        if x.get(k) is not None:   # only values that are known (no range)
            n[key] = f"{round(x[k])} {u}" if u == 'mg' else f"{g1(x[k])} {u}"
    return n

def iso_min(m): return f'PT{m}M'

def recipe_ld(r, rec, lang='en', tl=None, url=None):
    T = lang == 'tl'
    pub = '2026-12-20T06:00:00+08:00'
    ings = []
    labels = (tl or {}).get('ingredients') or []
    for ix, i in enumerate(r['ingredients']):
        lab = labels[ix] if T and ix < len(labels) else i['label']
        ec = egg_count(i['food'], i['plate']['family'] * r['servings'] if i.get('plate') else i.get('g'), 'tl' if T else 'en')
        if i['food'] in EGG_G and not ec: ings.append(lab)
        elif ec:
            ings.append(f"{ec} ({round(i['plate']['family'] * r['servings'] if i.get('plate') else i['g'])} g), {lab}")
        elif i.get('plate'):
            ings.append(f"{round(i['plate']['family'] * r['servings'] / (1 - (i.get('refuse') or 0)) / 10) * 10} g {lab}")
        elif i.get('liquid'): ings.append(f"{round(i['g'])} mL {lab}")
        else:
            hh = i.get('household', '')
            if T: hh = (tl or {}).get('household', {}).get(hh, hh)
            ings.append((hh + ' ' if hh else f"{i['g']:g} g ") + lab)
    steps = (tl or {}).get('steps') if T else r['steps']
    ld = {'@context': 'https://schema.org', '@type': 'Recipe', '@id': url + '#recipe', 'name': (tl or {}).get('title') if T else r['title'],
          'description': (tl or {}).get('summary') if T else r['summary'], 'inLanguage': 'tl' if T else 'en',
          'url': url, 'mainEntityOfPage': url,
          'image': [f"{SITE}/images/kitchen/{r['image']}.webp", f"{SITE}/images/og/kitchen/{r['slug']}.jpg"],
          'author': {'@type': 'Organization', 'name': 'Renal Care Matters', 'url': SITE + '/'},
          'publisher': {'@type': 'Organization', 'name': 'Renal Care Matters', 'url': SITE + '/', 'logo': {'@type': 'ImageObject', 'url': SITE + '/brand/icon-512.png'}},
          'datePublished': pub,
          'recipeCuisine': r['cuisine'], 'recipeCategory': category(r),
          'keywords': ', '.join(x for x in ['kidney-friendly', 'CKD', 'dialysis', 'low sodium', r['cuisine'].split(' (')[0], r['style'].lower(), r.get('title_tl') or ''] if x),
          'recipeYield': [str(r['servings']), f"{r['servings']} plates"],
          'prepTime': iso_min(r['time']['prep']), 'cookTime': iso_min(r['time']['cook']), 'totalTime': iso_min(r['time']['prep'] + r['time']['cook']),
          'tool': [r['equipment']] if not T else [(tl or {}).get('equipment', r['equipment'])],
          'recipeIngredient': ings,
          'recipeInstructions': [{'@type': 'HowToStep', 'position': n + 1, 'name': s['t'], 'text': s['d'], 'url': f'{url}#step-{n + 1}'} for n, s in enumerate(steps)],
          'nutrition': nutrition_ld(rec)}
    return ld

# ── Share images ──
def make_og(r):
    dst = f"images/og/kitchen/{r['slug']}.jpg"
    if os.path.exists(dst): return
    changed.append(dst)
    if CHECK: return
    from PIL import Image
    src = f"images/kitchen/{r['image']}.webp"
    im = Image.open(src).convert('RGB')
    w, h = im.size; tw = w; th = round(w * 630 / 1200)
    if th > h: th = h; tw = round(h * 1200 / 630)
    left = (w - tw) // 2; top = max(0, (h - th) // 2)
    im = im.crop((left, top, left + tw, top + th)).resize((1200, 630), Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    q = 84
    while True:
        im.save(dst, 'JPEG', quality=q, optimize=True, progressive=True)
        if os.path.getsize(dst) <= 300_000 or q <= 60: break
        q -= 6

def sub_meta(text, prop, val, attr='property'):
    pat = re.compile(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(prop)))
    return pat.sub(lambda m: m.group(1) + E(val) + m.group(2), text, count=1)

LD_RE = re.compile(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "(?:Recipe|CollectionPage)".*?)</script>', re.S)

def tl_url(slug): return f'{SITE}/tl/kidney-kitchen/{slug}'

def hreflang_block(slug):
    en = f'{SITE}/kidney-kitchen/{slug}'
    return ('<!-- KK-HREFLANG -->' + f'<link rel="alternate" hreflang="en" href="{en}">' + f'<link rel="alternate" hreflang="tl" href="{tl_url(slug)}">'
            + f'<link rel="alternate" hreflang="x-default" href="{en}"><!-- /KK-HREFLANG -->')

def patch_recipe(r):
    path = f"kidney-kitchen/{r['slug']}.html"
    if not os.path.exists(path): return
    t = open(path).read(); rec = REF['recipes'][r['slug']]
    url = f"{SITE}/kidney-kitchen/{r['slug']}"
    # description + share image
    desc = trim(r['summary'])
    t = sub_meta(t, 'description', desc, 'name'); t = sub_meta(t, 'og:description', desc)
    og = f"{SITE}/images/og/kitchen/{r['slug']}.jpg"
    t = sub_meta(t, 'og:image', og); t = sub_meta(t, 'twitter:image', og, 'name')
    t = sub_meta(t, 'og:image:alt', r['image_alt'])
    t = sub_meta(t, 'og:type', 'article')
    # one complete Recipe entity
    ld = json.dumps(recipe_ld(r, rec, url=url), ensure_ascii=False)
    t = LD_RE.sub(lambda m: '<script type="application/ld+json">' + ld + '</script>', t, count=1)
    # hreflang
    t = re.sub(r'<!-- KK-HREFLANG -->.*?<!-- /KK-HREFLANG -->\n+', '', t, flags=re.S)
    if r['slug'] in TL:
        t = t.replace('<link rel="canonical"', hreflang_block(r['slug']) + '\n<link rel="canonical"', 1)
    # visible breadcrumb: current page
    t = re.sub(r'(<nav class="rcm-crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span><a href="/kidney-kitchen/">Kidney Kitchen</a>)(?:<span aria-hidden="true">›</span><span aria-current="page">[^<]*</span>)?</nav>',
               lambda m: m.group(1) + f'<span aria-hidden="true">›</span><span aria-current="page">{E(r["title"])}</span></nav>', t, count=1)
    # Tagalog link under the facts row
    t = re.sub(r'<!-- KK-TL-LINK -->.*?<!-- /KK-TL-LINK -->', '', t, flags=re.S)
    if r['slug'] in TL:
        t = re.sub(r'(<div class="kk-facts">.*?</div>)', lambda m: m.group(1) + f'<!-- KK-TL-LINK --><p class="kk-small" style="margin-top:10px"><a href="/tl/kidney-kitchen/{r["slug"]}" hreflang="tl" lang="tl">Basahin sa Tagalog: {E(TL[r["slug"]]["title"])}</a></p><!-- /KK-TL-LINK -->', t, count=1, flags=re.S)
    # static ingredients (the script replaces them with the interactive list)
    t = re.sub(r'<ul class="kk-ing" id="kk-ing">.*?</ul>', lambda m: '<ul class="kk-ing" id="kk-ing">' + ing_static(r) + '</ul>', t, count=1, flags=re.S)
    # step anchors for HowToStep urls
    n = [0]
    def step_id(m):
        n[0] += 1; return f'<li id="step-{n[0]}"{m.group(1) or ""}><h3>'
    t = re.sub(r'(?<=<ol class="kk-steps">)(.*?)(?=</ol>)', lambda m: re.sub(r'<li(?: id="step-\d+")?( data-kkbase="rice[^"]*")?><h3>', step_id, m.group(1)), t, count=1, flags=re.S)
    # reference nutrition section, right after the cooking steps section
    t = re.sub(r'<!-- KK-NUTRITION -->.*?<!-- /KK-NUTRITION -->', '', t, flags=re.S)
    t = t.replace('<section class="kk-sec" id="texture">', '<!-- KK-NUTRITION -->' + nutrition_section(r, rec) + '<!-- /KK-NUTRITION --><section class="kk-sec" id="texture">', 1)
    t = t.replace('<noscript><p>Turn on JavaScript to see the Nutrition Facts label for your plate.</p></noscript>',
                  '<noscript><p>Turn on JavaScript to see the Nutrition Facts label for your own plate. Reference values for one plate as written are under <a href="#nutrition">Nutrition per plate</a>.</p></noscript>')
    write(path, t)

def patch_landing():
    path = 'kidney-kitchen/index.html'; t = open(path).read()
    m = LD_RE.search(t)
    if m:
        d = json.loads(m.group(1))
        d.pop('hasPart', None)
        order = re.findall(r'data-kk-card="([a-z0-9-]+)"', t)
        d['mainEntity'] = {'@type': 'ItemList', 'numberOfItems': len(order), 'itemListOrder': 'https://schema.org/ItemListUnordered',
                           'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'url': f'{SITE}/kidney-kitchen/{s}', 'name': recipes[s]['title']} for n, s in enumerate(order)]}
        d['inLanguage'] = 'en'
        if TL: d['workTranslation'] = {'@type': 'CollectionPage', 'url': f'{SITE}/tl/kidney-kitchen/', 'inLanguage': 'tl'}
        t = t.replace(m.group(0), '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>', 1)
    t = re.sub(r'<!-- KK-HREFLANG -->.*?<!-- /KK-HREFLANG -->\n+', '', t, flags=re.S)
    if TL:
        t = t.replace('<link rel="canonical"', f'<!-- KK-HREFLANG --><link rel="alternate" hreflang="en" href="{SITE}/kidney-kitchen/"><link rel="alternate" hreflang="tl" href="{SITE}/tl/kidney-kitchen/"><link rel="alternate" hreflang="x-default" href="{SITE}/kidney-kitchen/"><!-- /KK-HREFLANG -->\n<link rel="canonical"', 1)
        t = re.sub(r'<!-- KK-TL-HUB -->.*?<!-- /KK-TL-HUB -->', '', t, flags=re.S)
        t = t.replace(f'<span class="kk-small" id="kk-count"', '<!-- KK-TL-HUB --><span class="kk-small" lang="tl" style="align-self:center"><a href="/tl/kidney-kitchen/" hreflang="tl">Mga resipe sa Tagalog</a></span><!-- /KK-TL-HUB --><span class="kk-small" id="kk-count"', 1)
    write(path, t)

def patch_grocery():
    path = 'kidney-kitchen/grocery-list.html'
    if not os.path.exists(path): return
    t = open(path).read()
    if '<meta name="robots"' not in t:
        t = t.replace('<link rel="canonical"', '<meta name="robots" content="noindex,follow">\n<link rel="canonical"', 1)
    write(path, t)

for r in recipes.values():
    make_og(r); patch_recipe(r)
patch_landing(); patch_grocery()

if TL:
    import importlib.util
    spec = importlib.util.spec_from_file_location('seo_kitchen_tl', 'tools/kitchen/seo_kitchen_tl.py')
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    for path, text in mod.build(recipes, TL, REF, sys.modules[__name__]):
        write(path, text)


# ── Food profile -> recipe map, read by tools/nutrition/filipino/build.py (kitchen_card) ──
PROFILE_FOOD = {'sayote': 'sayote', 'upo': 'upo', 'patola': 'rcm3498', 'bangus': 'bangus', 'kangkong': 'kangkong', 'pechay': 'pechay',
                'ampalaya': 'ampalaya', 'sitaw': 'sitaw', 'labanos': 'labanos', 'bihon': 'bihon', 'galunggong': 'galunggong', 'monggo': 'monggo'}
def food_map():
    out = {}
    for key, fid in PROFILE_FOOD.items():
        use = []
        for r in recipes.values():
            g = sum((i.get('g') or (i.get('plate') or {}).get('family', 0) * r['servings']) for i in r['ingredients'] if i['food'] == fid)
            if g >= 50: use.append((-g, r['slug']))
        items = []
        for _, s in sorted(use)[:3]:
            items.append([f'/kidney-kitchen/{s}', recipes[s]['title'], f'/tl/kidney-kitchen/{s}' if s in TL else None, TL[s]['title'] if s in TL else None])
        if items: out[key] = items
    return json.dumps(out, ensure_ascii=False, indent=1) + '\n'
write('tools/kitchen/food_recipes.json', food_map())

import importlib.util as _iu
_spec = _iu.spec_from_file_location('seo_kitchen_links', 'tools/kitchen/seo_kitchen_links.py')
if os.path.exists('tools/kitchen/seo_kitchen_links.py'):
    _m = _iu.module_from_spec(_spec); _spec.loader.exec_module(_m)
    for path, text in _m.build(recipes, TL):
        write(path, text)

print(('would change' if CHECK else 'changed'), len(changed), 'files')
for c in changed[:20]: print(' ', c)
if CHECK and changed: sys.exit(1)
