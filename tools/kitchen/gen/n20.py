"""New dishes batch 20 (Dec 22 2026, Manila). William: "next batch" (batch 4 of the viral shortlist, No. 269-274). Dish ideas only:
ingredients, amounts, methods and words are our own. Each was checked against the first 268 recipes. Imports common.py only, so running it
touches just these recipes."""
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

toast = lambda g, h, l: I('bread_white', g, h, l, 'White bread', None, 'Bigas at pantry')
honey = lambda g, h, l='honey': I('honey', g, h, l, 'Honey', None, 'Pantry')
WHITES3 = [dict(food='egg_white', g=99, label='3 extra egg whites (save the yolks for family plates)', buy_label='Eggs', price='egg_white_medium_pc', per_piece=33, section='Karne at isda')]

# 269
dish('cucumber-sushi-rolls-shrimp', 'Cucumber sushi rolls with cooked shrimp', 'Japanese-inspired · Viral cucumber rolls', 'Japanese', 'Creative', 'Sakto', 'Light lunch or merienda', 30, 20, 'Vegetable peeler, small pot',
 'kk-cucumber-sushi-rolls', 'small rolls of thin cucumber ribbon wrapped around white rice, cooked pink shrimp and carrot, with a few sesame seeds on top',
 'Long ribbons of cucumber take the place of seaweed. Inside are vinegared rice, cooked shrimp, carrot and a thin layer of thick yogurt.',
 ['The viral roll is filled with cream cheese and smoked or raw salmon, then dipped in soy sauce. This one uses cooked shrimp, a little yogurt and no soy sauce.', 'Vinegar, sugar and calamansi season the rice, so a pinch of salt is enough for the whole batch.', 'Cucumber is mostly water and gentle on potassium. The rice inside is your starch for the meal.'],
 [hipon(64, 48, 60), ricedry(200, '1 cup plus 1 tbsp', 'uncooked short-grain or regular white rice, rinsed'), cuc(480, '2 large', 'long straight cucumbers'), carrot(60, '1 small', 'carrot, in thin sticks'), yog(60, '4 tbsp', 'thick plain unsweetened yogurt'), vin(30, '2 tbsp', 'rice or cane vinegar'), sugar(8, '2 tsp'), salt(0.7, '⅛ tsp'), cala(15, '3 pieces'), chili(4, '1 small', 'red chili, minced'), sesame(4, '1½ tsp'), oil(14, '1 tbsp'), water(360, '1½ cups', 'water, for the rice')],
 None,
 [S('Cook and season the rice', 'Cook the rice in the water with no salt. While it is warm, fold in the vinegar, sugar and salt. Spread it on a plate to cool.', cue='Sticky, and no longer steaming.', chef='Season it warm. Cold rice will not take the vinegar in.'),
  S('Cook the shrimp', 'Warm the oil over medium heat and cook the shrimp 2 to 3 minutes. Chop them and toss with half the calamansi juice.', cue='Pink and firm all the way through; 63 °C.', kidney='No raw or smoked fish here, especially after a transplant or on dialysis.'),
  S('Peel the ribbons', 'Pull a vegetable peeler down the cucumber to make long, wide ribbons. Stop at the seeds. Pat the ribbons dry.', cue='Thin enough to bend without snapping.', chef='Dry ribbons grip. Wet ones slide apart.'),
  S('Mix the spread', 'Stir the yogurt with the chili and the rest of the calamansi juice.'),
  S('Roll', 'Overlap 3 ribbons. Spread a little yogurt on them, add a line of rice, shrimp and carrot at one end, and roll up. Make 5 or 6 small rolls a plate.', cue='Snug, and standing on its own.'),
  S(PLATE, 'Each plate gets a quarter of the rice, about ¾ cup, and a quarter of the cucumber and carrot. Before dialysis, use about 48 g of raw-weight shrimp. Use 60 g on dialysis, with 2 egg whites cooked as a thin omelet and rolled in, and 64 g for family. Top with sesame seeds.', kidney='Skip the soy sauce dip. One tablespoon of regular soy sauce can use up almost half a day of sodium.')],
 [('Low salt goal', 'Leave out the salt and add more calamansi. Buy shrimp with no added salt or phosphate.'), ('Diabetes', 'Use half the rice in each roll and add more cucumber and carrot.')],
 {'shellfish': 'Use poached chicken breast, simmered 12 to 15 minutes until 74 °C.', 'dairy': 'Leave out the yogurt and use a little more calamansi.', 'egg': 'On dialysis, have a little more shrimp instead of the egg whites.', 'sesame': 'Leave out the sesame seeds.', 'halal': 'Naturally halal.'},
 'Eat them the day you make them. Keep them cold, and do not leave them out more than 2 hours, or 1 hour on a hot day.', 'Read the shrimp pack. Skip any that lists phosphate or sodium tripolyphosphate.', [L_NA, L_P, L_RX],
 ('Skip the ribbons. Serve soft moist rice with finely chopped shrimp, soft cooked carrot and the yogurt.', 'Mince the shrimp and very soft carrot to 4 mm and mix into very soft rice with extra yogurt. No raw cucumber.', 'Blend the shrimp with soft cooked upo, soft rice and yogurt until smooth, then sieve.'), ['Stir-fry', 'No-cook'], 'Vinegar rice, calamansi and cool cucumber', ['Rice seasoned while warm.', 'Calamansi on the shrimp.', 'Cold, crisp cucumber.'], extra=EGG_HD, texnote='Raw cucumber is crunchy and the rice is sticky. If you have trouble chewing or swallowing, use the softer versions here.')

# 270
dish('tuna-fried-rice', 'Tuna fried rice', 'Filipino-Asian · Viral 15-minute rice', 'Filipino', 'Comfort', 'Sakto', 'Breakfast, lunch or dinner', 15, 15, 'Wide pan',
 'kk-tuna-fried-rice', 'fried rice with flakes of cooked tuna, ribbons of cabbage, carrot, golden garlic and sliced green onion',
 'Yesterday\'s rice, flakes of fresh tuna, toasted garlic and a lot of cabbage. It is dinner from one pan.',
 ['Canned tuna, seasoning mix and soy sauce make the usual version very salty. Fresh tuna, garlic and 2 teaspoons of reduced-sodium soy sauce do the work here.', 'Cabbage and carrot stretch the pan, so the rice stays at about 1 cup a plate.', 'Tuna is lean and rich in protein. The amount changes with your kidney plate.'],
 [tuna(70, 30, 52, 'fresh tuna loin, in 2 cm cubes'), ricedry(214, '1⅙ cups', 'uncooked long-grain white rice, cooked the day before and chilled'), cab(200, '2½ cups', 'cabbage, shredded'), carrot(60, '1 small', 'carrot, in thin strips'), garlic(24, '8 cloves', 'garlic, sliced thin'), onion(60, '1 small', 'red onion, chopped'), ginger(8, '1 small piece', 'ginger, grated'), toyo(12, '2 tsp'), cala(20, '4 pieces'), green(20, '4 stalks'), pepper(1, '½ tsp'), oil(34, '2½ tbsp')],
 None,
 [S('Toast the garlic', 'Warm the oil and garlic together over low heat 4 to 5 minutes. Lift the garlic out and leave the oil.', cue='Pale gold.', chef='It keeps browning after you lift it out, so take it out early.'),
  S('Cook the tuna', 'Raise the heat to medium. Cook the tuna 4 to 5 minutes, turning the pieces, then break it into big flakes and lift it out.', cue='No pink in the middle; 63 °C.'),
  S('Soften the vegetables', 'Cook the onion and ginger 2 minutes. Add the carrot and cabbage and toss 3 to 4 minutes.', cue='Wilted, with a little crunch.'),
  S('Fry the rice', 'Break up the cold rice with your fingers and add it to the pan. Press and toss 4 minutes.', cue='Hot, dry and separate.', chef='Cold rice fries. Fresh hot rice steams and clumps.'),
  S('Season', 'Pour the soy sauce around the edge of the pan. Add the pepper and calamansi juice, then fold in the tuna and green onion.', cue='Steaming hot.'),
  S(PLATE, 'Each plate gets a quarter of the rice and vegetables. Pre-dialysis plates get about 30 g of raw-weight tuna, dialysis plates 52 g with 2 scrambled egg whites, and family plates 70 g. Top with the toasted garlic.', kidney='The rice is already in the pan. You do not need extra rice on the side.')],
 [(HIK, 'Boil the cabbage and carrot 3 minutes, drain, then fry. Have a smaller piece of tuna.'), ('Only canned tuna at home', 'Choose tuna in water, drain it, rinse it under running water for a minute, and leave out the soy sauce.')],
 {'fish': 'Use chicken breast, in small cubes, and cook it until 74 °C.', 'soy': 'Use a pinch of salt instead of the soy sauce.', 'wheat': 'Use a pinch of salt instead of the soy sauce.', 'egg': 'On dialysis, have a little more tuna instead of the egg whites.', 'halal': 'Naturally halal with halal-certified soy sauce.'},
 'Refrigerate within 2 hours and eat within 1 day. Reheat once, until steaming hot.', 'Cool leftover rice fast: spread it out, then refrigerate it within 1 hour. Rice left on the counter overnight can make you sick.', [L_NA, L_RICE, L_RX],
 ('Cook the cabbage and carrot very soft, use soft moist rice, and flake the tuna finely. Skip the toasted garlic.', 'Mince the tuna and very soft vegetables to 4 mm and mix into very soft rice with a little unsalted broth.', 'Blend the tuna, soft vegetables and soft rice with warm unsalted broth until smooth, then sieve.'), ['Stir-fry'], 'Toasted garlic, ginger and calamansi', ['Garlic toasted slowly in the oil.', 'Soy sauce at the hot edge of the pan.', 'Calamansi and green onion last.'], extra=EGG_HD, texnote='Fried rice is dry and loose. If you have trouble swallowing, use the softer versions here.')

# 271
dish('apple-marshmallows-two-ingredient', 'Two-ingredient apple marshmallows', 'International · Viral fruit marshmallows', 'International', 'Creative', 'Sakto', 'Dessert or merienda', 25, 15, 'Small pot, blender, hand mixer, small tray',
 'kk-apple-marshmallows', 'small square pale cream apple marshmallows lightly dusted with cornstarch, stacked on a small plate beside a cut apple',
 'Cooked apple and gelatin, whipped until pale and fluffy. They are softer than store-bought marshmallows and taste of apple, not candy.',
 ['Store-bought marshmallows are almost all sugar. The sweetness here comes from the apple alone.', 'Apple is one of the lower-potassium fruits. Three small squares are a serving, about a third of a medium apple.', 'Gelatin is a protein, but not a complete one. It does not replace the egg, fish or chicken you need on dialysis.'],
 [I('apple', 480, '3 medium', 'sweet apples, peeled, cored and chopped', 'Apple', 'apple_red', 'Prutas'), I('gelatin_dry', 21, '3 tbsp', 'unflavored gelatin powder, halal-certified', 'Unflavored gelatin', None, 'Bigas at pantry'), corns(8, '1 tbsp', 'cornstarch, for dusting'), water(150, '⅔ cup', 'water: half for the apple, half for the gelatin')],
 None,
 [S('Cook the apple', 'Simmer the apple with half the water, covered, for 10 to 12 minutes. Take off the lid and cook until almost dry.', cue='Falls apart when you press it; no puddle in the pot.', chef='A dry puree whips. A watery one stays flat.'),
  S('Soak the gelatin', 'Sprinkle the gelatin over the rest of the water, which must be cold. Wait 5 minutes.', cue='Thick and spongy, with no dry powder.'),
  S('Blend', 'Blend the hot apple until smooth. Stir in the gelatin until it melts, then let it cool 10 minutes.', cue='Glossy and lukewarm.'),
  S('Whip', 'Beat with a hand mixer on high for 6 to 8 minutes.', cue='Pale, doubled in size, and it holds a soft trail.', chef='This is where the fluff comes from. Do not stop early.'),
  S('Set', 'Line a small tray, about 15 by 20 cm, and dust it with a little of the cornstarch. Spread the mixture in and chill at least 3 hours.', cue='Springs back when you touch it.'),
  S('Cut and serve', 'Cut into 24 squares and dust the sides with the rest of the cornstarch. Three squares are a serving, the same for everyone.', kidney='Gelatin turns to liquid in the body, so a serving counts as a small part of your fluid on dialysis.')],
 [('Diabetes', 'Count 3 squares as about a third of a medium apple, and have them after a meal instead of another fruit.'), ('You want it sweeter', 'Whip in 1 tablespoon of sugar for the whole tray.')],
 {'gelatin': 'Use 1 tablespoon of gulaman (agar) powder, boiled 2 minutes in the water, and set it without whipping. You get firm apple jelly squares, not marshmallows.', 'pescatarian': 'Use the same amount of gelatin made from fish.', 'halal': 'Choose gelatin with a halal seal. Many packs do not say which animal it comes from.'},
 'Keep them in the refrigerator, covered, up to 3 days. They soften in a warm room.', 'Do not swap in fresh pineapple or papaya. They stop gelatin from setting.', [L_SUGAR, L_K, L_FLUID],
 ('Not suitable. Serve warm apple puree instead.', 'Not suitable. Serve smooth, thick apple puree instead.', 'Skip the gelatin. Blend the cooked apple until smooth, then sieve.'), ['Simmer', 'No-cook'], 'Slow-cooked apple', ['Apple cooked down until almost dry.', 'Air whipped in for a soft bite.', 'A light dusting, not a sugar coat.'], fluid=dict(family=20, nd=20, hd=20, note='Gelatin and apple'), texnote='Marshmallows are a choking risk for small children and anyone with trouble swallowing. Gelatin also melts to a thin liquid in the mouth, so it is not suitable if your liquids must be thickened.', servings=8)

# 272
dish('hot-honey-egg-salad-toast', 'Hot honey egg salad toast', 'International · Viral hot honey eggs', 'International', 'Creative', 'Tipid', 'Breakfast or light lunch', 15, 12, 'Small pot, small pan',
 'kk-hot-honey-egg-salad', 'two slices of toast topped with chunky egg salad, a thin drizzle of chili honey, green onion and paprika, with cucumber slices',
 'Chunky egg salad on toast, finished with a thin thread of honey warmed with fresh chili. Sweet, hot, tangy and ready in about 25 minutes.',
 ['Each plate has 1 whole egg plus some extra egg white. Most of an egg\'s phosphorus is in the yolk, and the white is nearly all protein.', 'Yogurt and vinegar replace most of the mayonnaise.', 'The honey is measured: 1 tablespoon for four plates, so each one gets about 1 teaspoon.'],
 [P('egg', 50, 50, 50, 'eggs', 'Eggs', 'egg_white_medium_pc', per_piece=50), white(2, 'egg whites'), toast(224, '8 slices', 'white bread, toasted'), mayo(30, '2 tbsp'), yog(45, '3 tbsp'), honey(21, '1 tbsp'), chili(6, '1 medium', 'red chili, minced'), vin(10, '2 tsp'), green(20, '4 stalks'), I('celery', 30, '1 small stalk', 'celery, finely diced', 'Celery', 'celery'), cuc(160, '1 medium', 'cucumber, sliced'), papr(1, '½ tsp'), pepper()],
 None,
 [S('Cook the eggs', 'Put the whole eggs in cold water, bring to a boil, then simmer 10 minutes. Cool them in cold water and peel.', cue='Yolk firm all the way through.', kidney='Runny yolks are not safe if your immune system is low, as after a transplant.'),
  S('Cook the whites', 'Cook the egg whites in a small nonstick pan over low heat 3 minutes and chop them.', cue='White and set, not brown.'),
  S('Make the hot honey', 'Warm the honey, chili and 1 teaspoon of the vinegar over low heat for 1 minute. Let it stand.', cue='Thin and glossy, not foaming.', chef='Low heat only. Honey burns fast and turns bitter.'),
  S('Mix the salad', 'Stir the mayonnaise, yogurt, pepper and the rest of the vinegar. Fold in the roughly chopped eggs, whites, celery and half the green onion.', cue='Chunky, just held together.'),
  S('Toast the bread', 'Toast the bread until dry and pale gold.'),
  S(PLATE, 'Each plate gets 2 slices of toast, 1 egg\'s worth of salad, cucumber, and 1 teaspoon of hot honey. Dialysis plates get 3 more cooked egg whites folded in. Finish with paprika and green onion.', kidney='Bread is where most of the salt is. Pick the loaf with the least sodium and no phosphate additives.')],
 [('Diabetes', 'Use half the honey, and count both slices of toast as your starch.'), ('High phosphorus', 'Use 2 egg whites in place of the whole egg.')],
 {'egg': 'Use flaked poached chicken breast, cooked to 74 °C, and thick yogurt instead of the mayonnaise.', 'dairy': 'Leave out the yogurt and use 1 more tablespoon of mayonnaise.', 'wheat': 'Serve it in lettuce cups with 1 cup of rice.', 'soy': 'Use a mayonnaise and a bread made without soy.', 'halal': 'Naturally halal with halal-certified mayonnaise and bread.'},
 'Keep the salad cold and eat it within 2 days. Toast the bread fresh.', 'Never give honey to a baby under 1 year old, even a taste.', [L_P, L_NA, L_SUGAR],
 ('Mash the egg salad well, leave out the celery and chili pieces, and serve on soft crustless bread moistened with yogurt.', 'Mince the eggs and whites to 4 mm with extra yogurt. Leave out the bread, celery and raw vegetables.', 'Blend the eggs and whites with yogurt until smooth, then sieve.'), ['Simmer', 'No-cook'], 'Chili, honey and tangy egg', ['Fresh chili warmed in honey.', 'Vinegar to cut the sweetness.', 'Celery and green onion for crunch.'], extra=WHITES3, texnote='Dry toast and raw celery can be hard to swallow. If you have trouble, use the softer versions here.')

# 273
dish('marry-me-cabbage-soup', '"Marry Me" cabbage soup with chicken', 'Italian-inspired · Viral creamy cabbage soup', 'Italian', 'Comfort', 'Sakto', LD, 20, 35, 'Pot, small bowl',
 'kk-marry-me-cabbage-soup', 'a shallow bowl of creamy orange-red cabbage soup with shredded chicken, soft red bell pepper and basil, beside white rice',
 'Ribbons of cabbage and shredded chicken in a creamy red pepper broth with garlic, oregano and basil. Thick enough to spoon over rice.',
 ['The usual pot gets sun-dried tomatoes, heavy cream, Parmesan and boxed broth. Slow-cooked bell pepper, paprika and yogurt stand in for them.', 'Dried tomatoes pack a lot of potassium into a small handful. Bell pepper gives the red color with less.', 'The soup is thick and the liquid is measured: ⅔ cup before dialysis, ⅓ cup on dialysis.'],
 [breast(76, 30, 64), cab(320, '4 cups', 'cabbage, in ribbons'), bell(140, '1 large', 'red bell pepper, sliced thin'), onion(100, '1 large', 'onion, chopped'), garlic(24, '8 cloves'), papr(4, '2 tsp'), spice(1.5, '1 tsp', 'dried oregano'), yog(80, '⅓ cup'), corns(8, '1 tbsp', 'cornstarch'), herbs(10, '½ cup leaves', 'basil leaves'), cala(10, '2 pieces'), salt(1.5, '¼ tsp'), pepper(1, '½ tsp'), oil(34, '2½ tbsp'), water(800, '3⅓ cups')],
 RICE,
 [S('Cook the pepper down', 'Warm the oil over low heat. Cook the bell pepper and onion 10 minutes, stirring now and then.', cue='Very soft and sweet, not brown.', chef='This slow step does the job of the sun-dried tomatoes.'),
  S('Build the base', 'Add the garlic, paprika, oregano and pepper and stir 1 minute.', cue='The oil turns red.', chef='Paprika burns in seconds. Have the water ready.'),
  S('Poach the chicken', 'Add the water and chicken. Simmer gently 12 to 15 minutes, then lift the chicken out and shred it.', cue=C74),
  S('Add the cabbage', 'Add the cabbage and salt and simmer 8 to 10 minutes.', cue='Silky, with no hard ribs.'),
  S('Make it creamy', 'Stir the cornstarch into the cold yogurt, then stir in a ladle of the hot soup. Pour it back into the pot over low heat and stir 2 minutes.', cue='Lightly thick, with no lumps.', chef='Warm the yogurt with a little soup first, and never let it boil. That keeps it smooth.'),
  S(PLATE, 'Each plate gets 1 cup rice and a quarter of the cabbage. Pre-dialysis bowls get about 30 g of raw-weight chicken and ⅔ cup of soup liquid, family bowls 76 g and ¾ cup, and dialysis bowls 64 g with ⅓ cup and 2 poached egg whites. Finish with basil and calamansi.', kidney='Soup counts toward your fluid. Lift the solids in first, then measure the liquid.')],
 [(HIK, 'Boil the cabbage 5 minutes in a separate pot, drain it, and use half the bell pepper.'), ('Fluid limit', 'Serve it as a stew: lift the solids onto the rice with 3 tablespoons of the liquid.')],
 {'dairy': 'Use coconut milk instead of the yogurt.', 'poultry': 'Use firm white fish and simmer it 6 minutes, after the cabbage is soft.', 'egg': 'On dialysis, have a little more chicken instead of the egg whites.', 'halal': HALAL_CH},
 'Refrigerate within 2 hours and eat within 2 days. Warm it gently, without boiling.', 'Cut the cabbage in ribbons no wider than your finger, so it turns silky at the same time.', [L_FLUID, L_K, L_RX],
 ('Cook the cabbage and pepper until very soft, cut them small, and serve with soft rice.', 'Mince the chicken and very soft vegetables to 4 mm in thickened soup with very soft rice.', 'Blend the chicken and vegetables with some of the soup until smooth, then sieve.'), ['Simmer'], 'Sweet pepper, garlic and basil', ['Bell pepper cooked down slowly.', 'Paprika and oregano opened in oil.', 'Yogurt and basil at the end.'], extra=EGG_HD, fluid=BRO(180, 160, 80), texnote=LIQ)

# 274
dish('egg-drop-soup-chicken-cabbage', 'Egg drop soup with chicken and cabbage', 'Chinese · Viral silky egg soup', 'Chinese', 'Comfort', 'Tipid', 'Lunch or a light supper', 10, 30, 'Pot, small bowl',
 'kk-egg-drop-soup', 'a small bowl of pale golden soup with silky egg ribbons, shredded chicken, thin cabbage and sliced green onion, beside white rice',
 'Silky ribbons of egg in a ginger broth you make while the rice cooks. Chicken and cabbage turn it from a starter into a meal.',
 ['Restaurant egg drop soup gets its flavor from salty stock and seasoning powder. This broth is chicken, ginger, garlic and white pepper.', 'A little cornstarch makes a small bowl feel full, so you need less liquid.', 'Two eggs serve the whole pot. On dialysis, extra egg whites go into the same broth.'],
 [breast(64, 24, 52), egg(2, '2 medium', 'eggs, beaten'), cab(200, '2½ cups', 'cabbage, in fine ribbons'), carrot(40, '½ small', 'carrot, in fine strips'), ginger(25, '1 large thumb', 'ginger, sliced'), garlic(12, '4 cloves', 'garlic, crushed'), onion(60, '1 small', 'onion, halved'), green(30, '6 stalks'), corns(16, '2 tbsp', 'cornstarch'), turm(0.5, '¼ tsp'), pepper(1, '½ tsp', 'ground white pepper'), salt(2, '⅓ tsp'), oil(34, '2½ tbsp'), water(1000, '4¼ cups')],
 RICE,
 [S('Make the broth', 'Warm the oil over medium-low heat and cook the ginger, garlic and onion 3 minutes. Add the water, chicken and turmeric and simmer gently 15 minutes.', cue=C74),
  S('Shred and strain', 'Lift out the chicken and shred it. Scoop out the ginger, garlic and onion.'),
  S('Cook the vegetables', 'Add the cabbage, carrot, salt and white pepper and simmer 5 minutes.', cue='Soft ribbons.'),
  S('Thicken', 'Stir the cornstarch into 3 tablespoons of cold water. Stir it into the soup and simmer 1 minute.', cue='Lightly silky; it coats a spoon.', chef='Thicken before the egg goes in. That is what holds the ribbons up.'),
  S('Drop in the egg', 'Turn the heat to low. Stir the soup slowly in one direction and pour in the egg in a thin stream. Wait 1 minute.', cue='Ribbons are set, with no clear egg left.', chef='Pour through the tines of a fork for thin, even ribbons.'),
  S(PLATE, 'Each bowl gets a quarter of the solids, with 1 cup rice on the side. Pre-dialysis bowls get about 24 g of raw-weight chicken and ⅔ cup of soup, family bowls 64 g and ¾ cup, and dialysis bowls 52 g with ⅓ cup of soup and 2 egg whites, dropped in the same way. Top with green onion.', kidney='Soup counts toward your fluid. Lift the solids in first, then measure the liquid.')],
 [(HIK, 'Boil the cabbage and carrot separately and throw that water away.'), ('Low salt goal', 'Leave out the salt and add calamansi and more white pepper.')],
 {'egg': 'Leave out the eggs and stir in soft tofu (contains soy).', 'poultry': 'Use firm white fish and simmer it 6 minutes.', 'halal': HALAL_CH},
 'Best fresh. Refrigerate within 2 hours, eat within 1 day, and reheat until steaming.', 'Slow stir, thin stream, then hands off. Stirring too soon turns ribbons into crumbs.', [L_FLUID, L_NA, L_RX],
 ('Cook the vegetables very soft, cut the chicken fine, and serve with soft rice.', 'Mince the chicken, egg and very soft vegetables to 4 mm in thickened soup with very soft rice.', 'Blend the chicken, egg and vegetables with some of the soup until smooth, then sieve.'), ['Simmer'], 'Ginger, white pepper and green onion', ['Ginger and garlic warmed in oil.', 'White pepper for gentle heat.', 'Green onion at the table.'], extra=EGG_HD, fluid=BRO(180, 160, 80), texnote=LIQ)
