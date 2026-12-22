"""Allergen words in free text (swap texts, ingredient labels).

Used by build_kitchen.py to record which allergens each swap brings in (r['swap_has']), so the page never offers
a swap that holds another allergen the reader selected (Dec 20 2026 fix: the egg swap for tortang talong offered
wheat flour to a reader who had selected Egg and Wheat). Conservative on purpose: a false hit only hides a swap.
"""
import re

ALLERGENS = ['shellfish', 'fish', 'egg', 'peanut', 'tree_nut', 'soy', 'wheat', 'dairy', 'sesame']
KW = {
    'wheat': r'\b(gochujang|cornflakes?|cereal|buns?|croutons?|crust|toast|dough|loaf|flatbread|pancakes?|crepes?|lumpia|pizza|pie|piaya|empanadas?|siopao|dumplings?|flour|wheat|bread|breadcrumbs?|panko|pandesal|pita|noodles?|pasta|spaghetti|macaroni|misua|miki|canton|lomi|couscous|crackers?|wrappers?|toyo|soy sauce|seitan|barley|rye|tortillas?|soba|udon|ramen|biscuits?|cakes?|semolina|batter|oyster sauce|hoisin|teriyaki|worcestershire|malt|bran|cookies?)\b',
    'soy': r'\b(gochujang|tamari|lecithin|tofu|tokwa|soy|soya|toyo|miso|edamame|taho|tempeh|tausi|soybeans?|oyster sauce|hoisin|teriyaki)\b',
    'egg': r'\b(eggs?|egg whites?|yolks?|mayo|mayonnaise|meringue|custard|leche flan|canton)\b',
    'dairy': r'\b(pesto|paneer|raita|milk|cheese|cheddar|parmesan|mozzarella|yogh?urt|butter|ghee|cream|evap|evaporated|kesong puti|whey|casein)\b',
    'fish': r'\b(tanigue|bagoong isda|fish|patis|tuna|tilapia|bangus|galunggong|salmon|cod|mackerel|sardines?|dilis|anchov\w*|pompano|lapu-lapu|grouper|mahimahi|dorado|tamban|tulingan|hito|catfish|maya-maya|snapper|daing|worcestershire|bonito|dashi)\b',
    'shellfish': r'\b(aligue|okoy|shrimps?|prawns?|crabs?|alimasag|squid|pusit|scallops?|clams?|tahong|mussels?|oysters?|oyster sauce|bagoong|alamang|lobster|halaan|seafood)\b',
    'peanut': r'\b(peanuts?|mani|peanut butter|kare-kare sauce)\b',
    'tree_nut': r'\b(pesto|almonds?|cashews?|kasoy|walnuts?|pili|pine nuts?|pecans?|hazelnuts?|pistachios?|macadamia|nuts?)\b',
    'sesame': r'\b(sesame|tahini|linga)\b',
    # meats and alcohol, so a swap never breaks an eating style (a vegetarian is never offered chicken for shrimp)
    'poultry': r'\b(chicken|turkey|manok|duck|itik|quail eggs? meat)\b',
    'pork': r'\b(hotdogs?|kikiam|pork|ham|bacon|lechon|chorizo|longganisa|liempo|chicharon|lard)\b',
    'goat': r'\b(goat|kambing|chevon)\b',
    'beef': r'\b(beef|carne|veal)\b',
    'alcohol': r'\b(wine|beer|rum|mirin|sake|alcohol|brandy|gin)\b',
}
# A mention right after these words is an exclusion ("no soy", "without cheese"), not an ingredient.
NEG = re.compile(r'\b(no|without|instead of|in place of|skip|skips|leave out|free of|not)\b[^.;,]{0,25}$', re.I)
# Gluten-free look-alikes for the wheat words.
GF = re.compile(r'\b(rice|arrowroot|uraro|tapioca|corn|cassava|glass|mung ?bean|sotanghon|bihon|potato|coconut|banana|kamote|oat)[ -](flour|noodles?|starch|tortillas?|wrappers?|paper|cakes?|crackers?)\b', re.I)
PLANT_MILK = re.compile(r'\b(soy|oat|rice|almond|coconut|plant|cashew)[ -]?(milk|cream|yogh?urt|butter)\b', re.I)

# Allergens a product usually carries without saying so. Skipped when the text rules that allergen out
# ("a mayonnaise made without soy", "Check that the bread has no milk").
HIDDEN = [(r'\b(mayo|mayonnaise)\b', ['soy']), (r'\b(bread|breadcrumbs?|bread crumbs|panko|pandesal|buns?|loaf|toast|croutons?|siopao)\b', ['dairy', 'soy']),
          (r'\b(wrappers?|lumpia|siomai|wonton|molo)\b', ['egg']), (r'\bmiso\b', ['wheat']), (r'\bbagoong\b', ['fish'])]


def _neg(text, start):
    """The exclusion before a word ("no", "instead of"), unless a new instruction starts after it."""
    ng = NEG.search(text[max(0, start - 40):start])
    return bool(ng and not re.search(r'\b(use|add|with|put|try|serve|have|then|but)\b', ng.group(0)[len(ng.group(1)):], re.I))


def found(text):
    """Allergens a text brings in. Over-reports rather than under-reports."""
    text = str(text or '')
    gf_spans = [m.span() for m in GF.finditer(text)]
    pm_spans = [m.span() for m in PLANT_MILK.finditer(text)]
    inside = lambda spans, m: any(a <= m.start() and m.end() <= b for a, b in spans)
    out = set()
    for a, rx in KW.items():
        for m in re.finditer(rx, text, re.I):
            if _neg(text, m.start()):
                continue
            w = m.group(0).lower()
            if a == 'wheat' and inside(gf_spans, m):
                continue
            if a == 'dairy' and inside(pm_spans, m):
                continue
            if a == 'egg' and re.match(r'egg ?plant', text[m.start():m.end() + 6], re.I):
                continue
            if a == 'tree_nut' and w in ('nut', 'nuts') and re.search(r'(pea|coco|dough|nut)nuts?$|coconut', text[max(0, m.start() - 6):m.end()], re.I):
                continue
            if a == 'dairy' and w in ('butter', 'cream') and re.search(r'(peanut|nut|apple|cocoa|coconut|shea|cocoa) $', text[max(0, m.start() - 8):m.start()], re.I):
                continue
            out.add(a)
            # plant milk named with its source: soy milk -> soy (caught by the soy rule), almond milk -> tree_nut (caught too)
            break
    if any(not _neg(text, m.start()) for m in re.finditer(r'\b(oats?|oatmeal)\b', text, re.I)): out.add('wheat')  # oats, oat milk, oat flour
    for rx, al in HIDDEN:
        ms = [m for m in re.finditer(rx, text, re.I) if not _neg(text, m.start()) and not inside(gf_spans, m) and not inside(pm_spans, m)]
        for a in al:
            ruled_out = any(_neg(text, m.start()) for m in re.finditer(KW[a], text, re.I))
            if ms and not ruled_out: out.add(a)
    return out
