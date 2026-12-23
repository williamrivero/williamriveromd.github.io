#!/usr/bin/env python3
"""Build /kidney-kitchen/sample-week: a ready 7-day week of Kidney Kitchen recipes.

Recovers the sample week from the retired Filipino CKD meal plan guides (EN /guides/filipino-ckd-meal-plan,
TL /tl/pagkain-para-sa-ckd, retired Dec 20 2026) and rebuilds it from real Kitchen recipes, so every dish has a
recipe page, a Nutrition Facts label and gentle cooking methods (no grilled or fried fish). Also carries over the
old guide's "What should I change on my plate?" and "Swaps that keep the plan" sections, updated for the Kitchen.

Writes kidney-kitchen/sample-week.html + assets/kidney-kitchen-week.js, and adds one marked block
(KK-WEEK-START/END) under the landing's "Plan my week" step plus a link on the Learn landing.
Run AFTER build_kitchen.py and build_lessons.py:
  python3 tools/kitchen/build_kitchen.py && python3 tools/kitchen/build_lessons.py && python3 tools/kitchen/build_sample_week.py
Day totals are computed in the browser with the Kitchen's own label math (window.RCMKitchen.compute), so they
always match the recipe labels. The week below was checked Dec 20 2026: on the pre-dialysis example
(CKD G4, 60 kg, K 5.6) every day stays at or under 60% of the potassium target (green on the planner).
Requested via the coordinator for William, Dec 20 2026."""
import html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
E = html.escape
V = '20261220w1'
_land = open('kidney-kitchen/index.html').read()
KV_JS = re.search(r'kidney-kitchen\.js\?v=([^"]+)', _land).group(1)
KV_DATA = re.search(r'kidney-kitchen-data\.js\?v=([^"]+)', _land).group(1)
KV_CSS = re.search(r'kidney-kitchen\.css\?v=([^"]+)', _land).group(1)

# Reuse the lesson builder's template pieces and helpers without running its page builds.
src = open('tools/kitchen/build_lessons.py').read()
cut = src.find('\n# ═══')
assert cut > 0, 'build_lessons.py layout changed: update the helper cut in build_sample_week.py'
L = {'__file__': os.path.abspath('tools/kitchen/build_lessons.py')}
exec(compile(src[:cut], 'build_lessons_helpers', 'exec'), L)
head, header, footer, S = L['head'], L['header'], L['footer'], L['S']
note, faq, hero_fig, related = L['note'], L['faq'], L['hero_fig'], L['related']
S = L['S']
S['niddkpd'] = ('National Institute of Diabetes and Digestive and Kidney Diseases. (n.d.). <em>Eating &amp; nutrition for peritoneal dialysis</em>. U.S. Department of Health and Human Services.',
                'https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/peritoneal-dialysis/eating-nutrition')
S['niddkhd'] = ('National Institute of Diabetes and Digestive and Kidney Diseases. (n.d.). <em>Eating &amp; nutrition for hemodialysis</em>. U.S. Department of Health and Human Services.',
                'https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis/eating-nutrition')
REFS = ['kdoqi', 'kdigo', 'niddk', 'niddkhd', 'niddkpd', 'usda', 'kz', 'fsis']

def cite(*keys):
    return '<sup class="kkl-src">[' + ', '.join(str(REFS.index(k) + 1) for k in keys) + ']</sup>'

# ── The week: breakfast, lunch, dinner (this order = the planner's calendar meal slots) ──
WEEK = [
    ('Monday', ['egg-white-scramble-sayote', 'tinolang-manok-sayote', 'paksiw-na-bangus']),
    ('Tuesday', ['pandesal-egg-salad', 'sarciadong-ampalaya-itlog', 'pinamalhan-galunggong']),
    ('Wednesday', ['arroz-caldo-manok', 'sinigang-na-isda-sampalok', 'adobong-manok-sa-dilaw']),
    ('Thursday', ['cauliflower-sinangag-egg', 'chicken-adobo-classic-low-sodium', 'pesang-isda']),
    ('Friday', ['chicken-pastil', 'pancit-bihon-manok', 'ginisang-monggo-hipon-malunggay']),
    ('Saturday', ['tortang-talong', 'adobong-iloko-chicken', 'tinolang-isda']),
    ('Sunday', ['lugaw-egg-toasted-garlic', 'pinakbet-lower-potassium', 'ginisang-togue-hipon']),
]
MEALS = ['Breakfast', 'Lunch', 'Dinner']
R = {}
for _, ds in WEEK:
    for s in ds:
        R[s] = json.load(open(f'tools/kitchen/recipes/{s}.json'))
        assert os.path.exists(f'images/kitchen/{R[s]["image"]}-240.webp'), s

def dish(s, meal):
    r = R[s]
    return (f'<li><img src="/images/kitchen/{r["image"]}-240.webp" alt="" width="240" height="160" loading="lazy" decoding="async">'
            f'<div><span class="kkw-meal">{meal}</span><a href="/kidney-kitchen/{s}">{E(r["title"])}</a></div></li>')

days = ''.join(f'<div class="kk-day kkw-day" data-kkw-day="{i}"><h3>{d}</h3><ul>' + ''.join(dish(s, MEALS[j]) for j, s in enumerate(ds)) +
               '</ul><div class="kk-wtot" data-kkw-tot></div></div>' for i, (d, ds) in enumerate(WEEK))
data = json.dumps([ds for _, ds in WEEK])

hero = ('<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy">'
        '<nav class="rcm-crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span><a href="/kidney-kitchen/">Kidney Kitchen</a><span aria-hidden="true">›</span><span aria-current="page">A sample week</span></nav>'
        '<div class="hero-tag">Kidney Kitchen · Plan</div><h1>A sample <em>week</em></h1>'
        '<p class="hero-sub">Seven days of everyday Filipino home cooking for people with chronic kidney disease (CKD): breakfast, lunch and dinner, '
        'all from Kidney Kitchen recipes. Put the whole week in your planner with one tap, then change any dish you like.</p>'
        '<div class="kk-ctas"><button type="button" class="kk-btn" data-kkw-load>Put this week in My week</button><a class="kk-btn alt" href="/kidney-kitchen/before-you-start">Before you start</a></div>'
        '<p class="kk-small kkw-msg" data-kkw-msg aria-live="polite"></p>'
        '<div class="hero-meta"><span class="hero-published"><strong>Published</strong> December 20, 2026 · 21 dishes · free, no sign-up</span></div>'
        '</div>' + hero_fig('kk-tinola', 'Photograph of a bowl of tinolang manok with sayote and malunggay leaves') + '</div></div></section>')

NAV = [('week', 'The week'), ('fit', 'Make it fit you'), ('swaps', 'When prices change'), ('snacks', 'Snacks and drinks'), ('faq', 'Quick answers')]
nav = '<nav class="nav-strip" aria-label="On this page"><div class="nav-pills">' + ''.join(f'<a class="nav-pill" href="#{a}">{E(t)}</a>' for a, t in NAV) + '</div></nav>'

def cardgrid(items):
    return '<div class="kkl-who kkw-cards">' + ''.join(f'<div><b>{t}</b><span>{d}</span></div>' for t, d in items) + '</div>'

main = (nav + '<main class="container kk kkl kkw">'
 # The week
 '<section class="kk-sec" id="week" style="margin-top:0"><div class="section-tag">Monday to Sunday</div><h2>The week</h2>'
 '<p class="kk-lead">One dish per meal, with rice. Fish, chicken, egg, tofu and monggo take turns, and every dish is steamed, simmered, braised, '
 'sautéed or baked. Each recipe page shows the Nutrition Facts for your plate.</p>'
 + note('kid', 'Before you follow it', 'Ask your doctor or dietitian how much rice, protein and fluid fits you, and whether you need to watch potassium or phosphorus. '
        'Then set up <a href="/kidney-kitchen/#kk-pbar" data-kk-drawer>your kidney profile</a> so the labels and the totals below match you. '
        'If you are pregnant, have a kidney transplant, are on peritoneal dialysis or were told your potassium is high, check with your care team first: <a href="/kidney-kitchen/before-you-start#ask">Before you start</a> lists when to ask, and <a href="#fit">Make it fit you</a> shows the usual changes.') +
 '<div class="kkw-ctl kk-noprint" role="group" aria-label="Show day totals for"><span>Day totals for</span>'
 '<button type="button" class="kk-btn alt sm" data-kkw-plate="nd" aria-pressed="true">Not on dialysis</button>'
 '<button type="button" class="kk-btn alt sm" data-kkw-plate="hd" aria-pressed="false">On dialysis</button></div>'
 f'<div class="kk-wgrid kkw-grid">{days}</div>'
 '<p class="kk-small" data-kkw-note>Each day adds up one plate of each dish with 1 cup of rice, using the same numbers as the recipe labels.</p>'
 '<div class="kk-ctas kk-noprint"><button type="button" class="kk-btn" data-kkw-load>Put this week in My week</button>'
 '<button type="button" class="kk-btn alt" data-kkw-undo hidden>Bring back my previous week</button>'
 '<button type="button" class="kk-btn alt" onclick="window.print()">Print this week</button></div></section>'
 # Make it fit you
 '<section class="kk-sec" id="fit"><div class="section-tag">Adjust the week</div><h2>Make it fit you</h2>'
 '<p class="kk-lead">The same week works for many people with CKD, but the amounts do not. These are the changes people most often need.</p>'
 + cardgrid([
   ('If you have a protein limit', f'Count the egg, fish, chicken, tofu and monggo. Before dialysis, KDOQI 2020 advises about 0.55 to 0.60 g of protein per kg a day for stable CKD stages 3 to 5 '
    f'(0.6 to 0.8 g with diabetes).{cite("kdoqi")} The pre-dialysis plate on each recipe is already portioned for this. If you have a low-protein prescription, have the whole week checked first. '
    'See <a href="/guides/nutrition-kidney-patients#by-stage">nutrition by CKD stage</a>.'),
   ('If you are on hemodialysis', f'You need more protein: KDOQI 2020 advises 1.0 to 1.2 g per kg a day.{cite("kdoqi")} Choose the dialysis plate on each recipe. '
    f'If your fluids are limited, count the broth of tinola, sinigang, pesa and lugaw, plus drinks and ice.{cite("niddkhd")} '
    'See <a href="/guides/living-with-dialysis">living with dialysis</a>.'),
   ('If you are on peritoneal dialysis', f'The PD eating plan may be less strict about potassium and fluid than hemodialysis, but PD removes more protein, and the sugar in the dialysis solution adds calories.{cite("niddkpd")} '
    'Ask your PD dietitian how to adapt the week.'),
   ('If your potassium is high', 'Ask which vegetables to change and by how much. Each recipe has swaps, and <a href="/kidney-kitchen/learn-basics">Kidney kitchen basics</a> shows how to leach root crops. '
    'Do not use a salt substitute without asking first: many contain potassium chloride. See <a href="/guides/potassium-hyperkalemia-ckd#hidden-k">hidden sources of potassium</a>.'),
   ('If your phosphorus is high', 'Keep processed meats, cheese spreads and colas out of the week. Look for "phos" in the ingredients of packaged foods. '
    'See <a href="/guides/phosphorus-ckd#additives">phosphate additives</a>. If you take a binder, take it with meals as prescribed.'),
   ('If you also have diabetes', 'Keep to your usual rice measure. Pandesal, bihon, lugaw and fruit count as carbohydrate too, so spread them across the day. '
    'The <a href="/kidney-kitchen/rice-swaps">Kidney Kitchen rice swaps</a> and the guide to <a href="/guides/filipino-diabetic-diet#rice">rice and blood sugar</a> can help.'),
 ]) +
 f'<p class="kk-small">For everyone with CKD, KDIGO 2024 advises less than 2 g of sodium a day (about 5 g of salt).{cite("kdigo")} '
 'None of the dishes in this week use seasoning cubes, granules or sinigang mix.</p></section>'
 # Swaps
 '<section class="kk-sec" id="swaps"><div class="section-tag">When prices change</div><h2>Swaps that keep the plan</h2>'
 '<p class="kk-lead">Market prices change from week to week. These swaps keep the same idea as the menu. Check any new vegetable against your potassium advice, '
 'and pick the swapped dish from the list in <a href="/kidney-kitchen/#week">My week</a> so the totals stay right.</p>'
 + cardgrid([
   ('Fish', 'Bangus, galunggong, tilapia and other white fish can replace each other in paksiw, pinamalhan, tinola, pesa and sinigang. Choose fresh fish over daing, tinapa or tuyo if you are cutting back on sodium.'),
   ('Leafy greens', 'Pechay and kangkong can trade places, depending on your potassium advice. Leaves shrink when cooked, so measure them the way your plan says, cooked or raw.'),
   ('Breakfast', 'Pandesal, lugaw and arroz caldo can swap. Compare the sodium of pandesal on the label, and flavor lugaw with ginger and garlic instead of seasoning powder.'),
   ('Chicken and tofu', 'Tokwa can stand in for chicken in most sautéed dishes. It is a high-quality protein, and much of its phosphorus is phytate, which the gut absorbs poorly.' + cite('kz')),
   ('Flavor', 'Use calamansi, ginger, garlic, onion, vinegar, pepper and bay leaf instead of bouillon cubes, seasoning powder, sinigang mix or extra patis.'),
   ('Same dish, two days', f'Cook once and eat it twice. Cooked leftovers keep 3 to 4 days in the refrigerator.{cite("fsis")} See <a href="/kidney-kitchen/learn-caregivers">batch prep for the week</a>.'),
 ]) + '</section>'
 # Snacks and drinks
 '<section class="kk-sec" id="snacks"><div class="section-tag">Between meals</div><h2>Snacks and drinks</h2>'
 '<p>The day totals leave room on purpose, because snacks, drinks and condiments add more. If you need a snack, sliced apple, pineapple or a small piece of bread are usual choices '
 'if they are part of your plan. If you have diabetes, count fruit and bread in your carbohydrates.</p>'
 '<p>If your fluids are limited, decide your drinks for the day before you start, and remember that soup, lugaw and ice count too. '
 'For eating at a carinderia, a fiesta or work, see <a href="/kidney-kitchen/before-you-start#away">Before you start</a>.</p></section>'
 # FAQ
 '<section class="kk-sec" id="faq"><h2>Quick answers</h2>' + faq([
   ('Why rice with every dish?', 'Most Filipino meals are eaten with rice, so the totals include 1 cup of cooked white rice per plate. If you eat less, or swap it, your numbers go down. '
    f'White rice is lower in potassium and phosphorus than brown rice.{cite("usda")}'),
   ('What do the amber and red totals mean?', 'Each total is a share of one daily target. Amber means a day uses more than 60% of it, red more than 85%. '
    'For potassium, phosphorus and sodium, amber is a prompt to keep snacks and drinks light that day. For protein, amber often just means the meals already cover most of your protein for the day, '
    'which is the aim on dialysis. Dialysis plates have more protein, and protein foods carry potassium and phosphorus, so more days turn amber on that setting.'),
   ('Can I change dishes after I put the week in My week?', 'Yes. Remove any dish and pick another from the list. The totals update as you go, and you can send the week to the grocery list.'),
   ('Can the whole family eat this week?', 'Yes. These are ordinary home dishes. Cook one pot and serve different plate sizes: each recipe shows a pre-dialysis, dialysis and family plate.'),
   ('Where did the old 7-day meal plan go?', 'The Filipino CKD meal plan guide was replaced by Kidney Kitchen. This page keeps its sample week, rebuilt from Kitchen recipes so every dish now has steps and a Nutrition Facts label.'),
 ]) + '</section>'
 '<div data-kkw-week=\'' + data + '\' hidden></div></main>')

desc = ('A free 7-day sample week of Filipino home cooking for chronic kidney disease: breakfast, lunch and dinner from Kidney Kitchen recipes, '
        'with day totals for potassium, phosphorus, sodium and protein, and how to adjust it for dialysis, diabetes or high potassium.')
title = 'A Sample Week for CKD: 7 Days of Filipino Kidney-Friendly Meals | Kidney Kitchen'
path = '/kidney-kitchen/sample-week'
url = 'https://renalcarematters.com' + path
ld = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': 'A sample week', 'description': desc, 'url': url, 'inLanguage': 'en', 'isAccessibleForFree': True,
      'publisher': {'@type': 'Organization', 'name': 'Renal Care Matters', 'url': 'https://renalcarematters.com/'},
      'hasPart': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': R[s]['title'], 'url': 'https://renalcarematters.com/kidney-kitchen/' + s}
                                                             for i, s in enumerate(s for _, ds in WEEK for s in ds)]}}
crumbs_ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://renalcarematters.com/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'Kidney Kitchen', 'item': 'https://renalcarematters.com/kidney-kitchen/'},
    {'@type': 'ListItem', 'position': 3, 'name': 'A sample week', 'item': url}]}
m = L['meta'](title, desc, path, 'Kidney Kitchen: a sample week for CKD', ld)
m = m.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
m = re.sub(r'kidney-kitchen\.css\?v=[^"]+', 'kidney-kitchen.css?v=' + KV_CSS, m)
m += f'\n<script type="application/ld+json">{json.dumps(crumbs_ld, ensure_ascii=False)}</script>'
CSS = ('<style id="kkw-css">.kkw-ctl{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:14px 0}.kkw-ctl span{font:600 14px Inter,sans-serif}'
       '.kkw-ctl .kk-btn[aria-pressed="true"]{background:var(--kk-teal)!important;color:#fff!important;border-color:var(--kk-teal)!important}'
       'html[data-theme="dark"] .kkw-ctl .kk-btn[aria-pressed="true"],html[data-theme="dim"] .kkw-ctl .kk-btn[aria-pressed="true"]{color:#06232a!important}'
       '.kkw-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px;margin:12px 0}'
       '.kkw-day ul{display:grid;gap:8px}.kkw-day li{display:grid!important;grid-template-columns:64px 1fr;gap:10px;align-items:center;justify-content:start!important}'
       '.kkw-day img{width:64px;height:48px;object-fit:cover;border-radius:8px}.kkw-day a{font-weight:600;line-height:1.35;color:var(--kk-ink)}'
       '.kkw-meal{display:block;font:700 11px/1.3 Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--kk-mute)}'
       '.kkw-msg:empty{display:none}.kkw-cards>div span a{color:var(--kk-teal)}'
       '@media print{.kkw-day img{display:none}.kkw-day li{grid-template-columns:1fr}.hero-figure,.nav-strip,.related-guides{display:none}}</style>')
REL = [('/kidney-kitchen/', 'Recipes', 'Kidney Kitchen recipes', 'Every dish with a Nutrition Facts label for your plate.'),
       ('/kidney-kitchen/before-you-start', 'Resource', 'Before you start', 'Who should ask first, warning signs, and eating out.'),
       ('/kidney-kitchen/learn', 'Learn', 'Learn to cook', 'Nine short tracks on basics, gentle methods, portions, caregiving and low-salt seasonings.'),
       ('/guides/calc-ckd-nutrition-rx', 'Tool', 'Nutrition Calculator & Meal Planner', 'Daily targets from the same kidney profile.')]
SCRIPTS = ('<script src="/assets/ckd-nutrition-core.js?v=11"></script>\n<script src="/assets/ckd-foods.js?v=13"></script>\n<script src="/assets/ckd-filipino.js?v=2"></script>\n'
           f'<script src="/assets/kidney-kitchen-data.js?v={KV_DATA}"></script>\n<script src="/assets/kidney-kitchen.js?v={KV_JS}"></script>\n'
           f'<script src="/assets/kidney-kitchen-week.js?v={V}"></script>\n<script src="/assets/guide-rail.fda2183cea.js" defer></script>')
out = (head.replace('@@META@@', m) + CSS + '</head>\n' + header + '\n' + hero + '\n' + main + '\n' + L['refs_html'](REFS).replace('These lessons support', 'This page supports')
       + '\n' + related(REL) + '\n' + footer + '\n' + L['APPEAR'] + '\n' + SCRIPTS + '\n</body>\n</html>\n')
open('kidney-kitchen/sample-week.html', 'w').write(out)
print('wrote kidney-kitchen/sample-week.html', len(out))

# ── Links: Kitchen landing (under Plan my week) and Learn landing (idempotent, marked) ──
LAND = 'kidney-kitchen/index.html'
s = open(LAND).read()
s = re.sub(r'<!-- KK-WEEK-START -->.*?<!-- KK-WEEK-END -->', '', s, flags=re.S)
blk = ('<!-- KK-WEEK-START --><p class="kk-small kkw-promo"><b>Not sure where to start?</b> '
       '<a href="/kidney-kitchen/sample-week">Use our sample week</a>: 21 everyday Filipino dishes, breakfast to dinner, ready to load into your planner.</p><!-- KK-WEEK-END -->')
anchor = '<div id="kk-week">'
assert anchor in s, 'Kitchen landing changed: update the anchor in build_sample_week.py'
s = s.replace(anchor, blk + anchor, 1)
open(LAND, 'w').write(s)
print('patched', LAND)
LEARN = 'kidney-kitchen/learn.html'
s = open(LEARN).read()
s = re.sub(r'<!-- KK-WEEK-START -->.*?<!-- KK-WEEK-END -->', '', s, flags=re.S)
cta = '<!-- KK-WEEK-START --><a class="kk-btn alt" href="/kidney-kitchen/sample-week">A sample week</a><!-- KK-WEEK-END -->'
a2 = '<a class="kk-btn alt" href="/kidney-kitchen/">Back to recipes</a>'
assert a2 in s, 'Learn landing changed: update the anchor in build_sample_week.py'
s = s.replace(a2, cta + a2, 1)
open(LEARN, 'w').write(s)
print('patched', LEARN)
