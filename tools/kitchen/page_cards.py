#!/usr/bin/env python3
"""Share cards (og:image / twitter:image) for the Kidney Kitchen pages that are not recipes: the landing page, the
seven resource and planner pages, Learn to cook and its seven tracks, each in English and Tagalog.

    kidney-kitchen/<page>.html     -> images/og/kitchen-pages/<page>-en.jpg
    tl/kidney-kitchen/<page>.html  -> images/og/kitchen-pages/<page>-tl.jpg      (1200 x 630 JPEG, <= 300 KB)

Recipes keep their own dish photo (images/og/kitchen/<slug>.jpg, tools/kitchen/seo_kitchen.py).

    python3 tools/kitchen/page_cards.py                 # draw every card and point the pages at them
    python3 tools/kitchen/page_cards.py --only=dairy    # some pages
    python3 tools/kitchen/page_cards.py --tags          # page tags only, no browser needed
    python3 tools/kitchen/page_cards.py --check         # exit 1 if a tag, a card or a count on a card is out of date

build_kitchen.py, build_lessons.py, build_sample_week.py and tl_pages.py take the image and its description from og(),
so a rebuild keeps them. Counts printed on a card ({n}) are read from the English page; run this again after adding
recipes or lessons. Facebook keeps an old card until the page is scraped again (Sharing Debugger).
"""
import html, io, json, os, re, sys

SITE = 'https://renalcarematters.com'
OUT = 'images/og/kitchen-pages'
K = 'images/kitchen/'
E = html.escape

# accent: panel color behind the label and the second title line. photos: first one is the large one.
# title: lines, the one in *stars* takes the accent. count: regex on the English page for {n}.
TRACK = {'en': 'LEARN TO COOK · TRACK {t}', 'tl': 'MATUTONG MAGLUTO · TRACK {t}'}
LESSONS = r'<[^>]+>\s*(\d+) lessons\s*<'
CARDS = {
 'index': dict(accent='#00766E', layout='mosaic', count='recipes',
   photos=['kk-tinola', 'kk-pancit-bihon', 'kk-basil-chicken', 'kk-arroz-caldo', 'kk-pinakbet', 'kk-steamed-fish'],
   en=('RECIPES FOR CKD AND DIALYSIS', ['Kidney', '*Kitchen*'], '{n} recipes, each with a Nutrition Facts label for your own plate'),
   tl=('MGA RESIPE PARA SA CKD AT DIALYSIS', ['Kidney', '*Kitchen*'], '{n} resipe, may Nutrition Facts label para sa sarili ninyong plato')),
 'before-you-start': dict(accent='#9A3412', layout='one', photos=['images/labs-patient-doctor.webp'], pos='50% 30%', soften='574px 350px 38px 46px',  # blurs the name on the coat
  
   en=('READ THIS FIRST', ['Before', '*you start*'], 'When to ask your doctor, warning signs, and eating out with CKD'),
   tl=('BASAHIN MUNA ITO', ['Bago kayo', '*magsimula*'], 'Kailan magtatanong sa doktor, mga warning sign, at pagkain sa labas')),
 'grocery-list': dict(accent='#3F6212', layout='one', photos=['kk-grocery'], pos='62% 50%',
   en=('MARKET LIST', ['Your', '*grocery list*'], 'Everything for the recipes you picked, with market and supermarket prices'),
   tl=('LISTAHAN SA PALENGKE', ['Ang inyong', '*grocery list*'], 'Lahat ng kailangan sa napili ninyong resipe, may presyo sa palengke at supermarket')),
 'sample-week': dict(accent='#1D4ED8', layout='week', count=r'(\d+) dishes',
   # one dish from each day of the page, Monday to Sunday
   photos=['kk-tinola', 'kk-sarciadong-ampalaya', 'kk-sinigang-isda', 'kk-chicken-adobo-classic', 'kk-pancit-bihon', 'kk-tortang-talong', 'kk-pinakbet'],
   en=('MEAL PLAN FOR CKD', ['A sample', '*week*'], '7 days, {n} Filipino dishes, with potassium, phosphorus, sodium and protein totals'),
   tl=('MEAL PLAN PARA SA CKD', ['Isang sample', '*na linggo*'], '7 araw, {n} lutong Pinoy, may kabuuang potassium, phosphorus, sodium at protina')),
 'dairy': dict(accent='#1E5F8C', layout='one', photos=['kko-dairy'], count=r'(\d+) foods, published',
   en=('KIDNEY KITCHEN GUIDE', ['Dairy', '*choices*', 'for CKD'], '{n} kinds of milk, yogurt, cheese and plant milk compared'),
   tl=('GABAY SA KIDNEY KITCHEN', ['Dairy', '*para sa CKD*'], '{n} klase ng gatas, yogurt, keso at plant milk, pinagkumpara')),
 'fruits-drinks': dict(accent='#B42318', layout='one', photos=['kko-fruits-drinks'], count=r'(\d+) fruits, 12 juices',
   en=('KIDNEY KITCHEN GUIDE', ['Fruits and', '*fruit juices*', 'for CKD'], 'Potassium and sugar in {n} fruits and 12 juices, and the ones to never eat'),
   tl=('GABAY SA KIDNEY KITCHEN', ['Prutas at', '*fruit juice*', 'para sa CKD'], 'Potassium at asukal sa {n} prutas at 12 juice, at ang mga bawal')),
 'beverages': dict(accent='#854D0E', layout='one', photos=['kko-beverages'], count=r'(\d+) drinks, USDA',
   en=('KIDNEY KITCHEN GUIDE', ['Tea, coffee', '*and other*', '*drinks*'], '{n} drinks compared for people with CKD, from milk tea to alcohol'),
   tl=('GABAY SA KIDNEY KITCHEN', ['Tsaa, kape', '*at iba pang*', '*inumin*'], '{n} inumin para sa may CKD, mula milk tea hanggang alak')),
 'rice-swaps': dict(accent='#6B3FA0', layout='one', photos=['kko-rice-swaps'], count=r'(\d+) rices and grains',
   en=('KIDNEY KITCHEN GUIDE', ['Rice swaps', '*for CKD*'], '{n} rices and grains side by side, from adlai to quinoa'),
   tl=('GABAY SA KIDNEY KITCHEN', ['Pamalit', '*sa kanin*'], '{n} klase ng kanin at butil para sa may CKD, mula adlai hanggang quinoa')),
 'learn': dict(accent='#00766E', layout='mosaic', count=r'(\d+) lessons',
   photos=['kkl-basics-limits', 'kkl-techniques-steam', 'kkl-portions-palm', 'kkl-caregivers-raw', 'kkl-flavor-ginisa', 'kkl-preserve-pickle'],
   en=('FREE COOKING LESSONS', ['Learn', '*to cook*'], '9 tracks and {n} short lessons for CKD and dialysis'),
   tl=('LIBRENG ARALIN SA PAGLULUTO', ['Matutong', '*magluto*'], '9 track at {n} maiikling aralin para sa CKD at dialysis')),
 'learn-basics': dict(accent='#00766E', layout='trio', track=1, count=LESSONS,
   photos=['kkl-basics-leach', 'kkl-basics-limits', 'kkl-basics-flavor'],
   en=(None, ['Kidney', '*kitchen basics*'], '{n} lessons: potassium, phosphate additives, salt and hidden fluid'),
   tl=(None, ['Basics ng', '*kidney kitchen*'], '{n} aralin: potassium, phosphate additives, asin at nakatagong tubig')),
 'learn-techniques': dict(accent='#B4410B', layout='trio', track=2, count=LESSONS,
   photos=['kkl-techniques-steam', 'kkl-techniques-stirfry', 'kkl-techniques-bake'],
   en=(None, ['Cook gently,', '*taste more*'], '{n} lessons: steam, braise, simmer, stir-fry, bake and more'),
   tl=(None, ['Lutuin nang', 'marahan,', '*mas malasa*'], '{n} aralin: steam, braise, simmer, stir-fry, bake at iba pa')),
 'learn-portions': dict(accent='#1D4ED8', layout='trio', track=3, count=LESSONS,
   photos=['kkl-portions-palm', 'kkl-portions-plate-nd', 'kkl-portions-fist'], pos='38% 50%',
   en=(None, ['Portions', '*and protein*'], '{n} lessons: how much is enough, before dialysis and on dialysis'),
   tl=(None, ['Portions', '*at protein*'], '{n} aralin: gaano karami ang sapat, bago mag-dialysis at habang nagda-dialysis')),
 'learn-caregivers': dict(accent='#7A3E9D', layout='trio', track=4, count=LESSONS,
   photos=['kkl-caregivers-batch', 'kkl-caregivers-raw', 'kkl-caregivers-texture'],
   en=(None, ['For caregivers', '*and cooks*'], '{n} lessons: food safety, batch prep, allergens and soft textures'),
   tl=(None, ['Para sa', 'caregivers', '*at tagaluto*'], '{n} aralin: food safety, batch prep, allergens at malambot na pagkain')),
 'learn-flavor': dict(accent='#B42318', layout='trio', track=5, count=LESSONS,
   photos=['kkl-flavor-ketchup', 'kkl-flavor-ginisa', 'kkl-flavor-tamarind'],
   en=(None, ['Flavor', '*without the salt*'], '{n} lessons: make your own ginisa mix, ketchup and sinigang powder'),
   tl=(None, ['Lasa kahit', '*bawas ang asin*'], '{n} aralin: gumawa ng sariling ginisa mix, ketchup at sampalok powder')),
 'learn-mealprep': dict(accent='#1E5F8C', layout='trio', track=6, count=LESSONS,
   photos=['kkl-mealprep-plan', 'kkl-mealprep-baon', 'kkl-mealprep-dialysis'],
   en=(None, ['Meal prep', '*and baon*'], '{n} lessons: cook once, store it safely, bring it to dialysis or work'),
   tl=(None, ['Meal prep', '*at baon*'], '{n} aralin: isang luto, ligtas na pagtatago, baon sa dialysis o trabaho')),
 'learn-preserve': dict(accent='#3F6212', layout='trio', track=7, count=LESSONS,
   photos=['kkl-preserve-pickle', 'kkl-preserve-freeze', 'kkl-preserve-dry'],
   en=(None, ['Preserve', '*food safely*'], '{n} lessons: freeze, dry and quick-pickle with little or no salt'),
   tl=(None, ['Ligtas na', 'pag-iimbak', '*ng pagkain*'], '{n} aralin: freeze, patuyo at atchara nang kaunti o walang asin')),
 'learn-prep': dict(accent='#1F6F54', layout='trio', track=8, count=LESSONS,
   photos=['kkl-prep-ref', 'kkl-prep-knife', 'kkl-prep-wash'],
   en=(None, ['Food', '*prep*'], '{n} lessons: knives, washing and soaking, ref shelves, tender meat'),
   tl=(None, ['Paghahanda', '*ng pagkain*'], '{n} aralin: kutsilyo, paghugas at pagbabad, ayos ng ref, malambot na karne')),
 'learn-skills': dict(accent='#8A4B14', layout='trio', track=9, count=LESSONS,
   photos=['kkl-skills-baking', 'kkl-skills-thicken', 'kkl-skills-recipe'],
   en=(None, ['Sauces, baking', '*and fixes*'], '{n} lessons: thick sauces, oils, baking, rescues and your own recipes'),
   tl=(None, ['Sarsa, baking', '*at pagsagip*'], '{n} aralin: malapot na sarsa, mantika, baking at sariling recipe')),
}
DAYS = {'en': ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'], 'tl': ['LUN', 'MAR', 'MIY', 'HUW', 'BIY', 'SAB', 'LIN']}


def page(name, lang):
    return ('tl/' if lang == 'tl' else '') + f'kidney-kitchen/{name}.html'


def count(name):
    """The number printed on the card, from the recipe files or the English page (None when the card has none)."""
    rx = CARDS[name].get('count')
    if not rx: return None
    if rx == 'recipes': return len([f for f in os.listdir('tools/kitchen/recipes') if f.endswith('.json')])
    m = re.search(rx, open(page(name, 'en'), encoding='utf-8').read())
    if not m: sys.exit(f'{name}: the count on the page moved, update CARDS (looked for {rx})')
    return int(m.group(1))


def text(name, lang, n=None):
    c = CARDS[name]; kick, lines, sub = c[lang]
    return kick or TRACK[lang].format(t=c['track']), lines, sub.replace('{n}', str(n if n is not None else ''))


def og(name, lang='en'):
    """(path under images/og/, description of the image) for a page's og:image tags. No counts: those would go stale."""
    kick, lines, _ = text(name, lang)
    t = ' '.join(l.strip('*') for l in lines)
    return f'kitchen-pages/{name}-{lang}.jpg', (f'Kidney Kitchen, track {CARDS[name]["track"]}: {t}' if 'track' in CARDS[name] else {'en': 'Kidney Kitchen: recipes for CKD and dialysis', 'tl': 'Kidney Kitchen: mga resipe para sa CKD at dialysis'}[lang] if name == 'index' else f'Kidney Kitchen: {t}')


def set_tags(t, name, lang):
    path, alt = og(name, lang); url = f'{SITE}/images/og/{path}'
    for attr, key, val in (('property', 'og:image', url), ('property', 'og:image:alt', E(alt)), ('name', 'twitter:image', url)):
        t, k = re.subn(rf'(<meta {attr}="{key}" content=")[^"]*(")', lambda m: m.group(1) + val + m.group(2), t, count=1)
        assert k == 1, (name, lang, key)
    return t


CSS = """
@font-face{font-family:Inter;font-weight:800;src:url(/assets/fonts/inter-pdf/inter-extrabold.ttf)}
@font-face{font-family:Inter;font-weight:600;src:url(/assets/fonts/inter-pdf/inter-semibold.ttf)}
*{box-sizing:border-box}
body{margin:0;width:1200px;height:630px;overflow:hidden;position:relative;background:#FAF7F0;font-family:Inter,sans-serif;color:#071B42}
.l{position:absolute;left:56px;top:46px;width:500px;height:538px;display:flex;flex-direction:column}
.logo svg{width:272px;height:auto;display:block}
.mid{margin:auto 0}
.kick{display:inline-block;background:var(--a);color:#fff;border-radius:8px;padding:9px 15px;font-weight:800;font-size:18px;letter-spacing:.07em;white-space:nowrap}
h1{font-size:76px;line-height:1.03;font-weight:800;margin:22px 0 20px;letter-spacing:-.028em}
h1 span{display:block;white-space:nowrap;width:max-content}
h1 .a{color:var(--a)}
p{font-size:28px;line-height:1.34;margin:0;color:#28344a;font-weight:600}
.foot{font-size:21px;color:#4f5b6e;font-weight:600;white-space:nowrap}
.r{position:absolute;left:588px;right:0;top:0;bottom:0;display:grid;gap:7px;background:#FAF7F0}
.r div{background-size:cover;background-position:center;position:relative;min-width:0;min-height:0}
.one{grid-template:1fr/1fr}
.trio{grid-template:1.62fr 1fr/1fr 1fr}.trio div:first-child{grid-column:1/3}
.mosaic{grid-template:repeat(3,1fr)/1fr 1fr}
.week{grid-template:1.25fr 1fr 1fr/repeat(6,1fr)}
.week div{grid-column:span 2}.week div:first-child{grid-column:span 6}
.week b{position:absolute;left:10px;top:10px;background:#FAF7F0;color:var(--a);font-weight:800;font-size:18px;letter-spacing:.06em;border-radius:6px;padding:5px 10px}
"""
FIT = """async () => { await document.fonts.ready;
  const h = document.querySelector('h1'), k = document.querySelector('.kick'); let s = 76;
  const wide = () => Math.max(...[...h.children].map(e => e.getBoundingClientRect().width));
  while (wide() > 500 && s > 48) h.style.fontSize = (--s) + 'px';
  let q = 18; while (k.getBoundingClientRect().width > 500 && q > 14) k.style.fontSize = (--q) + 'px';
  const m = document.querySelector('.mid').getBoundingClientRect(), l = document.querySelector('.logo').getBoundingClientRect(), f = document.querySelector('.foot').getBoundingClientRect();
  return {size: s, ok: wide() <= 500 && k.getBoundingClientRect().width <= 500 && m.top >= l.bottom + 14 && m.bottom <= f.top - 14}; }"""


def photo(p):
    return p if '/' in p else f'{K}{p}.webp'


def card(name, lang, n):
    c = CARDS[name]; kick, lines, sub = text(name, lang, n)
    h1 = ''.join(f'<span class="a">{E(l.strip("*"))}</span>' if l.startswith('*') else f'<span>{E(l)}</span>' for l in lines)
    pics = ''.join(f'<div style="background-image:url(/{photo(p)}){";background-position:" + c["pos"] if i == 0 and "pos" in c else ""}">'
                   + (f'<b>{DAYS[lang][i]}</b>' if c['layout'] == 'week' else '') + '</div>' for i, p in enumerate(c['photos']))
    if 'soften' in c:
        x, y, w, h = c['soften'].split()
        pics = pics.replace('</div>', f'<i style="position:absolute;left:{x};top:{y};width:{w};height:{h};backdrop-filter:blur(7px)"></i></div>', 1)
    logo = open('brand/care-loop-v2/master/rcm-horizontal-color.svg', encoding='utf-8').read()
    url = 'renalcarematters.com/' + ('tl/' if lang == 'tl' else '') + 'kidney-kitchen' + ('' if name == 'index' else '/' + name)
    fs = min(21, int(500 / (len(url) * .56)))
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>{CSS}</style></head><body style="--a:{c["accent"]}">'
            f'<div class="l"><div class="logo">{logo}</div><div class="mid"><div class="kick">{E(kick)}</div><h1>{h1}</h1><p>{E(sub.replace('-', chr(8209)))}</p></div>'
            f'<div class="foot" style="font-size:{fs}px">{url}</div></div><div class="r {c["layout"]}">{pics}</div></body></html>')


def draw(names):
    sys.path.insert(0, 'tools/og')
    from playwright.sync_api import sync_playwright
    from tool_share_cards import save_jpeg, serve
    import pathlib
    os.makedirs(OUT, exist_ok=True)
    srv = serve(); base = f'http://127.0.0.1:{srv.server_address[1]}/'; bad = []
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome'); pg = b.new_page(viewport={'width': 1200, 'height': 630})
        pg.goto(base + 'brand/README.md')
        for name in names:
            miss = [photo(x) for x in CARDS[name]['photos'] if not os.path.exists(photo(x))]
            if miss: print('SKIPPED', name, 'missing photo', miss); bad.append(name); continue
            for lang in ('en', 'tl'):
                pg.set_content(card(name, lang, count(name)), wait_until='networkidle')
                fit = pg.evaluate(FIT)
                size, q = save_jpeg(pg.screenshot(), pathlib.Path(f'{OUT}/{name}-{lang}.jpg'))
                print(f'{name}-{lang}: {size // 1024} KB q{q}, title {fit["size"]}px' + ('' if fit['ok'] else '  TEXT DOES NOT FIT'))
                if not fit['ok']: bad.append(f'{name}-{lang}')
        b.close()
    srv.shutdown()
    known = json.load(open(f'{OUT}/counts.json')) if os.path.exists(f'{OUT}/counts.json') else {}
    known.update({n: count(n) for n in names if n not in bad})
    json.dump(known, open(f'{OUT}/counts.json', 'w'), indent=1, sort_keys=True)
    return bad


def main():
    only = next((a.split('=', 1)[1].split(',') for a in sys.argv if a.startswith('--only=')), None)
    names = only or list(CARDS)
    check = '--check' in sys.argv; bad = []
    if not check and '--tags' not in sys.argv: bad = draw(names)
    if check:
        known = json.load(open(f'{OUT}/counts.json'))
        bad += [f'{n}: card says {known.get(n)}, page says {count(n)}' for n in names if known.get(n) != count(n)]
    for name in names:
        for lang in ('en', 'tl'):
            if not os.path.exists(f'{OUT}/{name}-{lang}.jpg'):
                bad.append(f'{name}-{lang}: no card'); continue
            f = page(name, lang); t = open(f, encoding='utf-8').read(); new = set_tags(t, name, lang)
            if new != t:
                if check: bad.append(f'{f}: tags')
                else: open(f, 'w', encoding='utf-8').write(new)
    if bad: print('\n'.join(['Problems:'] + bad)); sys.exit(1)
    print(f'{len(names) * 2} cards ok')


if __name__ == '__main__':
    main()
