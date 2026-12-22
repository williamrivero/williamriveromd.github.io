"""New dishes batch 18 (Dec 22 2026, Manila). William: "check for viral recipes from tiktok and youtube that we can adapt for the
kidney kitchen", then "First six" and "write the batch 1-2" (No. 251-262). Dish ideas only: ingredients, amounts, methods and words
are our own. Each was checked against the first 250 recipes. Imports common.py only, so running it touches just these recipes."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
L_RX = ['/guides/calc-ckd-nutrition-rx', 'CKD Nutrition Calculator and Meal Planner']
L_K = ['/guides/potassium-hyperkalemia-ckd', 'Potassium and high potassium']
L_P = ['/guides/phosphorus-ckd', 'Phosphorus and your kidneys']
L_NA = ['/guides/sodium-salt-ckd', 'Salt, sodium and your kidneys']
L_SUGAR = ['/guides/sugar-control-kidney-disease', 'Blood sugar and your kidneys']
L_FLUID = ['/guides/fluid-management-dialysis', 'Fluid between dialysis sessions']
L_FIL = ['/guides/filipino-kidney-foods', 'Filipino foods for CKD: portions and nutrients']
L_RICE = ['/guides/rice-ckd', 'Rice for CKD']
L_BASICS = ['/kidney-kitchen/learn-basics', 'Kidney kitchen basics: how to leach root crops']
L_BANGUS = ['/guides/bangus-ckd', 'Bangus for CKD']
DRY = 'No thin liquid in this dish.'
PLATE = 'Plate by kidney need'
if_ = lambda c, d: {'if': c, 'do': d}
whites = lambda n: [dict(food='egg_white', g=33 * n, label=f'{n} extra egg whites (save the yolks for family plates)', buy_label='Eggs', price='egg_white_medium_pc', per_piece=33, section='Karne at isda')]
thigh = lambda f, n, h, l='chicken thigh, boneless, skin removed': P('chicken_thigh', f, n, h, l, 'Chicken thigh (boneless)')
breast = lambda f, n, h, l='chicken breast, skinless': P('chicken_breast', f, n, h, l, 'Chicken breast (boneless)')
hipon = lambda f, n, h, l='shrimp, peeled and deveined': P('shrimp', f, n, h, l, 'Shrimp')
tilapia = lambda f, n, h, l='white fish fillet (tilapia or cream dory)': P('tilapia', f, n, h, l, 'Tilapia fillet')
egg = lambda n, h=None, l='eggs': I('egg', 50 * n, h or f'{n} medium', l, 'Eggs', 'egg_white_medium_pc', 'Karne at isda', per_piece=50)
ricedry = lambda g, h, l='uncooked long-grain white rice, rinsed': I('rice_raw', g, h, l, 'Rice, uncooked (well-milled)', 'rice_local_wellmilled', 'Bigas at pantry')
carrot = lambda g, h, l: I('carrot', g, h, l, 'Carrot', 'carrot')
bell = lambda g, h, l: I('bell_pepper', g, h, l, 'Bell pepper')
cab = lambda g, h, l: I('cabbage', g, h, l, 'Cabbage', 'cabbage_scorpio')
cuc = lambda g, h, l: I('cucumber', g, h, l, 'Cucumber', 'cucumber')
herbs = lambda g, h, l: I('herbs_fresh', g, h, l, 'Fresh herbs')
spice = lambda g, h, l: I('spices_dried', g, h, l, 'Spices', None, 'Pantry')
turm = lambda g, h: I('turmeric', g, h, 'ground turmeric', 'Ground turmeric', None, 'Pantry')
papr = lambda g, h, l='paprika': I('paprika', g, h, l, 'Paprika', None, 'Pantry')
cala = lambda g, h, l='calamansi juice': I('calamansi', g, h, l, 'Calamansi', 'calamansi')
lemon = lambda g, h, l='lemon juice': I('lemon', g, h, l, 'Lemon')
sugar = lambda g, h, l='sugar': I('sugar', g, h, l, 'Sugar', 'sugar_refined', 'Pantry')
green = lambda g, h, l='green onion, sliced': I('green_onion', g, h, l, 'Green onion')
chili = lambda g, h, l='red chili, sliced': I('chili', g, h, l, 'Chili')
gata = lambda g, h, l='coconut milk (gata)': I('coconut_milk', g, h, l, 'Coconut milk', None, 'Bigas at pantry')
yog = lambda g, h, l='plain unsweetened yogurt': I('yogurt', g, h, l, 'Plain yogurt', None, 'Bigas at pantry')
nsat = lambda g, h, l='canned tomatoes, no salt added, crushed': I('tomatoes_nsa', g, h, l, 'Tomatoes, canned, no salt added', None, 'Bigas at pantry')
tpaste = lambda g, h: I('tomato_paste', g, h, 'tomato paste, no salt added', 'Tomato paste', None, 'Pantry')
butter = lambda g, h, l='unsalted butter': I('butter_unsalted', g, h, l, 'Unsalted butter', None, 'Bigas at pantry')
flour = lambda g, h, l='all-purpose flour': I('flour', g, h, l, 'Flour', None, 'Bigas at pantry')
vin = lambda g, h, l='vinegar': I('vinegar', g, h, l, 'Vinegar', None, 'Pantry')
niyog = lambda g, h, l='fresh grated coconut (niyog)': I('coconut_meat', g, h, l, 'Grated coconut')
yeast = lambda g, h: I('yeast', g, h, 'instant dry yeast', 'Yeast', None, 'Pantry')
beans = lambda g, h, l: I('baguio_beans', g, h, l, 'Baguio beans', 'baguio_beans')
nofl = dict(family=0, nd=0, hd=0, note='No liquid')
sauce = lambda n=10: dict(family=n, nd=n, hd=n, note='Sauce')
HALAL_CH = 'Use halal-certified chicken.'
def dish(slug, title, kicker, cuisine, style, tier, meal, prep, cook, equip, img, alt, summary, why, ings, side, steps, swaps, swf, left, chef, links, tex, method, fl, layers, fluid=nofl, mise=(), extra=None, texnote=DRY, **kw):
    r = dict(slug=slug, title=title, kicker=kicker, cuisine=cuisine, style=style, tier=tier, meal=meal, time=dict(prep=prep, cook=cook), equipment=equip,
             image=img, image_alt='Photograph of ' + alt, summary=summary, why=list(why), ingredients=ings, fluid=fluid, side=side)
    if extra: r['plate_extra'] = {'hd': extra}
    r.update(mise=list(mise), steps=steps, swaps=[if_(*s) for s in swaps], swaps_for=swf, leftovers=left, chef_note=chef, links=links,
             texture=dict(soft=tex[0], minced=tex[1], pureed=tex[2]), texture_note=texnote, method=method, flavor=dict(name=fl, layers=layers), tuned=1, **kw)
    save(r)
S = lambda t, d, **k: dict(t=t, d=d, **k)
LD = 'Lunch or dinner'
C74 = 'Chicken reads 74 °C in the thickest piece.'

BRO = lambda f=200, n=150, h=80: dict(family=f, nd=n, hd=h, note='Broth')
bonein = lambda f, n, h, l: P('chicken', f, n, h, l, 'Chicken, cut up (bone in)', 'chicken_whole', **BONE)
gchick = lambda f, n, h, l='ground chicken breast': P('chicken_breast', f, n, h, l, 'Ground chicken')
tofu = lambda f, n, h, l: P('tofu', f, n, h, l, 'Firm tofu (tokwa)')
bay = lambda: I('bay_leaf', 0.6, '3 leaves', 'bay leaves', 'Bay leaf', None, 'Pantry')
corns = lambda g, h, l: I('cornstarch', g, h, l, 'Cornstarch', None, 'Pantry')
bsug = lambda g, h, l='brown sugar': I('brown_sugar', g, h, l, 'Brown sugar', None, 'Pantry')
raisins = lambda g, h: I('raisins', g, h, 'raisins', 'Raisins', None, 'Bigas at pantry')
peas = lambda g, h: I('peas', g, h, 'frozen green peas', 'Green peas (frozen)', None, 'Bigas at pantry')
milk = lambda g, h, l='fresh milk': I('milk', g, h, l, 'Fresh milk', None, 'Bigas at pantry')
rflour = lambda g, h, l='rice flour': I('rice_raw', g, h, l, 'Rice flour', None, 'Bigas at pantry')
malag = lambda g, h: I('malagkit', g, h, 'glutinous rice flour', 'Glutinous rice', 'rice_local_glutinous', 'Bigas at pantry')
crumbs = lambda g, h, l='plain bread crumbs': I('bread_crumbs', g, h, l, 'Bread crumbs', None, 'Bigas at pantry')
white = lambda n=1, l='egg white, to bind': I('egg_white', 33 * n, f'{n} large', l, 'Eggs', 'egg_white_medium_pc', 'Karne at isda', per_piece=33)
canpine = lambda g, h, l='canned pineapple tidbits, drained': I('pineapple_canned', g, h, l, 'Pineapple tidbits, canned', None, 'Bigas at pantry')
saba = lambda g, h, l: I('saba', g, h, l, 'Saba', 'saba', 'Prutas')
tapioca = lambda g, h, l: I('sago', g, h, l, 'Tapioca starch', None, 'Bigas at pantry')
atsuete = lambda g, h: I('annatto', g, h, 'atsuete (annatto) powder', 'Atsuete', None, 'Pantry')
HALAL = 'Naturally halal.'
HIK = 'High potassium (above 5.5)'


rpaper = lambda g, h, l: I('bihon', g, h, l, 'Rice paper', None, 'Bigas at pantry')
wrap = lambda g, h, l, b: I('wrappers', g, h, l, b, None, 'Bigas at pantry')
lett = lambda g, h, l: I('lettuce', g, h, l, 'Lettuce')
tom = lambda g, h, l: I('tomato', g, h, l, 'Tomato', 'tomato')
say = lambda g, h, l: I('sayote', g, h, l, 'Sayote', 'sayote')
biscuit = lambda g, h, l: I('biscuit_plain', g, h, l, 'Plain biscuits', None, 'Bigas at pantry')
sesame = lambda g, h, l='toasted sesame seeds': I('sesame_seeds', g, h, l, 'Sesame seeds', None, 'Pantry')
L_EGG = ['/kidney-kitchen/learn-basics', 'Kidney kitchen basics']
BENTO = 'Lunch, merienda or a party table'

# 251
dish('siomai-lasagna-chicken-cabbage', 'Siomai lasagna with chicken and cabbage', 'Filipino-Chinese · Viral dumpling lasagna', 'Filipino', 'Creative', 'Sakto', 'Lunch, dinner or a party table', 25, 25, 'Steamer, 18 cm heatproof dish',
 'kk-siomai-lasagna', 'a scoop of layered steamed dumpling wrappers with ground chicken and cabbage, topped with green onion, golden garlic and chili oil, beside white rice',
 'All the taste of siomai with none of the folding. Wrappers, ground chicken and cabbage are stacked like lasagna, steamed in one dish and finished with chili-garlic oil and calamansi.',
 ['Many versions use canned giniling or a pour of soy sauce at the end. This one has fresh ground chicken and 1 teaspoon of reduced-sodium soy sauce for the whole dish.', 'Wrappers carry hidden salt, so there are only four thin layers. Cabbage does the rest of the filling up.', 'Steaming keeps it soft and juicy, with nothing browned.'],
 [gchick(64, 22, 56), cab(240, '¼ large head', 'cabbage, finely shredded'), carrot(60, '1 small', 'carrot, finely grated'), green(24, '4 stalks', 'green onion, sliced: some for the top'), garlic(24, '8 cloves', 'garlic, minced: most of it for the chili oil'), ginger(8, '1 small piece', 'ginger, grated'), white(), corns(8, '1 tbsp', 'cornstarch'), wrap(80, '20 small', 'siomai or molo wrappers', 'Molo wrappers'), toyo(6, '1 tsp'), pepper(), chili(6, '2 pieces', 'red chili, minced'), oil(41, '3 tbsp'), cala(40, '8 pieces'), water(80, '⅓ cup', 'water, to wet the wrappers')],
 RICE,
 [S('Soften the cabbage', 'Pour boiling water over the cabbage, wait 2 minutes, drain, and squeeze it dry in a clean cloth.', cue='Limp and dry to the touch.', kidney='Some potassium leaves with the water. Our label does not count that, so the real number is a little lower.'),
  S('Mix the filling', 'Stir the chicken, cabbage, carrot, most of the green onion, 1 teaspoon of the garlic, ginger, egg white, cornstarch, soy sauce, pepper and 1 tablespoon oil until sticky.', cue='Holds together when pressed.'),
  S('Layer', 'Oil the dish. Dip each wrapper in water and lay 5 on the bottom, overlapping. Spread a third of the filling. Repeat twice, then finish with the last 5 wrappers and 2 tablespoons water on top.', chef='Dip every wrapper. A dry one stays tough in the middle.'),
  S('Steam', 'Cover the dish loosely with foil and steam over gently boiling water for 25 minutes.', cue='Wrappers see-through; 74 °C in the center.'),
  S('Make the chili-garlic oil', 'Warm the rest of the oil over low heat with the rest of the garlic and the chili for 6 to 8 minutes.', cue='Garlic pale gold and crisp.'),
  S(PLATE, 'Each plate gets 1 cup rice, a quarter of the dish, calamansi and 1 teaspoon of chili-garlic oil. Before you layer, set aside part of the filling so pre-dialysis plates get about 22 g of raw-weight chicken, dialysis plates 56 g and family plates 64 g. Dialysis plates also get 2 scrambled egg whites.', chef='Cooking for different needs? Layer it in small bowls, one per person.', kidney='Season with calamansi, not more soy sauce.')],
 [('Low salt goal', 'Use 3 wrapper layers instead of 4 and leave out the soy sauce.'), (HIK, 'Leave out the carrot and boil the cabbage 3 minutes before you squeeze it.')],
 {'wheat': 'Layer with softened rice paper instead of wrappers, and use a pinch of salt instead of the soy sauce.', 'egg': 'Use 1 more tablespoon cornstarch to bind, choose egg-free wrappers, and skip the egg whites.', 'soy': 'Use a pinch of salt instead of the soy sauce.', 'poultry': 'Use finely chopped shrimp or white fish.', 'halal': HALAL_CH},
 'Refrigerate within 2 hours and eat within 3 days. Steam 8 minutes to reheat, until hot all the way through.', 'Let it stand 5 minutes before you scoop. The layers settle and hold.', [L_NA, L_P, L_RX],
 ('Serve a soft scoop with a spoon of warm broth, without the crisp garlic.', 'Mash the filling to 4 mm with warm unsalted broth, without the wrappers.', 'Blend the filling with warm unsalted broth until smooth, then sieve.'), ['Steam'], 'Garlic, chili and calamansi', ['Ginger and green onion in the filling.', 'Slow chili-garlic oil.', 'Calamansi at the table.'], extra=EGG_HD)

# 252
dish('dirty-cabbage-chicken-rice', 'Dirty cabbage with chicken and rice', 'American South · Viral one-pan dinner', 'American (Creole)', 'Comfort', 'Tipid', LD, 15, 25, 'Wide pan with lid',
 'kk-dirty-cabbage', 'tender cabbage pieces tossed with browned ground chicken, green bell pepper and paprika-colored rice in a wide pan',
 'Think dirty rice with a whole lot more cabbage. Everything cooks in one pan with paprika, thyme and plenty of garlic, and the rice soaks up the juices.',
 ['The usual pan has sausage and bottled Cajun seasoning, which is often mostly salt. This spice mix has none; the only salt is a measured ⅙ teaspoon for four.', 'Cabbage is one of the lower-potassium vegetables, so there is room for a big serving.', 'Just ¼ cup of no-salt-added tomato gives the color without much potassium.'],
 [gchick(88, 34, 62), cab(300, '¼ large head', 'cabbage, in 3 cm pieces'), bell(60, '½ large', 'green bell pepper, diced'), I('celery', 40, '1 stalk', 'celery, diced', 'Celery', 'celery'), onion(100, '1 large', 'onion, chopped'), garlic(18, '6 cloves'), nsat(60, '¼ cup'), papr(3, '1½ tsp'), spice(2, '1½ tsp', 'dried thyme, oregano and a pinch of cayenne'), pepper(1.2, '½ tsp'), vin(10, '2 tsp'), salt(1, '⅙ tsp'), oil(41, '3 tbsp'), green(16, '3 stalks'), water(60, '¼ cup')],
 RICE,
 [S('Mix the spices', 'Stir together the paprika, thyme, oregano, cayenne and black pepper.', kidney='This replaces bottled Cajun seasoning. If you buy one, choose a jar with 0 mg sodium and no potassium chloride.'),
  S('Brown the chicken', 'Warm 2 tablespoons oil over medium heat. Press the chicken into the pan, leave it 2 minutes, then break it up and cook 4 minutes. Lift it out.', cue='Light gold in spots, no pink; 74 °C.'),
  S('Start the base', 'Add the rest of the oil and cook the onion, celery and bell pepper 4 minutes. Stir in the garlic and spices for 30 seconds.', cue='Soft, red and fragrant.'),
  S('Cook the cabbage', 'Add the cabbage, tomato, water and salt. Cover and cook over medium-low heat 10 minutes, stirring twice.', cue='Tender, with a little bite.', chef='Scrape the bottom as the cabbage lets go of its water. That color is the flavor.'),
  S('Bring it together', 'Return the chicken, stir in the vinegar and cook uncovered 2 minutes. Top with green onion.', cue='Almost no liquid left in the pan.'),
  S(PLATE, 'Each plate gets 1 cup rice, stirred into a quarter of the cabbage. Pre-dialysis plates get about 34 g of raw-weight chicken, family plates 88 g, and dialysis plates 62 g with 2 scrambled egg whites.', kidney='Weigh or measure the rice before you stir it in, so each plate stays the right size.')],
 [(HIK, 'Boil the cabbage 5 minutes in plenty of water, drain it well, then add it to the pan. Leave out the tomato.'), ('Diabetes', 'Have two-thirds of the rice and more cabbage.')],
 {'poultry': 'Use crumbled firm tofu (contains soy).', 'egg': 'On dialysis, have a little more chicken instead of the egg whites.', 'halal': HALAL_CH},
 'Refrigerate within 2 hours and eat within 3 days. Reheat in a pan until steaming.', 'Cut the cabbage in pieces, not shreds. It stays silky and does not turn to mush.', [L_K, L_NA, L_RX],
 ('Cook the cabbage 20 minutes until very soft and serve with soft, moist rice.', 'Mince the chicken and very soft cabbage to 4 mm with a little thickened pan juice, over soft rice.', 'Blend the chicken and soft cabbage with warm water until smooth, then sieve.'), ['Stir-fry', 'Simmer'], 'Paprika, thyme and sweet cabbage', ['Chicken browned lightly first.', 'Spices warmed in oil.', 'A little vinegar at the end.'], extra=EGG_HD)

# 253
dish('rice-paper-chicken-nuggets', 'Rice paper chicken nuggets', 'International · Viral crisp bites, no frying', 'International', 'Creative', 'Sakto', 'Lunch, baon or merienda', 30, 18, 'Air fryer or oven, baking paper',
 'kk-rice-paper-nuggets', 'bite-size golden rice paper rolls filled with chicken beside a small cup of pale yogurt dip and cucumber slices',
 'Seasoned chicken rolled in rice paper, snipped into bites and air-fried until the outside crackles. The dip is cool yogurt with calamansi and garlic.',
 ['Frozen nuggets often have added salt and phosphate. Fresh ground chicken has neither; check that the pack says no added solution.', 'Rice paper turns crisp with a brush of oil, so there is no breading and no deep fryer.', 'The yogurt dip replaces bottled sauce, which can add several hundred milligrams of sodium.'],
 [gchick(80, 28, 64), rpaper(72, '8 sheets', 'rice paper sheets (22 cm)'), green(24, '4 stalks', 'green onion, finely sliced'), garlic(12, '4 cloves'), ginger(6, '1 small piece', 'ginger, grated'), white(), papr(2, '1 tsp'), pepper(), toyo(5, '1 tsp'), oil(34, '2½ tbsp', 'cooking oil: 1 tbsp in the mix, the rest to brush'), yog(80, '⅓ cup', 'plain unsweetened yogurt, for the dip'), cala(10, '2 pieces'), cuc(160, '1 medium', 'cucumber, sliced')],
 RICE,
 [S('Mix the filling', 'Stir the chicken, green onion, three-quarters of the garlic, ginger, egg white, paprika, pepper, soy sauce and 1 tablespoon oil until sticky.', chef='Cook a teaspoon of the mix in a pan to check the taste. Never taste it raw.'),
  S('Roll', 'Dip a sheet of rice paper in water for 3 seconds and lay it flat. Put a line of filling along one edge, fold in the sides and roll up tightly.', cue='Soft and sticky, not mushy.'),
  S('Cut', 'Snip each roll into 5 bites with oiled scissors. Brush all over with oil and set on baking paper, not touching.', chef='Leave space between them. Rice paper sticks to rice paper.'),
  S('Air-fry', 'Air-fry at 180 °C for 14 to 16 minutes, turning once, or bake at 200 °C for 22 to 25 minutes.', cue='Crisp and light gold; 74 °C inside. Stop before it turns dark brown.'),
  S('Make the dip', 'Stir the yogurt with the calamansi juice and the rest of the garlic.'),
  S(PLATE, 'Each plate gets 1 cup rice, 10 bites, cucumber and 1½ tablespoons of dip. Roll thin lines of filling for pre-dialysis plates (about 28 g of raw-weight chicken each) and fuller ones for dialysis (64 g) and family plates (80 g). Dialysis plates also get 2 scrambled egg whites.', kidney='Having it as merienda? Leave out the rice and eat half the bites.')],
 [('High phosphorus', 'Use calamansi and chili for dipping instead of yogurt.'), ('No air fryer', 'Bake on a rack over a tray so the bottoms crisp too.')],
 {'dairy': 'Dip in calamansi with a little garlic and chili.', 'egg': 'Bind with 1 tablespoon cornstarch and skip the egg whites.', 'soy': 'Use a pinch of salt instead of the soy sauce.', 'wheat': 'Use a pinch of salt instead of the soy sauce.', 'poultry': 'Use finely chopped shrimp or white fish.', 'halal': HALAL_CH},
 'Best right away; the shell softens as it sits. Refrigerate within 2 hours, eat within 2 days, and crisp again 5 minutes in the air fryer.', 'Cold water for the rice paper, not hot. It gives you time to roll before it sticks.', [L_P, L_NA, L_RX],
 ('Serve the cooked filling as soft balls without the rice paper, with dip.', 'Mash the filling balls to 4 mm with the yogurt dip, without rice paper.', 'Blend the filling balls with warm unsalted broth until smooth.'), ['Air fry', 'Bake'], 'Garlic, ginger and cool yogurt', ['Green onion and ginger in the chicken.', 'Crackly rice paper.', 'Calamansi in the dip.'], extra=EGG_HD, texnote='The rice paper is crisp outside and chewy inside. If you have trouble chewing or swallowing, use the softer versions here.')

# 254
dish('smashed-cucumber-salad', 'Smashed cucumber salad', 'Chinese · Viral crunchy side', 'Chinese', 'Classic', 'Tipid', 'Side, lunch or dinner', 15, 2, 'Rolling pin or flat side of a knife, bowl',
 'kk-smashed-cucumber', 'craggy pieces of smashed cucumber with garlic, chili flakes and a few sesame seeds on a small plate',
 'Hit it, tear it, dress it. Smashing gives cucumber rough edges that catch the garlic and vinegar, so a very small amount of soy sauce tastes like more.',
 ['One popular version uses ¼ cup of regular soy sauce. This uses 2 teaspoons of the reduced-sodium kind for four plates.', 'Most recipes salt the cucumber first. Here it drains in a colander instead, so no salt goes in.', 'Cucumber is mostly water and low in potassium for the size of the serving.'],
 [cuc(400, '2 large', 'cucumbers'), garlic(12, '4 cloves'), vin(30, '2 tbsp', 'rice vinegar or cane vinegar'), toyo(12, '2 tsp'), sugar(8, '2 tsp'), spice(1, '½ tsp', 'chili flakes'), sesame(4, '1½ tsp'), oil(14, '1 tbsp')],
 None,
 [S('Smash', 'Wash and dry the cucumbers. Lay them on a board and press or tap with a rolling pin until they crack. Pull or cut into bite-size pieces.', cue='Cracked open, not crushed flat.', chef='Cover it with a clean cloth first, so the seeds do not fly.'),
  S('Drain', 'Leave the pieces in a colander for 10 minutes and throw away the liquid.', kidney='This keeps the dressing from getting watery and takes away a little fluid.'),
  S('Warm the garlic', 'Warm the oil over low heat. Take it off the heat, stir in the garlic and chili flakes, and wait 1 minute.', cue='Fragrant, still pale.'),
  S('Dress', 'Stir the vinegar, soy sauce and sugar into the garlic oil. Toss with the cucumber just before eating and top with the sesame seeds.'),
  S('Serve', 'Everyone gets the same: a quarter of the salad, about ¾ cup. Lift it out with a slotted spoon.', kidney='It has almost no protein. Have it beside fish, chicken or egg and rice.')],
 [('Fluid limit', 'Leave the dressing in the bowl and count the cucumber: it is mostly water.'), ('Diabetes', 'Leave out the sugar or use half.')],
 {'soy': 'Use a pinch of salt instead of the soy sauce.', 'wheat': 'Use a pinch of salt instead of the soy sauce.', 'sesame': 'Leave out the sesame seeds.', 'vegan': 'Already vegan.', 'halal': 'Naturally halal with halal-certified soy sauce.'},
 'Best within the hour. Undressed cucumber keeps 1 day in the refrigerator.', 'Chill the cucumbers first. Cold ones crack cleaner and stay crisp.', [L_NA, L_FLUID, L_K],
 ('Peel and seed the cucumber, slice it thin, and let it soften in the dressing 30 minutes.', 'Not suitable: raw cucumber is hard to mince safely. Have soft cooked upo with the same dressing.', 'Not suitable. Blend soft cooked upo with a little dressing instead.'), ['No-cook'], 'Garlic, vinegar and chili', ['Garlic bloomed in warm oil.', 'Vinegar for sharpness.', 'Sesame on top.'], fluid=sauce(10), texnote='Raw cucumber is crunchy and watery. If you have trouble swallowing, use the soft version here.')

# 255
dish('two-ingredient-yogurt-cheesecake', 'Two-ingredient yogurt cheesecake cups', 'Japanese-inspired · Viral no-bake dessert', 'International', 'Creative', 'Tipid', 'Dessert or merienda', 10, 0, '4 small cups, plastic wrap',
 'kk-yogurt-cheesecake', 'a small glass cup of thick white yogurt with plain biscuits standing in it, one spoonful taken out to show a soft cake-like layer',
 'Push plain biscuits into yogurt, leave it overnight, and the biscuits turn soft and cakey while the yogurt thickens. It tastes surprisingly close to cheesecake, with no cream cheese and no oven.',
 ['The viral version uses a whole tub of Greek yogurt and a pack of cookies. This is a small cup: 75 g of yogurt and 20 g of biscuits.', 'It counts as your dairy for the day. Yogurt has natural phosphorus and potassium, so the cup size is what makes it fit.', 'Plain biscuits are not all the same. Skip packs with "phosphate" in the ingredient list.'],
 [yog(300, '1¼ cups', 'thick plain unsweetened yogurt, pasteurized'), biscuit(80, '16 small', 'plain tea biscuits or animal crackers, no cream filling')],
 None,
 [S('Fill the cups', 'Stir the yogurt until smooth and spoon it into 4 small cups, about 5 tablespoons each.', cue='No lumps; thick enough to hold a biscuit upright.'),
  S('Add the biscuits', 'Push 4 biscuits into each cup until the yogurt covers most of them.', chef='Stand them up with a little yogurt between each one, so every biscuit softens evenly.'),
  S('Chill overnight', 'Cover and refrigerate at least 8 hours.', cue='A spoon goes through the biscuits as if they were cake.'),
  S('Serve', 'One cup is a serving, the same for everyone. Eat it cold.', kidney='Have it instead of your milk, cheese or other yogurt that day, not on top of them.')],
 [('High phosphorus or high potassium', 'Have half a cup, or choose our apple cinnamon turon instead.'), ('Diabetes', 'Use 2 biscuits in each cup and have it after a meal.'), ('You want it sweeter', 'Stir 1 teaspoon of sugar into each cup.')],
 {'wheat': 'Use plain gluten-free biscuits without added phosphate.', 'halal': 'Choose halal-certified yogurt and biscuits, with no pork gelatin.'},
 'Keeps 2 days in the refrigerator. Do not freeze.', 'If your yogurt is thin, drain it in a clean cloth in the refrigerator for 2 hours first.', [L_P, L_K, L_SUGAR],
 ('Soak until no dry biscuit is left, then stir.', 'Mash the soaked biscuits into the yogurt until no piece is bigger than 4 mm.', 'Blend the soaked biscuits and yogurt until smooth, then sieve.'), ['No-cook'], 'Tangy, creamy and lightly sweet', ['Thick, tangy yogurt.', 'Biscuits turned to soft cake.', 'A night in the refrigerator.'], fluid=dict(family=60, nd=60, hd=60, note='Yogurt'), texnote='Thick and soft once fully soaked. Check that no dry biscuit is left in the middle.')

# 256
dish('garlic-paprika-onion-boil', 'Garlic paprika onion boil', 'American · Viral whole-onion side', 'American (Creole)', 'Comfort', 'Tipid', 'Side, lunch or dinner', 10, 55, 'Oven, foil, small baking dish',
 'kk-onion-boil', 'a soft whole onion opened like a flower in a small dish with red paprika garlic butter and chopped parsley',
 'A whole onion baked in foil until it is sweet enough to eat with a spoon, in the garlicky red butter of a seafood boil. No seafood, no shells, no salty seasoning.',
 ['Seafood-boil seasoning, Cajun salt and lemon pepper are mostly salt. Paprika, garlic, thyme and calamansi give the same red, sharp sauce with almost none.', 'Most versions soak the onion in melted butter. This uses 1 teaspoon per person.', 'Half an onion is the serving, which keeps potassium low.'],
 [I('onion', 360, '2 large', 'onions, peeled and kept whole', 'Onion', 'onion_red_local'), butter(19, '4 tsp', 'unsalted butter, melted'), oil(14, '1 tbsp'), garlic(15, '5 cloves'), papr(4, '2 tsp'), spice(1, '½ tsp', 'dried thyme and a pinch of cayenne'), pepper(), cala(20, '4 pieces'), herbs(4, '2 tbsp', 'parsley, chopped')],
 None,
 [S('Cut the onions', 'Trim the root but leave it on. Cut each onion from the top into 8 wedges, stopping 1 cm above the root so it stays in one piece.', cue='Opens like a flower.'),
  S('Mix the butter', 'Stir the butter, oil, garlic, paprika, thyme, cayenne and pepper.'),
  S('Wrap', 'Set each onion on a square of foil, spoon the butter between the wedges, and close the foil tightly.', chef='Two layers of foil. The steam inside is what cooks the onion.'),
  S('Bake', 'Bake at 190 °C for 50 to 55 minutes. Open the foil carefully, away from your face.', cue='A knife slides in with no resistance; edges soft, not black.'),
  S('Serve', 'Squeeze the calamansi over, add parsley, and cut each onion in half. Everyone gets half an onion and a spoon of the butter.', kidney='A side, not a meal: it has about 1 g of protein. Have it with fish or chicken and rice.')],
 [('No oven', 'Steam the wrapped onions 45 minutes.'), ('Irritable bowel or gas', 'Onion can set this off. Have 2 or 3 petals.')],
 {'dairy': 'Use all oil instead of the butter.', 'vegan': 'Use all oil instead of the butter.', 'halal': HALAL},
 'Refrigerate within 2 hours and eat within 3 days. Chop leftovers into rice or an omelet.', 'Choose flat, wide onions. They open better and cook evenly.', [L_NA, L_K, L_RX],
 ('Take off the outer layer and cut the soft petals short.', 'Mince the soft petals to 4 mm in the garlic butter, without parsley.', 'Blend the soft onion with its butter and a little warm water, then sieve.'), ['Bake'], 'Sweet onion, garlic and paprika', ['Onion baked until jammy.', 'Paprika garlic butter.', 'Calamansi just before eating.'], fluid=sauce(10), texnote='Soft all the way through if fully baked. The outer layer can stay stringy, so take it off.')

# 257
dish('baked-taco-lumpia', 'Baked taco lumpia', 'Filipino-Mexican · Viral party tacos', 'Filipino', 'Creative', 'Sakto', BENTO, 30, 30, 'Pan, oven or air fryer, lined tray',
 'kk-taco-lumpia', 'crisp golden baked lumpia rolls snipped open and filled with ground chicken, lettuce, cucumber, a little tomato and white yogurt sauce',
 'Taco filling in a lumpia wrapper, baked until it shatters, then snipped open and piled with cool lettuce and cucumber. Made for the party table, where everyone tops their own.',
 ['Processed cheese is where the usual version gets much of its sodium and its phosphate additives. A calamansi yogurt sauce gives the creaminess instead.', 'Cumin, oregano and paprika season the chicken, with no packet of taco mix.', 'Baked with a brush of oil, not deep-fried, and topped with more cucumber than tomato.'],
 [gchick(66, 34, 54), wrap(80, '8 large', 'lumpia wrappers', 'Lumpia wrappers'), onion(60, '1 small', 'onion, finely chopped'), garlic(12, '4 cloves'), tpaste(12, '2 tsp'), papr(3, '1½ tsp'), spice(3, '2 tsp', 'ground cumin and dried oregano'), pepper(), corns(4, '1½ tsp', 'cornstarch'), water(80, '⅓ cup'), oil(34, '2½ tbsp'), lett(80, '8 leaves', 'lettuce, shredded'), cuc(100, '½ large', 'cucumber, seeded and diced'), tom(50, '1 small', 'tomato, seeded and diced'), yog(80, '⅓ cup', 'plain unsweetened yogurt, for the sauce'), cala(15, '3 pieces'), herbs(6, '¼ cup', 'cilantro, chopped')],
 None,
 [S('Cook the filling', 'Warm 1 tablespoon oil over medium heat. Cook the onion and garlic 3 minutes, add the chicken and break it up for 5 minutes. Stir in the tomato paste and spices for 1 minute.', cue='No pink; 74 °C.'),
  S('Thicken and cool', 'Stir the cornstarch into the water, add it, and cook 2 minutes. Cool 10 minutes.', cue='Thick, with no loose liquid.', chef='A wet or hot filling tears the wrapper.'),
  S('Roll', 'Put 2 heaped tablespoons of filling on each wrapper, fold in the sides, roll up, and seal with water. Brush with the rest of the oil.'),
  S('Bake', 'Bake at 200 °C for 16 to 18 minutes, turning once, or air-fry at 180 °C for 10 to 12 minutes.', cue='Light gold and crisp.'),
  S('Make the sauce', 'Stir the yogurt, calamansi juice and half the cilantro.'),
  S('Top', 'Snip each roll open along the top. Fill with lettuce, cucumber, tomato, sauce and the rest of the cilantro.'),
  S(PLATE, 'Each plate gets 2 tacos. Put less filling in the pre-dialysis rolls (about 34 g of raw-weight chicken per plate) and more in the dialysis (54 g) and family rolls (66 g). For dialysis plates, stir 2 scrambled egg whites into the filling.', kidney='For a full meal before dialysis, add ½ cup of rice for energy.')],
 [(HIK, 'Leave out the tomato and use more lettuce.'), ('Low salt goal', 'Use 1 wrapper per plate and serve the rest of the filling over rice.')],
 {'dairy': 'Leave out the yogurt sauce and dress the toppings with calamansi and a little oil.', 'wheat': 'Use softened rice paper, brushed with oil, and bake until crisp.', 'egg': 'Choose egg-free wrappers, and on dialysis have a little more chicken instead of the egg whites.', 'poultry': 'Use flaked white fish or shrimp.', 'halal': HALAL_CH},
 'Keep the baked rolls and toppings apart. Refrigerate within 2 hours, eat within 2 days, and crisp the rolls again before serving.', 'Snip with scissors, not a knife. The shell stays whole.', [L_P, L_NA, L_RX],
 ('Serve the filling over soft rice with yogurt sauce, without the shell or raw vegetables.', 'Mash the filling to 4 mm with yogurt sauce, without the shell or raw vegetables.', 'Blend the filling with warm unsalted broth until smooth.'), ['Bake', 'Air fry'], 'Cumin, garlic and cool yogurt', ['Spices warmed with tomato paste.', 'Shattering baked wrapper.', 'Cold, fresh toppings.'], extra=EGG_HD, texnote='The shell is crisp and breaks into sharp pieces. Use the soft version if chewing or swallowing is hard.')

# 258
dish('mille-feuille-cabbage-chicken-nabe', 'Layered cabbage and chicken hot pot', 'Japanese · Viral mille-feuille nabe', 'Japanese', 'Classic', 'Sakto', LD, 25, 25, 'Heavy 20 cm pot with lid',
 'kk-mille-feuille-nabe', 'a round pot packed with upright layers of pale green cabbage and thin sliced chicken in a flower pattern with carrot and green onion',
 'Cabbage leaves and thin chicken stacked, cut and packed upright so the pot looks like a flower. It takes a few minutes of patience and then cooks itself.',
 ['The broth starts as plain water with ginger and dried shiitake, not dashi powder or bouillon. The seasoning goes in a small measured dip.', 'Regular cabbage has less potassium than the usual napa cabbage.', 'Potassium moves from the vegetables into the broth, so most of the broth stays in the pot.'],
 [breast(80, 34, 68, 'chicken breast, skinless, sliced very thin'), cab(400, '⅓ large head', 'cabbage, leaves separated, thick ribs shaved'), carrot(60, '1 small', 'carrot, in thin rounds'), I('shiitake', 6, '2 pieces', 'dried shiitake mushrooms, soaked until soft, squeezed and sliced', 'Dried shiitake', None, 'Bigas at pantry'), ginger(20, '1 thumb', 'ginger, in thin strips'), garlic(9, '3 cloves', 'garlic, sliced'), green(24, '4 stalks'), pepper(), toyo(14, '2½ tsp'), cala(30, '6 pieces'), oil(27, '2 tbsp'), water(720, '3 cups')],
 RICE,
 [S('Soften the leaves', 'Dip the cabbage leaves in boiling water for 1 minute, then drain and pat dry.', cue='Bendable, still green.', kidney='Throw this water away. It takes some potassium with it.'),
  S('Stack', 'Lay down a cabbage leaf, then slices of chicken, then another leaf. Repeat for 3 or 4 layers and cut the stack into 5 cm strips.', chef='Slice the chicken half-frozen. It cuts paper-thin.'),
  S('Pack the pot', 'Stand the strips upright around the edge of the pot, cut side up, and work toward the center until tight. Tuck in the ginger, garlic, carrot and mushrooms.', cue='Snug, so nothing falls over.'),
  S('Simmer', 'Pour in the water and add the pepper and oil. Bring to a gentle simmer, cover and cook 15 to 18 minutes.', cue=C74 + ' Cabbage soft and sweet.'),
  S('Mix the dip', 'Stir the soy sauce with the calamansi juice and 2 tablespoons of the hot broth.', cue='Bright and lightly salty.'),
  S(PLATE, 'Each bowl gets 1 cup rice on the side, a quarter of the cabbage and 1 tablespoon of dip, topped with green onion. Pack a section of the pot for each need: about 34 g of raw-weight chicken for pre-dialysis bowls, 80 g for family and 68 g for dialysis bowls, with 2 egg whites poached in the broth. Pour ½ cup of broth for family and pre-dialysis bowls and ¼ cup for dialysis.', kidney='Broth counts toward your fluid.')],
 [(HIK, 'Boil the cabbage 5 minutes instead of 1, leave out the shiitake, and skip the broth.'), ('Fluid limit', 'Lift out the solids with a slotted spoon and have the dip only.')],
 {'soy': 'Use a pinch of salt in the dip instead of the soy sauce.', 'wheat': 'Use a pinch of salt in the dip instead of the soy sauce.', 'poultry': 'Use thin slices of firm white fish and simmer 10 minutes.', 'egg': 'On dialysis, have a little more chicken instead of the egg whites.', 'halal': HALAL_CH},
 'Refrigerate within 2 hours and eat within 2 days. Reheat to a simmer.', 'Use a pot that is a little too small. Tight packing keeps the flower standing.', [L_K, L_FLUID, L_RX],
 ('Simmer 30 minutes until the cabbage is very soft, and cut it short across the grain.', 'Mince the chicken and very soft cabbage to 4 mm in thickened broth, without ginger strips.', 'Blend the chicken and soft cabbage with a little broth until smooth, then sieve.'), ['Simmer'], 'Clean, gingery and sweet', ['Ginger and garlic between the layers.', 'Dried shiitake for savor.', 'Calamansi-soy dip.'], extra=EGG_HD, fluid=BRO(120, 120, 60), texnote=LIQ)

# 259
dish('baked-egg-katsu-garlic-yogurt', 'Baked egg katsu with garlic yogurt', 'Japanese-inspired · Viral crumbed egg', 'International', 'Creative', 'Tipid', 'Breakfast, lunch or dinner', 15, 16, 'Oven or air fryer, 4 small ramekins or a muffin tin',
 'kk-egg-katsu', 'a round golden crumb-covered baked egg cut open to show a firm yellow yolk, on a thin layer of white garlic yogurt with shredded cabbage and rice',
 'The internet cracks an egg into bread crumbs and deep-fries it with a runny yolk. Ours is baked between two layers of toasted crumbs, cooked through, and set on garlicky yogurt.',
 ['The yolk is cooked firm. That matters after a transplant, on dialysis, and for anyone whose defenses are low.', 'Toasting the crumbs in a little oil first gives a crisp coat without deep-frying.', 'One whole egg each. Yolk holds most of the phosphorus, so extra protein on dialysis comes from egg whites.'],
 [P('egg', 50, 50, 50, 'eggs, one per person', 'Eggs', 'egg_white_medium_pc', per_piece=50), crumbs(50, '¾ cup', 'panko or plain bread crumbs, unsalted if you can find it'), oil(34, '2½ tbsp'), yog(120, '½ cup'), garlic(4, '1 large clove', 'garlic, finely grated'), cala(10, '2 pieces'), cab(240, '3 cups', 'cabbage, finely shredded'), carrot(40, '½ small', 'carrot, finely grated'), herbs(4, '2 tbsp', 'dill or parsley, chopped'), papr(1, '½ tsp'), pepper()],
 RICE,
 [S('Toast the crumbs', 'Stir the crumbs with 2 tablespoons oil and the paprika in a pan over medium-low heat 3 to 4 minutes.', cue='Light gold. They color a little more in the oven.'),
  S('Fill the cups', 'Oil 4 ramekins. Press 1½ tablespoons of crumbs into each, make a hollow, break in an egg, and cover with the rest of the crumbs.', chef='Break the egg into a small cup first, then slide it in. The yolk stays whole.'),
  S('Bake', 'Bake at 190 °C for 14 to 16 minutes, or air-fry at 170 °C for 10 to 12 minutes.', cue='White and yolk both firm; 71 °C in the center.', kidney='No runny yolk, please. Cook it through.'),
  S('Mix the yogurt', 'Stir the yogurt with the garlic, half the calamansi juice and the dill. Leave it at room temperature 10 minutes, no longer than 1 hour.'),
  S('Dress the cabbage', 'Toss the cabbage and carrot with the rest of the calamansi juice and oil, and the pepper.'),
  S(PLATE, 'Each plate gets 1 cup rice, 2 tablespoons of garlic yogurt, one egg and a quarter of the cabbage. Dialysis plates also get 3 egg whites, baked in their own cup or scrambled.', kidney='The yogurt counts toward your dairy for the day.')],
 [('High phosphorus', 'Use 2 egg whites in place of the whole egg, and calamansi instead of the yogurt.'), ('Low salt goal', 'Use half the crumbs, on top only.')],
 {'dairy': 'Serve on the dressed cabbage and leave out the yogurt.', 'wheat': 'Use crushed unsalted rice crackers instead of bread crumbs.', 'halal': HALAL},
 'Eat it fresh. The crumbs go soft in the refrigerator.', 'Let the eggs lose their chill for 10 minutes. Cold eggs leave you with a set white and a raw yolk.', [L_P, L_EGG, L_RX],
 ('Bake the egg without crumbs until firm, then cut it small and serve with yogurt and very soft cooked cabbage.', 'Mash a firm egg to 4 mm with the garlic yogurt, without crumbs or raw cabbage.', 'Blend a firm egg with yogurt until smooth.'), ['Bake', 'Air fry'], 'Crisp crumbs and garlic yogurt', ['Paprika in the crumbs.', 'Garlic and dill in the yogurt.', 'Calamansi on the cabbage.'],
 extra=[dict(food='egg_white', g=99, label='3 extra egg whites (save the yolks for family plates)', buy_label='Eggs', price='egg_white_medium_pc', per_piece=33, section='Karne at isda')])

# 260
dish('garlic-butter-chicken-rolls', 'Garlic butter chicken rolls', 'International · Viral crisp wraps, no cheese', 'International', 'Comfort', 'Sakto', 'Lunch, baon or merienda', 35, 25, 'Nonstick pan, rolling pin',
 'kk-garlic-butter-chicken-rolls', 'golden rice-flour wraps rolled around creamy chicken and cabbage, one cut open, sprinkled with parsley beside a small bowl of white garlic sauce',
 'Lemony garlic chicken rolled in a soft homemade rice-flour wrap and warmed in the pan until the edges crisp. Thick garlic yogurt makes it creamy.',
 ['A store-bought flour tortilla can have more sodium than the filling, and many have phosphate leavening. These rice-flour wraps have a measured pinch of salt and no leavening.', 'Mozzarella and heavy cream are out. Yogurt with a little cornstarch stays creamy when it is warmed.', 'One teaspoon of unsalted butter per person is enough when it goes in last with the garlic.'],
 [breast(80, 28, 66, 'chicken breast, skinless, in 1 cm cubes'), rflour(150, '1 cup'), tapioca(30, '¼ cup', 'tapioca starch'), white(1, 'egg white, for the dough'), water(150, '⅔ cup', 'hot water, for the dough'), cab(160, '2 cups', 'cabbage, finely shredded'), yog(120, '½ cup'), corns(6, '2 tsp', 'cornstarch, for the yogurt'), garlic(18, '6 cloves'), butter(19, '4 tsp'), lemon(15, '1 tbsp'), papr(1, '½ tsp'), pepper(), herbs(8, '¼ cup', 'parsley, chopped'), salt(1, '⅙ tsp'), oil(27, '2 tbsp')],
 None,
 [S('Make the dough', 'Stir the rice flour, tapioca starch and half the salt. Add the hot water and 1 teaspoon oil, stir, cool 5 minutes, then knead in the egg white. Rest 10 minutes, covered.', cue='Smooth, like soft clay.'),
  S('Roll and cook the wraps', 'Divide into 8. Roll each between two sheets of plastic to 15 cm. Cook in a dry pan over medium heat 1 minute per side. Stack under a towel.', cue='A few puffs, still soft.', chef='Keep them covered. Rice wraps dry out fast and crack.'),
  S('Cook the chicken', 'Toss the chicken with the lemon juice, paprika and pepper. Cook in 1 tablespoon oil over medium heat 6 to 7 minutes. Add the cabbage for 2 minutes, then the butter and most of the garlic for 1 minute.', cue=C74),
  S('Make it creamy', 'Stir the cornstarch into the yogurt. Take the pan off the heat and stir in half the yogurt, the rest of the salt and the parsley.', cue='Coats the chicken, not runny.', chef='Off the heat, or the yogurt splits.'),
  S('Roll and crisp', 'Fill the wraps, roll up, and warm them seam side down in the rest of the oil over medium-low heat, 2 minutes per side.', cue='Light gold in spots.'),
  S(PLATE, 'Each plate gets 2 rolls and 1 tablespoon of the leftover yogurt, mixed with the rest of the garlic. Pre-dialysis rolls hold about 28 g of raw-weight chicken per plate, dialysis rolls 66 g and family rolls 80 g. For dialysis plates, add 2 scrambled egg whites to the filling.', kidney='The wraps are your rice for this meal.')],
 [('High phosphorus', 'Use half the yogurt and skip the dip.'), ('No time to make wraps', 'Serve the filling over 1 cup of rice.')],
 {'dairy': 'Use oil for the butter and a little coconut milk for the yogurt.', 'egg': 'Leave out the egg white and add 1 more tablespoon tapioca starch. On dialysis, have a little more chicken.', 'poultry': 'Use small shrimp or white fish cubes.', 'halal': HALAL_CH},
 'The filling keeps 3 days in the refrigerator. Wraps are best the same day; warm them in a covered pan.', 'Garlic goes in with the butter, at the end. It stays sweet and never burns.', [L_P, L_NA, L_RX],
 ('Serve the filling, cut small, over soft rice.', 'Mince the chicken and soft cabbage to 4 mm in the garlic yogurt, without the wrap.', 'Blend the filling with a little warm water until smooth.'), ['Gentle pan'], 'Garlic butter, lemon and parsley', ['Lemon on the chicken.', 'Garlic softened in butter.', 'Fresh parsley at the end.'], extra=EGG_HD)

# 261
dish('kinamatisang-manok-sayote', 'Kinamatisang manok with sayote', 'Filipino · Chicken in fresh tomato', 'Filipino', 'Comfort', 'Tipid', LD, 15, 40, 'Heavy pot with lid',
 'kk-kinamatisang-manok', 'pieces of chicken and pale green sayote in a light fresh tomato sauce with ginger and green chili, beside white rice',
 'Chicken simmered in its own juices with ripe tomatoes, ginger and a green chili until the sauce turns sweet-sour. Sayote fills the pot without adding much potassium.',
 ['Tomato is the one to measure: about one small tomato per plate.', 'No bouillon cube and no banana ketchup. One teaspoon of patis seasons the whole pot.', 'Sayote is low in potassium and soaks up the sauce.'],
 [bonein(110, 34, 85, 'chicken pieces, skin removed (weight without bone)'), tom(280, '4 small', 'ripe tomatoes, chopped'), say(280, '1 large', 'sayote, peeled, in wedges'), onion(100, '1 large', 'onion, sliced'), garlic(15, '5 cloves'), ginger(20, '1 thumb', 'ginger, in thin strips'), chili(10, '2 pieces', 'green finger chili (siling haba), whole'), patis(6, '1 tsp'), pepper(1, '½ tsp'), sugar(4, '1 tsp'), oil(34, '2½ tbsp'), water(180, '¾ cup')],
 RICE,
 [S('Start the base', 'Warm the oil over medium heat. Cook the ginger, onion and garlic 4 minutes.', cue='Soft and fragrant.'),
  S('Cook down the tomato', 'Add the tomatoes and sugar and cook 6 minutes, pressing with the spoon.', cue='Broken down, oil starting to show at the edges.', chef='Do not rush this step. Slow tomato is what gives the sauce its body.'),
  S('Add the chicken', 'Add the chicken and turn it 3 minutes. Add the water, patis and pepper, cover, and simmer gently 20 minutes.', cue='Tender, almost cooked.'),
  S('Add the sayote', 'Add the sayote and whole chilies. Simmer, partly covered, 8 to 10 minutes.', cue='Sayote tender; ' + C74[0].lower() + C74[1:]),
  S(PLATE, 'Each plate gets 1 cup rice, a quarter of the sayote and 2 tablespoons of sauce. Pre-dialysis plates get 1 small piece of chicken (about 34 g without bone), family plates 1 large piece (110 g), and dialysis plates 1 medium piece (85 g) with 2 egg whites, poached in the sauce.', kidney='Leave the extra sauce in the pot. Much of the tomato potassium is there.')],
 [(HIK, 'Use 2 tomatoes for the whole pot and add 1 tablespoon vinegar for the sourness.'), ('Low salt goal', 'Leave out the patis and squeeze calamansi over the plate.')],
 {'fish': 'Use a pinch of salt instead of the patis.', 'poultry': 'Use thick white fish, added with the sayote for the last 8 minutes.', 'egg': 'On dialysis, have a larger piece of chicken instead of the egg whites.', 'halal': HALAL_CH},
 'Tastes better the next day. Refrigerate within 2 hours and eat within 3 days.', 'Keep the chilies whole for aroma. Slice one open only if you want the heat.', [L_K, L_FIL, L_RX],
 ('Take the chicken off the bone, cut it small, and simmer the sayote until very soft.', 'Mince boneless chicken and soft sayote to 4 mm in the sauce, without ginger strips.', 'Blend the chicken and sayote with some sauce until smooth, then sieve out skins and seeds.'), ['Simmer'], 'Sweet-sour tomato and ginger', ['Ginger first in the oil.', 'Tomato cooked down slowly.', 'Whole green chili for aroma.'], extra=EGG_HD, fluid=sauce(30))

# 262
dish('turmeric-coconut-chicken-broth-bowl', 'Turmeric coconut chicken broth bowl', 'Asian-inspired · Viral broth bowl, measured', 'International', 'Comfort', 'Sakto', LD, 20, 30, 'Pot, small pan',
 'kk-chicken-broth-bowl', 'a wide bowl of rice in a little golden broth topped with shredded chicken, ribbons of cabbage and carrot, green onion and golden garlic oil',
 'A bowl of rice with a little golden broth, shredded chicken and soft vegetables, finished with garlic oil. The toppings are the meal, and the broth is there for comfort.',
 ['Boxed broth, curry paste and gochujang bring most of the salt to a broth bowl. This broth is water, chicken, ginger, turmeric and lemongrass.', 'The broth is measured: ⅔ cup before dialysis, ⅓ cup on dialysis.', 'A few spoons of gata give body, so the broth does not need salt to taste full.'],
 [breast(80, 32, 66), cab(200, '2½ cups', 'cabbage, in thin ribbons'), carrot(60, '1 small', 'carrot, in thin ribbons'), onion(80, '1 medium', 'onion, halved'), ginger(25, '1 large thumb', 'ginger, sliced'), garlic(24, '8 cloves', 'garlic: half crushed for the broth, half sliced for the oil'), I('lemongrass', 10, '1 stalk', 'tanglad, pounded (lift out before serving)', 'Tanglad (lemongrass)'), turm(1.5, '½ tsp'), gata(80, '⅓ cup'), patis(6, '1 tsp'), cala(20, '4 pieces'), chili(4, '1 small'), green(20, '4 stalks'), herbs(8, '¼ cup', 'cilantro, chopped'), pepper(), oil(34, '2½ tbsp'), water(900, '3¾ cups')],
 RICE,
 [S('Simmer the broth', 'Put the chicken, onion, ginger, crushed garlic, tanglad, turmeric, pepper and water in a pot. Bring to a gentle simmer and cook 15 to 18 minutes.', cue=C74, chef='Barely bubbling. The chicken stays juicy and the broth stays clear.'),
  S('Shred and strain', 'Lift out the chicken, rest it 5 minutes and shred it. Strain the broth and simmer it 5 minutes more.'),
  S('Toast the garlic', 'Warm the oil over low heat with the sliced garlic 5 to 6 minutes. Take it off the heat.', cue='Pale gold.'),
  S('Cook the vegetables', 'Add the cabbage and carrot to the broth and simmer 4 minutes. Turn the heat low and stir in the gata and patis.', cue='Soft ribbons; no hard boil once the gata is in.'),
  S(PLATE, 'Each bowl gets 1 cup rice, a quarter of the vegetables, garlic oil, green onion, cilantro, chili and calamansi. Pre-dialysis bowls get about 32 g of raw-weight chicken and ⅔ cup broth, family bowls 80 g and ¾ cup, and dialysis bowls 66 g with ⅓ cup broth and 2 poached egg whites.', kidney='Broth counts toward your fluid. Put the rice and toppings in first, then measure the broth over them.')],
 [('Fluid limit', 'Serve it almost dry, with 3 tablespoons of broth.'), (HIK, 'Boil the cabbage and carrot separately and throw that water away.')],
 {'fish': 'Use a pinch of salt instead of the patis.', 'poultry': 'Use firm white fish, simmered 6 minutes.', 'egg': 'On dialysis, have a little more chicken instead of the egg whites.', 'halal': HALAL_CH},
 'Keep rice and broth apart. Refrigerate within 2 hours and eat within 2 days.', 'Spoon the garlic oil on last. The smell reaches you before the first bite.', [L_FLUID, L_NA, L_RX],
 ('Cook the vegetables very soft and serve with soft rice and finely cut chicken.', 'Mince the chicken and soft vegetables to 4 mm in thickened broth with very soft rice.', 'Blend the chicken, vegetables and a little broth until smooth, then sieve.'), ['Simmer'], 'Ginger, turmeric and toasted garlic', ['Tanglad and ginger in the broth.', 'A little gata for body.', 'Garlic oil and calamansi last.'], extra=EGG_HD, fluid=BRO(180, 160, 80), texnote=LIQ)
