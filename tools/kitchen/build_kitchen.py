#!/usr/bin/env python3
"""Build Kidney Kitchen pages (landing, recipe pages, grocery list) + assets/kidney-kitchen-data.js.
Head/footer template is borrowed from a current guide so theme modes, nav and fonts match the site.
Usage: python3 tools/kitchen/build_kitchen.py   (run from the repo root)"""
import json, re, glob, html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import allergen_scan
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
TEMPLATE = 'tools/kitchen/page_template.html'
PRICES = os.environ.get('KK_PRICES', 'tools/kitchen/da_prices_2026-12-18.json')
PUB = '2026-12-20T06:00:00+08:00'
E = html.escape

recipes = {}
for f in sorted(glob.glob('tools/kitchen/recipes/*.json')):
    r = json.load(open(f)); recipes[r['slug']] = r
# Permanent recipe numbers (William, Dec 20 2026): assigned in the order recipes were added; never reused or renumbered.
NUMF = 'tools/kitchen/recipe_numbers.json'
_nums = json.load(open(NUMF))
_nn = _nums['numbers']
for _s in sorted(recipes, key=lambda s: os.path.getmtime(f'tools/kitchen/recipes/{s}.json')):
    if _s not in _nn: _nn[_s] = max(_nn.values(), default=0) + 1
assert len(set(_nn.values())) == len(_nn), 'duplicate recipe numbers'
json.dump(_nums, open(NUMF, 'w'), indent=1)
for _s, _r in recipes.items(): _r['no'] = _nn[_s]
NO = lambda r: f'No. {r["no"]:03d}'
KNOWN_FREE = {'agar_dry', 'fruit_cocktail', 'pineapple_canned', 'watermelon', 'pineapple', 'mango', 'cucumber', 'turmeric', 'pomelo', 'cocoa', 'yeast', 'arrowroot_flour', 'sayote', 'ginger', 'onion', 'garlic', 'oil', 'malunggay', 'black_pepper', 'water', 'baguio_beans', 'chili',
              'herbs_fresh', 'sugar', 'calamansi', 'green_onion', 'rcm3498', 'rice_ck',
              'tamarind', 'labanos', 'sitaw', 'tomato', 'kangkong', 'rice_raw', 'malagkit', 'vinegar', 'spices_dried', 'bay_leaf', 'salt',
              'carrot', 'peas', 'cabbage', 'bihon', 'talong', 'ampalaya', 'pechay',
              'coconut_meat', 'coconut_milk', 'coconut_cream', 'annatto', 'lemongrass', 'cornstarch', 'upo', 'okra', 'cucumber', 'singkamas', 'lettuce',
              'brown_sugar', 'apple', 'lemon', 'bell_pepper', 'zucchini', 'mushroom', 'togue', 'napa', 'spinach', 'kalabasa', 'potato', 'corn', 'sago',
              'honey', 'paprika', 'spices_dried', 'herbs_fresh', 'kamote', 'saba', 'mango', 'pineapple', 'banana', 'tomato_paste', 'chickpeas', 'lentils_ck', 'monggo_dry', 'pako', 'lato', 'tomatoes_nsa', 'baking_powder', 'bamboo', 'broccoli', 'cauliflower', 'tortilla_corn', 'shiitake', 'guava', 'talbos_kamote', 'alugbati', 'saluyot', 'langka', 'green_papaya', 'cassava', 'napa', 'celery', 'ube', 'gabi', 'tomato_sauce', 'coconut_water', 'sotanghon', 'oats', 'raisins'}
# Allergen and diet tags per food key. Allergens: shellfish, fish, egg, peanut, tree_nut, soy, wheat, dairy, sesame.
# Animal sources drive diets: pork, poultry, beef, fish, shellfish, egg, dairy. Halal also excludes alcohol.
TAGS = {'oats': ['wheat'], 'cream': ['dairy'], 'tofu_silken': ['soy'], 'grouper': ['fish'], 'mayo_light': ['egg'], 'chicken': ['poultry'], 'chicken_breast': ['poultry'], 'chicken_thigh': ['poultry'], 'ground_pork': ['pork'],
        'patis': ['fish'], 'galunggong': ['fish'], 'bagoong': ['shellfish'], 'shrimp': ['shellfish'], 'egg': ['egg'],
        'toyo': ['soy', 'wheat'], 'toyo_low': ['soy', 'wheat'], 'misua': ['wheat'], 'canton': ['wheat', 'egg'],
        'tokwa': ['soy'], 'mirin': ['alcohol'], 'wine': ['alcohol'], 'rcmskyflakes-sg': ['wheat'], 'chicken_liver': ['poultry', 'organ'], 'chicken_gizzard': ['poultry', 'organ'],
        'beef': ['beef'], 'pork': ['pork'], 'tilapia': ['fish'], 'bangus': ['fish'], 'tofu': ['soy'], 'egg_white': ['egg'], 'tuna': ['fish'], 'mackerel': ['fish'], 'cod': ['fish'], 'salmon': ['fish'], 'squid': ['shellfish'], 'crab': ['shellfish'], 'pompano': ['fish'], 'mahimahi': ['fish'], 'scallops': ['shellfish'],
        'flour': ['wheat'], 'spaghetti': ['wheat'], 'couscous_ck': ['wheat'], 'pita': ['wheat'], 'tortilla_flour': ['wheat'], 'wrappers': ['wheat', 'egg'],
        'bread_crumbs': ['wheat'], 'pandesal': ['wheat'], 'bread_white': ['wheat'], 'bread_wheat': ['wheat'], 'macaroni': ['wheat'],
        'yogurt': ['dairy'], 'shrimp': ['shellfish'], 'milk': ['dairy'], 'evap': ['dairy'], 'butter_unsalted': ['dairy'], 'butter': ['dairy'], 'ghee': ['dairy'], 'cheddar': ['dairy'],
        'peanut_butter': ['peanut'], 'peanuts': ['peanut'], 'sesame_seeds': ['sesame'], 'tahini': ['sesame'], 'turkey': ['poultry'], 'egg_yolk': ['egg'], 'mayonnaise': ['egg'], 'parmesan': ['dairy'], 'pine_nuts': ['tree_nut'], 'soba_ck': ['wheat'], 'miso': ['soy'], 'walnuts': ['tree_nut'], 'cheese_process': ['dairy'], 'evap': ['dairy']}
for r in recipes.values():
    items = r['ingredients'] + [i for v in (r.get('plate_extra') or {}).values() for i in v]
    unknown = [i['food'] for i in items if i['food'] not in TAGS and i['food'] not in KNOWN_FREE]
    assert not unknown, (r['slug'], 'tag these foods', unknown)
    r['tags'] = sorted({t for i in items for t in TAGS.get(i['food'], [])}
                       # an optional ingredient named in a label ("sesame or cooking oil") still counts for the nut and seed allergies
                       | {t for i in items for t in allergen_scan.found(i.get('label', '')) if t in ('sesame', 'peanut', 'tree_nut')})
    # allergens each swap brings in (Dec 20 2026): the page offers a swap only when it holds none of the reader's allergies
    r['swap_has'] = {k: sorted(allergen_scan.found(v)) for k, v in (r.get('swaps_for') or {}).items()}

# Regional price keys with DA daily overrides in NCR. Value: (price key, note shown in the grocery list).
MARKET_FOOD = {'cucumber': ('cucumber', None), 'upo': ('upo', None), 'rcm3498': ('patola', None), 'okra': ('okra', None), 'kangkong': ('kangkong', None),
            'malunggay': ('malunggay', None), 'green_onion': ('onion_leaves', None), 'labanos': ('labanos', None), 'singkamas': ('singkamas', None),
            'kamote': ('kamote', None), 'peanuts': ('peanut_raw', 'raw shelled peanut price'), 'apple': ('apple_red', None), 'pineapple': ('pineapple', None),
            'guava': ('guava', None), 'chicken_liver': ('chicken_liver', None), 'chicken_gizzard': ('chicken_gizzard', None), 'squid': ('squid', None),
            'green_papaya': ('green_papaya', None),
            'rice_raw': ('rice_local_wellmilled', None), 'malagkit': ('rice_local_glutinous', None)}
# Fill DA prices for foods the generators left unpriced (DA NCR list items only; dried chili and corn on the cob are not matched).
def _fill_price(i):
    if i.get('price'): return
    f, l = i['food'], (i.get('label') or '').lower()
    if f == 'bell_pepper':
        i['price'] = 'bell_pepper_avg' if ('green' in l and 'red' in l) else ('bell_pepper_green' if 'green' in l else 'bell_pepper_red')
    elif f == 'chili' and not re.search(r'dried|flake', l):
        i['price'] = 'chili_green_local' if re.search(r'green|haba|pansigang', l) else 'chili_red_local'
    elif f == 'broccoli': i['price'] = 'broccoli_local'
    elif f == 'lettuce': i['price'] = 'lettuce_green_ice'
    elif f == 'brown_sugar': i['price'] = 'sugar_brown'
    elif f == 'cauliflower': i['price'] = 'cauliflower'
    elif f == 'rice_raw' and 'flour' in l: return
    # Use matching retail cuts for boneless breast, ground chicken and peeled shrimp.
    elif f in MARKET_FOOD: i['price'], note = MARKET_FOOD[f]; (note and i.setdefault('price_note', note))
# USDA SR28 FOOD_DES.txt, Refuse % for raw produce (outer leaves, peel, stems, etc.).
# https://www.ars.usda.gov/ARSUserFiles/80400525/Data/SR/SR28/dnload/sr28asc.zip
# Keep purchase weights separate from edible quantities used for nutrition.
TRIM = {'cabbage': 20, 'carrot': 11, 'green_onion': 4, 'garlic': 13, 'ginger': 7,
        'onion': 10, 'tomato': 9, 'pechay': 12, 'bell_pepper': 18, 'ampalaya': 17,
        'okra': 14, 'labanos': 21, 'talong': 19, 'zucchini': 5, 'baguio_beans': 12,
        'upo': 30, 'rcm3498': 27, 'sayote': 1, 'cucumber': 3, 'kalabasa': 29}
# Grams used per purchased unit. Buko water and meat come from the same fruit.
UNITS = {
    'Buko (young coconut)': (280, 'one buko pack for 240 g water and 40 g meat'),
    'Pako (fern)': (200, 'assumes one pack yields 200 g of pako tips'),
    'Pita bread': (60, 'two wraps from a six-piece pack'),
    'Soba noodles': (150, 'one 100 g frozen soba portion per 150 g cooked'),
}
def purchase_basis(i):
    label = i.get('buy_label')
    if label in UNITS:
        i['per_piece'], i['price_note'] = UNITS[label]
    elif i['food'] == 'couscous_ck':
        i.update(buy_factor=217/560, price_note='about 217 g dry couscous for 560 g cooked')
    elif i['food'] in TRIM and not i.get('refuse'):
        i['buy_factor'] = 100 / (100 - TRIM[i['food']])

for r in recipes.values():
    for i in r['ingredients'] + [i for v in (r.get('plate_extra') or {}).values() for i in v]:
        _fill_price(i)
        purchase_basis(i)
V = '20261220wl'
da = json.load(open(PRICES))
psa = json.load(open('tools/kitchen/psa_retail_2026-11.json'))
da['prices']['bell_pepper_avg'] = round((da['prices']['bell_pepper_green'] + da['prices']['bell_pepper_red']) / 2, 2)
# Rice swaps (Dec 20 2026, William: couscous, konjac rice, corn grits, cauliflower rice, red/brown/black rice, adlai,
# sorghum, millet). Values come from assets/ckd-foods.js (USDA SR Legacy or Japan MEXT 2020, named per food).
# basis 'same' = same weight as the recipe's cooked rice; 'dry' = the dry weight of rice in that cup (raw_per_cooked).
RICE_SWAPS = [
    dict(key='white', buy='Rice', cook='Cook as usual.', food='rice_ck', basis='same', name='White rice', src='USDA', note='The rice our recipes are built on.'),
    dict(key='brown', buy='Brown rice', cook='Rinse, then cook like white rice with more water and a longer simmer, or follow the pack.', food='brown_rice_ck', basis='same', name='Brown rice', src='USDA',
         note='Whole grain, so more fiber, but about 2.5 times the potassium and phosphorus of white rice. Much of the phosphorus is phytate, which the gut absorbs less, yet the potassium counts in full.'),
    dict(key='red', buy='Red rice', cook='Rinse and soak 30 minutes, then cook like brown rice, or follow the pack.', food='rice_red_ck', basis='same', name='Red rice', src='MEXT',
         note='Whole grain with the most fiber here, but about 3.5 times the potassium and phosphorus of white rice. Fine for many people before dialysis; on dialysis or with high potassium or phosphorus, ask first or mix it half and half with white rice.'),
    dict(key='black', buy='Black rice', cook='Rinse and soak 30 minutes, then cook like brown rice, or follow the pack.', food='rice_black_ck', basis='same', name='Black rice', src='MEXT',
         note='Like red rice: whole grain, high fiber, about 3.5 times the potassium and phosphorus of white rice. Not the same as pirurutong, which is glutinous.'),
    dict(key='adlai', buy='Adlai', cook='Rinse, then simmer in plenty of water until tender and drain, or follow the pack.', food='adlai_dry', basis='dry', name='Adlai', src='MEXT',
         note='Polished adlai (Job\'s tears) is low in potassium and phosphorus in the Japan food tables, with more protein than rice. We found no Philippine record, and local adlai may differ. Counted by dry weight.'),
    dict(key='sorghum', buy='Sorghum', cook='Soak overnight, then simmer in plenty of water until tender and drain.', food='sorghum_dry', basis='dry', name='Sorghum', src='USDA',
         note='The USDA record is whole-grain sorghum: about 3.7 times the potassium and 2.4 times the phosphorus of white rice, the highest potassium here. Counted by dry weight.'),
    dict(key='millet', buy='Millet', cook='Rinse, then simmer covered until the water is absorbed and the grains are fluffy.', food='millet_ck', basis='same', name='Millet', src='USDA',
         note='About twice the potassium and phosphorus of white rice, with a little more protein and fiber.'),
    dict(key='corn', buy='Corn grits (bigas mais)', cook='Rinse and cook like rice with a little more water.', food='corn_grits_dry', basis='dry', name='Corn grits (bigas mais)', src='USDA',
         note='Cooked like rice. A little more potassium than white rice, similar phosphorus, more fiber. Counted by dry weight.'),
    dict(key='couscous', buy='Couscous', cook='Pour boiling water over, cover 5 minutes, then fluff with a fork.', food='couscous_ck', basis='same', name='Couscous', src='USDA',
         note='Lower in phosphorus than white rice, a little higher in potassium, and fewer calories. Made from wheat, so it has gluten.'),
    dict(key='cauliflower', buy='Cauliflower', cook='Grate or pulse into rice-size bits, then steam or stir-fry 5 minutes.', food='cauliflower_ck', basis='same', name='Cauliflower rice', src='USDA',
         note='Far fewer calories and carbohydrate, which helps blood sugar and weight, but about 4 times the potassium of white rice. Not a good trade if you need more calories or your potassium runs high.'),
    dict(key='konjac', buy='Konjac rice', cook='Rinse well under running water, then heat in a dry pan 3 minutes.', food='konjac_rice', basis='same', name='Konjac rice', src='MEXT',
         note='Almost no calories, protein, potassium or phosphorus: mostly water and fiber. It helps blood sugar and weight, but on dialysis or with a poor appetite it can leave the meal short of energy. Brands differ, so check the pack for sodium.'),
]
# Renal shake (oral nutrition supplement) swaps (Dec 20 2026, William: "renal ONS substitutions in some recipes", plan
# https://claude.ai/artifact/LNv3EPpCn2w4PsYHjPn3kc). No brand names on the page. Both products are registered with
# FDA Philippines as foods for special medical purposes and sold in the Philippines as 237 mL vanilla drinks (Abbott PH
# product pages give 19.1 g and 10.6 g protein per 237 mL). Nutrient values per 100 mL are Abbott's published tables for
# the same 237 mL formulas (US pages, checked Dec 20 2026), whose protein matches the PH pages. Prices: Southstar Drug
# online listing, Dec 20 2026 (its terms were cleared for Drug Reference prices). Off by default; the type follows the plate.
def _per100(pack):
    return {k: round(v * 100 / 237, 3) for k, v in pack.items()}
ONS_SWAPS = [
    dict(key='hd', food='renal_shake_hd', plate='hd', name='Renal shake, dialysis type', short='dialysis-type renal shake',
         label='renal shake, dialysis type (higher protein)', buy='Renal shake, dialysis type (237 mL pack)', price=265.0,
         per100=_per100(dict(kcal=420, protein=19, fat=23, carb=38, sodium=250, potassium=225, phosphorus=170, satfat=2, fiber=6, sugar=8.4, chol=7)),
         pack=dict(kcal=420, protein=19, sodium=250, potassium=225, phosphorus=170, water=172),
         src='Maker\'s published nutrient table for its 237 mL dialysis-type renal drink (protein 19 g; the Philippine product page gives 19.1 g)',
         url='https://www.nepro.com/products/vanilla-bottle', ph='https://www.ph.abbott/products/nutrition/list-of-products/neprohp.html'),
    dict(key='nd', food='renal_shake_nd', plate='nd', name='Renal shake, not-on-dialysis type', short='not-on-dialysis renal shake',
         label='renal shake, not-on-dialysis type (lower protein)', buy='Renal shake, not-on-dialysis type (237 mL pack)', price=239.0,
         per100=_per100(dict(kcal=420, protein=10.6, fat=23, carb=46, sodium=190, potassium=250, phosphorus=170, satfat=2, fiber=6, sugar=14.8, chol=5.8)),
         pack=dict(kcal=420, protein=10.6, sodium=190, potassium=250, phosphorus=170, water=172),
         src='Maker\'s published nutrient table for its 237 mL lower-protein renal drink (protein 10.6 g, the same as the Philippine product page)',
         url='https://www.abbottnutrition.com/our-products/suplena-with-carbsteady', ph='https://www.ph.abbott/products/nutrition/list-of-products/neprolp.html'),
]
ONS_PRICE_SRC = 'Southstar Drug online listing, checked Dec 20 2026'
for _S in ONS_SWAPS: TAGS[_S['food']] = ['dairy', 'soy']  # milk protein, caseinate, soy lecithin on both labels
# Which recipes take a shake, and how. repl = (food, mL of it the shake replaces); water = mL of cooking water to hold back
# so the dish keeps the same total liquid (and the same fluid count). Cold or gently warmed dishes only (Tier A).
ONS_RECIPES = {
    'overnight-oats-apple-cinnamon': dict(repl=[('milk', 240)], how='Use 1 pack (237 mL) of renal shake instead of the fresh milk. Stir it in cold; no cooking needed.', share='a quarter of a pack in each jar'),
    'knickerbocker-light': dict(repl=[('milk', 240)], how='Use 1 pack (237 mL) of renal shake, well chilled, instead of the fresh milk. Skip the sugar if the shake is sweet enough for you.', share='a quarter of a pack in each glass'),
    'champorado-light': dict(repl=[('evap', 60)], water=177, how='Cook the porridge with 177 mL (about 3/4 cup) less water. Take the pot off the heat, let it stop bubbling, then stir in 1 pack (237 mL) of renal shake instead of the evaporated milk. Do not boil it.', share='a quarter of a pack in each bowl'),
}
for _slug, _c in ONS_RECIPES.items():
    if _slug in recipes: recipes[_slug]['ons'] = dict(_c, ml=_c.get('ml', 237))
data = {'riceSwaps': RICE_SWAPS, 'onsSwaps': ONS_SWAPS, 'onsPriceSrc': ONS_PRICE_SRC, 'tags': TAGS, 'recipes': recipes, 'prices': da['prices'], 'priceSource': da['source'], 'priceUrl': da['url'],
        'priceWeek': da.get('date', da['source']), 'v': V,
        'psa': {'source': psa['source'], 'url': psa['url'], 'month': psa['month'], 'regions': psa['regions'], 'national': psa.get('national', {})},
        'landers': json.load(open('tools/kitchen/landers_prices_2026-12-20.json'))}
shelf = data['landers']['by_label']
shelf['Chicken breast'] = shelf['Chicken breast (boneless)']
shelf.update(json.load(open('tools/kitchen/supplemental_prices_2026-12-20.json')))
for _S in ONS_SWAPS: shelf[_S['buy']] = {'name': '237 mL pack, ' + ONS_PRICE_SRC, 'price': _S['price'], 'qty': 1, 'unit': 'pc', 'per': _S['price'], 'url': 'https://southstardrug.com.ph/'}
open('assets/kidney-kitchen-data.js', 'w').write('/* GENERATED by tools/kitchen/build_kitchen.py from tools/kitchen/recipes/*.json and the DA NCR price sheet. Do not edit. */\nwindow.RCMKitchenData=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')

tpl = open(TEMPLATE).read()
head = tpl[:tpl.find('</head>')]
head = re.sub(r'<style id="planner-css">.*?</style>', '', head, flags=re.S)
head = re.sub(r'\s*<script type="application/ld\+json" id="rcm-crumbs-ld">.*?</script>', '', head, flags=re.S)
head = re.sub(r'<title>.*?</title>.*?<script type="application/ld\+json">.*?</script>', '@@META@@', head, flags=re.S)
body0 = tpl[tpl.find('<body'):]
header = body0[:body0.find('</header>') + 9]
footer = '<footer class="guide-footer">\n<div class="footer-inner">\n<p class="rcm-attrib">© 2026 <a href="https://renalcarematters.com">renalcarematters.com</a> · <a href="/terms">Terms of use</a></p>\n</div>\n</footer>'
SCRIPTS = ('<script src="/assets/ckd-nutrition-core.js?v=11" defer></script>\n<script src="/assets/ckd-foods.js?v=8" defer></script>\n<script src="/assets/ckd-filipino.js?v=2" defer></script>\n'
           f'<script src="/assets/kidney-kitchen-data.js?v={V}" defer></script>\n<script src="/assets/kidney-kitchen.js?v={V}-fit1" defer></script>\n<script src="/assets/share-buttons.js" defer></script>\n<script defer src="/assets/rcm-tool-report.js?v=2"></script>\n'
           '<script src="../assets/guide-rail.fda2183cea.js" defer></script>')

def meta(title, desc, path, og, alt, ld, og_title=None):
    url = 'https://renalcarematters.com' + path
    return (f'<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{E(title)}</title>\n'
            f'<meta name="description" content="{E(desc)}">\n<link rel="canonical" href="{url}">\n'
            f'<meta property="og:title" content="{E(og_title or title)}">\n<meta property="og:description" content="{E(desc)}">\n<meta property="og:url" content="{url}">\n'
            f'<meta property="og:site_name" content="Renal Care Matters">\n<meta property="og:type" content="website">\n<meta property="article:published_time" content="{PUB}">\n'
            f'<meta property="og:locale" content="en_PH">\n<meta property="og:image" content="https://renalcarematters.com/images/og/{og}">\n'
            f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="{E(alt)}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="https://renalcarematters.com/images/og/{og}">\n'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n<link rel="stylesheet" href="/assets/kidney-kitchen.css?v={V}-fit1">')

def crumbs(extra=''):
    return ('<nav class="rcm-crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span>'
            '<a href="/kidney-kitchen/">Kidney Kitchen</a>' + extra + '</nav>')

def hero_fig(img, alt, w, h, eager=True):
    return (f'<figure class="hero-figure"><div class="hero-vignette"><picture><source srcset="/images/kitchen/{img}-800.webp 800w, /images/kitchen/{img}.webp {w}w" sizes="(max-width: 900px) 100vw, 860px" type="image/webp">'
            f'<img src="/images/kitchen/{img}.webp" alt="{E(alt)}" width="{w}" height="{h}" {"fetchpriority=\"high\" loading=\"eager\"" if eager else "loading=\"lazy\""} decoding="async"></picture></div></figure>')

TOOLNOTE = ('<aside class="rcm-tool-note kk-noprint" data-tool="Kidney Kitchen" aria-label="About this tool">'
            '<p><strong>About this tool.</strong> Built in clinical practice and shared free by Renal Care Matters. Labels and plate checks are estimates computed from food tables and your profile; every target must be individualized. Kidney Kitchen supports, and does not replace, the advice of your own doctor, nephrologist and dietitian.</p>'
            '<p class="rcm-report-line">Something wrong or not working? <a class="rcm-report" href="/review#improve">Report a bug or problem</a>. Tell us the recipe, what you expected and what happened, and leave out names and other personal details.</p></aside>')
APPEAR = ('<div class="float-controls no-print"><button id="darkToggle" class="float-btn" type="button" aria-label="Appearance: theme and text size" title="Appearance">'
          '<span class="float-tooltip">Appearance</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button></div>')


MLAB = {'Steam': 'Steamed', 'Simmer': 'Simmered or poached', 'Braise': 'Braised', 'Stir-fry': 'Stir-fried', 'Bake': 'Baked', 'Gentle pan': 'Gentle pan, low heat', 'Air fry': 'Air fryer, with care', 'No-cook': 'No cooking'}
def mslug(m): return m.lower().replace(' ', '-')
AIRFRY_NOTE = ('<p class="kk-note"><b>Air fryer option, with care:</b> you can use an air fryer instead of the oven. Cook in one layer at 160 to 180°C '
               'and start checking 5 to 10 minutes before the oven time. Chicken is done at 74°C (165°F) in the thickest part. Stop at light golden: '
               'no dark brown edges and no char. <a href="/kidney-kitchen/#cooking">Why these limits</a></p>')


def page(path_out, title, desc, path, og, alt, ld, hero, main, related, og_title=None):
    crumbs_ld = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://renalcarematters.com/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Kidney Kitchen', 'item': 'https://renalcarematters.com/kidney-kitchen/'}]
    if path != '/kidney-kitchen/': crumbs_ld.append({'@type': 'ListItem', 'position': 3, 'name': title.split(' | ')[0].replace(' for CKD and Dialysis', ''), 'item': 'https://renalcarematters.com' + path})
    bl = '\n<script type="application/ld+json" id="rcm-crumbs-ld">' + json.dumps({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': crumbs_ld}, ensure_ascii=False) + '</script>'
    out = (head.replace('@@META@@', meta(title, desc, path, og, alt, ld, og_title) + bl) + '</head>\n' + header + '\n' + hero + '\n' + (main if path == '/kidney-kitchen/' or 'data-kk-landing' in main else re.sub(r'(<main\b[^>]*>)', lambda m: m.group(1) + drawer_html(True), main, count=1)).replace('</main>', TOOLNOTE + '</main>', 1) + '\n' + related + '\n' + footer + '\n' + APPEAR + '\n' + SCRIPTS + '\n</body>\n</html>\n')
    os.makedirs(os.path.dirname(path_out), exist_ok=True); open(path_out, 'w').write(out)
    print('wrote', path_out, len(out))

PHILFCT = ('Department of Science and Technology, Food and Nutrition Research Institute. (n.d.). <i>Philippine Food Composition Table: Sponge gourd, fruit (patola), report 3498</i>.', 'https://i.fnri.dost.gov.ph/fct/library/report/3498')
REFS = [
    ('U.S. Department of Agriculture, Agricultural Research Service. (2018). <i>FoodData Central: SR Legacy</i>.', 'https://fdc.nal.usda.gov/'),
    ('Ikizler, T. A., et al. (2020). KDOQI clinical practice guideline for nutrition in CKD: 2020 update. <i>American Journal of Kidney Diseases, 76</i>(3 Suppl 1), S1–S107.', 'https://doi.org/10.1053/j.ajkd.2020.05.006'),
    ('Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. (2024). KDIGO 2024 clinical practice guideline for the evaluation and management of chronic kidney disease. <i>Kidney International, 105</i>(4S), S117–S314.', 'https://doi.org/10.1016/j.kint.2023.10.018'),
    ('Department of Agriculture, Bantay Presyo. (2026). <i>Daily Price Index, National Capital Region, December 18, 2026</i>.', da['url']),
    ('Philippine Statistics Authority. (2026). <i>Retail prices of agricultural commodities by geolocation, commodity, year and period</i> (OpenSTAT, 2018-based, November 2026).', psa['url']),
    ('Landers Superstore. (2026). <i>Online store product prices</i> (members\' prices, retrieved December 20, 2026).', 'https://www.landers.ph/'),
    ('Food and Drug Administration Philippines. (2023). <i>FDA Circular No. 2023-009: Nutrition labeling reference values (PDRI 2015)</i>.', 'https://www.fda.gov.ph/'),
    ('Inker, L. A., et al. (2021). New creatinine- and cystatin C–based equations to estimate GFR without race. <i>New England Journal of Medicine, 385</i>(19), 1737–1749.', 'https://doi.org/10.1056/NEJMoa2102953'),
]
REFS_PROT = [
    ('Lew, Q.-L. J., et al. (2017). Red meat intake and risk of ESRD. <i>Journal of the American Society of Nephrology, 28</i>(1), 304–312.', 'https://doi.org/10.1681/ASN.2016030248'),
    ('Kalantar-Zadeh, K., et al. (2010). Understanding sources of dietary phosphorus in the treatment of patients with chronic kidney disease. <i>Clinical Journal of the American Society of Nephrology, 5</i>(3), 519–530.', 'https://doi.org/10.2215/CJN.06080809'),
    ('Moe, S. M., et al. (2011). Vegetarian compared with meat dietary protein source and phosphorus homeostasis in chronic kidney disease. <i>Clinical Journal of the American Society of Nephrology, 6</i>(2), 257–264.', 'https://doi.org/10.2215/CJN.05040610'),
    ('St-Jules, D. E., et al. (2016). Reexamining the phosphorus-protein dilemma: Does phosphorus restriction compromise protein status? <i>Journal of Renal Nutrition, 26</i>(3), 136–140.', 'https://doi.org/10.1053/j.jrn.2015.12.004'),
    ('St-Jules, D. E., et al. (2017). Examining the proportion of dietary phosphorus from plants, animals, and food additives excreted in urine. <i>Journal of Renal Nutrition, 27</i>(2), 78–83.', 'https://doi.org/10.1053/j.jrn.2016.09.003'),
    ('Stone, M. S., Martyn, L., &amp; Weaver, C. M. (2016). Potassium intake, bioavailability, hypertension, and glucose control. <i>Nutrients, 8</i>(7), 444.', 'https://doi.org/10.3390/nu8070444'),
    ('Ceccanti, C., et al. (2022). Potassium bioaccessibility in uncooked and cooked plant foods: Results from a static in vitro digestion methodology. <i>Toxins, 14</i>(10), 668.', 'https://doi.org/10.3390/toxins14100668'),
    ('Lucko, A. M., et al. (2018). Percentage of ingested sodium excreted in 24-hour urine collections: A systematic review and meta-analysis. <i>Journal of Clinical Hypertension, 20</i>(9), 1220–1229.', 'https://doi.org/10.1111/jch.13353'),
    ('Craddock, J. C., et al. (2021). Limitations with the Digestible Indispensable Amino Acid Score (DIAAS) with special attention to plant-based diets: A review. <i>Current Nutrition Reports, 10</i>(1), 93–98.', 'https://doi.org/10.1007/s13668-020-00348-8'),
    ('Huang, S., et al. (2018). Amino acid concentration of high protein food products and an overview of the current methods used to determine protein quality. <i>Critical Reviews in Food Science and Nutrition, 58</i>(15), 2673–2678.', 'https://doi.org/10.1080/10408398.2017.1396202'),
    ('Sansano, M., et al. (2015). Effect of pretreatments and air-frying, a novel technology, on acrylamide generation in fried potatoes. <i>Journal of Food Science, 80</i>(5), T1120–T1128.', 'https://doi.org/10.1111/1750-3841.12843'),
    ('Navruz-Varlı, S., &amp; Mortaş, H. (2024). Acrylamide formation in air-fried versus deep and oven-fried potatoes. <i>Frontiers in Nutrition, 10</i>, 1297069.', 'https://doi.org/10.3389/fnut.2023.1297069'),
    ('Picq, C., et al. (2014). Effects of water soaking and/or sodium polystyrene sulfonate addition on potassium content of foods. <i>International Journal of Food Sciences and Nutrition, 65</i>(6), 673–677.', 'https://doi.org/10.3109/09637486.2014.908172'),
    ('León, J. B., Sullivan, C. M., &amp; Sehgal, A. R. (2013). The prevalence of phosphorus-containing food additives in top-selling foods in grocery stores. <i>Journal of Renal Nutrition, 23</i>(4), 265–270.', 'https://doi.org/10.1053/j.jrn.2012.12.003'),
    ('Uribarri, J., et al. (2010). Advanced glycation end products in foods and a practical guide to their reduction in the diet. <i>Journal of the American Dietetic Association, 110</i>(6), 911–916.', 'https://doi.org/10.1016/j.jada.2010.03.018'),
]
# Related site guides, matched by topic, rotated a few at a time in the browser (William, Dec 20 2026).
RELG = {
    'cooking-oils-fats-guide': ('Cooking oils and fats', 'Which oils to keep, which to limit, and how much per day.'),
    'plant-milk-kidney-disease': ('Plant milks and kidney disease', 'Soy, oat, almond and rice milks compared for potassium, phosphorus and additives.'),
    'vinegar-acv-guide': ('Vinegar and apple cider vinegar', 'Benefits, risks and kidney precautions.'),
    'rice-ckd': ('White vs brown rice in CKD', 'Cooked portions compared for potassium and phosphorus.'),
    'sodium-salt-reduction-ckd': ('Cutting salt and sodium', 'Patis, toyo and salt: practical ways to use less.'),
    'phosphorus-ckd': ('Phosphorus in CKD', 'Natural vs added phosphate, and where it hides.'),
    'potassium-hyperkalemia-ckd': ('Potassium and high potassium', 'Which vegetables and fruits to watch, and how to cook them.'),
    'plant-forward-renal-diet': ('A plant-forward kidney plate', 'More tofu, beans and vegetables, within your limits.'),
    'fiber-patient-education': ('Fiber and kidney health', 'Food sources and practical tips.'),
    'sugar-control-kidney-disease': ('Blood sugar and your kidneys', 'Sweets, merienda and the glycemic-renal cycle.'),
    'cholesterol-diet-guide': ('Cholesterol and the Filipino diet', 'Eggs, coconut and what your lipid panel says.'),
    'gout-uric-acid': ('Gout and uric acid', 'Seafood, flares and prevention.'),
    'filipino-kidney-foods': ('Filipino food database for CKD', 'Nutrients and serving sizes for local foods.'),
    'nutrition-labels-ckd': ('Reading nutrition labels', 'Spot sodium and phosphate additives on packs and cans.'),
    'meal-prep-fastfood-ckd': ('Meal prep and fast food', 'Cook once, eat well all week, and order smarter.'),
    'fluid-management-dialysis': ('Fluid between dialysis sessions', 'Soups and sauces count toward your fluid.'),
    'food-kidney-toxins': ('Food and kidney toxins', 'Star fruit, herbal teas and other foods to avoid.'),
    'filipino-diabetic-diet': ('Eating smart with diabetes', 'A Filipino food guide for blood sugar.'),
    'filipino-food-comparison': ('Compare Filipino foods for CKD', 'Potassium, phosphorus, sodium and protein for two servings side by side.'),
    'nutrition-kidney-patients': ('Nutrition for kidney patients', 'Stage-by-stage limits with palengke ingredients.'),
    'kain-pa-rin': ('Kain pa rin: eating well with CKD', 'A Filipino nutrition guide for everyday meals.'),
    'eating-on-dialysis': ('Eating on dialysis', 'What the evidence says about protein, potassium and fluid once you start.'),
    'dialysis-not-a-free-pass': ('Dialysis is not a free pass', 'How to eat after you start dialysis.'),
    'ketoanalogue-supplementation': ('Ketoanalogues: when they help', 'Indications, diet first, and calcium checks.'),
    'hold-ketoanalogue-until-nephrology-review': ('Hold the ketoanalogue until you see a nephrologist', 'Set the food plan before the tablets.'),
    'low-carb-diet-kidney': ('Low-carb and keto for your kidneys', 'Weight, diabetes and kidney safety.'),
    'ketogenic-chrononutrition-ckd': ('Ketogenic diets and meal timing in CKD', 'What human studies show so far.'),
    'gdm-nutrition-nephrology': ('Gestational diabetes meal planning', 'A nephrologist\'s guide to eating in pregnancy.'),
    'surviving-fiestas-holidays-ckd': ('Surviving fiestas and the holidays', 'Noche Buena, reunions and the day after.'),
    'understanding-iron': ('Iron and your red cells', 'From plate to blood, and iron in CKD.'),
    'uremic-toxin-precursors': ('Uremic toxin precursors in food', 'Gut-made toxins and how diet changes them.'),
    'microbiome-probiotics-health': ('Your gut microbiome', 'Fiber, biotics and kidney toxins.'),
    'buko-juice-alkaline-water-ckd': ('Buko juice and alkaline water', 'Potassium in coconut water and what to drink instead.'),
    'caffeine-ckd': ('Coffee, tea and caffeine', 'What is safe to drink with kidney disease.'),
    'ckd-friendly-recipes': ('CKD-friendly Filipino recipes', 'Tinola, sinigang, paksiw and more, tagged by stage.'),
    'ckd-friendly-recipes-regional': ('Regional Philippine recipes for CKD', 'Kapampangan, Ilocano, Ilonggo, Cebuano and more.'),
}
def rel_guides(r):
    F = {i['food'] for i in r['ingredients']}
    sw = ' '.join(str(v) for v in (r.get('swaps_for') or {}).values()).lower()
    meal = str(r.get('meal', '')).lower()
    fl = (r.get('fluid') or {}).get('hd') or 0
    out = []
    def add(k, cond):
        if cond and k not in out: out.append(k)
    add('plant-milk-kidney-disease', F & {'milk', 'yogurt', 'coconut_milk'} or 'dairy' in sw or 'plant milk' in sw)
    add('vinegar-acv-guide', 'vinegar' in F)
    add('sodium-salt-reduction-ckd', F & {'patis', 'toyo_low', 'salt'})
    add('sugar-control-kidney-disease', 'merienda' in meal or 'dessert' in meal or F & {'brown_sugar'})
    add('rice-ckd', any(f.startswith('rice') for f in F) or r.get('side'))
    add('cholesterol-diet-guide', F & {'egg', 'coconut_milk', 'coconut_meat', 'shrimp'})
    add('gout-uric-acid', F & {'shrimp', 'tuna', 'bangus', 'tilapia', 'squid', 'crab', 'salmon', 'pompano', 'mahimahi', 'scallops'})
    add('plant-forward-renal-diet', F & {'tofu'} or 'vegetarian' in sw)
    add('potassium-hyperkalemia-ckd', F & {'tomato', 'malunggay', 'kangkong', 'pechay', 'sayote', 'talong', 'ampalaya', 'okra', 'bamboo', 'corn', 'peas'})
    add('fluid-management-dialysis', fl >= 100)
    add('phosphorus-ckd', F & {'egg', 'milk', 'yogurt', 'peanuts', 'peanut_butter'})
    add('cooking-oils-fats-guide', 'oil' in F)
    add('fiber-patient-education', F & {'cabbage', 'sitaw', 'baguio_beans', 'carrot', 'apple', 'togue'})
    add('surviving-fiestas-holidays-ckd', meal.startswith(('noche', 'media')))
    add('microbiome-probiotics-health', F & {'oats', 'chickpeas', 'lentils_ck', 'monggo_dry'})
    add('buko-juice-alkaline-water-ckd', F & {'coconut_water', 'coconut_meat'})
    add('caffeine-ckd', 'breakfast' in meal)
    # every Nutrition & Diet guide stays in the pool, so each one shows on some recipe pages each day (William, Dec 20 2026)
    for k in RELG:
        add(k, True)
    return out
def rel_html(keys, show=3, title='Related guides'):
    li = ''.join(f'<li{"" if n < show else " hidden"}><a href="/guides/{k}">{E(RELG[k][0])}</a><span>{E(RELG[k][1])}</span></li>' for n, k in enumerate(keys))
    return f'<section class="kk-sec kk-noprint" id="kk-related"><h2>{title}</h2><ul class="kk-rel" data-kk-rotate="{show}">{li}</ul></section>'

def refs_html(items):
    lis = ''.join(f'<li>{t} <a href="{u}" target="_blank" rel="noopener">{E(u)}</a></li>' for t, u in items)
    return (f'<section class="ref-section" style="max-width:860px;margin:8px auto 0;padding:0 32px;"><details class="ref-acc" style="border:1px solid var(--border);border-radius:12px;background:var(--white);overflow:hidden;">'
            f'<summary style="cursor:pointer;padding:15px 20px;font-family:Inter,system-ui,sans-serif;font-weight:600;font-size:15px;color:var(--text);display:flex;gap:10px;">References<span style="margin-left:auto;font-weight:500;font-size:12px;color:var(--text-muted);">{len(items)} sources</span></summary>'
            f'<ol style="margin:0;padding:4px 26px 18px 44px;font-size:13.5px;line-height:1.75;color:var(--text-mid);">{lis}</ol></details>'
            '<p style="font-size:13px;color:var(--text-muted);margin:12px 4px 0;">For general information only. These recipes support, and do not replace, advice from your doctor, nephrologist and dietitian.</p></section>')

def related(items):
    cards = ''.join(f'<a class="related-card" href="{h}"><div class="related-card-tag">{E(tag)}</div><div class="related-card-title">{E(t)}</div><div class="related-card-desc">{E(d)}</div></a>' for h, tag, t, d in items)
    return f'<div class="related-guides"><div class="container"><h2>Related</h2><div class="related-cards">{cards}</div></div></div>'
REL = [('/guides/calc-ckd-nutrition-rx', 'Tool', 'Nutrition Calculator & Meal Planner', 'Daily targets and a 7-day plan from the same profile.'),
       ('/guides/ckd-recipe-analyzer', 'Tool', 'Recipe Analyzer', 'Paste your own family recipe and check it.'),
       ('/guides/filipino-food-comparison', 'Guide', 'Compare Filipino Foods', 'Potassium, phosphorus and sodium side by side.'),
       ('/handouts/kidney-meal-plans-on-a-budget', 'Handout', 'Kidney Meal Plans on a Budget', 'Three daily plans priced from DA market data.'),
       ('/handouts/carinderia-pocket-guide', 'Handout', 'Carinderia Pocket Guide', 'What to order when you eat out.')]

PLANNED = []

TAGNAME = {'shellfish': 'shellfish', 'fish': 'fish', 'egg': 'egg', 'peanut': 'peanut', 'tree_nut': 'tree nuts', 'soy': 'soy',
           'wheat': 'wheat (gluten)', 'dairy': 'milk', 'sesame': 'sesame', 'pork': 'pork', 'poultry': 'chicken', 'beef': 'beef', 'alcohol': 'alcohol'}
ALLERGENS = ['shellfish', 'fish', 'egg', 'peanut', 'tree_nut', 'soy', 'wheat', 'dairy', 'sesame']
# Allergy filtering and allergy swaps paused on William's request (Dec 20 2026) until the new checks are reviewed.
ALLERGY_PAUSED = False  # re-enabled Dec 20 2026 (William, card) after test_allergy_filter.cjs passed
PAUSE_NOTE = ('<p class="kk-dflag swap kk-allergy-paused"><b>Allergy swaps are paused.</b> We are rechecking every swap against every allergy. '
              'The Contains line above lists the allergens we track. If you have a food allergy, check every package label and ask your doctor or dietitian before cooking this recipe.</p>')
LANDING_PAUSE = ('<p class="kk-dflag swap kk-allergy-paused"><b>Allergy filtering is paused.</b> We are rechecking every recipe and swap against every allergy, '
                 'so recipe cards will not filter or flag allergens for now. Each recipe page still lists the allergens it contains. Check every package label and ask your doctor or dietitian.</p>')
def diet_static(r):
    al = [t for t in r['tags'] if t in ALLERGENS]
    meat = [t for t in r['tags'] if t in ('pork', 'poultry', 'beef')]
    out = '<p><b>Contains:</b> ' + (', '.join(TAGNAME[t] for t in al) if al else 'none of the common allergens we track') + '.'
    if meat: out += ' <b>Meat:</b> ' + ', '.join(TAGNAME[t] for t in meat) + '.'
    haram = [t for t in r['tags'] if t in ('pork', 'alcohol')]
    if not haram: out += ' <b>Halal:</b> yes' + (', with halal-certified ' + ' and '.join(TAGNAME[t] for t in meat) if meat else '') + '.'
    elif (r.get('swaps_for') or {}).get('halal'): out += ' <b>Halal:</b> with the swap below.'
    else: out += ' <b>Halal:</b> no.'
    if any(i['food'] == 'oats' for i in r['ingredients']): out += ' Oats are counted with wheat (gluten): most oats share mills with wheat. Gluten-free labeled oats are the exception.'
    out += '</p><p class="kk-small">Tracked: shellfish, fish, egg, peanut, tree nuts, soy, wheat (gluten), milk and sesame. Check every package label too; recipes cannot rule out cross-contact.</p>'
    sw = r.get('swaps_for') or {}
    if ALLERGY_PAUSED: sw = {k: v for k, v in sw.items() if k not in ALLERGENS}
    def has(k):
        h = [TAGNAME[t] for t in r.get('swap_has', {}).get(k, []) if t in ALLERGENS and t != k]
        return f' <span class="kk-small">This swap contains {E(", ".join(h))}.</span>' if h else ''
    if sw: out += '<div class="kk-swaps">' + ''.join(f'<div data-swap="{k}"><b>{E(TAGNAME.get(k, k).capitalize())}</b>{E(v)}{has(k)}</div>' for k, v in sw.items()) + '</div>'
    if ALLERGY_PAUSED: out += PAUSE_NOTE
    return out

TEXNAME = {'soft': 'Soft and bite-sized (IDDSI 6)', 'minced': 'Minced and moist (IDDSI 5)', 'pureed': 'Pureed (IDDSI 4)'}
def ons_html(r):
    """Renal shake switch (filled in by kidney-kitchen.js: which type, disabled reasons, notes)."""
    if not r.get('ons'): return ''
    return ('<div class="kk-onsrow" id="kk-onsrow"><label class="kk-onsl"><input type="checkbox" id="kk-ons"> '
            '<span><b>Make it with a renal shake</b> <span class="kk-small" id="kk-onstype"></span></span></label>'
            '<p class="kk-small kk-cnote" id="kk-onsnote">Only if your doctor or dietitian has prescribed a renal shake (an oral nutrition supplement). '
            'Pick the <b>Pre-dialysis</b> or <b>Dialysis</b> plate to see the matching type.</p></div>')

def ons_section(r):
    """Static safety notes and sources for recipes that take a renal shake."""
    if not r.get('ons'): return ''
    o = r['ons']
    rows = ''.join(f'<div class="kk-onsc"><b>{E(S["name"])}, 237 mL pack</b><span>{S["pack"]["kcal"]} kcal · {S["pack"]["protein"]} g protein</span><span>Sodium {S["pack"]["sodium"]} mg · potassium {S["pack"]["potassium"]} mg · phosphorus {S["pack"]["phosphorus"]} mg</span><span>About ₱{S["price"]:.0f} a pack</span></div>' for S in ONS_SWAPS)
    src = '; '.join(f'<a href="{S["url"]}" target="_blank" rel="noopener">{E(S["src"])}</a> (<a href="{S["ph"]}" target="_blank" rel="noopener">Philippine product page</a>)' for S in ONS_SWAPS)
    return ('<section class="kk-sec" id="renal-shake"><h2>With a renal shake</h2>'
            f'<p><b>How:</b> {E(o["how"])} Each plate then has {E(o["share"])}.</p>'
            '<ol class="kk-onssafe">'
            '<li>Use a renal shake only if your doctor or dietitian told you to. This recipe helps you finish it; it does not decide whether you need one.</li>'
            '<li>There are two kinds. The higher-protein kind is for people on dialysis. The lower-protein kind is for kidney disease before dialysis. The wrong one can give you too much or too little protein, so the switch follows your plate.</li>'
            '<li>The shake in this dish counts toward your shakes for the day. It is not an extra one.</li>'
            '<li>It counts as fluid. The dish keeps the same amount of liquid as the plain recipe, so its fluid line does not change.</li>'
            '<li>If you take a phosphate binder with meals, take it with this dish too, unless your doctor says otherwise.</li>'
            '<li>If you have diabetes: the shake still has carbohydrate. Check your sugar as you usually do.</li>'
            '<li>Both shakes contain milk protein and soy. They are not for a milk or soy allergy, or a vegan diet. We could not confirm a halal mark, so the switch is off for a halal diet.</li>'
            '<li>Once opened, keep it covered in the fridge and use it within the time printed on the pack. Warm it gently; do not boil it.</li></ol>'
            f'<div class="kk-onsgrid">{rows}</div>'
            f'<p class="kk-small">Both are registered with FDA Philippines as foods for special medical purposes. Values: {src}. If the label on your pack shows different numbers, your pack wins. Prices: {E(ONS_PRICE_SRC)}. '
            'Oral supplements are advised for adults with CKD at risk of or with protein-energy wasting when diet advice alone does not meet their needs (<a href="https://doi.org/10.1053/j.ajkd.2020.05.006" target="_blank" rel="noopener">KDOQI 2020</a>).</p></section>')

def texture_static(r):
    t = r.get('texture') or {}
    rows = ''.join(f'<div data-tex="{k}"><b>{TEXNAME[k]}</b>{E(t[k]) if t.get(k) else "Not suited to this level. Choose another recipe."}</div>' for k in TEXNAME)
    return f'<div class="kk-swaps">{rows}</div><p class="kk-small">{E(r.get("texture_note", ""))} Levels follow the International Dysphagia Diet Standardisation Initiative (IDDSI). Test each plate the way your care team showed you.</p>'

opt = lambda pairs: ''.join(f'<option value="{v}">{E(t)}</option>' for v, t in pairs)
profile = ('<form id="kk-pform" class="kk-grid-wrap" novalidate><div class="kk-grid">'
    '<div class="kk-field"><label for="p-stage">Kidney status</label><select id="p-stage"><option value="">Choose…</option>' + opt([('healthy', 'No CKD (family member)'), ('1', 'CKD stage 1 (eGFR 90+)'), ('2', 'Stage 2 (60–89)'), ('3a', 'Stage 3a (45–59)'), ('3b', 'Stage 3b (30–44)'), ('4', 'Stage 4 (15–29)'), ('5', 'Stage 5, not on dialysis'), ('HD', 'Hemodialysis'), ('PD', 'Peritoneal dialysis')]) + '</select></div>'
    '<div class="kk-field"><label for="p-wt">Weight, kg</label><input id="p-wt" inputmode="decimal" placeholder="e.g. 60"><div class="kk-hint">On dialysis, use your dry weight.</div></div>'
    '<div class="kk-field"><label for="p-ht">Height, cm</label><input id="p-ht" inputmode="decimal" placeholder="e.g. 158"></div>'
    '<div class="kk-field"><label for="p-age">Age</label><input id="p-age" inputmode="numeric" placeholder="e.g. 58"></div>'
    '<div class="kk-field"><label for="p-sex">Sex</label><select id="p-sex"><option value="">Choose…</option><option value="F">Female</option><option value="M">Male</option></select></div>'
    '<div class="kk-field"><label for="p-act">Activity</label><select id="p-act">' + opt([('light', 'Lightly active'), ('sedentary', 'Sedentary'), ('active', 'Active, exercises most days')]) + '</select></div>'
    '<div class="kk-field"><label for="p-scr">Creatinine, mg/dL <span class="kk-small">(optional)</span></label><input id="p-scr" inputmode="decimal" placeholder="e.g. 2.4"><div class="kk-hint">Gives your eGFR to check the stage.</div></div>'
    '<div class="kk-field"><label for="p-sk">Potassium, mmol/L <span class="kk-small">(optional)</span></label><input id="p-sk" inputmode="decimal" placeholder="e.g. 4.8"></div>'
    '<div class="kk-field"><label for="p-sp">Phosphorus, mg/dL <span class="kk-small">(optional)</span></label><input id="p-sp" inputmode="decimal" placeholder="e.g. 4.2"></div>'
    '<div class="kk-field" id="p-uo-row" hidden><label for="p-uo">Urine per day</label><select id="p-uo">' + opt([('high', 'More than 800 mL'), ('low', '200–800 mL'), ('anuric', 'Less than 200 mL')]) + '</select></div>'
    '<div class="kk-field" id="p-pstrat-row" hidden><label for="p-pstrat">Protein plan (from your doctor)</label><select id="p-pstrat">' + opt([('kdigo', 'Standard 0.8 g/kg (KDIGO 2024)'), ('lpd', 'Low-protein 0.55–0.6 g/kg'), ('vlpd', 'Very low-protein + ketoanalogues'), ('dm', 'Diabetes 0.6–0.8 g/kg')]) + '</select></div>'
    '</div><div class="kk-checks"><label><input type="checkbox" id="p-dm"> Diabetes</label><label><input type="checkbox" id="p-hk"> Told I have high potassium</label>'
    + ''.join(f'<label><input type="checkbox" name="cond" value="{a}"> {l}</label>' for a, l in [('hp', 'Told I have high phosphorus'), ('htn', 'High blood pressure'), ('hf', 'Heart failure'), ('gout', 'Gout or high uric acid'), ('stones', 'Kidney stones'), ('pew', 'Underweight or poor appetite')]) + '</div>'
    '<div class="kk-grid" style="margin-top:10px"><div class="kk-field"><label for="p-texture">Food texture</label><select id="p-texture">' + opt([('regular', 'Regular'), ('soft', 'Soft and bite-sized (IDDSI 6)'), ('minced', 'Minced and moist (IDDSI 5)'), ('pureed', 'Pureed (IDDSI 4)'), ('liquid', 'Liquids only (formula or tube)')]) + '</select><div class="kk-hint">Use the level your doctor or speech-language pathologist gave you.</div></div></div>'
    '<fieldset class="kk-diet-f" id="p-diet"><legend>Allergies and food choices</legend>'
    + (LANDING_PAUSE if ALLERGY_PAUSED else '<div class="kk-checks">' + ''.join(f'<label><input type="checkbox" name="allergy" value="{a}"> {l}</label>' for a, l in [('shellfish', 'Shellfish'), ('fish', 'Fish (incl. patis)'), ('egg', 'Egg'), ('peanut', 'Peanut'), ('tree_nut', 'Tree nuts'), ('soy', 'Soy'), ('wheat', 'Wheat or gluten (oats count too)'), ('dairy', 'Milk'), ('sesame', 'Sesame')]) + '</div>') +
    '<div class="kk-grid" style="margin-top:10px"><div class="kk-field"><label for="p-dietsel">Eating style</label><select id="p-dietsel">' + opt([('', 'No restriction'), ('vegetarian', 'Vegetarian (eggs and milk OK)'), ('vegan', 'Vegan'), ('pescatarian', 'Pescatarian (fish, no meat)'), ('halal', 'Halal (no pork, halal meat)'), ('nopork', 'No pork')]) + '</select></div>'
    '<div class="kk-field"><label for="p-dislike">Foods I do not eat</label><input id="p-dislike" placeholder="e.g. ampalaya, ginger"><div class="kk-hint">Separate with commas.</div></div></div>'
    '<p class="kk-small">Saved with your profile as you choose. Gluten-free: tick Wheat or gluten. Not offered yet, because we found no open, checkable values for these dishes: low-FODMAP, low glycemic index and low oxalate. Diabetes uses the checkbox above and shows carbohydrate per plate.</p></fieldset>'
    '<div class="kk-derived" id="p-derived" aria-live="polite"></div>'
    '<div class="kk-actions"><button class="kk-btn" type="submit">Save my profile</button><button class="kk-btn alt" type="button" id="p-clear">Clear</button><span class="kk-small" id="p-saved" role="status"></span></div></form>'
    '<h3 style="margin-top:20px">Your daily targets</h3><div id="p-targets"></div>')

# Profile drawer (Dec 20 2026, William: "the my kidney profile drawer on the landing page should persist throughout the
# subpages of this section"): the same tab, form and saved answers on the landing page, every recipe page and the grocery list.
def drawer_html(sub=False):
    foot = ('<div class="kk-dfoot"><button type="button" class="kk-btn" data-kk-dclose>Done</button><a class="kk-btn alt" href="/kidney-kitchen/#recipes">Find recipes for me</a></div>' if sub
            else '<div class="kk-dfoot"><a class="kk-btn" href="#recipes" data-kk-dclose>Show my recipes</a></div>')
    return ('<button type="button" class="kk-dtab kk-noprint" data-kk-drawer aria-controls="profile" aria-expanded="false"><span>My kidney profile</span></button>'
            '<div class="kk-dback" id="kk-dback" hidden></div>'
            '<aside class="kk-drawer" id="profile" role="dialog" aria-modal="true" aria-labelledby="kk-dtitle" aria-hidden="true" tabindex="-1">'
            '<div class="kk-dhead"><div><div class="section-tag">' + ('Kidney Kitchen' if sub else 'Step 1') + '</div><h2 id="kk-dtitle">Your kidney profile</h2></div><button type="button" class="kk-dclose" data-kk-dclose aria-label="Close my profile">×</button></div>'
            '<p class="kk-lead">The same questions as the <a href="/guides/calc-ckd-nutrition-rx">Nutrition Calculator</a>, and the same saved answers: fill it in once in either tool. Your answers stay on this device.'
            + (' Changes apply to this page right away.' if sub else '') + '</p>'
            '<div class="kk-profile">' + profile + '</div>' + foot + '</aside>')

# ── Recipe pages ──
for r in recipes.values():
    path = f'/kidney-kitchen/{r["slug"]}'
    img = r['image']
    ld = {'@context': 'https://schema.org', '@type': 'Recipe', 'name': r['title'], 'description': r['summary'], 'recipeCuisine': r['cuisine'],
          'recipeYield': f'{r["servings"]} plates', 'prepTime': f'PT{r["time"]["prep"]}M', 'cookTime': f'PT{r["time"]["cook"]}M',
          'image': f'https://renalcarematters.com/images/kitchen/{img}.webp',
          'recipeIngredient': [i['label'] for i in r['ingredients']], 'recipeInstructions': [{'@type': 'HowToStep', 'name': s['t'], 'text': s['d']} for s in r['steps']],
          'identifier': f'Kidney Kitchen {NO(r)}', 'publisher': {'@type': 'Organization', 'name': 'Renal Care Matters', 'url': 'https://renalcarematters.com/'}}
    hero = (f'<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">{crumbs()}'
            f'<div class="hero-tag">Kidney Kitchen · {E(r["kicker"])}</div><h1>{E(r["title"])}</h1>'
            f'<p class="hero-sub">{E(r["summary"])}</p>'
            f'<div class="kk-chips"><span class="kk-chip kk-nochip" title="Recipe number">Recipe {NO(r)}</span><span class="kk-chip">{E(r["cuisine"])}</span><span class="kk-chip">{E(r["style"])}</span><span class="kk-chip">{E(r["tier"])} budget</span><span class="kk-chip" title="How it is cooked">{E(" · ".join(MLAB[m] for m in r["method"]))}</span><span class="kk-chip">Pre-dialysis and dialysis</span>' + ('<a class="kk-chip" href="#kk-onsrow">Renal shake option</a>' if r.get("ons") else '') + f'</div>'
            f'<div class="kk-facts"><span><b>Makes</b> {r["servings"]} plates</span><span><b>Prep</b> {r["time"]["prep"]} min</span><span><b>Cook</b> {r["time"]["cook"]} min</span><span><b>You need</b> {E(r["equipment"])}</span></div>'
            f'</div>{hero_fig(img, r["image_alt"], 1536, 1024)}</div></div></section>')
    why = ''.join(f'<li>{E(w)}</li>' for w in r['why'])
    mise = ''.join(f'<li>{E(m)}</li>' for m in r['mise'])
    RS = (lambda t: re.sub(r'1 cup (?:of warm |cooked (?:white )?)?rice', lambda m: f'<span class="kk-rice">{m.group(0)}</span>', t)) if r.get('side') else (lambda t: t)
    steps = ''.join(f'<li><h3>{E(s["t"])}</h3><p>{RS(E(s["d"]))}</p>' + (f'<p class="kk-cue"><b>Look for:</b> {E(s["cue"])}</p>' if s.get('cue') else '') +
                    (f'<p class="kk-note chef"><b>Chef note:</b> {E(s["chef"])}</p>' if s.get('chef') else '') + (f'<p class="kk-note kid"><b>For your kidneys:</b> {RS(E(s["kidney"]))}</p>' if s.get('kidney') else '') + '</li>' for s in r['steps'])
    swaps = ''.join(f'<div><b>{E(s["if"])}</b>{E(s["do"])}</div>' for s in r['swaps'])
    links = ''.join(f'<li><a href="{h}">{E(t)}</a></li>' for h, t in r['links'])
    main = (f'<main class="container kk" data-kk-recipe="{r["slug"]}">'
            '<div class="kk-controls kk-noprint" role="group" aria-label="Recipe options"><div class="kk-cgrid">'
            '<div class="kk-ctl kk-c-plate"><span class="kk-cl" id="kk-l-plate">My plate</span><div class="kk-seg" role="group" aria-labelledby="kk-l-plate"><button type="button" data-plate="nd">Pre-dialysis</button><button type="button" data-plate="hd">Dialysis</button><button type="button" data-plate="family">Family</button><button type="button" data-plate="mine" hidden>My targets</button></div><p class="kk-small kk-cnote" id="kk-minenote" hidden></p></div>'
            '<div class="kk-ctl kk-c-rice"><span class="kk-cl" id="kk-l-rice">Rice</span><div class="kk-ricerow"><div class="kk-seg" role="group" aria-labelledby="kk-l-rice"><button type="button" data-rice="1">With 1 cup</button><button type="button" data-rice="0">Dish only</button></div>'
            '<label class="kk-swapw" for="kk-swap"><span class="kk-swapl" aria-hidden="true">Swap</span><select id="kk-swap" class="kk-sel" aria-label="Swap your rice">' + ''.join(f'<option value="{x["key"]}">{html.escape(x["name"])}</option>' for x in RICE_SWAPS) + '</select></label></div><p class="kk-small kk-cnote" id="kk-swapnote" hidden></p></div>'
            '<div class="kk-ctl kk-c-serv"><label class="kk-cl" for="kk-serv">Cook for</label><div class="kk-servrow"><span class="kk-step"><button type="button" id="kk-minus" aria-label="Fewer plates">−</button><output id="kk-serv" aria-live="polite"></output><button type="button" id="kk-plus" aria-label="More plates">+</button></span><span class="kk-small">plates</span></div></div></div>'
            + ons_html(r)
            + '<div class="kk-cfoot"><span class="kk-cl">My recipe box</span><span class="kk-boxrow"><button type="button" class="kk-btn sm" id="kk-cook">▶ Cook mode</button><button type="button" class="kk-btn alt sm" id="kk-fav" aria-pressed="false">♡ Save</button></span><span class="kk-stars" id="kk-stars" role="group" aria-label="Your rating">' + ''.join(f'<button type="button" data-star="{n}" aria-label="{n} star{"s" if n > 1 else ""}" aria-pressed="false">☆</button>' for n in range(1, 6)) + '</span></div></div>' +
            '<div class="kk-two"><div>'
            f'<section class="kk-sec" style="margin-top:0"><h2>Why it works for kidneys</h2><ul>{why}</ul></section>'
            + (f'<section class="kk-sec"><h2>Where the flavor comes from</h2><p><b>Signature finish:</b> {E(r["flavor"]["name"])}</p><ul>' + ''.join(f'<li>{E(x)}</li>' for x in r['flavor']['layers']) + '</ul></section>' if r.get('flavor') else '') +
            ''
            '<section class="kk-sec"><h2>Ingredients</h2><p class="kk-small kk-noprint" id="kk-havehint">Tick what you already have at home. Unticked items go on your grocery list when you tap <b>Add to grocery list</b>.</p><ul class="kk-ing" id="kk-ing"></ul>'
            f'<h3 style="margin-top:18px">Before you start</h3><ol class="kk-mise">{mise}</ol></section>'
            f'<section class="kk-sec"><h2>Cooking steps</h2><p class="kk-small kk-noprint">Cooking now? Tap <b>Cook mode</b> above for one big step at a time, with the screen kept awake.</p><ol class="kk-steps">{steps}</ol>'
            f'<p class="kk-note chef"><b>The one thing to remember:</b> {E(r["chef_note"])}</p>' + (AIRFRY_NOTE if ('Bake' in r['method'] or 'Air fry' in r['method']) else '') + '</section>'
            '<section class="kk-sec" id="texture"><h2>Softer textures</h2>' + texture_static(r) + '</section>'
            '<section class="kk-sec" id="diet"><h2>Allergies and special diets</h2><div id="kk-diet">' + diet_static(r) + '</div></section>'
            f'<section class="kk-sec"><h2>Kidney swaps</h2><div class="kk-swaps">{swaps}</div></section>'
            + ons_section(r) +
            f'<section class="kk-sec"><h2>Leftovers</h2><p>{E(r["leftovers"])}</p></section>'
            f'<section class="kk-sec kk-noprint"><h2>Learn more</h2><ul>{links}</ul></section>' + rel_html(rel_guides(r), 4) +
            '</div><aside class="kk-labels"><div id="kk-label"><noscript><p>Turn on JavaScript to see the Nutrition Facts label for your plate.</p></noscript></div>'
            '<div class="kk-actions kk-noprint"><button type="button" class="kk-btn" id="kk-add">Add to grocery list</button><button type="button" class="kk-btn alt" id="kk-week">Add to my week</button><button type="button" class="kk-btn alt" id="kk-print">Print recipe card</button></div></aside></div>'
            '</main>' + refs_html(REFS[:5] + ([PHILFCT] if any(i['food'].startswith('rcm') for i in r['ingredients']) else [])))
    page(f'kidney-kitchen/{r["slug"]}.html', f'{r["title"]} for CKD and Dialysis | Kidney Kitchen', r['summary'][:155], path,
         'kidney-kitchen.jpg', f'Kidney Kitchen {NO(r)}: {r["title"]}', ld, hero, main, related(REL[:4]), og_title=f'{r["title"]} · Kidney Kitchen {NO(r)}')

# Drawer markup for Kitchen pages made by other builders (Learn to cook, Sample week, Before you start, dairy):
# kidney-kitchen.js loads this small file and puts the drawer in when a page has none (Dec 20 2026).
open('assets/kidney-kitchen-profile.js', 'w').write('/* GENERATED by tools/kitchen/build_kitchen.py. Do not edit. */\nwindow.RCMKitchenDrawer=' + json.dumps(drawer_html(True), ensure_ascii=False) + ';\n')

# ── Landing ──
cards = ''
for r in sorted(recipes.values(), key=lambda r: r['no']):
    tags = f'data-cuisine="{"ph" if r["cuisine"].startswith("Filipino") else "intl"}" data-style="{r["style"].lower()}" data-tier="{r["tier"].lower()}" data-method="{"|".join([mslug(m) for m in r["method"]] + (["airfry"] if ("Bake" in r["method"] or "Air fry" in r["method"]) else []))}" data-tags="{" ".join(r["tags"])}" data-for="{ {"Both": "nd|hd|family", "ND": "nd|family", "HD": "hd|family"}[r["for"]] }"'
    # Card = <article> with a stretched title link, so the "Add to my week" button is not nested inside a link (Dec 20 2026).
    cards += (f'<article class="kk-card" data-kk-card="{r["slug"]}" {tags}><img src="/images/kitchen/{r["image"]}-800.webp" alt="" width="800" height="533" loading="lazy" decoding="async">'
              f'<div class="kk-cb"><span class="kk-cmeta"><b class="kk-no">{NO(r)}</b> · {E(r["kicker"])}</span><h3><a class="kk-clink" href="/kidney-kitchen/{r["slug"]}">{E(r["title"])}</a></h3>' + (f'<span class="kk-csig">Signature: {E(r["flavor"]["name"])}</span>' if r.get("flavor") else "") + f'<span class="kk-cmeta">{r["time"]["prep"] + r["time"]["cook"]} min · {r["servings"]} plates · {E(r["tier"])} budget</span><div class="kk-fit-wrap kk-fitbox"></div>'
              f'<button type="button" class="kk-cadd kk-noprint" data-kk-addweek="{r["slug"]}" aria-label="Add {E(r["title"])} to my week"><span aria-hidden="true">+</span> Add to my week</button></div></article>')
soon = ''.join(f'<li><b>{E(n)}</b> · {E(c)}</li>' for n, c in PLANNED)
SOON_HTML = (f'<details style="margin-top:18px"><summary style="cursor:pointer;font-weight:700;min-height:44px;display:flex;align-items:center">Coming next: the rest of the 50 starter recipes</summary><ul class="kk-soon">{soon}</ul><p class="kk-small">And 18 more across Waray, Mindanao, Korean, Thai and Western kitchens, plus merienda and dialysis-day snacks.</p></details></section>' if PLANNED else '</section>')
hero = ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">'
        '<nav class="rcm-crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span><span aria-current="page">Kidney Kitchen</span></nav>'
        '<div class="hero-tag">Explore · Recipes</div><h1>The Kidney <em>Kitchen</em></h1><p class="kk-tagline">Real food, made kidney-friendly.</p>'
        '<p class="hero-sub">Recipes for people with chronic kidney disease (CKD), before dialysis and on dialysis. Every recipe shows a Nutrition Facts label for <em>your</em> plate, a step-by-step method, kidney swaps and what it costs at the market.</p>'
        '<div class="kk-ctas"><a class="kk-btn" href="#profile">Find recipes for me</a><a class="kk-btn alt" href="#recipes">Browse recipes</a><a class="kk-btn alt" href="/kidney-kitchen/grocery-list">Grocery list</a></div>'
        f'<div class="hero-meta"><span class="hero-published"><strong>Published</strong> December 20, 2026 · {len(recipes)} recipes</span></div>'
        '</div>' + hero_fig('kk-hero', 'Photograph of a Filipino home kitchen counter in natural window light with a pot of tinolang manok, steamed fish with ginger and green onion, rice, sayote, calamansi, garlic and onions', 1024, 1024) + '</div></div></section>')
def rice_swaps_html():
    """Landing section: every rice swap per plate, from the same food table the labels use."""
    src = open('assets/ckd-foods.js', encoding='utf-8').read()
    FD = {f['id']: f for f in json.loads(re.search(r'var F=(\[.*?\]);r\.', src, re.S).group(1))}
    cooked = 158; dry = round(cooked * 0.3562)
    def per(x):
        g = dry if x['basis'] == 'dry' else cooked; p = FD[x['food']]['per100']
        return g, {n: (None if p.get(n) is None else p[n] * g / 100) for n in ('kcal', 'carb', 'fiber', 'protein', 'potassium', 'phosphorus', 'sodium')}
    _, W = per(RICE_SWAPS[0])
    def num(v, d=0): return 'not known' if v is None else (f'{v:.1f}' if d else f'{round(v):,}')
    def badge(x, v):
        if x['key'] == 'white': return '<span class="kk-fit info">Our default</span>'
        r = max(v['potassium'] / W['potassium'], v['phosphorus'] / W['phosphorus'])
        return '<span class="kk-fit ok">Lower or similar K and P</span>' if r <= 1.25 else '<span class="kk-fit caution">Somewhat more K or P</span>' if r <= 2.2 else '<span class="kk-fit high">Much more K or P</span>'
    cards = ''
    for x in RICE_SWAPS:
        g, v = per(x)
        srcname = 'USDA SR Legacy' if x['src'] == 'USDA' else 'Japan MEXT 2020'
        stats = ''.join(f'<div><span>{lab}</span><b>{val}</b></div>' for lab, val in (
            ('Calories', num(v['kcal'])), ('Carbs', num(v['carb']) + ' g'), ('Fiber', num(v['fiber'], 1) + ' g'), ('Protein', num(v['protein'], 1) + ' g'),
            ('Potassium', num(v['potassium']) + ' mg'), ('Phosphorus', num(v['phosphorus']) + ' mg'), ('Sodium', num(v['sodium']) + ' mg')))
        cards += (f'<div class="kk-swc"><div class="kk-swh"><b>{html.escape(x["name"])}</b>{badge(x, v)}</div>'
                  f'<div class="kk-small">{g} g {"dry" if x["basis"] == "dry" else "cooked"} · {srcname}</div>'
                  f'<div class="kk-sws">{stats}</div><p class="kk-swn">{html.escape(x["note"])}</p></div>')
    return ('<section class="kk-sec" id="rice-swaps"><div class="section-tag">Swap your rice</div><h2>Rice swaps, side by side</h2>'
            '<p class="kk-lead">Every recipe served with rice has a <b>Swap your rice</b> menu next to the rice buttons. Pick a swap and the label and the kidney check update for your plate. Your choice is saved on this device.</p>'
            f'<p class="kk-small">Each card is one plate\'s rice, swapped: {cooked} g cooked, or {dry} g dry for grains counted dry (the dry rice in 1 cup of cooked white rice). The tag compares potassium (K) and phosphorus (P) with white rice.</p>'
            f'<div class="kk-swgrid">{cards}</div>'
            '<p class="kk-small">Plain grains cooked in water, no salt. Values are for the raw or cooked form named, from USDA FoodData Central SR Legacy or the Standard Tables of Food Composition in Japan 2020 (MEXT), the same tables the labels use. Whole grains carry their phosphorus mostly as phytate, which the gut absorbs less than the phosphorus in meat or additives, but their potassium is absorbed almost fully (see What your gut actually absorbs above). If your potassium or phosphorus runs high, or you are on dialysis, ask your nephrologist or dietitian before switching to a whole grain every day. Mixing half white rice with half of a swap halves the difference.</p></section>')

# Jump bar (Dec 20 2026): the four things people come back for lead the sticky page menu, with live counts.
JI = lambda d: f'<svg class="kk-ji" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path d="{d}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
JUMP = ('<a class="nav-pill kk-jp" href="#recipes">' + JI('M4 11h16a8 8 0 0 1-16 0zM7 7c0-1 1-1 1-2M12 7c0-1 1-1 1-2M17 7c0-1 1-1 1-2') + 'Recipes</a>'
        '<a class="nav-pill kk-jp kk-jp-week" href="#week">' + JI('M4 6h16v14H4zM4 10h16M8 3v5M16 3v5') + 'Plan my week<span class="kk-jn" data-kk-weekn hidden></span></a>'
        '<a class="nav-pill kk-jp" href="/kidney-kitchen/grocery-list">' + JI('M5 8h14l-1.5 12h-11zM9 8V6a3 3 0 0 1 6 0v2') + 'Grocery list<span class="kk-jn" data-kk-listn hidden></span></a>'
        '<a class="nav-pill kk-jp" href="#rice-swaps">' + JI('M4 12h16a8 8 0 0 1-16 0zM8 8l1-2M12 8V5M16 8l-1-2') + 'Rice swaps</a>'
        '<span class="kk-jsep" aria-hidden="true"></span>')
main = ('<nav class="nav-strip kk-jump" aria-label="On this page"><div class="nav-pills">' + JUMP + '<a class="nav-pill" href="#kk-pbar" data-kk-drawer aria-controls="profile">My profile</a><a class="nav-pill" href="#cooking">How we cook</a><a class="nav-pill" href="#protein">What we eat</a><a class="nav-pill" href="#how">How the numbers work</a></div></nav>'
        '<main class="container kk" data-kk-landing>'
        '<section class="kk-sec kk-pbar" id="kk-pbar"><div class="section-tag">Step 1</div><h2>Your kidney profile</h2>'
        '<div class="kk-pbar-row"><p id="kk-psumtxt" class="kk-lead" style="margin:0">No profile yet. Recipe cards use an example patient with stage 4 CKD.</p>'
        '<button type="button" class="kk-btn" data-kk-drawer>Open my profile</button></div></section>'
        + drawer_html() +
        '<section class="kk-sec" id="recipes"><div class="section-tag">Step 2</div><h2>Recipes</h2>'
        '<p class="kk-lead">Most recipes use chicken, fish, eggs or tofu; pork and other red meat stay occasional. Each card checks one plate, with rice, against your profile. No profile yet? Cards use an example patient with stage 4 CKD.</p>'
        '<div id="kk-regbox"></div>'
        '<div class="kk-search kk-stick" id="kk-searchbar" role="search"><input type="search" name="q" placeholder="Search: a dish, an ingredient, a cuisine or a recipe No." aria-label="Search recipes"></div>'
        '<div class="kk-filters" id="kk-filters" role="group" aria-label="Filter recipes">'
        '<select name="list" data-x aria-label="My recipe box"><option value="">All recipes</option><option value="fav">♥ My saved recipes</option><option value="top">★ Rated by me</option><option value="recent">Recently viewed</option><option value="pantry">Mostly from my pantry</option></select>'
        '<select name="plate" aria-label="Who is eating"><option value="">My profile and portions</option><option value="nd">Not on dialysis</option><option value="hd">On dialysis (HD or PD)</option></select><select name="cuisine" aria-label="Cuisine"><option value="">All cuisines</option><option value="ph">Filipino</option><option value="intl">International</option></select>'
        '<select name="style" aria-label="Style"><option value="">Comfort, classic, creative</option><option value="comfort">Comfort</option><option value="classic">Classic</option><option value="creative">Creative</option></select>'
        '<select name="tier" aria-label="Budget"><option value="">Every budget</option><option value="tipid">Tipid (budget)</option><option value="sakto">Sakto (everyday)</option><option value="handa">Handa (special)</option></select>'
        '<select name="method" aria-label="Cooking method"><option value="">Every gentle method</option><option value="steam">Steamed</option><option value="simmer">Simmered or poached</option><option value="braise">Braised</option><option value="stir-fry">Stir-fried</option><option value="bake">Baked</option><option value="gentle-pan">Gentle pan, low heat</option><option value="airfry">Air fryer option (with care)</option><option value="no-cook">No cooking</option></select>'
        '<details class="kk-rules"><summary>More rules: potassium, phosphorus, sodium, time</summary><div class="kk-rulegrid">'
        '<select name="kmax" data-x aria-label="Potassium per plate"><option value="">Potassium: any</option><option value="300">Potassium under 300 mg</option><option value="400">under 400 mg</option><option value="500">under 500 mg</option></select>'
        '<select name="pmax" data-x aria-label="Phosphorus per plate"><option value="">Phosphorus: any</option><option value="150">Phosphorus under 150 mg</option><option value="200">under 200 mg</option><option value="250">under 250 mg</option></select>'
        '<select name="namax" data-x aria-label="Sodium per plate"><option value="">Sodium: any</option><option value="400">Sodium under 400 mg</option><option value="500">under 500 mg</option><option value="600">under 600 mg</option></select>'
        '<select name="tmax" data-x aria-label="Total time"><option value="">Any time</option><option value="20">20 minutes or less</option><option value="30">30 minutes or less</option><option value="45">45 minutes or less</option></select>'
        '</div><p class="kk-small">Rules use one plate with 1 cup of rice for the plate chosen above. A recipe with an unknown value for that nutrient is left out.</p></details>'
        '<label class="kk-fit"><input type="checkbox" name="halal" id="kk-halal"> Halal (no pork or alcohol; use halal-certified chicken, beef and fish products)</label>'
        '<label class="kk-fit"><input type="checkbox" name="fitonly" id="kk-fitonly"> Only recipes I can make as written or with a swap</label>'
        f'<span class="kk-small" id="kk-count" role="status" style="align-self:center">{len(recipes)} recipes</span></div>'
        f'<div class="kk-cards">{cards}</div>'
        f'{SOON_HTML}'
        '<section class="kk-sec" id="week"><div class="section-tag">Step 3</div><h2>Plan my week</h2>'
        '<p class="kk-lead">Pick up to three dishes a day, here or with <b>Add to my week</b> on any recipe card. Each day adds up potassium, phosphorus, sodium and protein against your daily targets, so you can spread the heavier dishes out. Then send the whole week to the grocery list or to your phone\'s calendar.</p>'
        '<div id="kk-week"><div class="kk-wctl"><label>People eating <input type="number" id="kk-wpeople" min="1" max="16" inputmode="numeric"></label><label>of whom on dialysis <input type="number" id="kk-whd" min="0" max="16" inputmode="numeric"></label>'
        '<button type="button" class="kk-btn" id="kk-wlist">Make my grocery list</button><button type="button" class="kk-btn alt" data-kk-ics>Add to my calendar</button><button type="button" class="kk-btn alt sm" id="kk-wclear">Clear the week</button></div>'
        '<div class="kk-wgrid" id="kk-wgrid"></div><p class="kk-small" id="kk-wnote"></p></div></section>'
        '<section class="kk-sec" id="cooking"><div class="section-tag">How we cook</div><h2>Gentle heat only</h2>'
        '<p class="kk-lead">Every recipe here uses one or more of six methods: <b>steaming</b>, <b>simmering or poaching</b>, <b>braising</b>, <b>stir-frying</b> over medium to medium-high heat, <b>baking</b> at 180 to 200°C, and <b>gentle pan cooking</b> over medium-low heat for omelets and crepes. No recipe deep-fries, grills or barbecues (inihaw), broils, chars or sears meat over high heat. Use the cooking-method filter above to pick by method. An air fryer can stand in for the oven, with care (below).</p>'
        '<ul><li><b>Why:</b> dry, high heat that browns and chars meat, fish and fat makes far more advanced glycation end products (AGEs) in food. In a food study led by a nephrologist, dry heat raised AGEs more than 10- to 100-fold above the uncooked food, while moist heat, shorter cooking, lower temperatures and acidic ingredients such as vinegar and calamansi cut new AGE formation (Uribarri and others, J Am Diet Assoc 2010, <a href="https://doi.org/10.1016/j.jada.2010.03.018" target="_blank" rel="noopener">doi:10.1016/j.jada.2010.03.018</a>). AGEs add to oxidative stress and inflammation, and kidneys that work less clear them less well.</li>'
        '<li><b>Air fryer, with care:</b> every baked recipe can go in an air fryer instead (use the cooking-method filter). It is still dry, high heat, so it is not one of our everyday methods. What the studies show: air frying uses far less oil than deep frying. For acrylamide, one study of fried potatoes found about 90% less with air frying than with deep frying (Sansano and others 2015, <a href="https://doi.org/10.1111/1750-3841.12843" target="_blank" rel="noopener">doi:10.1111/1750-3841.12843</a>), but a later home-cooking study found no significant difference between air, deep and oven frying (Navruz-Varlı and Mortaş 2024, <a href="https://doi.org/10.3389/fnut.2023.1297069" target="_blank" rel="noopener">doi:10.3389/fnut.2023.1297069</a>). Dry heat raises AGEs, and vinegar or calamansi marinades lower them (Uribarri 2010, above). Air frying does not remove potassium: in one study, boiling potato in plenty of water removed 73% of its potassium and soaking removed 16% (Picq and others 2014, <a href="https://doi.org/10.3109/09637486.2014.908172" target="_blank" rel="noopener">doi:10.3109/09637486.2014.908172</a>), so cut and boil potato, kamote or gabi first if you follow a potassium limit. Ready-made breaded or frozen foods often carry phosphate additives: 72% of best-selling prepared frozen foods in one US survey did (León and others 2013, <a href="https://doi.org/10.1053/j.jrn.2012.12.003" target="_blank" rel="noopener">doi:10.1053/j.jrn.2012.12.003</a>), so air-fry foods you prepared yourself. Stop at light golden, never dark brown or charred.</li>'
        '<li><b>Favorites made gentle:</b> chicken inasal, tikka and shawarma are baked; sisig is simmered first, the old Pampanga way, then tossed in a pan; tilapia and turon are oven-crisped; escabeche fish is steamed; the tuna for kinilaw is poached until opaque all the way through.</li>'
        '<li><b>Flavor without char:</b> marinades, vinegar and calamansi, toasted spices, ginger, garlic warmed over low heat, and a fresh finish on every plate.</li></ul></section>'
        + '<section class="kk-sec" id="protein"><div class="section-tag">What we eat</div><h2>Why there is no pork or beef here</h2><p class="kk-lead">Red meat is not forbidden. We keep it occasional, so none of our recipes are built on pork or beef. Every dish uses fish, chicken, eggs, tofu or a little shrimp instead.</p><div class="kk-reasons"><div><b>Linked with kidney failure</b>In 63,257 adults in Singapore followed for about 15 years, those who ate the most red meat had a 40% higher risk of kidney failure than those who ate the least. Poultry, fish, eggs and dairy showed no such link. This was an observational study, so it shows a link, not proof (<a href="https://doi.org/10.1681/ASN.2016030248" target="_blank" rel="noopener">Lew 2017</a>).</div><div><b>Processed forms add hidden phosphorus and salt</b>Longganisa, tocino, ham, hot dogs and corned beef often carry phosphate additives, which the gut absorbs easily, plus a lot of sodium (<a href="https://doi.org/10.2215/CJN.06080809" target="_blank" rel="noopener">Kalantar-Zadeh 2010</a>).</div><div><b>More fat per serving</b>The fresh pork and beef in our food tables have about 18 g of fat per 100 g raw, compared with about 2.6 g in skinless chicken breast and 1.7 g in tilapia.</div></div><h3 class="kk-h3">Our proteins: high biological value</h3><p>A <b>high-biological-value</b> protein has all nine essential amino acids, the ones your body cannot make, in good proportion, and your body digests it well. Eggs, fish, poultry and soy are high-biological-value proteins. When your daily protein allowance is small, as it is before dialysis, choosing mostly these covers your essential amino acids within that allowance. On dialysis they help you meet a higher protein target. KDOQI 2020 found too little evidence to recommend plant protein over animal protein, or the other way around. The amount for your stage matters most.</p><div class="kk-prot"><div class="kk-pc"><b>Egg white</b><span class="kk-pn">1.4<small> mg phosphorus per g protein</small></span><span>Almost pure protein with very little phosphorus. We use it to top up dialysis plates.</span></div><div class="kk-pc"><b>Bangus</b><span class="kk-pn">7.9<small> mg phosphorus per g protein</small></span><span>Milkfish. Steamed, simmered in sinigang or paksiw, or baked.</span></div><div class="kk-pc"><b>Tilapia</b><span class="kk-pn">8.5<small> mg phosphorus per g protein</small></span><span>Mild and lean. Steamed or oven-crisped, never deep-fried.</span></div><div class="kk-pc"><b>Chicken breast</b><span class="kk-pn">9.5<small> mg phosphorus per g protein</small></span><span>Skinless. Our everyday protein, in tinola, adobo, stir-fries and bakes.</span></div><div class="kk-pc"><b>Tofu (tokwa)</b><span class="kk-pn">11.0<small> mg phosphorus per g protein</small></span><span>Soy protein has all the essential amino acids. Much of its phosphorus is phytate, which the gut absorbs poorly.</span></div><div class="kk-pc"><b>Whole egg</b><span class="kk-pn">15.7<small> mg phosphorus per g protein</small></span><span>The phosphorus sits in the yolk, so dishes use one egg and stretch it.</span></div><div class="kk-pc"><b>Shrimp</b><span class="kk-pn">17.9<small> mg phosphorus per g protein</small></span><span>Also 566 mg sodium per 100 g, so we use it in small amounts, for flavor.</span></div></div><p class="kk-small">Figures are raw-food values from USDA FoodData Central, the same tables our labels use. A lower number gives you the same protein with less phosphorus, the ratio Kalantar-Zadeh and colleagues advise checking. For comparison, fresh pork is 10.6 and beef 9.1, so red meat is kept occasional because of the reasons above, not its phosphorus ratio.</p><h3 class="kk-h3">What your gut actually absorbs</h3><p>A label tells you what is in the food. Your gut decides how much of it reaches your blood, and that depends on the nutrient and where it comes from.</p><div class="kk-abs"><div class="kk-absi"><h4>Phosphorus <span>It depends on where it comes from.</span></h4><div class="kk-abs2"><p><i>What the gut does</i>Plant phosphorus (beans, nuts, whole grains) is mostly phytate, which people absorb poorly. Phosphorus in meat, fish, eggs and dairy is absorbed more. Phosphate additives in processed meats, processed cheese, colas and some instant foods are the most easily absorbed, and food tables often leave them out (<a href="https://doi.org/10.2215/CJN.06080809" target="_blank" rel="noopener">Kalantar-Zadeh 2010</a>). In a one-week crossover trial in 9 people with CKD, a vegetarian diet with the same nutrients lowered blood phosphorus and FGF23 compared with a meat diet (<a href="https://doi.org/10.2215/CJN.05040610" target="_blank" rel="noopener">Moe 2011</a>). Urine studies suggest additive phosphorus may not be fully absorbed either, so exact percentages are still unsettled (<a href="https://doi.org/10.1053/j.jrn.2016.09.003" target="_blank" rel="noopener">St-Jules 2017</a>).</p><p><i>In our kitchen</i>No processed meats, hot dogs, ham or cheese spreads. Simmering and boiling can lower phosphorus without cutting protein (<a href="https://doi.org/10.1053/j.jrn.2015.12.004" target="_blank" rel="noopener">St-Jules 2016</a>). Our labels count the full amount, so they err on the safe side.</p></div></div><div class="kk-absi"><h4>Potassium <span>Nearly all of it.</span></h4><div class="kk-abs2"><p><i>What the gut does</i>In healthy adults about 90% of the potassium eaten leaves in the urine and about 10% in the stool, so almost all of it is absorbed (<a href="https://doi.org/10.3390/nu8070444" target="_blank" rel="noopener">Stone 2016</a>). Test-tube digestion of vegetables and fruits freed less, 12% to 93% (67% on average), but that is a lab model, not a person (<a href="https://doi.org/10.3390/toxins14100668" target="_blank" rel="noopener">Ceccanti 2022</a>).</p><p><i>In our kitchen</i>Read the label in full. Boiling in plenty of water and draining lowered potassium in most vegetables tested, and starting potatoes, peas and beans in cold water lowered it more (Ceccanti 2022).</p></div></div><div class="kk-absi"><h4>Sodium <span>Nearly all of it.</span></h4><div class="kk-abs2"><p><i>What the gut does</i>Sodium is absorbed so completely that a 24-hour urine collection is the standard way to measure how much salt a person eats (<a href="https://doi.org/10.1111/jch.13353" target="_blank" rel="noopener">Lucko 2018</a>).</p><p><i>In our kitchen</i>No seasoning cubes, granules or potassium salt substitutes. Flavor comes from calamansi, vinegar, ginger, garlic and herbs.</p></div></div><div class="kk-absi"><h4>Protein <span>Most of it, best from animal foods and soy.</span></h4><div class="kk-abs2"><p><i>What the gut does</i>Fish, poultry, eggs and soy are digested well. Many other plant proteins are digested less well, though cooking improves them (<a href="https://doi.org/10.1007/s13668-020-00348-8" target="_blank" rel="noopener">Craddock 2021</a>). The essential amino acids in meat and fish are also more consistent than in most plant foods (<a href="https://doi.org/10.1080/10408398.2017.1396202" target="_blank" rel="noopener">Huang 2018</a>).</p><p><i>In our kitchen</i>Each plate is portioned in grams of protein for your stage. KDOQI 2020 advises 0.55 to 0.60 g per kg a day for stable CKD stages 3 to 5 not on dialysis (0.6 to 0.8 g with diabetes) and 1.0 to 1.2 g per kg a day on dialysis (<a href="https://doi.org/10.1053/j.ajkd.2020.05.006" target="_blank" rel="noopener">Ikizler 2020</a>).</p></div></div></div></section>'
        + rice_swaps_html()
        + rel_html(list(RELG), 4, 'From our food guides') +
        '<section class="kk-sec" id="how"><div class="section-tag">How the numbers work</div><h2>Where every number comes from</h2><p class="kk-lead">Every label, score and price on this page is computed from public food tables and price lists. Here is exactly how.</p><ul>'
        '<li><b>Nutrients</b> are computed from each ingredient\'s weight and USDA FoodData Central values (DOST-FNRI Philippine Food Composition Table values for patola), the same food tables used by the Nutrition Calculator and Recipe Analyzer. Nobody types a label by hand.</li>'
        '<li><b>Unknown stays unknown.</b> If a value is missing for an ingredient, the label says "at least" or "not known". It never shows zero.</li>'
        '<li><b>Your plate:</b> a dialysis plate gets more protein, a pre-dialysis plate less. The bars compare one plate with one meal (30% of your day) from your profile, using KDOQI 2020 and KDIGO 2024 targets.</li>'
        '<li><b>Cost</b> uses the lowest and highest available prices for each ingredient. We use DA wet market prices for Metro Manila, monthly PSA retail prices for each region and Landers member prices. Shop Suki, Healthy Options and Nishikiken supply additional prices for selected items. Store prices were checked December 20, 2026. Some vegetables include an allowance for trimming based on USDA estimates. Pick your region, or tap "Use my location": your location is matched to a region on your own device and is never sent or saved, only the region name is kept. When your region has no price for an item, the Metro Manila price is used, then the PSA Philippine national average, and the cost note names those items. Items with no published price are marked, not guessed.</li>'
        '<li><b>Never in Kidney Kitchen:</b> star fruit (balimbing), kamias, potassium salt substitutes, seasoning cubes and granules.</li></ul></section>'
        '</main>' + refs_html(REFS + REFS_PROT))

KK_FOLD = {
    'cooking': (['Steam, simmer, braise, stir-fry, bake, gentle pan', 'No deep-frying, grilling or char', 'Air fryer, with care'], 'Why gentle heat, with sources'),
    'protein': (['Fish, chicken, eggs, tofu, a little shrimp', 'No processed meats', 'Protein sized for your stage'], 'The evidence, protein by protein'),
    'rice-swaps': (['11 rices and grains compared', 'Swap on any recipe with rice', 'Saved on this device'], 'See all 11 swaps'),
    'how': (['Food-table values, never typed by hand', 'Unknown stays unknown, never zero', 'Prices from DA, PSA and stores'], 'Read how every number is made'),
}
KK_SHORT = {'cooking': 'Every recipe is steamed, simmered, braised, stir-fried, baked or cooked gently in a pan. None is deep-fried, grilled or charred. An air fryer can stand in for the oven, with care.'}
def fold_sections(html):
    """Landing: keep each long section's heading, lead and three key points visible; fold the rest."""
    for sid, (pts, label) in KK_FOLD.items():
        m = re.search(r'(<section class="kk-sec[^"]*" id="%s">)(.*?)(</section>)' % re.escape(sid), html, re.S)
        assert m, sid
        body = m.group(2)
        k = re.search(r'<p class="kk-lead">.*?</p>', body, re.S) or re.search(r'</h2>', body)
        cut = k.end()
        head, rest = body[:cut], body[cut:]
        if sid in KK_SHORT and k.group(0).startswith('<p'):
            head, rest = body[:k.start()] + f'<p class="kk-lead">{KK_SHORT[sid]}</p>', k.group(0) + rest
        chips = '<ul class="kk-keys">' + ''.join(f'<li>{x}</li>' for x in pts) + '</ul>'
        new = (m.group(1).replace('class="kk-sec', 'class="kk-sec kk-fold') + head + chips +
               f'<details class="kk-more"><summary><span>{label}</span></summary><div class="kk-more-b">{rest}</div></details>' + m.group(3))
        html = html[:m.start()] + new + html[m.end():]
    return html
main = fold_sections(main)
ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Kidney Kitchen', 'url': 'https://renalcarematters.com/kidney-kitchen/',
      'description': 'Kidney-friendly recipes for CKD and dialysis with personalized Nutrition Facts labels, cooking steps, swaps and market costs.',
      'hasPart': [{'@type': 'Recipe', 'name': r['title'], 'url': f'https://renalcarematters.com/kidney-kitchen/{r["slug"]}'} for r in recipes.values()]}
page('kidney-kitchen/index.html', 'Kidney Kitchen | Recipes for CKD and Dialysis with Nutrition Facts',
     'Kidney-friendly Filipino and international recipes for CKD and dialysis, with a Nutrition Facts label for your plate, step-by-step cooking and market costs.',
     '/kidney-kitchen/', 'kidney-kitchen.jpg', 'Kidney Kitchen: recipes for CKD and dialysis', ld, hero, main, related(REL))

# ── Grocery list ──
hero = ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">' + crumbs() +
        '<div class="hero-tag">Kidney Kitchen · Market list</div><h1>Your grocery <em>list</em></h1>'
        '<p class="hero-sub">Everything for the recipes you picked, added up, grouped by section with market and supermarket prices. Tick items as you shop.</p>'
        '</div>' + hero_fig('kk-grocery', 'Photograph of a woven bayong bag and bilao tray on a market counter holding chicken, eggs, sayote, patola, misua, green beans, basil, ginger, garlic, onions, calamansi, malunggay and rice', 1536, 1024) + '</div></div></section>')
main = ('<main class="container kk" data-kk-grocery><section class="kk-sec" style="margin-top:0">'
        '<h2>What you are cooking</h2><div id="kk-plans"></div><div class="kk-gsum" id="kk-gsum"></div>'
        '<div class="kk-actions kk-noprint"><button type="button" class="kk-btn" id="kk-gprint">Print list</button><button type="button" class="kk-btn alt" id="kk-gsend" aria-expanded="false" aria-controls="kk-gexport">Send to Reminders or Notes</button><button type="button" class="kk-btn alt" id="kk-gshare">Share on Viber or copy</button><button type="button" class="kk-btn alt sm" id="kk-gclear">Untick all</button></div>'
        '<div class="kk-gexport kk-noprint" id="kk-gexport" hidden><h3>Put this list on your phone</h3><p class="kk-small">Copies only the items you still need to buy, one per line, so each becomes a box you can tick.</p><div class="kk-gexb"><button type="button" class="kk-btn" data-kk-copy="reminders">Copy for Reminders or Google Keep</button><button type="button" class="kk-btn alt" data-kk-copy="notes">Copy for Notes</button></div><p class="kk-small" id="kk-gxstat" role="status" aria-live="polite"></p><ul class="kk-gxtips"><li><b>iPhone Reminders:</b> open a list, tap <b>New Reminder</b>, then paste. Each line becomes its own reminder.</li><li><b>Google Keep (Android):</b> make a new list (the checkbox icon), tap the first item and paste. Each line becomes a checkbox.</li><li><b>iPhone Notes:</b> paste into a new note, select the items, then tap the checklist button.</li></ul></div><div class="kk-glist" id="kk-glist"></div><div class="kk-small" id="kk-gnote" style="margin-top:14px"></div>'
        '<p class="kk-small">Weights are what you buy. Bone-in chicken includes the bone (USDA SR Legacy refuse, about 32%). Rice is uncooked: 1 cup cooked rice needs about 56 g uncooked.</p></section>'
        + '<section class="kk-sec" id="kk-pantry"><h2>Pantry check: what I already have</h2><p class="kk-lead">Tick what is already in your fridge, freezer or cupboard. Those items drop off the list and the cost, and the Kidney Kitchen filter "Mostly from my pantry" uses them. Saved on this device.</p><div id="kk-pbody"></div></section>' + '</main>' + refs_html(REFS[3:4]))
page('kidney-kitchen/grocery-list.html', 'Grocery List | Kidney Kitchen', 'A market list for your Kidney Kitchen recipes, grouped by section with market and supermarket prices.',
     '/kidney-kitchen/grocery-list', 'kidney-kitchen.jpg', 'Kidney Kitchen grocery list', {'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'Kidney Kitchen grocery list'}, hero, main, related(REL[:4]))
