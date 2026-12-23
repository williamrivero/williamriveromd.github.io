#!/usr/bin/env python3
"""Build the Kidney Kitchen training lessons ("Learn to cook"), kept apart from the recipe build.

Writes (all flat in kidney-kitchen/, so the existing sitemap rule picks them up):
  kidney-kitchen/learn.html             /kidney-kitchen/learn            landing, 9 tracks
  kidney-kitchen/learn-basics.html      Track 1: kidney kitchen basics (leaching, phosphate additives, salt-free flavor)
  kidney-kitchen/learn-portions.html    Track 2: hand portions + protein, not on dialysis vs on dialysis
  kidney-kitchen/learn-prep.html        Track 3: food prep (knives, washing and soaking, refrigerator shelves, tenderizing)
  kidney-kitchen/learn-techniques.html  Track 4: gentle cooking technique cards (steam, braise, simmer, stir-fry, bake)
  kidney-kitchen/learn-flavor.html      Track 5: flavor without the salt (homemade seasonings, sauces, bagoong swap)
  kidney-kitchen/learn-skills.html      Track 6: sauces, baking and fixes (thickening, oils, baking, rescue, recipe makeover)
  kidney-kitchen/learn-mealprep.html    Track 7: meal prep and baon (storing extra portions, reheating, dialysis-day food)
  kidney-kitchen/learn-preserve.html    Track 8: preserve food safely (freeze, dry, quick pickle, canning safety)
  kidney-kitchen/learn-caregivers.html  Track 9: caregivers and cooks (batch prep, labels, allergens, IDDSI texture)
  assets/kidney-kitchen-learn.css|js
and adds one marked block (KK-LEARN-START/END) + a nav pill to kidney-kitchen/index.html, idempotently.
Run AFTER tools/kitchen/build_kitchen.py (which rewrites index.html):
  python3 tools/kitchen/build_kitchen.py && python3 tools/kitchen/build_lessons.py
Requested by William, Dec 20 2026 (items 1-4 of the training outline; no quizzes or certificates).
Every number on these pages comes from a listed source; worked examples are labeled as examples."""
import html, json, os, re
from page_cards import og as page_og
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
TEMPLATE = 'tools/kitchen/page_template.html'
PUB = '2026-12-20T12:00:00+08:00'
V = "20261223L7"
E = html.escape

tpl = open(TEMPLATE).read()
head = tpl[:tpl.find('</head>')]
head = re.sub(r'<style id="planner-css">.*?</style>', '', head, flags=re.S)
head = re.sub(r'\s*<script type="application/ld\+json" id="rcm-crumbs-ld">.*?</script>', '', head, flags=re.S)
head = re.sub(r'<title>.*?</title>.*?<script type="application/ld\+json">.*?</script>', '@@META@@', head, flags=re.S)
body0 = tpl[tpl.find('<body'):]
header = body0[:body0.find('</header>') + 9]
footer = '<footer class="guide-footer">\n<div class="footer-inner">\n<p class="rcm-attrib">© 2026 <a href="https://renalcarematters.com">renalcarematters.com</a> · <a href="/terms">Terms of use</a></p>\n</div>\n</footer>'
# Profile drawer on every Kitchen page (Dec 20 2026): the shared engine + Kitchen script, at the landing's asset version.
_KV = re.search(r'kidney-kitchen\.js\?v=([^"]+)', open('kidney-kitchen/index.html', encoding='utf-8').read()).group(1)
# Appearance button (theme and text size): same markup as build_kitchen.py, so the Tagalog builder translates it the same way.
APPEAR = ('<div class="float-controls no-print"><button id="darkToggle" class="float-btn" type="button" aria-label="Appearance: theme and text size" title="Appearance">'
          '<span class="float-tooltip">Appearance</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button></div>')
SCRIPTS = ('<script src="/assets/ckd-nutrition-core.js?v=11" defer></script>\n'
           f'<script src="/assets/kidney-kitchen.js?v={_KV}" defer></script>\n'
           f'<script src="/assets/kidney-kitchen-learn.js?v={V}" defer></script>\n'
           '<script src="/assets/guide-rail.fda2183cea.js" defer></script>')

# ── Sources (each verified: PubMed metadata or the publisher's own page, Dec 20 2026) ──
S = {
 'bethke': ('Bethke, P. C., &amp; Jansky, S. H. (2008). The effects of boiling and leaching on the content of potassium and other minerals in potatoes. <em>Journal of Food Science</em>, <em>73</em>(5), H80–H85.', 'https://doi.org/10.1111/j.1750-3841.2008.00782.x'),
 'mp2020': ('Martínez-Pineda, M., Yagüe-Ruiz, C., &amp; Vercet-Tormo, A. (2020). Is it possible to include potato in the diet of chronic kidney disease patients? New culinary alternatives for limiting potassium content. <em>Journal of Renal Nutrition</em>, <em>30</em>(3), 251–260.', 'https://doi.org/10.1053/j.jrn.2019.07.001'),
 'mp2016': ('Martínez-Pineda, M., Yagüe-Ruiz, C., Caverni-Muñoz, A., &amp; Vercet-Tormo, A. (2016). Reduction of potassium content of green bean pods and chard by culinary processing: Tools for chronic kidney disease. <em>Nefrología</em>, <em>36</em>(4), 427–432.', 'https://doi.org/10.1016/j.nefro.2016.03.022'),
 'picq': ('Picq, C., Asplanato, M., Bernillon, N., Fabre, C., Roubeix, M., &amp; Ricort, J.-M. (2014). Effects of water soaking and/or sodium polystyrene sulfonate addition on potassium content of foods. <em>International Journal of Food Sciences and Nutrition</em>, <em>65</em>(6), 673–677.', 'https://doi.org/10.3109/09637486.2014.908172'),
 'benini': ('Benini, O., D’Alessandro, C., Gianfaldoni, D., &amp; Cupisti, A. (2011). Extra-phosphate load from food additives in commonly eaten foods: A real and insidious danger for renal patients. <em>Journal of Renal Nutrition</em>, <em>21</em>(4), 303–308.', 'https://doi.org/10.1053/j.jrn.2010.06.021'),
 'sherman': ('Sherman, R. A., &amp; Mehta, O. (2009). Phosphorus and potassium content of enhanced meat and poultry products: Implications for patients who receive dialysis. <em>Clinical Journal of the American Society of Nephrology</em>, <em>4</em>(8), 1370–1373.', 'https://doi.org/10.2215/CJN.02830409'),
 'kz': ('Kalantar-Zadeh, K., Gutekunst, L., Mehrotra, R., Kovesdy, C. P., Bross, R., Shinaberger, C. S., Noori, N., Hirschberg, R., Benner, D., Nissenson, A. R., &amp; Kopple, J. D. (2010). Understanding sources of dietary phosphorus in the treatment of patients with chronic kidney disease. <em>Clinical Journal of the American Society of Nephrology</em>, <em>5</em>(3), 519–530.', 'https://doi.org/10.2215/CJN.06080809'),
 'greer': ('Greer, R. C., Marklund, M., Anderson, C. A. M., Cobb, L. K., Dalcin, A. T., Henry, M., &amp; Appel, L. J. (2020). Potassium-enriched salt substitutes as a means to lower blood pressure: Benefits and risks. <em>Hypertension</em>, <em>75</em>(2), 266–274.', 'https://doi.org/10.1161/HYPERTENSIONAHA.119.13241'),
 'uribarri': ('Uribarri, J., Woodruff, S., Goodman, S., Cai, W., Chen, X., Pyzik, R., Yong, A., Striker, G. E., &amp; Vlassara, H. (2010). Advanced glycation end products in foods and a practical guide to their reduction in the diet. <em>Journal of the American Dietetic Association</em>, <em>110</em>(6), 911–916.e12.', 'https://doi.org/10.1016/j.jada.2010.03.018'),
 'kdoqi': ('Ikizler, T. A., Burrowes, J. D., Byham-Gray, L. D., Campbell, K. L., Carrero, J.-J., Chan, W., Fouque, D., Friedman, A. N., Ghaddar, S., Goldstein-Fuchs, D. J., Kaysen, G. A., Kopple, J. D., Teta, D., Wang, A. Y.-M., &amp; Cuppari, L. (2020). KDOQI clinical practice guideline for nutrition in CKD: 2020 update. <em>American Journal of Kidney Diseases</em>, <em>76</em>(3 Suppl 1), S1–S107.', 'https://doi.org/10.1053/j.ajkd.2020.05.006'),
 'kdigo': ('Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. (2024). KDIGO 2024 clinical practice guideline for the evaluation and management of chronic kidney disease. <em>Kidney International</em>, <em>105</em>(4S), S117–S314.', 'https://doi.org/10.1016/j.kint.2023.10.018'),
 'niddk': ('National Institute of Diabetes and Digestive and Kidney Diseases. (2025). <em>Healthy eating for adults with chronic kidney disease</em> (last reviewed January 2025). U.S. Department of Health and Human Services.', 'https://www.niddk.nih.gov/health-information/kidney-disease/chronic-kidney-disease-ckd/eating-nutrition'),
 'bertino': ('Bertino, M., Beauchamp, G. K., &amp; Engelman, K. (1982). Long-term reduction in dietary sodium alters the taste of salt. <em>The American Journal of Clinical Nutrition</em>, <em>36</em>(6), 1134–1144.', 'https://doi.org/10.1093/ajcn/36.6.1134'),
 'akf': ('American Kidney Fund. (2025). <em>A guide to smart serving and portion sizes</em>. Kidney Kitchen, American Kidney Fund.', 'https://kitchen.kidneyfund.org/wp-content/uploads/2025/07/SmartPortion-Final-July-2025.pdf'),
 'usda': ('U.S. Department of Agriculture, Agricultural Research Service. (2018). <em>FoodData Central: SR Legacy</em>.', 'https://fdc.nal.usda.gov/'),
 'fsis': ('U.S. Department of Agriculture, Food Safety and Inspection Service. (n.d.). <em>Leftovers and food safety</em>.', 'https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/leftovers-and-food-safety'),
 'temps': ('FoodSafety.gov. (n.d.). <em>Cook to a safe minimum internal temperature</em>. U.S. Department of Health and Human Services.', 'https://www.foodsafety.gov/food-safety-charts/safe-minimum-internal-temperatures'),
 'eatright': ('Begun, R. (2020, reviewed 2025). <em>Preventing cross-contact at home</em>. Academy of Nutrition and Dietetics.', 'https://www.eatright.org/homefoodsafety/four-steps/separate/preventing-cross-contact-at-home'),
 'iddsi17': ('Cichero, J. A. Y., Lam, P., Steele, C. M., Hanson, B., Chen, J., Dantas, R. O., Duivestein, J., Kayashita, J., Lecko, C., Murray, J., Pillay, M., Riquelme, L., &amp; Stanschus, S. (2017). Development of international terminology and definitions for texture-modified foods and thickened fluids used in dysphagia management: The IDDSI framework. <em>Dysphagia</em>, <em>32</em>(2), 293–314.', 'https://doi.org/10.1007/s00455-016-9758-y'),
 'iddsi19': ('International Dysphagia Diet Standardisation Initiative. (2019). <em>Complete IDDSI framework: Detailed definitions 2.0</em>.', 'https://iddsi.org/framework'),
 'fdaph': ('Food and Drug Administration Philippines. (2023). <em>FDA Circular No. 2023-009: Nutrition labeling reference values (PDRI 2015)</em>.', 'https://www.fda.gov.ph/'),
}

def refs_html(keys):
    lis = ''.join(f'<li>{S[k][0]} <a href="{S[k][1]}" target="_blank" rel="noopener">{E(S[k][1])}</a></li>' for k in keys)
    return (f'<section class="ref-section" style="max-width:860px;margin:8px auto 0;padding:0 32px;"><details class="ref-acc" style="border:1px solid var(--border);border-radius:12px;background:var(--white);overflow:hidden;">'
            f'<summary style="cursor:pointer;padding:15px 20px;font-family:Inter,system-ui,sans-serif;font-weight:600;font-size:15px;color:var(--text);display:flex;gap:10px;">References<span style="margin-left:auto;font-weight:500;font-size:12px;color:var(--text-muted);">{len(keys)} sources</span></summary>'
            f'<ol style="margin:0;padding:4px 26px 18px 44px;font-size:13.5px;line-height:1.75;color:var(--text-mid);">{lis}</ol></details>'
            '<p style="font-size:13px;color:var(--text-muted);margin:12px 4px 0;">For general information only. These lessons support, and do not replace, advice from your doctor, nephrologist and dietitian.</p></section>')

def cite(*keys):
    """Inline source marker: numbers match the page's References list order."""
    return '<sup class="kkl-src">[' + ', '.join(str(PAGE_REFS.index(k) + 1) for k in keys) + ']</sup>'

def meta(title, desc, path, alt, ld):
    url = 'https://renalcarematters.com' + path
    og, alt = page_og(path.rsplit('/', 1)[1])  # each page has its own share card
    return (f'<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{E(title)}</title>\n'
            f'<meta name="description" content="{E(desc)}">\n<link rel="canonical" href="{url}">\n'
            f'<meta property="og:title" content="{E(title)}">\n<meta property="og:description" content="{E(desc)}">\n<meta property="og:url" content="{url}">\n'
            f'<meta property="og:site_name" content="Renal Care Matters">\n<meta property="og:type" content="article">\n<meta property="article:published_time" content="{PUB}">\n'
            f'<meta property="og:locale" content="en_PH">\n<meta property="og:image" content="https://renalcarematters.com/images/og/{og}">\n'
            f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="{E(alt)}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="https://renalcarematters.com/images/og/{og}">\n'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
            f'<link rel="stylesheet" href="/assets/kidney-kitchen.css?v={_KV}">\n<link rel="stylesheet" href="/assets/kidney-kitchen-learn.css?v={V}">')

def crumbs(cur, mid=True):
    m = '<a href="/kidney-kitchen/learn">Learn to cook</a><span aria-hidden="true">›</span>' if mid else ''
    return ('<nav class="rcm-crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span>'
            f'<a href="/kidney-kitchen/">Kidney Kitchen</a><span aria-hidden="true">›</span>{m}<span aria-current="page">{E(cur)}</span></nav>')

def hero_fig(img, alt, w=1536, h=1024):
    return (f'<figure class="hero-figure"><div class="hero-vignette"><picture><source srcset="/images/kitchen/{img}-800.webp 800w, /images/kitchen/{img}.webp {w}w" sizes="(max-width: 640px) 67vw, (max-width: 900px) 100vw, 860px" type="image/webp">'
            f'<img src="/images/kitchen/{img}.webp" alt="{E(alt)}" width="{w}" height="{h}" fetchpriority="high" loading="eager" decoding="async"></picture></div></figure>')

def related(items):
    cards = ''.join(f'<a class="related-card" href="{h}"><div class="related-card-tag">{E(tag)}</div><div class="related-card-title">{E(t)}</div><div class="related-card-desc">{E(d)}</div></a>' for h, tag, t, d in items)
    return f'<div class="related-guides"><div class="container"><h2>Related</h2><div class="related-cards">{cards}</div></div></div>'

TRACKS = [
    ('learn-basics', '1', 'Kidney kitchen basics', 'Know which limits apply to you, lower potassium in Filipino foods, spot phosphate additives on labels, cut salt without losing flavor, use canned food well, and count the fluid hiding in food.', 'kk-pinakbet',
     ['Start here: which limits apply to you', 'Potassium: know your foods and leach root crops', 'Spot phosphate additives on labels', 'Less salt, more flavor', 'Canned, frozen and dried food', 'Fluid hiding in food', 'Quick answers']),
    ('learn-portions', '2', 'Portions and protein', 'Hand-size portions and how much protein, with separate guidance for people not on dialysis and people on dialysis.', 'kk-tinola',
     ['Portions you can see', 'Not on dialysis', 'On dialysis', 'Protein in common foods', 'One pot, different plates']),
    ('learn-prep', '3', 'Food prep', 'What to do before you light the stove: cut safely, wash and soak, put each food in the right place in the ref, and make tough meat tender.', 'kk-chopped-salad',
     ['Knives, cuts and basic tools', 'Wash, peel and soak', 'Where each food goes in the ref', 'Tender meat without the powder']),
    ('learn-techniques', '4', 'Cook gently, taste more', 'Six step cards: steaming, braising, simmering, quick stir-fry, baking and gentle pan cooking. Plus the air fryer on lower heat, the microwave, and monggo, beans and tofu. No deep frying, no high-heat grilling.', 'kk-steamed-fish',
     ['Why gentle heat', 'Steaming', 'Braising', 'Simmering', 'Quick stir-fry', 'Baking and oven roasting', 'Gentle pan cooking', 'Air fryer on lower heat', 'Microwave cooking and reheating', 'Instead of frying or inihaw', 'Monggo, beans and tofu']),
    ('learn-flavor', '5', 'Flavor without the salt', 'Better toyo and patis choices, and your own seasonings: mushroom powder, ginisa mix, chicken cubes, tomato sauce, ketchup, an oyster-style sauce, sampalok powder for sinigang, and dried alamang instead of bagoong.', 'kk-kare-kare',
     ['Choose your toyo, patis and MSG', 'Make toyo and patis go further', 'Umami: mushroom powder and MSG', 'Your own ginisa mix', 'Chicken flavor without the cube', 'Tomato sauce and paste', 'Homemade ketchup, tomato and banana', 'Dried alamang instead of bagoong', 'Oyster sauce, with less salt', 'Your own sampalok powder for sinigang']),
    ('learn-skills', '6', 'Sauces, baking and fixes', 'Thicken a sauce, choose your oil, bake without phosphate, rescue a dish that went wrong, and turn a family recipe into a kidney-friendly one.', 'kk-chop-suey',
     ['Thicken sauces and soups', 'Choose and use oils and fats', 'Baking without phosphate', 'Rescue a dish', 'Make your own recipe kidney-friendly']),
    ('learn-mealprep', '7', 'Meal prep and baon', 'Cook once and store the other plates safely, reheat them well, and pack baon for dialysis or work so you need less fast food.', 'kk-chicken-adobo-classic',
     ['Cook once, eat four times', 'Store the other three plates', 'Rice needs its own rule', 'Thaw and reheat', 'Baon without a refrigerator', 'Baon for dialysis day', 'A weekend cooking plan']),
    ('learn-preserve', '8', 'Preserve food safely', 'Freeze, dry and quick-pickle food with little or no salt, and know why home canning of meat, fish and vegetables can be dangerous.', 'kk-atchara',
     ['Which method for which food', 'Freeze it', 'Dry it', 'Quick atchara without salt', 'Home canning: what is safe']),
    ('learn-caregivers', '9', 'For caregivers and cooks', 'Safe handling of raw chicken and fish, batch prep, the Nutrition Facts panel, allergens, softer textures (IDDSI), cooking through a typhoon or brownout, and what to cook when appetite is poor or food tastes wrong.', 'kk-arroz-caldo',
     ['Handle raw chicken and fish safely', 'Batch prep for the week', 'Read the Nutrition Facts panel', 'Keep allergens apart', 'Softer textures for swallowing (IDDSI)', 'Typhoon and brownout kitchen', 'Poor appetite and changed taste']),
]

def track(slug):
    return next(x for x in TRACKS if x[0] == slug)
REL = [('/kidney-kitchen/', 'Recipes', 'Kidney Kitchen recipes', 'Filipino and everyday recipes, each with a Nutrition Facts label for your plate.'),
       ('/guides/calc-ckd-nutrition-rx', 'Tool', 'Nutrition Calculator & Meal Planner', 'Daily targets and a 7-day plan from the same profile.'),
       ('/guides/ckd-label-scanner', 'Tool', 'Food Label Scanner', 'Check a packaged food label for sodium and additives.'),
       ('/guides/filipino-food-comparison', 'Guide', 'Compare Filipino Foods', 'Potassium, phosphorus and sodium side by side.')]

# One photo per lesson, placed under the lesson's opening line. Keys are "<track>/<lesson id>".
SHOTS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'learn_images.json'), encoding='utf-8'))

def shot(key):
    x = SHOTS[key]
    return (f'<figure class="kkl-shot"><picture><source srcset="/images/kitchen/{x["img"]}-800.webp 800w, /images/kitchen/{x["img"]}.webp 1536w" sizes="(max-width: 760px) 94vw, 720px" type="image/webp">'
            f'<img src="/images/kitchen/{x["img"]}-800.webp" alt="{E(x["alt"])}" width="1536" height="1024" loading="lazy" decoding="async"></picture><figcaption>{E(x["cap"])}</figcaption></figure>')

# Portion photos that sit inside a card (Track 2), by name after "kkl-portions-".
PORTION_ALT = {'palm': 'An open hand beside a cooked chicken breast piece the size of its palm',
               'fist': 'A closed fist beside a half-cup measuring cup of cooked vegetables',
               'cup': 'A one-cup measuring cup of cooked rice beside the same amount of rice on a dinner plate',
               'plate-nd': 'Dinner plate with 1 cup of rice, pechay and a small piece of steamed fish',
               'plate-hd': 'The same plate with a piece of steamed fish more than twice as big',
               'plate-family': 'The same plate with the largest piece of steamed fish'}

def pic(name):
    b = f'/images/kitchen/kkl-portions-{name}'
    return f'<img class="kkl-pic" src="{b}-800.webp" srcset="{b}-800.webp 800w, {b}.webp 1536w" sizes="(max-width: 640px) 92vw, 380px" alt="{PORTION_ALT[name]}" width="1536" height="1024" loading="lazy" decoding="async">'

def add_shots(slug, main):
    track = slug.replace('learn-', '', 1)
    def one(m):
        key = f'{track}/{m[1]}'
        if key not in SHOTS: return m[0]
        lead = re.search(r'<p class="kk-lead[^>]*>.*?</p>', m[0], re.S) or re.search(r'</h2>(?:<span class="kkl-local">.*?</span></div>)?', m[0], re.S)
        return m[0][:lead.end()] + shot(key) + m[0][lead.end():]
    return re.sub(r'<section class="kk-sec kkl-lesson" id="([^"]+)".*?</section>', one, main, flags=re.S)

def page(slug, title, desc, alt, hero, main, keys, rel=REL):
    main = add_shots(slug, main)
    path = '/kidney-kitchen/' + slug
    ld = {'@context': 'https://schema.org', '@type': 'LearningResource' if slug != 'learn' else 'Course', 'name': title.split(' | ')[0], 'description': desc,
          'url': 'https://renalcarematters.com' + path, 'inLanguage': 'en', 'educationalLevel': 'Beginner', 'isAccessibleForFree': True,
          'publisher': {'@type': 'Organization', 'name': 'Renal Care Matters', 'url': 'https://renalcarematters.com/'}}
    if slug == 'learn':
        ld['provider'] = ld['publisher']
        ld['hasPart'] = [{'@type': 'LearningResource', 'name': t[2], 'url': f'https://renalcarematters.com/kidney-kitchen/{t[0]}'} for t in TRACKS]
    cl = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://renalcarematters.com/'},
          {'@type': 'ListItem', 'position': 2, 'name': 'Kidney Kitchen', 'item': 'https://renalcarematters.com/kidney-kitchen/'},
          {'@type': 'ListItem', 'position': 3, 'name': 'Learn to cook', 'item': 'https://renalcarematters.com/kidney-kitchen/learn'}]
    if slug != 'learn':
        cl.append({'@type': 'ListItem', 'position': 4, 'name': title.split(' | ')[0], 'item': 'https://renalcarematters.com' + path})
    bl = '\n<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': cl}, ensure_ascii=False) + '</script>'
    out = (head.replace('@@META@@', meta(title, desc, path, alt, ld) + bl) + '</head>\n' + header + '\n' + hero + '\n' + main + '\n'
           + refs_html(keys) + '\n' + related(rel) + '\n' + footer + '\n' + APPEAR + '\n' + SCRIPTS + '\n</body>\n</html>\n')
    open(f'kidney-kitchen/{slug}.html', 'w').write(out)
    print('wrote', f'kidney-kitchen/{slug}.html', len(out))

def track_hero(t, sub):
    slug, n, name, d, img, _ = t
    return (f'<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">{crumbs(name)}'
            f'<div class="hero-tag">Kidney Kitchen · Track {n} of {len(TRACKS)}</div><h1>{E(name)}</h1><p class="hero-sub">{sub}</p>'
            f'<div class="kk-chips"><span class="kk-chip">Pre-dialysis and dialysis</span><span class="kk-chip">{len(t[5])} lessons</span><span class="kk-chip">Free, no sign-up</span></div>'
            f'</div>{hero_fig(img, ALTS[img])}</div></div></section>')

ALTS = {'kk-chopped-salad': 'Photograph of a chopped salad with evenly cut vegetables and chicken',
        'kk-chop-suey': 'Photograph of a plate of chicken chop suey with evenly cut vegetables and rice',
        'kk-pinakbet': 'Photograph of a bowl of lower-potassium pinakbet with squash, string beans, eggplant and okra',
        'kk-steamed-fish': 'Photograph of a steamed white fish fillet topped with julienned ginger and scallions, with blanched bok choy and rice',
        'kk-tinola': 'Photograph of a bowl of tinolang manok with sayote and malunggay leaves',
        'kk-arroz-caldo': 'Photograph of a bowl of arroz caldo with chicken, toasted garlic and green onion',
        'kk-kare-kare': 'Photograph of a clay pot of chicken kare-kare with eggplant, string beans and greens in peanut sauce, with rice',
        'kk-chicken-adobo-classic': 'Photograph of a plate of chicken adobo with white rice and blanched bok choy',
        'kk-atchara': 'Photograph of a plate of steamed fish, white rice and atchara, with a jar of atchara behind it',
        'kk-hero': 'Photograph of a Filipino home kitchen counter in natural window light with a pot of tinolang manok, steamed fish with ginger and green onion, rice, sayote, calamansi, garlic and onions'}

def nav(items):
    return '<nav class="nav-strip" aria-label="On this page"><div class="nav-pills">' + ''.join(f'<a class="nav-pill" href="#{a}">{E(t)}</a>' for a, t in items) + '</div></nav>'

def lesson(id_, n, title, body, track):
    return (f'<section class="kk-sec kkl-lesson" id="{id_}" data-kkl="{track}:{id_}"><div class="section-tag">Lesson {n}</div><h2>{title}</h2>{body}'
            f'<label class="kkl-done kk-noprint"><input type="checkbox" data-kkl-done="{track}:{id_}"> I have read this lesson</label></section>')

ICONS = {'kid': ('alert-teal', '💡'), 'chef': ('alert-green', '🍳'), 'warn': ('alert-amber', '⚠️'), 'stop': ('alert-red', '⛔'), 'ok': ('alert-green', '✅')}

def steps(title, items, cls=''):
    body = ''.join(f'<div class="step"><div class="step-num">{i}</div><div class="step-body"><h4>{t}</h4><p>{d}</p></div></div>'
                   for i, (t, d) in enumerate(items, 1))
    return f'<div class="kkl-card {cls}"><h3>{title}</h3><div class="steps">{body}</div></div>'

def facts(rows):
    return '<div class="stat-grid kkl-stats">' + ''.join(f'<div class="stat-card"><div class="stat-number">{a}</div><div class="stat-label">{b}</div></div>' for a, b in rows) + '</div>'

def note(kind, label, text):
    cls, icon = ICONS[kind]
    return (f'<div class="alert {cls} kkl-alert"><div class="alert-icon" aria-hidden="true">{icon}</div>'
            f'<div class="alert-body"><h4>{label.rstrip(":")}</h4><p>{text[:1].upper() + text[1:]}</p></div></div>')

def bullets(kind, label, items):
    cls, icon = ICONS[kind]
    lis = ''.join(f'<li>{x}</li>' for x in items)
    return (f'<div class="alert {cls} kkl-alert"><div class="alert-icon" aria-hidden="true">{icon}</div>'
            f'<div class="alert-body"><h4>{label}</h4><ul>{lis}</ul></div></div>')

def table(head, rows, cap='', cls=''):
    th = ''.join(f'<th scope="col">{h}</th>' for h in head)
    import re as _re
    lab = [_re.sub('<[^>]+>', '', h) for h in head]
    tr = ''.join('<tr>' + ''.join(f'<td data-label="{lab[i].replace(chr(34), '&quot;')}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    capt = f'<p class="kkl-cap">{cap}</p>' if cap else ''
    return f'<div class="table-wrap kkl-tw {cls}"><table class="lab-table"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>{capt}'

def checklist(title, items):
    return f'<div class="checklist kkl-check"><h4>{title}</h4><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>'

def faq(items):
    return ''.join(f'<div class="faq-item"><details><summary class="faq-q">{q}</summary><div class="faq-a">{a}</div></details></div>' for q, a in items)

def cards(items, cls='kkl-who'):
    return f'<div class="{cls}">' + ''.join(f'<div><b>{t}</b><span>{d}</span></div>' for t, d in items) + '</div>'


def tip_links(pairs):
    return '<p class="kkl-try"><b>Try it:</b> ' + ' · '.join(f'<a href="/kidney-kitchen/{s}">{E(t)}</a>' for s, t in pairs) + '</p>'

# ═══════════════════════ Track 1: basics ═══════════════════════
# Added for the Dec 22 2026 lessons (each read at the source or in PubMed that day)
S['deabreu'] = ('de Abreu, D. B. V., Picard, K., Klein, M. R. S. T., Gadas, O. M., Richard, C., &amp; Barreto Silva, M. I. (2023). Soaking to reduce potassium and phosphorus content of foods. <em>Journal of Renal Nutrition</em>, <em>33</em>(1), 165–171.', 'https://doi.org/10.1053/j.jrn.2022.06.010')
S['vermeulen'] = ('Vermeulen, R. T., Sedor, F. A., &amp; Kimm, S. Y. (1983). Effect of water rinsing on sodium content of selected foods. <em>Journal of the American Dietetic Association</em>, <em>82</em>(4), 394–396.', 'https://pubmed.ncbi.nlm.nih.gov/6833685/')
S['mpbeans'] = ('Martínez-Pineda, M., Yagüe-Ruiz, C., Caverni-Muñoz, A., &amp; Vercet-Tormo, A. (2019). Cooking legumes: A way for their inclusion in the renal patient diet. <em>Journal of Renal Nutrition</em>, <em>29</em>(2), 118–125.', 'https://doi.org/10.1053/j.jrn.2018.08.001')
S['cupisti'] = ('Cupisti, A., &amp; Kalantar-Zadeh, K. (2013). Management of natural and added dietary phosphorus burden in kidney disease. <em>Seminars in Nephrology</em>, <em>33</em>(2), 180–190.', 'https://doi.org/10.1016/j.semnephrol.2012.12.018')
S['cdccan'] = ('Centers for Disease Control and Prevention. (n.d.). <em>Home-canned foods</em>.', 'https://www.cdc.gov/botulism/prevention/home-canned-foods.html')
S['niddkhd'] = ('National Institute of Diabetes and Digestive and Kidney Diseases. (n.d.). <em>Eating &amp; nutrition for hemodialysis</em>. U.S. Department of Health and Human Services.', 'https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis/eating-nutrition')
S['akffluid'] = ('American Kidney Fund. (n.d.). <em>Fluids and kidney disease</em>. Kidney Kitchen, American Kidney Fund.', 'https://kitchen.kidneyfund.org/fluids-and-kidney-disease/')
S['nkffluid'] = ('National Kidney Foundation. (n.d.). <em>6 tips to maintain dialysis fluid restrictions</em>.', 'https://www.kidney.org/news-stories/dos-and-don-ts-fluid-management-kidney-disease')
S['usdawash'] = ('U.S. Department of Agriculture. (n.d.). <em>Washing raw poultry: Our science, your choice</em>.', 'https://www.usda.gov/article/washing-raw-poultry-our-science-your-choice')
S['foursteps'] = ('FoodSafety.gov. (n.d.). <em>4 steps to food safety</em>. U.S. Department of Health and Human Services.', 'https://www.foodsafety.gov/keep-food-safe/4-steps-to-food-safety')
S['atrisk'] = ('FoodSafety.gov. (n.d.). <em>People at risk: Those with weakened immune systems</em>. U.S. Department of Health and Human Services.', 'https://www.foodsafety.gov/people-at-risk/people-with-weakened-immune-systems')
S['thaw'] = ('Clemson Cooperative Extension, Home &amp; Garden Information Center. (n.d.). <em>How to thaw food safely</em>.', 'https://hgic.clemson.edu/factsheet/how-to-thaw-food-safely/')
S['fdaout'] = ('U.S. Food and Drug Administration. (n.d.). <em>Food and water safety during power outages and floods</em>.', 'https://www.fda.gov/food/buy-store-serve-safe-food/food-and-water-safety-during-power-outages-and-floods')
S['cdcout'] = ('Centers for Disease Control and Prevention. (n.d.). <em>What to do to protect yourself during a power outage</em>.', 'https://www.cdc.gov/natural-disasters/response/what-to-do-protect-yourself-during-a-power-outage.html')
S['storm'] = ('FoodSafety.gov. (n.d.). <em>What’s your food safety plan for hurricane season?</em> U.S. Department of Health and Human Services.', 'https://www.foodsafety.gov/blog/whats-your-food-safety-plan-hurricane-season')
S['nkfem'] = ('National Kidney Foundation. (n.d.). <em>Emergency meal planning for patients on dialysis</em>.', 'https://www.kidney.org/kidney-topics/emergency-meal-planning-patients-dialysis')
PAGE_REFS = ['kdoqi', 'kdigo', 'niddk', 'usda', 'bethke', 'mp2020', 'picq', 'mp2016', 'kz', 'benini', 'sherman', 'bertino', 'greer', 'deabreu', 'vermeulen', 'cdccan', 'niddkhd', 'akffluid', 'nkffluid']
t = track('learn-basics')
USDA_NOTE = 'Values from USDA FoodData Central (SR Legacy), raw food, rounded. Real food varies by variety, ripeness and size.'
b0 = (
 '<p class="kk-lead">A kidney diet is not one list of banned foods. Which nutrients you need to watch, and by how much, depends on your blood tests, '
 'your stage of chronic kidney disease (CKD), whether you are on dialysis, and your medicines. KDOQI 2020 advises adjusting potassium and phosphorus '
 f'in the diet to keep your own blood levels in the normal range, rather than one fixed limit for everyone.{cite("kdoqi")}</p>'
 + facts([('2,000 mg', f'sodium a day at most: the KDIGO 2024 advice for people with CKD.{cite("kdigo")}'),
          ('1,413 mg', f'sodium in 1 tablespoon of patis, most of a day’s allowance.{cite("usda")}'),
          ('600 mg', f'potassium in 1 cup (240 mL) of buko juice.{cite("usda")}')])
 + table(['Nutrient', 'Why it matters', 'Where it hides in Filipino meals', 'Who sets your limit'], [
     ['<b>Potassium</b>', 'Too much in the blood can cause heart and muscle problems.', 'Root crops, saba and lakatan, buko juice, kalabasa, talbos ng kamote, tomato paste', 'Your doctor, from your blood potassium'],
     ['<b>Phosphorus</b>', 'Too much can harm blood vessels and make bones thin and weak.', 'Processed meats, cheese spreads, cola and ready mixes (added phosphate); protein foods', 'Your doctor, from your blood phosphate'],
     ['<b>Sodium</b>', 'Makes the body hold fluid, which raises blood pressure and causes swelling.', 'Patis, toyo, bagoong, seasoning cubes and granules, cured and canned foods', 'KDIGO 2024: under 2 g a day; your doctor may set your fluid'],
     ['<b>Protein</b>', 'Too much leaves more waste in the blood; too little leads to malnutrition.', 'Chicken, fish, eggs, tofu, beans', 'See <a href="/kidney-kitchen/learn-portions">Track 2</a>']],
   f'Why it matters: NIDDK, Healthy eating for adults with CKD (reviewed January 2025).{cite("niddk")}', 'kkl-stack')
 + note('warn', 'Do not cut out foods on your own', f'Cutting too many foods can leave you underfed, and poor intake is a problem of its own in CKD. KDOQI 2020 recommends that a dietitian plan your kidney diet with you.{cite("kdoqi")}')
 + checklist('Questions to bring to your next checkup', ['What were my last potassium and phosphate results? Do I need to limit either one right now?',
              'How much sodium a day is right for me? Do I also have a fluid limit?',
              'How much protein should I eat for my stage of kidney disease? (See <a href="/kidney-kitchen/learn-portions">Track 2</a>.)',
              'Do I take a phosphate binder? With which meals?',
              'Do any of my medicines raise potassium?',
              'Is a “lite” or potassium-based salt substitute safe for me?',
              'Can I see a dietitian who works with kidney patients?'])
 + '<p class="kk-small">Write the answers on a printed copy of this page, or save your targets in the <a href="/guides/calc-ckd-nutrition-rx">Nutrition Calculator</a> profile.</p>'
)
b1 = (
 '<p class="kk-lead">Potatoes, kamote, gabi and other root crops are rich in potassium. If your doctor has told you your potassium is high, or has put you on a potassium limit, '
 'two things help most: knowing which foods carry the most, and cooking root crops the right way, which removes a large share of it.</p>'
 + '<h3 class="kkl-h3">Know your foods</h3>'
 + table(['Root crop (raw)', 'Potassium in 1 cup, cubed'], [
     ['Ube (purple yam)', '1,224 mg'], ['Potato (patatas)', '638 mg'], ['Gabi (taro)', '615 mg'], ['Kamoteng kahoy (cassava)', '558 mg'], ['Kamote (sweet potato)', '448 mg']],
   USDA_NOTE + cite('usda'), 'kkl-num kkl-stack')
 + table(['Vegetables, potassium per 100 g raw', 'Foods'], [
     ['<b>Under 200 mg</b>', 'Sayote 125 · patola 139 · pipino (cucumber) 147 · upo 150 · singkamas 150 · repolyo (cabbage) 170'],
     ['<b>200 to 299 mg</b>', 'Talong 229 · kamatis 237 · sitaw 240 · pechay 252 · ampalaya 296'],
     ['<b>300 mg or more</b>', 'Kangkong 312 · malunggay 337 · kalabasa 340 · talbos ng kamote 508']],
   'Portion size matters as much as the food: a large serving of a lower-potassium food can carry more potassium than a small serving of a higher one.' + cite('niddk') + ' Leafy greens are light: 1 cup of raw kangkong weighs about 56 g, so a cup carries about 175 mg. ' + USDA_NOTE + cite('usda'), 'kkl-stack')
 + table(['Fruit or drink', 'Amount', 'Potassium'], [
     ['Apple', '1 medium (180 g)', '193 mg'], ['Watermelon (pakwan)', '1 cup diced', '170 mg'], ['Pineapple (pinya)', '1 cup chunks', '180 mg'],
     ['Orange (dalandan)', '1 piece (130 g)', '235 mg'], ['Ripe papaya', '1 cup cubed', '264 mg'], ['Ripe mango', '1 cup sliced', '277 mg'],
     ['Lakatan or latundan', '1 piece (100 g)', '358 mg'], ['Saba', '1 piece (100 g)', '487 mg'], ['Avocado', 'half (100 g)', '485 mg'], ['Buko juice', '1 cup (240 mL)', '600 mg']],
   USDA_NOTE + cite('usda'), 'kkl-num kkl-stack')
 + '<h3 class="kkl-h3">Cook root crops the right way</h3>'
 + facts([('About 50%', f'less potassium after boiling potato cut into cubes.{cite("bethke")}'), ('About 75%', f'less after boiling shredded potato.{cite("bethke")}'),
          ('Up to 70%', f'less when cooked potato is soaked again in fresh water.{cite("mp2020")}'), ('About 73%', f'less after boiling potato in a large amount of water.{cite("picq")}'),
          ('Little change', f'from soaking raw potato in cold water alone.{cite("bethke", "mp2020")}')])
 + steps('Step card: double-boil root crops', [
     ('Peel and cut small.', 'Cubes about 1 cm, thin slices or shreds. Smaller pieces lose more potassium, because more surface touches the water.'),
     ('Rinse.', 'Rinse the pieces under running water.'),
     ('Boil in a big pot of water.', 'Use far more water than vegetable. Boil until just tender.'),
     ('Drain and throw the water away.', 'The potassium is now in that water. Never use it for soup, sauce or rice.'),
     ('Cook or soak again in fresh water.', 'Bring fresh water to a boil and cook a few minutes more, or soak the cooked pieces in fresh warm water, then drain again.'),
     ('Now season and finish the dish.', 'Add the leached pieces to your guisado, sinigang or salad near the end of cooking.')])
 + '<div class="kkl-card"><h3>Short on time: the hot soak</h3>'
   f'<p>In a 2023 laboratory study, cut food was soaked for 5 to 10 minutes in water that had just boiled, using 5 parts water to 1 part food, then drained. Potassium fell by 40 to 49% in leafy greens and by 30 to 39% in other vegetables, chicken and fish. Root crops lost only 10 to 20%.{cite("deabreu")} '
   'So the hot soak suits greens and sliced vegetables. For potato, gabi and kamote, boil as above.</p></div>'
 + '<div class="kkl-card kkl-example"><h3>Worked example: one cup of potato</h3>'
   f'<p>1 cup of raw potato cubes has about <b>638 mg</b> of potassium.{cite("usda")} Boiling cubes removed about half in the study above,{cite("bethke")} '
   'so roughly <b>320 mg</b> is left in the cup you eat. Shredding before boiling, or a second boil, takes it lower. It is an estimate, not a lab result, '
   'and it is still not zero: keep to the portion your care team gives you.</p></div>'
 + bullets('warn', 'Common mistakes', [
     'Using the boiling water for soup, gravy or rice. The potassium you removed goes straight back in.',
     f'Soaking whole raw potatoes and calling it done. Soaking raw potato alone changes little.{cite("bethke", "mp2020")}',
     'Eating a double serving because it was leached. Leaching lowers potassium; it does not remove it.',
     'Forgetting drinks. Buko juice and fruit shakes can carry as much potassium as a whole meal.'])
 + note('kid', 'Good to know:', f'Boiling also lowers phosphorus, magnesium, zinc and iron in the potato,{cite("bethke")} and frozen vegetables lose more potassium on cooking than fresh ones.{cite("mp2016")} '
        'The studies measured potatoes, green beans and chard. Kamote, gabi, ube and cassava were not measured, so treat the same method as helpful, and still keep to your portion.')
 + note('chef', 'Chef note:', 'Leached potato is bland and soft. Finish it with toasted garlic, black pepper, calamansi or herbs, and add it late so it keeps its shape.')
)
b2 = (
 '<p class="kk-lead">Phosphorus that occurs naturally in food is only partly absorbed. Phosphate <em>added</em> by food makers is absorbed almost completely, '
 f'so it raises blood phosphorus faster.{cite("kz", "benini")} It hides in the ingredient list, not in the Nutrition Facts panel.</p>'
 + '<h3 class="kkl-h3">Three kinds of phosphorus</h3>'
 + cards([('Animal foods', 'Chicken, fish, eggs and milk. Phosphorus comes with the protein you need, and part of it is absorbed.'),
          ('Plant foods', 'Beans, nuts and whole grains. Much of it is stored as phytate, which the body absorbs less well.'),
          ('Added phosphate', 'Processed foods. Inorganic phosphate absorbed most easily, and often missing from nutrient tables.')], 'kkl-who kkl-three')
 + f'<p class="kk-small">Source: Kalantar-Zadeh and colleagues, 2010.{cite("kz")} KDOQI 2020 also advises thinking about where the phosphorus comes from, not only how much.{cite("kdoqi")}</p>'
 + facts([('About 70%', f'more phosphorus in ham, turkey and chicken products made with phosphate additives than in similar products without them.{cite("benini")}'),
          ('Up to 2×', f'the phosphorus, and up to 3× the potassium, in raw "enhanced" meat and poultry.{cite("sherman")}'),
          ('8 of 25', f'enhanced meat and poultry products did not list the additives on the label.{cite("sherman")}')])
 + steps('Step card: the 3-line label check', [
     ('Find the word "phos".', 'Read the ingredients. Any word with <b>phos</b> means added phosphate: sodium phosphate, disodium phosphate, sodium tripolyphosphate, sodium hexametaphosphate, pyrophosphate, calcium phosphate, phosphoric acid.'),
     ('Check the code numbers.', 'Philippine labels may list additives by number instead: <b>INS or E 338</b> (phosphoric acid), <b>339, 340, 341</b> (sodium, potassium, calcium phosphates) and <b>450, 451, 452</b> (di-, tri- and polyphosphates).'),
     ('Look for added potassium too.', 'Potassium chloride, potassium lactate and potassium phosphate add potassium the label rarely counts.')])
 + '<div class="kkl-card kkl-example"><h3>Worked example: read this label</h3>'
   '<div class="kkl-label" role="img" aria-label="Example ingredient list for chicken franks, made up for practice"><span class="kkl-label-tag">Example only, not a real product</span>'
   '<b>CHICKEN FRANKS</b> <span>Ingredients: chicken, water, textured soy protein, salt, sugar, <mark>sodium tripolyphosphate (451)</mark>, <mark class="k">potassium lactate</mark>, spices, sodium erythorbate, sodium nitrite.</span></div>'
   '<div class="kkl-who kkl-three"><div><b>Line 1: "phos"</b><span>Sodium tripolyphosphate. Added phosphate.</span></div><div><b>Line 2: numbers</b><span>451 confirms it.</span></div><div><b>Line 3: potassium</b><span>Potassium lactate. Added potassium.</span></div></div>'
   '<p><b>Verdict:</b> put it back. A fresh chicken thigh seasoned at home gives the same meal without either additive.</p></div>'
 + '<div class="kkl-card"><h3>Where added phosphate often turns up</h3><ul class="kkl-two">'
   '<li>Hotdogs, longganisa, tocino, ham, luncheon meat and corned beef</li><li>Raw chicken or meat sold "marinated", "enhanced" or "injected"</li>'
   '<li>Processed cheese and cheese spreads</li><li>Cola and some bottled or powdered drinks</li><li>Ready mixes: pancake, cake and breading mixes</li><li>Some instant and frozen meals</li></ul>'
   '<p class="kk-small">Products differ by brand and batch. The ingredient list on the pack in your hand is the only check that counts.</p></div>'
 + bullets('warn', 'Common mistakes', [
     'Checking only the Nutrition Facts panel. Phosphorus is usually not listed there; the ingredient list is where added phosphate shows.',
     '“Natural” or “no preservatives” on the front. That says nothing about phosphate. Turn the pack over.',
     'Treating marinated raw chicken as fresh. Pre-marinated and “enhanced” meat is a processed food.',
     'Buying the same brand for years without looking again. Recipes change; read the label each time.'])
 + note('ok', 'Choose instead:', 'fresh chicken, fish and eggs that you season yourself. That is why every Kidney Kitchen recipe starts from fresh protein.')
 + '<p class="kkl-try"><b>Check a pack now:</b> <a href="/guides/ckd-label-scanner">Food Label Scanner</a> reads a photo of the label and flags phosphate and potassium additives.</p>'
)
b3 = (
 f'<p class="kk-lead">KDIGO 2024 advises less than 2 g (2,000 mg) of sodium a day for people with CKD, counting what is already in food.{cite("kdigo")} '
 'Patis, toyo, bagoong, seasoning cubes and granules are mostly sodium, so a few spoonfuls can use up the whole day. Flavor can come from other places.</p>'
 + table(['Seasoning', 'Amount', 'Sodium', 'Share of 2,000 mg'], [
     ['Seasoning cube', '1 cube (10 g)', '2,388 mg', '119%'], ['Patis (fish sauce)', '1 tablespoon', '1,413 mg', '71%'],
     ['Seasoning granules', '1 teaspoon', '955 mg', '48%'], ['Toyo (soy sauce)', '1 tablespoon', '879 mg', '44%'],
     ['Toyo, reduced sodium', '1 tablespoon', '576 mg', '29%'], ['Oyster sauce', '1 tablespoon', '492 mg', '25%'],
     ['Ketchup (banana or tomato)', '1 tablespoon', '154 mg', '8%'], ['Suka (vinegar)', '1 tablespoon', '0 mg', '0%']],
   'Values from USDA FoodData Central (SR Legacy), rounded. Brands differ: check the label on your bottle.' + cite('usda'), 'kkl-num kkl-stack')
 + note('kid', 'Your taste buds adjust', f'In a study of adults who cut their sodium for several months, the amount of salt they liked in food went down, and the same salty food began to taste saltier.{cite("bertino")} NIDDK gives the same advice: cut down slowly and your taste buds adjust.{cite("niddk")} '
        'Cut down step by step and give it a few weeks. Food that tastes flat in week one often tastes right by week six.')
 + '<h3 class="kkl-h3">Where flavor comes from instead</h3>'
 + '<div class="kkl-flavor">'
   '<div><b>Sour</b><span>Calamansi and vinegar. Reach for these where you would reach for patis.</span></div>'
   '<div><b>Aromatic</b><span>Garlic, onion, ginger, tanglad (lemongrass). Toast garlic slowly to gold for a deep, nutty taste.</span></div>'
   '<div><b>Herbs</b><span>Green onion, basil, wansoy (cilantro), dill, parsley, malunggay leaves at the end.</span></div>'
   '<div><b>Spice and heat</b><span>Black pepper, paprika, cumin, luyang dilaw (turmeric), siling labuyo.</span></div></div>'
 + steps('Step card: a sawsawan without patis', [
     ('Start with acid.', '2 tablespoons vinegar or the juice of 4 calamansi.'),
     ('Add aromatics.', '1 clove garlic, crushed, and thin slices of onion or shallot.'),
     ('Add heat and pepper.', 'Half a siling labuyo, sliced, and a pinch of cracked black pepper.'),
     ('Balance.', 'A small pinch of sugar rounds off sharp vinegar. Taste before adding anything salty.')])
 + table(['Dish', 'The usual salty step', 'Kidney Kitchen swap'], [
     ['Tinola', 'Patis in the broth', 'More ginger, garlic and onion in the pot; calamansi at the table'],
     ['Adobo', 'A lot of toyo', 'More vinegar, garlic, bay leaf and black pepper; a small splash of toyo only at the end, if your plan allows'],
     ['Ginisang gulay', 'Seasoning granules', 'Toasted garlic, onion, kamatis and black pepper'],
     ['Sinangag', 'Salt and toyo', 'Plenty of toasted garlic, green onion and pepper'],
     ['Dips', 'Bagoong or patis', 'The sawsawan above']], '', 'kkl-stack')
 + bullets('warn', 'Common mistakes', [
     'Thinking “reduced sodium” means low. Reduced-sodium toyo still has about 576 mg in one tablespoon.' + cite('usda'),
     'Adding patis or toyo at the table to food that was already seasoned in the pot.',
     'Counting only the salt you add. Cured, canned and instant foods already carry sodium.',
     'Using a seasoning cube “just for the broth”. One cube is more than a whole day of sodium.'])
 + note('stop', 'Avoid “lite” or potassium salt substitutes', f'Unless your doctor says they are safe for you. They swap sodium for potassium chloride, which can push blood potassium too high when the kidneys cannot remove it.{cite("niddk", "greer")}')
 + note('chef', 'Cooking for the whole family?', 'Cook one pot without patis or toyo. Scoop out the kidney plate first, then let others season their own bowls at the table.')
 + '<p class="kk-small">Reading the sodium on a label: see <a href="/kidney-kitchen/learn-caregivers#label">Read the Nutrition Facts panel</a>. To make your own seasonings, see <a href="/kidney-kitchen/learn-flavor">Track 5</a>.</p>'
)
b4 = (
 '<p class="kk-lead">Short answers to what patients and families ask most. When in doubt, the answer that fits you comes from your own lab results and care team.</p>'
 + faq([
   ('Do I have to leach every vegetable?', f'<p>No. Leaching matters for high-potassium foods, mainly root crops, when your doctor has set a potassium limit. Many vegetables in the “under 200 mg” row of the table in Lesson 2 can be cooked the usual way. Boiling in plenty of water and draining also lowers potassium in green beans and leafy greens such as chard.{cite("mp2016")}</p>'),
   ('My potassium is normal. Do I still need to leach?', f'<p>Maybe not. The goal is a normal blood potassium, not the lowest possible intake.{cite("kdoqi")} Fruit and vegetables bring fiber and other benefits, so do not cut them without a reason. Ask your doctor whether you need a potassium limit now, and ask again when your results change.</p>'),
   ('Is buko juice good for the kidneys?', f'<p>Buko juice is a high-potassium drink: about 600 mg in one cup.{cite("usda")} If you have a potassium limit, or a fluid limit on dialysis, it is not a free drink. Ask your care team before using it, including during hot weather.</p>'),
   ('Can I still eat banana?', f'<p>Often yes, in a planned portion. One lakatan or latundan (100 g) has about 358 mg of potassium, and one saba about 487 mg.{cite("usda")} Apple, pinya and pakwan have less per serving (see the table in Lesson 2). If you are on a potassium limit, plan the banana into your day instead of adding it on top.</p>'),
   ('Is reduced-sodium soy sauce safe?', f'<p>It is better than regular toyo but still salty: about 576 mg of sodium per tablespoon, against about 879 mg for regular.{cite("usda")} Use it by the teaspoon, at the end of cooking, and count it.</p>'),
   ('Are “low sodium” salt substitutes a good swap?', f'<p>Not without your doctor’s OK. Many replace sodium with potassium chloride, which can raise blood potassium in kidney disease.{cite("niddk", "greer")}</p>'),
   ('Why does Kidney Kitchen use no pork or beef?', '<p>Kidney Kitchen recipes use chicken, fish, eggs and tofu. See <a href="/kidney-kitchen/#protein">What we eat</a> for the reasons and sources.</p>')])
)
b5 = (
 '<p class="kk-lead">Canned, frozen and dried foods save money and time, and they keep through a storm. They can fit a kidney diet if you know what each one brings: '
 'canned food usually brings salt, plain frozen vegetables bring almost none, and dried fish and instant noodles bring the most.</p>'
 + table(['Vegetable, per 100 g', 'Sodium', 'Potassium'], [
     ['Green beans, fresh', '6 mg', '211 mg'], ['Green beans, canned, drained', '268 mg', '96 mg'], ['Green beans, canned, no salt added', '2 mg', '96 mg'],
     ['Mushrooms, fresh', '5 mg', '318 mg'], ['Mushrooms, canned, drained', '425 mg', '129 mg'],
     ['Corn kernels, frozen', '3 mg', '213 mg'], ['Corn kernels, canned, drained', '205 mg', '132 mg'], ['Corn kernels, canned, drained and rinsed', '163 mg', '116 mg']],
   'Canning moves some potassium into the liquid, so the drained vegetable has less. The trade is salt. Values from USDA FoodData Central (SR Legacy), rounded.' + cite('usda'), 'kkl-num')
 + table(['Canned or dried food, per 100 g', 'Sodium'], [
     ['Tuna in water, no salt added', '50 mg'], ['Tuna in water, drained', '247 mg'], ['Sardines in tomato sauce, drained', '414 mg'], ['Tuna in oil, drained', '416 mg'],
     ['Corned beef', '897 mg'], ['Luncheon meat', '1,411 mg'], ['Instant noodles with seasoning, dry', '1,855 mg'], ['Tuyo or daing (salted dried fish)', '7,027 mg']],
   'One 55 g pack of instant noodles is about 1,020 mg. The tuyo value is USDA dried, salted cod, the closest record; local dried fish varies. Brands differ: check your can.' + cite('usda'), 'kkl-num')
 + steps('Step card: drain, rinse, then cook', [
     ('Check the can.', f'Throw it out if it is leaking, bulging, badly damaged, or if it spurts when opened. Never taste it to find out.{cite("cdccan")}'),
     ('Read the label.', 'Choose “no salt added” or the lowest sodium per serving. Then look for “phos” words in the ingredients (Lesson 3).'),
     ('Drain it all.', 'Pour off the brine, oil or syrup. Do not cook with canning liquid: that is where the salt and potassium went.'),
     ('Rinse for 3 minutes.', f'In one study, a 3-minute rinse under running water removed about 80% of the sodium from canned tuna, but very little from canned green beans.{cite("vermeulen")}'),
     ('Add no more salt.', 'Season with garlic, onion, calamansi and pepper. The can has already salted the dish.')])
 + cards([('Frozen vegetables', f'Buy them plain, with no sauce or seasoning. After cooking, they lose more potassium than fresh ones do.{cite("mp2016")}'),
          ('Canned fruit', 'Choose fruit packed in juice or water, and drain it. The liquid counts as fluid.'),
          ('Dried fish and instant noodles', 'Not everyday foods with CKD. Most of the salt in noodles is in the seasoning packet: leave it out and use garlic, pepper and green onion.')], 'kkl-who kkl-three')
 + bullets('warn', 'Common mistakes', [
     'Eating sardines on top of another protein food. The soft bones add phosphorus as well as calcium, so count sardines as the protein of that meal.',
     'Believing that a rinse fixes corned beef or luncheon meat. The salt and any added phosphate are mixed through the meat.',
     'Adding patis or a seasoning cube to a dish made with canned food.'])
 + tip_links([('chicken-pochero-garbanzos', 'Chicken pochero with garbanzos'), ('red-lentil-dal-kalabasa', 'Lentil dal with kalabasa')])
)
b6 = (
 '<p class="kk-lead">If your care team has given you a fluid limit, it covers more than what you drink. Soup, ice, gulaman and ice cream all count. '
 'This lesson shows where fluid hides and how to make a small allowance go further.</p>'
 + note('warn', 'First, do you have a fluid limit?', f'Many people with CKD who are not on dialysis do not need one. Most people on hemodialysis do. The amount depends on how much urine you still pass, your type of dialysis, and your heart.{cite("akffluid", "nkffluid")} Do not cut your water on your own: ask your doctor for your number.')
 + facts([('240 mL', 'in 1 cup. Learn how much your own cups, bowls and ladle hold.'),
          ('About 1 kg', 'on the scale for every liter of fluid your body holds on to.'),
          ('Salt', f'makes you thirsty, so less salt is the first step to drinking less.{cite("niddkhd")}')])
 + table(['Food or drink', 'How to count it'], [
     ['<b>Water, coffee, tea, juice, milk, soft drinks</b>', 'All of it, including the water you take with medicines'],
     ['<b>Sabaw: tinola, sinigang, nilaga, noodle soup</b>', 'All the broth. A small ladle is easier to fit than a bowl'],
     ['<b>Lugaw, arroz caldo, champorado</b>', 'These are mostly water. Ask your dietitian how your unit counts them'],
     ['<b>Ice, ice candy, halo-halo</b>', 'Ice is water. Freeze a measured ½ cup of water, and you know what you are counting'],
     ['<b>Gulaman, gelatin, ice cream, pudding</b>', 'Count as fluid, because they are liquid at room temperature or made mostly of liquid'],
     ['<b>Pakwan, melon, oranges, grapes</b>', 'Very juicy: 1 cup of diced pakwan holds about 139 mL of water. Some units count these and some do not. Ask yours']],
   f'What counts: NIDDK and the American Kidney Fund.{cite("niddkhd", "akffluid")} Water in pakwan: USDA FoodData Central.{cite("usda")}', 'kkl-stack')
 + '<div class="kkl-card kkl-example"><h3>Worked example: a 1,000 mL day</h3>'
   '<p>This is an example only. Use the number your own team gave you.</p>'
   '<ul><li>Morning coffee, 1 cup: <b>240 mL</b></li><li>Water with medicines, ½ cup: <b>120 mL</b></li><li>Broth from tinola at lunch, ½ cup: <b>120 mL</b></li><li>Gulaman in the afternoon, ½ cup: <b>120 mL</b></li></ul>'
   '<p>That is 600 mL before a single glass of plain water, which leaves <b>400 mL</b> for the rest of the day.</p></div>'
 + steps('Step card: make your allowance last', [
     ('Fill one bottle each morning.', 'Put your day’s allowance in a marked bottle. Each time you have coffee, soup or ice, pour the same amount out.'),
     ('Cut the salt first.', 'Skip patis, toyo, instant noodles and chips. Fluid limits are much harder to keep on a salty diet.'),
     ('Serve soup the dry way.', 'Lift out the chicken, fish and vegetables, then add one small ladle of broth.'),
     ('Use a small cup and sip.', f'Small amounts through the day satisfy thirst better than one large glass.{cite("nkffluid")}'),
     ('Treat a dry mouth.', f'Rinse and spit, or suck a hard candy.{cite("nkffluid")} If you have diabetes, choose sugar-free, and tell your doctor if you are always thirsty: high blood sugar causes thirst too.'),
     ('Weigh yourself daily.', 'Same scale, same time, similar clothes. Write it down and bring it to dialysis.')])
 + note('stop', 'Get care right away', 'If you are short of breath, cannot lie flat, or have chest pain, go to the nearest hospital. If your weight or swelling is rising quickly, call your dialysis unit the same day.')
 + note('chef', 'Cooking for someone with a limit?', 'Steam, braise and stir-fry on most days, and keep soups for days with room in the allowance. A thick, reduced sauce gives flavor with little liquid.')
)
main = (nav([('limits', 'Your limits'), ('leach', 'Potassium'), ('phos', 'Phosphate additives'), ('flavor', 'Less salt'), ('canned', 'Canned and frozen'), ('fluid', 'Fluid'), ('faq', 'Quick answers')]) +
        '<main class="container kk kkl" data-kkl-track="basics">'
        + lesson('limits', 1, 'Start here: which limits apply to you', b0, 'basics')
        + lesson('leach', 2, 'Potassium: know your foods and leach root crops', b1, 'basics')
        + lesson('phos', 3, 'Spot phosphate additives on labels', b2, 'basics')
        + lesson('flavor', 4, 'Less salt, more flavor', b3, 'basics')
        + lesson('canned', 5, 'Canned, frozen and dried food', b5, 'basics')
        + lesson('fluid', 6, 'Fluid hiding in food', b6, 'basics')
        + lesson('faq', 7, 'Quick answers', b4, 'basics')
        + '<p class="kkl-next"><a class="kk-btn" href="/kidney-kitchen/learn-portions">Next: Track 2, Portions and protein</a> <a class="kk-btn alt" href="/kidney-kitchen/learn">Back to all tracks</a></p></main>')
page('learn-basics', 'Kidney Kitchen Basics: Potassium, Phosphate, Salt and Fluid | Kidney Kitchen',
     'Which kidney diet limits apply to you, potassium in Filipino foods and how to double-boil root crops, how to spot phosphate additives on Philippine labels, how to cut salt, use canned food, and count hidden fluid.',
     'Kidney Kitchen basics', track_hero(t, 'Seven short lessons for patients and the people who cook for them: know your limits, lower potassium, skip added phosphate, cut salt, use canned food well, and count hidden fluid.'),
     main, PAGE_REFS)

# ═══════════════════════ Track 4: techniques ═══════════════════════
S['sansano'] = ('Sansano, M., Juan-Borrás, M., Escriche, I., Andrés, A., &amp; Heredia, A. (2015). Effect of pretreatments and air-frying, a novel technology, on acrylamide generation in fried potatoes. <em>Journal of Food Science</em>, <em>80</em>(5), T1120–T1128.', 'https://doi.org/10.1111/1750-3841.12843')
S['navruz'] = ('Navruz-Varlı, S., &amp; Mortaş, H. (2023). Acrylamide formation in air-fried versus deep and oven-fried potatoes. <em>Frontiers in Nutrition</em>, <em>10</em>, 1297069.', 'https://doi.org/10.3389/fnut.2023.1297069')
S['leon'] = ('León, J. B., Sullivan, C. M., &amp; Sehgal, A. R. (2013). The prevalence of phosphorus-containing food additives in top-selling foods in grocery stores. <em>Journal of Renal Nutrition</em>, <em>23</em>(4), 265–270.', 'https://doi.org/10.1053/j.jrn.2012.12.003')
S['dong'] = ('Dong, L., Qiu, C.-Y., Wang, R.-C., Zhang, Y., Wang, J., Liu, J.-M., Yu, H.-N., &amp; Wang, S. (2022). Effects of air frying on French fries: The indication role of physicochemical properties on the formation of Maillard hazards, and the changes of starch digestibility. <em>Frontiers in Nutrition</em>, <em>9</em>, 889901.', 'https://doi.org/10.3389/fnut.2022.889901')
S['qin'] = ('Qin, R., Wu, R., Shi, H., Jia, C., Rong, J., &amp; Liu, R. (2022). Formation of AGEs in fish cakes during air frying and other traditional heating methods. <em>Food Chemistry</em>, <em>391</em>, 133213.', 'https://doi.org/10.1016/j.foodchem.2022.133213')
S['fsismw'] = ('U.S. Department of Agriculture, Food Safety and Inspection Service. (n.d.). <em>Cooking with microwave ovens</em>.', 'https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/cooking-microwave-ovens')
S['fdamw'] = ('U.S. Food and Drug Administration. (n.d.). <em>Microwave ovens</em>.', 'https://www.fda.gov/radiation-emitting-products/resources-you-radiation-emitting-products/microwave-ovens')
PAGE_REFS = ['uribarri', 'temps', 'kdoqi', 'niddk', 'sansano', 'navruz', 'picq', 'leon', 'usda', 'kz', 'mpbeans', 'cupisti', 'dong', 'qin', 'fsismw', 'fdamw', 'fsis']
t = track('learn-techniques')
def tech(id_, name, local, best, sts, done, kid, tries):
    return (f'<section class="kk-sec kkl-lesson" id="{id_}" data-kkl="techniques:{id_}"><div class="kkl-tech"><div class="kkl-tech-h"><h2>{name}</h2><span class="kkl-local">{local}</span></div>'
            f'<p class="kkl-best"><b>Best for:</b> {best}</p>'
            + steps('Step card', sts) + f'<p class="kk-cue"><b>Done when:</b> {done}</p>' + note('kid', 'For your kidneys:', kid) + tip_links(tries) +
            f'<label class="kkl-done kk-noprint"><input type="checkbox" data-kkl-done="techniques:{id_}"> I have tried this method</label></div></section>')
why = ('<section class="kk-sec kkl-lesson" id="why" data-kkl="techniques:why"><div class="section-tag">Lesson 1</div><h2>Why gentle heat</h2>'
       f'<p class="kk-lead">Dry, very high heat (deep frying, grilling over coals, broiling) creates advanced glycation end products (AGEs) in food: from more than 10 to 100 times the amount in the uncooked food. '
       f'Meat, fish and other foods high in protein and fat form the most. Moist heat, shorter cooking, lower temperatures and an acidic marinade such as lemon juice or vinegar all form far fewer.{cite("uribarri")}</p>'
       + facts([('Moist heat', 'Steam, braise, simmer: water keeps the surface cool.'), ('Shorter time', 'Quick stir-fry and thin cuts cook through fast.'),
                ('Lower heat', 'A moderate oven instead of a grill or deep fryer.'), ('Acid first', 'Calamansi or vinegar in the marinade.')])
       + note('kid', 'Why this matters with CKD:', f'AGEs in the diet add to oxidative stress and inflammation.{cite("uribarri")} Kidney Kitchen therefore leaves out deep frying and high-heat grilling (inihaw) and teaches the six gentle methods below.')
       + '<div class="kkl-card"><h3>The six gentle methods behind every Kidney Kitchen recipe</h3><div class="kkl-swap kkl-methods">'
       '<div><b>Steaming</b><span>Lesson 2. The gentlest: no browning at all.</span></div>'
       '<div><b>Braising</b><span>Lesson 3. Adobo and paksiw style, low and covered.</span></div>'
       '<div><b>Simmering or poaching</b><span>Lesson 4. Tinola, sinigang, lugaw.</span></div>'
       '<div><b>Quick stir-fry</b><span>Lesson 5. Medium to medium-high heat, short time.</span></div>'
       '<div><b>Baking</b><span>Lesson 6. A moderate oven, 180 to 200 °C, covered first.</span></div>'
       '<div><b>Gentle pan cooking</b><span>Lesson 7. Medium-low heat for omelets, crepes and pancakes, no browning past light gold.</span></div></div>'
       '<p class="kk-small">No recipe deep-fries, grills or barbecues (inihaw), broils, chars or sears meat over high heat. On the <a href="/kidney-kitchen/#recipes">recipe list</a>, the cooking-method filter picks recipes by method.</p></div>'
       + '<div class="kkl-card"><h3>Safe internal temperatures (use a food thermometer)</h3><div class="kkl-temps">'
       f'<div><b>74 °C / 165 °F</b><span>Chicken and all poultry, leftovers, casseroles</span></div><div><b>71 °C / 160 °F</b><span>Ground meat, egg dishes</span></div>'
       f'<div><b>63 °C / 145 °F</b><span>Fish, or until no longer translucent and it flakes with a fork</span></div></div><p class="kk-small">Source: FoodSafety.gov.{cite("temps")}</p></div>'
       '<label class="kkl-done kk-noprint"><input type="checkbox" data-kkl-done="techniques:why"> I have read this lesson</label></section>')
T = [
 tech('steam', 'Steaming', 'Pinasingawan', 'fish fillets, chicken breast, tofu, egg custard, leafy and green vegetables.',
      [('Set up the steamer.', 'Bring 3 to 5 cm of water to a boil under a rack or in a steamer. The water must not touch the food.'),
       ('Season the food, not the water.', 'Lay ginger, garlic or tanglad on and under the fish or chicken. A splash of calamansi or vinegar first.'),
       ('Steam covered, timed.', 'Thin fish fillets 8 to 10 minutes; thin chicken breast fillets 12 to 15 minutes. Do not lift the lid often.'),
       ('Finish with flavor.', 'Spoon a little hot oil over green onion and ginger, or add herbs and calamansi at the table.')],
      'fish turns opaque and flakes; chicken juices run clear and the thickest part reads 74 °C.',
      'No browning step, so the fewest AGEs of any method. Nothing is lost into a broth you then drink, so steaming is ideal for dialysis days with a fluid limit.',
      [('steamed-fish-ginger-scallion', 'Steamed fish with ginger and scallions'), ('white-cut-chicken-ginger', 'White-cut chicken with ginger sauce')]),
 tech('braise', 'Braising', 'Adobo and paksiw style', 'chicken thighs, bangus, tougher cuts, tofu; dishes you want tender and saucy.',
      [('Brown lightly, or skip it.', 'A short sear on medium heat for color. Do not let it char.'),
       ('Add a little liquid with acid.', 'Vinegar, water, garlic, bay leaf and pepper, about a third of the way up the meat. Measure any soy sauce.'),
       ('Cover and cook low.', 'Keep a gentle bubble, not a rolling boil, 25 to 40 minutes for chicken pieces.'),
       ('Reduce at the end.', 'Uncover and simmer the sauce down until it coats a spoon.')],
      'chicken pulls from the bone and reads 74 °C; fish flakes.',
      'Moist heat and vinegar both keep AGEs low. A thick, reduced sauce means less liquid per plate.',
      [('adobong-manok-sa-dilaw', 'Adobong manok sa dilaw'), ('paksiw-na-bangus', 'Paksiw na bangus'), ('chicken-humba', 'Chicken humba')]),
 tech('simmer', 'Simmering', 'Tinola and sinigang style', 'soups, congee, stews and broths.',
      [('Sauté the aromatics.', 'Ginger, garlic and onion in 1 teaspoon of oil until fragrant.'),
       ('Add protein, then water.', 'Bring just to a boil, then turn down until small bubbles rise slowly. Skim the foam.'),
       ('Add vegetables by how long they take.', 'Sayote and papaya first; leafy greens like malunggay or pechay in the last minute.'),
       ('Measure the salty seasoning once.', 'Use only the amount in the recipe, whether it goes in early or late, and do not top it up. If the pot tastes flat, add calamansi, pepper or ginger.')],
      'chicken is tender and reads 74 °C; vegetables are just soft.',
      f'For dialysis with a fluid limit, every cup of broth counts as fluid: serve the solids with a small ladle of broth, not a full bowl.{cite("niddk")} '
      'Potassium from vegetables moves into the broth, so on a potassium limit, eat more of the solids and less of the soup.',
      [('tinolang-manok-sayote', 'Tinolang manok with sayote'), ('sinigang-na-isda-sampalok', 'Sinigang na isda sa sampalok'), ('arroz-caldo-manok', 'Arroz caldo with chicken')]),
 tech('stirfry', 'Quick stir-fry', 'Gisa', 'thin strips of chicken, tofu, sliced vegetables and noodles.',
      [('Prepare everything first.', 'Cut all the food into small, even pieces before the pan goes on. Mix any sauce in a cup.'),
       ('Medium-high heat, little oil.', '1 tablespoon of oil for 4 plates. Garlic and onion first, 30 seconds, not brown.'),
       ('Protein, then vegetables.', 'Cook the protein until just done, take it out, cook the vegetables, then put everything back.'),
       ('Sauce last, measured.', 'Add the measured sauce and toss for 30 seconds. Turn off the heat.')],
      'chicken strips are white through; vegetables are bright and still crisp.',
      'Short cooking keeps AGEs low compared with long frying. Keep the heat below smoking and do not let garlic burn.',
      [('ginisang-pechay-tofu', 'Ginisang pechay with tofu'), ('thai-basil-chicken-green-beans', 'Thai basil chicken with green beans'), ('pancit-bihon-manok', 'Pancit bihon with chicken')]),
 tech('bake', 'Baking and oven roasting', 'Done well', 'whole chicken, chicken pieces, fish parcels and vegetable trays.',
      [('Marinate with acid.', 'Calamansi, vinegar, garlic and herbs, at least 30 minutes in the refrigerator.'),
       ('Moderate oven.', 'About 180 °C (350 °F). Hotter is not better.'),
       ('Cover first.', 'Cover with foil or a lid for the first part, or wrap fish in a foil or banana-leaf parcel, so the food cooks in its own steam.'),
       ('Uncover briefly for color.', 'The last 10 to 15 minutes only. Rest the meat 10 minutes before cutting.')],
      'chicken reads 74 °C at the thickest part, away from the bone.',
      'Covering and an acidic marinade cut AGE formation; long uncovered roasting at high heat raises it.',
      [('herb-roast-chicken', 'Herb-roast chicken with roasted cabbage and carrots'), ('lemon-rice-with-egg', 'Lemon rice with egg')]),
 tech('pan', 'Gentle pan cooking', 'Torta and itlog, done softly', 'omelets, tortang talong, scrambled egg whites, crepes and rice pancakes.',
      [('Start with a warm pan, not a smoking one.', 'Medium-low heat, 1 to 2 teaspoons of oil, spread thin with a brush or paper towel.'),
       ('Keep it thin.', 'Pour a thin layer of egg or batter. Thin food cooks through before the outside gets dark.'),
       ('Cover it.', 'Put the lid on for the last 1 to 2 minutes, so steam sets the top without a second browning.'),
       ('Turn once, at light gold.', 'If the edges turn brown before the center is set, lower the heat and add a spoonful of water under the lid.')],
      'the egg is set all the way through with no liquid left (71 °C in the center); pancakes are light gold and spring back.',
      f'Lower heat and a shorter time form fewer AGEs than frying hot and long.{cite("uribarri")} Egg whites are an easy way to add protein on dialysis with very little phosphorus.{cite("kz")}',
      [('tortang-talong', 'Tortang talong'), ('egg-white-scramble-sayote', 'Egg-white scramble with sayote'), ('rice-flour-pancakes-calamansi', 'Rice-flour pancakes with calamansi')]),
]
airfry = ('<section class="kk-sec kkl-lesson" id="airfry" data-kkl="techniques:airfry"><div class="section-tag">Lesson 8</div><h2>Air fryer on lower heat</h2>'
          f'<p class="kk-lead">An air fryer is a good option when you want food crisp without deep frying. Use lower heat and take the food out at light golden. Every baked recipe can go in an air fryer instead of the oven.</p>'
          + steps('Step card', [('One layer, lower heat.', 'Start at 160 °C, and do not go above 180 °C. Spread the food in one layer and do not crowd the basket.'),
                                ('Marinate with acid first.', 'Calamansi or vinegar with garlic and herbs, like the baking marinade in Lesson 6.'),
                                ('Check early, then add time.', 'Start checking 5 to 10 minutes before the oven time in the recipe. If the food is not done, add a few minutes instead of raising the heat.'),
                                ('Stop at light golden.', 'No dark brown edges and no char. Chicken is done at 74 °C (165 °F) in the thickest part.')])
          + '<div class="kkl-card"><h3>What the studies show</h3><div class="kkl-swap">'
          f'<div><b>Less oil</b><span>Air frying uses far less oil than deep frying.</span></div>'
          f'<div><b>Acrylamide: mixed results</b><span>One study of fried potatoes found about 90% less acrylamide with air frying than with deep frying.{cite("sansano")} A later home-cooking study found no significant difference between air, deep and oven frying.{cite("navruz")}</span></div>'
          f'<div><b>Lower and shorter is better</b><span>In air-fried potatoes cooked at 180 to 200 °C, acrylamide and other browning products rose steadily with heat and time.{cite("dong")}</span></div>'
          f'<div><b>AGEs</b><span>In fish cakes, air frying formed fewer AGEs than deep frying, about the same as pan frying, and more than baking.{cite("qin")} A vinegar or calamansi marinade lowers them.{cite("uribarri")}</span></div>'
          f'<div><b>Potassium stays in</b><span>Air frying removes no potassium. In one study, boiling potato in plenty of water removed 73% of its potassium and soaking removed 16%.{cite("picq")} On a potassium limit, cut and boil potato, kamote or gabi first.</span></div></div></div>'
          + note('warn', 'Skip the ready-made frozen foods:', f'breaded and frozen foods often carry phosphate additives. In one US survey of best-selling grocery foods, 72% of prepared frozen foods did.{cite("leon")} Air-fry food you prepared yourself.')
          + tip_links([('herb-roast-chicken', 'Herb-roast chicken'), ('lemon-rice-with-egg', 'Lemon rice with egg')]) +
          '<label class="kkl-done kk-noprint"><input type="checkbox" data-kkl-done="techniques:airfry"> I have read this lesson</label></section>')
micro = (
 f'<p class="kk-lead">A microwave is a safe way to reheat food, and a gentle way to cook small portions. The food does not become radioactive, and it keeps its nutrients about as well as with other cooking.{cite("fdamw")} The one weak point is uneven heating.</p>'
 + facts([('1,076', f'AGE units in 100 g of chicken breast, poached 15 minutes.{cite("uribarri")}'), ('1,524', f'The same chicken, microwaved 5 minutes.{cite("uribarri")}'), ('5,828', f'The same chicken, broiled at 230 °C for 15 minutes.{cite("uribarri")}')])
 + steps('Step card: reheat in the microwave', [
     ('Use the right dish.', f'Glass, or a container labeled safe for the microwave. Do not use metal, foam, or ice cream and margarine tubs.{cite("fsismw")}'),
     ('Spread and cover.', 'Spread the food out evenly. Add a spoonful of water to rice or dry ulam. Cover loosely, so some steam can escape.'),
     ('Stop halfway and stir.', 'Stir, turn or flip the food, then finish heating. This evens out the cold spots.'),
     ('Let it stand 3 minutes.', 'The heat keeps moving to the center.'),
     ('Check for 74 °C (165 °F).', f'Test several spots with a food thermometer. Without one, the food must be steaming hot all the way through, not just at the edges.{cite("fsismw", "fsis")}')])
 + note('kid', 'Potassium stays in', 'A microwave uses little or no water, so do not count on it to lower potassium. On a potassium limit, boil and drain root crops and vegetables first, then reheat them in the microwave.')
 + note('warn', 'Cook raw meat in one go', f'Do not half-cook meat in the microwave and finish it later. If you defrost in the microwave, cook the food right away.{cite("fsismw")}')
 + '<p class="kk-small">Storing the food before you reheat it: see <a href="/kidney-kitchen/learn-mealprep#store">Store the other three plates</a>.</p>'
)
instead = ('<section class="kk-sec kkl-lesson" id="instead" data-kkl="techniques:instead"><div class="section-tag">Lesson 10</div><h2>Instead of frying or inihaw</h2>'
           '<p class="kk-lead">The same Filipino flavors, cooked a gentler way.</p><div class="kkl-swap">'
           '<div><b>Pritong isda (deep-fried fish)</b><span>Steam it with ginger and calamansi, or bake it in a foil parcel with tomato and onion.</span></div>'
           '<div><b>Inihaw na manok (chicken on the grill)</b><span>Marinate in calamansi, tanglad and garlic, bake covered at 180 °C, then uncover for color. Brush with atsuete oil at the end.</span></div>'
           '<div><b>Fried chicken</b><span>Braise in adobo sauce, or oven-roast pieces covered, then uncovered briefly.</span></div>'
           '<div><b>Crispy pata, lechon kawali</b><span>Kidney Kitchen keeps pork and red meat occasional. Try chicken humba for the same sweet-sour comfort.</span></div></div>'
           '<div class="kkl-card"><h3>Favorites made gentle in our recipes</h3><p>Chicken inasal, tikka and shawarma are baked. Sisig is simmered first, the old Pampanga way, then tossed in a pan. Tilapia and turon are oven-crisped. Escabeche fish is steamed. The tuna for kinilaw is poached until opaque all the way through.</p></div>'
           + note('chef', 'Flavor without char:', 'marinades, vinegar and calamansi, toasted spices, ginger, garlic warmed over low heat, and a fresh finish on every plate.') +
           '<label class="kkl-done kk-noprint"><input type="checkbox" data-kkl-done="techniques:instead"> I have read this lesson</label></section>')
beans = (
 '<p class="kk-lead">Monggo on Friday, tokwa in the pan, garbanzos in the pochero: plant protein belongs in a kidney kitchen. Beans do carry potassium and phosphorus, '
 'so what matters is how you cook them and how much goes on the plate.</p>'
 + facts([('Up to 80%', f'less potassium in chickpeas and lentils after soaking and then boiling, in one laboratory study.{cite("mpbeans")}'),
          ('Under 40%', f'of the phytate phosphorus in plant foods such as beans is absorbed. For phosphate additives it is over 80%.{cite("cupisti")}'),
          ('7 g', f'protein in ½ cup of boiled monggo, about the same as 1 egg.{cite("usda")}')])
 + table(['Food, 100 g', 'Protein', 'Potassium', 'Phosphorus'], [
     ['Monggo, boiled', '7 g', '266 mg', '99 mg'], ['Lentils, boiled', '9 g', '369 mg', '180 mg'], ['Garbanzos, canned, drained and rinsed', '7 g', '109 mg', '80 mg'],
     ['Firm tofu (tokwa)', '17 g', '237 mg', '190 mg'], ['Soft tofu', '7 g', '120 mg', '92 mg']],
   'Values from USDA FoodData Central (SR Legacy), rounded. ½ cup of boiled monggo weighs about 101 g.' + cite('usda'), 'kkl-stack')
 + steps('Step card: monggo and dried beans, lower in potassium', [
     ('Sort and rinse.', 'Pick out small stones and broken beans, then rinse.'),
     ('Soak overnight.', 'Use plenty of water, about 8 hours. In hot weather, soak in the refrigerator.'),
     ('Throw out the soaking water.', 'Drain and rinse. Do not cook in it.'),
     ('Boil in fresh water, then drain again.', 'Boil 10 minutes in a big pot of fresh water and pour that water away.'),
     ('Simmer in new water until soft.', 'Monggo takes 30 to 35 minutes. Use just enough water to finish the dish.'),
     ('Measure your portion.', 'Start with ½ to ¾ cup of cooked monggo as the protein of that meal, unless your dietitian gave you another amount.')])
 + steps('Step card: tokwa without deep frying', [
     ('Press.', 'Wrap firm tofu in a clean towel under a plate for 15 minutes. Drier tofu browns lightly and holds its shape.'),
     ('Season with acid.', 'Vinegar or calamansi, garlic and pepper. Measure any toyo.'),
     ('Bake, steam or pan-cook gently.', 'Turn it at light gold. Simmer soft tofu straight in the sauce.')])
 + note('kid', 'What the study did not test:', f'the potassium study used chickpeas and lentils, not monggo.{cite("mpbeans")} The same steps should help, but keep to your portion if you have a potassium limit.')
 + bullets('warn', 'Common mistakes', [
     'Eating monggo on top of a full serving of fish or chicken. Count it as protein, not as a side dish.',
     'Adding chicharon, tinapa, dilis or bagoong for flavor. They bring back the salt. Use toasted garlic, ginger, malunggay and pepper.',
     'Drinking the bean broth. The potassium that left the beans is in it.'])
 + note('chef', 'Batch tip:', 'boil and drain a big pot of monggo, then freeze it in ½-cup portions without the liquid.')
 + tip_links([('ginisang-monggo-hipon-malunggay', 'Ginisang monggo with shrimp and malunggay'), ('ginisang-pechay-tofu', 'Ginisang pechay with tofu'), ('baked-sweet-sour-tofu', 'Baked sweet and sour tofu'), ('hummus-baked-pita', 'Hummus with baked pita')]))
labels = {'steam': 2, 'braise': 3, 'simmer': 4, 'stirfry': 5, 'bake': 6, 'pan': 7}
Tb = ''.join(x.replace('<div class="kkl-tech"><div class="kkl-tech-h">', f'<div class="kkl-tech"><div class="section-tag">Lesson {labels[i]}</div><div class="kkl-tech-h">', 1) for x, i in zip(T, labels))
main = (nav([('why', 'Why gentle heat'), ('steam', 'Steam'), ('braise', 'Braise'), ('simmer', 'Simmer'), ('stirfry', 'Stir-fry'), ('bake', 'Bake'), ('pan', 'Gentle pan'), ('airfry', 'Air fryer'), ('microwave', 'Microwave'), ('instead', 'Instead of frying'), ('beans', 'Monggo and tofu')]) +
        '<main class="container kk kkl" data-kkl-track="techniques">' + why + Tb + airfry + lesson('microwave', 9, 'Microwave cooking and reheating', micro, 'techniques') + instead + lesson('beans', 11, 'Monggo, beans and tofu', beans, 'techniques') +
        '<p class="kkl-next"><a class="kk-btn" href="/kidney-kitchen/learn-flavor">Next: Track 5, Flavor without the salt</a> <a class="kk-btn alt" href="/kidney-kitchen/learn">Back to all tracks</a></p></main>')
page('learn-techniques', 'Cooking Methods for CKD: Steam, Braise, Simmer, Stir-fry, Bake, Pan | Kidney Kitchen',
     'Step cards for kidney-friendly cooking: steaming, braising, simmering, quick stir-fry, baking and gentle pan cooking, plus the air fryer on lower heat, microwave reheating, monggo, beans and tofu.',
     'Kidney Kitchen cooking methods', track_hero(t, 'Food tastes good without a deep fryer or a charcoal grill. Six gentle methods, each as a step card you can follow at the stove, plus the air fryer, the microwave, and how to cook monggo, beans and tofu.'),
     main, PAGE_REFS)

# ═══════════════════════ Track 2: portions ═══════════════════════
PAGE_REFS = ['niddk', 'akf', 'kdoqi', 'kdigo', 'usda', 'kz']
t = track('learn-portions')
p1 = (f'<p class="kk-lead">No scale at the table? Your hand goes everywhere. These sizes come from the U.S. National Institute of Diabetes and Digestive and Kidney Diseases (NIDDK) and the American Kidney Fund.{cite("niddk", "akf")}</p>'
      '<div class="kkl-hands">'
      f'<figure>{pic("palm")}<figcaption><b>Your palm</b>About 3 oz (85 g) of <em>cooked</em> meat, chicken or fish: a regular serving, the size of a deck of cards.{cite("niddk")}</figcaption></figure>'
      f'<figure>{pic("fist")}<figcaption><b>Front of your fist</b>About ½ cup, for example cooked beans or cooked vegetables.{cite("akf")} ½ cup of cooked vegetables is one serving.{cite("niddk")}</figcaption></figure>'
      f'<figure>{pic("cup")}<figcaption><b>A measuring cup</b>For rice, use a real cup once to learn what 1 cup cooked looks like on your own plate. Every Kidney Kitchen label counts 1 cup of cooked rice.</figcaption></figure></div>'
      + note('kid', 'Why your palm and not a fixed weight:', 'a bigger person has a bigger hand and usually needs more food, so the guide scales with you. For an exact plan, weigh your portions for a week using the Kidney Kitchen plate amounts.'))
p2 = (f'<p class="kk-lead">Before dialysis, the aim is to ease the kidneys\' workload while keeping muscle. Your nephrologist sets your plan from these guideline ranges:</p>'
      + facts([('0.55–0.6 g/kg', f'protein a day: KDOQI 2020 low-protein diet for stable stage 3 to 5 CKD, with dietitian follow-up.{cite("kdoqi")}'),
               ('0.6–0.8 g/kg', f'a day: KDOQI 2020 range for CKD with diabetes.{cite("kdoqi")}'),
               ('0.8 g/kg', f'a day: KDIGO 2024 for stages 3 to 5; avoid more than 1.3 g/kg.{cite("kdigo")}')])
      + '<div class="kkl-card"><h3>What that looks like on the plate</h3><ul>'
        '<li>Protein at a meal is usually <b>less than one palm</b>: Kidney Kitchen\'s pre-dialysis steamed fish plate uses 35 g of raw fish.</li>'
        '<li>Fill the plate with rice, noodles, leached root crops and lower-potassium vegetables so you still get enough energy.</li>'
        '<li>Plant proteins such as tofu count too. Phosphorus in plant foods is less absorbed than phosphorus in meat.' + cite("kz") + '</li></ul></div>'
      + note('warn', 'Tell your doctor about weight loss', f'Tell your doctor if you are losing weight without trying, or your appetite is poor. A low-protein diet only works when you eat enough energy; KDOQI 2020 advises 25 to 35 kcal per kg a day.{cite("kdoqi")}'))
p3 = (f'<p class="kk-lead">Dialysis removes protein and amino acids from the body, so the need goes <em>up</em>, not down.</p>'
      + facts([('1.0–1.2 g/kg', f'protein a day: KDOQI 2020 for people on hemodialysis or peritoneal dialysis who are metabolically stable.{cite("kdoqi")}'),
               ('Every meal', 'include a protein food. Kidney Kitchen\'s dialysis steamed fish plate uses 80 g of raw fish, more than twice the pre-dialysis plate.')])
      + '<div class="kkl-card"><h3>Protein without too much phosphorus</h3><ul>'
        f'<li>Egg whites, fresh chicken and fish give a lot of protein for their phosphorus.{cite("kz")}</li>'
        '<li>Skip processed meats: added phosphate is absorbed almost completely (see <a href="/kidney-kitchen/learn-basics#phos">Track 1, Lesson 3</a>).</li>'
        '<li>Take your phosphate binder with the meal, as prescribed.</li></ul></div>'
      + note('kid', 'Fluid counts too:', f'soups, sauces and gravies are fluid. If you have a fluid limit, choose drier methods such as steaming and braising, and serve soup solids with a small ladle of broth.{cite("niddk")}'))
calc = ('<div class="kkl-card kkl-calc kk-noprint" id="kkl-calc"><h3>My protein range</h3><p class="kk-small">Uses your Kidney Kitchen profile if you saved one. Stays on this device.</p>'
        '<div class="kk-grid"><div class="kk-field"><label for="kkl-wt">Weight, kg</label><input id="kkl-wt" inputmode="decimal" placeholder="e.g. 60"><div class="kk-hint">On dialysis, your dry weight.</div></div>'
        '<div class="kk-field"><label for="kkl-plan">Plan</label><select id="kkl-plan"><option value="lpd">Not on dialysis: low-protein 0.55–0.6 g/kg</option><option value="dm">Not on dialysis, with diabetes: 0.6–0.8 g/kg</option>'
        '<option value="kdigo">Not on dialysis: 0.8 g/kg (KDIGO 2024)</option><option value="hd">On dialysis (HD or PD): 1.0–1.2 g/kg</option></select></div></div>'
        '<output id="kkl-out" class="kkl-out" aria-live="polite"></output>'
        '<p class="kk-small">A guide only. Use the plan your nephrologist or dietitian gave you.</p></div>')
rows = [('Chicken breast, raw', '50 g', '11 g'), ('Tilapia, raw', '50 g', '10 g'), ('Egg, whole', '1 large (50 g)', '6 g'),
        ('Firm tofu (tokwa)', '100 g', '17 g'), ('Cooked white rice', '1 cup (158 g)', '4 g')]
p4 = (f'<p class="kk-lead">Weights are what you put in the pot, before cooking. Values are from USDA FoodData Central, the same table every Kidney Kitchen label uses.{cite("usda")}</p>'
      '<div class="kkl-table"><table><thead><tr><th scope="col">Food</th><th scope="col">Amount</th><th scope="col">Protein</th></tr></thead><tbody>'
      + ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows) + '</tbody></table></div>'
      '<p class="kk-small">USDA SR Legacy records: chicken breast 171077 (22.5 g per 100 g), tilapia 175176 (20.1 g), egg 171287 (12.6 g), firm tofu 172475 (17.3 g), cooked white rice 169757 (2.69 g). Rounded to whole grams.</p>')
p5 = ('<p class="kk-lead">You do not need to cook twice. Every Kidney Kitchen recipe has three plate sizes from the same pot.</p>'
      f'<div class="kkl-plates"><div>{pic("plate-nd")}<b>Pre-dialysis plate</b><span>35 g raw fish</span><small>not on dialysis</small></div><div>{pic("plate-hd")}<b>Dialysis plate</b><span>80 g raw fish</span><small>on dialysis</small></div><div>{pic("plate-family")}<b>Family plate</b><span>100 g raw fish</span><small>everyone else at the table</small></div></div>'
      '<p class="kk-small">Same plate, same 1 cup of rice and same pechay each time. Only the fish changes. The photos show the sizes as closely as we can. Weigh your own food to be exact.</p>'
      '<p class="kk-small">Example: <a href="/kidney-kitchen/steamed-fish-ginger-scallion">Steamed fish with ginger and scallions</a>. Tap <b>My plate</b> on any recipe to switch the label and amounts.</p>'
      + steps('Step card: serving one pot', [('Cook the whole batch.', 'Use the family amount from the recipe.'), ('Plate the kidney portion first.', 'Weigh it the first few times until your eye learns what it looks like.'),
                                              ('Add the starch and vegetables.', 'Fill the rest of the plate with rice and the vegetable side.'), ('Season at the table.', 'Others can add patis or toyo to their own bowls.')]))
main = (nav([('hands', 'Hand portions'), ('nd', 'Not on dialysis'), ('hd', 'On dialysis'), ('foods', 'Protein in foods'), ('plates', 'One pot')]) +
        '<main class="container kk kkl" data-kkl-track="portions">'
        + lesson('hands', 1, 'Portions you can see', p1, 'portions')
        + '<div class="kkl-split">' + lesson('nd', 2, 'Not on dialysis', p2, 'portions') + lesson('hd', 3, 'On dialysis', p3, 'portions') + '</div>'
        + calc + lesson('foods', 4, 'Protein in common foods', p4, 'portions') + lesson('plates', 5, 'One pot, different plates', p5, 'portions')
        + '<p class="kkl-next"><a class="kk-btn" href="/kidney-kitchen/learn-prep">Next: Track 3, Food prep</a> <a class="kk-btn alt" href="/kidney-kitchen/learn">Back to all tracks</a></p></main>')
page('learn-portions', 'Portions and Protein for CKD and Dialysis | Kidney Kitchen',
     'Hand-size portion guide and protein targets for chronic kidney disease, with separate guidance for people not on dialysis and people on dialysis (KDOQI 2020, KDIGO 2024).',
     'Kidney Kitchen portions and protein', track_hero(t, 'How much is one serving, and how much protein you need. The answer is different before dialysis and on dialysis, so each has its own guide.'),
     main, PAGE_REFS)

# ═══════════════════════ Track 9: caregivers and cooks ═══════════════════════
S['kcuktaste'] = ('Kidney Care UK. (n.d.). <em>Loss of taste and kidney disease</em>.', 'https://kidneycareuk.org/kidney-disease-information/living-with-kidney-disease/managing-symptoms/loss-of-taste-and-kidney-disease/')
S['sguanci'] = ('Sguanci, M., Ferrara, G., Morales Palomares, S., Parozzi, M., Godino, L., Gazineo, D., Anastasi, G., &amp; Mancin, S. (2024). Dysgeusia and chronic kidney disease: A scoping review. <em>Journal of Renal Nutrition</em>, <em>34</em>(5), 374–390.', 'https://doi.org/10.1053/j.jrn.2024.04.005')
S['leiceat'] = ('University Hospitals of Leicester NHS Trust. (2022). <em>Kidney disease: Eating well with a small appetite</em>.', 'https://www.uhleicester.nhs.uk/wp-content/uploads/2025/06/1315_122022-Kidney-disease-Eating-well-with-a-small-appetite.pdf')
S['dorsettaste'] = ('Dorset County Hospital NHS Foundation Trust. (2024). <em>Taste changes in kidney disease</em>.', 'https://www.dchft.nhs.uk/wp-content/uploads/2024/01/Taste-Changes-in-Kidney-Disease-January-2024.pdf')
PAGE_REFS = ['fsis', 'temps', 'fdaph', 'kdigo', 'eatright', 'iddsi17', 'iddsi19', 'niddk', 'usdawash', 'foursteps', 'atrisk', 'thaw', 'fdaout', 'cdcout', 'storm', 'nkfem', 'cdccan', 'kcuktaste', 'sguanci', 'leiceat', 'dorsettaste', 'usda']
t = track('learn-caregivers')
c1 = (f'<p class="kk-lead">An hour or two on a weekend can cover most of the week. The food-safety rules come from the U.S. Department of Agriculture.{cite("fsis")}</p>'
      + steps('Step card: weekend batch prep', [
          ('Plan the week.', 'Pick the dishes in <a href="/kidney-kitchen/#week">Plan my week</a>, then print the grocery list.'),
          ('Cook the building blocks plain.', 'Rice, leached root crops, poached or steamed chicken and a pot of unsalted broth. Season each meal later. Rice keeps for a shorter time: see <a href="/kidney-kitchen/learn-mealprep#rice">Rice needs its own rule</a>.'),
          ('Cool fast.', 'Divide food into shallow containers so it cools quickly, and refrigerate within 2 hours of cooking.'),
          ('Portion and label.', 'Pack each meal by plate: "Pre-dialysis" or "Dialysis", with the date. A kitchen scale makes the first week easy.'),
          ('Store.', 'Refrigerator: eat within 3 to 4 days. Freezer: 3 to 4 months.'),
          ('Reheat to 74 °C (165 °F).', f'Heat leftovers until steaming hot all the way through; check with a food thermometer.{cite("fsis", "temps")}')])
      + note('kid', 'Keep potassium low in stored food:', 'leach root crops before you store them, and store vegetables drained, not sitting in their cooking water.')
      + '<p class="kk-small">For packed meals, reheating and dialysis-day baon, see <a href="/kidney-kitchen/learn-mealprep">Track 7, Meal prep and baon</a>.</p>')
c2 = (f'<p class="kk-lead">Philippine labels follow the FDA nutrition labeling rules.{cite("fdaph")} Read them in this order.</p>'
      + steps('Step card: reading the panel', [
          ('Serving size first.', 'Every number on the panel is for one serving. If the pack holds 3 servings and you eat it all, multiply by 3.'),
          ('Sodium in milligrams.', f'Compare with the daily limit your doctor set; KDIGO 2024 advises less than 2,000 mg of sodium a day for CKD.{cite("kdigo")} One serving with 600 mg is almost a third of that.'),
          ('Potassium and phosphorus are often missing.', 'Most Philippine panels do not list them. A blank does not mean zero.'),
          ('Then read the ingredients.', 'Look for "phos" words and potassium chloride, as taught in <a href="/kidney-kitchen/learn-basics#phos">Track 1, Lesson 3</a>.'),
          ('Check the allergen line.', 'Many packs say "Contains" or "May contain" milk, egg, soy, wheat, fish, shellfish or nuts.')])
      + '<p class="kkl-try"><b>Faster:</b> photograph the label with the <a href="/guides/ckd-label-scanner">Food Label Scanner</a>. Every Kidney Kitchen recipe also has its own Nutrition Facts label, for the plate you choose.</p>')
c3 = (f'<p class="kk-lead">Cross-contact happens when a trace of an allergen gets into food meant for someone allergic to it. These steps come from the Academy of Nutrition and Dietetics.{cite("eatright")}</p>'
      + steps('Step card: an allergy-safe kitchen', [
          ('Wash hands.', 'Clean, soapy water for 20 seconds before cooking the allergy-safe dish.'),
          ('Clean surfaces in two steps.', 'Wipe off crumbs with a dry towel first, then wash.'),
          ('Separate tools.', 'Use separate cutting boards, pots, strainers and utensils where you can. Color tape on handles helps.'),
          ('Cook the allergy-safe food first.', 'Make the allergen-free dish before anything that contains the allergen, then cover it.'),
          ('Store it high.', 'Keep allergen-containing foods on shelves below allergen-free foods, in the pantry, refrigerator and freezer.')])
      + '<div class="kkl-card"><h3>Hidden allergens in Filipino cooking</h3><ul class="kkl-two"><li><b>Patis</b>: fish</li><li><b>Bagoong alamang</b>: shrimp (shellfish)</li><li><b>Toyo</b>: soy and wheat</li>'
        '<li><b>Oyster sauce</b>: shellfish</li><li><b>Misua, pancit canton, lumpia wrappers</b>: wheat; canton and many wrappers also egg</li><li><b>Kare-kare sauce</b>: peanut</li></ul>'
        '<p class="kk-small">Set your allergies in your <a href="/kidney-kitchen/#profile">Kidney Kitchen profile</a> and every recipe flags them and suggests swaps.</p></div>')
lv = [('7', 'Easy to chew', 'Normal, soft foods. No hard, tough, chewy, stringy, crunchy or crumbly bits; no bones or husks. Breaks apart easily with the side of a fork.'),
      ('6', 'Soft and bite-sized', 'Pieces no larger than 1.5 cm for adults. Squashes under fork pressure and does not return to its shape. No dry bread or toast.'),
      ('5', 'Minced and moist', 'Pieces no more than 4 mm wide and 15 mm long for adults. Moist, no thin liquid separating. Falls off a tilted spoon.'),
      ('4', 'Pureed', 'Smooth, no lumps. Holds its shape on a spoon and plops off when tilted. Needs no chewing.')]
c4 = (f'<p class="kk-lead">The International Dysphagia Diet Standardisation Initiative (IDDSI) gives each food texture a number, so the whole care team uses the same words.{cite("iddsi17")} '
      'Use only the level a speech-language pathologist or doctor has prescribed.</p>'
      '<div class="kkl-iddsi">' + ''.join(f'<div class="lv{n}"><b>Level {n}</b><span class="nm">{nm}</span><span>{d}</span></div>' for n, nm, d in lv) + '</div>'
      f'<p class="kk-small">Definitions for adults, from the complete IDDSI framework.{cite("iddsi19")}</p>'
      + steps('Step card: the fork pressure test (Levels 6 and 7)', [('Press.', 'Press a piece with the back of a fork until your thumbnail turns white.'),
                                                                    ('Look.', 'Ready food squashes and does not spring back to its shape when you lift the fork.')])
      + steps('Step card: turning a Kidney Kitchen dish into Levels 6, 5 or 4', [
          ('Start with a moist method.', 'Braised, steamed or simmered dishes soften best (see <a href="/kidney-kitchen/learn-techniques">Track 4</a>).'),
          ('Level 6: cut.', 'Cut soft-cooked chicken, fish and vegetables into pieces no larger than 1.5 cm.'),
          ('Level 5: mince and moisten.', 'Mince to 4 mm and bind with a thick sauce from the dish, so no thin liquid pools on the plate.'),
          ('Level 4: purée.', 'Blend with a little sauce until smooth, then check that it holds its shape on a spoon.'),
          ('Separate soup from solids.', 'Thin broth with pieces in it is a mixed texture; serve them apart unless your clinician says otherwise.')])
      + note('kid', 'Kidney check:', f'sauce and broth used to moisten food count as fluid if you have a fluid limit.{cite("niddk")} Every Kidney Kitchen recipe has a <b>Softer textures</b> section with the steps for that dish.'))
c0 = (f'<p class="kk-lead">Kidney disease, diabetes and transplant medicines all make it harder to fight germs from food.{cite("atrisk")} So food safety matters more in a kidney kitchen, and it starts with a habit many of us grew up with: washing the chicken.</p>'
      + facts([('60%', f'of people who washed raw chicken had its bacteria in their sink afterward.{cite("usdawash")}'),
               ('26%', f'of them carried the bacteria to their salad.{cite("usdawash")}'),
               ('74 °C / 165 °F', f'inside the thickest part makes chicken safe. Rinsing does not.{cite("temps")}')])
      + note('stop', 'Do not wash raw chicken, meat or fish fillets', f'Water splashes germs onto the sink, the counter and other food. Salt, vinegar and calamansi do not kill them either.{cite("usdawash", "foursteps")} If the chicken is wet or has bits on it, pat it with a paper towel, throw the towel away, and wash your hands.')
      + steps('Step card: from the bag to the pot', [
          ('Thaw it cold.', f'In the refrigerator overnight, or in a leak-proof bag in cold water, changing the water every 30 minutes. If you use a microwave, cook right away. Never thaw on the counter or in hot water.{cite("thaw")}'),
          ('Prepare the vegetables first.', 'Cut salad, fruit and anything eaten raw before the chicken or fish comes out.'),
          ('Give raw meat its own board and knife.', f'If you have only one board, wash it with hot, soapy water before the next food touches it.{cite("foursteps")}'),
          ('Marinate in the refrigerator.', 'Use a covered bowl on the lowest shelf. Throw away the used marinade, or boil it before it becomes a sauce.'),
          ('Wash your hands for 20 seconds.', f'With soap, right after touching raw chicken or fish, and before you touch the salt, the faucet or your phone.{cite("foursteps")}'),
          ('Clean the sink and counter.', f'Hot, soapy water first, then a kitchen sanitizer.{cite("usdawash")}'),
          ('Check the temperature.', f'Chicken 74 °C (165 °F), fish 63 °C (145 °F).{cite("temps")} Then serve on a clean plate, never the one that held it raw.')])
      + '<div class="kkl-card"><h3>Whole fish from the market</h3><p>Ask the vendor to scale, gut and clean it for you. If you must do it at home, work in the sink with a slow, gentle stream of water, keep other food away, then clean the sink and counter as above.</p></div>'
      + bullets('warn', 'Common mistakes', [
          'Judging chicken by color. Meat can lose its pink color before it is hot enough to be safe. Use a thermometer.',
          f'Leaving cooked food out until the next meal. Refrigerate it within 2 hours, or within 1 hour when it is hotter than 32 °C.{cite("foursteps")}',
          'Using the same towel for hands, dishes and the counter.']))
c5 = (f'<p class="kk-lead">When the power goes out, the refrigerator is on a clock. This lesson covers the kitchen: what to eat first, what to throw away, and how to cook safely.</p>'
      + facts([('4 hours', f'a refrigerator keeps food cold with the door closed.{cite("fdaout")}'),
               ('48 hours', f'for a full freezer kept closed. A half-full one lasts 24 hours.{cite("fdaout")}'),
               ('4 °C / 40 °F', f'or colder is safe. Keep a cheap thermometer inside.{cite("fdaout")}')])
      + note('stop', 'On dialysis? Call your unit before the storm', 'Ask about an earlier session and a backup center. If you may miss a session, use the <a href="/downloads/three-day-emergency-kidney-diet.html">Three-Day Emergency Kidney Diet</a>. It is a short-term plan for adults on hemodialysis, and it does not replace dialysis. The full plan is in the <a href="/guides/typhoon-disaster-preparedness-dialysis">typhoon guide</a>.')
      + steps('Step card: when a storm is forecast', [
          ('Freeze water.', 'Fill clean containers and freeze them. They keep the freezer cold longer and give you safe water later.'),
          ('Pack the freezer tight.', 'Group food together. Freeze what you will not eat in the next two days.'),
          ('Cook less, not more.', 'Do not fill the refrigerator with leftovers just before a brownout.'),
          ('Set aside a no-cook shelf.', f'White bread, unsalted crackers, low-sodium canned tuna or chicken, canned fruit, jam, and a manual can opener.{cite("nkfem")}'),
          ('Buy small cans.', 'One can, one meal, no leftovers to keep cold.')])
      + table(['When the power is out', 'What to eat'], [
          ['<b>First 4 hours</b>', 'Refrigerator food: cooked dishes, fresh chicken and fish, milk, eggs. Open the door once, take what you need, close it'],
          ['<b>Up to 24 or 48 hours</b>', 'Freezer food, while it still has ice crystals or is 4 °C or colder. Cook it right away'],
          ['<b>After that</b>', 'The no-cook shelf. Open cans only at mealtime']],
        f'Times: U.S. Food and Drug Administration.{cite("fdaout")}', 'kkl-stack')
      + steps('Step card: when the power comes back', [
          ('Check the thermometer.', f'Throw away meat, fish, eggs, milk and leftovers that were above 4 °C for 4 hours or more.{cite("fdaout")}'),
          ('Check the freezer.', f'Food that still has ice crystals, or is at 4 °C or colder, can be refrozen or cooked.{cite("fdaout")}'),
          ('Never taste to test.', f'Spoiled food can look and smell normal. When in doubt, throw it out.{cite("storm", "fdaout")}'),
          ('Be strict with flood water.', f'Throw away anything it touched, unless it is in an undamaged metal can that you can wash and sanitize.{cite("fdaout")}'),
          ('Ask about your medicines.', f'Insulin and some dialysis injections need the cold. After a day without power, ask your pharmacist or dialysis unit before you use them.{cite("cdcout")}')])
      + note('stop', 'Never cook with charcoal or a camping stove indoors', f'They give off carbon monoxide, a gas you cannot see or smell, and it can kill. Use them outdoors only. Keep a generator outside too, at least 6 meters (20 feet) from doors and windows.{cite("cdcout")}')
      + bullets('warn', 'Relief goods and quick fixes to watch', [
          'Instant noodles: skip the seasoning packet and the soup.',
          'Sardines and other canned fish: drain, rinse, and keep the portion small.',
          'Buko juice: high in potassium, so it is not a safe stand-in for water if you have a potassium limit.',
          'Cooked rice at room temperature: cook one meal at a time and do not save it.']))
c6 = (f'<p class="kk-lead">When kidneys fail, a waste called urea builds up, and it can change how food tastes. A dry mouth and some medicines can do it too.{cite("kcuktaste")} The right cooking changes can make food pleasant again.</p>'
      + note('stop', 'Tell the kidney team', 'Report it if you are losing weight without trying, eating much less than usual, vomiting, or feeling too low to eat. The team can check your blood tests, your dialysis and your medicines. Do not stop a medicine on your own.')
      + table(['If food tastes', 'Try this'], [
          ['<b>Bitter</b>', 'Less coffee and chocolate. Brush a little honey on chicken or fish. Serve the food cool or at room temperature'],
          ['<b>Like metal</b>', 'Cook in glass or ceramic, not bare metal. Eat with a plastic or wooden spoon. Have a mint before the meal. Use fresh food instead of canned'],
          ['<b>Too salty</b>', 'Choose naturally sweet foods. Leave out the toyo and patis'],
          ['<b>Like nothing</b>', 'Calamansi, vinegar, ginger, garlic, herbs or chili. Marinate the meat or fish first. Do not add salt'],
          ['<b>Wrong, but only meat</b>', 'Marinate it, or change the protein: egg, fish, chicken or tofu'],
          ['<b>Dry in the mouth</b>', 'Less salt, sugar-free gum, or small pieces of frozen fruit. Count the fruit in your potassium and fluid plan']],
          f'From kidney dietitians in the United Kingdom.{cite("kcuktaste", "leiceat", "dorsettaste")} If you have diabetes, count the honey and mints.', 'kkl-stack')
      + steps('Step card: eat enough when you are not hungry', [
          ('Eat small and often.', f'Three small meals and 2 to 3 snacks.{cite("leiceat")}'),
          ('Use your best hour.', 'Eat the most when your appetite is best, even if that is breakfast.'),
          ('Use a smaller plate.', 'A full big plate can take away your appetite.'),
          ('Do not fill up on drinks.', 'Have them after the meal, not just before it.'),
          ('Keep smells away.', 'If cooking makes you feel sick, serve food cold or cool, and ask someone else to cook.'),
          ('Add energy, not volume.', f'Stir in 1 tablespoon of oil: about 120 calories, with no potassium, phosphorus or sodium.{cite("usda")}')])
      + steps('Step card: a mouth rinse before you eat', [
          ('Mix.', f'1 level teaspoon of baking soda in 500 ml of drinking water. Make it fresh each day.{cite("kcuktaste")}'),
          ('Rinse and spit.', f'Use 10 to 20 ml, up to 4 times a day. Do not swallow it.{cite("kcuktaste", "dorsettaste")} It is high in sodium.'),
          ('Brush.', 'Clean your teeth and tongue well too.')])
      + note('kid', 'Less salt may help your taste come back', f'In a review of 13 studies in people with CKD, learning to eat less salt improved their taste. Results for zinc were mixed, so ask your doctor before you buy it.{cite("sguanci")}')
      + note('warn', 'Before you add milk, cheese or a nutrition drink', f'Milk and cheese may need limits if your potassium or phosphorus is high. A nutrition drink counts as fluid. Take it between meals, and ask your dietitian which one fits you.{cite("leiceat")} Never eat balimbing (star fruit).')
      + tip_links([('arroz-caldo-manok', 'Arroz caldo'), ('chinese-steamed-egg-custard', 'Silky steamed egg'), ('goi-cuon-fresh-spring-rolls', 'Fresh spring rolls, served cold')]))
main = (nav([('raw', 'Raw chicken and fish'), ('batch', 'Batch prep'), ('label', 'Nutrition Facts'), ('allergy', 'Allergens'), ('texture', 'Textures (IDDSI)'), ('typhoon', 'Typhoon and brownout'), ('appetite', 'Appetite and taste')]) +
        '<main class="container kk kkl" data-kkl-track="caregivers">'
        + lesson('raw', 1, 'Handle raw chicken and fish safely', c0, 'caregivers') + lesson('batch', 2, 'Batch prep for the week', c1, 'caregivers') + lesson('label', 3, 'Read the Nutrition Facts panel', c2, 'caregivers')
        + lesson('allergy', 4, 'Keep allergens apart', c3, 'caregivers') + lesson('texture', 5, 'Softer textures for swallowing problems (IDDSI)', c4, 'caregivers')
        + lesson('typhoon', 6, 'Typhoon and brownout kitchen', c5, 'caregivers')
        + lesson('appetite', 7, 'When appetite is poor or food tastes wrong', c6, 'caregivers')
        + '<p class="kkl-next"><a class="kk-btn" href="/kidney-kitchen/learn">Back to all tracks</a> <a class="kk-btn alt" href="/kidney-kitchen/#recipes">Cook a recipe</a></p></main>')
page('learn-caregivers', 'For Caregivers and Cooks: Food Safety, Batch Prep, Labels, IDDSI | Kidney Kitchen',
     'A practical guide for caregivers and cooks of people with CKD: safe handling of raw chicken and fish, weekly batch prep, reading the Nutrition Facts panel, preventing allergen cross-contact, IDDSI texture levels, cooking through a brownout, and what to cook when appetite is poor or food tastes wrong.',
     'Kidney Kitchen for caregivers and cooks', track_hero(t, 'For the person who shops, cooks and plates the food. Seven lessons that make a kidney diet safer and easier to run in a busy household.'),
     main, PAGE_REFS)

# ═══════════════════════ Track 5: flavor without the salt (William, Dec 22 2026) ═══════════════════════
# Food values: USDA SR Legacy and the DOST-FNRI Philippine Food Composition Table (read Dec 22 2026). Per-spoon values for
# our own mixes are worked out from the ingredients; the recipes have not been test-cooked, and the page says so.
S['fnri'] = ('Department of Science and Technology, Food and Nutrition Research Institute. (n.d.). <em>Philippine food composition tables: Shrimp, sergestid, dried (alamang, tuyo), and bagoong alamang entries</em>.', 'https://i.fnri.dost.gov.ph/fct/library/report/4191')
S['fdamsg'] = ('U.S. Food and Drug Administration. (n.d.). <em>Questions and answers on monosodium glutamate (MSG)</em>.', 'https://www.fda.gov/food/food-additives-petitions/questions-and-answers-monosodium-glutamate-msg')
S['nomura'] = ('Nomura, S., Tanaka, S., Eguchi, A., Kawashima, T., Nakamura, H., Lwin, K. S., Yamasaki, L., Yoneoka, D., Tanoe, Y., Adachi, M., Hayabuchi, H., Koganemaru, S., Nishimura, T., Sigel, B., Uneyama, H., &amp; Shibuya, K. (2023). Salt intake reduction using umami substance-incorporated food: A secondary analysis of NHANES 2017–2018 data. <em>Public Health Nutrition</em>, <em>26</em>(2), 488–495.', 'https://doi.org/10.1017/S136898002200249X')
S['chow'] = ('Chow, J. Y., Shahar, S., Haron, H., &amp; Ong, Y. Q. (2025). A convenience sample based market survey of the food additive monosodium glutamate (MSG) in processed foods in Malaysia. <em>Journal of Nutritional Science</em>, <em>14</em>, e70.', 'https://doi.org/10.1017/jns.2025.10039')
S['dougkas'] = ('Dougkas, A., Vannereux, M., &amp; Giboreau, A. (2019). The impact of herbs and spices on increasing the appreciation and intake of low-salt legume-based meals. <em>Nutrients</em>, <em>11</em>(12), 2901.', 'https://doi.org/10.3390/nu11122901')
S['myrdal'] = ('Myrdal Miller, A., Mills, K., Wong, T., Drescher, G., Lee, S. M., Sirimuangmoon, C., Schaefer, S., Langstaff, S., Minor, B., &amp; Guinard, J.-X. (2014). Flavor-enhancing properties of mushrooms in meat-based dishes in which sodium has been reduced and meat has been partially substituted with mushrooms. <em>Journal of Food Science</em>, <em>79</em>(9), S1795–S1804.', 'https://doi.org/10.1111/1750-3841.12549')
S['clemsondry'] = ('Clemson Cooperative Extension, Home &amp; Garden Information Center. (n.d.). <em>Drying vegetables</em>.', 'https://hgic.clemson.edu/factsheet/drying-vegetables/')
S['umndry'] = ('University of Minnesota Extension. (n.d.). <em>Drying food</em>.', 'https://extension.umn.edu/preserving-and-preparing/drying-food')
S['ksjerky'] = ('Kansas State University Research and Extension. (n.d.). <em>Dry meat safely at home</em> (MF3173).', 'https://bookstore.ksre.ksu.edu/download/dry-meat-safely-at-home_MF3173')
S['motomato'] = ('University of Missouri Extension. (n.d.). <em>How to can fresh tomato products</em> (GH1456).', 'https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/hesguide/foodnut/gh1456.pdf')
S['ahaketchup'] = ('American Heart Association. (n.d.). <em>Ketchup: Homemade condiments</em>.', 'https://recipes.heart.org/en/recipes/ketchup---homemade-condiments')
S['asakusa'] = ('Asakusa, S., Watanabe, H., &amp; Akiyama, F. (1981). Study of low salt diet: Part III. De-salting effect of pre-treatment of cooking. <em>The Japanese Journal of Nutrition and Dietetics</em>, <em>39</em>(6), 267–273.', 'https://doi.org/10.5264/eiyogakuzashi.39.267')
S['jones'] = ('Jones, W. L. (2001). Demineralization of a wide variety of foods for the renal patient. <em>Journal of Renal Nutrition</em>, <em>11</em>(2), 90–96.', 'https://doi.org/10.1016/s1051-2276(01)38751-4')
S['shanti'] = ('Shanti, K. N., Martin, B. M., Nagpal, S., Metcalfe, D. D., &amp; Rao, P. V. (1993). Identification of tropomyosin as the major shrimp allergen and characterization of its IgE-binding epitopes. <em>Journal of Immunology</em>, <em>151</em>(10), 5354–5363.', 'https://pubmed.ncbi.nlm.nih.gov/7693809/')
S['fitriana'] = ('Fitriana, F., Anuntawirun, S., Roongrojmongkhon, N., Dachsri, P., Atwill, E. R., Thiptara, A., &amp; Jeamsripong, S. (2026). Exploring physicochemical property and food safety in dried shrimp production: Risks and mitigation strategies. <em>PLoS ONE</em>, <em>21</em>(2), e0342315.', 'https://doi.org/10.1371/journal.pone.0342315')
S['kdigombd'] = ('Kidney Disease: Improving Global Outcomes (KDIGO) CKD-MBD Work Group. (2017). <em>KDIGO 2017 clinical practice guideline update for CKD-MBD: Quick reference guide</em>.', 'https://kdigo.org/wp-content/uploads/2020/05/KDIGO-Quick_ref_guide_website_150420.pdf')
S['fnrioyster'] = ('Department of Science and Technology, Food and Nutrition Research Institute. (n.d.). <em>Philippine food composition tables: Oyster, dried (G188)</em>.', 'https://i.fnri.dost.gov.ph/fct/library/report/4168')
S['feastoyster'] = ('Schemmel, T. (n.d.). <em>Vegan oyster sauce</em>. Feasting at Home.', 'https://www.feastingathome.com/vegan-oyster-sauce/')
S['cdcvibrio'] = ('Centers for Disease Control and Prevention. (n.d.). <em>Preventing Vibrio infection</em>.', 'https://www.cdc.gov/vibrio/prevention/index.html')
S['cfsoyster'] = ('Centre for Food Safety, Government of the Hong Kong Special Administrative Region. (2007, March). Food incident highlight: Cadmium in dried oysters. <em>Food Safety Focus</em>, 8.', 'https://www.cfs.gov.hk/english/multimedia/multimedia_pub/multimedia_pub_fsf_08_03.html')
S['atsdrcd'] = ('Agency for Toxic Substances and Disease Registry. (n.d.). <em>ToxFAQs for cadmium</em>.', 'https://wwwn.cdc.gov/TSP/ToxFAQs/ToxFAQsDetails.aspx?faqid=47&amp;toxid=15')
S['karuna'] = ('Karunathilake, W. D. K., Hettiarachchi, S. S., &amp; Rathnayake, R. M. U. S. K. (n.d.). <em>Physicochemical analysis of oven dried raw tamarind (Tamarindus indica) powder to produce value-added products</em> [Abstract]. CORE.', 'https://core.ac.uk/download/520145308.pdf')
S['clements'] = ('Clements, C. (n.d.). <em>Tamarind powder: Uses, benefits, and how to make it</em>. SixHerbs.', 'https://sixherbs.com/tamarind-library/tamarind-powder/')
S['sinigangmix'] = ('Sainsbury’s. (n.d.). <em>Mama Sita’s sinigang sa sampalok tamarind seasoning, 50 g</em> [Product label].', 'https://www.sainsburys.co.uk/groceries/product/mama-sita-s-50g-sinigang-sa-sampalok-tamarind-seasoning')
PAGE_REFS = ['kdigo', 'usda', 'niddk', 'greer', 'dougkas', 'fdamsg', 'nomura', 'chow', 'myrdal', 'clemsondry', 'fsis', 'umndry', 'ksjerky', 'cdccan', 'motomato', 'ahaketchup', 'fnri', 'asakusa', 'jones', 'kdigombd', 'shanti', 'fitriana', 'feastoyster', 'fnrioyster', 'cdcvibrio', 'cfsoyster', 'atsdrcd', 'sinigangmix', 'karuna', 'clements']
t = track('learn-flavor')
f1 = (
 f'<p class="kk-lead">You do not have to give up toyo and patis. Choose the bottle with less sodium, measure it, and add it once. KDIGO 2024 advises less than 2 g (2,000 mg) of sodium a day for people with chronic kidney disease (CKD).{cite("kdigo")}</p>'
 + table(['Seasoning', 'Amount', 'Sodium', 'Potassium'], [
     ['Table salt', '1 teaspoon', '2,325 mg', '0 mg'],
     ['Patis (fish sauce)', '1 tablespoon', '1,413 mg', '52 mg'],
     ['Toyo (soy sauce)', '1 tablespoon', '879 mg', '70 mg'],
     ['Toyo, reduced sodium, brewed', '1 tablespoon', '576 mg', '56 mg'],
     ['Toyo, reduced sodium, hydrolyzed protein', '1 tablespoon', '462 mg', '<b>496 mg</b>'],
     ['MSG (vetsin)', '1 teaspoon', 'about 490 mg', '0 mg']],
   f'USDA FoodData Central (SR Legacy), rounded.{cite("usda")} MSG is worked out from its sodium content, about 12% by weight. Brands differ: check your bottle.', 'kkl-num kkl-stack')
 + note('stop', 'Less sodium can mean more potassium', f'Look at the fifth row: one kind of reduced-sodium toyo has about seven times the potassium of regular toyo. Some products replace salt with potassium chloride. Read the ingredient list for “potassium”, and do not use these products unless your doctor says they are safe for you.{cite("niddk", "greer")}')
 + steps('Step card: choose a bottle', [
     ('Match the serving size.', 'One label may use 1 teaspoon and another 1 tablespoon. One tablespoon is 3 teaspoons.'),
     ('Compare the sodium.', 'Pick the lower number for the same amount.'),
     ('Read the ingredients.', 'Look for “potassium chloride” and for “phos” words.'),
     ('Measure at home.', 'Pour into a teaspoon first, never straight into the pot.')])
 + bullets('warn', 'Common mistakes', [
     'Using more because the label says “less salt”.',
     'Adding toyo, patis and a seasoning cube to the same dish. Choose one salty ingredient.',
     'Making toyo or patis at home with less salt. Salt is what keeps them safe while they ferment, so buy these and use less.'])
)
f2 = (
 '<p class="kk-lead">A dip tastes salty because it touches your tongue first. Mix a little toyo or patis with something sour and aromatic, and each spoon carries much less salt.</p>'
 + table(['Dip, 1 tablespoon', 'Sodium'], [
     ['Plain patis', '1,413 mg'], ['Stretched patis', 'about 140 mg'], ['Plain toyo', '879 mg'], ['Stretched toyo', 'about 220 mg']],
   'The stretched values are worked out from the two recipes below.' + cite('usda'), 'kkl-num')
 + steps('Step card: stretched toyo', [
     ('Start with 1 tablespoon of toyo.', 'Measure it. This is all the salt in the bowl.'),
     ('Add 3 tablespoons of sour and water.', 'Use 2 tablespoons of vinegar or calamansi juice and 1 tablespoon of water.'),
     ('Add flavor.', '1 clove of garlic, sliced onion, black pepper and a little siling labuyo.'),
     ('Serve by the spoon.', 'It makes about 4 tablespoons. One tablespoon is one serving.')])
 + steps('Step card: stretched patis', [
     ('Start with 1 teaspoon of patis.', 'A teaspoon, not a tablespoon.'),
     ('Add 3 tablespoons of calamansi juice or vinegar.', 'Sour taste stands in for some of the salt.'),
     ('Add ginger or chili.', 'Grated ginger goes well with chicken. Chili goes well with fish.'),
     ('Make it fresh.', 'Mix only what you need for the meal.')])
 + note('chef', 'Add it at the end', 'Stir the measured toyo or patis in just before serving. You taste it on the surface of the food, so a smaller amount goes further.')
 + note('kid', 'On a fluid limit?', 'Dip the food lightly and leave the rest in the bowl.')
)
f3 = (
 '<p class="kk-lead">Umami is the savory taste of mushrooms, tomato, dried fish and MSG. It makes food taste fuller, so you can use less salt. It does not cancel the salt that is already there.</p>'
 + facts([('12%', 'of MSG is sodium. Table salt is about 39% sodium.'),
          ('77 mg', f'potassium in 5 g of dried shiitake, with only 1 mg of sodium.{cite("usda")}'),
          ('About 2×', f'the sodium in products with MSG, compared with those without, in a survey of 1,076 processed foods in Malaysia.{cite("chow")}')])
 + '<h3 class="kkl-h3">MSG: a swap, not an extra</h3>'
 + f'<p>The U.S. Food and Drug Administration considers MSG generally recognized as safe. A few people may have short-lived symptoms, such as headache or flushing, after 3 g or more without food.{cite("fdamsg")} A modeling study estimated that adults in the United States could eat about 7% to 14% less salt if umami ingredients replaced some of it.{cite("nomura")} It did not study people with kidney disease.</p>'
 + table(['Seasoning for one family pot', 'Sodium'], [
     ['½ teaspoon salt', 'about 1,160 mg'], ['¼ teaspoon salt and ¼ teaspoon MSG', 'about 700 mg'], ['½ teaspoon salt and ¼ teaspoon MSG', 'about 1,290 mg']],
   'The second row saves salt. The third row adds to it.' + cite('usda'), 'kkl-num')
 + steps('Step card: mushroom powder', [
     ('Buy dried shiitake.', 'Choose plain dried mushrooms with nothing added. Break off the hard stems.'),
     ('Dry until brittle.', f'If they bend, dry them in an oven or dehydrator at about 60°C (140°F) until they snap.{cite("umndry")}'),
     ('Grind.', 'Use a clean blender or spice grinder. Let the dust settle before you open it.'),
     ('Store dry.', f'Keep it in a sealed jar in a cool, dark place. Dried vegetables lose quality faster in heat, so make small batches and use them within about 3 months.{cite("clemsondry")}'),
     ('Cook it in.', 'Stir ½ to 1 teaspoon into soup, giniling or ginisa while it cooks. Do not eat it raw.')])
 + note('ok', 'What to use instead of MSG', 'Mushroom powder, sautéed fresh mushrooms, toasted garlic, slowly browned onion, or a spoon of no-salt tomato paste.')
 + note('warn', 'If you have a potassium limit', f'Drying concentrates potassium. Keep to 1 teaspoon of mushroom powder in a family dish. In a test kitchen study, fresh mushrooms in a meat dish kept the overall flavor with 25% less salt, but not all of the salty taste.{cite("myrdal")}')
)
f4 = (
 f'<p class="kk-lead">Ready-made ginisa mixes and all-purpose granules are mostly salt: about 955 mg of sodium in 1 teaspoon of bouillon granules.{cite("usda")} Your own mix can have almost none.</p>'
 + steps('Step card: salt-free ginisa mix', [
     ('Measure.', '4 tablespoons garlic powder, 2 tablespoons onion powder, 2 tablespoons mushroom powder, 1 teaspoon white or black pepper, ½ teaspoon luyang dilaw (turmeric).'),
     ('Check the packs.', 'Buy garlic powder and onion powder, not garlic salt or onion salt.'),
     ('Mix and sift.', 'Break up the lumps. This makes about ½ cup.'),
     ('Label and store.', 'Write the date. Keep it sealed and dry, and use it within about 3 months.'),
     ('Use.', 'Add 1 teaspoon for every 2 servings, while the garlic and onion are cooking.')])
 + table(['1 teaspoon', 'Sodium', 'Potassium'], [
     ['Bouillon granules', '955 mg', '12 mg'], ['Our salt-free ginisa mix', 'about 1 mg', 'about 30 mg']],
   'Our mix is worked out from USDA values for each ingredient.' + cite('usda'), 'kkl-num kkl-stack')
 + '<h3 class="kkl-h3">Change the flavor</h3>'
 + '<div class="kkl-flavor">'
   '<div><b>For chicken</b><span>Add dried thyme, ground bay leaf and a little ground ginger.</span></div>'
   '<div><b>For fish</b><span>Add dried dill and lemongrass powder. Finish with calamansi.</span></div>'
   '<div><b>For vegetables</b><span>Add paprika and more black pepper.</span></div>'
   '<div><b>For giniling</b><span>Add cumin and oregano.</span></div></div>'
 + note('kid', 'Does it work without salt?', f'In a trial with 94 people, bean dishes with half the salt plus herbs and spices were liked as much as the same dishes with full salt.{cite("dougkas")} If food still tastes flat, add calamansi first, then a measured pinch of salt.')
 + note('stop', 'Do not add salt substitutes to the mix', f'Many are potassium chloride. They can raise blood potassium to a dangerous level in kidney disease.{cite("niddk", "greer")}')
)
f5 = (
 '<p class="kk-lead">The chicken taste in a cube is mostly salt, MSG and flavoring. For real chicken flavor, make a small pot of broth with no salt, boil it down, and freeze it in cubes.</p>'
 + steps('Step card: no-salt chicken cubes', [
     ('Simmer.', 'Put about 1 kg of chicken bones, necks or wings in a pot with onion, garlic, ginger, bay leaf and peppercorns. Cover with water. Simmer gently for 1½ to 2 hours.'),
     ('Strain and skim.', 'Take out the solids and spoon off the fat.'),
     ('Boil it down.', 'Boil the broth without a lid until about 1½ cups are left.'),
     ('Cool fast.', f'Pour it into a shallow dish. Refrigerate it within 2 hours.{cite("fsis")}'),
     ('Freeze in cubes.', f'Fill an ice cube tray, then move the cubes to a labeled bag. Use them within 3 to 4 months.{cite("fsis")}'),
     ('Use.', 'Drop 1 or 2 frozen cubes into the pan for ginisa, sauce or gravy.')])
 + note('warn', 'Boiling down also concentrates minerals', 'Broth from bones holds potassium and phosphorus from the chicken. We have no laboratory value for these cubes, so use 1 or 2 for a whole dish. They count as fluid too. If your blood potassium or phosphate is high, ask your dietitian first.')
 + '<h3 class="kkl-h3">What about chicken powder?</h3>'
 + f'<p>We looked for a tested home method and did not find one. Poultry must reach 74°C (165°F) before drying, and drying raw poultry is not recommended.{cite("ksjerky")} Powdered meat spoils easily in a warm kitchen. Frozen cubes are safer. For a dry seasoning, use the ginisa mix in Lesson 4 with thyme and bay leaf.</p>'
 + bullets('warn', 'Common mistakes', [
     'Adding a seasoning cube “for color”. Use turmeric or atsuete (annatto).',
     'Leaving the pot on the stove overnight. Harmful germs can grow in warm broth.',
     'Buying “chicken powder” as a healthy swap. Most kinds are salty, like cubes: read the label.'])
)
f6 = (
 '<p class="kk-lead">Homemade tomato sauce takes away the added salt. It does not take away the potassium. Boiling down removes water, and the potassium stays in the pot.</p>'
 + table(['Tomato product', 'Amount', 'Sodium', 'Potassium'], [
     ['Fresh kamatis', '1 medium (123 g)', '6 mg', '292 mg'],
     ['Tomato sauce, canned', '¼ cup', '290 mg', '182 mg'],
     ['Tomato sauce, no salt added', '¼ cup', '7 mg', '182 mg'],
     ['Tomato paste, no salt added', '1 tablespoon', '9 mg', '162 mg']],
   'USDA FoodData Central (SR Legacy), rounded.' + cite('usda'), 'kkl-num kkl-stack')
 + steps('Step card: no-salt tomato sauce', [
     ('Peel.', 'Cut a small cross in 1 kg of ripe kamatis. Dip them in boiling water for 1 minute, then in cold water, and slip off the skins.'),
     ('Chop and seed.', 'Scoop out most of the seeds and juice.'),
     ('Cook the base.', 'Soften 1 onion and 4 cloves of garlic in 1 tablespoon of oil.'),
     ('Simmer.', 'Add the tomatoes, bay leaf, basil or oregano, and pepper. Simmer for 30 to 45 minutes, until thick. Add no salt.'),
     ('Portion and freeze.', 'Freeze in ¼ cup portions. Label them with the date.')])
 + steps('Step card: tomato paste', [
     ('Start with plain sauce.', 'Cook tomatoes alone, without oil or onion, and blend until smooth.'),
     ('Cook it down slowly.', 'Use a wide pan on low heat. Stir often, until a spoon leaves a clear path.'),
     ('Freeze by the tablespoon.', 'Use an ice cube tray. One cube is one portion.')])
 + '<div class="kkl-card kkl-example"><h3>Worked example: how much potassium is in ¼ cup?</h3>'
   '<p>1 kg of fresh kamatis holds about 2,370 mg of potassium. If it cooks down to 3 cups, each ¼ cup has about 200 mg. If it cooks down to 2 cups, each ¼ cup has about 300 mg. The thicker the sauce, the smaller the portion.</p></div>'
 + note('kid', 'Make a little tomato go further', 'Mix 1 tablespoon of no-salt paste with 3 tablespoons of water for ¼ cup of quick sauce: about 160 mg of potassium and 9 mg of sodium. Add roasted red bell pepper for color and sweetness.')
 + note('stop', 'Do not keep homemade sauce in jars on the shelf', f'Tomatoes are not always acidic enough to be safe. Jars need added acid and a tested canning recipe, and a bad seal or a wrong step can cause botulism, a life-threatening poisoning.{cite("cdccan", "motomato")} Freeze it instead.')
)
f7 = (
 f'<p class="kk-lead">One tablespoon of bottled ketchup has about 154 mg of sodium.{cite("usda")} That sounds small, but few people stop at one. Homemade ketchup has almost no sodium. It still has potassium and sugar, so the spoon still counts.</p>'
 + table(['Ketchup, 1 tablespoon', 'Sodium', 'Potassium'], [
     ['Bottled ketchup', '154 mg', '48 mg'], ['Homemade tomato ketchup', 'about 5 mg', 'about 85 mg'], ['Homemade banana ketchup', 'under 1 mg', 'about 40 mg']],
   'Bottled: USDA.' + cite('usda') + ' Homemade: worked out from the ingredients, if tomato ketchup makes 1 cup and banana ketchup makes 1½ cups.', 'kkl-num kkl-stack')
 + steps('Step card: tomato ketchup', [
     ('Mix.', '½ cup no-salt tomato paste, ½ cup water, 3 tablespoons vinegar, 1 tablespoon sugar, ¼ teaspoon garlic powder, ¼ teaspoon onion powder, and a pinch each of pepper and cinnamon.'),
     ('Simmer.', 'Cook on low heat for 5 to 10 minutes, stirring, until it coats the spoon.'),
     ('Taste.', 'Add vinegar if it is flat, or water if it is too thick. Do not add salt.'),
     ('Store.', f'Keep it in a clean, covered glass jar in the refrigerator. Use it within 2 weeks, or freeze it.{cite("ahaketchup")}')])
 + steps('Step card: banana ketchup', [
     ('Cook the base.', 'Soften half an onion and 2 cloves of garlic in 1 teaspoon of oil.'),
     ('Add the rest.', '1 cup mashed ripe lakatan or latundan, ½ cup vinegar, ½ cup water, 3 tablespoons sugar, 1 teaspoon paprika, and a pinch each of ground cloves and pepper.'),
     ('Simmer and blend.', 'Cook for 10 to 15 minutes, stirring often, then blend until smooth.'),
     ('Color it.', 'Paprika turns it orange. For red, stir in a little atsuete (annatto) water.'),
     ('Store.', f'We found no tested storage time for this recipe, so treat it like leftovers: 3 to 4 days in the refrigerator. Freeze the rest in small portions.{cite("fsis")}')])
 + note('warn', 'If you have diabetes', 'Banana ketchup has both fruit and added sugar. Start with 1 tablespoon of sugar and taste. Count it in your meal.')
 + note('ok', 'Love ketchup with everything?', 'Put 1 tablespoon on the plate and leave the bottle in the kitchen. Or change the dip: spiced vinegar with garlic and chili has no sodium and very little potassium.')
)
f8 = (
 '<p class="kk-lead">Kare-kare and green mango call for bagoong. Dried alamang (tiny dried shrimp) can stand in for it if you soak it, boil it, throw the water away, and keep the portion small.</p>'
 + table(['Food', 'Amount', 'Sodium', 'Phosphorus'], [
     ['Bagoong alamang, raw paste', '1 tablespoon (16 g)', '703 mg', '39 mg'],
     ['Bagoong alamang, sautéed', '1 tablespoon (16 g)', '181 mg', '78 mg'],
     ['Dried alamang, before soaking', '5 g', '145 mg', '31 mg'],
     ['Our ginisang dried alamang', '1 tablespoon', 'about 75 mg or less', 'about 25 mg or less']],
   f'Philippine Food Composition Tables, DOST-FNRI.{cite("fnri")} Our recipe is worked out from dried alamang before soaking, so the true amount is probably lower. Bottled sautéed bagoong can be much saltier: check the label.', 'kkl-num kkl-stack')
 + note('warn', 'Dried alamang is not salt-free', f'By weight it is salty: about 2,900 mg of sodium in 100 g.{cite("fnri")} Sellers also differ. In 201 samples of dried shrimp from Thailand, the average was 7.8 g of salt in 100 g, with wide differences.{cite("fitriana")} A mild taste does not prove that it is low in sodium.')
 + steps('Step card: soak, boil, discard', [
     ('Weigh 20 g.', 'Buy plain dried alamang with no added color. Pick out sand and shells.'),
     ('Soak in hot water for 15 minutes.', 'Use plenty of water. Stir, drain, and throw the water away.'),
     ('Boil in fresh water for 5 minutes.', 'Drain, and throw this water away too. Do not save it for soup: the salt is now in the water.'),
     ('Sauté.', 'In 1 tablespoon of oil, cook 4 cloves of garlic, 1 small onion and 1 small tomato until soft. Add the alamang and stir for 5 minutes.'),
     ('Finish.', 'Add 1 tablespoon of vinegar, 1 teaspoon of sugar, and chili. Add no patis and no salt.'),
     ('Portion.', f'This makes about 8 tablespoons. Serve 1 tablespoon. Refrigerate the rest for 3 to 4 days, or freeze it.{cite("fsis")}')])
 + '<h3 class="kkl-h3">How much does soaking help?</h3>'
 + f'<p>We found no study that measured soaked alamang. Studies of similar foods point the same way. A hot-water rinse took about one third of the salt out of small dried fish.{cite("asakusa")} In a laboratory study, soaking and heating meats in water removed about 40% to 95% of the sodium and about 16% to 61% of the phosphorus.{cite("jones")} So some salt and phosphorus will leave, but we cannot promise how much.</p>'
 + note('kid', 'Phosphorus: is this step for you?', f'Not everyone with CKD needs a phosphorus limit. KDIGO bases treatment on a blood phosphate that stays high or keeps rising, not on the stage of CKD alone.{cite("kdigombd")} Limits are common on dialysis and in advanced CKD. If your phosphate is normal, soak for the salt. If it is high, soak, boil, keep to 1 tablespoon, and count it with your protein food.')
 + note('stop', 'Not for anyone with a shrimp allergy', f'Boiling does not make it safe. The main shrimp allergen survives cooking.{cite("shanti")} Use separate pans and spoons if someone at home is allergic.')
 + note('warn', 'Cook it well', f'Dried does not mean clean. In the same study from Thailand, about 1 in 4 samples had E. coli.{cite("fitriana")} Never sprinkle it on food straight from the pack. Keep the pack sealed, dry and cold.')
 + tip_links([('chicken-kare-kare', 'Chicken kare-kare'), ('pinakbet-lower-potassium', 'Pinakbet')])
)
f9 = (
 f'<p class="kk-lead">Oyster sauce goes into pancit, chopsuey and stir-fried gulay in many Filipino kitchens. It is mostly a salty sauce: 1 tablespoon has about 492 mg of sodium.{cite("usda")} You can make your own with garlic and onion, or keep the bottle and measure it.</p>'
 + table(['For one dish, 4 servings', 'Whole dish', 'Each serving'], [
     ['Bottled oyster sauce, 1 tablespoon', '492 mg', 'about 125 mg'],
     ['Bottled oyster sauce, 1 teaspoon', 'about 165 mg', 'about 40 mg'],
     ['Our oyster-style sauce', 'about 150 mg', 'about 40 mg'],
     ['Our sauce with dried oysters', 'about 230 mg or less', 'about 60 mg or less']],
   f'Sodium only. Bottled sauce and toyo: USDA.{cite("usda")} Dried oysters: Philippine Food Composition Tables, DOST-FNRI, before soaking.{cite("fnrioyster")} Brands differ: check your bottle.', 'kkl-num kkl-stack')
 + steps('Step card: oyster-style sauce', [
     ('Sauté.', 'In 2 teaspoons of oil, cook 4 cloves of garlic and 1 small onion, both chopped fine, until soft and light golden.'),
     ('Add the liquid.', '¼ cup water, ½ teaspoon regular toyo, 1 teaspoon brown sugar and black pepper. For more umami, add ½ teaspoon of mushroom powder from Lesson 3.'),
     ('Thicken.', 'Mix 1 teaspoon of cornstarch with 1 tablespoon of water. Stir it in and simmer for about 1 minute, until glossy.'),
     ('Finish.', 'Turn off the heat and add a few drops of sesame oil. Toss it with vegetables, noodles, chicken or tofu for 4 people.')])
 + f'<p class="kk-small">Adapted from a mushroom-based sauce by Tonia Schemmel, Feasting at Home.{cite("feastoyster")} Changed for kidneys: much less toyo, and no added salt or miso. It will not taste exactly like the bottled sauce.</p>'
 + '<h3 class="kkl-h3">Fuller flavor: add dried oysters</h3>'
 + '<p>A few dried oysters give real oyster taste. Use about 10 g, or 2 to 3 small pieces, for the whole dish.</p>'
 + steps('Step card: soak, boil, mince', [
     ('Soak.', 'Cover the oysters with plenty of water for at least 15 minutes, until soft. Rinse out the sand. Throw the water away.'),
     ('Boil in fresh water for 5 minutes.', 'Drain, and throw this water away too. Do not use it in the sauce: the salt is now in the water.'),
     ('Mince and sauté.', 'Chop the oysters very fine. Cook them with the garlic and onion, then follow the sauce steps above.'),
     ('Taste before you add anything.', 'Keep to the ½ teaspoon of toyo. Add no patis and no salt.')])
 + facts([('About 20 mg', f'sodium in each serving from the oysters, before soaking.{cite("fnrioyster")}'),
          ('About 13 mg', f'phosphorus in each serving from the oysters, before soaking.{cite("fnrioyster")}'),
          ('About 20 mg', f'potassium in each serving from the oysters. This is our estimate from fresh oysters.{cite("usda")}')])
 + f'<p>We found no study that measured soaked dried oysters. In similar foods, soaking and boiling removed some of the salt and a smaller share of the phosphorus.{cite("asakusa", "jones")} So the true numbers are probably lower than the ones above.</p>'
 + note('kid', 'If your blood phosphate is high', 'The amount in one serving is small. Count it with your protein food for the day, or make the sauce without the oysters.')
 + note('stop', 'Not for anyone with a shellfish allergy', 'Leave out the dried oysters and the bottled oyster sauce. Toyo also contains soy and usually wheat.')
 + note('warn', 'Cook the oysters fully', f'Oysters can carry Vibrio, a germ that can cause severe illness, especially in people with liver disease. Boil them for at least 3 minutes; this recipe uses 5.{cite("cdcvibrio")} Take extra care after a transplant or if you take medicines that lower your immunity.')
 + note('warn', 'A flavoring, not an everyday food', f'Oysters can hold cadmium, a metal that can harm the kidneys when it builds up over years.{cite("atsdrcd")} Hong Kong food safety officers found it in dried oysters and advise against eating oysters in excess.{cite("cfsoyster")} Keep to 2 or 3 small pieces in a family dish, once in a while.')
 + '<h3 class="kkl-h3">If you keep the bottle</h3>'
 + bullets('ok', 'Use the real one well', [
     'Measure 1 teaspoon for the whole dish, not 1 tablespoon.',
     'Add it at the end, so you taste it on the surface.',
     'Use no other salty seasoning in that dish: no toyo, patis or cube.',
     'Read the label. Do not use a reduced-sodium sauce that lists potassium chloride unless your doctor says it is safe for you.'])
 + note('ok', 'If you have diabetes', 'You can leave out the sugar. The browned onion gives some sweetness.')
)
f10 = (
 '<p class="kk-lead">Most sinigang mix is salt, MSG and citric acid with some tamarind. Your own sampalok powder is only the fruit, so it gives the sour taste with almost no sodium.</p>'
 + table(['Sour base for a pot of 4', 'Whole pot', 'Each serving'], [
     ['Packaged sinigang mix, 25 g (half a 50 g pack)', 'about 1,950 mg', 'about 490 mg'],
     ['Our sampalok powder, 1 tablespoon (about 8 g)', 'about 3 mg', 'under 1 mg']],
   f'Sodium only. The mix is one brand, worked out from 20 g of salt in 100 g on its label.{cite("sinigangmix")} Brands differ: check your pack. Our powder is worked out from ripe tamarind.{cite("usda")}', 'kkl-num kkl-stack')
 + steps('Step card: sampalok powder', [
     ('Choose green, full-size sampalok.', 'Wash and dry the pods. Peel off the skin. Slice the flesh very thin and take out the seeds and strings.'),
     ('Dry low and slow.', f'Spread one layer on a lined tray. Use the oven, dehydrator or air fryer at 60 to 70°C (140 to 160°F), or the lowest setting. In a study that compared 50 to 80°C, 70°C worked best for raw tamarind.{cite("karuna")} It takes several hours, so check often.'),
     ('Test it.', 'Cool a piece first. It is ready when it snaps. If it bends, dry it longer.'),
     ('Grind and sift.', 'Use a clean, dry spice grinder. Sift out the fibers.'),
     ('Store dry.', f'Keep it in a sealed jar in the refrigerator, with the date. Make small batches and use them within about 3 months.{cite("clemsondry")}')])
 + f'<p class="kk-small">Based on a home method by Chims Clements, SixHerbs, and the drying study above.{cite("clements")} We add no salt.</p>'
 + steps('Step card: use it in sinigang', [
     ('Start with 1 tablespoon for 4 servings.', 'Mix it with a little warm broth first, so it does not form lumps.'),
     ('Simmer for 5 minutes, then taste.', 'Add 1 teaspoon at a time until it is sour enough for you.'),
     ('Salt last, and measure it.', 'Sour food needs less salt. Taste before you add any patis.')])
 + facts([('About 25 mg', f'potassium in 1 teaspoon of powder. This is our estimate from ripe tamarind; green fruit may differ.{cite("usda")}'),
          ('Under 20 mg', 'potassium in each serving from 1 tablespoon in a pot of 4. The vegetables and broth hold much more.')])
 + '<h3 class="kkl-h3">Only ripe sampalok? Make cubes, not powder</h3>'
 + '<p>Ripe pulp is sweet and sticky, so it is hard to dry and grind at home. Soak ¼ cup of pulp in ½ cup of hot water for 15 minutes. Mash it, strain it, and freeze it in an ice cube tray by the tablespoon. Buy plain pulp with no added salt or sugar.</p>'
 + note('kid', 'On a fluid limit?', 'The powder adds no fluid, but sinigang broth counts. Serve the fish and vegetables with only a little broth.')
 + note('warn', 'If you have a potassium limit', 'Potassium moves from the vegetables into the broth. Boil high-potassium vegetables in separate water first, throw that water away, and do not drink all the broth.')
 + note('stop', 'Throw it away if you see mold', 'Clumps mean that moisture got in. If it clumps with spots, or smells musty, discard the whole jar. Do not scoop out the bad part.')
 + tip_links([('sinigang-na-isda-sampalok', 'Sinigang na isda sa sampalok'), ('sinigang-na-hipon-sampalok', 'Sinigang na hipon')])
)
main = (nav([('bottles', 'Toyo, patis, MSG'), ('stretch', 'Stretched dips'), ('umami', 'Umami'), ('ginisa', 'Ginisa mix'), ('chicken', 'Chicken flavor'), ('tomato', 'Tomato sauce'), ('ketchup', 'Ketchup'), ('alamang', 'Bagoong swap'), ('oyster', 'Oyster sauce'), ('tamarind', 'Sampalok powder')]) +
        '<main class="container kk kkl" data-kkl-track="flavor">'
        + note('kid', 'About these recipes', 'The numbers for our own mixes are worked out from the ingredients. Your yield may differ, and that changes the amount in each spoon. Measure what you make the first time.')
        + lesson('bottles', 1, 'Choose your toyo, patis and MSG', f1, 'flavor')
        + lesson('stretch', 2, 'Make toyo and patis go further', f2, 'flavor')
        + lesson('umami', 3, 'Umami: mushroom powder and MSG', f3, 'flavor')
        + lesson('ginisa', 4, 'Your own ginisa mix', f4, 'flavor')
        + lesson('chicken', 5, 'Chicken flavor without the cube', f5, 'flavor')
        + lesson('tomato', 6, 'Tomato sauce and paste', f6, 'flavor')
        + lesson('ketchup', 7, 'Homemade ketchup, tomato and banana', f7, 'flavor')
        + lesson('alamang', 8, 'Dried alamang instead of bagoong', f8, 'flavor')
        + lesson('oyster', 9, 'Oyster sauce, with less salt', f9, 'flavor')
        + lesson('tamarind', 10, 'Your own sampalok powder for sinigang', f10, 'flavor')
        + '<p class="kkl-next"><a class="kk-btn" href="/kidney-kitchen/learn-skills">Next: Track 6, Sauces, baking and fixes</a> <a class="kk-btn alt" href="/kidney-kitchen/learn">Back to all tracks</a></p></main>')
page('learn-flavor', 'Flavor Without the Salt: Ginisa Mix, Ketchup, Bagoong Swap | Kidney Kitchen',
     'Homemade low-salt seasonings for chronic kidney disease: better toyo and patis choices, mushroom powder, ginisa mix, chicken cubes, tomato sauce, ketchup, tamarind powder, and swaps for oyster sauce and bagoong.',
     'Kidney Kitchen: flavor without the salt', track_hero(t, 'Make your own seasonings and sauces with little or no added salt. Ten lessons, with the sodium and potassium in each spoon.'),
     main, PAGE_REFS)

# ═══════════════════════ Track 7: meal prep and baon (William, Dec 22 2026) ═══════════════════════
# Storage times come from USDA FSIS and FoodSafety.gov. For cooked rice the page uses the stricter Food Standards Scotland rule (1 day).
S['baglunch'] = ('U.S. Department of Agriculture, Food Safety and Inspection Service. (n.d.). <em>Keeping “bag” lunches safe</em>.', 'https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/keeping-bag-lunches-safe')
S['coldchart'] = ('FoodSafety.gov. (n.d.). <em>Cold food storage chart</em>. U.S. Department of Health and Human Services.', 'https://www.foodsafety.gov/food-safety-charts/cold-food-storage-charts')
S['fssrice'] = ('Food Standards Scotland. (n.d.). <em>Rice</em>.', 'https://www.foodstandards.gov.scot/consumers/food-safety/at-home/rice')
S['warice'] = ('Government of Western Australia, Department of Health. (n.d.). <em>Safe cooling of cooked rice</em>. HealthyWA.', 'https://www.health.wa.gov.au/sitecore/content/Healthy-WA/Articles/S_T/Safe-cooling-of-cooked-rice')
S['unlrice'] = ('University of Nebraska–Lincoln, UNL Food. (n.d.). <em>Freezing rice and pasta</em>.', 'https://food.unl.edu/article/freezing-rice-and-pasta/')
S['osufreeze'] = ('Oregon State University Extension Service. (n.d.). <em>Foods that do not freeze well</em> (SP 50-766).', 'https://extension.oregonstate.edu/catalog/sp-50-766-foods-do-not-freeze-well')
S['cfspack'] = ('Centre for Food Safety, Government of the Hong Kong Special Administrative Region. (n.d.). <em>Packed meals</em>.', 'https://www.cfs.gov.hk/english/consumer_zone/packed_meals.html')
S['kistler'] = ('Kistler, B. M., Benner, D., Burrowes, J. D., Campbell, K. L., Fouque, D., Garibotto, G., Kopple, J. D., Kovesdy, C. P., Rhee, C. M., Steiber, A., Stenvinkel, P., Ter Wee, P., Teta, D., Wang, A. Y. M., &amp; Kalantar-Zadeh, K. (2018). Eating during hemodialysis treatment: A consensus statement from the International Society of Renal Nutrition and Metabolism. <em>Journal of Renal Nutrition</em>, <em>28</em>(1), 4–12.', 'https://doi.org/10.1053/j.jrn.2017.10.003')
S['agarwal'] = ('Agarwal, R., &amp; Georgianos, P. (2018). Feeding during dialysis—risks and uncertainties. <em>Nephrology Dialysis Transplantation</em>, <em>33</em>(6), 917–922.', 'https://doi.org/10.1093/ndt/gfx195')
PAGE_REFS = ['fsis', 'coldchart', 'osufreeze', 'atrisk', 'fssrice', 'warice', 'unlrice', 'fsismw', 'baglunch', 'cfspack', 'kistler', 'agarwal', 'niddkhd']
t = track('learn-mealprep')
p1 = ('<p class="kk-lead">Most Kidney Kitchen recipes make 4 plates. Eat one now and store three. That means less cooking, and fewer fast food or carinderia meals, where you cannot measure the salt.</p>'
 + table(['Food', 'Refrigerator', 'Freezer', 'Tip'], [
     ['Adobo, afritada, kaldereta, giniling', '3 to 4 days', '2 to 6 months', 'Freeze with a little sauce, so the meat stays moist'],
     ['Soups and stews', '3 to 4 days', '2 to 3 months', 'Pack the solids, with only a little broth if you limit fluid'],
     ['Cooked rice', '1 day', 'about 2 months', 'Freeze it flat, one plate per pack'],
     ['Boiled eggs', '1 week', 'Do not freeze', 'The whites turn rubbery']],
     f'Set the refrigerator at 4 °C or colder and the freezer at -18 °C.{cite("coldchart", "fsis")} Rice and egg notes: {cite("fssrice", "unlrice", "osufreeze")} Freezer times are for quality.', 'kkl-stack')
 + steps('Step card: pick a dish that keeps', [
     ('Choose saucy ulam.', 'Adobo, afritada, kaldereta and giniling reheat well. Crisp food turns soft in storage.'),
     ('Season lightly.', f'Garlic and pepper can taste stronger after freezing.{cite("osufreeze")} Add calamansi or fresh herbs when you reheat, not more salt.'),
     ('Skip boiled potato.', f'It turns watery and crumbly in the freezer.{cite("osufreeze")} Add it fresh on the day.'),
     ('Plan the four plates.', 'One today, one or two in the refrigerator, and the rest in the freezer tonight.')])
 + tip_links([('chicken-adobo-classic-low-sodium', 'Classic chicken adobo'), ('chicken-afritada-light', 'Chicken afritada'), ('chicken-giniling-sayote', 'Chicken giniling with sayote')]))
p2 = (f'<p class="kk-lead">Kidney disease, diabetes and transplant medicines all make it harder to fight germs from food.{cite("atrisk")} The safest leftovers are the ones you put away early.</p>'
 + steps('Step card: before you sit down to eat', [
     ('Set aside three plates first.', 'Divide the dish while you serve. You also keep your own portion to one plate.'),
     ('Use shallow containers.', f'Food in a deep pot stays warm for hours. In shallow containers it cools fast.{cite("fsis")}'),
     ('Refrigerate within 2 hours.', f'Make it 1 hour if the room is hotter than 32 °C. Hot food can go straight into the refrigerator.{cite("fsis", "baglunch")} For the right shelf, see <a href="/kidney-kitchen/learn-prep#ref">Where each food goes in the ref</a>.'),
     ('Cover and label.', 'Write the dish, the date and whose plate it is.'),
     ('Freeze what you will not eat in 3 to 4 days.', 'Freeze it today, not on the last day.')])
 + note('stop', 'Do not leave the pot on the stove overnight', f'Reboiling it in the morning is not enough. Some germs leave toxins that heat does not destroy.{cite("warice")} When in doubt, throw it out.')
 + note('kid', 'Potassium and protein', 'Store boiled vegetables drained, not in their water. Portion the meat or fish now, by your own plan, so each box already has the right amount of protein.'))
p3 = (f'<p class="kk-lead">Rice often carries <em>Bacillus cereus</em>, a germ whose spores survive cooking. In rice that cools slowly, they can grow and make a toxin that causes vomiting.{cite("warice")}</p>'
 + facts([('1 hour', f'Aim to cool the rice and refrigerate it within this time.{cite("fssrice")}'), ('1 day', f'Eat refrigerated rice within 24 hours.{cite("fssrice")}'), ('Once', f'Reheat rice only one time.{cite("fssrice")}')])
 + steps('Step card: rice for the week', [
     ('Spread it out.', f'Move the rice from the cooker to a clean tray or shallow containers. Let it cool for about 20 minutes.{cite("unlrice")}'),
     ('Keep one day in the refrigerator.', 'Only what you will eat tomorrow.'),
     ('Freeze the rest flat.', f'One plate per bag. Press out the air, label it, and use it within about 2 months.{cite("unlrice")}'),
     ('Reheat from frozen.', f'Break it up, add a spoonful of water, cover, and heat until steaming hot.{cite("unlrice")}')])
 + note('stop', 'Reheating does not fix rice that was left out', f'Heat does not destroy the toxin.{cite("warice")} Throw away rice that sat out overnight, even if it smells fine.')
 + note('kid', 'Why some pages say 3 to 4 days', f'U.S. advice for leftovers in general is 3 to 4 days.{cite("fsis")} For rice we use the stricter 1-day rule from Food Standards Scotland.'))
p4 = ('<p class="kk-lead">Take out only the plate you will eat. The rest stays cold.</p>'
 + table(['How to thaw', 'What to do', 'Then'], [
     ['In the refrigerator', 'Move the box from the freezer the night before', 'Eat within 3 to 4 days'],
     ['In cold water', 'Keep it in a leakproof bag', 'Heat it right away'],
     ['In the microwave', 'Use the defrost setting', 'Heat it right away'],
     ['No thawing', 'Heat it straight from frozen, in a pot or the microwave', 'It takes longer']], f'From USDA.{cite("fsis")} Never thaw on the counter.', 'kkl-stack')
 + steps('Step card: reheat to 74 °C (165 °F)', [
     ('On the stove.', 'Use a covered pot with a splash of water on medium heat. Stir often.'),
     ('Bring sauce and soup to a full boil.', f'Not just warm.{cite("fsis")}'),
     ('In the microwave.', 'Cover, stir halfway, and let it stand 3 minutes. See <a href="/kidney-kitchen/learn-techniques#microwave">Microwave cooking and reheating</a>.'),
     ('Check the center.', f'74 °C (165 °F) in several spots, or steaming hot all the way through.{cite("fsismw")}')])
 + note('chef', 'Tastes flat after storage?', 'Add calamansi, vinegar, toasted garlic or green onion. The salt is still in the dish, so do not add more patis or toyo.'))
p5 = (f'<p class="kk-lead">Germs grow fastest between 4 °C and 60 °C. So pack food very cold or very hot, never just warm.{cite("baglunch")}</p>'
 + table(['What you have', 'How to pack', 'When you arrive'], [
     ['A refrigerator there', 'Cold box in an insulated bag with ice packs', 'Put it in the refrigerator, then reheat to 74 °C'],
     ['An insulated bag', 'Cold food with 2 frozen packs, one on top and one below. A frozen water bottle can be one of them', 'Keep it closed until you eat'],
     ['A thermos for food', 'Fill it with boiling water for a few minutes, pour it out, then add steaming hot food', 'Keep it closed until you eat'],
     ['None of these', 'Pack food that does not need cold: whole fruit that fits your plan, bread, plain crackers, or an unopened can of low-sodium tuna', 'Open the can only when you eat']],
     f'{cite("baglunch", "cfspack")} The frozen bottle counts toward your fluid limit if you drink it.', 'kkl-stack')
 + facts([('2 hours', f'The longest cooked food may sit out without cold or heat.{cite("baglunch")}'), ('1 hour', f'The limit when it is hotter than 32 °C, as in a parked car, a jeepney or a hot afternoon.{cite("baglunch")}')])
 + note('warn', 'Pack last, eat all of it', f'Pack just before you leave. Throw away cooked food you did not finish, and do not bring it home for later.{cite("baglunch")}')
 + note('ok', 'Better than fast food', 'You choose the salt when you cook. If you have to buy food, our <a href="/handouts/meal-prep-fastfood-ckd">meal prep and fast food handout</a> shows what to order.'))
p6 = (f'<p class="kk-lead">Centers have different rules. Some allow food during treatment and some do not, so ask first. The experts also differ.</p>'
 + '<div class="kkl-card"><h3>What the experts say</h3><div class="kkl-swap">'
 f'<div><b>In favor</b><span>An international kidney nutrition society says meals or supplements during hemodialysis can improve nutrition, and should be considered for patients who have no reason to avoid them.{cite("kistler")}</span></div>'
 f'<div><b>With caution</b><span>Other kidney doctors warn that eating during treatment can lower blood pressure and may make dialysis less effective. Eating 2 to 3 hours before did not affect how well it worked.{cite("agarwal")}</span></div></div></div>'
 + steps('Step card: dialysis-day baon', [
     ('Ask your center.', 'May I eat during treatment? Is there a refrigerator or a microwave I can use?'),
     ('Choose the time.', 'If eating during treatment is not for you, eat 2 to 3 hours before, or pack the meal for after.'),
     ('Pack a dry ulam.', f'Choose adobo or giniling, not soup. Broth, ice and drinks count toward your fluid limit.{cite("niddkhd")}'),
     ('Keep it small.', 'A big meal is more likely to lower your blood pressure. Sit up to eat.'),
     ('Bring your medicines.', 'Pack your phosphate binder if you take it with meals. If you have diabetes, ask your team how to match food and medicine on dialysis days, and what to bring for low blood sugar.')])
 + note('stop', 'Do not eat, and call the nurse', 'if you feel dizzy, sweaty, weak or nauseated, if your blood pressure is low, or if you cough or choke when you swallow.')
 + '<div class="kkl-card"><h3>Three boxes to try</h3><div class="kkl-swap">'
 '<div><b>Adobo box</b><span>Chicken adobo, rice, and boiled and drained pechay.</span></div>'
 '<div><b>Giniling box</b><span>Chicken giniling with sayote, and rice.</span></div>'
 '<div><b>Dilaw box</b><span>Adobong manok sa dilaw, rice, and steamed cabbage.</span></div></div>'
 '<p class="kk-small">Each recipe has a Nutrition Facts label. Set your plate in your <a href="/kidney-kitchen/#profile">Kidney Kitchen profile</a> first.</p></div>'
 + tip_links([('chicken-adobo-classic-low-sodium', 'Classic chicken adobo'), ('chicken-giniling-sayote', 'Chicken giniling with sayote'), ('adobong-manok-sa-dilaw', 'Adobong manok sa dilaw')]))
p7 = ('<p class="kk-lead">An example for one person: cook two dishes on Sunday, 4 plates each. You get a main meal every day and one spare plate.</p>'
 + table(['Day', 'Plate', 'Where it comes from'], [
     ['Sunday', 'Adobo', 'Fresh. Freeze 2 plates, refrigerate 1'],
     ['Monday', 'Giniling', 'Refrigerator'],
     ['Tuesday', 'Adobo', 'Refrigerator'],
     ['Wednesday', 'Giniling', 'Refrigerator, its last day'],
     ['Thursday', 'Adobo', 'Freezer. Thaw in the refrigerator on Wednesday night'],
     ['Friday', 'Giniling', 'Freezer. Thaw on Thursday night'],
     ['Saturday', 'Adobo', 'Freezer. Thaw on Friday night'],
     ['Spare', 'Giniling', 'Freezer, for a tired day or after dialysis']], 'Refrigerate 2 plates of giniling and freeze 2. Rice: Monday’s plate in the refrigerator, the rest frozen.', 'kkl-stack')
 + steps('Step card: Sunday, in order', [
     ('Start the rice and the adobo.', 'They cook while you cut the vegetables.'),
     ('Boil and drain vegetables.', 'Do this if you have a potassium limit. Keep them drained in the refrigerator for 3 to 4 days.'),
     ('Cook the giniling.', 'It is quick, so it goes last.'),
     ('Cool, divide, label.', 'Everything goes into the refrigerator or freezer within 2 hours, and rice within 1 hour.'),
     ('Freeze your ice packs.', 'They need the whole night.')])
 + checklist('What to buy once', ['Shallow containers with lids, one plate each', 'Freezer bags and a marker', 'An insulated bag and 2 ice packs, or a wide-mouth food thermos', 'A food thermometer'])
 + '<p class="kkl-try"><b>Plan it:</b> <a href="/kidney-kitchen/#week">Plan my week</a> · <a href="/kidney-kitchen/grocery-list">Grocery list</a> · <a href="/handouts/meal-prep-fastfood-ckd">Meal prep handout</a></p>')
main = (nav([('plan', 'Cook once'), ('store', 'Store it'), ('rice', 'Rice'), ('reheat', 'Thaw and reheat'), ('baon', 'Pack baon'), ('dialysis', 'Dialysis day'), ('weekend', 'Weekend plan')]) +
        '<main class="container kk kkl" data-kkl-track="mealprep">'
        + lesson('plan', 1, 'Cook once, eat four times', p1, 'mealprep') + lesson('store', 2, 'Store the other three plates', p2, 'mealprep')
        + lesson('rice', 3, 'Rice needs its own rule', p3, 'mealprep') + lesson('reheat', 4, 'Thaw and reheat', p4, 'mealprep')
        + lesson('baon', 5, 'Baon without a refrigerator', p5, 'mealprep') + lesson('dialysis', 6, 'Baon for dialysis day', p6, 'mealprep')
        + lesson('weekend', 7, 'A weekend cooking plan', p7, 'mealprep')
        + '<p class="kkl-next"><a class="kk-btn" href="/kidney-kitchen/learn-preserve">Next: Track 8, Preserve food safely</a> <a class="kk-btn alt" href="/kidney-kitchen/learn">Back to all tracks</a></p></main>')
page('learn-mealprep', 'Meal Prep and Baon for CKD and Dialysis: Store, Reheat, Pack | Kidney Kitchen',
     'Meal prep for chronic kidney disease and dialysis: how to store extra portions, cool rice safely, thaw and reheat, pack baon without a refrigerator, and plan food for dialysis day.',
     'Kidney Kitchen: meal prep and baon', track_hero(t, 'Cook on the weekend, store the extra plates safely, and bring your own food to dialysis or work. Seven short lessons.'),
     main, PAGE_REFS)

# ═══════════════════════ Track 8: preserve food safely (William, Dec 22 2026) ═══════════════════════
# Canning is taught as a safety lesson, not a how-to: no home-canning recipe for meat, fish, vegetables or cooked ulam.
S['blanch'] = ('National Center for Home Food Preservation, University of Georgia. (n.d.). <em>Blanching vegetables</em>.', 'https://nchfp.uga.edu/how/freeze/freeze-generalinformation/blanching-vegetables/')
S['osupickle'] = ('Oregon State University Extension Service. (n.d.). <em>Low salt pickles</em> (SP 50-533).', 'https://extension.oregonstate.edu/food/preservation/low-salt-pickles-sp-50-533')
S['ncpickle'] = ('North Carolina State Extension. (2020). <em>How to make quick refrigerator pickles</em>.', 'https://foodsafety.ces.ncsu.edu/2020/04/how-to-make-quick-refrigerator-pickles/')
S['askpickle'] = ('Ask Extension. (n.d.). <em>Refrigerator pickles</em> (Question 287737). Extension Foundation.', 'https://ask.extension.org/kb/faq.php?id=287737')
S['cdcbot'] = ('Centers for Disease Control and Prevention. (n.d.). <em>Signs and symptoms of botulism</em>.', 'https://www.cdc.gov/botulism/signs-symptoms/index.html')
S['phvinegar'] = ('Department of Health, Food and Drug Administration Philippines. (2024). <em>Draft administrative order on vinegar standards</em>.', 'https://www.fda.gov.ph/wp-content/uploads/2024/04/Draft-AO-on-Vinegar-Standards.pdf')
PAGE_REFS = ['kdigo', 'coldchart', 'blanch', 'osufreeze', 'picq', 'umndry', 'clemsondry', 'osupickle', 'ncpickle', 'askpickle', 'phvinegar', 'cdccan', 'motomato', 'cdcbot']
t = track('learn-preserve')
q1 = (f'<p class="kk-lead">Many old ways of keeping food use a lot of salt: tuyo, daing, bagoong, buro. KDIGO 2024 advises less than 2 g (2,000 mg) of sodium a day for people with chronic kidney disease (CKD).{cite("kdigo")} These methods need little or no salt.</p>'
 + table(['Food', 'Best way to keep it', 'Lesson'], [
     ['Cooked ulam, broth, tomato sauce', 'Freeze', '<a href="#freeze">2</a>'],
     ['Raw chicken, meat and fish', 'Freeze', '<a href="#freeze">2</a>'],
     ['Sitaw, okra, talong, pechay, carrots', 'Blanch, then freeze', '<a href="#freeze">2</a>'],
     ['Mushrooms, garlic, onion, herbs', 'Dry it', '<a href="#dry">3</a>'],
     ['Papaya, carrot, cucumber, onion', 'Quick pickle, in the refrigerator', '<a href="#pickle">4</a>'],
     ['Meat, fish, vegetables or ulam in jars', 'Do not can at home', '<a href="#canning">5</a>']], '', 'kkl-stack')
 + note('kid', 'Freezing is the best all-around choice', 'It needs no salt, it works for almost everything, and it is hard to get wrong.')
 + note('warn', 'Fermented food needs its salt', f'Burong mustasa, buro, kimchi and bagoong rely on salt to keep dangerous germs out. A low-salt version made at home is not safe.{cite("osupickle")} Have a very small amount, or skip it.'))
q2 = (f'<p class="kk-lead">Food kept at -18 °C or colder stays safe. The times below are for the best taste.{cite("coldchart")}</p>'
 + steps('Step card: blanch and freeze vegetables', [
     ('Boil plenty of water.', 'About 4 liters for every 450 g of vegetables.'),
     ('Blanch by the table.', 'Start timing when the water boils again.'),
     ('Cool at once.', 'Put the vegetables in ice water for the same number of minutes. Drain well.'),
     ('Pack flat.', 'Use one-meal bags. Press out the air, write the date, and freeze.')])
 + table(['Vegetable', 'Blanch for'], [
     ['Pechay, kangkong, spinach', '2 minutes'], ['Green beans (use the same for sitaw)', '3 minutes'], ['Carrots, sliced', '2 minutes'],
     ['Okra, small', '3 minutes'], ['Okra, large', '4 minutes'], ['Eggplant (talong)', '4 minutes'], ['Cabbage, shredded', '1½ minutes']],
     f'National Center for Home Food Preservation.{cite("blanch")} It has no time for sitaw itself.', 'kkl-num')
 + table(['Food', 'Freezer time'], [
     ['Raw chicken pieces', '9 months'], ['Raw ground meat or chicken', '3 to 4 months'], ['Oily fish: tuna, mackerel, salmon', '2 to 3 months'], ['Cooked chicken or meat', '2 to 6 months']],
     f'FoodSafety.gov.{cite("coldchart")} Freeze raw meat in flat, one-meal packs.', 'kkl-num')
 + note('kid', 'Blanching is not enough for a potassium limit', f'It is too short to count on. When you cook, boil the vegetables in plenty of fresh water and drain them. In one study, boiling potato in plenty of water removed 73% of its potassium.{cite("picq")}')
 + note('warn', 'These do not freeze well', f'Boiled potato, cooked egg white, mayonnaise, raw cabbage and cucumber, and fried food.{cite("osufreeze")} They are safe, but they turn watery, rubbery or soggy.')
 + '<p class="kk-small">Power cut? See <a href="/kidney-kitchen/learn-caregivers#typhoon">Typhoon and brownout kitchen</a>. For cooked dishes and rice, see <a href="/kidney-kitchen/learn-mealprep">Meal prep and baon</a>.</p>')
q3 = ('<p class="kk-lead">Drying keeps flavor without salt. It works best for the things that season your food: mushrooms, garlic, onion, ginger and herbs.</p>'
 + steps('Step card: dry vegetables and herbs', [
     ('Wash, dry and slice thin.', 'Even slices dry at the same speed.'),
     ('Use low heat.', f'About 60 °C (140 °F) in the oven, in one layer. Hang herbs in small bunches indoors instead, in a place with good air flow.{cite("umndry")}'),
     ('Dry until brittle.', f'It should snap or crumble, not bend.{cite("umndry")}'),
     ('Cool, then seal.', 'Use a clean, dry jar in a cool, dark place. If you see water drops inside, dry the food again.'),
     ('Use within about 3 months.', f'Dried vegetables lose quality faster in a warm kitchen.{cite("clemsondry")}')])
 + note('warn', 'Do not dry meat or fish under the sun at home', 'Without a lot of salt, it can spoil before it dries. Freeze it instead.')
 + note('kid', 'Potassium gets concentrated', 'A spoonful of powder holds the potassium of much more fresh vegetable. Measure it by the teaspoon.')
 + '<p class="kkl-try"><b>Use it in:</b> <a href="/kidney-kitchen/learn-flavor#umami">Mushroom powder</a> · <a href="/kidney-kitchen/learn-flavor#ginisa">Your own ginisa mix</a></p>')
q4 = (f'<p class="kk-lead">In a quick pickle, the vinegar keeps the food safe, not the salt. So you can leave the salt out.{cite("osupickle")}</p>'
 + steps('Step card: quick atchara, no salt', [
     ('Fill a clean jar.', '2 cups of shredded green papaya and carrot, a few slices of ginger, garlic, bell pepper and red onion.'),
     ('Heat the liquid.', f'1 cup of vinegar, 1 cup of water and 3 tablespoons of sugar. Keep at least as much vinegar as water.{cite("osupickle", "ncpickle")}'),
     ('Pour and cover.', 'The vegetables must stay under the liquid. Let it cool, then refrigerate.'),
     ('Wait 1 to 2 days.', f'The flavor needs time.{cite("ncpickle")}'),
     ('Finish it within 2 weeks.', f'Always keep it in the refrigerator.{cite("ncpickle")}')])
 + note('stop', 'Never keep this jar on the shelf', f'It has not been canned. Even in the refrigerator, a germ called <em>Listeria</em> can grow, so do not keep it past 2 weeks.{cite("askpickle")}')
 + note('warn', 'Check the vinegar label', f'Tested pickle recipes use vinegar with 5% acidity.{cite("osupickle")} A draft Philippine standard allows 4%, or 3% for natural vinegar such as sukang nipa.{cite("phvinegar")} Look for 5% on the bottle.')
 + note('kid', 'For your kidneys', 'Drain it and have 2 to 3 tablespoons beside your ulam. If you have diabetes, you can use less sugar. The sugar is there for taste, not safety.')
 + tip_links([('quick-atchara-steamed-fish', 'Quick atchara with steamed fish'), ('smashed-cucumber-salad', 'Smashed cucumber salad')]))
q5 = (f'<p class="kk-lead">Sealed jars of low-acid food can grow the germ that causes botulism. Its toxin attacks the nerves and can stop your breathing.{cite("cdccan")} So we do not teach home canning of meat, fish, vegetables or ulam.</p>'
 + table(['Food in a jar', 'At home'], [
     ['Meat, chicken, fish, ulam', 'Freeze it instead'], ['Vegetables, corn, beans, mushrooms', 'Freeze or dry them instead'],
     ['Tomato sauce', 'Freeze it. Canning needs added acid and a tested recipe'], ['Canned food from the store', 'Fine to use. Choose low-sodium, then drain and rinse']],
     f'{cite("cdccan", "motomato")} More on store-bought cans: <a href="/kidney-kitchen/learn-basics#canned">Canned, frozen and dried food</a>.', 'kkl-stack')
 + note('stop', 'A pressure cooker is not a pressure canner', f'Low-acid food needs a true pressure canner, a correct gauge and a tested recipe. Boiling the jars in a pot does not protect you. Do not use an electric multi-cooker either, even if it has a canning button.{cite("cdccan")}')
 + bullets('warn', 'Throw the jar or can away, and do not taste it, if', [
     'it leaks, bulges or is swollen', 'it is cracked or damaged', 'it spurts liquid or foam when you open it', 'the food is moldy, discolored or smells bad', 'you do not know how it was canned'])
 + f'<p class="kk-small">Warning signs from CDC.{cite("cdccan")}</p>'
 + note('stop', 'Go to the emergency room', f'if someone has trouble breathing or swallowing, blurred or double vision, drooping eyelids, slurred speech or weak muscles.{cite("cdcbot")} Tell the doctor about any home-canned or jarred food, and bring the container if you can.')
 + note('ok', 'Buying bottled food online?', 'Choose products with an FDA Philippines registration number on the label. Check the sodium too: bottled tuyo and bagoong are very salty.'))
main = (nav([('choose', 'Which method'), ('freeze', 'Freeze'), ('dry', 'Dry it'), ('pickle', 'Quick atchara'), ('canning', 'Canning safety')]) +
        '<main class="container kk kkl" data-kkl-track="preserve">'
        + lesson('choose', 1, 'Which method for which food', q1, 'preserve') + lesson('freeze', 2, 'Freeze it', q2, 'preserve')
        + lesson('dry', 3, 'Dry it', q3, 'preserve') + lesson('pickle', 4, 'Quick atchara without salt', q4, 'preserve')
        + lesson('canning', 5, 'Home canning: what is safe', q5, 'preserve')
        + '<p class="kkl-next"><a class="kk-btn" href="/kidney-kitchen/learn-caregivers">Next: Track 9, For caregivers and cooks</a> <a class="kk-btn alt" href="/kidney-kitchen/learn">Back to all tracks</a></p></main>')
page('learn-preserve', 'Preserve Food Safely with CKD: Freeze, Dry, Atchara, Canning | Kidney Kitchen',
     'How to keep food with little or no salt for chronic kidney disease: freezing and blanching times, drying, quick atchara without salt, and why home canning of meat, fish and vegetables is risky.',
     'Kidney Kitchen: preserve food safely', track_hero(t, 'Keep food longer with little or no salt. Five short lessons on freezing, drying, quick pickles and canning safety.'),
     main, PAGE_REFS)

# ═══════════════════════ Tracks 3 and 6: food prep; sauces, baking and fixes (William, Dec 23 2026) ═══════════════════════
# Per-spoon values: USDA SR Legacy per 100 g x the household weight named in the caption.
S['ukyknife'] = ('University of Kentucky, Human Resources. (n.d.). <em>Knife skills</em>.', 'https://hr.uky.edu/work-life-and-well-being/nutrition/food-preparation/knife-skills')
S['ahaknife'] = ('American Heart Association. (n.d.). <em>Knife skills 101</em>.', 'https://heart.org/en/healthy-living/healthy-eating/cooking-skills/cutting/knife-skills-101')
S['vtknife'] = ('Ahmed, S. (2022). <em>The basics of knife skills</em> (FST-268). Virginia Cooperative Extension.', 'https://pubs.ext.vt.edu/FST/FST-268/FST-268.html')
S['gavin'] = ('Gavin, J. (2026). <em>What is a thickening agent and how to use it</em>. Jessica Gavin.', 'https://www.jessicagavin.com/thickening-agent/')
S['isbe'] = ('Illinois State Board of Education. (n.d.). <em>The science of thickening agents</em>.', 'https://www.isbe.net/CTEDocuments/FCS-700032.pdf')
S['umnbeef'] = ('University of Minnesota Extension. (n.d.). <em>Thinner cuts of beef</em>.', 'https://extension.umn.edu/beef-post-harvest/thinner-cuts-beef')
S['ttsoda'] = ('Spina, M. (2016, July 27). <em>How to use baking soda to tenderize meat</em>. Tasting Table.', 'https://www.tastingtable.com/cook/national/baking-soda-meat-tenderizer-cooks-illustrated')
S['leebicarb'] = ('Lee, N., Sharma, V., Brown, N., &amp; Mohan, A. (2015). Functional properties of bicarbonates and lactic acid on chicken breast retail display properties and cooked meat quality. <em>Poultry Science</em>, <em>94</em>(2), 302–310.', 'https://doi.org/10.3382/ps/peu063')
S['fsisadd'] = ('U.S. Department of Agriculture, Food Safety and Inspection Service. (n.d.). <em>Additives in meat and poultry products</em>.', 'https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/additives-meat-and-poultry')
S['ugagel'] = ('University of Georgia Extension. (n.d.). <em>Tropical fruit gelatin lab</em>. The Science Behind Our Food.', 'https://extension.uga.edu/content/dam/extension/programs-and-services/science-behind-our-food/documents/tropicalfruitgelatinlab.pdf')
S['ahaoil'] = ('American Heart Association. (n.d.). <em>Healthy cooking oils</em>.', 'https://www.heart.org/healthy-living/healthy-eating/eat-smart/fats/healthy-cooking-oils')
S['neelcoco'] = ('Neelakantan, N., Seah, J. Y. H., &amp; van Dam, R. M. (2020). The effect of coconut oil consumption on cardiovascular risk factors: A systematic review and meta-analysis of clinical trials. <em>Circulation</em>, <em>141</em>(10), 803–814.', 'https://doi.org/10.1161/CIRCULATIONAHA.119.043052')
S['ngoil'] = ('Ng, C.-Y., Leong, X.-F., Masbah, N., Adam, S. K., Kamisah, Y., &amp; Jaarin, K. (2014). Heated vegetable oils and cardiovascular disease risk factors. <em>Vascular Pharmacology</em>, <em>61</em>(1), 1–9.', 'https://doi.org/10.1016/j.vph.2014.02.004')
S['kcukbake'] = ('Kidney Care UK. (n.d.). <em>Kidney-friendly baking</em>.', 'https://kidneycareuk.org/get-support/healthy-diet-support/cooking-with-kidney-disease/kidney-friendly-baking/')
S['davitabp'] = ('DaVita. (n.d.). <em>Homemade phosphorus-free baking powder</em>.', 'https://davita.com/diet-nutrition/recipes/sauces-seasonings/homemade-phosphorus-free-baking-powder')
S['ndsubake'] = ('North Dakota State University Extension. (n.d.). <em>Prairie Fare: Add to the levity of baking with these tips</em>.', 'https://www.ag.ndsu.edu/news/columns/prairie-fare/prairie-fare-add-to-the-levity-of-baking-with-these-tips')
S['popfix'] = ('Kennedy, J. (2021, September 16). <em>Quick fixes for common cooking mistakes</em>. Popular Science.', 'https://www.popsci.com/diy/fix-cooking-mistakes/')
S['elfix'] = ('Opdahl, C. (2020, October 23). <em>5 meal fixes to save your recipe</em>. Experience Life.', 'https://experiencelife.lifetime.life/article/5-meal-fixes-to-save-your-recipe/')
S['osumod'] = ('Brinkman, P. (2015). <em>Modifying a recipe to be healthier</em> (HYG-5543). Ohio State University Extension.', 'https://ohioline.osu.edu/factsheet/HYG-5543')
S['ndsusod'] = ('North Dakota State University Extension. (n.d.). <em>Steps to reducing sodium in recipes</em>.', 'https://www.ndsu.edu/agriculture/extension/publications/steps-reducing-sodium-recipes')
S['ilref'] = ('University of Illinois Extension. (n.d.). <em>Refrigerator storage</em>.', 'https://extension.illinois.edu/food-safety/refrigerator-storage')
S['msref'] = ('Mississippi State University Extension. (n.d.). <em>Happyhealthy fact sheet: Refrigerator tips</em>.', 'https://extension.msstate.edu/publications/happyhealthy-fact-sheet-refrigerator-tips')
S['fsisref'] = ('U.S. Department of Agriculture, Food Safety and Inspection Service. (n.d.). <em>Refrigeration &amp; food safety</em>.', 'https://www.fsis.usda.gov/es/node/3300')
S['fdaproduce'] = ('U.S. Food and Drug Administration. (n.d.). <em>7 tips for cleaning fruits, vegetables</em>.', 'https://www.fda.gov/consumers/consumer-updates/7-tips-cleaning-fruits-vegetables')
PAGE_REFS = ['ahaknife', 'ukyknife', 'vtknife', 'fdaproduce', 'usdawash', 'deabreu', 'picq', 'mpbeans', 'ilref', 'msref', 'fsisref', 'fsis', 'fssrice', 'umnbeef', 'fsisadd', 'ugagel', 'usda', 'ttsoda', 'leebicarb']
t = track('learn-prep')
r1 = (f'<p class="kk-lead">You do not need many tools. A sharp knife is also the safer knife: it needs less pressure, so it slips less.{cite("ahaknife")}</p>'
 + steps('Step card: cut safely', [
     ('Stop the board from sliding.', f'Put a damp towel under it.{cite("ukyknife", "ahaknife")}'),
     ('Hold the knife at the blade.', f'Pinch the blade between your thumb and pointing finger, and wrap the other fingers around the handle.{cite("ukyknife", "vtknife")}'),
     ('Make a claw.', f'Curl the fingertips of your other hand and hold the food with them. Your knuckles guide the knife.{cite("vtknife")}'),
     ('Make a flat side.', f'Cut round food in half first and lay the flat side down, so it cannot roll.{cite("ukyknife")}'),
     ('Let a falling knife fall.', f'Step back. Never try to catch it.{cite("ahaknife")}'),
     ('Wash it by hand and dry it.', f'Do not leave it in the sink or loose in a drawer.{cite("ukyknife", "ahaknife")}')])
 + table(['Cut', 'What it looks like', 'Use it for'], [
     ['<b>Slice</b>', 'Thin, flat pieces', 'Potato and kamote before boiling, meat for quick cooking'],
     ['<b>Chop</b>', 'Rough pieces, about ½ cm', 'Onion and tomato for gisa'],
     ['<b>Dice</b>', 'Small, even cubes, the size of a pea', 'Carrot and sayote for giniling'],
     ['<b>Mince</b>', 'As fine as you can', 'Garlic and ginger, so a little gives more flavor'],
     ['<b>Julienne</b>', 'Thin matchsticks', 'Ginger on fish, carrot in pancit']], f'Cuts: University of Kentucky and Virginia Cooperative Extension.{cite("ukyknife", "vtknife")}', 'kkl-stack')
 + note('kid', 'Why the cut matters for kidneys', 'Thin slices give up more potassium when you boil them in plenty of water and drain them. See <a href="/kidney-kitchen/learn-basics#leach">Leach root crops</a>. Even pieces also cook at the same speed, so nothing has to be overcooked.')
 + checklist('Basic tools for a kidney kitchen', ['A chef’s knife and a small paring knife', 'Two cutting boards: one for raw meat and fish, one for everything else', 'Measuring spoons, for toyo, patis and oil', 'A digital kitchen scale, for protein portions', 'A big pot and a colander, for boiling and draining vegetables', 'A nonstick pan with a lid, and a steamer', 'A food thermometer'])
 + note('warn', 'If you take a blood thinner', 'A small cut can bleed for longer. Press on it with a clean cloth without stopping to look. If it keeps bleeding, get medical help.'))
r2 = (f'<p class="kk-lead">Clean the vegetables first, then the board, then the meat. Washing removes dirt and some germs. Soaking and boiling lower potassium. They are different jobs.</p>'
 + steps('Step card: wash vegetables and fruit', [
     ('Wash your hands.', f'20 seconds, with soap.{cite("fdaproduce")}'),
     ('Cut away bad spots.', f'Remove bruised or damaged parts, and the outer leaves of cabbage and lettuce.{cite("fdaproduce")}'),
     ('Rinse before you peel or cut.', f'So the knife does not carry dirt from the skin to the inside.{cite("fdaproduce")}'),
     ('Use running water only.', f'Rub gently with your hands. No soap and no special produce wash.{cite("fdaproduce")}'),
     ('Scrub the hard ones.', f'Use a clean brush for potato, kamote, carrots and melon, even if you will not eat the skin.{cite("fdaproduce")}'),
     ('Dry with a clean towel.', f'This removes more germs.{cite("fdaproduce")} Dry vegetables also keep longer in the ref.')])
 + table(['Food', 'Wash', 'If you limit potassium'], [
     ['<b>Pechay, kangkong, malunggay</b>', 'Separate the leaves and rinse well', 'Boil in plenty of water, then drain'],
     ['<b>Potato, kamote, gabi</b>', 'Scrub, then peel', 'Slice thin and boil in plenty of water, then drain. Soaking alone does little'],
     ['<b>Sitaw, okra, talong, ampalaya</b>', 'Rinse whole, then cut', 'Cut, boil and drain'],
     ['<b>Monggo and dried beans</b>', 'Pick out stones and rinse', 'Soak, throw away the water, then boil in fresh water'],
     ['<b>Canned vegetables and beans</b>', 'Drain and rinse', 'Rinsing also removes some of the salt'],
     ['<b>Raw chicken, meat, fish fillet</b>', 'Do not wash', 'Pat dry with a paper towel']],
     f'{cite("fdaproduce", "usdawash", "deabreu", "picq", "mpbeans")} In one study, soaking potato removed 16% of its potassium, and boiling it in plenty of water removed 73%.{cite("picq")}', 'kkl-stack')
 + note('kid', 'The full method is in Track 1', 'See <a href="/kidney-kitchen/learn-basics#leach">Know your foods and leach root crops</a>. If your potassium is normal, you may not need this step. Ask your doctor or dietitian.')
 + steps('Step card: set up before you cook', [
     ('Read the whole recipe.', 'Then take out everything you need.'),
     ('Do the raw-eaten food first.', 'Salad and fruit, then vegetables to be cooked, then fish, meat and chicken last.'),
     ('Measure the salty things into small dishes.', 'Toyo, patis and salt. If it is not in the dish, it does not go in the pot.'),
     ('Weigh the protein raw.', 'Divide it by the number of plates before you cook it.'),
     ('Keep a bowl for scraps.', 'Your board stays clear, and your knife stays safe.')])
 + note('stop', 'Do not wash raw chicken', f'Water splashes its germs around the sink.{cite("usdawash")} See <a href="/kidney-kitchen/learn-caregivers#raw">Handle raw chicken and fish safely</a>.'))
r3 = (f'<p class="kk-lead">Think of it as a building. Food that is ready to eat lives on top. Raw meat lives at the bottom, so its juices cannot drip on anything.{cite("ilref")}</p>'
 + table(['Where', 'What goes there', 'Why'], [
     ['<b>Top shelf</b>', 'Cooked ulam, leftovers, washed fruit, anything ready to eat', 'Nothing can drip on it, and you see it first'],
     ['<b>Middle shelves</b>', 'Eggs in their carton, tofu, and yogurt or cheese toward the back', 'The temperature stays steady here'],
     ['<b>Lower shelf, at the back</b>', 'Fresh milk', 'The coldest part of the shelves'],
     ['<b>Bottom shelf</b>', 'Raw fish, meat and chicken, each in its own leakproof box or tray. Chicken goes lowest', 'If it leaks, it touches nothing else'],
     ['<b>Drawers</b>', 'Vegetables in one, fruit in the other', 'Vegetables like more humidity than fruit'],
     ['<b>Door</b>', 'Vinegar, calamansi juice, ketchup, other condiments, water', 'The warmest part. Not for eggs or milk']],
     f'{cite("ilref", "msref", "fsisref")} Every ref is a little different, so check yours with a thermometer.', 'kkl-stack')
 + facts([('4 °C / 40 °F', f'or colder, on every shelf.{cite("fsisref")}'), ('1 to 2 days', f'for raw chicken and ground meat. Freeze it if you will cook it later.{cite("ilref")}'), ('3 to 4 days', f'for cooked ulam, but only 1 day for rice.{cite("fsis", "fssrice")}')])
 + steps('Step card: set up your ref in 15 minutes', [
     ('Check the temperature.', f'Put a thermometer in a glass of water in the middle of the ref. Read it after 5 to 8 hours.{cite("ilref")}'),
     ('Wipe the shelves.', 'Throw away old food first. Then wash with warm, soapy water.'),
     ('Give raw meat a tray.', 'One deep tray on the bottom shelf. Raw food never leaves it until you cook.'),
     ('Make a “my plate” spot.', 'Keep one part of the top shelf for the boxes of the person with CKD, with the name and date.'),
     ('Leave space.', f'Cold air must move around the food, so do not pack the ref full.{cite("msref")}'),
     ('Do a weekly check.', f'Clean spills at once, and look through everything once a week.{cite("msref", "fsisref")}')])
 + bullets('warn', 'Common mistakes', [
     'Thawing chicken above the vegetables. Thaw it in the bottom tray.',
     'Keeping eggs in the door because the ref has egg holes there. Use the carton, on a shelf.',
     'Putting a whole deep pot in the ref. Divide the food into shallow containers.',
     'Keeping raw meat and vegetables on the same shelf.'])
 + note('kid', 'For a kidney kitchen', 'Keep boiled, drained vegetables covered on the top shelf, not in the drawer with raw ones. If someone has a food allergy, keep that food below the allergy-safe food.')
 + note('ok', 'Small ref, one shelf?', 'The same rule works: raw meat in a closed box at the very bottom, ready-to-eat food above it, and everything covered.'))
r4 = ('<p class="kk-lead">Packaged meat tenderizer may have salt in it, so read the label. You can get tender meat with time, a knife, or things you already have.</p>'
 + table(['Way', 'Best for', 'How'], [
     ['<b>Cook it slowly in liquid</b>', 'Tough cuts: kambing, beef shank, brisket', 'Simmer on low heat, covered, until a fork goes in easily'],
     ['<b>Cut across the grain</b>', 'Any meat with long lines', 'Find the lines in the meat and cut across them, in thin slices'],
     ['<b>Sour marinade</b>', 'Thin slices, chicken, goat', 'Calamansi or vinegar with garlic, 2 to 24 hours in the refrigerator'],
     ['<b>Papaya or pineapple</b>', 'Tougher slices', 'A little grated fresh fruit in the marinade'],
     ['<b>Baking soda</b>', 'Thin slices for a quick stir-fry', 'A short soak. See the step card']],
     f'Slow cooking, slicing and marinade times: University of Minnesota Extension.{cite("umnbeef")}', 'kkl-stack')
 + '<div class="kkl-card"><h3>Why papaya and pineapple work</h3><p>'
   f'Papain from papaya and bromelain from pineapple break down the tough parts of meat. Factories use them too.{cite("fsisadd")} Use the fruit fresh, because the heat of canning destroys the enzyme.{cite("ugagel")} Start with about 1 tablespoon and a short soak, since too much turns the surface mushy. A tablespoon has about 30 mg of potassium or less.{cite("usda")}</p></div>'
 + steps('Step card: baking soda for thin slices', [
     ('Mix.', f'1 teaspoon of baking soda in ½ cup of water, for 340 g of sliced meat.{cite("ttsoda")}'),
     ('Soak in the refrigerator.', f'15 to 20 minutes, and never more than 45.{cite("ttsoda")}'),
     ('Rinse in a bowl, not under the faucet.', f'Drain, then stir the slices in a bowl of clean water and drain again. Running water splashes germs.{cite("usdawash")}'),
     ('Pat dry, then clean up.', 'Use paper towels. Wash your hands, the bowl and the sink with soap.'),
     ('Cook without salt first.', 'Taste, then decide if it needs any.')])
 + note('kid', 'Baking soda is sodium', f'One teaspoon has about 1,260 mg.{cite("usda")} Rinsing takes some away, but we have no measured number for what stays. Keep this for once in a while, and choose slow cooking for every day. In one study it did make chicken breast more tender.{cite("leebicarb")}')
 + note('warn', 'Watch for meat that is already treated', f'Phosphates are added to some meat to keep it moist.{cite("fsisadd")} Look for “phos” on the label, as in <a href="/kidney-kitchen/learn-basics#phos">Spot phosphate additives</a>.')
 + tip_links([('kalderetang-kambing', 'Kalderetang kambing'), ('chicken-adobo-classic-low-sodium', 'Classic chicken adobo'), ('goat-daube-provencale', 'Provençal goat daube')]))
main = (nav([('knife', 'Knives and tools'), ('wash', 'Wash and soak'), ('ref', 'Ref shelves'), ('tender', 'Tender meat')]) +
        '<main class="container kk kkl" data-kkl-track="prep">'
        + lesson('knife', 1, 'Knives, cuts and basic tools', r1, 'prep') + lesson('wash', 2, 'Wash, peel and soak', r2, 'prep')
        + lesson('ref', 3, 'Where each food goes in the ref', r3, 'prep') + lesson('tender', 4, 'Tender meat without the powder', r4, 'prep')
        + '<p class="kkl-next"><a class="kk-btn" href="/kidney-kitchen/learn-techniques">Next: Track 4, Cook gently, taste more</a> <a class="kk-btn alt" href="/kidney-kitchen/learn">Back to all tracks</a></p></main>')
page('learn-prep', 'Food Prep for CKD: Knives, Washing, Ref Storage, Tender Meat | Kidney Kitchen',
     'Food prep for chronic kidney disease: safe knife cuts and basic tools, washing and soaking vegetables, where each food goes in the refrigerator, and tender meat without salty tenderizer.',
     'Kidney Kitchen: food prep', track_hero(t, 'Good cooking starts before the stove is on. Four short lessons on cutting, washing, storing and tenderizing.'),
     main, PAGE_REFS)

PAGE_REFS = ['gavin', 'usda', 'isbe', 'niddk', 'iddsi17', 'ahaoil', 'neelcoco', 'ngoil', 'kcukbake', 'ndsubake', 'davitabp', 'popfix', 'elfix', 'osumod', 'kdigo', 'ndsusod']
t = track('learn-skills')
k2 = ('<p class="kk-lead">A thick sauce sticks to the rice and the ulam, so a small amount gives more flavor. You need only a little starch, and it adds almost no potassium, phosphorus or sodium.</p>'
 + table(['For 1 cup of liquid', 'Amount', 'Potassium', 'Phosphorus'], [
     ['Cornstarch', '1 tablespoon', 'less than 1 mg', '1 mg'],
     ['Tapioca starch (cassava)', '1 tablespoon', '1 mg', 'less than 1 mg'],
     ['All-purpose flour', '2 tablespoons', '17 mg', '17 mg']],
     f'Amounts: Jessica Gavin, food scientist.{cite("gavin")} Minerals worked out from USDA values, using 8 g of starch and 16 g of flour. The tapioca value is for tapioca pearls.{cite("usda")}', 'kkl-stack')
 + steps('Step card: cornstarch slurry, for soups and stir-fries', [
     ('Mix it cold.', f'1 tablespoon of cornstarch in 2 tablespoons of cold water, until smooth.{cite("gavin")} Dry starch in hot soup makes lumps.'),
     ('Pour it in slowly.', 'Keep the sauce simmering and stir all the time.'),
     ('Stop early.', f'It is ready when it coats the back of a spoon.{cite("gavin")} It gets thicker as it cools.')])
 + steps('Step card: flour roux, for creamy sauces', [
     ('Use equal parts.', f'2 tablespoons of oil or unsalted butter and 2 tablespoons of flour.{cite("isbe")}'),
     ('Cook for a few minutes.', 'Stir on low heat until the raw flour smell is gone.'),
     ('Add cool or warm liquid.', f'A little at a time, stirring. Hot liquid into a hot roux makes lumps.{cite("isbe")}')])
 + cards([('Blend some of the vegetables', 'Take out a few pieces of sayote, upo or cooked onion, mash them, and stir them back in.'),
          ('Use tapioca if you will freeze it', f'It keeps its texture in the freezer.{cite("gavin")}'),
          ('Be careful with gata', f'Half a cup of canned coconut milk has about 250 mg of potassium and 110 mg of phosphorus.{cite("usda")} Use a few spoonfuls, and let cornstarch do the rest.')])
 + note('kid', 'Boiling a sauce down makes it saltier', 'The water leaves but the salt stays. Thicken with starch first, and add toyo or patis only at the end.')
 + note('warn', 'Count it, and ask first if you have trouble swallowing', f'Thick soup is still fluid if you have a fluid limit.{cite("niddk")} One tablespoon of cornstarch has about 7 g of carbohydrate, for people who count it.{cite("usda")} If you were told to thicken your drinks, use only the product and level your clinician gave you.{cite("iddsi17")}')
 + tip_links([('chicken-chop-suey', 'Chicken chop suey'), ('egg-drop-soup-chicken-cabbage', 'Egg drop soup'), ('chicken-kare-kare', 'Chicken kare-kare')]))
k4 = (f'<p class="kk-lead">Plain cooking oil has no potassium, phosphorus or sodium.{cite("usda")} So for kidneys, the question is your heart: which fat, and how much.</p>'
 + table(['Fat', 'Use it', 'Good to know'], [
     ['<b>Canola, soybean, corn, sunflower, peanut, olive</b>', 'Every day', 'Less saturated fat. Choose the one you can afford'],
     ['<b>Coconut and palm oil</b>', 'Small amounts', 'More saturated fat. In trials, coconut oil raised LDL, the “bad” cholesterol, by about 10 mg/dL compared with other plant oils'],
     ['<b>Butter</b>', 'A little, for flavor', 'Choose unsalted'],
     ['<b>Margarine</b>', 'Check the label', 'Salted margarine has about 105 mg of sodium in a tablespoon'],
     ['<b>Lard, bacon fat</b>', 'Rarely', 'High in saturated fat'],
     ['<b>Gata</b>', 'By the spoon', 'Unlike oil, it has potassium and phosphorus']],
     f'{cite("ahaoil", "neelcoco", "usda")} The American Heart Association advises oils with less than 4 g of saturated fat in a tablespoon.', 'kkl-stack')
 + steps('Step card: use oil well', [
     ('Measure it.', f'One tablespoon has about 120 calories.{cite("usda")} Two teaspoons are enough for most gisa in a nonstick pan.'),
     ('Heat the pan on medium.', 'Add the garlic and onion before the oil smokes.'),
     ('If it smokes, start again.', f'Throw smoking oil away and wipe the pan.{cite("ahaoil")}'),
     ('Add flavor at the end.', 'A few drops of sesame or olive oil on the finished dish give more taste than a spoonful in the pan.'),
     ('Store it dark and cool.', f'Not beside the stove. Buy small bottles.{cite("ahaoil")}')])
 + note('stop', 'Do not reuse cooking oil', f'The American Heart Association advises against it.{cite("ahaoil")} A 2014 review linked oil that is heated again and again to higher blood pressure and cholesterol; much of that research was in animals.{cite("ngoil")} This is one more reason to go easy on food fried in old oil.')
 + note('kid', 'Losing weight, or eating too little?', 'Then oil is useful: it adds calories without adding potassium or phosphorus. See <a href="/kidney-kitchen/learn-caregivers#appetite">When appetite is poor or food tastes wrong</a>.')
 + '<p class="kkl-try"><b>Read more:</b> <a href="/guides/cooking-oils-fats-guide">Cooking oils and fats guide</a> · <a href="/kidney-kitchen/learn-techniques#instead">Instead of frying or inihaw</a></p>')
k5 = (f'<p class="kk-lead">Bread and cakes rise because of gas bubbles. Many baking powders make that gas with phosphate, a form of phosphorus that the body absorbs easily. There are other ways to get the bubbles.</p>'
 + table(['1 teaspoon of', 'Sodium', 'Phosphorus', 'Potassium'], [
     ['Baking powder, phosphate type', '363 mg', '456 mg', 'less than 1 mg'],
     ['Baking powder, aluminum sulfate type', '488 mg', '101 mg', '1 mg'],
     ['Baking powder, low-sodium', '4 mg', '343 mg', '505 mg'],
     ['Baking soda', '1,259 mg', '0 mg', '0 mg'],
     ['Cream of tartar', '2 mg', 'less than 1 mg', '495 mg'],
     ['Our mix: ½ teaspoon cream of tartar + ¼ teaspoon baking soda', '316 mg', 'less than 1 mg', '248 mg']],
     f'Worked out from USDA values.{cite("usda")} One teaspoon is 4.6 g of powder or soda, 5 g of the low-sodium type, and 3 g of cream of tartar. These are for the whole recipe, so divide by the number of pieces.', 'kkl-stack')
 + steps('Step card: replace 1 teaspoon of baking powder', [
     ('Mix.', f'½ teaspoon of cream of tartar and ¼ teaspoon of baking soda.{cite("kcukbake")}'),
     ('Sift it into the flour.', 'So no one bites into a lump of soda.'),
     ('Bake right away.', 'The bubbles start as soon as it gets wet.')])
 + cards([('Yeast', 'For pandesal, siopao and ensaymada. It needs time, not phosphate.'),
          ('Beaten egg whites', f'For chiffon, sponge cake and soft pancakes. The air does the work.{cite("kcukbake")}'),
          ('Baking soda with something sour', f'Buttermilk, yogurt, calamansi or vinegar. Baking soda needs an acid to make gas.{cite("ndsubake")}'),
          ('Steam', 'For puff pastry, crepes and popovers.')])
 + note('stop', 'If you have a potassium limit', f'Cream of tartar is very high in potassium. DaVita gives the same warning for its own mix.{cite("davitabp")} Choose yeast, egg whites, or baking soda with vinegar instead. Do not buy low-sodium baking powder: it is high in both potassium and phosphorus.')
 + table(['Instead of', 'Use'], [
     ['Self-rising flour', '1 cup (120 g) of all-purpose flour, ½ teaspoon of baking soda, and 1 teaspoon of vinegar or lemon juice in the liquid'],
     ['Pancake or cake mix', 'Your own flour, egg, milk and a little sugar'],
     ['A label with INS 341, 450, 451 or 452', 'A product without them. These numbers are phosphates']],
     f'Flour swap: Kidney Care UK.{cite("kcukbake")} Self-rising flour has over 5 times the phosphorus of all-purpose flour, and about 1,190 mg of sodium in 100 g.{cite("usda")}', 'kkl-stack')
 + bullets('chef', 'Four habits of a good baker', ['Weigh the flour. A packed cup can hold much more.', 'Use eggs and milk at room temperature, unless the recipe says cold.', 'Mix cakes only until you see no dry flour. Knead bread until it is smooth.', 'Heat the oven before you mix, and do not open it early.'])
 + tip_links([('souffle-pancakes-no-baking-powder', 'Souffle pancakes'), ('spanish-bread-light', 'Spanish bread'), ('puto-calasiao', 'Puto Calasiao'), ('ensaymada-light', 'Ensaymada')]))
k6 = ('<p class="kk-lead">Most dishes can be saved. But a dish that tastes less salty may still have all of its salt, so read the first card before you fix anything.</p>'
 + note('stop', 'Too salty: hiding is not removing', 'Calamansi or sugar can cover the taste, but the sodium is still there. The same is true of a potato in the pot. Only two things lower the sodium on your plate: add more unsalted food and eat your usual portion, or leave the sauce behind.')
 + table(['Problem', 'Fix', 'Kidney check'], [
     ['<b>Too salty</b>', 'Pour off some of the sauce and add unsalted water or broth. Add more vegetables, tofu or meat with no salt', 'Now it makes more plates. Eat one, and store the rest'],
     ['<b>Too sour</b>', 'Add a little sugar, more liquid, or a spoon of oil', 'A small pinch of baking soda works, but it adds sodium and can taste like soap'],
     ['<b>Too spicy</b>', 'Add more vegetables or liquid. Serve it with rice, or with a spoon of plain yogurt', 'Yogurt has potassium and phosphorus, so keep it to a spoon'],
     ['<b>Too bland</b>', 'Add calamansi or vinegar first, then toasted garlic, pepper, ginger or herbs', 'Do not use potassium chloride “salt substitute” if you have a potassium limit'],
     ['<b>Too sweet</b>', 'Add vinegar or calamansi', 'Do not add toyo to balance it'],
     ['<b>Too oily</b>', 'Chill it, then lift off the hard fat', 'It also lowers the calories'],
     ['<b>Burned at the bottom</b>', 'Move the top part to a clean pot. Do not scrape', 'If it still tastes burned, let it go']],
     f'Fixes for salty, sour, spicy, sweet and bland food: Popular Science and Experience Life.{cite("popfix", "elfix")}', 'kkl-stack')
 + steps('Step card: the pot is too salty', [
     ('Stop adding.', 'No more toyo, patis or cube, even if the recipe says so.'),
     ('Take out some liquid.', 'Remove about half of the sauce or broth and throw it away.'),
     ('Put back plain water.', 'The same amount, then simmer for a few minutes.'),
     ('Add unsalted food.', 'Sayote, cabbage, upo, tofu or more chicken.'),
     ('Finish with calamansi.', 'Then taste again. Serve the solids, with little sauce.')])
 + note('chef', 'Stop it from happening', 'Season at the end, with a measuring spoon. Taste after each teaspoon. Let the spoon cool first, because very hot food is hard to taste.'))
k7 = (f'<p class="kk-lead">You do not have to give up your family’s cooking. Write the recipe down, find the few ingredients that carry most of the salt, and change those first.</p>'
 + steps('Step card: from Lola’s recipe to yours', [
     ('Write it down.', 'Cook it once the usual way. Measure every spoon, weigh the meat, and count the plates.'),
     ('Circle the salty ones.', 'Toyo, patis, bagoong, cubes, granules, canned sauce, hotdog and cheese. Two or three usually give most of the sodium.'),
     ('Remove, reduce or replace.', f'In most dishes you can cut the salt by half or leave it out. Bread with yeast is different: it needs some.{cite("osumod")}'),
     ('Fix the protein.', 'Weigh the meat for the number of plates you need. Add vegetables so the pot still looks full.'),
     ('Lower the potassium if you need to.', 'Boil and drain root crops and leafy vegetables first. Choose sayote, upo or cabbage.'),
     ('Take out added phosphate.', 'Use fresh meat, not hotdog or ham. Skip the processed cheese.'),
     ('Put flavor back.', f'Garlic, onion, vinegar, calamansi, herbs and pepper.{cite("osumod")}'),
     ('Change a little at a time.', 'Try one or two changes each time you cook. Write down what the family liked.')])
 + table(['Chicken menudo, 6 plates', 'Usual', 'Kidney-friendly'], [
     ['Toyo', '3 tablespoons: 2,637 mg', '1 tablespoon: 879 mg'],
     ['Tomato sauce, 1 cup', 'Regular: 1,161 mg', 'No salt added: 27 mg'],
     ['Hotdog, 4 pieces', '1,962 mg', 'None. More chicken and bell pepper'],
     ['Chicken cube, 1', '2,388 mg', 'None. Garlic, onion, bay leaf'],
     ['<b>Sodium from these, per plate</b>', '<b>about 1,360 mg</b>', '<b>about 150 mg</b>']],
     f'Our example, worked out from USDA values for sodium: 245 g of tomato sauce, and 45 g for each hotdog.{cite("usda")} The chicken and vegetables add a little more. KDIGO advises less than 2,000 mg a day.{cite("kdigo")}', 'kkl-stack')
 + table(['Family dish', 'Change this first'], [
     ['Sinigang', 'Sampalok or kamias instead of the mix. Patis only at the table, by the drop'],
     ['Kare-kare', 'Unsalted peanut butter in a small amount. <a href="/kidney-kitchen/learn-flavor#alamang">Dried alamang</a> instead of bagoong'],
     ['Pancit', 'More vegetables, less noodle. No cube or granules'],
     ['Pinakbet', 'Boil and drain the vegetables. A little rinsed alamang'],
     ['Ginisang monggo', 'A smaller cup. Leave out the chicharon and tuyo'],
     ['Canned beans in anything', f'Drain and rinse. This takes away about 40% of the sodium{cite("ndsusod")}']], '', 'kkl-stack')
 + '<p class="kkl-try"><b>Check your recipe:</b> paste it into the <a href="/guides/ckd-recipe-analyzer">Recipe Analyzer</a> · <a href="/kidney-kitchen/chicken-menudo-light">Our chicken menudo</a> · <a href="/kidney-kitchen/learn-flavor">Low-salt seasonings</a></p>')
main = (nav([('thicken', 'Thick sauces'), ('oils', 'Oils and fats'), ('baking', 'Baking'), ('rescue', 'Rescue a dish'), ('recipe', 'Your own recipe')]) +
        '<main class="container kk kkl" data-kkl-track="skills">'
        + lesson('thicken', 1, 'Thicken sauces and soups', k2, 'skills') + lesson('oils', 2, 'Choose and use oils and fats', k4, 'skills')
        + lesson('baking', 3, 'Baking without phosphate', k5, 'skills') + lesson('rescue', 4, 'Rescue a dish', k6, 'skills')
        + lesson('recipe', 5, 'Make your own recipe kidney-friendly', k7, 'skills')
        + '<p class="kkl-next"><a class="kk-btn" href="/kidney-kitchen/learn-mealprep">Next: Track 7, Meal prep and baon</a> <a class="kk-btn alt" href="/kidney-kitchen/learn">Back to all tracks</a></p></main>')
page('learn-skills', 'Sauces, Oils, Phosphate-Free Baking and Kitchen Fixes for CKD | Kidney Kitchen',
     'For chronic kidney disease: how to thicken sauces, choose cooking oils, bake without phosphate baking powder, rescue a salty dish, and make a family recipe kidney-friendly.',
     'Kidney Kitchen: sauces, baking and fixes', track_hero(t, 'The skills behind good low-salt cooking. Five short lessons, from a thick sauce to your own version of Lola’s recipe.'),
     main, PAGE_REFS)

# ═══════════════════════ Resource: CKD-friendly dairy choices (William, Dec 20 2026) ═══════════════════════
# Every number is read from tools/nutrition/usda/sr_extract.csv (USDA SR Legacy) by fdc_id and multiplied by the USDA
# portion weight (sr_portions.csv). A value USDA does not report stays "not reported". No brands in visible text.
import csv as _csv
_SR = {r['fdc_id']: r for r in _csv.DictReader(open('tools/nutrition/usda/sr_extract.csv', encoding='utf-8'))}
S['lyles'] = ('Lyles, A. L., Sture, E., &amp; Walker, R. (2025). Ultra-violet spectrophotometric analysis of phosphate content in plant-based milk alternatives in relation to advanced chronic kidney disease. <em>Journal of Renal Nutrition</em>, <em>36</em>(1), 83–89.', 'https://doi.org/10.1053/j.jrn.2025.07.002')
# Cheeses USDA does not cover (added Dec 22 2026). Per 100 g, copied from the named national table; potassium is blank where the table has none.
_SR['fnri-j004'] = dict(protein_g='13.2', phosphorus_mg='166', potassium_mg='', sodium_mg='865')    # DOST-FNRI J004, Cheese, native (kesong puti)
_SR['fnri-j001'] = dict(protein_g='21.7', phosphorus_mg='690', potassium_mg='', sodium_mg='1337')   # DOST-FNRI J001, Cheese, cheddar, pasteurized, processed
_SR['cofid-emmental'] = dict(protein_g='30', phosphorus_mg='637', potassium_mg='87', sodium_mg='187')  # McCance and Widdowson's CoFID 2021, Cheese, Emmental
_SR['bedca-manchego'] = dict(protein_g='28.8', phosphorus_mg='520', potassium_mg='100', sodium_mg='670')  # Norwegian table, values from Spain's BEDCA 2.1
S['fnricheese'] = ('Department of Science and Technology, Food and Nutrition Research Institute. (2019). <em>Philippine food composition table online database: Cheese, native (kesong puti), and Cheese, cheddar, pasteurized, processed</em>.', 'https://i.fnri.dost.gov.ph/fct/library/report/4238')
S['cofid'] = ('Public Health England. (2021). <em>McCance and Widdowson’s composition of foods integrated dataset: Cheese, Emmental</em>.', 'https://www.gov.uk/government/publications/composition-of-foods-integrated-dataset-cofid')
S['manchego'] = ('Norwegian Food Safety Authority. (n.d.). <em>Norwegian food composition table: Cheese, Manchego</em> (values from the Spanish food composition database, BEDCA).', 'https://www.matvaretabellen.no/en/cheese-manchego/')
S['cdclist'] = ('Centers for Disease Control and Prevention. (n.d.). <em>Preventing Listeria infection</em>.', 'https://www.cdc.gov/listeria/prevention/index.html')
# (fdc_id or key above, name shown, portion text, grams, group, note)
DAIRY = [
 ('171265', 'Fresh milk, whole', '1 cup', 244, 'milk', ''),
 ('171267', 'Fresh milk, reduced fat (2%)', '1 cup', 244, 'milk', ''),
 ('171269', 'Fresh milk, nonfat (skim)', '1 cup', 245, 'milk', 'Less fat, but a little more phosphorus and potassium than whole milk.'),
 ('171278', "Goat's milk", '1 cup', 244, 'milk', 'Not lower in phosphorus or potassium than cow’s milk: per cup it has more of both, especially potassium.'),
 ('171280', "Carabao (water buffalo) milk", '1 cup', 244, 'milk', 'USDA values for buffalo milk analyzed outside the Philippines; local carabao milk may differ. Richer in fat than whole cow’s milk.'),
 ('170876', 'Powdered milk, full cream', '¼ cup powder (makes about 1 cup)', 32, 'milk', ''),
 ('171276', 'Evaporated milk', '2 tbsp', 31.5, 'cook', 'Often added to coffee, leche flan and sauces: measure it.'),
 ('171275', 'Condensed milk, sweetened', '2 tbsp', 38.2, 'cook', 'Mostly sugar; a concern with diabetes.'),
 ('170857', 'Light cream', '2 tbsp', 30, 'cook', 'Coffee or table cream. Lower in potassium and phosphorus than milk, but higher in saturated fat. Canned all-purpose cream is richer than this: check its label.'),
 ('171284', 'Yogurt, plain, whole milk', '½ cup', 122.5, 'yog', ''),
 ('170886', 'Yogurt, plain, low fat', '½ cup', 122.5, 'yog', ''),
 ('170894', 'Greek yogurt, plain, nonfat', '½ cup', 113, 'yog', 'More protein per spoon; potassium and phosphorus similar to regular yogurt.'),
 ('173418', 'Cream cheese', '2 tbsp', 29, 'cheese', 'Among the lowest in phosphorus per serving.'),
 ('fnri-j004', 'Kesong puti', '1 oz (28 g)', 28.35, 'cheese', 'Philippine food table values. Low in phosphorus for a cheese, but salty. Salt differs from maker to maker.'),
 ('170851', 'Ricotta, whole milk', '¼ cup', 62, 'cheese', ''),
 ('172179', 'Cottage cheese', '½ cup', 113, 'cheese', 'Sodium is high; look for a no-salt-added version.'),
 ('170845', 'Mozzarella, whole milk', '1 oz (28 g)', 28.35, 'cheese', ''),
 ('170847', 'Mozzarella, part skim', '1 oz (28 g)', 28.35, 'cheese', ''),
 ('173414', 'Cheddar', '1 oz (28 g)', 28.35, 'cheese', ''),
 ('171241', 'Gouda', '1 oz (28 g)', 28.35, 'cheese', ''),
 ('173419', 'Queso de bola (Edam)', '1 oz (28 g)', 28.35, 'cheese', 'USDA values for Edam. Salty: cut thin slices. Check the label of local brands for phosphate salts.'),
 ('171251', 'Swiss', '1 oz (28 g)', 28.35, 'cheese', 'Among the lowest in salt here, but not low in phosphorus.'),
 ('cofid-emmental', 'Emmental', '1 oz (28 g)', 28.35, 'cheese', 'The original Swiss-type cheese. UK food table values.'),
 ('bedca-manchego', 'Manchego', '1 oz (28 g)', 28.35, 'cheese', 'Sheep’s milk cheese. Spanish food table values.'),
 ('172175', 'Blue cheese', '1 oz (28 g)', 28.35, 'cheese', 'Very salty: keep it to a crumble.'),
 ('171247', 'Parmesan, grated', '1 tbsp', 5, 'cheese', 'Strong flavor, so a spoonful is enough.'),
 ('170848', 'Parmesan, hard, in a piece', '1 oz (28 g)', 28.35, 'cheese', 'An ounce has about six times the phosphorus of 1 tablespoon grated.'),
 ('171249', 'Romano', '1 oz (28 g)', 28.35, 'cheese', 'The highest in phosphorus in this group, and very salty. Use a light grating, not a piece.'),
 ('fnri-j001', 'Quickmelt-type cheese', '1 oz (28 g)', 28.35, 'cheese', 'A processed cheese. We found no published phosphorus value for quickmelt itself, so these are Philippine food table values for processed cheddar, the closest record. Look for “phosphate” in the ingredients.'),
 ('170853', 'Processed cheese (block or slices)', '1 slice (28 g)', 28, 'cheese', 'Made with phosphate emulsifying salts, the form of phosphorus the gut absorbs almost completely.'),
 ('172456', 'Soy milk, fortified', '1 cup', 243, 'plant', 'Check the label for added phosphate (for example, tricalcium or dipotassium phosphate).'),
 ('173768', 'Soy milk, light, unsweetened, fortified', '1 cup', 243, 'plant', ''),
 ('174832', 'Almond milk, unsweetened', '1 cup', 262, 'plant', 'Low in potassium and phosphorus only when the label has no phosphate additives. Almonds are high in oxalate.'),
 ('171942', 'Rice milk, unsweetened', '1 cup', 240, 'plant', 'Low protein. Not a milk substitute for infants and young children.'),
 ('174116', 'Coconut milk drink (carton), sweetened, fortified', '1 cup', 240, 'plant', 'This is the carton drink, not cooking gata.'),
 ('168097', 'Liquid non-dairy creamer', '1 tbsp', 15, 'plant', 'Most creamers carry phosphate additives; read the label.'),
]
def _v(fid, k, g):
    x = _SR[fid][k]
    return None if x == '' else float(x) * g / 100
def _f(x, unit=''):
    return '<span class="kkl-na">not reported</span>' if x is None else f'{x:,.0f}{unit}'
def _f1(x):
    return '<span class="kkl-na">not reported</span>' if x is None else f'{x:.1f}'
GROUPS = [('milk', 'Milk'), ('cook', 'Cooking dairy'), ('yog', 'Yogurt'), ('cheese', 'Cheese'), ('plant', 'Non-dairy milks and creamer')]
PAGE_REFS = ['usda', 'fnricheese', 'cofid', 'manchego', 'kdoqi', 'kz', 'benini', 'lyles', 'cdclist', 'niddk']
def _rows(grp):
    out = []
    for fid, nm, por, g, gr, nt in DAIRY:
        if gr != grp: continue
        p, k, na, pr = _v(fid, 'phosphorus_mg', g), _v(fid, 'potassium_mg', g), _v(fid, 'sodium_mg', g), _v(fid, 'protein_g', g)
        ratio = None if p is None or not pr else p / pr
        out.append([f'<b>{E(nm)}</b>' + (f'<br><span class="kk-small">{E(nt)}</span>' if nt else ''), E(por), _f(p), _f(k), _f(na), _f1(pr), _f(ratio)])
    return out
_head = ['Food', 'Portion', 'Phosphorus (mg)', 'Potassium (mg)', 'Sodium (mg)', 'Protein (g)', 'mg phosphorus per g protein']
_mg = {f: tuple(f'{_v(f, k, g):,.0f}' for k in ('phosphorus_mg', 'sodium_mg')) for f, _, _, g, _, _ in DAIRY if f in ('171251', 'fnri-j004', '171247', '173419', '172175')}
_cheese = bullets('kid', 'Choosing a cheese', [
    f'<b>Least salt:</b> Swiss and Emmental, about {_mg["171251"][1]} mg of sodium an ounce. Their phosphorus is still high, so keep to one slice.',
    f'<b>Low in phosphorus, but salty:</b> kesong puti, about {_mg["fnri-j004"][0]} mg of phosphorus and {_mg["fnri-j004"][1]} mg of sodium an ounce. Skip other salty food at that meal.',
    f'<b>Most flavor from the least cheese:</b> 1 tablespoon of grated parmesan has about {_mg["171247"][0]} mg of phosphorus and {_mg["171247"][1]} mg of sodium.',
    f'<b>For occasions:</b> queso de bola ({_mg["173419"][1]} mg of sodium an ounce) and blue cheese ({_mg["172175"][1]} mg) are salty. Have a thin slice, not a wedge.',
    '<b>Best left out:</b> quickmelt and other processed cheese, when phosphate is in the ingredients. For melting, use a little mozzarella.'])
_cheese += note('warn', 'After a transplant, or if your immune system is weak', 'Fresh soft cheese can carry Listeria, a germ that is dangerous when your defenses are low. Eat kesong puti and similar fresh cheese only after heating it until steaming hot (74 °C), even if it was made from pasteurized milk. Avoid any cheese made from raw milk. Hard cheeses made from pasteurized milk, such as cheddar, parmesan, Swiss and Emmental, are safer choices.' + cite('cdclist'))
_tables = ''.join(f'<h3>{E(t)}</h3>' + table(_head, _rows(gk), '', 'kkl-stack kkl-cells') + (_cheese if gk == 'cheese' else '') for gk, t in GROUPS)
_low = sorted(((_v(f, 'phosphorus_mg', g) or 0, n, por) for f, n, por, g, gr, _ in DAIRY if gr != 'plant'), key=lambda x: x[0])[:4]
hero = ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">' + crumbs('Dairy choices', mid=False) +
        '<div class="hero-tag">Kidney Kitchen · Resource</div><h1>Dairy choices for <em>CKD</em></h1>'
        '<p class="hero-sub">Milk, yogurt, cheese, evaporated milk and non-dairy milks, side by side: phosphorus, potassium, sodium and protein per usual portion, and what to check on the label.</p>'
        f'<div class="kk-chips"><span class="kk-chip">Pre-dialysis and dialysis</span><span class="kk-chip">{len(DAIRY)} foods, published values</span><span class="kk-chip">No brands</span></div>'
        '<div class="hero-meta"><span class="hero-published"><strong>Published</strong> December 20, 2026</span></div>'
        '</div>' + hero_fig('kk-hero', ALTS['kk-hero'], 1024, 1024) + '</div></div></section>')
main = ('<main class="container kk kkl">' + nav([('why', 'Why dairy matters'), ('compare', 'Compare'), ('labels', 'Read the label'), ('tips', 'How to fit it in'), ('faq', 'Quick answers')]) +
 '<section class="kk-sec" id="why" style="margin-top:0"><h2>Why dairy needs a plan, not a ban</h2>'
 '<p class="kk-lead">Dairy is a good source of protein and calcium, and you do not have to give it up. But milk, yogurt and cheese carry a lot of phosphorus for the protein they give, '
 'and some carry potassium and salt too. KDOQI 2020 advises adjusting phosphorus and potassium in the diet to keep your own blood levels in range, so how much dairy fits depends on your '
 f'blood tests, your stage of chronic kidney disease (CKD) and whether you are on dialysis.{cite("kdoqi")}</p>'
 + facts([('Natural', 'Phosphorus in plain milk, yogurt and cheese: well absorbed, but you control the portion'),
           ('Added', 'Phosphate salts in processed cheese, some creamers and some fortified non-dairy milks: absorbed almost completely'),
           ('Portion', 'The amount, not the food, decides whether it fits your day')]) +
 f'<p>Phosphorus from additives is absorbed far more completely than phosphorus that occurs naturally in food, so the same number on a label can weigh more for your blood level.{cite("kz", "benini")} '
 'If you are on dialysis and take a phosphate binder, take it with the meal or snack that has the dairy, as your doctor prescribed.</p></section>'
 '<section class="kk-sec" id="compare"><h2>Compare by portion</h2>'
 f'<p class="kk-lead">Values are for the portion shown, from USDA FoodData Central (SR Legacy) {cite("usda")} unless the note under the food names another table: kesong puti and quickmelt-type cheese,{cite("fnricheese")} Emmental {cite("cofid")} and Manchego.{cite("manchego")} The last column, phosphorus per gram of protein, helps when you need protein but must watch phosphorus: lower is better. Products differ: always check the label of the one you buy.</p>'
 + _tables +
 '<p class="kkl-cap">"Not reported" means the food table we used has no value for that nutrient in this food; we do not fill in a guess.</p></section>'
 '<section class="kk-sec" id="labels"><h2>Read the label</h2>'
 + checklist('Before you buy dairy or a milk substitute', [
     'Ingredients: look for words with <b>"phos"</b>: sodium phosphate, disodium phosphate, dipotassium phosphate, tricalcium phosphate, sodium hexametaphosphate, polyphosphates. These are phosphate additives.',
     'Ingredients: <b>potassium</b> salts (potassium citrate, potassium chloride) add potassium that may not show on the Nutrition Facts panel.',
     'Nutrition Facts: compare <b>sodium</b> per serving. Cheeses differ several-fold.',
     'Serving size: check it matches what you really pour or spread.',
     'Non-dairy milks: choose unsweetened, and versions with no phosphate in the ingredient list.']) +
 f'<p>In a 2025 laboratory study, plant milks with phosphate additives held far more phosphate than additive-free ones.{cite("lyles")} The ingredient list is the only place you can see the difference.</p>'
 '<p>See also: <a href="/guides/plant-milk-kidney-disease">Plant milk and kidney disease</a> and the <a href="/guides/ckd-label-scanner">Food Label Scanner</a>.</p></section>'
 '<section class="kk-sec" id="tips"><h2>How to fit dairy in</h2>'
 + steps('Practical swaps', [
     ('Keep portions small and planned', 'A splash of milk in coffee or ½ cup of yogurt fits more easily than a big glass of milk. Count dairy in your day like any other protein.'),
     ('Choose the lower-phosphorus forms', 'Per serving, the lowest dairy choices in the table are ' + '; '.join(f'{E(n.lower())} ({E(por)}, {p:,.0f} mg)' for p, n, por in _low) + '.'),
     ('Skip processed cheese', 'Use a small, measured amount of natural cheese instead of processed slices or spreads, which carry phosphate additives.'),
     ('Measure evaporated and condensed milk', 'Two tablespoons in a recipe is very different from half a can. Our recipes list the measured amount.'),
     ('Pick plant milks by label, not by name', 'An unsweetened plant milk with no phosphate additives is usually low in phosphorus; one with additives may not be.'),
 ]) +
 note('kid', 'On dialysis', 'You need more protein than before dialysis, so dairy can still have a place. Plan it with your dietitian against your phosphorus results and binder.') +
 note('warn', 'Potassium', 'Milk and yogurt carry potassium too. If your potassium runs high, check the potassium column, not only phosphorus.') +
 '</section><section class="kk-sec" id="faq"><h2>Quick answers</h2>' + faq([
     ('Is lactose-free milk lower in phosphorus?', 'No. Lactose-free milk has the lactose split, not the minerals removed. Treat it like regular milk.'),
     ('Is skim milk better for my kidneys?', 'Not for phosphorus or potassium: per cup, skim milk has a little more of both than whole milk (see the table). It is lower in saturated fat.'),
     ('Can I use dairy in Kidney Kitchen recipes?', 'Yes. Recipes that use milk, yogurt, cheese or evaporated milk count them on the Nutrition Facts label for your plate.'),
     ('Are carabao or goat milk better for my kidneys?', 'No. Per cup, both have as much or more phosphorus and potassium than cow’s milk (see the table), and carabao milk has more fat. Count them the same way.'),
     ('What about kesong puti?', 'It is one of the lower-phosphorus cheeses in the table, but it is salty, and the Philippine food table does not list its potassium. Keep to about 1 ounce (28 g), and choose one made from pasteurized milk.'),
 ]) + f'<p class="kk-small">Sources for general CKD eating advice: NIDDK.{cite("niddk")}</p></section></main>')
page('dairy', 'CKD-Friendly Dairy Choices: Milk, Yogurt, Cheese and Plant Milks | Kidney Kitchen',
     'Phosphorus, potassium, sodium and protein in milk, yogurt, cheese, evaporated milk and non-dairy milks per portion, phosphate additives to avoid, and how to fit dairy into a kidney diet.',
     'Kidney Kitchen: dairy choices for CKD', hero, main, PAGE_REFS)
DAIRY_LINK = '<a class="kk-btn alt" href="/kidney-kitchen/dairy">Dairy choices</a>'


# ═══════════════════════ Resource: before you start + eating out (William, Dec 20 2026) ═══════════════════════
# Wording carried over from the retired 7-day meal plan (git e5d8c8ed), adapted to the Kitchen. No grilling advice.
S['niddkpd'] = ('National Institute of Diabetes and Digestive and Kidney Diseases. (n.d.). <em>Eating &amp; nutrition for peritoneal dialysis</em>. U.S. Department of Health and Human Services.', 'https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/peritoneal-dialysis/eating-nutrition')
S['nkfdine'] = ('National Kidney Foundation. (n.d.). <em>Dining out with confidence on dialysis</em>.', 'https://www.kidney.org/kidney-topics/dining-out-confidence-dialysis')
S['nkfk'] = ('National Kidney Foundation. (n.d.). <em>Potassium and your CKD diet</em>.', 'https://www.kidney.org/kidney-topics/potassium-your-ckd-diet')
PAGE_REFS = ['niddk', 'niddkhd', 'niddkpd', 'nkfk', 'nkfdine', 'fsis']
hero = ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">' + crumbs('Before you start', mid=False) +
        '<div class="hero-tag">Kidney Kitchen · Resource</div><h1>Before you <em>start</em></h1>'
        '<p class="hero-sub">Who should check with their doctor or dietitian before cooking from Kidney Kitchen, the warning signs that need care right away, and how to eat well at a carinderia, a fiesta or work.</p>'
        '<div class="kk-ctas"><a class="kk-btn" href="/kidney-kitchen/#kk-pbar">Set up my kidney profile</a><a class="kk-btn alt" href="/kidney-kitchen/#recipes">Browse recipes</a></div>'
        '<div class="hero-meta"><span class="hero-published"><strong>Published</strong> December 20, 2026</span></div>'
        '</div>' + hero_fig('kk-hero', ALTS['kk-hero'], 1024, 1024) + '</div></div></section>')
main = ('<main class="container kk kkl">' + nav([('ask', 'Ask first'), ('urgent', 'Get care now'), ('away', 'Eating out'), ('faq', 'Quick answers')]) +
 '<section class="kk-sec" id="ask" style="margin-top:0"><h2>When to ask your doctor or dietitian first</h2>'
 '<p class="kk-lead">Kidney Kitchen recipes are written for adults with chronic kidney disease (CKD) who eat ordinary home meals. The labels use your kidney profile, but they cannot see your whole history. '
 f'Ask your doctor or dietitian before following them if you:{cite("niddk")}</p>'
 + bullets('warn', 'Check with your care team first if you', [
     'are a child or teenager with kidney disease',
     'are pregnant or breastfeeding',
     'have a kidney transplant',
     f'are on peritoneal dialysis (PD): the PD eating plan may be less strict about potassium and fluid than hemodialysis, but PD removes more protein, and the sugar in the dialysis solution adds calories{cite("niddkpd")}',
     'were told your potassium is very high, or were recently admitted for it',
     'are losing weight without trying or have a poor appetite',
     'have a fluid limit or a prescription for a low-protein diet']) +
 '<p>Bring your latest blood results. Ask how much rice, protein and fluid fits you, and whether you need to watch potassium or phosphorus. Then enter those details in <a href="/kidney-kitchen/#kk-pbar">your kidney profile</a> so the recipe labels match you.</p></section>'
 '<section class="kk-sec" id="urgent"><h2>Get care right away</h2>'
 + note('stop', 'Do not wait for your next visit', f'Seek care promptly if you have muscle weakness, a racing or irregular heartbeat, or swelling with shortness of breath. These can be signs of high potassium or too much fluid.{cite("nkfk", "niddkhd")}') +
 '<p>Read more: <a href="/guides/potassium-hyperkalemia-ckd">High potassium in CKD</a>.</p></section>'
 '<section class="kk-sec" id="away"><h2>Away from home: carinderia, fiestas and work</h2>'
 f'<p class="kk-lead">You can still eat out. Plan the meal before you order, and keep salt, potassium and fluid in mind.{cite("nkfdine")}</p>'
 + steps('Three common situations', [
     ('At a carinderia', 'Choose one main ulam with rice rather than several. It is easier to see what you are eating with steamed, boiled or ginisa (sautéed) dishes than with dishes swimming in sauce. Ask for less sabaw and sauce, and skip the extra patis, toyo and sawsawan. See <a href="/guides/meal-prep-fastfood-ckd#carinderia">choosing dishes at a carinderia</a>.'),
     ('At a fiesta', 'Put your main dish on the plate first, then add vegetables. If your fluids are limited, plan your drinks ahead, and remember that soup and ice count too. If you take a phosphate or potassium binder, bring it and take it with the meal as prescribed. See the <a href="/guides/surviving-fiestas-holidays-ckd#plate">guide to filling your plate at a fiesta</a>.'),
     ('At work', f'Pack the sawsawan separately and use only a little. Refrigerate cooked rice, chicken and fish right away if you will not eat them yet; if your baon is eaten cold, use an insulated bag with an ice pack. If you cannot keep it cold, it is safer to buy freshly cooked food at lunchtime.{cite("fsis")} If your fluids are limited, decide ahead how much you will drink during the workday.'),
 ]) +
 note('chef', 'Cook once, pack twice', 'Many Kidney Kitchen dishes keep well for baon. Cook a batch, cool it quickly, and pack single plates for the next two days. See <a href="/kidney-kitchen/learn-caregivers#batch">Batch prep for the week</a>.') +
 '</section><section class="kk-sec" id="faq"><h2>Quick answers</h2>' + faq([
     ('Can the whole family eat the same dishes?', 'Yes. Cook with less salt and let others in the household season their own plates at the table. Each recipe shows a family plate next to the pre-dialysis and dialysis plates.'),
     ('Do I still need to take my medicines?', 'Yes. Recipes do not replace your prescriptions. If you take a phosphate binder, ask when to take it with your meals.'),
     ('Can I use a salt substitute?', 'Ask first. Many salt substitutes contain potassium chloride, which can raise your potassium. Kidney Kitchen recipes use garlic, ginger, kalamansi, vinegar and herbs instead.'),
     ('How long can cooked food stay out?', f'Refrigerate it within two hours. Throw away cooked food left at room temperature for more than two hours.{cite("fsis")}'),
 ]) + '</section></main>')
page('before-you-start', 'Before You Start: When to Ask Your Doctor, and Eating Out with CKD | Kidney Kitchen',
     'Who should check with their doctor or dietitian before cooking for CKD, warning signs that need care right away, and practical tips for carinderias, fiestas and work.',
     'Kidney Kitchen: before you start', hero, main, PAGE_REFS)

# ═══════════════════════ Resource: rice swaps (William, Dec 21 2026: moved here from the Kitchen landing) ═══════════════════════
# Same numbers the recipe labels use: RICE_SWAPS (written by build_kitchen.py into kidney-kitchen-data.js) x the food table
# in assets/ckd-foods.js. One plate's rice: 158 g cooked, or the dry weight that makes it (56 g).
_kd = open('assets/kidney-kitchen-data.js', encoding='utf-8').read()
_kd = json.loads(_kd[_kd.index('window.RCMKitchenData=') + len('window.RCMKitchenData='):].rstrip().rstrip(';'))
RICE = _kd['riceSwaps']
_cf = open('assets/ckd-foods.js', encoding='utf-8').read()
_FD = {f['id']: f for f in json.loads(re.search(r'var F=(\[.*?\]);r\.', _cf, re.S).group(1))}
S['mext'] = ('Ministry of Education, Culture, Sports, Science and Technology, Japan. (2020). <em>Standard tables of food composition in Japan 2020</em> (8th rev. ed.).', 'https://www.mext.go.jp/a_menu/syokuhinseibun/mext_01110.html')
S['rouhani'] = ('Rouhani, M. H., Mortazavi Najafabadi, M., Surkan, P. J., Esmaillzadeh, A., Feizi, A., &amp; Azadbakht, L. (2018). The impact of oat (<em>Avena sativa</em>) consumption on biomarkers of renal function in patients with chronic kidney disease: A parallel randomized clinical trial. <em>Clinical Nutrition</em>, <em>37</em>(1), 78–84.', 'https://doi.org/10.1016/j.clnu.2016.11.022')
S['acgchia'] = ('American College of Gastroenterology. (2014, October 14). <em>Watch it grow: Esophageal impaction with chia seeds</em> (Abstract P643).', 'https://gi.org/journals-publications/acg-blog/watch-it-grow-esophageal-impaction-with-chia-seeds/')
_COOKED = 158; _DRY = round(_COOKED * 0.3562)
def _rs(x):
    g = _DRY if x['basis'] == 'dry' else _COOKED
    mix = [('rice_ck', _COOKED), (x['food'], x['add_g'])] if x['basis'] == 'mix' else [(x['food'], g)]
    return g, _sum(mix)
def _sum(mix):
    out = {}
    for n in ('kcal', 'carb', 'fiber', 'protein', 'potassium', 'phosphorus', 'sodium'):
        v = [_FD[f]['per100'].get(n) for f, _ in mix]
        out[n] = None if None in v else sum(a * w / 100 for a, (_, w) in zip(v, mix))
    return out
_, _W = _rs(RICE[0])
def _rbadge(x, v):
    if x['key'] == 'white': return '<span class="kk-fit info">Our default</span>'
    r = max(v['potassium'] / _W['potassium'], v['phosphorus'] / _W['phosphorus'])
    return ('<span class="kk-fit ok">Lower or similar K and P</span>' if r <= 1.25 else
            '<span class="kk-fit caution">Somewhat more K or P</span>' if r <= 2.2 else '<span class="kk-fit high">Much more K or P</span>')
def _rrows():
    out = []
    for x in sorted(RICE, key=lambda x: (x['key'] != 'white', _rs(x)[1]['potassium'] or 0)):
        g, v = _rs(x)
        out.append([f'<b>{E(x["name"])}</b><br>{_rbadge(x, v)}<br><span class="kk-small">{E(x["note"])}</span>',
                    f'{g} g cooked + {x["add_g"]} g chia' if x['basis'] == 'mix' else f'{g} g {"dry" if x["basis"] == "dry" else "cooked"}', _f(v['potassium']), _f(v['phosphorus']), _f(v['sodium']),
                    _f(v['kcal']), _f(v['carb']), _f1(v['fiber']), _f1(v['protein']), 'USDA' if x['src'] == 'USDA' else 'MEXT 2020'])
    return out
# Lugaw and arroz caldo: the grain in one bowl (40 g dry, as in the Kitchen arroz caldo), rice against plain rolled oats.
_PB = 40
def _prows():
    out = []
    for name, mix in [('White rice', [('rice_raw', _PB)]), ('Half rice, half oats', [('rice_raw', _PB / 2), ('oats', _PB / 2)]), ('Rolled oats', [('oats', _PB)])]:
        v = _sum(mix)
        out.append([f'<b>{name}</b>', f'{_PB} g dry', _f(v['potassium']), _f(v['phosphorus']), _f(v['kcal']), _f1(v['fiber']), _f1(v['protein'])])
    return out
PAGE_REFS = ['usda', 'mext', 'kdoqi', 'kdigo', 'niddk', 'rouhani', 'acgchia']
_lowk = [x['name'] for x in RICE if x['key'] != 'white' and max(_rs(x)[1]['potassium'] / _W['potassium'], _rs(x)[1]['phosphorus'] / _W['phosphorus']) <= 1.25]
hero = ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">' + crumbs('Rice swaps', mid=False) +
        '<div class="hero-tag">Kidney Kitchen · Resource</div><h1>Rice swaps for <em>CKD</em></h1>'
        f'<p class="hero-sub">White rice, brown, red and black rice, adlai, corn grits, quinoa, chia, barley, bulgur, buckwheat, millet, sorghum, couscous, cauliflower and konjac rice, side by side for one plate. Plus rolled oats for lugaw and arroz caldo.</p>'
        f'<div class="kk-chips"><span class="kk-chip">{len(RICE)} rices and grains</span><span class="kk-chip">Same numbers as the recipe labels</span><span class="kk-chip">No brands</span></div>'
        '<div class="hero-meta"><span class="hero-published"><strong>Published</strong> December 21, 2026</span></div>'
        '</div>' + hero_fig('kk-hero', ALTS['kk-hero'], 1024, 1024) + '</div></div></section>')
main = ('<main class="container kk kkl">' + nav([('why', 'Why swap'), ('compare', 'Compare'), ('porridge', 'Lugaw with oats'), ('use', 'Use it in a recipe'), ('cook', 'How to cook them'), ('faq', 'Quick answers')]) +
 '<section class="kk-sec" id="why" style="margin-top:0"><h2>Rice is the biggest part of the plate</h2>'
 '<p class="kk-lead">One cup of cooked rice is the base of most Filipino meals, so the grain you choose moves the whole plate. Whole grains bring more fiber, which helps blood sugar and the bowels, '
 'but they also carry more potassium and phosphorus than white rice. Whether that trade suits you depends on your blood tests, your stage of chronic kidney disease (CKD), diabetes and whether you are on dialysis.'
 f'{cite("kdoqi", "kdigo")}</p>'
 + facts([('White rice', 'Our default: the lowest potassium and phosphorus of the everyday grains'), ('Whole grains', 'More fiber, but often 2 to 5 times the potassium and phosphorus'),
           ('Low-calorie swaps', 'Konjac and cauliflower rice help blood sugar and weight, but can leave a dialysis meal short of energy')]) +
 '<p>Much of the phosphorus in whole grains is phytate, which the gut absorbs less than the phosphorus in meat or in additives. Their potassium, however, counts in full.</p></section>'
 '<section class="kk-sec" id="compare"><h2>Compare one plate of rice</h2>'
 f'<p class="kk-lead">Each row is one plate\'s rice: {_COOKED} g cooked, or {_DRY} g dry for grains counted dry (the dry rice that makes 1 cup of cooked white rice). '
 f'The tag compares potassium (K) and phosphorus (P) with white rice. Values from USDA FoodData Central (SR Legacy){cite("usda")} or the Japan food composition tables (MEXT 2020){cite("mext")}, the same tables the recipe labels use.</p>'
 + table(['Rice or grain', 'Portion', 'Potassium (mg)', 'Phosphorus (mg)', 'Sodium (mg)', 'Calories', 'Carbs (g)', 'Fiber (g)', 'Protein (g)', 'Table'], _rrows(), '', 'kkl-stack') +
 '<p class="kkl-cap">Plain grains cooked in water, no salt. "Not reported" means the food table has no value; we do not fill in a guess. Adlai has no Philippine record we could verify, and local adlai may differ.</p></section>'
 '<section class="kk-sec" id="porridge"><h2>Lugaw and arroz caldo with rolled oats</h2>'
 f'<p class="kk-lead">Plain rolled oats cook into a creamy savory porridge and bring more fiber and protein than white rice. This is the grain in one bowl of arroz caldo, before the other ingredients.{cite("usda")}</p>'
 + table(['Grain in the bowl', 'Portion', 'Potassium (mg)', 'Phosphorus (mg)', 'Calories', 'Fiber (g)', 'Protein (g)'], _prows(), '', 'kkl-stack') +
 '<p>Oats carry about 3 times the potassium and 3.5 times the phosphorus of the same weight of white rice. Much of that phosphorus is phytate, which the gut absorbs less. '
 f'In an 8-week randomized trial of 52 people with CKD, blood potassium did not rise in the group that ate 50 g of oats a day.{cite("rouhani")} It was a small, short study, and it does not settle the question for people on dialysis.</p>'
 + note('kid', 'Start half and half', 'Simmer half the rice as usual, then stir in the same dry weight of rolled oats for the last 10 minutes. This is for people not on dialysis. If your potassium or phosphorus runs high, ask your doctor or dietitian first.') +
 note('warn', 'On dialysis: white rice only', 'For lugaw and arroz caldo on dialysis, we recommend white rice only, not oats or half and half. Oats add potassium and phosphorus to the bowl.') +
 note('warn', 'Buy plain rolled oats', 'Flavored instant packets have added salt and sugar. Oats often share mills with wheat, so choose a pack labeled gluten-free if you avoid gluten.') +
 '<p><a class="kk-btn" href="/kidney-kitchen/arroz-caldo-manok">Arroz caldo with oats</a> <a class="kk-btn alt" href="/kidney-kitchen/lugaw-egg-toasted-garlic">Lugaw with oats</a></p></section>'
 '<section class="kk-sec" id="use"><h2>Use a swap in any recipe</h2>'
 + steps('On any recipe served with rice', [
     ('Open the recipe', 'Every recipe served with rice has a <b>Swap your rice</b> menu next to the rice buttons.'),
     ('Pick a swap', 'The Nutrition Facts label, the kidney check and My Kidney-fit Score update for your plate.'),
     ('It stays chosen', 'Your choice is saved on this device and carries to the ingredient list, the steps and the grocery list.'),
     ('Price', 'Costs stay priced as white rice, and the page says so: shelf prices for many of these grains are not in the government price lists.')]) +
 note('kid', 'Mix half and half', 'Half white rice and half brown or red rice halves the difference in potassium and phosphorus and still adds fiber. A good first step if you are not sure.') +
 note('warn', 'On dialysis or with high potassium or phosphorus', 'Ask your doctor or dietitian before switching to brown, red or black rice, quinoa, buckwheat, barley, sorghum, millet or cauliflower rice, or adding chia, every day.') +
 '<p><a class="kk-btn" href="/kidney-kitchen/#recipes">Browse recipes</a></p></section>'
 '<section class="kk-sec" id="cook"><h2>How to cook them</h2>'
 + cards([(E(x['name']), E(x['cook'])) for x in RICE], 'kkl-who kkl-cook') + '</section>'
 '<section class="kk-sec" id="faq"><h2>Quick answers</h2>' + faq([
     ('Is brown rice better for my kidneys?', 'Not for potassium or phosphorus: per plate it has about 2.5 times as much of both as white rice (see the table). It has more fiber. Whether it fits depends on your blood tests.'),
     ('Which swaps are lower or similar to white rice in potassium and phosphorus?', ('In our tables: ' + ', '.join(E(n.lower()) for n in _lowk) + '. Check the tag in the table.') if _lowk else 'None of the swaps in our tables; white rice stays the lowest.'),
     ('Is quinoa good for CKD?', 'It has more protein and fiber than white rice, but one plate has about 5 times the potassium and 3.5 times the phosphorus. It can fit before dialysis if your blood tests are in range. On dialysis or with high potassium, keep it small or mix it into white rice.'),
     ('How do I use chia safely?', f'Soak it first until it turns to gel, and never swallow it dry: dry chia swells and has blocked the food pipe.{cite("acgchia")} Skip it if you have trouble swallowing. One tablespoon in a plate of rice is enough, and the soaking water counts toward a fluid limit.'),
     ('Is konjac rice a good everyday swap?', 'It is almost all water and fiber, so it helps blood sugar and weight. On dialysis or with a poor appetite, a plate of konjac rice can leave the meal short of calories. Check the pack for sodium.'),
     ('Does rinsing or soaking rice lower its potassium?', 'Soaking and boiling in plenty of water lowers potassium in root crops (Track 1). We have no measured values for rice cooked that way, so our labels count rice as cooked normally.'),
     ('Why is pirurutong not listed?', 'It is a glutinous black rice, different from the black rice in our table, and we have no verified values for it yet.'),
 ]) + f'<p class="kk-small">General CKD eating advice: NIDDK.{cite("niddk")}</p></section></main>')
page('rice-swaps', 'Rice Swaps for CKD: Quinoa, Brown, Adlai, Oats and More | Kidney Kitchen',
     f'Potassium, phosphorus, sodium, calories and fiber in one plate of white rice and {len(RICE) - 1} swaps, from brown rice and adlai to quinoa, chia and konjac rice, plus rolled oats for lugaw.',
     'Kidney Kitchen: rice swaps for CKD', hero, main, PAGE_REFS)

# ═══════════════════════ Resource: fruits and fruit juices (William, Dec 21 2026; other drinks moved to /beverages Dec 22 2026, URL kept) ═══════════════════════
# Every number: USDA SR Legacy (sr_extract.csv / sr_extra.csv) by fdc_id x a USDA portion weight (sr_portions.csv).
# Potassium flag: NKF "high-potassium" = 200 mg or more per serving (½ cup unless noted). Blanks stay "not reported". No brands.
_SX = {r['fdc_id']: r for r in _csv.DictReader(open('tools/nutrition/usda/sr_extra.csv', encoding='utf-8'))}
def _x(fid, k, g):
    v = _SX.get(fid, {}).get(k, '')
    return None if v == '' else float(v) * g / 100
S['tsai'] = ('Tsai, M.-H., Chang, W.-N., Lui, C.-C., Chung, K.-J., Hsu, K.-T., Huang, C.-R., Lu, C.-H., &amp; Chuang, Y.-C. (2005). Status epilepticus induced by star fruit intoxication in patients with chronic renal disease. <em>Seizure</em>, <em>14</em>(7), 521–525.', 'https://doi.org/10.1016/j.seizure.2005.08.004')
S['bakul'] = ('Bakul, G., Unni, V. N., Seethaleksmy, N. V., Mathew, A., Rajesh, R., Kurien, G., Rajesh, J., Jayaraj, P. M., Kishore, D. S., &amp; Jose, P. P. (2013). Acute oxalate nephropathy due to \'Averrhoa bilimbi\' fruit juice ingestion. <em>Indian Journal of Nephrology</em>, <em>23</em>(4), 297–300.', 'https://doi.org/10.4103/0971-4065.114481')
S['egashira'] = ('Egashira, K., Fukuda, E., Onga, T., Yogi, Y., Matsuya, F., Koyabu, N., Ohtani, H., &amp; Sawada, Y. (2003). Pomelo-induced increase in the blood level of tacrolimus in a renal transplant patient. <em>Transplantation</em>, <em>75</em>(7), 1057.', 'https://doi.org/10.1097/01.TP.0000058545.35041.BE')
S['rees'] = ('Rees, R., Barnett, J., Marks, D., &amp; George, M. (2012). Coconut water-induced hyperkalaemia. <em>British Journal of Hospital Medicine</em>, <em>73</em>(9), 534.', 'https://doi.org/10.12968/hmed.2012.73.9.534')
S['hemachandra'] = ('Hemachandra, K. H. D. T., Chandimal Dayasiri, M. B. K., &amp; Kannangara, T. (2018). Acute ascending flaccid paralysis secondary to multiple trigger factor induced hyperkalemia. <em>Case Reports in Neurological Medicine</em>, <em>2018</em>, 6360381.', 'https://doi.org/10.1155/2018/6360381')
S['ada25'] = ('American Diabetes Association Professional Practice Committee. (2025). 5. Facilitating positive health behaviors and well-being to improve health outcomes: Standards of care in diabetes—2025. <em>Diabetes Care</em>, <em>48</em>(Suppl. 1), S86–S127.', 'https://doi.org/10.2337/dc25-S005')
# (fdc_id, name, portion text, grams, group, note)
FRUITS = [
 ('173944', 'Banana (lakatan, latundan)', '½ medium', 59, 'fresh', ''),
 ('169131', 'Saba, cooked', '½ cup', 69.5, 'fresh', 'USDA record for baked ripe plantain, the closest match to cooked saba.'),
 ('169910', 'Mango, ripe', '½ cup pieces', 82.5, 'fresh', 'Carabao mango is not analyzed separately in USDA.'),
 ('169926', 'Papaya, ripe', '½ cup', 72.5, 'fresh', ''),
 ('169124', 'Pineapple', '½ cup chunks', 82.5, 'fresh', ''),
 ('167765', 'Watermelon', '½ cup diced', 76, 'fresh', 'Mostly water: count a big serving toward a fluid limit.'),
 ('171688', 'Apple, with skin', '½ cup chopped', 62.5, 'fresh', ''),
 ('167776', 'Pear', '½ cup sliced', 70, 'fresh', ''),
 ('174683', 'Grapes', '½ cup', 75.5, 'fresh', ''),
 ('169097', 'Orange', '1 medium', 131, 'fresh', ''),
 ('167754', 'Pomelo (suha)', '½ cup sections', 95, 'fresh', 'Kidney transplant: see the warning below.'),
 ('173044', 'Guava (bayabas)', '1 fruit', 55, 'fresh', ''),
 ('169086', 'Lychee', '½ cup', 95, 'fresh', ''),
 ('169089', 'Longan', '10 fruits', 32, 'fresh', ''),
 ('174687', 'Jackfruit (langka), ripe', '½ cup sliced', 82.5, 'fresh', ''),
 ('168192', 'Durian', '½ cup', 121.5, 'fresh', ''),
 ('171705', 'Avocado', '¼ fruit', 50.25, 'fresh', ''),
 ('167759', 'Chico (sapodilla)', '½ cup pulp', 120.5, 'fresh', ''),
 ('168175', 'Atis (sugar-apple)', '½ cup pulp', 125, 'fresh', ''),
 ('167761', 'Guyabano (soursop)', '½ cup pulp', 112.5, 'fresh', ''),
 ('168150', 'Duhat (java plum)', '½ cup', 67.5, 'fresh', ''),
 ('169092', 'Cantaloupe', '½ cup cubes', 80, 'fresh', ''),
 ('169911', 'Honeydew melon', '½ cup diced', 85, 'fresh', ''),
 ('167762', 'Strawberries', '½ cup halves', 76, 'fresh', ''),
 ('168153', 'Kiwi', '1 fruit', 69, 'fresh', ''),
 ('169105', 'Mandarin orange (dalanghita)', '1 small', 76, 'fresh', 'USDA tangerine (mandarin) record; local dalanghita is not analyzed separately.'),
 ('169108', 'Passion fruit', '2 fruits, pulp', 36, 'fresh', ''),
 ('169134', 'Pomegranate (granada)', '½ cup arils', 87, 'fresh', ''),
 ('169913', 'Mulberries', '½ cup', 70, 'fresh', ''),
 ('171711', 'Blueberries', '½ cup', 74, 'fresh', ''),
 ('168178', 'Fruit cocktail, canned, drained', '½ cup', 107, 'other', 'Drain the syrup: the liquid holds potassium and sugar.'),
 ('170169', 'Coconut meat (buko), fresh', '½ cup shredded', 40, 'other', ''),
 ('171714', 'Rimas (breadfruit)', '½ cup', 110, 'other', 'USDA raw value; rimas is usually cooked as a vegetable or in ginataan.'),
 ('167763', 'Tamarind (sampalok) pulp', '¼ cup', 30, 'other', 'In sinigang the broth holds part of it; as candy, mostly sugar.'),
 ('171726', 'Dates, dried', '3 dates', 21.3, 'other', ''),
 ('168165', 'Raisins', '1 small box (43 g)', 43, 'other', ''),
]
JUICES = [
 ('169098', 'Orange juice', '1 cup', 248, 'juice', ''),
 ('167753', 'Prune juice', '1 cup', 256, 'juice', ''),
 ('169110', 'Passion fruit juice', '1 cup', 247, 'juice', ''),
 ('168187', 'Pineapple juice', '1 cup', 250, 'juice', ''),
 ('173042', 'Grape juice', '1 cup', 253, 'juice', ''),
 ('167771', 'Apple juice', '1 cup', 248, 'juice', ''),
 ('167785', 'Mango nectar', '1 cup', 251, 'juice', ''),
 ('170545', 'Tomato juice, no salt added', '1 cup', 243, 'juice', ''),
 ('170458', 'Tomato juice, salted', '1 cup', 243, 'juice', ''),
 ('170063', 'Vegetable juice', '1 cup', 253, 'juice', ''),
 ('170174', 'Coconut water, fresh (buko juice)', '1 cup', 240, 'coco', 'A whole young coconut yields about 206 g. See the warning below.'),
 ('174831', 'Coconut water, packaged, unsweetened', '1 cup', 245, 'coco', 'Brands differ; check the label for potassium.'),
]
PAGE_REFS = ['usda', 'nkfk', 'kdoqi', 'tsai', 'bakul', 'egashira', 'rees', 'hemachandra', 'niddkhd', 'ada25']
def _kflag(k):
    return '' if k is None or k < 200 else '<br><span class="kk-fit high">200 mg or more</span>'
def _frows(grp):
    out = []
    for fid, nm, por, g, gr, nt in sorted((r for r in FRUITS if r[4] == grp), key=lambda r: _v(r[0], 'potassium_mg', r[3]) or 0):
        k = _v(fid, 'potassium_mg', g)
        out.append([f'<b id="f-{fid}">{E(nm)}</b>' + (f'<br><span class="kk-small">{E(nt)}</span>' if nt else ''), E(por), _f(k) + _kflag(k),
                    _f(_v(fid, 'phosphorus_mg', g)), _f1(_x(fid, 'sugar_g', g)), _f1(_x(fid, 'fiber_g', g))])
    return out
def _drows(grp):
    out = []
    for fid, nm, por, g, gr, nt in [r for r in JUICES if r[4] == grp]:
        k = _v(fid, 'potassium_mg', g)
        out.append([f'<b>{E(nm)}</b>' + (f'<br><span class="kk-small">{E(nt)}</span>' if nt else ''), E(por), _f(k) + _kflag(k),
                    _f(_v(fid, 'phosphorus_mg', g)), _f(_v(fid, 'sodium_mg', g)), _f1(_x(fid, 'sugar_g', g)), _f(_v(fid, 'water_g', g))])
    return out
_fh = ['Fruit', 'Portion', 'Potassium (mg)', 'Phosphorus (mg)', 'Sugars (g)', 'Fiber (g)']
_dh = ['Juice', 'Portion', 'Potassium (mg)', 'Phosphorus (mg)', 'Sodium (mg)', 'Sugars (g)', 'Fluid (mL)']
_fl = [n for f, n, p, g, gr, _ in FRUITS if gr == 'fresh' and (_v(f, 'potassium_mg', g) or 999) < 150]
_fh_hi = [n for f, n, p, g, gr, _ in FRUITS if gr == 'fresh' and (_v(f, 'potassium_mg', g) or 0) >= 200]
# ── Philippine fruit seasons (William, Dec 21 2026: his lists "Regular and seasonal fruits in the Philippines", as he wrote them).
# Lists and peak months are William's; the kidney tag on each fruit comes from the FRUITS table above (same USDA portion values).
# Keys: a FRUITS fdc_id (links to its table row), 'never' (star fruit, kamias), or None (not in our food table yet).
_MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
SEASON_YEAR = [('Banana (Saging Lakatan)', '173944'), ('Banana (Saging Latundan)', '173944'), ('Banana (Saging Saba)', '169131'),
    ('Banana (Cavendish)', '173944'), ('Papaya', '169926'), ('Pineapple (Pinya)', '169124'), ('Coconut (Niyog)', None),
    ('Young coconut (Buko)', '170169'), ('Calamansi (Kalamansi)', None), ('Guava (Bayabas)', '173044'), ('Watermelon (Pakwan)', '167765'),
    ('Melon', '169092'), ('Jackfruit (Langka)', '174687'), ('Pomelo (Suha)', '167754'), ('Mango (Mangga)', '169910')]
# (name, first peak month, last peak month, key); months 1-12, a span may cross the new year
SEASON_PEAK = [('Strawberry (Presas)', 12, 4, '167762'), ('Star apple (Kaimito)', 1, 4, None), ('Tamarind (Sampalok)', 1, 4, '167763'),
    ('Watermelon (Pakwan)', 2, 5, '167765'), ('Melon', 2, 5, '169092'), ('Mango (Mangga)', 3, 6, '169910'),
    ('Java plum (Duhat)', 4, 6, '168150'), ('Manila tamarind (Kamachile)', 4, 6, None), ('Cashew fruit (Kasoy)', 4, 6, None),
    ('Spanish plum (Siniguelas)', 4, 6, None), ('Santol', 6, 9, None), ('Avocado (Abokado)', 6, 9, '171705'),
    ('Sugar apple (Atis)', 7, 9, '168175'), ('Rambutan', 7, 10, None), ('Mangosteen', 8, 10, None), ('Durian', 8, 10, '168192'),
    ('Lanzones (Lansones)', 8, 11, None), ('Marang', 8, 11, None), ('Mandarin orange (Dalanghita)', 11, 2, '169105')]
SEASON_LOCAL = [('Guyabano (Soursop)', '167761'), ('Chico (Sapodilla)', '167759'), ('Balimbing (Star fruit)', 'never'),
    ('Kamias (Bilimbi)', 'never'), ('Makopa (Wax apple)', None), ('Aratilis (Jamaican cherry)', None), ('Bignay', None), ('Lipote', None),
    ('Mabolo (Velvet apple)', None), ('Rimas (Breadfruit)', '171714'), ('Indian mango', None), ('Dragon fruit', None),
    ('Passion fruit', '169108'), ('Mulberry', '169913'), ('Cacao fruit', None), ('Pomegranate (Granada)', '169134'), ('Batwan', None),
    ('Yambo (Rose apple)', None), ('Tiesa (Canistel)', None)]
SEASON_IMPORT = [('Red apple', '171688'), ('Green apple', '171688'), ('Pear', '167776'), ('Grapes', '174683'), ('Orange', '169097'),
    ('Lemon', None), ('Kiwi', '168153'), ('Blueberries', '171711'), ('Mandarin orange', '169105')]
# Quick calendar: William's short names; quarters derived from his peak months (he OK'd matching them, Dec 21 2026)
_QSHORT = {'Strawberry (Presas)': 'Strawberry', 'Star apple (Kaimito)': 'Kaimito', 'Tamarind (Sampalok)': 'Sampalok',
    'Watermelon (Pakwan)': 'Pakwan', 'Melon': 'Melon', 'Mango (Mangga)': 'Mango', 'Java plum (Duhat)': 'Duhat',
    'Manila tamarind (Kamachile)': 'Kamachile', 'Cashew fruit (Kasoy)': 'Kasoy', 'Spanish plum (Siniguelas)': 'Siniguelas',
    'Santol': 'Santol', 'Avocado (Abokado)': 'Avocado', 'Sugar apple (Atis)': 'Atis', 'Rambutan': 'Rambutan',
    'Mangosteen': 'Mangosteen', 'Durian': 'Durian', 'Lanzones (Lansones)': 'Lanzones', 'Marang': 'Marang',
    'Mandarin orange (Dalanghita)': 'Dalanghita'}
def _qtr_list():
    out = []
    for q, (a, b) in [('January to March', (1, 3)), ('April to June', (4, 6)), ('July to September', (7, 9)), ('October to December', (10, 12))]:
        out.append((q, [_QSHORT[nm] for nm, s_, e_, _ in SEASON_PEAK if any(a <= m <= b for m in _months(s_, e_))]))
    return out
_QKEY = {'Strawberry': '167762', 'Kaimito': None, 'Dalanghita': '169105', 'Sampalok': '167763', 'Mango': '169910', 'Pakwan': '167765',
         'Melon': '169092', 'Duhat': '168150', 'Siniguelas': None, 'Kasoy': None, 'Kamachile': None, 'Avocado': '171705', 'Santol': None,
         'Atis': '168175', 'Rambutan': None, 'Mangosteen': None, 'Durian': '168192', 'Lanzones': None, 'Marang': None}
_FBY = {r[0]: r for r in FRUITS}
def _months(a, b):
    return [((a - 1 + i) % 12) + 1 for i in range(((b - a) % 12) + 1)]
def _span(a, b):
    return f'{_MON[a - 1]} to {_MON[b - 1]}'
def _ktag(key):
    """Kidney tag for one fruit: potassium per USDA portion from the table above, or a warning, or 'not in our table'."""
    if key == 'never':
        return '<a class="kks-t never" href="#never">Never with CKD</a>'
    if key is None:
        return '<span class="kks-t none">Not in our food table yet</span>'
    fid, nm, por, g, gr, nt = _FBY[key]
    k = _v(fid, 'potassium_mg', g)
    hi = k is not None and k >= 200
    t = f'<a class="kks-t {"hi" if hi else "lo"}" href="#f-{fid}">Potassium {_f(k)} mg, {E(por)}</a>'
    if fid == '167754':
        t += '<a class="kks-t warn" href="#never">Kidney transplant: avoid</a>'
    return t
def _chips(items, extra=None):
    out = []
    for nm, key in items:
        x = extra(nm) if extra else ''
        out.append(f'<div class="kks-f"><b>{E(nm)}</b>{x}<span class="kks-tags">{_ktag(key)}</span></div>')
    return '<div class="kks-grid">' + ''.join(out) + '</div>'
_PEAKBY = {nm: (a, b) for nm, a, b, _ in SEASON_PEAK}
def _yr_extra(nm):
    return f'<span class="kks-pk">Peak {_span(*_PEAKBY[nm])}</span>' if nm in _PEAKBY else ''
def _season_bar():
    rows = []
    for nm, a, b, key in SEASON_PEAK:
        on = set(_months(a, b))
        cells = ''.join(f'<i{" class=\"on\"" if m in on else ""}>{_MON[m - 1][0]}</i>' for m in range(1, 13))
        rows.append(f'<div class="kks-row"><span class="kks-n"><b>{E(nm)}</b><small>{_span(a, b)}</small></span>'
                    f'<span class="kks-bar" aria-hidden="true">{cells}</span><span class="kks-tags">{_ktag(key)}</span></div>')
    return '<div class="kks-cal">' + ''.join(rows) + '</div>'
def _quarters():
    out = []
    for q, names in _qtr_list():
        lis = ''.join(f'<span class="kks-qf{" hi" if _QKEY[n] and (_v(_QKEY[n], "potassium_mg", _FBY[_QKEY[n]][3]) or 0) >= 200 else ""}">{E(n)}</span>' for n in names)
        out.append(f'<div class="kks-q"><h4>{q}</h4><div class="kks-qfs">{lis}</div></div>')
    return '<div class="kks-qs">' + ''.join(out) + '</div>'
SEASONS_HTML = ('<section class="kk-sec" id="seasons"><h2>Philippine fruits by season</h2>'
 '<p class="kk-lead">Fruit in season is fresher and usually cheaper. With CKD, the question is still which fruit and how much, so each fruit below shows its potassium for one serving from the table above. Tap it to see the full row.</p>'
 '<p class="kks-key"><span class="kks-t lo">Under 200 mg</span> <span class="kks-t hi">200 mg or more</span> <span class="kks-t never">Never with CKD</span> <span class="kks-t none">Not in our food table yet</span></p>'
 '<h3>Quick seasonal calendar</h3>' + _quarters() +
 '<p class="kkl-cap">Fruits highlighted like the “200 mg or more” key above have 200 mg of potassium or more per serving in our table.</p>'
 '<h3>Seasonal fruits and their peak months</h3>' + _season_bar() +
 '<h3>Available year-round</h3>' + _chips(SEASON_YEAR, _yr_extra) +
 '<h3>Other locally grown fruits</h3>' + _chips(SEASON_LOCAL) +
 '<h3>Common imported fruits</h3>' + _chips(SEASON_IMPORT, lambda n: '<span class="kks-pk">Also grown locally as dalanghita</span>' if n == 'Mandarin orange' else '') +
 '<p class="kkl-cap">Peak months are typical and shift by region, weather and year; many fruits are sold outside their peak too. Watermelon, melon and mango are sold all year but peak in the months shown.</p>'
 '</section>')

hero = ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">' + crumbs('Fruits and fruit juices', mid=False) +
        '<div class="hero-tag">Kidney Kitchen · Resource</div><h1>Fruits and fruit juices for <em>CKD</em></h1>'
        '<p class="hero-sub">Filipino and imported fruits, fruit juices and coconut water, side by side: potassium, phosphorus, sugar and fluid per usual portion, the fruits to never eat, what is in season, and what to check on the label.</p>'
        f'<div class="kk-chips"><span class="kk-chip">Pre-dialysis and dialysis</span><span class="kk-chip">{len(FRUITS)} fruits, {len(JUICES)} juices, USDA values</span><span class="kk-chip">No brands</span></div>'
        '<div class="hero-meta"><span class="hero-published"><strong>Published</strong> December 21, 2026</span></div>'
        '</div>' + hero_fig('kk-hero', ALTS['kk-hero'], 1024, 1024) + '</div></div></section>')
main = ('<main class="container kk kkl">' + nav([('never', 'Never eat'), ('fruits', 'Fruits'), ('seasons', 'In season'), ('drinks', 'Juices'), ('labels', 'Read the label'), ('tips', 'How to fit them in'), ('faq', 'Quick answers')]) +
 '<section class="kk-sec" id="never" style="margin-top:0"><h2>First: three fruits to avoid</h2>'
 + note('stop', 'Balimbing (star fruit) and kamias: never, with any stage of CKD',
        f'Star fruit carries a toxin that weak kidneys cannot clear. In a review of 53 people with kidney disease who ate it, 16 had seizures, and most of those with seizures died.{cite("tsai")} '
        f'Kamias (bilimbi) is the same plant family and is very high in oxalate: in one report, 10 people developed kidney failure after drinking concentrated kamias juice, and 7 needed dialysis.{cite("bakul")} Kidney Kitchen never uses either, not even in sinigang.')
 + note('warn', 'Pomelo (suha) and grapefruit with a kidney transplant',
        f'Pomelo raised the blood level of tacrolimus in a kidney transplant patient. If you take tacrolimus or cyclosporine, avoid pomelo and grapefruit unless your transplant team says otherwise.{cite("egashira")}')
 + '</section>'
 '<section class="kk-sec" id="fruits"><h2>Fruits, by potassium</h2>'
 f'<p class="kk-lead">A serving of fruit is ½ cup unless noted. The National Kidney Foundation counts a food as high in potassium when one serving has 200 mg or more.{cite("nkfk")} '
 f'Values are for the portion shown, from USDA FoodData Central (SR Legacy),{cite("usda")} lowest potassium first. Real fruit varies by variety, ripeness and size.</p>'
 + '<h3>Fresh fruits</h3>' + table(_fh, _frows('fresh'), '', 'kkl-stack kkl-cells')
 + '<h3>Canned, dried and other</h3>' + table(_fh, _frows('other'), '', 'kkl-stack kkl-cells') +
 '<p class="kkl-cap">"Not reported" means USDA has no value for that nutrient in this food; we do not fill in a guess. Calamansi, kaimito, lanzones, santol, rambutan, mangosteen, marang, siniguelas, makopa and several other local fruits in the season lists below are not in our food table yet.</p></section>' + SEASONS_HTML +
 '<section class="kk-sec" id="drinks"><h2>Fruit juices and coconut water</h2>'
 f'<p class="kk-lead">Every drink counts toward a fluid limit. Fluid is the water in the portion, in mL.{cite("niddkhd")} Values from USDA FoodData Central (SR Legacy).{cite("usda")}</p>'
 '<p>Looking for tea, coffee, milk tea, soft drinks or alcohol? See <a href="/kidney-kitchen/beverages">Tea, coffee and other drinks</a>.</p>'
 + '<h3>Juices</h3>' + table(_dh, _drows('juice'), '', 'kkl-stack kkl-cells')
 + '<h3>Coconut water</h3>' + table(_dh, _drows('coco'), '', 'kkl-stack kkl-cells')
 + note('warn', 'Coconut water is not a safe "kidney cleanser"',
        f'Buko juice is high in potassium. Large amounts have caused dangerous high potassium, including paralysis in an older man who drank it daily while taking losartan and spironolactone.{cite("rees", "hemachandra")} '
        'If you have CKD, are on dialysis, or take medicines that raise potassium, ask your doctor before drinking it.')
 + f'<p>Juice raises blood sugar quickly, even with no sugar added. The American Diabetes Association advises water over sugar-sweetened drinks, including juices.{cite("ada25")}</p></section>'
 '<section class="kk-sec" id="labels"><h2>Read the label</h2>'
 + checklist('Before you buy a juice or canned fruit', [
     'Ingredients: words with <b>"phos"</b> (phosphoric acid, sodium phosphate, tricalcium phosphate, dipotassium phosphate) are phosphate additives.',
     'Ingredients: <b>potassium</b> salts (potassium citrate, potassium chloride, potassium sorbate, acesulfame potassium) add potassium that may not show on the Nutrition Facts panel.',
     'Nutrition Facts: <b>sodium</b>. Vegetable and tomato juices can be salty.',
     'Nutrition Facts: <b>sugars</b> per serving, and the serving size against what you really pour.',
     'Canned fruit: choose fruit in juice or light syrup, and drain it.']) +
 '<p>See also the <a href="/guides/ckd-label-scanner">Food Label Scanner</a> and <a href="/kidney-kitchen/learn-basics">Track 1: phosphate additives on labels</a>.</p></section>'
 '<section class="kk-sec" id="tips"><h2>How to fit fruit and juice in</h2>'
 + steps('Practical swaps', [
     ('Pick the lower-potassium fruits most days', 'In our table, the lowest per serving are ' + ', '.join(E(n.lower()) for n in _fl[:6]) + '.'),
     ('Keep high-potassium fruits small and occasional', 'Fruits with 200 mg or more per serving in our table include ' + ', '.join(E(n.lower()) for n in _fh_hi[:8]) + '. A smaller piece, and not every day, if your potassium runs high.'),
     ('Eat the fruit, skip the juice', 'A glass of juice packs the potassium and sugar of several fruits without the fiber, and counts as fluid.'),
     ('Drain canned fruit', f'The syrup or juice holds potassium and sugar.{cite("nkfk")}'),
     ('Quench thirst with less', 'Small cups, ice chips counted as fluid, a slice of lemon or calamansi in water, and less salt in food, which drives thirst.'),
 ]) +
 note('kid', 'Your potassium decides', f'KDOQI 2020 advises adjusting potassium in the diet to keep your own blood level in range, so the right amount of fruit depends on your blood tests.{cite("kdoqi")} If your potassium is normal, fruit is a healthy part of the day.') +
 '</section><section class="kk-sec" id="faq"><h2>Quick answers</h2>' + faq([
     ('Is fruit bad for the kidneys?', 'No. Most fruit is good food. With CKD, the question is which fruit and how much, depending on your potassium level and whether you are on dialysis.'),
     ('Can I eat banana?', 'Banana is high in potassium per serving. If your potassium is high, choose a lower-potassium fruit or a small piece occasionally, as your care team advises.'),
     ('Is buko juice good for kidney stones or "cleansing"?', 'There is no proof that it cleanses the kidneys, and it is high in potassium. With CKD, ask your doctor first.'),
 ]) + '</section></main>')
page('fruits-drinks', 'Fruits and Fruit Juices for CKD: Potassium, Sugar and Fluid | Kidney Kitchen',
     'Potassium, phosphorus, sugar and fluid in Filipino and imported fruits, fruit juices and coconut water per portion, plus star fruit, kamias and pomelo warnings, a Philippine fruit season calendar and label tips.',
     'Kidney Kitchen: fruits and fruit juices for CKD', hero, main, PAGE_REFS)

# ═══════════════════════ Resource: tea, coffee and other drinks (William, Dec 22 2026, voice: teas good and not good for the
# kidneys, coffee, milk tea, caffeine with polycystic kidney disease and uncontrolled blood pressure, alcohol at occasions) ═══════════════════════
# Nutrients: USDA SR Legacy by fdc_id x a USDA portion weight. CAF/ALC (per 100 g) were read from each food's FoodData Central
# page on Dec 22 2026, because sr_extract.csv has no caffeine or alcohol; potassium and phosphorus on those pages matched the csv.
# Shop coffee and milk tea: Hong Kong Centre for Food Safety lab surveys. No brands. Blanks stay "not reported".
CAF = {'171890': 40, '174130': 26, '171891': 212, '171889': 1, '173227': 20, '171917': 12, '174120': 16, '173232': 0, '174156': 0, '171946': 0,
       '174852': 9, '175099': 12, '174821': 38, '174123': 2, '171888': 9, '174128': 5, '171880': 28}
ALC = {'168746': 3.9, '168749': 3.1, '171906': 7.7, '173190': 10.6, '174837': 10.3, '173176': 15.3, '174815': 33.4}
S['nkfcoffee'] = ('National Kidney Foundation. (n.d.). <em>Coffee and kidney disease: Is it safe?</em>', 'https://www.kidney.org/news-stories/coffee-and-kidney-disease-it-safe')
S['nkfherb'] = ('National Kidney Foundation. (2025). <em>Herbal supplements and kidney disease</em> (last updated September 5, 2025).', 'https://www.kidney.org/kidney-topics/herbal-supplements-and-kidney-disease')
S['nkftx'] = ('National Kidney Foundation. (n.d.). <em>Diet after kidney transplant</em>.', 'https://www.kidney.org/kidney-topics/diet-after-kidney-transplant')
S['nkfalc'] = ('National Kidney Foundation. (n.d.). <em>Alcohol and your kidneys</em>.', 'https://www.kidney.org/kidney-topics/alcohol-and-your-kidneys')
S['kdigopkd'] = ('Kidney Disease: Improving Global Outcomes (KDIGO) ADPKD Work Group. (2025). KDIGO 2025 clinical practice guideline for the evaluation, management, and treatment of autosomal dominant polycystic kidney disease (ADPKD). <em>Kidney International</em>, <em>107</em>(2S), S1–S239.', 'https://kdigo.org/wp-content/uploads/2025/01/KDIGO-2025-ADPKD-Guideline.pdf')
S['girardat'] = ('Girardat-Rotar, L., Puhan, M. A., Braun, J., &amp; Serra, A. L. (2018). Long-term effect of coffee consumption on autosomal dominant polycystic kidneys disease progression: Results from the Suisse ADPKD, a prospective longitudinal cohort study. <em>Journal of Nephrology</em>, <em>31</em>(1), 87–94.', 'https://doi.org/10.1007/s40620-017-0396-8')
S['mckenzie'] = ('McKenzie, K. A., El Ters, M., Torres, V. E., Harris, P. C., Chapman, A. B., Mrug, M., Rahbari-Oskoui, F. F., Bae, K. T., Landsittel, D. P., Bennett, W. M., Yu, A. S. L., &amp; Mahnken, J. D. (2018). Relationship between caffeine intake and autosomal dominant polycystic kidney disease progression: A retrospective analysis using the CRISP cohort. <em>BMC Nephrology</em>, <em>19</em>, 378.', 'https://doi.org/10.1186/s12882-018-1182-0')
S['belibi'] = ('Belibi, F. A., Wallace, D. P., Yamaguchi, T., Christensen, M., Reif, G., &amp; Grantham, J. J. (2002). The effect of caffeine on renal epithelial cells from patients with autosomal dominant polycystic kidney disease. <em>Journal of the American Society of Nephrology</em>, <em>13</em>(11), 2723–2729.', 'https://pubmed.ncbi.nlm.nih.gov/12397042/')
S['aha25'] = ('Jones, D. W., et al. (2025). 2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM guideline for the prevention, detection, evaluation and management of high blood pressure in adults. <em>Circulation</em>, <em>152</em>(11), e114–e218.', 'https://doi.org/10.1161/CIR.0000000000001356')
S['teramoto'] = ('Teramoto, M., Yamagishi, K., Muraki, I., Tamakoshi, A., &amp; Iso, H. (2023). Coffee and green tea consumption and cardiovascular disease mortality among people with and without hypertension. <em>Journal of the American Heart Association</em>, <em>12</em>(2), e026477.', 'https://doi.org/10.1161/JAHA.122.026477')
S['hkcaf'] = ('Centre for Food Safety, Hong Kong. (2013). <em>Caffeine content in coffee and milk tea prepared in local food premises</em>.', 'https://www.cfs.gov.hk/english/programme/programme_rafs/programme_rafs_fci_01_04.html')
S['hksugar'] = ('Centre for Food Safety, Hong Kong. (2019). <em>Sugar and energy in tea-based beverages</em>.', 'https://www.cfs.gov.hk/english/programme/programme_rafs/files/Sugar_and_energy_in_tea_based_beverages.pdf')
S['syed'] = ('Syed, F., Mena-Gutierrez, A., &amp; Ghaffar, U. (2015). A case of iced-tea nephropathy. <em>The New England Journal of Medicine</em>, <em>372</em>(14), 1377–1378.', 'https://doi.org/10.1056/NEJMc1414481')
S['ellis'] = ('Ellis, L. R., Zulfiqar, S., Holmes, M., Marshall, L., Dye, L., &amp; Boesch, C. (2022). A systematic review and meta-analysis of the effects of <em>Hibiscus sabdariffa</em> on blood pressure and cardiometabolic markers. <em>Nutrition Reviews</em>, <em>80</em>(6), 1723–1737.', 'https://doi.org/10.1093/nutrit/nuab104')
S['htasambong'] = ('Health Technology Assessment Council, Philippines. (2021). <em>Advisory: Preliminary recommendation on sambong 250 mg tablets</em> (December 21, 2021). Department of Health.', 'https://hta.dost.gov.ph/wp-content/uploads/2021/12/Advisory_-Preliminary-Recommendation-on-Sambong-250mg-tablets_21-December-2021.pdf')
S['fdatea'] = ('Food and Drug Administration Philippines. (2019). <em>FDA Advisory No. 2019-405</em> (unregistered slimming and herbal teas and food supplements).', 'https://www.fda.gov.ph/?p=2768')
S['fdalamb1'] = ('Food and Drug Administration Philippines. (2019). <em>FDA Advisory No. 2019-534</em> (methanol poisoning linked to lambanog).', 'https://www.fda.gov.ph/?p=3096')
S['fdalamb2'] = ('Food and Drug Administration Philippines. (2020). <em>FDA Advisory No. 2020-984</em> (lambanog with high methanol).', 'https://www.fda.gov.ph/?p=5151')
S['davitaalc'] = ('DaVita. (n.d.). <em>Alcohol guidelines for people on dialysis</em>.', 'https://davita.com/diet-nutrition/kidney-diet-tips/alcohol-guidelines-people-dialysis/')
S['kcuk'] = ('Kidney Care UK. (n.d.). <em>Drinking alcohol with kidney disease</em>.', 'https://www.kidneycareuk.org/about-kidney-health/living-kidney-disease/kidney-kitchen/chin-chin-choosing-alcohol-wisely/')
S['cdcalc'] = ('Centers for Disease Control and Prevention. (2025). <em>About moderate alcohol use</em> (January 14, 2025).', 'https://www.cdc.gov/alcohol/fact-sheets/moderate-drinking.htm')
S['medalc'] = ('MedlinePlus. (2025). <em>Diabetes and alcohol</em> (reviewed April 24, 2025). National Library of Medicine.', 'https://medlineplus.gov/ency/patientinstructions/000968.htm')
S['acrgout'] = ('FitzGerald, J. D., et al. (2020). 2020 American College of Rheumatology guideline for the management of gout. <em>Arthritis Care &amp; Research</em>, <em>72</em>(6), 744–760.', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10563586/')
S['labels'] = ('U.S. Food and Drug Administration. (2023–2026). Prescribing information for metronidazole, tinidazole, extended-release tacrolimus, metformin combinations, glimepiride and clonidine, read through <em>openFDA</em>.', 'https://open.fda.gov/apis/drug/label/')
# (fdc_id, name, portion text, grams, group, note)
BEV = [
 ('173232', 'Herbal tea, brewed', '1 cup', 237, 'tea', 'USDA record for common herbal teas. Which herb matters: see the lists below.'),
 ('174156', 'Chamomile tea', '1 cup', 237, 'tea', ''),
 ('171946', 'Hibiscus tea (gumamela, roselle)', '1 cup', 237, 'tea', ''),
 ('171917', 'Green tea, brewed', '1 cup', 245, 'tea', ''),
 ('174120', 'Oolong tea, brewed', '1 cup', 237, 'tea', ''),
 ('173227', 'Black tea, brewed', '1 cup', 237, 'tea', ''),
 ('171888', 'Bottled lemon iced tea, sweetened', '1 cup', 271, 'tea', ''),
 ('174128', 'Bottled green tea, sweetened', '1 cup', 270, 'tea', 'Much more phosphorus than home-brewed green tea. Look for "phos" in the ingredients.'),
 ('171889', 'Decaf coffee, brewed', '1 cup', 237, 'coffee', ''),
 ('174130', 'Instant coffee, black', '¾ cup', 179, 'coffee', ''),
 ('171891', 'Espresso', '1 shot (30 mL)', 29.6, 'coffee', ''),
 ('171890', 'Brewed coffee, black', '1 cup', 237, 'coffee', ''),
 ('171880', 'Bottled milk coffee, sweetened', '1 cup', 262, 'coffee', 'The milk brings most of the potassium and phosphorus.'),
 ('173647', 'Water', '1 cup', 237, 'other', ''),
 ('174842', 'Soda water (club soda)', '1 can (355 mL)', 355, 'other', ''),
 ('173205', 'Lemon-lime soda', '1 can (355 mL)', 368, 'other', ''),
 ('174852', 'Cola', '1 can (355 mL)', 370, 'other', 'Has phosphoric acid, a phosphate additive.'),
 ('175099', 'Diet cola', '1 can (355 mL)', 355, 'other', 'No sugar, but still phosphoric acid.'),
 ('174821', 'Energy drink', '1 cup', 240, 'other', 'Many cans hold 2 cups: double these numbers.'),
 ('175108', 'Sports drink', '1 cup', 244, 'other', ''),
 ('174859', 'Lemonade from powder', '1 cup', 264, 'other', ''),
 ('173236', 'Orange-flavor powdered drink', '¾ cup', 203, 'other', 'Some powdered drinks list a phosphate or potassium salt: read the label.'),
 ('174123', 'Hot cocoa from mix, with water', '¾ cup', 206, 'other', ''),
 ('172446', 'Soy milk, unfortified', '1 cup', 243, 'other', ''),
 ('174865', 'Chocolate malt drink with whole milk', '1 cup', 265, 'other', ''),
 ('174815', 'Gin, rum, vodka or whiskey (40%)', '1 shot (45 mL)', 42, 'alc', ''),
 ('168749', 'Light beer', '1 can (355 mL)', 354, 'alc', ''),
 ('168746', 'Beer, regular', '1 can (355 mL)', 356, 'alc', ''),
 ('171906', 'Strong beer', '1 bottle (355 mL)', 355, 'alc', 'About twice the alcohol, potassium and phosphorus of regular beer.'),
 ('173176', 'Sweet dessert wine', '1 small glass (105 mL)', 103, 'alc', ''),
 ('174837', 'White wine', '1 glass (150 mL)', 147, 'alc', ''),
 ('173190', 'Red wine', '1 glass (150 mL)', 147, 'alc', ''),
]
PAGE_REFS = ['usda', 'nkfk', 'nkfherb', 'nkfcoffee', 'niddkhd', 'kz', 'kdigopkd', 'belibi', 'girardat', 'mckenzie', 'aha25', 'teramoto', 'hkcaf', 'hksugar', 'syed', 'ellis', 'htasambong',
             'fdatea', 'nkftx', 'ada25', 'cdcalc', 'nkfalc', 'davitaalc', 'kcuk', 'medalc', 'acrgout', 'labels', 'fdalamb1', 'fdalamb2', 'kdigo']
def _per(d, fid, g):
    return None if fid not in d else d[fid] * g / 100
def _brows(grp):
    out = []
    for fid, nm, por, g, gr, nt in [r for r in BEV if r[4] == grp]:
        k = _v(fid, 'potassium_mg', g)
        first = f'<b>{E(nm)}</b>' + (f'<br><span class="kk-small">{E(nt)}</span>' if nt else '')
        kpf = [_f(k) + _kflag(k), _f(_v(fid, 'phosphorus_mg', g))]
        water, sugar = _f(_v(fid, 'water_g', g)), _f1(_x(fid, 'sugar_g', g))
        if grp == 'alc':
            out.append([first, E(por), _f(_per(ALC, fid, g))] + kpf + [sugar, water])
        elif grp == 'other':
            out.append([first, E(por), _f(_per(CAF, fid, g)) if fid in CAF else '0' if fid in ('173647', '174842', '173205') else 'Not listed'] + kpf + [_f(_v(fid, 'sodium_mg', g)), sugar, water])
        else:
            out.append([first, E(por), _f(_per(CAF, fid, g))] + kpf + [sugar, water])
    return out
_bh = ['Drink', 'Portion', 'Caffeine (mg)', 'Potassium (mg)', 'Phosphorus (mg)', 'Sugars (g)', 'Fluid (mL)']
_oh = _bh[:5] + ['Sodium (mg)'] + _bh[5:]
_ah = ['Drink', 'Portion', 'Alcohol (g)'] + _bh[3:]
# Worked example: small homemade milk tea = 6 fl oz brewed black tea (178 g) + 1/4 cup whole milk (61 g) + 2 tsp sugar (2 x 4.2 g)
_mt = {k: _v('173227', c, 178) + _v('171265', c, 61) for k, c in (('k', 'potassium_mg'), ('p', 'phosphorus_mg'), ('w', 'water_g'))}
_mt['s'] = _x('171265', 'sugar_g', 61) + 8.4
_mt['c'] = CAF['173227'] * 1.78

hero = ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">' + crumbs('Tea, coffee and other drinks', mid=False) +
        '<div class="hero-tag">Kidney Kitchen · Resource</div><h1>Tea, coffee and other drinks for <em>CKD</em></h1>'
        '<p class="hero-sub">Which teas are fine and which can harm the kidneys, how much coffee, what is in milk tea and soft drinks, and how to stay safe with alcohol at a party. Caffeine, potassium, phosphorus, sugar and fluid per serving.</p>'
        f'<div class="kk-chips"><span class="kk-chip">Pre-dialysis and dialysis</span><span class="kk-chip">{len(BEV)} drinks, USDA values</span><span class="kk-chip">No brands</span></div>'
        '<div class="hero-meta"><span class="hero-published"><strong>Published</strong> December 22, 2026</span></div>'
        '</div>' + hero_fig('kk-hero', ALTS['kk-hero'], 1024, 1024) + '</div></div></section>')
main = ('<main class="container kk kkl">' + nav([('glance', 'At a glance'), ('caffeine', 'Caffeine limits'), ('tea', 'Teas'), ('coffee', 'Coffee'), ('milktea', 'Milk tea'), ('other', 'Soft drinks and others'), ('alcohol', 'Alcohol'), ('faq', 'Quick answers')]) +
 '<section class="kk-sec" id="glance" style="margin-top:0"><h2>At a glance</h2>'
 f'<p class="kk-lead">With chronic kidney disease (CKD), four things in a drink matter: potassium, phosphate additives, sugar and the amount of fluid. Caffeine matters too if you have high blood pressure or polycystic kidney disease.</p>'
 + bullets('ok', 'Good everyday choices', [
     'Water, within your fluid limit if you have one',
     'Plain home-brewed tea without milk: green, oolong or light black tea',
     'Caffeine-free: chamomile tea, or decaf tea and coffee']) +
 bullets('warn', 'Sometimes, in a small cup', [
     'Coffee, and strong black tea',
     'Milk tea: small, less sugar, less milk',
     'Lemon-lime soda and sweetened iced tea, mainly because of the sugar',
     'Alcohol, only if your doctor says it is safe for you']) +
 bullets('stop', 'Avoid', [
     'Any "kidney cleanse", detox or slimming tea',
     'Balbas-pusa (Java tea), licorice root tea, and the other herbs on the avoid list below',
     'Colas and energy drinks',
     'Homemade, unlabeled or unregistered lambanog and other liquor']) +
 note('kid', 'Every cup counts as fluid', f'On dialysis, or if your doctor set a fluid limit, tea, coffee, milk tea and beer all count toward it.{cite("niddkhd")}') + '</section>'

 '<section class="kk-sec" id="caffeine"><h2>Caffeine: who needs a lower limit</h2>'
 '<p class="kk-lead">Caffeine raises blood pressure for a short time. How much is too much depends on your condition.</p>'
 + table(['If you have', 'Caffeine limit in the guideline', 'What we suggest'], [
     ['<b>Polycystic kidney disease (PKD)</b>', f'Under 400 mg a day, the same as for other adults{cite("kdigopkd")}', 'Do not make coffee or high-caffeine tea your everyday drink. Choose water first, then decaf or caffeine-free tea.'],
     ['<b>Severe high blood pressure that is not controlled</b>', f'No more than 1 cup of coffee a day{cite("aha25")}', 'Skip coffee, strong tea and energy drinks until your blood pressure is controlled.'],
     ['<b>High blood pressure</b>', f'Under 300 mg a day{cite("aha25")}', 'One small coffee or two cups of tea a day leaves room to spare. Check your blood pressure at home.'],
     ['<b>Pregnancy with PKD</b>', f'Avoid too much caffeine{cite("kdigopkd")}', 'Ask your obstetrician for your own limit.'],
 ], '', 'kkl-stack') +
 '<h3>What the studies show</h3>'
 f'<p><b>PKD.</b> In the laboratory, caffeine boosted the signals that make cyst cells grow, which is why doctors worry.{cite("belibi")} In people, two studies that followed 151 and 239 patients with PKD did not find that coffee or caffeine made kidney function fall faster.{cite("girardat", "mckenzie")} In one of them, the kidneys of caffeine users grew slightly faster in size.{cite("mckenzie")} The studies were small and relied on what people remembered drinking, so we stay on the careful side.</p>'
 f'<p><b>High blood pressure.</b> In a Japanese study of 18,609 adults, people with blood pressure of 160/100 or higher who drank 2 or more cups of coffee a day had about twice the risk of dying from heart disease or stroke, compared with those who drank none. One cup a day, and green tea, were not linked to a higher risk.{cite("teramoto")} This kind of study shows a link, not proof of cause.</p>'
 + note('kid', 'PKD: water is your first drink', f'If your eGFR is 30 or higher and you have no fluid limit, the guideline suggests 2 to 3 liters of water spread through the day.{cite("kdigopkd")} Ask your doctor first, especially if you take a water pill or an antidepressant, which can lower blood sodium. This does not apply on dialysis.') + '</section>'

 '<section class="kk-sec" id="tea"><h2>Teas</h2>'
 f'<p class="kk-lead">Plain brewed tea is low in potassium and has almost no phosphorus. Values from USDA FoodData Central (SR Legacy),{cite("usda")} for tea with no milk or sugar unless noted.</p>'
 + table(_bh, _brows('tea'), '', 'kkl-stack kkl-cells') +
 '<p>Black tea has the most caffeine of the brewed teas in this table, and green tea about half as much. Longer steeping and more tea leaves make a stronger cup. Matcha is powdered whole tea leaf, so count it as a high-caffeine tea; our food table has no value for it yet.</p>'
 '<h3>Herbal teas: which are fine, which to ask about, which to avoid</h3>'
 '<p>"Natural" does not mean safe for weak kidneys. A food sprinkled with an herb is different from a strong tea of it every day.</p>'
 + bullets('ok', 'Usually fine: plain, light, 1 cup a day', [
     '<b>Chamomile and peppermint.</b> No caffeine.',
     '<b>Salabat (ginger tea).</b> Make it from fresh ginger. Many instant powders are mostly sugar.',
     f'<b>Hibiscus (gumamela, roselle).</b> In 17 trials it lowered blood pressure a little.{cite("ellis")} It does not replace your medicines, and it can add to their effect: tell your doctor if you feel dizzy.',
     f'<b>Kidney transplant:</b> ask your transplant team before green, chamomile, peppermint or dandelion tea. They may interact with your medicines.{cite("nkftx")}']) +
 bullets('warn', 'Ask your doctor first', [
     f'<b>Tanglad (lemongrass), luyang dilaw (turmeric), ampalaya, takip-kohol (gotu kola), dandelion, noni.</b> The National Kidney Foundation lists these herbs as high in potassium.{cite("nkfherb")}',
     f'<b>Sambong.</b> Used in the Philippines for kidney stones and as a water pill. The trials left out people with chronic kidney disease, poor kidney function or high potassium, and patients needed about 3 liters of extra water a day.{cite("htasambong")} Do not take it on your own if you have CKD.',
     '<b>Banaba, malunggay, guava leaf, pandan, pito-pito and corn silk.</b> We found no good safety studies in people with CKD. Do not drink them daily or use them in place of your medicines.']) +
 bullets('stop', 'Avoid with CKD', [
     f'<b>Balbas-pusa, also sold as Java tea or cat’s whiskers.</b> It is sold for the kidneys, but the National Kidney Foundation lists it as unsafe in kidney disease.{cite("nkfherb")}',
     f'<b>Licorice root, horsetail, nettle, uva ursi (bearberry), parsley root, comfrey, alfalfa, cat’s claw, St. John’s wort and Aristolochia.</b> All are on the same list.{cite("nkfherb")}',
     f'<b>"Kidney cleanse" and "kidney detox" teas.</b> There is little proof that they work, and some ingredients can damage the kidneys.{cite("nkfherb")}',
     f'<b>Slimming teas and unregistered herbal teas.</b> The Philippine FDA has warned about several whose quality and safety it cannot assure.{cite("fdatea")}',
     '<b>Balimbing (star fruit) or kamias drinks.</b> Never, at any stage of CKD. See <a href="/kidney-kitchen/fruits-drinks#never">fruits to avoid</a>.']) +
 note('warn', 'More tea is not better', f'Black tea contains oxalate. A 56-year-old man who drank 16 glasses of iced tea a day developed kidney failure from oxalate crystals.{cite("syed")} A cup or two a day is a very different amount.') + '</section>'

 '<section class="kk-sec" id="coffee"><h2>Coffee</h2>'
 f'<p class="kk-lead">For most people with CKD, less than 3 cups of coffee a day is generally considered safe. Three to four cups a day can raise potassium.{cite("nkfcoffee")} If you have PKD or uncontrolled blood pressure, use the lower limits above.</p>'
 + table(_bh, _brows('coffee'), '', 'kkl-stack kkl-cells') +
 '<h3>Coffee from a shop is stronger</h3>'
 f'<p>A Hong Kong government laboratory measured caffeine in drinks bought from cafés and restaurants.{cite("hkcaf")} One cup can hold a full day’s worth.</p>'
 + table(['Drink from a shop', 'Average caffeine per serving (mg)', 'Lowest to highest (mg)'], [
     ['<b>Regular coffee</b>', '200', '110 to 380'], ['<b>Cappuccino</b>', '110', '55 to 160'], ['<b>Espresso</b>', '97', '62 to 170'], ['<b>Caffè latte</b>', '90', '54 to 140'],
     ['<b>Café-style milk tea (Hong Kong style)</b>', '170', '73 to 220'], ['<b>Taiwanese-style milk tea</b>', '130', '100 to 160']], '', 'kkl-stack') +
 '<p class="kkl-cap">Hot drinks bought in Hong Kong in 2013. We found no published laboratory survey of Philippine shops, so treat these as a guide.</p>'
 + bullets('chef', 'A kinder cup of coffee', [
     'Small cup, one a day, or decaf.',
     f'Skip powdered creamer. Manufacturers add phosphates that the body absorbs easily.{cite("nkfcoffee")}',
     f'A latte is mostly milk: about 328 mg of potassium in one cup, against 116 mg in black coffee.{cite("nkfcoffee")} Use a splash of milk instead.',
     '3-in-1 mixes combine sugar and creamer. Read the label for sugar and for words with "phos".']) + '</section>'

 '<section class="kk-sec" id="milktea"><h2>Milk tea</h2>'
 '<p class="kk-lead">Milk tea is tea, milk or creamer, sugar and pearls in a big cup. The tea is the smallest problem. The sugar, the milk and the size of the cup add up.</p>'
 + table(['Milk tea from a shop', 'Sugar, regular (g)', 'Sugar, "no added sugar" (g)', 'Weight of one regular cup (g)'], [
     ['<b>Pearl milk tea</b>', '26 (7.1 to 44)', '11', '520'], ['<b>Taro milk tea</b>', '27 (13 to 41)', '17', '550'],
     ['<b>Matcha latte</b>', '27 (12 to 72)', '14', '490'], ['<b>Green tea with cheese or milk foam</b>', '20 (8.4 to 31)', '7.4', '580']],
     f'Average per cup, with the lowest and highest in brackets. Hong Kong Centre for Food Safety, samples from 2018.{cite("hksugar")} Even "no added sugar" cups had sugar, from the milk, pearls and flavorings.', 'kkl-stack') +
 '<p>One cup weighs about half a kilo. On a 1-liter fluid limit, that is close to half of your day. The survey did not measure potassium or phosphorus, and shops rarely list them, so assume that a cup with plenty of milk or creamer has more of both.</p>'
 + note('warn', 'Caffeine too', f'A Taiwanese-style milk tea averaged 130 mg of caffeine, more than a home-brewed cup of coffee.{cite("hkcaf", "usda")}') +
 steps('If you want one, order it this way', [
     ('Smallest cup', 'Share it, or drink half and count the fluid.'),
     ('0 to 25% sugar', 'If you have diabetes, count the pearls as carbohydrate too.'),
     ('Real milk, just a little, not creamer', 'Creamers often have phosphate additives.'),
     ('Skip the cheese foam and pudding', 'They add milk, sugar and salt.'),
     ('Not every day', 'A treat for a special day, not a daily drink.')]) +
 f'<div class="kkl-card"><h3>Small homemade milk tea</h3><p>¾ cup brewed black tea, ¼ cup whole milk and 2 teaspoons sugar. One cup has about <b>{_f(_mt["k"])} mg potassium</b>, <b>{_f(_mt["p"])} mg phosphorus</b>, <b>{_f(_mt["s"])} g sugar</b>, <b>{_f(_mt["c"])} mg caffeine</b> and <b>{_f(_mt["w"])} mL fluid</b>.</p>'
 f'<p class="kk-small">Worked example from USDA values.{cite("usda")} Use decaf tea to remove nearly all of the caffeine.</p></div></section>'

 '<section class="kk-sec" id="other"><h2>Soft drinks, energy drinks and others</h2>'
 + table(_oh, _brows('other'), '', 'kkl-stack kkl-cells') +
 '<p class="kkl-cap">"Not listed" means we have not recorded a caffeine value for that drink. Juices and buko juice are in <a href="/kidney-kitchen/fruits-drinks#drinks">Fruits and fruit juices</a>. Milk and plant milks are in <a href="/kidney-kitchen/dairy">Dairy choices</a>.</p>'
 f'<p><b>Colas</b> contain phosphoric acid. The numbers look small, but the body absorbs phosphate from additives far more completely than phosphorus that occurs naturally in food.{cite("kz")}</p>'
 '<p><b>Energy drinks</b> pack caffeine and sugar into one can. A 2-cup can has about 180 mg of caffeine. We suggest avoiding them with CKD, high blood pressure or PKD.</p>'
 '<p><b>Sports drinks</b> add salt and sugar that most people with CKD do not need. Ask your doctor before using them, even in hot weather.</p>'
 f'<p><b>Sago’t gulaman, bottled iced tea and powdered juice</b> are mainly sugar and water. The American Diabetes Association advises water over sugar-sweetened drinks.{cite("ada25")}</p></section>'

 '<section class="kk-sec" id="alcohol"><h2>Alcohol and special occasions</h2>'
 '<p class="kk-lead">We do not recommend alcohol for your health, and nobody needs to start. If you do plan to drink at a fiesta, wedding or Christmas party, ask your doctor first, then use this guide to lower the risk.</p>'
 + bullets('stop', 'Do not drink at all if', [
     f'you are pregnant, have liver disease, or have had a problem controlling alcohol{cite("cdcalc")}',
     f'you take <b>metronidazole or tinidazole</b>, or finished it less than 3 days ago: vomiting, flushing and cramps can follow{cite("labels")}',
     f'you have a transplant and take <b>once-daily (extended-release) tacrolimus</b>: alcohol can change how fast the drug is released. With any other transplant medicine, ask your transplant team{cite("labels")}',
     'your blood pressure is very high or not controlled, you feel unwell, or you are going to drive']) +
 '<h3>The most in one day</h3>'
 + facts([('1 drink', 'Women'), ('2 drinks', 'Men'), ('1 drink', 'Anyone on dialysis, if the kidney doctor agrees')]) +
 f'<p>The limits for women and men come from the 2025 blood pressure and PKD guidelines, and less is better.{cite("aha25", "kdigopkd")} The dialysis limit is advice from a dialysis provider.{cite("davitaalc")} These are upper limits for a day. You cannot save them up for one party.</p>'
 f'<p>One drink is a 355 mL can of regular beer, a 150 mL glass of wine, or a 45 mL shot of liquor.{cite("nkfalc")}</p>'
 + table(_ah, _brows('alc'), f'USDA FoodData Central (SR Legacy).{cite("usda")} Liquor is counted without a mixer. A bottle of strong beer holds about 2 drinks.', 'kkl-stack kkl-cells') +
 '<h3>Why alcohol needs care with kidney disease</h3>'
 + cards([
     ('Fluid', 'One can of beer is about 330 mL of fluid, a third of a 1-liter limit.'),
     ('Blood pressure', f'More than 2 drinks a day raises the chance of high blood pressure, and alcohol can affect blood pressure medicines.{cite("nkfalc")} Clonidine with alcohol can make you very drowsy.{cite("labels")}'),
     ('Diabetes', f'Alcohol can cause low blood sugar for up to 24 hours, mostly with insulin or medicines such as glimepiride. Eat, check your sugar before bed, and never drink on an empty stomach.{cite("medalc", "labels")}'),
     ('Metformin', f'Heavy drinking raises the risk of lactic acidosis, a dangerous acid buildup. Weak kidneys raise that risk too.{cite("labels")}'),
     ('Gout', f'The American College of Rheumatology advises people with gout to limit alcohol.{cite("acrgout")}'),
     ('Potassium and phosphorus', f'Red wine and strong beer have the most. Some beers and wines have added phosphates. Liquor has almost none.{cite("usda", "kcuk")}')]) +
 steps('Your party plan', [
     ('Decide before you go', 'One drink, or none. Tell a companion about your kidney disease and your diabetes.'),
     ('Eat first', 'Choose rice and a low-salt ulam. Salty pulutan such as chicharon, sisig and salted nuts makes you thirsty.'),
     ('Use your own glass', 'In a tagayan you cannot count what you drink. Pass your turn, or keep your own small glass and stop at one.'),
     ('Pick a simple mixer', f'Soda water or calamansi. Skip cola, orange juice and tomato juice.{cite("davitaalc", "kcuk")}'),
     ('Count it as fluid', 'Take the same amount out of the rest of your day.'),
     ('Take your medicines as usual', 'Do not skip a dose so that you can drink. If a medicine and alcohol do not mix, skip the alcohol.'),
     ('The next day', f'For a headache, avoid ibuprofen, mefenamic acid and naproxen, which can harm weak kidneys.{cite("kdigo")} Do not miss dialysis, and tell your nurse that you drank.')]) +
 note('stop', 'Lambanog and homemade liquor', f'People in the Philippines have died from lambanog contaminated with methanol. In one FDA test, six of eight samples had about 15 to 16% methanol.{cite("fdalamb1", "fdalamb2")} Buy only sealed, labeled, FDA-registered liquor.') +
 bullets('stop', 'Go to the emergency room now for', [
     'blurred vision, trouble breathing, or confusion after drinking',
     'vomiting that does not stop, or a person who cannot be woken',
     'low blood sugar that does not improve after sugar',
     'chest pain, a very slow or irregular heartbeat, or sudden weakness']) + '</section>'

 '<section class="kk-sec" id="faq"><h2>Quick answers</h2>' + faq([
     ('What is the best tea for my kidneys?', 'No tea heals the kidneys. Plain green tea and light black tea are good choices because they are low in potassium, phosphorus and sugar. Choose caffeine-free if you have PKD or high blood pressure.'),
     ('Can I drink coffee if I have PKD?', f'The 2025 guideline does not ban it: it sets a limit of under 400 mg of caffeine a day.{cite("kdigopkd")} We suggest keeping coffee occasional and making water your main drink, if you have no fluid limit.'),
     ('Is milk tea allowed on dialysis?', 'A small one, once in a while, with little milk and sugar. Count the whole cup as fluid. If your potassium or phosphorus is high, skip it for now.'),
     ('Is diet soda safe?', 'It has no sugar, but diet colas still have phosphoric acid. A clear diet soda without "phos" in the ingredients is a better pick. Water is best.'),
     ('Is red wine good for the heart and kidneys?', 'Do not start drinking it for your health. It is also the drink in our table with the most potassium after strong beer.'),
     ('Can I drink sambong tea for kidney stones?', 'Ask your doctor first. If you have CKD, it has not been tested in people like you.'),
 ]) + '</section></main>')
page('beverages', 'Tea, Coffee, Milk Tea and Alcohol with CKD: What Is Safe | Kidney Kitchen',
     'Which teas are safe with kidney disease and which to avoid, how much coffee, and caffeine, sugar, potassium, phosphorus and fluid in milk tea, soft drinks, beer and wine. Limits for PKD, high blood pressure and dialysis.',
     'Kidney Kitchen: tea, coffee and other drinks for CKD', hero, main, PAGE_REFS)

RESOURCES = [('before-you-start', 'Before you start', 'Who should ask a doctor first, warning signs, and eating out.'),
             ('dairy', 'Dairy choices', 'Milk, yogurt, cheese and plant milks, side by side.'),
             ('rice-swaps', 'Rice swaps', f'White rice and {len(RICE) - 1} swaps for one plate, plus oats for lugaw and arroz caldo.'),
             ('fruits-drinks', 'Fruits and fruit juices', 'Potassium by fruit, juices and coconut water, fruits in season, and fruits to avoid.'),
             ('beverages', 'Tea, coffee and other drinks', 'Teas, coffee, milk tea, soft drinks and alcohol: caffeine, sugar, potassium and fluid.')]
NLESSONS = sum(len(t_[5]) for t_ in TRACKS)
# ═══════════════════════ Landing ═══════════════════════
PAGE_REFS = ['kdoqi', 'kdigo', 'uribarri', 'iddsi17']
cards = ''.join(f'<a class="kkl-track" href="/kidney-kitchen/{s}" data-kkl-trackcard="{s[6:]}"><img src="/images/kitchen/{img}-800.webp" alt="" width="800" height="533" loading="lazy" decoding="async">'
                f'<div><span class="kk-cmeta">Track {n}</span><h3>{E(nm)}</h3><p>{E(d)}</p><ol>' + ''.join(f'<li>{E(x)}</li>' for x in ls) +
                f'</ol><span class="kkl-prog" data-kkl-prog="{s[6:]}" data-kkl-total="{len(ls)}"></span></div></a>' for s, n, nm, d, img, ls in TRACKS)
hero = ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">' + crumbs('Learn to cook', mid=False) +
        '<div class="hero-tag">Kidney Kitchen · Learn</div><h1>Learn to <em>cook</em></h1>'
        '<p class="hero-sub">Short, practical lessons for people with chronic kidney disease (CKD), the people who cook for them, and cooks in canteens and care homes. Before dialysis and on dialysis.</p>'
        '<div class="kk-ctas"><a class="kk-btn" href="/kidney-kitchen/learn-basics">Start with the basics</a><a class="kk-btn alt" href="#resources">Resources</a><a class="kk-btn alt" href="/kidney-kitchen/">Back to recipes</a></div>'
        '<div class="hero-meta"><span class="hero-published"><strong>Published</strong> December 20, 2026 · ' + str(len(TRACKS)) + ' tracks · ' + str(NLESSONS) + ' lessons · ' + str(len(RESOURCES)) + ' resources</span></div>'
        '</div>' + hero_fig('kk-hero', ALTS['kk-hero'], 1024, 1024) + '</div></div></section>')
main = ('<main class="container kk kkl" data-kkl-landing>'
        '<section class="kk-sec" style="margin-top:0"><h2>Nine tracks</h2><p class="kk-lead">Take them in order: learn your limits and portions first, then prep, cook, season and store. Or jump to what you need. Tick lessons as you go; your progress stays on this device.</p>'
        f'<div class="kkl-tracks">{cards}</div></section>'
        '<section class="kk-sec" id="resources"><h2>Resources</h2><p class="kk-lead">Quick references to keep open while you shop and cook.</p><div class="kkl-mini kkl-res">'
        + ''.join(f'<a href="/kidney-kitchen/{s_}"><b>Resource</b>{E(nm)}<span>{E(d)}</span></a>' for s_, nm, d in RESOURCES) + '</div></section>'
        '<section class="kk-sec"><h2>Who these lessons are for</h2><div class="kkl-who">'
        '<div><b>People with CKD</b><span>Not on dialysis yet: start with Tracks 1 and 2. On dialysis: Track 2 has its own section for you.</span></div>'
        '<div><b>New cooks</b><span>Track 3 starts with the knife. Track 6 ends with your own recipe.</span></div>'
        '<div><b>Cooks and kitchen staff</b><span>Track 4 is a set of step cards you can print and pin up by the stove.</span></div>'
        '<div><b>Anyone who misses the salt</b><span>Track 5 shows how to make low-salt seasonings, sauces and dips.</span></div>'
        '<div><b>People who bring baon</b><span>Track 7 covers weekend cooking, storing extra plates, and food for dialysis day.</span></div>'
        '<div><b>Family caregivers</b><span>Track 9 covers batch prep, labels, allergies, soft textures and poor appetite.</span></div></div></section>'
        '<section class="kk-sec"><h2>Where the advice comes from</h2><ul>'
        f'<li>Protein targets: KDOQI 2020 nutrition guideline and KDIGO 2024 CKD guideline.{cite("kdoqi", "kdigo")}</li>'
        f'<li>Gentle cooking: measured advanced glycation end products (AGEs) in foods by cooking method.{cite("uribarri")}</li>'
        f'<li>Textures: the International Dysphagia Diet Standardisation Initiative (IDDSI) framework.{cite("iddsi17")}</li>'
        '<li>Each lesson lists its own sources. Numbers come from those sources. Where we work out an example from them, we say so.</li></ul></section></main>')
page('learn', 'Learn to Cook for CKD and Dialysis | Kidney Kitchen',
     'Free cooking lessons for chronic kidney disease and dialysis: lower potassium, phosphate additives, salt-free flavor, gentle cooking methods, portions, protein and caregiver skills.',
     'Kidney Kitchen: learn to cook for CKD', hero, main, PAGE_REFS)

# ═══════════════════════ Link from the Kitchen landing (idempotent) ═══════════════════════
LAND = 'kidney-kitchen/index.html'
s = open(LAND).read()
block = ('<!-- KK-LEARN-START --><section class="kk-sec kkl-promo" id="learn"><div class="section-tag">Learn to cook</div><h2>Cooking lessons for kidneys</h2>'
         '<p class="kk-lead">Nine short tracks: kitchen basics, portions and protein, food prep, gentle cooking methods (including the air fryer and microwave), homemade low-salt seasonings, sauces, baking and fixes, meal prep and baon, preserving food safely, and skills for caregivers and cooks. Plus quick references for dairy, rice swaps, fruits, and tea, coffee and other drinks.</p><div class="kkl-mini">'
         + ''.join(f'<a href="/kidney-kitchen/{s_}"><b>Track {n}</b>{E(nm)}</a>' for s_, n, nm, *_ in TRACKS) + ''.join(f'<a href="/kidney-kitchen/{s_}"><b>Resource</b>{E(nm)}</a>' for s_, nm, _ in RESOURCES) +
         f'</div><link rel="stylesheet" href="/assets/kidney-kitchen-learn.css?v={V}"></section><!-- KK-LEARN-END -->')
s = re.sub(r'<!-- KK-LEARN-START -->.*?<!-- KK-LEARN-END -->', '', s, flags=re.S)
anchor = '<section class="kk-sec kk-open" id="protein">'
assert anchor in s, 'Kitchen landing changed: update the anchor in build_lessons.py'
s = s.replace(anchor, block + anchor, 1)
pill = '<a class="nav-pill" href="/kidney-kitchen/learn">Learn to cook</a>'
if pill not in s:
    s = s.replace('<a class="nav-pill" href="#protein">', pill + '<a class="nav-pill" href="#protein">', 1)
cta = '<a class="kk-btn alt" href="/kidney-kitchen/learn">Learn to cook</a>'
if cta not in s:
    s = s.replace('<a class="kk-btn alt" href="/kidney-kitchen/grocery-list">Grocery list</a></div>', '<a class="kk-btn alt" href="/kidney-kitchen/grocery-list">Grocery list</a>' + cta + '</div>', 1)
open(LAND, 'w').write(s)
print('patched', LAND)
