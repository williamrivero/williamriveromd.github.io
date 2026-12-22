"""New dishes batch 19 (Dec 22 2026, Manila). William: "What about Batch 3-4 of the viral recipes? Also check facebook", then "Batch 3
first" (No. 263-268). Dish ideas only: ingredients, amounts, methods and words are our own. Each was checked against the first 262
recipes. Imports common.py only, so running it touches just these recipes."""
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

okra = lambda g, h, l: I('okra', g, h, l, 'Okra', 'okra')
tuna = lambda f, n, h, l: P('tuna', f, n, h, l, 'Tuna, fresh loin')
talong = lambda g, h, l: I('talong', g, h, l, 'Talong', 'talong')
amp = lambda g, h, l: I('ampalaya', g, h, l, 'Ampalaya', 'ampalaya')
maca = lambda g, h, l='elbow macaroni, dry': I('spaghetti', g, h, l, 'Elbow macaroni', None, 'Bigas at pantry')
mayo = lambda g, h, l='light mayonnaise': I('mayo_light', g, h, l, 'Light mayonnaise', None, 'Bigas at pantry')
lgrass = lambda g, h, l: I('lemongrass', g, h, l, 'Tanglad (lemongrass)')

# 263
dish('chicken-macaroni-salad-light', 'Creamy chicken macaroni salad', 'Filipino · Viral Noche Buena salad', 'Filipino', 'Classic', 'Sakto', 'Party table, lunch or merienda', 25, 20, '2 pots, large bowl',
 'kk-chicken-macaroni-salad', 'a small scoop of chilled macaroni salad with shredded chicken, pineapple, carrot and celery in a light creamy dressing',
 'The sweet, creamy macaroni salad of every Christmas table, with fresh poached chicken and a dressing that is mostly yogurt. Pineapple, celery and carrot keep it juicy and crunchy.',
 ['Ham, cheese cubes and a full jar of mayonnaise bring most of the salt and phosphate additives to the usual bowl. None of them is here except a measured 4 tablespoons of light mayonnaise.', 'Pineapple gives the sweetness, in place of raisins and condensed milk. Raisins are high in potassium for their size.', 'Pasta already counts as your starch, so this plate needs no rice.'],
 [breast(64, 28, 64), maca(220, '1¾ cups'), mayo(60, '4 tbsp'), yog(90, '6 tbsp'), canpine(120, '⅔ cup', 'canned pineapple tidbits in juice, drained'), carrot(60, '1 small', 'carrot, finely diced'), I('celery', 40, '1 stalk', 'celery, finely diced', 'Celery', 'celery'), onion(30, '½ small', 'red onion, minced'), cala(10, '2 pieces'), sugar(4, '1 tsp'), pepper(), water(600, '2½ cups', 'water, for poaching')],
 None,
 [S('Poach the chicken', 'Put the chicken in the water and simmer gently 12 to 15 minutes. Rest it 5 minutes, then shred it finely.', cue=C74, chef='Barely bubbling water keeps breast meat soft.'),
  S('Cook the macaroni', 'Boil the macaroni in plenty of unsalted water until just past firm, about 1 minute longer than the pack says. Add the carrot for the last minute. Drain, rinse under cold water and drain well.', cue='Soft through the middle, not mushy.', kidney='The pack may tell you to salt the water. You do not need it here.'),
  S('Mix the dressing', 'Stir together the mayonnaise, yogurt, calamansi juice, sugar and pepper until smooth.'),
  S('Bring it together', 'Fold the macaroni, carrot, celery, onion and pineapple into the dressing. Keep the chicken separate if plates need different amounts.', cue='Lightly coated, not swimming.'),
  S('Chill', 'Cover and chill at least 1 hour.', chef='It tightens as it chills. Loosen it with a tablespoon of yogurt, not more mayonnaise.'),
  S(PLATE, 'Each plate gets a quarter of the salad, about 1 heaping cup. Stir in about 28 g of raw-weight chicken before dialysis, 64 g on dialysis and 64 g for family. Dialysis plates also get 2 chopped hard-cooked egg whites.', kidney='On a party plate, this is the starch. Have it in place of the rice or pancit, not on top of them.')],
 [('Diabetes', 'Have half the serving beside fish or chicken and vegetables, and leave out the sugar.'), ('High phosphorus', 'Use calamansi and 1 more tablespoon of mayonnaise instead of the yogurt.')],
 {'wheat': 'Use rice macaroni.', 'dairy': 'Leave out the yogurt and use 2 more tablespoons of the same mayonnaise, thinned with a little pineapple juice.', 'egg': 'Use egg-free mayonnaise, and have a little more chicken instead of the egg whites on dialysis.', 'soy': 'Use a mayonnaise made without soybean oil or soy lecithin.', 'poultry': 'Use poached firm white fish.', 'halal': HALAL_CH},
 'Keep it cold. Do not leave it on the table more than 2 hours, or 1 hour on a hot day. Eat within 2 days.', 'Drain the pineapple very well. Its juice is what makes this salad watery the next day.', [L_P, L_NA, L_RX],
 ('Cook the macaroni and carrot until very soft, and leave out the celery and onion.', 'Mince very soft macaroni, carrot and chicken to 4 mm with extra dressing, without celery, onion or pineapple.', 'Blend very soft macaroni and chicken with yogurt and a little water until smooth, then sieve.'), ['Simmer'], 'Pineapple, calamansi and cream', ['Yogurt and calamansi for tang.', 'Pineapple for sweetness.', 'Celery and onion for crunch.'],
 extra=[dict(food='egg_white', g=66, label='2 extra egg whites, hard-cooked and chopped', buy_label='Eggs', price='egg_white_medium_pc', per_piece=33, section='Karne at isda')], texnote='Cold pasta with crunchy vegetables. If you have trouble chewing or swallowing, use the softer versions here.')

# 264
dish('paksiw-na-isda-sa-gata', 'Paksiw na isda sa gata', 'Filipino · Fish in vinegar and coconut milk', 'Filipino', 'Comfort', 'Tipid', LD, 15, 20, 'Wide pan with lid',
 'kk-paksiw-isda-gata', 'a white fish fillet in a thin coconut milk and vinegar sauce with ginger, eggplant and a whole green chili, beside white rice',
 'Fish simmered in vinegar, ginger and garlic, then softened with a little gata. The sauce is sour first and creamy after, and it needs very little patis.',
 ['Vinegar and ginger do the seasoning. One teaspoon of patis is enough for the whole pan.', 'The gata is measured: ½ cup for four plates, and most of the sauce stays in the pan. Coconut milk has potassium and saturated fat.', 'Gentle simmering keeps the fish moist, with nothing fried first.'],
 [tilapia(110, 36, 100), talong(160, '1½ long', 'talong (eggplant), sliced'), onion(80), ginger(25, '1 large thumb', 'ginger, in thin strips'), garlic(15, '5 cloves', 'garlic, crushed'), chili(10, '2 pieces', 'green finger chili (siling haba), whole'), vin(60, '¼ cup', 'cane vinegar'), gata(120, '½ cup'), patis(6, '1 tsp'), pepper(1, '½ tsp', 'whole black peppercorns'), oil(20, '1½ tbsp'), water(160, '⅔ cup')],
 RICE,
 [S('Soak the eggplant', 'Slice the eggplant and leave it in plenty of water for 10 minutes. Drain.', kidney='Some potassium leaves with the water. Our label does not count that, so the real number is a little lower.'),
  S('Start the base', 'Warm the oil over medium-low heat. Cook the ginger, garlic and onion 3 minutes.', cue='Soft and fragrant.'),
  S('Simmer the vinegar', 'Add the vinegar, water, peppercorns and eggplant. Simmer uncovered 5 minutes. Do not stir.', cue='The sharp vinegar smell is gone.', chef='Wait until it boils before you stir. The vinegar mellows as it cooks off.'),
  S('Add the fish', 'Lay the fish and whole chilies on top, cover, and simmer gently 6 to 8 minutes.', cue='Fish is opaque and flakes easily; 63 °C.'),
  S('Finish with gata', 'Lower the heat. Pour in the gata and patis, tilt the pan to mix, and warm 3 minutes.', cue='Steaming, with no hard boil.', chef='Tilt the pan instead of stirring, so the fish stays whole.'),
  S(PLATE, 'Each plate gets 1 cup rice, a quarter of the eggplant and 2 tablespoons of sauce. Pre-dialysis plates get about 36 g of raw-weight fish, dialysis plates 100 g and family plates 110 g.', kidney='Leave the extra sauce in the pan. Do not pour it over the rice.')],
 [(HIK, 'Use upo instead of eggplant and halve the gata.'), ('Low salt goal', 'Leave out the patis and add more ginger and chili.')],
 {'fish': 'Use chicken thigh and simmer it 20 minutes, until 74 °C. Use a pinch of salt instead of the patis.', 'halal': 'Naturally halal with halal-certified patis.'},
 'Refrigerate within 2 hours and eat within 2 days. Warm it gently until steaming, without boiling.', 'Any firm fish works. Ask for thick cuts, which stay moist.', [L_NA, L_K, L_RX],
 ('Choose boneless fish and cook the peeled eggplant until very soft.', 'Flake boneless fish and mince it with soft peeled eggplant to 4 mm in the sauce, without ginger strips.', 'Blend boneless fish and soft peeled eggplant with a little sauce until smooth, then sieve.'), ['Simmer'], 'Vinegar, ginger and gata', ['Vinegar cooked until mellow.', 'Plenty of ginger.', 'Gata at the very end.'], fluid=sauce(30), texnote='Check the fish for bones before you serve it.')

# 265
dish('ginisang-ampalaya-giniling-manok', 'Ginisang ampalaya with ground chicken', 'Filipino · Viral less-bitter ampalaya', 'Filipino', 'Classic', 'Tipid', LD, 20, 15, 'Pot, wide pan',
 'kk-ampalaya-giniling', 'bright green slices of ampalaya sauteed with ground chicken, onion and a little tomato, beside white rice',
 'Thin slices of ampalaya, blanched to take the edge off the bitterness, then sauteed with ground chicken, garlic and a little tomato. Quick, cheap and ready before the rice is.',
 ['The usual pan has oyster sauce or a bouillon cube. Garlic, onion and 1 teaspoon of reduced-sodium soy sauce are enough.', 'Boiling the slices for a minute and throwing the water away takes out some bitterness and some potassium, with no salt rub.', 'Ampalaya is a vegetable here, not a treatment. Keep taking your diabetes medicine as prescribed.'],
 [gchick(76, 32, 62), amp(320, '2 medium', 'ampalaya, seeded and sliced thin'), tom(80, '1 small', 'tomato, chopped'), onion(100, '1 large', 'onion, sliced'), garlic(18, '6 cloves'), toyo(6, '1 tsp'), pepper(1, '½ tsp'), sugar(4, '1 tsp'), corns(4, '1½ tsp', 'cornstarch, to keep the chicken soft'), oil(34, '2½ tbsp'), water(60, '¼ cup')],
 RICE,
 [S('Slice', 'Halve the ampalaya, scrape out the seeds and white pith with a spoon, and slice it 3 mm thin.', chef='Most of the harsh bitterness is in the pith. Scrape until you see pale green.'),
  S('Blanch', 'Boil the slices 1 minute in plenty of unsalted water. Drain, cool under running water and press dry.', cue='Bright green, still firm.', kidney='Our label does not count the potassium that leaves with the water, so the real number is a little lower.'),
  S('Cook the chicken', 'Mix the chicken with the cornstarch, pepper and 1 tablespoon water. Warm 1½ tablespoons oil over medium heat and cook it 5 minutes, breaking it up. Lift it out.', cue='No pink left; 74 °C.'),
  S('Start the base', 'Add the rest of the oil and cook the onion and garlic 3 minutes. Add the tomato and sugar and cook 2 minutes.', cue='Onion soft, tomato breaking down.'),
  S('Bring it together', 'Add the ampalaya, soy sauce and the rest of the water. Toss 2 to 3 minutes, then return the chicken.', cue='Tender with a little bite, almost no sauce.', chef='Do not cover the pan. Trapped steam turns ampalaya dull and more bitter.'),
  S(PLATE, 'Each plate gets 1 cup rice and a quarter of the ampalaya. Pre-dialysis plates get about 32 g of raw-weight chicken, family plates 76 g, and dialysis plates 62 g with 2 scrambled egg whites.', kidney='If you use insulin or a sulfonylurea such as gliclazide or glimepiride, do not skip the rice at this meal. That is when sugar can drop too low.')],
 [(HIK, 'Boil the slices 3 minutes instead of 1 and leave out the tomato.'), ('Diabetes', 'Have two-thirds of the rice and keep the ampalaya portion. Do not take ampalaya capsules or tea without asking your doctor.')],
 {'soy': 'Use a pinch of salt instead of the soy sauce.', 'wheat': 'Use a pinch of salt instead of the soy sauce.', 'poultry': 'Use peeled shrimp, chopped, and cook 3 minutes.', 'egg': 'On dialysis, have a little more chicken instead of the egg whites.', 'halal': HALAL_CH},
 'Refrigerate within 2 hours and eat within 2 days. Reheat in a hot pan for 2 minutes.', 'Lighter green ampalaya with wide ridges is usually milder than the small dark kind.', [L_SUGAR, L_K, L_RX],
 ('Boil the ampalaya 6 to 8 minutes until very soft, and cut it small.', 'Mince very soft ampalaya and the chicken to 4 mm with a little thickened pan juice.', 'Blend very soft ampalaya and the chicken with warm unsalted broth until smooth, then sieve.'), ['Stir-fry'], 'Garlic, sweet onion and mild bitterness', ['Pith scraped away.', 'Onion and tomato for sweetness.', 'Plenty of garlic.'], extra=EGG_HD)

# 266
dish('oven-chicken-creamy-garlic-sauce', 'Oven chicken in creamy garlic sauce', 'Home-style · Viral creamy baked chicken', 'International', 'Comfort', 'Sakto', LD, 15, 35, 'Baking dish, small pan',
 'kk-creamy-oven-chicken', 'a skinless baked chicken thigh under a pale creamy garlic and black pepper sauce with green beans and white rice',
 'Chicken thighs baked gently, then finished under a pale garlic and black pepper sauce. It tastes rich, but the creaminess comes from yogurt and slow-cooked onion.',
 ['All-purpose cream, cheese and seasoning powder usually go into a sauce like this. Yogurt, garlic and pepper do the work here.', 'The sauce is measured: about 3 tablespoons a plate.', 'Skinless pieces and gentle heat keep it moist, with less fat and less browning.'],
 [thigh(110, 36, 86), yog(120, '½ cup'), garlic(24, '8 cloves'), onion(100, '1 large', 'onion, finely chopped'), butter(10, '2 tsp'), corns(8, '1 tbsp', 'cornstarch'), pepper(2, '1 tsp', 'coarsely ground black pepper'), salt(1.5, '¼ tsp'), cala(15, '3 pieces'), herbs(8, '¼ cup', 'parsley, chopped'), beans(200, '2 cups', 'Baguio beans (green beans), trimmed'), oil(27, '2 tbsp'), water(120, '½ cup')],
 RICE,
 [S('Season', 'Heat the oven to 190 °C. Rub the chicken with the calamansi, half the pepper, half the salt and 1 tablespoon oil.'),
  S('Bake', 'Bake in one layer, loosely covered with foil, for 22 to 25 minutes.', cue=C74, chef='Pull the small pieces out first. They cook faster than the big ones.'),
  S('Cook the garlic and onion', 'While it bakes, warm the butter and the rest of the oil over low heat. Cook the onion and garlic 8 to 10 minutes.', cue='Very soft and pale, not brown.'),
  S('Make the sauce', 'Stir the cornstarch into the cold yogurt. Add the water, the rest of the salt and pepper to the pan, and take it off the heat. Stir in the yogurt, return to low heat, and stir 2 to 3 minutes.', cue='Coats the back of a spoon.', chef='Cornstarch and low heat keep the yogurt from splitting. Never let it boil hard.'),
  S('Steam the beans', 'Steam the green beans 5 to 6 minutes.', cue='Tender and bright.'),
  S('Finish', 'Spoon the sauce over the chicken and return it to the oven, uncovered, for 5 minutes. Top with parsley.', cue='Bubbling lightly at the edges.'),
  S(PLATE, 'Each plate gets 1 cup rice, a quarter of the beans and 3 tablespoons of sauce. Pre-dialysis plates get about 36 g of raw-weight chicken, family plates 110 g, and dialysis plates 86 g with 2 egg whites, baked in a small cup beside the chicken.', kidney='Yogurt counts as part of your dairy for the day.')],
 [('High phosphorus', 'Use half the yogurt and 2 more tablespoons of water in the sauce.'), ('Low salt goal', 'Leave out the salt and finish with more calamansi and pepper.')],
 {'dairy': 'Use coconut milk instead of the yogurt and oil instead of the butter.', 'poultry': 'Use thick white fish and bake it 12 minutes.', 'egg': 'On dialysis, have a larger piece of chicken instead of the egg whites.', 'halal': HALAL_CH},
 'Refrigerate within 2 hours and eat within 3 days. Warm it over low heat with a spoon of water.', 'Cook the garlic slowly in the fat. Pale garlic is sweet; brown garlic is bitter.', [L_P, L_NA, L_RX],
 ('Cut the chicken small, cook the beans very soft, and add an extra spoon of sauce.', 'Mince the chicken and very soft beans to 4 mm in the sauce.', 'Blend the chicken with the sauce and a little warm water until smooth, then sieve.'), ['Bake'], 'Slow garlic, pepper and cool cream', ['Onion and garlic cooked until sweet.', 'Black pepper for warmth.', 'Calamansi and parsley to lift it.'], extra=EGG_HD, fluid=sauce(30))

# 267
dish('red-curry-chicken-giniling', 'Red curry chicken giniling', 'Thai-inspired · Viral 20-minute giniling', 'Thai', 'Creative', 'Sakto', LD, 20, 20, 'Blender or mortar, wide pan',
 'kk-red-curry-giniling', 'ground chicken in a light orange-red coconut curry sauce with green beans, sayote and basil, beside white rice',
 'Weeknight giniling with a Thai accent: ground chicken, green beans and sayote in a light coconut sauce. The red comes from bell pepper and paprika in a paste you blend yourself.',
 ['Bottled curry paste and canned giniling are both very salty. This paste has no salt, and the chicken is fresh.', 'Sayote and green beans fill the pan, and both are gentle on potassium.', 'Gata is measured at ½ cup for four, enough to carry the spices.'],
 [gchick(76, 32, 62), bell(60, '½ large', 'red bell pepper, chopped (for the paste)'), chili(10, '2 pieces', 'red chili, seeded (for the paste)'), garlic(18, '6 cloves', 'garlic (for the paste)'), onion(60, '1 small', 'red onion, chopped (for the paste)'), ginger(12, '1 thumb', 'ginger, chopped (for the paste)'), lgrass(12, '1 stalk', 'tanglad, tender white part, sliced thin (for the paste)'), papr(3, '1½ tsp', 'paprika (for the paste)'), spice(3, '1½ tsp', 'ground coriander and cumin (for the paste)'), gata(120, '½ cup'), beans(120, '1¼ cups', 'Baguio beans (green beans), in 1 cm pieces'), say(200, '1 medium', 'sayote, peeled, in 1 cm cubes'), patis(6, '1 tsp'), bsug(5, '1 tsp'), cala(15, '3 pieces'), herbs(8, '½ cup leaves', 'basil leaves'), oil(27, '2 tbsp'), water(160, '⅔ cup')],
 RICE,
 [S('Blend the paste', 'Blend or pound the bell pepper, chili, garlic, onion, ginger, tanglad, paprika, coriander and cumin with 2 tablespoons of the water.', cue='Thick and red, no big strings of tanglad.', kidney='If you must use a bottled paste, 1 teaspoon for the whole pan is plenty. Leave out the patis.'),
  S('Cook the paste', 'Warm the oil over medium-low heat and stir the paste 4 to 5 minutes.', cue='Darker, and it smells sweet instead of raw.', chef='This is the step that makes homemade paste taste like the real thing.'),
  S('Add the chicken', 'Add the ground chicken and break it up for 4 minutes.', cue='No pink left; 74 °C.'),
  S('Simmer the vegetables', 'Add the sayote, green beans and the rest of the water. Cover and simmer 7 to 8 minutes.', cue='Tender, with a little bite.'),
  S('Finish with gata', 'Lower the heat. Stir in the gata, patis and brown sugar and warm 3 minutes. Take it off the heat and add the calamansi juice and basil.', cue='Lightly saucy, not soupy.'),
  S(PLATE, 'Each plate gets 1 cup rice and a quarter of the vegetables. Pre-dialysis plates get about 32 g of raw-weight chicken, family plates 76 g, and dialysis plates 62 g with 2 scrambled egg whites. Keep the sauce to 2 tablespoons.', kidney='Cook the chicken for each group in its own corner of the pan, or scoop it out first and add it back by plate.')],
 [(HIK, 'Boil the sayote and beans 5 minutes and drain them first. Use half the gata.'), ('Low salt goal', 'Leave out the patis and add more calamansi and basil.')],
 {'fish': 'Use a pinch of salt instead of the patis.', 'poultry': 'Use crumbled firm tofu (contains soy).', 'egg': 'On dialysis, have a little more chicken instead of the egg whites.', 'halal': HALAL_CH},
 'Refrigerate within 2 hours and eat within 3 days. The paste freezes well for 2 months.', 'Make double the paste and freeze it flat. The next pan takes 15 minutes.', [L_NA, L_K, L_RX],
 ('Cook the sayote and beans until very soft and leave out the chili.', 'Mince the chicken and very soft vegetables to 4 mm in the sauce.', 'Blend the chicken and soft sayote with some sauce until smooth, then sieve.'), ['Stir-fry', 'Simmer'], 'Warm chili, tanglad and coconut', ['Fresh paste cooked in oil.', 'Sweet bell pepper for color.', 'Basil and calamansi at the end.'], extra=EGG_HD, fluid=sauce(30))

# 268
dish('okra-cucumber-tuna-salad', 'Okra, cucumber and tuna salad', 'Filipino · Viral ensalada', 'Filipino', 'Creative', 'Sakto', 'Lunch or dinner', 15, 15, 'Pot, bowl',
 'kk-okra-tuna-salad', 'cooked okra, cucumber half-moons and flaked cooked tuna with red onion in a light calamansi dressing',
 'Tender okra, cold cucumber and flakes of just-cooked tuna in a calamansi and ginger dressing. It is a whole meal with rice, and it comes together in half an hour.',
 ['Bagoong or soy sauce usually seasons this salad. Calamansi, vinegar, ginger and chili do it here, with a measured pinch of salt.', 'Fresh tuna has far less sodium than most canned tuna. The canned swap is below.', 'Okra is boiled and drained, and the portion is small, about 3 pods a plate.'],
 [tuna(76, 30, 72, 'fresh tuna loin, in thick pieces'), okra(160, '12 to 14 pods', 'okra, stems trimmed'), cuc(240, '1 large', 'cucumber, seeded, in half-moons'), onion(40, '½ small', 'red onion, sliced thin'), ginger(8, '1 small piece', 'ginger, grated'), chili(4, '1 small'), cala(40, '8 pieces'), vin(15, '1 tbsp', 'cane vinegar'), sugar(6, '1½ tsp'), salt(1, '⅙ tsp'), pepper(), oil(34, '2½ tbsp'), water(600, '2½ cups', 'water, for poaching the tuna')],
 RICE,
 [S('Cook the okra', 'Boil the okra whole in plenty of unsalted water for 4 minutes. Drain, cool under running water, dry well, and cut in 2 cm pieces.', cue='Tender, still bright green.', chef='Cook it whole and cut it after. It stays much less slippery.'),
  S('Poach the tuna', 'Bring the poaching water to a gentle simmer, add the tuna and cook 6 to 8 minutes.', cue='Opaque all the way through and flakes; 63 °C.', kidney='No raw or pink fish, especially after a transplant or on dialysis.'),
  S('Mix the dressing', 'Stir together the calamansi juice, vinegar, ginger, sugar, salt, pepper, chili and oil. Add the onion and wait 5 minutes.', cue='Onion turns pink and softer.'),
  S('Toss', 'Flake the tuna in big pieces. Toss the okra and cucumber with the dressing, then fold in the tuna.'),
  S(PLATE, 'Each plate gets 1 cup rice and a quarter of the vegetables. Pre-dialysis plates get about 30 g of raw-weight tuna, dialysis plates 72 g and family plates 76 g.', kidney='Lift the salad out with a slotted spoon and leave the liquid in the bowl.')],
 [(HIK, 'Use 2 pods of okra a plate and more cucumber.'), ('Only canned tuna at home', 'Choose tuna in water, drain it, rinse it under running water for a minute, and leave out the salt.')],
 {'fish': 'Use poached chicken breast, simmered 12 to 15 minutes until 74 °C.', 'halal': 'Naturally halal.'},
 'Best the day you make it. Refrigerate within 2 hours and eat within 1 day.', 'Pregnant, breastfeeding or cooking for a young child? Keep yellowfin tuna to one serving a week, or use tilapia.', [L_NA, L_K, L_RX],
 ('Boil the okra 8 minutes, peel and seed the cucumber, and flake the tuna finely.', 'Mince very soft okra and the tuna to 4 mm with some dressing. Use soft cooked upo instead of cucumber.', 'Blend the tuna with soft cooked upo and a little dressing until smooth, then sieve.'), ['Simmer'], 'Calamansi, ginger and a little heat', ['Onion softened in calamansi.', 'Fresh ginger.', 'Cold cucumber for crunch.'], fluid=sauce(10), texnote='Okra is slippery and raw cucumber is crunchy. If you have trouble swallowing, use the softer versions here.')
