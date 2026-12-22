#!/usr/bin/env python3
"""Cook mode step pictures: assets/kidney-kitchen-cook.js = drawing parts (cook_pics/art.js) + one picture key per step.

Run after build_kitchen.py (it reads the built English recipe pages, because the page's own list items, including the
hidden oats / half-and-half versions, are what Cook mode shows). Tagalog pages have the same list items in the same order.

    python3 tools/kitchen/build_cook_pics.py            # write the bundle
    python3 tools/kitchen/build_cook_pics.py --check    # exit 1 if stale
    python3 tools/kitchen/build_cook_pics.py --list     # every step with its picture key, for review

A picture that does not fit a step: add it to cook_pics/overrides.json as {"slug": {"s3": "pot;fish;l", "m0": ""}}
(s = cooking step, m = "Before you start" line, counted from 0 in page order; "" = no picture).
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ART = ROOT / 'tools/kitchen/cook_pics/art.js'
OVER = ROOT / 'tools/kitchen/cook_pics/overrides.json'
OUT = ROOT / 'assets/kidney-kitchen-cook.js'

# word in the step -> picture. First match at a position wins; order matters only for overlapping words.
FOODS = [
    (r'bell peppers?|capsicum|\bpeppers\b|pepper strips', 'pepper'), (r'green onions?|scallions?|spring onions?|chives', 'scallion'),
    (r'lemongrass|tanglad', 'grass'), (r'bay lea(?:f|ves)', 'bay'), (r'garlic', 'garlic'), (r'onions?|shallots?', 'onion'), (r'ginger|galangal', 'ginger'),
    (r'tomato(?:es)?|cherry tomatoes', 'tomato'), (r'carrots?', 'carrot'), (r'meatballs?', 'ball'), (r'fish balls?', 'wballs'),
    (r'goat|kambing', 'piece'), (r'oysters?|clams?|mussels?|tahong|talaba|halaan', 'scallop'), (r'(?:camote|kamote) tops|talbos ng kamote|mustasa', 'leaf'), (r'hito|catfish|tulingan|tamban|maya-maya|snapper', 'FISH'),
    (r'chicken|turkey|drumsticks?|thighs?|cutlets?', 'CHICKEN'), (r'giniling', 'ground'), (r'salmon', 'salmon'), (r'tuna', 'tuna'),
    (r'fish|tilapia|bangus|fillets?|galunggong|pompano|lapu-lapu|dorado|mahi-mahi', 'FISH'), (r'shrimps?|prawns?', 'shrimp'), (r'squid|pusit', 'squid'),
    (r'crabs?', 'crab'), (r'scallops?', 'scallop'), (r'egg whites?', 'white'), (r'\beggs?\b|yolks?', 'egg'), (r'tofu|tokwa', 'tofu'),
    (r'pechay|kangkong|spinach|lettuce|greens|malunggay|bok choy', 'leaf'), (r'cabbage|slaw|repolyo', 'cabbage'),
    (r'parsley|cilantro|basil|mint|dill|herbs?|rosemary|thyme|sage|oregano|kinchay|celery', 'herb'), (r'chil(?:i|ies|li)\b(?! sauce| flakes)|sili', 'chili'), (r'talong|eggplants?', 'talong'),
    (r'sayote|chayote', 'sayote'), (r'papaya', 'papaya'), (r'upo|patola|cucumbers?|zucchini', 'slice'), (r'sitaw|baguio beans|green beans|(?<!the )(?<!soaked )\bbeans\b', 'BEANS'),
    (r'okra', 'okra'), (r'kalabasa blossoms?|blossoms?|\bflowers?', 'flower'), (r'kalabasa|squash|pumpkin', 'squash'), (r'potato(?:es)?|kamote|sweet potato(?:es)?', 'potato'),
    (r'\bcorn\b', 'corn'), (r'\bpeas\b', 'peas'), (r'broccoli', 'broccoli'), (r'cauliflower', 'cauli'), (r'labanos|radish|singkamas|bamboo', 'radish'),
    (r'togue|sprouts', 'sprouts'), (r'mushrooms?|shiitake', 'mushroom'), (r'ampalaya', 'ampalaya'), (r'calamansi|\blimes?\b', 'citrus'), (r'lemons?\b', 'lemon'), (r'pomelo', 'citrus'),
    (r'pineapple', 'pine'), (r'apples?', 'apple'), (r'saba|bananas?(?! lea)', 'saba'), (r'mango(?:es)?', 'mango'), (r'guavas?', 'guava'), (r'watermelon', 'melon'), (r'langka', 'langka'),
    (r'tamarind|sampalok', 'tama'), (r'toasted coconut|grated coconut|shredded coconut|\bbuko\b|coconut meat|coconut(?! milk| cream| water| oil)', 'flakes'),
    (r'(?:rice |thick )?noodles|bihon|sotanghon|canton|misua|soba|spaghetti|pasta|macaroni', 'NOODLE'), (r'rice (?=flour|paper)|bigas flour', None), (r'sinangag|malagkit|\brice\b', 'RICE'), (r'couscous|panko|bread crumbs|crumbs', 'crumbs'),
    (r'\boats\b', 'oats'), (r'croutons', 'square'), (r'siopao|buns?\b', 'BUN'), (r'toast\b(?= slices)|bread', 'bread'), (r'pita', 'pita'), (r'tortillas?|wrappers?', 'pita'),
    (r'garbanzos|chickpeas', 'chick'), (r'monggo|mung', 'mung'), (r'lentils', 'lentil'), (r'peanuts?(?! butter)|pine nuts|\bnuts\b', 'nuts'), (r'sesame(?! oil)', 'sesame'), (r'sago|pearls|tapioca', 'pearls'), (r'raisins|cranberries', 'raisin'),
    (r'gulaman|jelly|agar', 'jelly'), (r'(?<!peanut )butter(?! chicken)', 'butter'), (r'parmesan|mozzarella|cheese', 'cheese'), (r'cocoa|chocolate', 'choc'), (r'\blato\b|sea grapes', 'lato'), (r'pako', 'herb'),
    (r'patt(?:y|ies)', 'patty'), (r'okoy|fritters?|hash browns?', 'fritter'), (r'lumpia|turon|rolls?(?= (?:in|on|with|seam)|\b)(?<=rolls)', 'roll'), (r'siomai|dumplings?|empanadas?', 'dumpling'),
    (r'logs?\b|embutido|longganisa|sausages?', 'log'), (r'\bdough\b|\bbatter\b', 'dough'),
]
FX = [(re.compile(a, re.I), b) for a, b in FOODS]
SOFT = {'garlic', 'onion', 'ginger', 'herb', 'scallion', 'chili', 'bay', 'grass', 'citrus', 'lemon', 'sesame', 'butter', 'flakes', 'crumbs', 'white'}


def kinds(r):
    f = [i.get('food') for i in r['ingredients']]
    lab = ' '.join(i['label'] for i in r['ingredients']).lower()
    meat = ' '.join(i['label'] for i in r['ingredients'] if re.match(r'chicken|turkey', i.get('food') or '')).lower()
    ck = 'ground' if re.search(r'ground|giniling|minced|chopped fine|finely chopped', meat) else 'piece' if 'chicken_breast' in f and not {'chicken_thigh', 'chicken'} & set(f) else 'drum'
    if ck == 'drum' and re.search(r'thigh[^.]*(?:bite|cubes|strips|sliced|cut in|pieces)|boneless', lab): ck = 'piece'
    fk = 'tuna' if 'tuna' in f else 'salmon' if 'salmon' in f else 'fish' if re.search(r'whole (?:tilapia|bangus|fish|pompano|galunggong)|galunggong|pompano|, whole', lab) else 'fillet'
    nk = 'macaroni' if 'macaroni' in lab else 'glass' if ('sotanghon' in f and 'canton' not in f) or 'bihon' in f or 'misua' in f else 'noodles'
    bk = 'beans' if {'sitaw', 'baguio_beans'} & set(f) else 'mung' if 'monggo_dry' in f else 'chick' if 'chickpeas' in f else 'beans'
    return {'CHICKEN': ck, 'FISH': fk, 'NOODLE': nk, 'BEANS': bk, 'BUN': 'siopao' if 'siopao' in r['slug'] else 'bun', 'RICE': 'rice'}


def foods(text, K):
    text = re.sub(r'\bmilkfish', 'bangus', text, flags=re.I)
    t = re.sub(r'garlic oil|garlic rice|peanut butter|egg noodles|chicken broth|fish sauce|onion powder|garlic powder|cooking oil|egg[- ]wash|banana lea\w+|pepper and|oyster sauce|lemon zest|(?:chicken|fish) bones', lambda m: 'garlic ' if 'garlic oil' in m.group(0) else '_ ', text, flags=re.I)
    t = re.sub(r'(?:set aside|save|keep|without|discard|remove|before adding|no) (?:the )?(?:onion|garlic|bay leaves|bay leaf|skins?)\b', '_', t, flags=re.I)
    hits, used = [], []
    for rx, k in FX:
        for m in rx.finditer(t):
            if any(a < m.end() and m.start() < b for a, b in used): continue
            used.append(m.span())
            if k: hits.append((m.start(), K.get(k, k)))
    out = []
    for _, k in sorted(hits):
        if k not in out: out.append(k)
    return out


def mains(r, K):
    """The dish's own main foods, for steps that say "the vegetables" or name nothing."""
    ing = sorted(r['ingredients'], key=lambda i: (i.get('role') != 'protein', -((i.get('plate') or {}).get('family') or 0)))
    out = []
    for i in ing:
        if re.search(r'\bwater\b|milk|cream|oil|sugar|flour|sauce|vinegar|patis|salt|broth|stock|starch', i['label'], re.I): continue
        for k in foods(i['label'], K)[:1]:
            if k not in out and k not in SOFT - {'white'}: out.append(k)
    return out[:4]


def liquid(t, r):
    t = t.lower().replace('milkfish', ''); lab = ' '.join(i['label'] for i in r['ingredients']).lower()
    if re.search(r'gata|coconut (?:milk|cream)|\bmilk\b|cream|yogurt|mayo', t): return 'cream'
    if re.search(r'cocoa|chocolate', t): return 'choc'
    if re.search(r'tomato(?:es)?(?: paste| sauce)?', t) and re.search(r'tomato sauce|canned|tomatoes_nsa|no-salt', lab): return 'red'
    if re.search(r'turmeric|curry|annatto|atsuete|peanut butter', t): return 'yellow'
    if re.search(r'soy sauce|toyo|brown sugar|marinade|glaze|adobo', t): return 'brown'
    return ''


def dish_liquid(r):
    lab = ' '.join(i['label'] for i in r['ingredients']).lower().replace('milkfish', '')
    if re.search(r'coconut milk|cream|evaporated|milk', lab): return 'cream'
    if re.search(r'tomato sauce|tomato paste|crushed|canned tomato|no-salt tomatoes', lab): return 'red'
    if re.search(r'peanut butter|turmeric|annatto|atsuete|curry', lab): return 'yellow'
    if re.search(r'soy sauce', lab): return 'brown'
    return 'broth'


BAKE = r'\b(?:bake|baking|roast|oven)\b'
def heat(t):
    m = re.search(r'\b(lowest heat|low heat|on low|medium-low|low simmer|medium-high|high heat|gentle|gently)\b', t, re.I)
    if not m: return ''
    w = m.group(1).lower()
    return ' f2' if w in ('medium-high', 'high heat') else ' f0'


def first(t, pats):
    """Scene whose verb comes first in the text."""
    best = None
    for sc, rx in pats:
        m = re.search(rx, t, re.I)
        if m and (best is None or m.start() < best[0]): best = (m.start(), sc)
    return best[1] if best else None


VERBS = [
    ('chill', r'\b(?:refrigerate|chill|overnight|freeze|marinate)\b'),
    ('air', r'\bair[- ]fry'), ('oven', r'\b(?:bake|roast|broil)\b'), ('steam', r'(?<!or )\bsteam\b(?! until| the| 2 min| 3 min)|\bsteam\b'),
    ('blend', r'\b(?:blend|blender|grind)\b'), ('whisk', r'\b(?:whisk|beat)\b'), ('brush', r'\b(?:brush|baste|glaze over)\b'),
    ('squeeze', r'squeeze (?:hard|very dry|dry|out)|squeeze the (?:grated|flakes|bread)|, squeeze\b(?! )'), ('citrus', r'\bsqueeze\b'),
    ('rinse', r'\brinse\b'), ('soak', r'\b(?:soak|bloom)\b'),
    ('pot', r'\b(?:simmer|boil|poach|braise|blanch|ladle in|bring)\b'),
    ('pan', r'\b(?:heat (?:the|half|\d|1|2) ?\w* ?\w* ?oil|warm|saut[eé]|soften|cook|stir-fry|fry|sear|brown|toast|melt|scramble|dry pan|wilt|caramelize)\b'),
    ('wrap', r'\b(?:roll (?:up|tight|each|into a log|tightly)|wrap|fold the sides|seal|on each wrapper)\b'), ('shape', r'\b(?:shape|form|pinch|press into|roll into|with wet hands|cut out)\b'),
    ('dough', r'\bknead\b'), ('board', r'\b(?:slice|chop|cut|shred|flake|dice|peel|mince|grate|pound|julienne)\b'),
    ('bowl', r'\b(?:mix|toss|stir|combine|fold|coat|dredge|dip|rub|mash|dissolve|season|dust|crush|pour)\b'), ('rest', r'\b(?:rest|cool|let stand|turn out)\b'),
    ('drizzle', r'\b(?:scatter|sprinkle|top|drizzle|spoon|garnish|finish with|pour over)\b'), ('plate', r'\b(?:serve|serving|each plate|per plate|per person|divide|arrange|layer|assemble)\b'),
]
WET = r'\b(?:water|broth|simmer|boil|poach|braise|gata|coconut milk|soup|stock)\b'
SOUPY = r'soup|sinigang|tinola|nilaga|\bbroth\b|sinabaw|lugaw|caldo|bulanglang|dinengdeng|pesang|paksiw|laksa|pho|mami|lomi|sopas|batchoy|chao|champorado|binakol|linarang|sinampalukan|tom kha|ramen|porridge|congee|bilo-bilo|ginataang|misua|pochero|halang|curry|stew|dal\b'
TITLE = [
    (r'^(?:leach|throw)', 'leach'), (r'^marinate|^chill|^set$|^soak$', 'chill'), (r'^glaze$|^brush', None), (r'^(?:rest|cool|rise|proof)\b', 'rest'),
    (r'^(?:air[- ]?fry)', 'air'), (r'^(?:bake|roast)\b', 'oven'), (r'^steam\b(?! and| or)', 'steam'),
    (r'^(?:simmer|poach|braise|broth|stew|boil)\b', 'pot'), (r'^(?:saut|stir-fry|aromatics|scramble|sofrito|sear|brown|toast)', 'pan'),
    (r'^(?:wrap|roll)\b', 'wrap'), (r'^shape', 'shape'), (r'^(?:whisk)', 'whisk'), (r'^(?:toss|dress|coat|mix|combine|dredge|dip)\b', 'bowl'),
    (r'^(?:make|mix) the dough|^dough|^knead', 'dough'), (r'^(?:flake|shred|slice|cut|rest and slice)', 'board'), (r'^grind|^blend', 'blend'), (r'^serv', 'serve'),
]


def shaped(r, t):
    """What the dish's own pieces look like once formed (for shaping, baking and steaming)."""
    s = r['slug'] + ' ' + t.lower() + ' '
    for rx, k in ((r'meatball|kofta|bola', 'ball'), (r'fish-balls|palitaw|bilo-bilo', 'wballs'), (r'fresh-spring|sariwa|goi-cuon', 'fresh'), (r'burrito|lumpia|turon|ngohiong|cigar|moron|puto-bumbong|spanish-bread|empanad.{0,3}roll', 'roll'),
                  (r'siopao', 'siopao'), (r'siomai|empanada|gyoza|dumpling|wonton', 'dumpling'), (r'embutido|galantina|longganisa|\blogs?\b|loaf|relleno', 'log'), (r'burger|patt(?:y|ies)|tortang', 'patty'), (r'okoy|ukoy|fritter', 'fritter'),
                  (r'cookies|uraro|sanikulas|piaya|daral|tortilla', 'pita'), (r'sapin|maja|tibok|kutsinta|\bputo\b|bibingka|binungey|flan|ensaymada|custard', 'cake'), (r'everlasting|hardinera', 'log')):
        if re.search(rx, s): return k
    return ''


def scene(r, title, d, cue, kid, ix, prev, K, prep=False):
    d = re.sub(r'\b(?:the )?rest of\b', '', d, flags=re.I); t = (title + '. ' + d) if title else d # "the rest of the oil" is not resting
    tl = t.lower(); fl = foods(t, K); mn = mains(r, K); side = bool(r.get('side')) and 'no rice' not in tl
    therm = ' t' if re.search(r'7[14] ?°C|63 ?°C|16[05] ?°F|145 ?°F', t + ' ' + (cue or '')) else ''
    seg = lambda sc, f, x='': (sc + ';' + ','.join(f[:4]) + ';' + x.strip()).rstrip(';')
    solid = [x for x in fl if x not in SOFT]; sh = shaped(r, '')
    # kidney steps first: the water that is thrown away, then rinsing and squeezing
    if re.search(r'throw (?:the |away )?(?:\w+ )?water|throw the blanching water|discard the water|water you throw away|\bleach\b', t + ' ' + (kid or ''), re.I) and re.search(r'boil|blanch', tl):
        return seg('leach', (solid or mn)[:1] if len(solid) < 2 else solid[:3])
    if re.search(r'blanch|dip the \w+ in boiling', tl) and re.search(r'drain', tl): return seg('leach', (solid or mn)[:3])
    if title and re.match(r'(plate by kidney|serve|serving|bowl|finish and plate|egg and plate|build$|assemble)', title, re.I):
        nd = sum((i.get('plate') or {}).get('nd', 0) for i in r['ingredients'] if i.get('role') == 'protein'); hd = sum((i.get('plate') or {}).get('hd', 0) for i in r['ingredients'] if i.get('role') == 'protein')
        soup = re.search(SOUPY, r['slug'] + ' ' + r['title'].lower()) or (not side and re.search(r'\bbowls?\b', tl))
        pr = [x for i in r['ingredients'] if i.get('role') == 'protein' for x in foods(i['label'], K)[:1]]
        veg = [x for x in mn if x not in pr and x != 'rice']
        starch = [x for x in mn if x in ('noodles', 'glass', 'macaroni', 'crumbs', 'potato', 'bread')]
        if re.search(r'pre-dialysis', tl) and re.search(r'(?<!pre-)dialysis (?:plate|bowl|serving|roll|burrito|bun|dish)', tl) and pr and hd > nd > 0:
            p0 = sh if sh in ('ball', 'wballs', 'patty', 'log', 'roll', 'fresh', 'dumpling', 'siopao', 'fritter') else pr[0]
            n = '1' + str(max(2, min(3, round(hd / nd))))
            return seg('pair', [p0] + (starch or veg)[:1], ('b q' + dish_liquid(r) if soup else 'r' if side else '') + ' n' + n + (' x' if 'egg white' in tl else ''))
        if re.search(r'gulaman|mango-sago|knickerbocker|cooler|shake|salabat$', r['slug']): return seg('cup', solid or mn, 'qcream')
        if soup: return seg('soup', solid or mn, 'q' + dish_liquid(r))
        if sh: return seg('plate', [sh] + [x for x in solid if x in ('leaf', 'cabbage', 'slice', 'tomato')][:1], 'r' if side and 'rice' in tl else '')
        return seg('plate', ([x for x in solid if x != 'rice'] or mn), 'r' if side else '')
    sc = None
    ti = (title or '').lower()
    if ti:
        for rx, k in TITLE:
            if re.search(rx, ti) and k: sc = k; break
    if ti.startswith('signature finish'):
        sc = None
        body = d.lower(); m = [x for x in (mn[:1] or ['rice'])]
        ff = foods(d, K)
        if re.search(r'^(?:squeeze)|squeeze [\w ]*(?:lemon|lime|calamansi)', body): return seg('citrus', [x for x in ff if x in ('citrus', 'lemon')][:1] or ['citrus'], 'm' + '+'.join(m))
        if re.search(r'^(?:warm|toast|heat|cook|in a|soften)', body): sc = 'pan'
        elif re.search(r'^(?:mix|stir|toss|whisk|soak|chop[^.]*mix|slice[^.]*toss|mash)', body): sc = 'bowl'
        else: return seg('drizzle', [x for x in ff if x not in m][:3] or ['herb'], 'm' + '+'.join(m))
        fl = ff
    if sc == 'serve': return seg('plate', [sh] if sh else (solid or mn), 'r' if side and 'rice' in tl else '')
    if sc is None and re.match(r'season\b|season once', ti): # one measured spoon of salt, patis or soy sauce
        return seg('measure', [], 'q' + ('brown' if re.search(r'soy|patis', tl) else '')) if not re.search(r'simmer|cook', tl) else seg('pot' if prev.startswith(('pot', 'soup')) else 'pan', (solid or mn), 'pspoon')
    if sc is None: sc = first(d, VERBS)
    # "Drain" and "rinse" right after boiling noodles or sago
    if sc == 'pot' and re.search(r'\bdrain\b', tl) and not re.search(r'fish|chicken|shrimp|salmon|tuna', tl): return seg('drain', solid or fl or mn)
    if sc is None and re.search(r'\bdrain\b', tl): return seg('drain', solid or fl or mn)
    if sc is None:
        sc = prev.split(';')[0] if re.match(r'(?:add|return|pour|put|stir|top|lift|uncover|cover|turn)', d.lower()) and prev.split(';')[0] in ('pan', 'pot', 'bowl', 'oven') else 'bowl' if prep else (prev.split(';')[0] if prev.split(';')[0] in ('pan', 'pot') else 'plate')
    if sc == 'whisk': return seg('bowl', [x for x in fl if x in ('egg', 'white', 'butter', 'scallion', 'garlic', 'choc')] , 'w q' + (liquid(t, r) or ('yellow' if 'egg' in tl else 'cream')))
    if sc == 'pan' and re.search(WET, tl) and re.search(r'\b(?:simmer|boil|poach|braise)\b', tl) and re.search(r'water|broth|gata|coconut milk|soup|stock', tl) and not re.search(r'tablespoons? water|splash', tl): sc = 'pot'
    if sc in ('bowl', 'drizzle') and not prep and prev.startswith(('pan', 'pot')) and re.match(r'(?:add|return|pour in|stir in|mix in|scatter peas|thicken|season)', d.lower()): sc = prev.split(';')[0]
    if sc == 'bowl' and re.search(r'over (?:low|medium)[- ]?\w* heat|simmer|until (?:thick|glossy)', tl) and not prep: sc = 'pan'
    if sc == 'board' and not prep and re.search(r'^lift out', d.lower()): sc = 'board'
    lq = liquid(t, r)
    if sc in ('oven', 'air', 'steam', 'shape', 'brush', 'rest', 'wrap') and sh:
        named = [x for x in solid if x in ('leaf', 'cabbage', 'cauli', 'broccoli', 'saba', 'potato', 'tofu', 'squash', 'pita', 'mushroom', 'crab')]
        if sc == 'wrap': return seg('wrap', [x for x in fl if x not in (sh, 'pita', 'dough')][:3] or mn[:3], 'k' + (sh if sh in ('roll', 'fresh', 'dumpling', 'siopao', 'log', 'ball') else 'roll'))
        if sc == 'shape': return 'shape;;k' + sh
        fl = named or [sh]; solid = fl
    elif sc == 'wrap': return seg('wrap', [x for x in fl if x not in ('pita', 'dough')][:3] or mn[:3], 'k' + (fl[0] if fl and fl[0] in ('log', 'fillet', 'fish') else 'roll'))
    elif sc == 'shape': return 'shape;;k' + ((solid or [''])[0] if solid and solid[0] in ('ball', 'patty', 'log', 'dumpling', 'dough', 'fritter') else 'patty')
    if sc == 'dough': return 'dough'
    if sc in ('oven', 'air', 'steam', 'brush', 'rest', 'chill', 'soak', 'rinse', 'squeeze'):
        ff = [x for x in (solid or fl) if x not in ('herb', 'sesame', 'white', 'crumbs')] or mn[:1]
        if sc == 'chill' and re.search(r'marinate|refrigerate', tl): ff = solid[:2] or mn[:1]
        x = (' f0' if sc == 'steam' and heat(t) == ' f0' else '') + therm
        if sc == 'soak': x = ''
        return seg(sc, ff[:3], x)
    if sc == 'citrus': return seg('citrus', [x for x in fl if x in ('citrus', 'lemon')][:1] or ['citrus'], 'm' + '+'.join((mn[:1] or ['rice'])))
    if sc == 'pot':
        lid = ' l' if re.search(r'\bcover(?:ed|s)?\b(?! with water)|\blid\b', tl) and not re.search(r'^uncover', tl) else ''
        ff = solid or [x for x in fl if x not in ('butter',)]
        carry = [x for x in (prev.split(';')[1].split(',') if prev.count(';') and prev.split(';')[0] in ('pan', 'pot') else []) if x and x not in SOFT]
        joins = re.match(r'(?:add|stir|return|pour|put|cover|uncover|drop|slide|tip|lower|simmer(?! the eggs))', d.lower()) and not re.search(r'pasta|noodles?$|macaroni|egg|poach', ti)
        for x in (carry if joins else []) + ([] if ff else mn[:2]):
            if len(ff) < 2 and x not in ff: ff = ff + [x]
        q = lq or ('water' if re.search(r'blanch|boil the|unsalted water|boiling water|plenty', tl) else '')
        if not q and re.search(r'^(?:simmer|braise|reduce)', ti): q = {'cream': 'broth'}.get(dish_liquid(r), dish_liquid(r)) if not re.search(SOUPY, r['slug']) else 'broth'
        pr = ' pwater' if re.search(r'\b(?:add|pour in|put)\b[^.]*\bwater\b', tl) and not lid else ' pmilk' if q == 'cream' and re.search(r'(?:add|stir in|pour in)[^.]*(?:coconut milk|gata|milk|cream)', tl) and not lid else ''
        return seg('pot', ff, ('q' + q if q and q != 'broth' else '') + pr + lid + heat(t) + therm)
    if sc == 'pan':
        ff = fl or [x for x in prev.split(';')[1].split(',') if x][:2] if prev.count(';') and prev.startswith(('pan', 'pot')) and not fl else fl or mn[:2]
        sp = ' s' if re.search(r'\bstir|toss|break it up|scramble', tl) else ''
        pr = ' psoy' if re.search(r'(?:add|pour in|stir in)[^.]*(?:soy sauce)', tl) else ' pvinegar' if re.search(r'(?:add|pour in)[^.]*vinegar', tl) else ' pmilk' if re.search(r'(?:add|stir in|pour in|whisk in)[^.]*(?:coconut milk|\bmilk|cream)', tl) else ' poil' if not sp and re.search(r'^(?:heat|warm) (?:the|half|\d)[^.]*oil', d.lower()) else ' pwater' if re.search(r'(?:add|pour in)[^.]*\bwater\b', tl) else ' pspoon' if re.search(r'add[^.]*(?:salt|patis|cumin|spices|sugar)', tl) else ''
        q = lq if re.search(r'sauce|simmer|glaz|milk|cream|syrup|gata|stock', tl) and lq else ''
        return seg('pan', ff, ('q' + q if q else '') + sp + pr + heat(t) + therm)
    if sc == 'blend': return seg('blend', (solid or fl or mn)[:3], 'q' + (lq or ('cream' if re.search(r'rice|flour|chickpea', tl) else 'green')))
    if sc == 'board': return seg('board', (solid + [x for x in fl if x not in solid]) or mn)
    if sc == 'bowl':
        if not fl and not re.search(r'vegetable|everything|filling|all', tl): # a sauce or dressing with nothing solid in it
            return seg('bowl', [], 's q' + (lq or ('oil' if 'oil' in tl else 'cream' if re.search(r'flour|starch|batter', tl) else 'brown' if 'soy' in tl else 'broth')))
        return seg('bowl', fl or mn, 's' + (' q' + lq if lq and re.search(r'marinade|sauce|dressing|batter|milk|yogurt|dip', tl) else ''))
    if sc == 'drizzle': return seg('drizzle', [x for x in fl if x not in mn[:1]][:3] or ['herb'], 'm' + '+'.join(mn[:1] or ['rice']))
    if re.search(SOUPY, r['slug']): return seg('soup', solid or mn, 'q' + dish_liquid(r))
    return seg('plate', ([sh] if sh else []) + ([x for x in solid if x != 'rice'] or ([] if sh else mn)), 'r' if side and 'rice' in tl else '')


def text(x): return html.unescape(re.sub(r'<[^>]+>', '', x)).strip()


def items(page, cls):
    m = re.search(r'<ol class="%s">(.*?)</ol>' % cls, page, re.S)
    return re.findall(r'<li[^>]*>(.*?)</li>', m.group(1), re.S) if m else []


def build(show=False):
    over = json.loads(OVER.read_text()) if OVER.exists() else {}
    src = ART.read_text(); block = src[src.index('var F = {'):src.index('// ── things poured')]
    known = set(re.findall(r'^    (\w+): ', block, re.M))
    out, rows = {}, []
    for f in sorted((ROOT / 'tools/kitchen/recipes').glob('*.json')):
        r = json.loads(f.read_text()); page = (ROOT / 'kidney-kitchen' / (r['slug'] + '.html')).read_text(); K = kinds(r); ov = over.get(r['slug'], {})
        prev, S, M = '', [], []
        for i, li in enumerate(items(page, 'kk-steps')):
            g = lambda rx: (lambda m: text(m.group(1)) if m else '')(re.search(rx, li, re.S))
            t, d = g(r'<h3>(.*?)</h3>'), g(r'<p>(.*?)</p>')
            k = ov.get(f's{i}', scene(r, t, d, g(r'kk-cue">(.*?)</p>'), g(r'note kid">(.*?)</p>'), i, prev, K))
            S.append(k); prev = k; rows.append((r['slug'], f's{i}', k, t + ' | ' + d))
        for i, li in enumerate(items(page, 'kk-mise')):
            d = text(li); k = scene(r, '', d, '', '', i, '', K, prep=True)
            k = ov.get(f'm{i}', k if k.startswith(('leach', 'rinse', 'drain', 'soak', 'squeeze')) else ''); M.append(k); rows.append((r['slug'], f'm{i}', k, d))
        out[r['slug']] = [S, M]
        for k in S + M:
            for x in (k.split(';') + [''])[1].split(','):
                if x and x not in known: raise SystemExit(f'{r["slug"]}: no drawing for food "{x}" in {k}')
    bad = [s + ' ' + k for s, o in over.items() for k in o if s not in out or int(k[1:]) >= len(out[s][0 if k[0] == 's' else 1])]
    if bad: raise SystemExit('overrides.json points at steps that no longer exist: ' + ', '.join(bad))
    if show:
        for a in rows: print(a[0][:26], a[1], '[' + a[2] + ']', a[3][:int(show)])
        return None
    # each distinct key once, steps as indexes: about a third of the size
    keys = sorted({k for v in out.values() for l in v for k in l}); ix = {k: i for i, k in enumerate(keys)}
    data = json.dumps({'k': keys, 'r': {s: [[ix[k] for k in l] for l in v] for s, v in out.items()}}, separators=(',', ':'))
    art = re.sub(r'\n\s*(?://[^\n]*\n\s*)*', '\n', re.sub(r'^/\*.*?\*/\n', '', src, flags=re.S))
    art = re.sub(r'/\*STEPS\*/\{\}/\*END\*/', lambda m: data, art)
    return '/* GENERATED by tools/kitchen/build_cook_pics.py from tools/kitchen/cook_pics/art.js. Do not edit. Loaded only when Cook mode opens. */\n' + art


if __name__ == '__main__':
    if '--list' in sys.argv: build(show=(sys.argv[sys.argv.index('--list') + 1:] or ['110'])[0]); sys.exit()
    new = build(); old = OUT.read_text() if OUT.exists() else ''
    if '--check' in sys.argv: print('cook pictures up to date' if new == old else 'STALE: run tools/kitchen/build_cook_pics.py'); sys.exit(new != old)
    if new != old: OUT.write_text(new)
    print('kidney-kitchen-cook.js', len(new), 'bytes')
