"""New dishes batch 17 (Dec 22 2026, Manila). William: "Get top 25 recipes from panlasang pinoy or any viral site and make them
kidney friendly", "Make sure they do not double what we have already", and "What about hardiniera from marikina?" (No. 226-250).
Dish ideas only: ingredients, amounts and methods are our own. Each was checked against the first 225 recipes.
Imports common.py only, so running it touches just these recipes."""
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

# 1
dish('chicken-everlasting-hardinera', 'Chicken everlasting (hardinera)', 'Filipino · Marikina steamed meatloaf', 'Filipino (Tagalog)', 'Classic', 'Sakto', 'Fiesta table, lunch or baon', 30, 50, 'Steamer, 2 small llaneras or loaf tins, foil',
 'kk-everlasting-hardinera', 'an oval steamed chicken meatloaf with a pattern of bell pepper, carrot, pineapple, peas and egg on top, two slices cut, beside white rice',
 'Marikina calls it everlasting; Quezon has a close cousin called hardinera. Both are steamed in a llanera and turned out with the pattern on top. Ours is ground chicken, with no chorizo, hotdog, cheese or liver spread.',
 ['Chorizo, hotdog, pickle relish and liver spread carry most of the sodium in the usual loaf. Here pineapple, raisins and slow-cooked onion bring the sweet-savory taste.',
  'Steaming keeps the loaf moist without added fat on the outside, and nothing browns or burns.',
  'It slices cleanly, so each person gets the portion that fits: one slice before dialysis, more on dialysis.'],
 [gchick(85, 16, 68), egg(3, '3 medium', 'eggs: 1 boiled and sliced for the top, 2 beaten into the mix'), crumbs(30, '⅓ cup'), carrot(80, '1 medium', 'carrot: a few thin slices for the top, the rest finely grated'), bell(80, '1 small', 'red bell pepper: a few strips for the top, the rest finely diced'),
  canpine(90, '½ cup'), peas(40, '¼ cup'), raisins(20, '2 tbsp'), onion(100, '1 large', 'onion, finely chopped'), garlic(12, '4 cloves'), toyo(12, '2 tsp'), pepper(1, '½ tsp'), oil(41, '3 tbsp', 'cooking oil: 2 tbsp for the onion and mix, 1 tbsp for the tins')],
 RICE,
 [S('Cook the onion', 'Warm 2 tablespoons oil over medium heat. Cook the onion and garlic 5 minutes. Cool.', cue='Soft and sweet-smelling, not brown.'),
  S('Set the pattern', 'Oil the tins well. Lay the egg slices, carrot, bell pepper strips and some of the pineapple and peas on the bottom in a pattern.', chef='The bottom becomes the top, so put the prettiest side down.'),
  S('Mix the filling', 'Combine the chicken, beaten eggs, bread crumbs, grated carrot, diced bell pepper, raisins, soy sauce, pepper, the cooled onion with its oil, and the rest of the pineapple and peas. Mix just until it holds together.', chef='To check the seasoning, cook a teaspoon of the mix in a pan and taste that. Never taste it raw.'),
  S('Fill and steam', 'Press the mix over the pattern, cover the tins tightly with foil and steam over gently boiling water for 45 to 50 minutes.', cue='Firm, with clear juices; 74 °C in the center.'),
  S('Rest and turn out', 'Rest 15 minutes, run a knife around the edge, and turn out onto a plate.', cue='The loaf slides out whole.'),
  S(PLATE, 'Each plate gets 1 cup rice. Pre-dialysis plates get 1 thin slice (about 16 g of the raw chicken), family plates 2 thick slices, and dialysis plates 2 medium slices with 2 scrambled egg whites.', kidney='Skip the banana ketchup, or measure 1 teaspoon.')],
 [(HIK, 'Leave out the raisins and use grated sayote, squeezed dry, for half the carrot.'), ('You want it for baon', 'Chill it whole, slice it cold, and reheat the slices until steaming.')],
 {'egg': 'Bind with 2 tablespoons cornstarch and leave out the egg slices and egg whites.', 'wheat': 'Use 3 tablespoons rice flour for the bread crumbs and a pinch of salt for the soy sauce.', 'soy': 'Use a pinch of salt instead of the soy sauce.', 'poultry': 'Use flaked white fish, and steam to 63 °C.', 'halal': HALAL_CH},
 'Refrigerate within 2 hours and eat within 3 days, or freeze slices for 1 month. Reheat until steaming.', 'Let it rest before you turn it out. A hot loaf falls apart; a warm one keeps its pattern.', [L_NA, L_FIL, L_RX],
 ('Serve warm slices with a spoon of warm broth; leave out the raisins and peas.', 'Mash a slice with warm broth to a moist 4 mm mince, without raisins or peas.', 'Blend a slice with warm broth until smooth, then sieve.'), ['Steam'], 'Sweet, savory and bright', ['Onion and garlic cooked until sweet.', 'Pineapple and raisin in every slice.', 'Bell pepper on top.'], extra=EGG_HD, servings=6,
 mise=['No llanera? A small loaf tin or two heatproof bowls work.', 'Drain the pineapple well and pat it dry so the top sets firmly.'])

# 2
dish('chicken-menudo-light', 'Chicken menudo, light', 'Filipino · Small-dice tomato stew', 'Filipino (Tagalog)', 'Classic', 'Sakto', LD, 25, 35, 'Heavy pot with lid',
 'kk-chicken-menudo', 'small cubes of chicken, potato, carrot and bell pepper with garbanzos and raisins in light tomato sauce, beside white rice',
 'The birthday and Sunday stew, everything cut small so each spoonful has a bit of all of it. Chicken takes the place of pork, liver and hotdog.',
 ['Liver and hotdog add phosphorus, cholesterol and sodium. Chicken thigh gives the richness without them.', 'The potato is boiled in plenty of water first, which takes out about half of its potassium.', 'Canned tomato with no salt added, and 2 teaspoons of measured soy sauce for the whole pot.'],
 [thigh(90, 34, 70, 'chicken thigh, boneless, skin removed, in 1 cm cubes'), I('potato_leached', 160, '1 large', 'potato, peeled, in 1 cm cubes, leached (step 1)', 'Potatoes', 'potato'), carrot(80, '1 medium', 'carrot, in 1 cm cubes'), bell(80, '1 small', 'red bell pepper, in small squares'),
  I('chickpeas', 60, '⅓ cup', 'canned garbanzos, drained and rinsed', 'Garbanzos, canned', None, 'Bigas at pantry'), raisins(15, '1½ tbsp'), nsat(160, '⅔ cup'), tpaste(10, '2 tsp'), onion(100, '1 large', 'onion, chopped'), garlic(12, '4 cloves'), bay(), toyo(12, '2 tsp'), pepper(), oil(41, '3 tbsp'), water(240, '1 cup')],
 RICE,
 [S('Leach the potato', 'Boil the potato cubes in at least 1.5 liters of water for 8 minutes. Drain and throw the water away.', cue='Just tender, still square.', kidney='The potassium is in the water you throw away. Do not use it in the stew.'),
  S('Start the base', 'Cook the onion and garlic in the oil over medium heat 4 minutes. Add the chicken and stir 4 minutes. Stir in the tomato paste for 1 minute.', cue='Chicken opaque; paste a shade darker.'),
  S('Simmer', 'Add the tomatoes, water, soy sauce, bay leaves and pepper. Cover and simmer gently 15 minutes.', cue=C74),
  S('Add the vegetables', 'Add the carrot and simmer 6 minutes. Add the bell pepper, garbanzos, raisins and potato and simmer uncovered 5 minutes.', cue='Carrot tender; sauce lightly coats the spoon.', chef='Cut everything the same size. That is what makes it menudo.'),
  S(PLATE, 'Each plate gets 1 cup rice and a quarter of the vegetables. Pre-dialysis plates get about 34 g of raw-weight chicken, family plates 90 g, and dialysis plates 70 g with 2 egg whites, stirred in to set.', kidney='Leave the extra sauce in the pot; most of the tomato potassium is there.')],
 [(HIK, 'Leave out the raisins, use half the tomato, and use sayote for the potato.'), ('Diabetes', 'Leave out the raisins and have two-thirds of the rice.')],
 {'soy': 'Use a pinch of salt instead of the soy sauce.', 'wheat': 'Use a pinch of salt instead of the soy sauce.', 'poultry': 'Use firm white fish cubes, added for the last 6 minutes.', 'egg': 'On dialysis, have a little more chicken instead of the egg whites.', 'halal': HALAL_CH},
 'Tastes better the next day. Refrigerate within 2 hours and eat within 3 days.', 'Rinse the garbanzos under running water; it washes off part of the salt from the can.', [L_BASICS, L_K, L_RX],
 ('Cook the vegetables until very soft and leave out the garbanzos and raisins.', 'Mince the chicken and soft vegetables to 4 mm in the sauce, without garbanzos or raisins.', 'Blend with the sauce until smooth, then sieve.'), ['Simmer'], 'Tomato, sweet pepper and bay', ['Tomato paste cooked in oil.', 'Bay leaf in the simmer.', 'Raisins for a sweet note.'], extra=EGG_HD, fluid=sauce(30))

# 3
dish('nilagang-manok', 'Nilagang manok with corn and cabbage', 'Filipino · Clear boiled soup', 'Filipino', 'Comfort', 'Tipid', LD, 15, 40, 'Large pot',
 'kk-nilagang-manok', 'a bowl of clear broth with chicken, a cabbage wedge, a round of sweet corn and green beans, beside white rice',
 'The rainy-day soup every household knows: chicken, peppercorns, corn and cabbage in clear broth. The seasoning is measured, and the solids are the meal.',
 ['No bouillon cube. Peppercorns, onion and a slow simmer build the broth.', 'Potato and saba are the high-potassium parts of the usual pot, so cabbage and Baguio beans fill the bowl here.', 'Broth is measured: ¾ cup before dialysis, ⅓ cup on dialysis.'],
 [bonein(110, 34, 85, 'chicken pieces, skin removed (weight without bone)'), I('corn', 160, '1 medium ear', 'sweet corn, cut in 4 rounds (weight of kernels)', 'Sweet corn'), cab(320, '¼ large head', 'cabbage, in 4 wedges'), beans(100, '1¼ cups', 'Baguio beans, cut in 5 cm pieces'), onion(100, '1 large', 'onion, quartered'), pepper(2, '2 tsp', 'whole black peppercorns'), patis(6, '1 tsp'), salt(1, '⅙ tsp'), oil(27, '2 tbsp'), green(20, '4 stalks'), water(1400, '6 cups')],
 RICE,
 [S('Start the onion', 'Warm the oil over medium heat and cook the onion 3 minutes. Add the chicken and turn it for 3 minutes.', cue='Chicken opaque on the outside.'),
  S('Simmer the chicken', 'Add the water and peppercorns. Bring to a boil, skim the foam, and simmer partly covered 25 minutes.', cue=C74, chef='Keep it at a lazy simmer. A hard boil turns the broth cloudy.'),
  S('Add the corn and beans', 'Add the corn and simmer 6 minutes. Add the beans and simmer 4 minutes.'),
  S('Finish with cabbage', 'Add the cabbage, patis and salt and simmer 3 minutes. Top with green onion.', cue='Cabbage bright and just tender.'),
  S(PLATE, 'Each bowl gets 1 cup rice, 1 round of corn, a wedge of cabbage and a quarter of the beans. Pre-dialysis bowls get 1 small piece of chicken and ⅔ cup broth, family bowls 1 large piece and ¾ cup broth, and dialysis bowls 1 medium piece, ⅓ cup broth and 2 poached egg whites.', kidney='Broth counts toward your fluid, and some potassium from the vegetables is in it.')],
 [(HIK, 'Leave out the corn, boil the cabbage and beans separately, and throw that water away.'), ('Fluid limit', 'Serve the solids with 3 tablespoons broth.')],
 {'fish': 'Use a pinch more salt instead of the patis.', 'poultry': 'Use firm white fish, added for the last 8 minutes.', 'egg': 'On dialysis, have a larger piece of chicken instead of the egg whites.', 'halal': HALAL_CH},
 'Refrigerate within 2 hours and eat within 3 days. Lift off the hardened fat before reheating.', 'Add the cabbage last and stop at 3 minutes; it keeps cooking in the bowl.', [L_FLUID, L_FIL, L_RX],
 ('Simmer the vegetables until very soft, take the chicken off the bone, and leave out the corn.', 'Mince boneless chicken and soft cabbage to 4 mm; leave out the corn and whole peppercorns.', 'Blend the chicken and soft cabbage with a little broth until smooth; leave out the corn.'), ['Simmer'], 'Clean, peppery and sweet', ['Onion softened first.', 'Whole peppercorns.', 'Sweet corn at the end.'], extra=EGG_HD, fluid=BRO(180, 160, 80), texnote=LIQ)

# 4
dish('laing-style-pechay', 'Laing-style pechay in gata', 'Filipino (Bikol) · No taro leaves', 'Filipino (Bikol)', 'Creative', 'Tipid', LD, 15, 25, 'Wide pot',
 'kk-laing-style-pechay', 'dark green shredded wilted leaves in thick coconut sauce with small shrimp and sliced red chili, beside white rice',
 'All the Bikol flavor of laing, ginger, gata and chili cooked down until thick, with pechay standing in for the dried taro leaves.',
 ['Taro leaves are high in oxalate, which many people with kidney stones or CKD are told to limit. Pechay is a low-oxalate leaf.', 'No bagoong and no dried fish. A few shrimp and 1 teaspoon of measured patis do the seasoning.', 'The gata is thinned with water, then cooked down, so the sauce is thick with less coconut milk.'],
 [I('pechay', 440, '2 large bunches', 'pechay, leaves and stems shredded', 'Pechay', 'pechay_native'), hipon(62, 34, 50, 'small shrimp, peeled'), gata(160, '⅔ cup'), water(160, '⅔ cup'), onion(80, '1 medium', 'onion, sliced'), garlic(12, '4 cloves'), ginger(25, '1 large thumb', 'ginger, in thin strips'), I('lemongrass', 10, '1 stalk', 'tanglad, pounded (lift out before serving)', 'Tanglad (lemongrass)'), chili(10, '2 to 4 pieces'), patis(5, '1 tsp'), pepper(), oil(20, '1½ tbsp')],
 RICE,
 [S('Wilt the pechay', 'Drop the pechay into a big pot of boiling water for 1 minute. Drain, cool, and squeeze out the water with your hands.', cue='Bright green and limp.', kidney='Blanching and squeezing removes some potassium. Our label does not count that, so the real number is a little lower.'),
  S('Simmer the gata', 'Warm the oil and cook the onion, garlic and ginger 3 minutes. Add the coconut milk, water, tanglad and half the chili. Simmer gently, uncovered, 8 minutes.', cue='Slightly thick, small bubbles.', chef='Do not boil hard, or the gata splits.'),
  S('Add the pechay', 'Add the pechay and pepper and simmer 6 to 8 minutes, turning it gently now and then.', cue='Sauce clings to the leaves; almost no liquid runs.'),
  S('Add the shrimp', 'Stir in the shrimp, patis and the rest of the chili. Simmer 2 to 3 minutes, then lift out the tanglad.', cue='Shrimp pink and curled.'),
  S(PLATE, 'Each plate gets 1 cup rice and a quarter of the pechay. Pre-dialysis plates get about 34 g of shrimp, family plates 62 g, and dialysis plates 50 g with 2 egg whites, stirred in to set.', kidney='Lift the leaves with a slotted spoon and leave loose sauce behind.')],
 [(HIK, 'Use half pechay and half shredded cabbage, both blanched and squeezed.'), ('High cholesterol or heart disease', 'Use half the coconut milk and more water, thickened with 1 teaspoon cornstarch.')],
 {'shellfish': 'Use small pieces of chicken thigh and simmer them in the gata first.', 'fish': 'Use a pinch of salt instead of the patis.', 'egg': 'On dialysis, have 40 g more shrimp in place of the egg whites.', 'vegan': 'Use firm tofu (contains soy) for the shrimp, and salt for the patis.', 'halal': HALAL},
 'Refrigerate within 2 hours and eat within 2 days. Warm it gently so the gata stays smooth.', 'Squeeze the pechay as dry as you can. Wet leaves make a thin sauce.', [L_K, L_FIL, L_RX],
 ('Cook the leaves until very soft and chop them short.', 'Mince the leaves and shrimp to 4 mm in the thick sauce; leave out the sliced chili and ginger strips.', 'Blend until smooth and sieve to catch leaf fibers.'), ['Simmer'], 'Gata, ginger and Bikol heat', ['Ginger and tanglad in the coconut.', 'Slow reduction for body.', 'Fresh chili at the end.'], extra=EGG_HD, fluid=sauce(20))

# 5
dish('adobong-sitaw-tokwa', 'Adobong sitaw with tokwa', 'Filipino · Long beans in adobo sauce', 'Filipino', 'Classic', 'Tipid', LD, 15, 20, 'Wide pan with lid',
 'kk-adobong-sitaw', 'long green beans in light brown adobo sauce with golden tofu cubes and toasted garlic, beside white rice',
 'The payday-is-far-away ulam that never feels like a compromise: tender long beans, tofu that drinks up the sauce, and plenty of toasted garlic.',
 ['Tofu instead of pork belly: less saturated fat, and part of its phosphorus is plant phosphorus, which the gut absorbs less.', 'Vinegar and garlic lead, so 4 teaspoons of reduced-sodium soy sauce are enough for four plates.', 'Check the tofu label. Plain tokwa set with calcium is fine; skip packs with added phosphate.'],
 [I('sitaw', 320, '3 cups', 'sitaw (long beans), in 5 cm pieces', 'Sitaw', 'sitaw'), tofu(72, 28, 60, 'firm tofu (tokwa), pressed dry, in 1.5 cm cubes'), garlic(24, '8 cloves', 'garlic, sliced: half for toasting'), onion(80, '1 medium', 'onion, sliced'), vin(60, '¼ cup', 'cane vinegar'), toyo(20, '4 tsp'), bsug(6, '1½ tsp'), bay(), pepper(1.2, '½ tsp'), oil(41, '3 tbsp'), water(160, '⅔ cup')],
 RICE,
 [S('Toast the garlic', 'Warm the oil over medium-low heat. Cook half the garlic until pale gold and lift it out.', cue='Pale gold. It darkens after you lift it.', chef='Take it out early. Brown garlic turns bitter.'),
  S('Warm the tofu', 'Turn the tofu cubes in the garlic oil over medium heat 5 minutes. Set aside.', cue='Light gold on two sides.'),
  S('Build the sauce', 'Soften the onion and the rest of the garlic 2 minutes. Add the vinegar and let it simmer, without stirring, 2 minutes. Add the soy sauce, water, sugar, bay leaves and pepper.', cue='The sharp vinegar smell fades.'),
  S('Cook the beans', 'Add the beans, cover and simmer 6 minutes. Add the tofu and simmer uncovered 4 minutes.', cue='Beans tender with a little bite; sauce just coats them.'),
  S(PLATE, 'Each plate gets 1 cup rice, a quarter of the beans and toasted garlic. Pre-dialysis plates get about 28 g of tofu, family plates 72 g, and dialysis plates 60 g with 2 scrambled egg whites.', kidney='Spoon the beans up and leave the sauce that pools in the pan.')],
 [(HIK, 'Boil the beans 3 minutes in plenty of water, drain, then add them to the sauce.'), ('High phosphorus', 'Use the smaller tofu portion and add egg whites for protein.')],
 {'soy': 'Use chicken breast strips instead of tofu, and a pinch of salt instead of soy sauce.', 'wheat': 'Use a pinch of salt instead of the soy sauce.', 'egg': 'On dialysis, have a little more tofu in place of the egg whites.', 'vegan': 'Already vegan without the egg whites.', 'halal': 'Naturally halal with halal-certified soy sauce.'},
 'Refrigerate within 2 hours and eat within 3 days. It tastes better the next day.', 'Let the vinegar simmer before you stir. That is what makes it adobo and not just sour beans.', [L_P, L_K, L_RX],
 ('Simmer the beans 15 minutes until very soft.', 'Mince very soft beans and tofu to 4 mm in the sauce; leave out the toasted garlic.', 'Blend the soft beans and tofu with a little water until smooth, then sieve.'), ['Simmer', 'Stir-fry'], 'Garlic, vinegar and bay', ['Garlic oil from the first minute.', 'Vinegar mellowed before the soy sauce.', 'Toasted garlic on top.'], extra=EGG_HD, fluid=sauce(20))

# 6
dish('tokwat-manok', "Tokwa't manok", "Filipino · Tokwa't baboy, without the baboy", 'Filipino', 'Creative', 'Tipid', LD, 20, 25, 'Pot, air fryer or oven',
 'kk-tokwat-manok', 'golden tofu cubes and sliced poached chicken with red onion, green onion and chili in a thin vinegar dip',
 "The lugawan classic with poached chicken in place of pork ears. The tofu is air-fried until crisp, and the sharp vinegar dip ties it all together.",
 ['Pork ears and deep-fried tofu make the usual dish heavy in saturated fat. Poached chicken and air-fried tofu keep the crunch and lose the grease.', 'The dip is mostly vinegar, onion and chili, with 1 tablespoon of reduced-sodium soy sauce for four.', 'Fresh cucumber stretches the plate for very little potassium.'],
 [tofu(45, 18, 34, 'firm tofu (tokwa), pressed dry, in 2 cm cubes'), breast(60, 18, 46), cuc(160, '1 medium', 'cucumber, in half-moons'), onion(60, '1 small', 'red onion, finely chopped'), green(16, '3 stalks'), garlic(9, '3 cloves'), vin(80, '⅓ cup', 'cane vinegar'), toyo(18, '1 tbsp'), sugar(10, '2½ tsp'), chili(6, '1 to 2 pieces'), pepper(), oil(34, '2½ tbsp'), water(60, '¼ cup', 'water, for the dip')],
 RICE,
 [S('Poach the chicken', 'Cover the chicken with water, bring to a gentle simmer and cook 12 to 15 minutes. Rest 5 minutes, then slice thin.', cue=C74),
  S('Crisp the tofu', 'Toss the tofu with 2 tablespoons oil. Air-fry at 180 °C for 14 to 16 minutes, shaking twice, or bake at 200 °C for 25 minutes.', cue='Light gold and dry outside.', chef='Pat the cubes dry before the oil. Water is what keeps tofu soft.'),
  S('Mix the dip', 'Warm the rest of the oil and soften the garlic 1 minute. Add the vinegar, water, soy sauce, sugar and pepper, simmer 2 minutes, then stir in the onion and chili.', cue='Sharp, a little sweet.'),
  S(PLATE, 'Each plate gets 1 cup rice, cucumber and a quarter of the dip. Pre-dialysis plates get 2 or 3 cubes of tofu and 2 thin slices of chicken, family plates 6 cubes and 5 slices, and dialysis plates 4 or 5 cubes and 4 slices with 2 scrambled egg whites. Top with green onion.', kidney='Dip, do not pour. The sodium is in the sauce.')],
 [('High phosphorus', 'Use all chicken and add egg whites instead of tofu.'), ('Serving it with lugaw', 'Have a small bowl of plain lugaw instead of the rice, and count it in your fluid.')],
 {'soy': 'Use all chicken, and a pinch of salt instead of the soy sauce.', 'wheat': 'Use a pinch of salt instead of the soy sauce.', 'poultry': 'Use tofu only.', 'egg': 'On dialysis, have a little more chicken instead of the egg whites.', 'vegan': 'Use tofu only and leave out the egg whites.', 'halal': HALAL_CH},
 'Keep the tofu, chicken and dip apart. Refrigerate within 2 hours and eat within 2 days. Crisp the tofu again before serving.', 'Pour the dip into small saucers, one per person, so no one drinks the sauce.', [L_NA, L_P, L_RX],
 ('Use steamed soft tofu and finely sliced chicken with a spoon of dip.', 'Mince the chicken and steamed tofu to 4 mm, moistened with thickened dip, without raw onion.', 'Blend the chicken and steamed tofu with warm water until smooth.'), ['Air fry', 'Simmer'], 'Sharp vinegar and crisp tofu', ['Garlic warmed in oil.', 'Vinegar with a little sugar.', 'Raw onion and chili for bite.'], extra=EGG_HD, fluid=sauce(20))

# 7
dish('ginisang-repolyo-hipon', 'Ginisang repolyo with shrimp', 'Filipino · Quick sautéed cabbage', 'Filipino', 'Comfort', 'Tipid', LD, 10, 12, 'Wide pan',
 'kk-ginisang-repolyo', 'sautéed cabbage with carrot, red bell pepper and small pink shrimp, beside white rice',
 'Twelve minutes, one pan and the cheapest vegetable in the palengke. Cooked fast over good heat, cabbage turns sweet and stays crisp.',
 ['Cabbage is one of the lower-potassium vegetables, so a big serving still fits.', 'No oyster sauce and no seasoning mix: garlic, pepper and ½ teaspoon of patis are enough.', 'Cooking it quickly keeps the crunch and the bright color.'],
 [cab(480, '½ large head', 'cabbage, cut in wide strips'), hipon(66, 38, 56, 'small shrimp, peeled'), carrot(60, '1 small', 'carrot, in thin strips'), bell(60, '½ large', 'red bell pepper, in strips'), onion(80, '1 medium', 'onion, sliced'), garlic(15, '5 cloves'), patis(3, '½ tsp'), pepper(1, '½ tsp'), oil(41, '3 tbsp'), water(60, '¼ cup')],
 RICE,
 [S('Cook the shrimp', 'Warm 1 tablespoon oil over medium heat. Cook the shrimp 1 to 2 minutes and lift them out.', cue='Just pink. They finish later.'),
  S('Start the base', 'Add the rest of the oil and cook the onion and garlic 2 minutes.', cue='Fragrant and soft.'),
  S('Stir-fry the cabbage', 'Raise the heat to medium-high. Add the carrot for 1 minute, then the cabbage, bell pepper and water. Toss 4 to 5 minutes.', cue='Bright, with a little crunch.', chef='Use your widest pan. Crowded cabbage steams and goes limp.'),
  S('Finish', 'Return the shrimp, add the patis and pepper, and toss 1 minute.'),
  S(PLATE, 'Each plate gets 1 cup rice and a quarter of the cabbage. Pre-dialysis plates get about 38 g of shrimp, family plates 66 g, and dialysis plates 56 g with 2 scrambled egg whites.', kidney='Buy fresh or plain frozen shrimp. Some frozen shrimp are soaked in phosphate; look for "sodium tripolyphosphate" on the label.')],
 [(HIK, 'Leave out the bell pepper and carrot and use more cabbage.'), ('Gout flare', 'Use egg or tofu instead of shrimp.')],
 {'shellfish': 'Use thin strips of chicken breast instead of shrimp.', 'fish': 'Use a pinch of salt instead of the patis.', 'egg': 'On dialysis, have 40 g more shrimp in place of the egg whites.', 'vegan': 'Use firm tofu (contains soy) for the shrimp, and salt for the patis.', 'halal': HALAL},
 'Best fresh. Refrigerate within 2 hours and eat within 2 days.', 'Everything cut and beside the stove before the heat goes on. This dish does not wait.', [L_K, L_FIL, L_RX],
 ('Cover and cook the cabbage 12 minutes until very soft.', 'Mince the shrimp and very soft cabbage to 4 mm with a little thickened pan juice.', 'Blend the soft cabbage and shrimp with warm water until smooth, then sieve.'), ['Stir-fry'], 'Sweet cabbage and garlic', ['Plenty of garlic.', 'Quick heat for sweetness.', 'Black pepper at the end.'], extra=EGG_HD)

# 8
dish('chicken-pares-garlic-rice', 'Chicken pares with garlic rice', 'Filipino · Manila street-side favorite', 'Filipino (Tagalog)', 'Comfort', 'Sakto', LD, 20, 40, 'Heavy pot, wide pan',
 'kk-chicken-pares', 'shredded chicken in glossy brown star anise sauce with green onion, garlic fried rice and a small cup of broth',
 'Pares means pair: sweet-savory braised meat with garlic rice and a sip of hot broth. Chicken thigh, star anise and a slow simmer give you the pares house at home.',
 ['Restaurant pares and its soup are salty twice over. Here all the soy sauce is 4 teaspoons for four, and the broth is a ¼-cup sip.', 'No beef fat, bone marrow or chicharon on top.', 'Star anise, ginger and garlic give the depth that bouillon usually fakes.'],
 [thigh(95, 36, 74), garlic(30, '10 cloves', 'garlic, minced: half for the rice'), onion(100, '1 large', 'onion, sliced'), ginger(15, '1 thumb', 'ginger, sliced'), spice(3, '3 pieces and a pinch', 'whole star anise and a pinch of ground cinnamon'), toyo(20, '4 tsp'), bsug(20, '1½ tbsp'), bay(), pepper(), corns(8, '1 tbsp', 'cornstarch, for the sauce'), green(24, '4 stalks'), oil(41, '3 tbsp'), water(720, '3 cups')],
 RICE,
 [S('Start the braise', 'Cook the onion, ginger and half the remaining garlic in 1 tablespoon oil over medium heat 4 minutes. Add the chicken and turn it 3 minutes.', cue='Onion soft; chicken opaque outside.'),
  S('Simmer', 'Add the water, star anise, cinnamon, bay leaves and pepper. Simmer, partly covered, 25 minutes. Pour 1 cup of this unsalted broth through a sieve and keep it hot for serving.', cue=C74 + ' It pulls apart easily.', chef='Take the soup out before the soy sauce goes in. It stays light and almost sodium-free.'),
  S('Make the sauce', 'Add the soy sauce and sugar to the pot and simmer uncovered 5 minutes. Stir the cornstarch into 2 tablespoons water, add it, and cook until glossy. Shred the chicken into the sauce and take out the star anise.', cue='Sauce coats the chicken.'),
  S('Fry the garlic rice', 'In a wide pan, cook the rest of the garlic in 2 tablespoons oil over medium-low heat until pale gold. Add the cooked rice and toss until hot.', cue='Every grain shiny; garlic gold, not brown.'),
  S(PLATE, 'Each plate gets 1 cup garlic rice, 2 tablespoons of sauce, green onion and a ¼-cup sip of broth. Pre-dialysis plates get about 36 g of raw-weight chicken, family plates 95 g, and dialysis plates 74 g with 2 egg whites, scrambled into the rice.', kidney='On a fluid limit, skip the broth.')],
 [('Diabetes', 'Use 2 teaspoons sugar and have two-thirds of the rice.'), ('Fluid limit', 'Leave out the cup of broth.')],
 {'soy': 'Use ¼ teaspoon salt instead of the soy sauce.', 'wheat': 'Use ¼ teaspoon salt instead of the soy sauce.', 'poultry': 'Use firm tofu (contains soy), simmered 10 minutes in the sauce.', 'egg': 'On dialysis, have a little more chicken instead of the egg whites.', 'halal': HALAL_CH + ' Use halal-certified soy sauce.'},
 'The braise keeps 3 days in the refrigerator or 1 month in the freezer. Fry the rice fresh.', 'Use rice cooked the day before and kept in the refrigerator; it fries loose and never sticky.', [L_NA, L_FLUID, L_RX],
 ('Chop the chicken small in extra sauce and serve with soft steamed rice.', 'Mince the chicken to 4 mm in thick sauce with very soft, moist rice.', 'Blend the chicken with sauce and water until smooth; serve with blended rice.'), ['Braise', 'Stir-fry'], 'Star anise, soy and brown sugar', ['Star anise and ginger in the simmer.', 'Glossy sweet-savory sauce.', 'Garlic rice underneath.'], extra=EGG_HD, fluid=dict(family=80, nd=80, hd=60, note='Broth and sauce'), texnote=LIQ)

# 9
dish('pinoy-creamy-carbonara-chicken', 'Pinoy-style creamy carbonara with chicken', 'Filipino · Party pasta, lighter', 'Filipino', 'Comfort', 'Sakto', LD, 15, 25, 'Large pot, wide pan',
 'kk-pinoy-carbonara', 'spaghetti in light ivory cream sauce with sliced mushrooms, small pieces of chicken, parsley and pepper',
 'The creamy, saucy carbonara of Filipino birthdays. Fresh milk and a little cream make the sauce, mushrooms add the savor, and there is no bacon, ham or canned soup.',
 ['Bacon, ham, cheese and canned mushroom soup are where the usual salt and phosphate additives come from. All of them are out.', 'Cornstarch thickens the milk, so a small amount of cream still tastes rich.', 'Two tablespoons of real Parmesan, measured, go further than a cup of processed cheese.'],
 [I('spaghetti', 220, '220 g', 'spaghetti', 'Spaghetti', None, 'Bigas at pantry'), breast(80, 10, 62, 'chicken breast, in small thin pieces'), I('shiitake', 16, '5 pieces', 'dried shiitake mushrooms, soaked until soft, squeezed and sliced', 'Dried shiitake', None, 'Bigas at pantry'), milk(200, '¾ cup + 1 tbsp'), I('cream', 80, '⅓ cup', 'all-purpose cream', 'All-purpose cream', None, 'Bigas at pantry'), corns(12, '1½ tbsp', 'cornstarch'), I('parmesan', 10, '2 tbsp', 'Parmesan, finely grated', 'Parmesan', None, 'Bigas at pantry'), onion(80, '1 medium', 'onion, finely chopped'), garlic(15, '5 cloves'), herbs(8, '¼ cup', 'parsley, chopped'), pepper(1.2, '½ tsp'), salt(1, '⅙ tsp'), oil(41, '3 tbsp'), water(3000, '3 liters', 'water, for the pasta')],
 None,
 [S('Soak and boil', 'Soak the dried mushrooms in hot water 20 minutes, squeeze dry and slice. Cook the spaghetti in unsalted water 1 minute less than the pack says. Save ½ cup of the water and drain.', cue='Tender with a little bite.'),
  S('Cook the chicken and mushrooms', 'Warm 1½ tablespoons oil over medium heat. Cook the chicken 5 minutes and set aside. Add the rest of the oil and the soaked mushrooms and cook 5 minutes, then the onion and garlic for 3 minutes.', cue='Mushrooms golden and dry; ' + C74[0].lower() + C74[1:], chef='Let the mushrooms sit still at first. Browning them is where the savory taste comes from.'),
  S('Make the sauce', 'Stir the cornstarch into the cold milk. Pour it in and stir over medium-low heat 3 minutes. Take off the heat and stir in the cream, Parmesan, salt and pepper.', cue='Coats the back of a spoon.'),
  S('Toss', 'Return the chicken, add the pasta, and toss. Loosen with pasta water, a spoonful at a time.', cue='Saucy, not soupy.'),
  S(PLATE, 'Each plate gets a quarter of the pasta and sauce, with parsley. Pre-dialysis plates get 2 or 3 small pieces of chicken (about 10 g), since pasta and milk already bring protein. Family plates get 80 g and dialysis plates 62 g with 2 egg whites, scrambled and stirred in.', kidney='Throw away the mushroom soaking water: potassium moves into it. Skip canned mushrooms, which sit in salty water.')],
 [('High phosphorus', 'Leave out the Parmesan and use unsweetened rice milk without added phosphate for half the milk.'), ('Diabetes', 'Have two-thirds of the pasta with a cucumber salad.')],
 {'dairy': 'Use thin coconut milk for the milk and cream, and leave out the Parmesan.', 'wheat': 'Use rice noodles.', 'egg': 'On dialysis, have a little more chicken instead of the egg whites.', 'poultry': 'Use shrimp or flaked white fish.', 'halal': HALAL_CH + ' Choose halal-certified Parmesan or leave it out.'},
 'Refrigerate within 2 hours and eat within 2 days. Loosen with a splash of milk over low heat.', 'Take the pan off the heat before the cream and cheese go in. Boiling makes them grainy.', [L_P, L_NA, L_RX],
 ('Overcook the pasta 3 minutes, cut it short, and use extra sauce.', 'Mince the chicken, mushrooms and very soft pasta to 4 mm in extra sauce.', 'Blend very soft pasta and chicken with extra sauce until smooth.'), ['Simmer', 'Stir-fry'], 'Cream, garlic and mushroom', ['Mushrooms browned slowly.', 'Garlic softened in oil.', 'Parmesan and black pepper last.'], extra=EGG_HD)

# 10
dish('baked-macaroni-light', 'Baked macaroni, light', 'Filipino · Party tray with white sauce', 'Filipino', 'Comfort', 'Sakto', 'Lunch or a party table', 25, 50, 'Pot, pan, small baking dish',
 'kk-baked-macaroni', 'a square of baked elbow macaroni with red ground chicken sauce and a thin pale golden white-sauce topping',
 'The potluck tray everyone goes back to. Ground chicken in a slow tomato sauce, elbow macaroni, and a homemade white sauce baked golden on top.',
 ['Quick-melt cheese is a processed cheese with phosphate salts. A milk white sauce with a little fresh mozzarella gives the creamy top instead.', 'No hotdog, corned beef or bottled spaghetti sauce, which are the main salt in most trays.', 'Slow-cooked onion and carrot sweeten the tomato, so it needs only a little sugar.'],
 [I('spaghetti', 280, '2½ cups dry', 'elbow macaroni', 'Elbow macaroni', None, 'Bigas at pantry'), gchick(72, 12, 60), nsat(400, '1 can'), carrot(80, '1 medium', 'carrot, finely grated'), onion(120, '1½ medium', 'onion, finely chopped'), garlic(15, '5 cloves'), herbs(10, '⅓ cup', 'basil or parsley, chopped'), sugar(12, '1 tbsp'), salt(2, '⅓ tsp'), pepper(1, '½ tsp'), oil(54, '4 tbsp'), milk(240, '1 cup'), flour(16, '2 tbsp'), butter(14, '1 tbsp'), I('mozzarella', 45, '⅓ cup', 'fresh mozzarella, torn small', 'Fresh mozzarella', None, 'Bigas at pantry')],
 None,
 [S('Make the red sauce', 'Cook the onion, garlic and carrot in the oil over medium heat 6 minutes. Add the chicken and break it up for 5 minutes. Add the tomatoes, sugar, half the salt and the pepper and simmer 15 minutes. Stir in the herbs.', cue='Thick enough to mound on a spoon.'),
  S('Boil the macaroni', 'Cook in unsalted water 2 minutes less than the pack says. Drain and mix with the sauce.', cue='Firm in the middle; it finishes in the oven.'),
  S('Make the white sauce', 'Melt the butter over low heat, stir in the flour for 1 minute, then whisk in the milk little by little. Simmer 3 minutes and add the rest of the salt.', cue='Smooth, like thin yogurt.', chef='Warm the milk first and it will never lump.'),
  S('Bake', 'Spread the macaroni in an oiled dish about 20 by 25 cm, pour the white sauce over, and dot with mozzarella. Bake at 190 °C for 20 to 25 minutes. Rest 10 minutes.', cue='Edges bubbling, top pale gold.'),
  S(PLATE, 'Cut into 6. When you cook for people who need different amounts, bake it in two dishes: one with just a little chicken (about 12 g per piece) for pre-dialysis plates, one with more (60 to 72 g). Dialysis plates also get 2 egg whites.', kidney='Skip the extra grated cheese at the table.')],
 [(HIK, 'Use 1 cup of the tomatoes and add 1 cup finely chopped sayote to the sauce.'), ('High phosphorus', 'Leave out the mozzarella and top with 2 tablespoons bread crumbs.')],
 {'dairy': 'Leave out the mozzarella and make the white sauce with oil and thin coconut milk.', 'wheat': 'Use rice pasta, and cornstarch for the white sauce.', 'egg': 'On dialysis, have a little more chicken instead of the egg whites.', 'poultry': 'Use finely chopped mushrooms and firm tofu (contains soy).', 'halal': HALAL_CH + ' Choose halal-certified mozzarella.'},
 'Refrigerate within 2 hours and eat within 3 days, or freeze single squares for 1 month.', 'Undercook the macaroni. It drinks up the sauce in the oven.', [L_P, L_NA, L_RX],
 ('Cook the macaroni until very soft and serve from the center, not the crusty edge.', 'Mash very soft macaroni and sauce to 4 mm, with extra white sauce.', 'Blend with warm milk until smooth.'), ['Bake', 'Simmer'], 'Sweet tomato under creamy white sauce', ['Onion and carrot cooked until sweet.', 'Basil in the red sauce.', 'Golden white sauce on top.'], extra=EGG_HD, servings=6)

# 11
dish('steamed-siomai-chicken-shrimp', 'Steamed siomai with chicken and shrimp', 'Filipino-Chinese · Siomai rice at home', 'Filipino', 'Comfort', 'Sakto', LD, 35, 15, 'Steamer',
 'kk-siomai', 'five open-topped steamed chicken and shrimp dumplings with calamansi and a very small dish of chili-garlic dip',
 'Siomai rice without the food-court salt. Crisp singkamas keeps the filling juicy, and a chili-garlic oil with calamansi takes the place of a pool of soy sauce.',
 ['Dipping sauce can hold more sodium than the dumplings. This plate gets a teaspoon of chili-garlic oil and a squeeze of calamansi.', 'Store siomai often contains pork fat, extenders and phosphate. You know what is in this one.', 'Steaming needs no added oil in the wrapper.'],
 [gchick(46, 16, 40), hipon(20, 10, 18, 'shrimp, peeled and finely chopped'), I('singkamas', 100, '½ medium', 'singkamas, finely diced and squeezed', 'Singkamas', 'singkamas'), carrot(40, '½ small', 'carrot, finely grated'), green(24, '4 stalks', 'green onion, finely sliced'), garlic(24, '8 cloves', 'garlic, minced: most of it for the chili oil'), white(), corns(8, '1 tbsp', 'cornstarch'), I('wrappers', 80, '20 small', 'siomai or molo wrappers', 'Molo wrappers', None, 'Bigas at pantry'), toyo(6, '1 tsp'), sugar(4, '1 tsp'), pepper(), chili(8, '3 pieces', 'red chili, minced'), oil(48, '3½ tbsp'), cala(40, '8 pieces')],
 RICE,
 [S('Mix the filling', 'Stir the chicken, shrimp, singkamas, 1 teaspoon of the garlic, green onion, egg white, cornstarch, soy sauce, sugar, pepper and 1 tablespoon oil in one direction for 2 minutes. Chill 15 minutes.', cue='Sticky and holds its shape.', chef='Stirring one way makes the bouncy bite without extenders.'),
  S('Wrap', 'Put a heaped teaspoon of filling on each wrapper, gather the sides, and flatten the top and bottom. Dot with carrot.'),
  S('Steam', 'Set on an oiled steamer, not touching, and steam 10 to 12 minutes over boiling water.', cue='Wrapper see-through; filling 74 °C.'),
  S('Make the chili-garlic oil', 'Warm the rest of the oil over low heat with the rest of the garlic and the chili for 6 to 8 minutes.', cue='Garlic pale gold and crisp.'),
  S(PLATE, 'Each plate gets 1 cup rice, 5 siomai, calamansi and 1 teaspoon of chili-garlic oil. Make smaller siomai for pre-dialysis plates (about 1 teaspoon of filling each) and fuller ones for family and dialysis plates. Dialysis plates also get 2 scrambled egg whites.', kidney='If you want soy sauce, measure ½ teaspoon and mix it with calamansi.')],
 [('Low salt goal', 'Leave out the soy sauce in the filling and add more green onion and pepper.'), ('You want merienda, not a meal', 'Have 3 siomai without the rice.')],
 {'shellfish': 'Use all chicken.', 'wheat': 'Steam the filling as small balls without wrappers, and use a pinch of salt for the soy sauce.', 'egg': 'Use 1 more tablespoon cornstarch to bind, choose egg-free wrappers, and skip the egg whites.', 'soy': 'Use a pinch of salt instead of the soy sauce.', 'halal': HALAL_CH},
 'Freeze them raw on a tray, then bag for 1 month. Steam from frozen 15 minutes.', 'Squeeze the singkamas dry in a clean cloth. It stays crisp and the filling never turns watery.', [L_NA, L_P, L_RX],
 ('Serve the steamed filling as soft balls without the wrapper.', 'Mash the filling balls to 4 mm with warm unsalted broth, without the singkamas.', 'Blend the filling balls with warm broth until smooth.'), ['Steam'], 'Garlic, chili and calamansi', ['Green onion in the filling.', 'Slow chili-garlic oil.', 'Calamansi at the table.'], extra=EGG_HD)

# 12
dish('homemade-fish-balls', 'Homemade fish balls with sweet-spicy sauce', 'Filipino · Street food, homemade', 'Filipino', 'Creative', 'Tipid', 'Merienda', 25, 15, 'Pot, air fryer or oven',
 'kk-fish-balls', 'small round pale golden fish balls, some on bamboo sticks, with sweet-spicy sauce and spiced vinegar',
 'Tusok-tusok, made with real fish. Poached until bouncy, then given a few minutes in the air fryer, with the brown sweet-spicy sauce you remember.',
 ['Street fish balls are mostly starch, salt and additives. These start with white fish fillet.', 'The sauce is thickened with cornstarch and gets its color from brown sugar, with only 1 teaspoon of reduced-sodium soy sauce.', 'Poaching first cooks them through without oil.'],
 [tilapia(42, 20, 38, 'white fish fillet (tilapia or cream dory), cold'), corns(40, '⅓ cup', 'cornstarch: most for the fish, 1 tbsp for the sauce'), white(), garlic(12, '4 cloves'), green(10, '2 stalks', 'green onion, finely sliced'), pepper(), oil(20, '1½ tbsp'), bsug(36, '3 tbsp'), vin(45, '3 tbsp', 'cane vinegar'), toyo(6, '1 tsp'), chili(6, '1 to 2 pieces'), onion(20, '¼ small', 'red onion, minced'), water(240, '1 cup', 'water, for the sauce')],
 None,
 [S('Make the paste', 'Blend the cold fish, egg white, half the garlic and the pepper until smooth. Add the green onion and all but 1 tablespoon of the cornstarch. Beat with a spoon 3 minutes.', cue='Thick, sticky and shiny.', chef='Keep the fish cold. Cold paste turns bouncy; warm paste turns crumbly.'),
  S('Poach', 'Drop teaspoons of the paste into gently simmering water. Cook until they float, then 2 minutes more. Drain.', cue='White and firm; 63 °C inside.'),
  S('Crisp', 'Toss with 1 tablespoon oil. Air-fry at 180 °C for 6 to 8 minutes, or bake at 200 °C for 12 minutes.', cue='Light gold in spots.'),
  S('Make the sauce', 'Soften the rest of the garlic in the rest of the oil 1 minute. Add the water, sugar, soy sauce, half the vinegar and half the chili. Stir in the last tablespoon of cornstarch mixed with a little water and simmer until glossy. Mix the rest of the vinegar, chili and the onion as a second dip.', cue='Sauce falls slowly from the spoon.'),
  S('Serve', 'Pre-dialysis servings are 4 small balls, family servings 8, and dialysis servings 7. Give each person 1 tablespoon of sauce.', kidney='One stick, one dip. The sauce is where the sugar and sodium are.')],
 [('Diabetes', 'Use only the spiced vinegar dip and skip the sweet sauce.'), ('You want a full meal', 'Have them with rice and ginisang repolyo.')],
 {'fish': 'Use ground chicken breast, cooked to 74 °C.', 'egg': 'Leave out the egg white and add 1 tablespoon cornstarch.', 'soy': 'Use a pinch of salt instead of the soy sauce.', 'wheat': 'Use a pinch of salt instead of the soy sauce.', 'halal': 'Naturally halal with halal-certified soy sauce.'},
 'Freeze poached balls for 1 month. Air-fry from frozen 10 minutes.', 'Poach one ball first and taste it. You can still fix the seasoning.', [L_NA, L_P, L_RX],
 ('Serve poached, not air-fried, with thickened sauce.', 'Mash poached balls to 4 mm with sauce.', 'Blend poached balls with warm water until smooth.'), ['Simmer', 'Air fry'], 'Sweet, spicy and sour', ['Garlic in the fish.', 'Brown sugar and chili sauce.', 'Sharp vinegar on the side.'], fluid=sauce(15))

# 13
dish('air-fried-okoy', 'Air-fried okoy with shrimp and kalabasa', 'Filipino · Crisp vegetable fritters', 'Filipino', 'Classic', 'Tipid', 'Merienda', 20, 18, 'Air fryer or oven, baking paper',
 'kk-okoy', 'three thin lacy golden fritters of kalabasa, bean sprouts and small shrimp with a small dish of onion-chili vinegar',
 'Lacy, crackly and full of togue and kalabasa. A thin rice-flour batter and a hot air fryer give the crunch without a kawali full of oil.',
 ['Deep-fried okoy soaks up oil. Here about 2 teaspoons per serving go in, and you can measure every drop.', 'Togue is low in potassium for a vegetable, so it makes up most of the fritter; kalabasa is there for sweetness and color.', 'The batter has no seasoning mix. The vinegar dip does the talking.'],
 [hipon(20, 12, 20, 'small shrimp, peeled (keep a few whole for the top)'), I('togue', 120, '1½ cups', 'togue (mung bean sprouts), dried well', 'Togue'), I('kalabasa', 80, '¾ cup', 'kalabasa, in fine matchsticks', 'Kalabasa', 'kalabasa'), rflour(60, '6 tbsp'), corns(24, '3 tbsp', 'cornstarch'), white(1, 'egg white'), atsuete(1, '½ tsp'), green(16, '3 stalks', 'green onion, sliced'), garlic(9, '3 cloves'), pepper(), oil(34, '2½ tbsp'), water(90, '6 tbsp', 'very cold water'), vin(60, '¼ cup', 'cane vinegar, for the dip'), onion(20, '¼ small', 'red onion, minced, for the dip'), chili(4, '1 to 2 pieces')],
 None,
 [S('Make the batter', 'Whisk the rice flour, cornstarch, atsuete, pepper, egg white and cold water.', cue='Thin, like cream.', chef='Cold water keeps the crust light.'),
  S('Mix the vegetables', 'Fold in the togue, kalabasa, green onion, garlic and shrimp until just coated.', cue='More vegetable than batter.'),
  S('Shape', 'Brush baking paper with oil. Spread thin rounds about 9 cm wide, 12 in all, and drizzle with the rest of the oil.', chef='Thin and full of holes is what you want. Thick okoy stays soft.'),
  S('Air-fry', 'Cook at 180 °C for 12 to 14 minutes, turning once, or bake at 200 °C for 20 minutes. Work in batches, one layer at a time.', cue='Light gold and crisp at the edges; shrimp pink.'),
  S('Serve', 'A serving is 3 okoy with a teaspoon of dip. Put 1 small shrimp on each piece for pre-dialysis servings and 2 for family and dialysis servings.', kidney='The dip has no salt in it, so taste before you reach for patis.')],
 [(HIK, 'Use singkamas for the kalabasa.'), ('You want a full meal', 'Have 3 okoy with 1 cup rice and a cucumber salad.')],
 {'shellfish': 'Use thin strips of chicken breast instead of shrimp.', 'egg': 'Leave out the egg white and add 1 tablespoon cornstarch.', 'vegan': 'Leave out the shrimp and egg white and add 1 tablespoon cornstarch.', 'halal': HALAL},
 'Best right away. Crisp leftovers 4 minutes in the air fryer the next day.', 'Dry the togue in a towel. Wet sprouts make soggy okoy.', [L_FIL, L_K, L_RX],
 ('Not a soft-diet dish. Have the same vegetables simmered until soft, with flaked shrimp.', 'Mince soft-cooked kalabasa and shrimp to 4 mm with thick sauce, without the togue.', 'Blend soft-cooked kalabasa and shrimp with water until smooth.'), ['Air fry', 'Bake'], 'Crisp, savory and sour', ['Garlic and green onion in the batter.', 'Crisp lacy edges.', 'Onion-chili vinegar.'])

# 14
dish('baked-dynamite-lumpia', 'Baked dynamite lumpia', 'Filipino · Viral finger-chili rolls', 'Filipino', 'Creative', 'Sakto', 'Merienda', 30, 18, 'Oven or air fryer, lined tray',
 'kk-dynamite-lumpia', 'slim golden baked rolls wrapped around green finger chilies, one cut open to show chicken filling, with yogurt-garlic dip',
 'The party tray that disappears first. Green chilies are filled with garlicky chicken instead of cheese, wrapped, and baked until they crackle.',
 ['The usual stick of processed cheese brings sodium and phosphate salts. Chicken and green onion fill the chili instead.', 'Baked, with 1 teaspoon of oil per serving brushed on.', 'A cool yogurt-garlic dip takes the place of bottled mayo-ketchup.'],
 [I('chili', 120, '12 pieces', 'siling haba (green finger chilies), stems on', 'Siling haba', 'chili_green_local'), gchick(30, 10, 30), carrot(30, '½ small', 'carrot, finely grated'), onion(40, '½ medium', 'onion, minced'), garlic(12, '4 cloves'), green(10, '2 stalks', 'green onion, sliced'), corns(8, '1 tbsp', 'cornstarch'), pepper(), I('wrappers', 84, '12 small', 'lumpia wrappers', 'Lumpia wrappers', None, 'Bigas at pantry'), oil(27, '2 tbsp'), yog(80, '⅓ cup'), cala(10, '2 pieces')],
 None,
 [S('Clean the chilies', 'Slit each chili along one side and scrape out the seeds and white ribs. Rinse and dry.', chef='The heat lives in the white ribs. Leave some in only if everyone likes it hot. Wear gloves.'),
  S('Fill', 'Cook the onion and garlic in 1 teaspoon oil 2 minutes and cool. Mix with the chicken, carrot, green onion, cornstarch and pepper. Press a thin line of filling into each chili.', cue='The slit just closes.'),
  S('Wrap', 'Roll each chili tightly in a wrapper with the stem sticking out. Seal the edge with water.'),
  S('Bake', 'Brush with the rest of the oil. Bake at 190 °C for 16 to 18 minutes, turning once, or air-fry at 180 °C for 10 to 12 minutes.', cue='Even light gold; filling 74 °C.'),
  S('Serve', 'Stir the yogurt, calamansi and a little garlic together. A serving is 3 rolls with 1 tablespoon of dip. Fill pre-dialysis rolls with a thin line of chicken and the others with about three times as much.', kidney='Wrappers carry most of the sodium here, so use one per chili, not two.')],
 [('You have reflux or a sore stomach', 'Use strips of bell pepper instead of chili.'), ('Low salt goal', 'Have 2 rolls and add cucumber sticks.')],
 {'dairy': 'Use calamansi and vinegar as the dip instead of yogurt.', 'wheat': 'Bake the stuffed chilies without wrappers.', 'egg': 'Choose lumpia wrappers made without egg.', 'poultry': 'Use mashed firm tofu (contains soy).', 'halal': HALAL_CH},
 'Freeze unbaked for 1 month. Bake from frozen, 5 minutes longer.', 'Dry the chilies well inside and out before you fill them, or the wrapper turns soft.', [L_NA, L_P, L_RX],
 ('Not a soft-diet dish. Steam the filling as small soft balls.', 'Mash the steamed filling to 4 mm with warm broth.', 'Blend the steamed filling with warm broth until smooth.'), ['Bake', 'Air fry'], 'Green chili heat, cool dip', ['Garlic and onion in the chicken.', 'Fresh green chili.', 'Yogurt and calamansi to cool it down.'])

# 15
dish('chicken-asado-siopao', 'Chicken asado siopao', 'Filipino-Chinese · Steamed buns, yeast-raised', 'Filipino', 'Classic', 'Sakto', 'Merienda or light meal', 50, 15, 'Steamer, paper squares',
 'kk-siopao-asado', 'two round fluffy white steamed buns, one opened to show brown saucy shredded chicken filling',
 'Soft white buns with sticky-sweet asado inside. The dough rises with yeast alone, and there is no salted egg in the middle.',
 ['Most siopao dough uses baking powder, which often contains phosphate additives. Yeast does the job here.', 'Salted egg is left out; a small slice can add a few hundred milligrams of sodium.', 'The filling is thick and well flavored, so you do not need the bottled sauce.'],
 [flour(320, '2½ cups'), I('yeast', 6, '2 tsp', 'instant dry yeast', 'Yeast', None, 'Pantry'), sugar(40, '3 tbsp', 'sugar, for the dough'), water(180, '¾ cup', 'lukewarm water'), oil(41, '3 tbsp', 'cooking oil: 2 tbsp for the dough, 1 tbsp for the filling'), thigh(40, 16, 36, 'chicken thigh, boneless, skin removed'), onion(100, '1 large', 'onion, chopped'), garlic(12, '4 cloves'), toyo(18, '1 tbsp'), bsug(16, '1 tbsp + 1 tsp'), spice(1, '1 piece', 'whole star anise'), corns(12, '1½ tbsp', 'cornstarch'), water(240, '1 cup', 'water, for the filling')],
 None,
 [S('Make the dough', 'Stir the yeast and 1 teaspoon of the sugar into the lukewarm water and wait 5 minutes. Add the flour, the rest of the sugar and 2 tablespoons oil. Knead 10 minutes, cover, and let it rise 1 hour.', cue='Smooth, and doubled in size.'),
  S('Cook the filling', 'Soften the onion and garlic in 1 tablespoon oil. Add the chicken, water, star anise, soy sauce and brown sugar and simmer 20 minutes. Shred the chicken, take out the star anise, and thicken with the cornstarch mixed with a little water. Cool completely.', cue='Thick and sticky, with no loose liquid; chicken 74 °C.', chef='Cold filling is easy to wrap. Warm filling leaks.'),
  S('Shape', 'Divide the dough into 8. Flatten each piece with the edges thinner than the center, add filling, gather and pinch shut. Set on paper squares and rest 20 minutes.'),
  S('Steam', 'Steam over gently boiling water 13 to 15 minutes. Turn off the heat and wait 3 minutes before you lift the lid.', cue='Puffed and dry on top; springs back when touched.', chef='Wrap the lid in a towel so water does not drip on the buns.'),
  S('Serve', 'One bun is a serving. Mark the buns: pre-dialysis buns hold about 1 tablespoon of chicken, family and dialysis buns about 2 tablespoons.', kidney='Skip the bottled siopao sauce, or thin 1 teaspoon of the asado sauce with water.')],
 [('Diabetes', 'Use 1 tablespoon sugar in the dough and have it with a boiled egg white.'), ('You are on dialysis and this is breakfast', 'Add 2 scrambled egg whites on the side.')],
 {'soy': 'Use ¼ teaspoon salt instead of the soy sauce.', 'poultry': 'Use finely chopped mushrooms and firm tofu (contains soy).', 'halal': HALAL_CH + ' Use halal-certified soy sauce.'},
 'Freeze steamed buns for 1 month. Steam from frozen 10 minutes.', 'Low, steady steam. A violent boil wrinkles the buns.', [L_P, L_NA, L_RX],
 ('Serve the soft inner bun moistened with asado sauce and finely chopped chicken.', 'Not suitable as bread. Mince the chicken filling to 4 mm and have it with soft lugaw.', 'Blend the filling with water until smooth and have it with smooth lugaw.'), ['Steam', 'Braise'], 'Sweet asado and soft bread', ['Star anise and brown sugar.', 'Onion cooked soft.', 'Plain soft bun to balance it.'], servings=8)

# 16
dish('chicken-hamonado-pineapple', 'Chicken hamonado in pineapple', 'Filipino · Sweet braise, no ham cure', 'Filipino', 'Classic', 'Sakto', LD, 20, 35, 'Wide pan with lid',
 'kk-chicken-hamonado', 'chicken pieces in light golden pineapple glaze with small pineapple chunks and green onion, beside white rice',
 'The fiesta braise that tastes like Christmas ham and has no ham in it. Fresh pineapple, garlic and brown sugar cook down into a glossy glaze.',
 ['Pineapple is one of the lower-potassium fruits, so it can flavor the whole dish.', 'No curing salt, no liquid smoke and no bouillon.', 'The glaze is thick enough to cling, so a small spoonful covers the chicken.'],
 [thigh(100, 38, 78), I('pineapple', 320, '2 cups', 'fresh pineapple: half chopped fine for the sauce, half in small chunks', 'Pineapple', 'pineapple', 'Prutas'), onion(100, '1 large', 'onion, sliced'), garlic(18, '6 cloves'), toyo(18, '1 tbsp'), bsug(20, '1½ tbsp'), cala(15, '3 pieces'), bay(), pepper(1, '½ tsp', 'cracked black pepper'), corns(5, '2 tsp', 'cornstarch'), green(12, '2 stalks'), oil(41, '3 tbsp'), water(160, '⅔ cup')],
 RICE,
 [S('Marinate', 'Mix the chicken with the finely chopped pineapple, soy sauce, calamansi and pepper. Refrigerate 30 minutes, no longer than 1 hour.', chef='Fresh pineapple softens meat quickly. Overnight turns chicken mushy.'),
  S('Start the braise', 'Lift the chicken out and save the marinade. Cook the onion and garlic in the oil 3 minutes, add the chicken and turn it for 4 minutes.', cue='Pale gold, not brown.'),
  S('Simmer', 'Add the marinade, water, brown sugar and bay leaves. Bring to a boil, then cover and simmer 18 minutes.', cue=C74, kidney='The marinade touched raw chicken, so it has to boil with it. Do not use it as a dip.'),
  S('Glaze', 'Add the pineapple chunks and the cornstarch mixed with a little water. Simmer uncovered 5 minutes, spooning the sauce over.', cue='Glossy and thick.'),
  S(PLATE, 'Each plate gets 1 cup rice, a quarter of the pineapple and green onion. Pre-dialysis plates get about 38 g of raw-weight chicken, family plates 100 g, and dialysis plates 78 g with 2 scrambled egg whites.', kidney='One tablespoon of glaze is enough.')],
 [('Diabetes', 'Leave out the brown sugar and have two-thirds of the rice. The pineapple is sweet enough.'), ('Fresh pineapple is not in season', 'Use canned pineapple in juice, drained.')],
 {'soy': 'Use a pinch of salt instead of the soy sauce.', 'wheat': 'Use a pinch of salt instead of the soy sauce.', 'poultry': 'Use firm tofu (contains soy) or thick white fish; do not marinate the fish longer than 10 minutes.', 'egg': 'On dialysis, have a little more chicken instead of the egg whites.', 'halal': HALAL_CH + ' Use halal-certified soy sauce.'},
 'Refrigerate within 2 hours and eat within 3 days. It reheats well for baon.', 'Set a timer for the marinade. Thirty minutes is plenty.', [L_NA, L_SUGAR, L_RX],
 ('Slice the chicken thin across the grain, with extra glaze.', 'Mince the chicken and soft pineapple to 4 mm in the glaze.', 'Blend the chicken with the glaze and water until smooth, then sieve.'), ['Braise'], 'Pineapple, garlic and brown sugar', ['Pineapple in the marinade and the sauce.', 'Bay and cracked pepper.', 'A squeeze of calamansi.'], extra=EGG_HD, fluid=sauce(15))

# 17
dish('arroz-a-la-cubana-chicken', 'Arroz a la cubana with chicken', 'Filipino · Giniling, egg, saba and rice', 'Filipino', 'Comfort', 'Sakto', LD, 15, 25, 'Wide pan, small pot, small baking tray',
 'kk-arroz-cubana', 'a mound of rice, sautéed ground chicken with carrot, peas and raisins, a hard-boiled egg cut in half and two thin slices of baked saba',
 'Sunday lunch at lola\'s house on one plate: savory giniling, an egg, and sweet saba beside the rice. The saba is baked, and there is just enough of it.',
 ['Half a saba is the measured banana. A whole one or two is where the potassium climbs.', 'Ground chicken breast in place of pork or beef, and no liver spread or bottled sauce.', 'The egg is part of the protein count, so the giniling is adjusted around it.'],
 [gchick(62, 12, 46), P('egg', 50, 25, 50, 'eggs, hard-boiled (half an egg on pre-dialysis plates)', 'Eggs', 'egg_white_medium_pc', per_piece=50), saba(110, '2 medium', 'ripe saba, peeled, in thin slices'), carrot(60, '1 small', 'carrot, in small dice'), peas(40, '¼ cup'), raisins(12, '4 tsp'), nsat(80, '⅓ cup'), onion(100, '1 large', 'onion, chopped'), garlic(12, '4 cloves'), toyo(12, '2 tsp'), pepper(), oil(48, '3½ tbsp'), water(80, '⅓ cup')],
 RICE,
 [S('Bake the saba', 'Brush the slices with 1 tablespoon oil. Bake at 200 °C for 15 minutes, turning once.', cue='Soft and golden at the edges.'),
  S('Cook the giniling', 'Cook the onion and garlic in the rest of the oil 3 minutes. Add the chicken and break it up for 5 minutes. Add the carrot, tomatoes, water, soy sauce and pepper and simmer 8 minutes. Stir in the peas and raisins for 2 minutes.', cue='Moist, with no puddle of sauce; chicken 74 °C.'),
  S('Boil the eggs', 'Cover the eggs with cold water and bring to a boil. Turn off the heat, cover and wait 12 minutes. Cool in cold water, peel and cut in half.', cue='White set and yolk firm all the way through.', kidney='The usual plate has a runny fried egg. A firm yolk is safer if you are on dialysis, have had a transplant, or take medicines that weaken immunity.'),
  S(PLATE, 'Each plate gets 1 cup rice and 2 or 3 thin slices of saba. Family plates get 62 g of giniling and 1 egg, dialysis plates 46 g and 1 egg, and pre-dialysis plates about 1 tablespoon of chicken and half an egg.', kidney='Do not add ketchup. The tomato and raisins already bring sweet and sour.')],
 [(HIK, 'Leave out the saba and raisins and serve apple slices on the side.'), ('High phosphorus', 'Use 2 egg whites instead of the whole egg.')],
 {'egg': 'Leave out the egg and have more giniling.', 'soy': 'Use a pinch of salt instead of the soy sauce.', 'wheat': 'Use a pinch of salt instead of the soy sauce.', 'poultry': 'Use crumbled firm tofu (contains soy).', 'halal': HALAL_CH},
 'The giniling keeps 3 days in the refrigerator. Cook the egg and saba fresh.', 'Slice the saba thin. You get sweetness in every bite from a small amount.', [L_K, L_P, L_RX],
 ('Serve with soft scrambled egg, very soft carrot and mashed saba; leave out the raisins.', 'Mince the giniling to 4 mm with extra sauce, soft egg and mashed saba, without peas or raisins.', 'Blend the giniling with water until smooth; serve with smooth mashed saba.'), ['Stir-fry', 'Bake'], 'Savory, sweet and homey', ['Tomato and garlic giniling.', 'Raisins and sweet peas.', 'Baked saba on the side.'])

# 18
dish('baked-salmon-sushi', 'Baked salmon sushi tray', 'Filipino · Viral party tray, fully cooked', 'Filipino', 'Creative', 'Handa', 'Lunch or a party table', 25, 35, 'Pot, small baking dish',
 'kk-baked-sushi', 'a baking dish of rice topped with creamy flaked cooked salmon, cucumber, sesame and green onion, one scoop in a lettuce leaf',
 'The sushi bake that took over every handaan. Salmon is cooked through, the rice is dressed with vinegar instead of salt, and you scoop it into crisp lettuce.',
 ['Everything is cooked, so it is safer than raw sushi for people on dialysis or after a transplant.', 'Crab sticks, fish roe, cream cheese and furikake bring most of the salt in the usual tray. Fresh salmon, sesame and chili bring flavor without it.', 'Light mayonnaise is stretched with yogurt.'],
 [ricedry(230, '1¼ cups', 'uncooked short-grain or regular white rice, rinsed'), P('salmon', 72, 22, 58, 'salmon fillet, skin removed', 'Salmon'), vin(30, '2 tbsp', 'rice or cane vinegar'), sugar(12, '1 tbsp'), I('mayo_light', 36, '2½ tbsp', 'light mayonnaise', 'Light mayonnaise', None, 'Bigas at pantry'), yog(60, '¼ cup'), papr(2, '1 tsp'), chili(4, '1 piece', 'red chili, minced'), cuc(160, '1 medium', 'cucumber, in small dice'), I('sesame_seeds', 8, '1 tbsp', 'sesame seeds, toasted', 'Sesame seeds', None, 'Pantry'), green(20, '4 stalks'), I('lettuce', 120, '12 leaves', 'lettuce leaves, for scooping', 'Lettuce'), cala(20, '4 pieces'), oil(41, '3 tbsp'), water(400, '1⅔ cups', 'water, for the rice')],
 None,
 [S('Cook and season the rice', 'Cook the rice in the water. While it is hot, fold in the vinegar and sugar.', cue='Shiny and lightly tangy.'),
  S('Cook the salmon', 'Lay the salmon in a small pan with ½ cup water and the calamansi. Cover and simmer gently 8 minutes. Drain, cool a little, and flake.', cue='Flakes easily and is no longer see-through; 63 °C.'),
  S('Make the topping', 'Mix the salmon with the mayonnaise, yogurt, paprika, chili and 2 tablespoons oil.', cue='Creamy, with visible flakes.'),
  S('Bake', 'Brush a small baking dish with the rest of the oil. Press in the rice, spread the salmon on top, and bake at 190 °C for 15 minutes.', cue='Hot through; top just turning gold.', chef='Press the rice firmly so it scoops in one piece.'),
  S('Finish', 'Top with the cucumber, sesame and green onion.'),
  S(PLATE, 'Each plate gets a quarter of the tray and 3 lettuce leaves. Spread the topping to match: about 22 g of salmon for a pre-dialysis quarter, 72 g for a family quarter and 58 g for a dialysis quarter, which also gets 2 scrambled egg whites.', kidney='Skip the bowl of soy sauce. If you want some, measure ½ teaspoon.')],
 [('Diabetes', 'Have two-thirds of the rice and more cucumber.'), ('Salmon is too expensive', 'Use fresh tuna, tilapia or cream dory.')],
 {'fish': 'Use poached chicken breast, shredded fine.', 'egg': 'Use all yogurt instead of mayonnaise, and have more salmon instead of the egg whites.', 'dairy': 'Leave out the yogurt and use 1 more tablespoon light mayonnaise.', 'sesame': 'Leave out the sesame seeds.', 'halal': HALAL},
 'Refrigerate within 1 hour and eat within 1 day. Reheat until steaming, then add fresh cucumber.', 'Season the rice while it is hot. Cold rice will not take up the vinegar.', [L_NA, L_RICE, L_RX],
 ('Serve the soft center with peeled, finely diced cucumber and no lettuce.', 'Mince the salmon to 4 mm with extra yogurt over very soft, moist rice; no lettuce, cucumber or sesame.', 'Blend the salmon with yogurt and water until smooth; serve with blended rice.'), ['Simmer', 'Bake'], 'Creamy, tangy and a little hot', ['Vinegar rice.', 'Paprika and chili cream.', 'Sesame, cucumber and green onion.'], extra=EGG_HD)

# 19
dish('spanish-style-bangus', 'Spanish-style bangus', 'Filipino · Slow-simmered in oil and spices', 'Filipino', 'Classic', 'Sakto', LD, 15, 60, 'Heavy pot with lid',
 'kk-spanish-style-bangus', 'milkfish pieces in light golden oil with carrot rounds, red bell pepper, bay leaf, peppercorns and chili, beside white rice',
 'The bottled bangus everyone brings home as pasalubong, made in your own pot. Low heat and time do the work, and you decide how much salt goes in.',
 ['Bottled and canned versions are salted and often packed with pickles and olives. This pot has ¼ teaspoon of salt for four.', 'The fish simmers in a little oil and water at low heat, never fried.', 'Boneless bangus means no soft bones to eat. The bones in canned fish are a big source of phosphorus.'],
 [P('bangus', 92, 34, 74, 'boneless bangus, in 5 cm pieces', 'Bangus, boneless'), carrot(100, '1 large', 'carrot, in rounds'), bell(80, '1 small', 'red bell pepper, in strips'), garlic(24, '8 cloves', 'garlic, whole and lightly crushed'), chili(6, '2 pieces', 'red chili, whole'), bay(), pepper(2, '2 tsp', 'whole black peppercorns'), papr(2, '1 tsp', 'sweet paprika'), vin(20, '4 tsp', 'cane vinegar'), salt(1.5, '¼ tsp'), oil(54, '4 tbsp', 'olive or canola oil'), water(240, '1 cup')],
 RICE,
 [S('Layer the pot', 'Put the carrot, garlic, bay leaves, peppercorns and chili on the bottom. Lay the fish on top, skin side down, in one layer.', chef='The carrots keep the fish off the hot bottom, so it never sticks.'),
  S('Add the liquids', 'Mix the oil, water, vinegar, paprika and salt and pour it over.'),
  S('Simmer low', 'Bring to a bare simmer, cover, and cook over the lowest heat 40 minutes. Do not stir; tilt the pot to baste.', cue='Small lazy bubbles, never a boil.'),
  S('Reduce', 'Add the bell pepper and simmer uncovered 10 to 12 minutes.', cue='Most of the water is gone and the oil is golden and clear.'),
  S(PLATE, 'Each plate gets 1 cup rice, carrot, bell pepper and 1 tablespoon of the seasoned oil. Pre-dialysis plates get 1 small piece of fish (about 34 g), family plates 92 g, and dialysis plates 74 g with 2 scrambled egg whites.', kidney='Pour the seasoned oil over the rice. It is good energy with almost no potassium or phosphorus.')],
 [(HIK, 'Leave out the bell pepper and half the carrot.'), ('You need to lose weight', 'Leave most of the oil in the pot and have two-thirds of the rice.')],
 {'fish': 'Use chicken thigh and simmer until it reads 74 °C.', 'egg': 'On dialysis, have a little more fish instead of the egg whites.', 'halal': HALAL},
 'Refrigerate within 2 hours in a covered glass dish and eat within 3 days. Do not can or bottle it at home: low-acid fish in oil can grow botulism.', 'Lowest heat, no stirring. Patience is the recipe.', [L_BANGUS, L_NA, L_RX],
 ('Flake the fish, check for bones, and serve with the very soft carrot.', 'Mince the fish and soft carrot to 4 mm with some of the oil; check again for bones.', 'Blend the fish and carrot with the pan liquid until smooth, then sieve.'), ['Braise'], 'Garlic, bay and warm paprika', ['Whole garlic cooked until sweet.', 'Peppercorn and bay.', 'Paprika-gold oil over the rice.'], extra=EGG_HD, fluid=sauce(15))

# 20
dish('quick-atchara-steamed-fish', 'Quick atchara with steamed fish', 'Filipino · Green papaya pickle, lower salt', 'Filipino', 'Classic', 'Tipid', LD, 30, 20, 'Pot, steamer, clean glass jar',
 'kk-atchara', 'shredded green papaya pickle with carrot, bell pepper and raisins next to steamed white fish and white rice',
 'Sweet, sour and crunchy atchara with a fraction of the salt, served the way it is meant to be eaten: a cold heap beside plain fish and hot rice.',
 ['Most atchara recipes salt the papaya heavily. Here the papaya is salted lightly, rinsed and squeezed.', 'Vinegar and sugar do the flavoring; this is a 1-week refrigerator pickle, not a shelf-stable one.', 'A bright pickle makes plain steamed fish taste finished without patis or toyo.'],
 [tilapia(100, 38, 80, 'white fish fillet (tilapia or cream dory)'), I('green_papaya', 360, '4 cups', 'green papaya, peeled, seeded and finely shredded', 'Green papaya', 'green_papaya'), carrot(60, '1 small', 'carrot, in fine strips'), bell(50, '½ medium', 'red bell pepper, in fine strips'), ginger(20, '1 thumb', 'ginger, in fine strips: half for the fish'), onion(50, '1 small', 'red onion or shallot, sliced thin'), garlic(9, '3 cloves', 'garlic, sliced thin'), raisins(12, '4 tsp'), vin(160, '⅔ cup', 'cane or coconut vinegar'), sugar(50, '¼ cup'), salt(1.8, '⅓ tsp'), pepper(1, '1 tsp', 'whole black peppercorns'), oil(41, '3 tbsp'), green(12, '2 stalks')],
 RICE,
 [S('Salt, rinse and squeeze', 'Rub the papaya with the salt and leave it 15 minutes. Rinse under running water and squeeze very dry in a clean cloth.', cue='Limp, dry and still crisp to bite.', kidney='Rinsing takes some of the salt away. Our label counts all of it, so the real number is lower.'),
  S('Make the brine', 'Simmer the vinegar, sugar, peppercorns, garlic and half the ginger 3 minutes. Cool to warm.', cue='Sugar dissolved.'),
  S('Pickle', 'Pack the papaya, carrot, bell pepper, onion and raisins into a clean jar. Pour the brine over, press down, cover and refrigerate at least 2 hours, better overnight.', cue='Vegetables under the brine.'),
  S('Steam the fish', 'Lay the fish over the rest of the ginger. Steam 8 to 10 minutes. Warm the oil with the green onion for 30 seconds and spoon it over.', cue='Opaque and flakes; 63 °C.'),
  S(PLATE, 'Each plate gets 1 cup rice and a quarter of the atchara, lifted out of the brine and drained. Pre-dialysis plates get 1 small piece of fish (about 38 g), family plates 100 g, and dialysis plates 80 g with 2 scrambled egg whites.', kidney='Eat the vegetables and leave the brine in the jar.')],
 [('Diabetes', 'Use half the sugar and leave out the raisins.'), ('Reflux', 'Rinse the atchara quickly before you eat it.')],
 {'fish': 'Serve it with poached chicken breast.', 'egg': 'On dialysis, have a little more fish instead of the egg whites.', 'halal': HALAL + ' Use cane or coconut vinegar.'},
 'Keep the atchara in the refrigerator and finish it within 1 week. Eat the fish the same day.', 'Squeeze the papaya until your hands are tired. Dry papaya stays crunchy.', [L_NA, L_FIL, L_RX],
 ('Simmer the papaya in the brine 10 minutes until soft, and leave out the peppercorns and raisins.', 'Mince the soft papaya and fish to 4 mm with a little oil and thickened brine.', 'Blend the fish with warm water until smooth; leave out the atchara.'), ['Steam', 'Simmer'], 'Sweet, sour and crunchy', ['Ginger and garlic in the brine.', 'Raisins that plump up overnight.', 'Hot green onion oil on the fish.'], extra=EGG_HD)

# 21
dish('ginataang-bilo-bilo-light', 'Ginataang bilo-bilo, light', 'Filipino · Rice balls in warm coconut', 'Filipino', 'Comfort', 'Tipid', 'Merienda', 20, 25, 'Pot',
 'kk-ginataang-bilo-bilo', 'white glutinous rice balls, clear sago, small cubes of orange kamote and a few slices of saba in creamy coconut sauce',
 'A warm bowl for a rainy afternoon. Chewy rice balls and sago carry the gata, with just enough kamote and saba to taste like home.',
 ['The classic bowl is heavy on saba, kamote, gabi and ube, which are the high-potassium parts. Here they are the accent, and rice balls and sago are the base.', 'The coconut milk is thinned with water and thickened by the sago.', 'No salt and no canned milk.'],
 [malag(150, '1¼ cups'), water(120, '½ cup', 'water, for the dough'), tapioca(36, '¼ cup', 'small sago pearls'), I('kamote', 90, '½ small', 'kamote, in 1 cm cubes, boiled and drained', 'Kamote', 'kamote'), saba(70, '1 large', 'ripe saba, in thin slices'), gata(200, '¾ cup + 1 tbsp'), sugar(48, '¼ cup'), water(600, '2½ cups')],
 None,
 [S('Boil the sago', 'Drop the sago into plenty of boiling water and cook until see-through with a tiny white dot, about 15 minutes. Rinse and drain.', cue='Clear and bouncy.'),
  S('Boil the kamote', 'Boil the kamote cubes in plenty of water 8 minutes. Drain and throw the water away.', cue='Just tender.', kidney='Boiling in plenty of water takes out part of the potassium. Our label does not count that.'),
  S('Roll the bilo-bilo', 'Mix the flour with the water a little at a time until it feels like soft clay. Roll into balls about 1½ cm wide.', cue='Smooth and does not crack.'),
  S('Cook', 'Bring the 2½ cups water to a simmer. Drop in the balls and cook until they float, then 2 minutes more. Add the saba, kamote, sago, sugar and coconut milk and simmer gently 5 minutes, stirring.', cue='Lightly thick; the balls are soft all the way through.', chef='Add the gata last and keep the heat low so it stays smooth.'),
  S('Serve', 'Share into 6 small bowls, about ⅔ cup each. Everyone gets the same serving.', kidney='The sauce counts toward your fluid: about 80 mL in each bowl.')],
 [(HIK, 'Leave out the kamote and saba and add canned pineapple, drained.'), ('Diabetes', 'Use 2 tablespoons sugar and have half a bowl after a meal, not on its own.')],
 {'halal': HALAL, 'vegan': 'Already vegan.'},
 'Refrigerate within 1 hour and eat the next day. Add a splash of hot water when you reheat it; the balls firm up when cold.', 'Rest the dough 5 minutes before rolling. It cracks less.', [L_K, L_FIL, L_SUGAR],
 ('Make the balls the size of a pea and cook them very soft. Sticky rice is a choking risk, so ask your swallowing therapist first.', 'Not suitable: sticky rice balls and sago cannot be minced safely.', 'Not suitable.'), ['Simmer'], 'Warm coconut and ripe banana', ['Ripe saba for fragrance.', 'Light gata at the end.', 'Chewy bilo-bilo and sago.'], servings=6, fluid=dict(family=80, nd=80, hd=80, note='Coconut sauce'), texnote='Sticky and chewy pieces in a thin sauce. If you have trouble swallowing, choose another dessert.')

# 22
dish('kutsinta-no-lye', 'Kutsinta without lye', 'Filipino · Steamed brown rice cakes', 'Filipino', 'Classic', 'Tipid', 'Merienda', 10, 35, 'Steamer, small molds',
 'kk-kutsinta', 'small shiny orange-brown steamed rice cakes with fresh grated coconut on banana leaf',
 'Shiny, bouncy and dark gold, with fresh niyog on top. Tapioca starch gives the chew that lihiya usually gives.',
 ['Lihiya (lye water) is a strong alkali that is easy to over-measure at home. Tapioca starch gives the bounce without it.', 'Rice flour and tapioca starch are low in potassium and phosphorus.', 'There is no baking powder, no salt and no egg.'],
 [rflour(130, '¾ cup + 1 tbsp'), tapioca(50, '6 tbsp', 'tapioca starch'), bsug(80, '6 tbsp', 'brown or muscovado sugar'), atsuete(1.5, '½ tsp'), water(480, '2 cups'), niyog(40, '½ cup'), oil(9, '2 tsp', 'cooking oil, for the molds')],
 None,
 [S('Mix the batter', 'Whisk the rice flour, tapioca starch, sugar and atsuete. Add the water slowly and whisk until smooth. Strain and rest 20 minutes.', cue='Thin, like milk, with no lumps.'),
  S('Heat the molds', 'Oil 12 small molds and set them in the hot steamer for 2 minutes.', chef='Hot molds make the dimple in the middle, the mark of good kutsinta.'),
  S('Steam', 'Stir the batter again and fill the molds three-quarters full. Steam over medium heat 25 to 30 minutes, with a towel under the lid.', cue='Set and shiny; a toothpick comes out sticky but not wet.', chef='Stir before every pour. The starch sinks fast.'),
  S('Cool', 'Cool completely, at least 1 hour, then loosen the edges and unmold.', cue='Bouncy and clean from the mold.'),
  S('Serve', 'A serving is 2 pieces with 1 tablespoon of coconut.', kidney='The coconut is the main source of potassium here, so measure it.')],
 [('Diabetes', 'Have 1 piece after a meal and use ¼ cup sugar in the batch.'), (HIK, 'Use white sugar and half the coconut.')],
 {'halal': HALAL, 'vegan': 'Already vegan.'},
 'Keep the cakes and coconut apart. Refrigerate, eat within 2 days, and steam 2 minutes to soften. Fresh coconut spoils within hours at room temperature.', 'Let them cool fully before you unmold. Warm kutsinta sticks and tears.', [L_P, L_FIL, L_SUGAR],
 ('Cut into pea-size pieces, without coconut. They are sticky, so ask your swallowing therapist first.', 'Not suitable: too sticky to mince safely.', 'Not suitable.'), ['Steam'], 'Brown sugar and fresh coconut', ['Dark sugar in the batter.', 'Atsuete for color.', 'Fresh niyog on top.'], servings=6, texnote='Sticky and chewy. If you have trouble swallowing, choose another dessert.')

# 23
dish('sapin-sapin-light', 'Sapin-sapin, light', 'Filipino · Three-layer steamed rice cake', 'Filipino', 'Creative', 'Tipid', 'Merienda or dessert', 25, 55, 'Steamer, 18 cm round tin',
 'kk-sapin-sapin', 'slices of a steamed sticky rice cake with violet, yellow and white layers and a little toasted coconut on banana leaf',
 'The prettiest kakanin on the table. Purple kamote and a pinch of turmeric color the layers, and there is no condensed milk in the batter.',
 ['Ube halaya and condensed milk are the usual high-potassium and high-phosphorus parts. A little purple kamote gives the color.', 'Thinned coconut milk keeps it soft and fragrant.', 'It is rich, so the serving is one slim slice.'],
 [malag(160, '1⅓ cups'), rflour(40, '¼ cup'), gata(200, '¾ cup + 1 tbsp'), water(260, '1 cup + 1 tbsp'), sugar(88, '7 tbsp'), I('kamote', 80, '½ small', 'purple kamote, boiled, drained and mashed smooth', 'Kamote', 'kamote'), turm(0.5, '¼ tsp'), niyog(24, '⅓ cup', 'grated coconut, toasted in a dry pan'), oil(5, '1 tsp', 'cooking oil, for the tin')],
 None,
 [S('Toast the coconut', 'Stir the grated coconut in a dry pan over low heat 8 to 10 minutes.', cue='Light gold and fragrant, not dark.'),
  S('Mix the batter', 'Whisk the two flours, sugar, coconut milk and water until smooth. Divide into 3 bowls. Blend the kamote into one, stir the turmeric into the second, and leave the third white.', cue='Pourable, like pancake batter.', chef='If the violet batter is thicker, loosen it with a tablespoon of water so the layers match.'),
  S('Steam the first layer', 'Oil the tin, pour in the white batter, and steam 15 minutes with a towel under the lid.', cue='Set and no longer milky on top.'),
  S('Add the other layers', 'Pour the yellow batter over and steam 15 minutes. Pour the violet batter over and steam 20 minutes.', cue='Center firm; a toothpick comes out sticky but not wet.', chef='Wait until each layer is set or the colors run together.'),
  S('Cool and serve', 'Cool completely. Cut into 8 slim slices with an oiled knife and top with the toasted coconut.', kidney='One slice is a serving. Sticky rice cakes are easy to overeat.')],
 [('Diabetes', 'Cut into 12 pieces and have one after a meal.'), (HIK, 'Color the violet layer with a few drops of food color instead of kamote.')],
 {'halal': HALAL, 'vegan': 'Already vegan.'},
 'Keeps 1 day covered in a cool place or 2 days in the refrigerator. Steam 3 minutes to soften it.', 'Oil the knife and wipe it between cuts for clean stripes.', [L_K, L_P, L_SUGAR],
 ('Cut into pea-size pieces, without coconut. It is sticky, so ask your swallowing therapist first.', 'Not suitable: too sticky to mince safely.', 'Not suitable.'), ['Steam'], 'Soft coconut and toasted niyog', ['Coconut milk in every layer.', 'Earthy purple kamote.', 'Toasted coconut on top.'], servings=8, texnote='Sticky and chewy. If you have trouble swallowing, choose another dessert.')

# 24
dish('mango-sago-light', 'Mango sago, light', 'Filipino · Viral chilled dessert', 'Filipino', 'Creative', 'Sakto', 'Merienda or dessert', 15, 20, 'Pot, blender',
 'kk-mango-sago', 'clear sago pearls and ripe mango cubes in light milky mango cream in a small glass',
 'The chilled mango dessert all over your feed, in a small glass. One ripe mango, sago and a light coconut-milk cream, with no condensed or evaporated milk.',
 ['A small measured amount of mango, about ⅓ cup, flavors the whole glass.', 'Condensed and evaporated milk concentrate phosphorus and potassium. A little fresh milk and gata give the creaminess.', 'Sago is almost pure starch, so it adds body and energy with very little potassium or phosphorus.'],
 [tapioca(64, '7 tbsp', 'small sago pearls'), I('mango', 220, '1 medium', 'ripe mango: half blended, half in small cubes', 'Mango', 'mango', 'Prutas'), milk(120, '½ cup', 'fresh milk, cold'), gata(60, '¼ cup'), sugar(28, '2 tbsp + 1 tsp'), cala(10, '2 pieces')],
 None,
 [S('Boil the sago', 'Drop the sago into plenty of boiling water. Cook 12 to 15 minutes, turn off the heat, cover and wait 5 minutes. Rinse in cold water and drain.', cue='Clear all the way through.', chef='Rinse well. The loose starch is what makes it gluey.'),
  S('Heat the gata', 'Simmer the coconut milk with the sugar 3 minutes. Cool.', cue='Sugar melted.'),
  S('Blend the cream', 'Blend half the mango with the cold milk, sweetened gata and calamansi.', cue='Smooth and pale yellow.'),
  S('Mix and chill', 'Fold in the sago and mango cubes. Chill at least 1 hour.', cue='Lightly thick.'),
  S('Serve', 'Share into 4 small glasses, about ⅔ cup each. Everyone gets the same serving.', kidney='It counts toward your fluid: about 60 mL in each glass.')],
 [(HIK, 'Use half the mango and add canned pineapple, drained.'), ('Diabetes', 'Leave out the sugar and have half a glass after a meal.')],
 {'dairy': 'Use unsweetened rice milk without added phosphate instead of fresh milk.', 'halal': HALAL},
 'Refrigerate and eat within 1 day. The sago hardens after that.', 'Use a very ripe mango and you can cut the sugar in half.', [L_K, L_P, L_SUGAR],
 ('Use the smallest sago, cooked very soft, and very ripe mango cut to pea size.', 'Leave out the sago and mash very ripe mango to 4 mm in thickened mango cream.', 'Blend the mango cream without sago until smooth.'), ['Simmer', 'No-cook'], 'Ripe mango and cool coconut', ['Blended and cubed mango.', 'Light gata cream.', 'A drop of calamansi.'], fluid=dict(family=60, nd=60, hd=60, note='Milk and coconut cream'), texnote='The mango cream is a thin liquid with soft pearls in it. If your liquids must be thickened, ask your speech-language pathologist first.')

# 25
dish('spanish-bread-light', 'Spanish bread, light', 'Filipino · Panaderia rolls with buttery filling', 'Filipino', 'Classic', 'Tipid', 'Merienda', 40, 18, 'Oven, lined tray',
 'kk-spanish-bread', 'small soft golden rolls dusted with bread crumbs, one opened to show a thin buttery sweet filling',
 'The warm roll from the corner panaderia with its buttery, sugary swirl. Oil in the dough, unsalted butter in the swirl, and a measured pinch of salt are the whole change.',
 ['Bakery rolls get their salt from salted margarine and dough improvers. This dough has ¼ teaspoon of salt for ten rolls, and the butter goes only where you taste it.', 'Yeast lifts it, so there is no baking powder and no added phosphate.', 'Refined flour is lower in potassium and phosphorus than whole wheat, which helps when your lab results are high.'],
 [flour(310, '2½ cups'), I('yeast', 6, '2 tsp', 'instant dry yeast', 'Yeast', None, 'Pantry'), sugar(40, '3 tbsp', 'sugar, for the dough'), milk(150, '⅔ cup', 'fresh milk, lukewarm'), egg(1, '1 medium', 'egg, beaten'), oil(27, '2 tbsp', 'cooking oil, for the dough'), butter(42, '3 tbsp', 'unsalted butter, soft, for the filling'), bsug(48, '¼ cup', 'brown sugar, for the filling'), crumbs(36, '⅓ cup', 'plain bread crumbs: 2 tbsp for the filling, the rest to coat'), salt(1.5, '¼ tsp')],
 None,
 [S('Make the dough', 'Stir the yeast and 1 teaspoon of the sugar into the milk and wait 5 minutes. Add the flour, the rest of the sugar, the egg, salt and oil. Knead 10 minutes.', cue='Smooth, soft and stretchy.'),
  S('Let it rise', 'Cover and leave in a warm place about 1 hour.', cue='Doubled in size.'),
  S('Mix the filling', 'Stir the butter with the brown sugar and 2 tablespoons bread crumbs.', cue='A spreadable paste.'),
  S('Roll', 'Divide the dough into 10. Roll each piece into a long triangle, spread with filling, and roll up from the wide end. Coat with the rest of the bread crumbs.', chef='Keep the filling 1 cm from the edge so it stays inside.'),
  S('Bake', 'Rest 30 minutes on a lined tray, seam side down. Bake at 175 °C for 16 to 18 minutes.', cue='Light gold, and the bottom sounds hollow.'),
  S('Serve', 'One roll is a serving.', kidney='On dialysis, add scrambled egg whites. A roll alone is mostly starch and fat.')],
 [('Diabetes', 'Use half the filling and have it with egg whites, not with a sweet drink.'), ('You are on dialysis and this is breakfast', 'Add 2 scrambled egg whites on the side.')],
 {'dairy': 'Use water for the milk and cooking oil for the butter.', 'egg': 'Leave out the egg and add 3 tablespoons milk.', 'halal': HALAL},
 'Keeps 2 days in a covered container or 1 month in the freezer. Warm 5 minutes in a low oven.', 'Do not add more flour when the dough feels sticky. Keep kneading; it will come together.', [L_P, L_NA, L_SUGAR],
 ('Soak a warm roll in a little warm milk until soft all the way through.', 'Not suitable as bread. Have the filling flavors in soft lugaw instead.', 'Not suitable.'), ['Bake'], 'Butter, brown sugar and warm bread', ['Milk in the dough.', 'Brown sugar swirl.', 'Toasted crumbs outside.'], servings=10)
