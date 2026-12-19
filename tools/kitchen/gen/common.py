import json, os
OUT = '/home/user/williamrivero/williamriveromd.github.io/tools/kitchen/recipes/'
def I(food, g, household, label, buy, price=None, section='Gulay', **kw):
    d = dict(food=food, g=g, household=household, label=label, buy_label=buy, price=price, section=section); d.update(kw); return d
def P(food, fam, nd, hd, label, buy, price=None, section='Karne at isda', **kw):
    d = dict(food=food, role='protein', plate=dict(family=fam, nd=nd, hd=hd), refuse=kw.pop('refuse', 0), label=label, buy_label=buy, price=price, section=section); d.update(kw); return d
BONE = dict(refuse=0.32, refuse_src='USDA SR Legacy refuse, chicken with bone')
garlic = lambda g=9, h='3 cloves', l='garlic, minced': I('garlic', g, h, l, 'Garlic', 'garlic_imported')
onion = lambda g=80, h='1 medium', l='red onion, sliced': I('onion', g, h, l, 'Red onion', 'onion_red_local')
oil = lambda g=13.6, h='1 tbsp', l='cooking oil': I('oil', g, h, l, 'Cooking oil', 'palm_oil_per_L', 'Pantry')
patis = lambda g=6, h='1 tsp': I('patis', g, h, 'patis (fish sauce), measured', 'Patis', None, 'Pantry')
toyo = lambda g, h: I('toyo_low', g, h, 'reduced-sodium soy sauce, measured', 'Reduced-sodium soy sauce', None, 'Pantry')
pepper = lambda g=0.6, h='1/4 tsp', l='ground black pepper': I('black_pepper', g, h, l, 'Black pepper', None, 'Pantry')
salt = lambda g, h: I('salt', g, h, 'salt, measured', 'Salt', None, 'Pantry')
water = lambda g, h, l='water': dict(food='water', g=g, household=h, label=l, buy_label=None, price=None, section=None, liquid=True)
ginger = lambda g=30, h='2 thumbs', l='ginger, peeled, sliced into thin coins': I('ginger', g, h, l, 'Ginger', 'ginger')
RICE = dict(food='rice_ck', g=158, label='1 cup cooked white rice', price='rice_local_wellmilled', raw_per_cooked=0.3562)
EGG_HD = [dict(food='egg_white', g=66, label='2 extra egg whites (save the yolks for family plates)', buy_label='Eggs', price='egg_white_medium_pc', per_piece=33, section='Karne at isda')]
LIQ = 'Broth is a thin liquid. If your liquids must be thickened, thicken it the way your speech-language pathologist advised.'
def save(r):
    r.setdefault('servings', 4); r.setdefault('for', 'Both')
    json.dump(r, open(OUT + r['slug'] + '.json', 'w'), ensure_ascii=False, indent=1)
