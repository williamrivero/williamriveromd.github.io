"""New dishes batch 14 (Dec 20 2026): William "add 48 more recipes", "Vary proteins in the new dishes".
Batch 3 of 3: everyday mains (chicken 6, fish 3, shrimp/seafood 4, tofu 2, egg 1). No pork, beef or processed meat;
gentle methods only (air fryer allowed); no mirin or sake."""
import sys; sys.path.insert(0, '/home/user/kkgen')
from common import *
from n1 import L_RX, HALAL, TEX_CHICK, TEX_FISH, NOLIQ, CB, CT, HERBS, BUT, LEMON
from n2 import SUG, CORN, GO, CAB, CAR
from n3 import L_POT, L_SUG
from n4 import CAL, EGGI
from n5 import BS
from n9 import L_NA, L_P, TEX_SOUP, TEX_NOOD, SHRIMP
from n10 import GATA
from n12 import BELL, TOFU, SQUID, AIR
from n13 import EGGS, VIN, TEX_EGG
FIL = 'Filipino'
LD = 'Lunch or dinner'
HAL_SEA = 'Seafood needs no halal slaughter; check that the soy sauce and other bottled items are halal-certified.'
TIL = lambda fam, nd, hd, l='tilapia fillet': P('tilapia', fam, nd, hd, l, 'Tilapia fillet', None)
BANGUS = lambda fam, nd, hd, l: P('bangus', fam, nd, hd, l, 'Bangus, boneless', None)
YOG = lambda g, h, l='plain yogurt': I('yogurt', g, h, l, 'Plain yogurt', None, 'Bigas at pantry')
CUC = lambda g, h, l='cucumber, sliced': I('cucumber', g, h, l, 'Cucumber', 'cucumber')
TOM = lambda g, h, l='tomato, chopped': I('tomato', g, h, l, 'Tomato', 'tomato')
LET = lambda g, h, l='lettuce leaves': I('lettuce', g, h, l, 'Lettuce', None)
SAY = lambda g, h, l='sayote, peeled and cut in chunks': I('sayote', g, h, l, 'Sayote', 'sayote')
SPICE = lambda g, h, l: I('spices_dried', g, h, l, 'Spices', None, 'Pantry')
CUMIN = lambda g=1, h='½ tsp': I('spices_dried', g, h, 'ground cumin', 'Ground cumin', None, 'Pantry')
PAP = lambda g=2, h='1 tsp', l='paprika': I('paprika', g, h, l, 'Paprika', None, 'Pantry')
BAY = lambda g=0.6, h='3 leaves': I('bay_leaf', g, h, 'bay leaves (laurel)', 'Laurel', None, 'Pantry')
CHILI = lambda g=5, h='1 piece', l='chili, sliced': I('chili', g, h, l, 'Chili', None)
LEMG = lambda g=20, h='2 stalks', l='tanglad (lemongrass), bruised': I('lemongrass', g, h, l, 'Tanglad (lemongrass)', None)
NOODLE = lambda g, h, l='rice noodles (bihon)': I('bihon', g, h, l, 'Rice noodles', None, 'Bigas at pantry')
TORT = lambda: [I('rice_raw', 120, '¾ cup', 'rice flour (white), for the tortillas', 'Rice flour', None, 'Bigas at pantry'),
                I('sago', 30, '3 tbsp', 'tapioca starch, for the tortillas', 'Tapioca starch', None, 'Bigas at pantry'),
                I('egg_white', 33, '1 egg white', 'egg white, the tortilla binder', 'Eggs', 'egg_white_medium_pc', 'Karne at isda'),
                salt(0.5, 'a pinch'), water(120, '½ cup', 'hot water, for the tortillas')]
TORT_MISE = 'Tortillas: mix rice flour, tapioca starch, egg white, salt and hot water into a soft dough; roll 8 small thin rounds between plastic and cook 1 minute a side in a dry pan. Keep warm under a cloth.'
TEX_TOFU = dict(soft='Cut into 1.5 cm cubes; keep the sauce on.', minced='Mash to 4 mm with the sauce.', pureed='Blend with a little warm broth until smooth.')
TEX_SHRIMP = dict(soft='Chop the shrimp into 1 cm pieces.', minced='Mince the shrimp to 4 mm and moisten with sauce.', pureed='Blend with warm broth until smooth.')
TEX_TACO = dict(soft='Serve the filling over soft rice instead of a tortilla; flake the fish small.', minced='Mince the filling to 4 mm; skip the tortilla and slaw.', pureed='Not suitable as tacos; blend the filling with broth and serve with smooth rice porridge.')

# 1 Classic chicken adobo
save(dict(slug='chicken-adobo-classic-low-sodium', title='Classic chicken adobo, lower sodium', kicker='Filipino · The everyday adobo, measured',
 cuisine=FIL, style='Classic', tier='Tipid', meal=LD, time=dict(prep=10, cook=40), equipment='Heavy pan with lid',
 image='kk-chicken-adobo-classic', image_alt='Photograph of braised chicken adobo pieces glossy with a dark garlic-vinegar sauce, whole peppercorns and bay leaves, beside rice and steamed pechay',
 summary='The adobo every home cooks: chicken braised in vinegar, lots of garlic, bay leaf and peppercorns. One tablespoon of reduced-sodium soy sauce for the whole pot instead of half a cup of regular.',
 why=['Vinegar, garlic and pepper carry the flavor, so the soy sauce drops to 1 tablespoon (reduced-sodium) for 4 plates.',
      'Skinless boneless thigh: tender after braising, with no skin fat.', 'A steamed green on the side instead of a second salty ulam.'],
 ingredients=[CT(90, 25, 65, 'chicken thigh, skinless and boneless, in large pieces'), VIN(80, '⅓ cup'), toyo(15, '1 tbsp'), garlic(30, '1 head', 'garlic, crushed'),
  BAY(), I('black_pepper', 2, '1 tsp', 'whole black peppercorns, lightly crushed', 'Black pepper', None, 'Pantry'), BS(8, '2 tsp'), water(240, '1 cup'), oil(4.5, '1 tsp'),
  I('pechay', 200, '1 bunch', 'pechay, for steaming on the side', 'Pechay', 'pechay_native')],
 fluid=dict(family=20, nd=20, hd=15, note='Sauce'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Combine vinegar, soy sauce, garlic, bay leaves, peppercorns, sugar and water.'],
 steps=[dict(t='Braise', d='Put the chicken and the vinegar mix in the pan. Bring to a boil without stirring for 3 minutes so the vinegar mellows, then cover and simmer 25 minutes.', cue='Chicken tender; no pink inside.'),
  dict(t='Reduce', d='Uncover and simmer until the sauce thickens, about 8 minutes. Lift out the chicken and sear it a minute in the teaspoon of oil, then return it to the sauce.', cue='Sauce coats a spoon.'),
  dict(t='Greens', d='Steam the pechay 2 minutes.'),
  dict(t='Plate by kidney need', d='Each plate gets 1 cup rice, pechay and a spoon of sauce. Pre-dialysis plates 25 g chicken (1 small piece); dialysis plates 65 g and 2 egg whites.', kidney='Spoon the sauce over the meat, not the rice; most of the sodium is in the sauce.')],
 swaps=[dict(**{'if': 'High potassium (above 5.5)', 'do': 'Serve with steamed cabbage instead of pechay.'}), dict(**{'if': 'Diabetes', 'do': 'Skip the sugar; the adobo is still balanced.'})],
 swaps_for={'soy': 'Use ½ teaspoon salt instead of the soy sauce.', 'halal': HALAL},
 leftovers='Adobo tastes better the next day; keeps 3 days in the fridge.', chef_note='Do not stir until the vinegar has boiled a few minutes, or it stays sharp.',
 links=[L_RX, L_NA], texture=TEX_CHICK, texture_note=NOLIQ, method=['Braise'],
 flavor=dict(name='Adobo the classic way', layers=['Vinegar.', 'A whole head of garlic.', 'Peppercorn and bay.']), tuned=1))

# 2 Filipino chicken curry
save(dict(slug='filipino-chicken-curry-light', title='Filipino chicken curry, light', kicker='Filipino · Yellow curry with sayote',
 cuisine=FIL, style='Comfort', tier='Sakto', meal=LD, time=dict(prep=15, cook=35), equipment='Pot',
 image='kk-filipino-chicken-curry', image_alt='Photograph of a bowl of pale yellow coconut chicken curry with sayote, carrot and red bell pepper, beside rice',
 summary='The Pinoy chicken curry with coconut milk, made with sayote instead of potato and diluted gata, so it stays creamy but lighter in potassium and fat.',
 why=['Sayote replaces potato: much less potassium.', 'Half a cup of coconut milk for 4 plates, thinned with water.',
      'Curry powder, turmeric, garlic and ginger instead of a curry cube.'],
 ingredients=[CB(90, 25, 65, 'chicken breast, in chunks'), GATA(120, '½ cup'), water(360, '1½ cups'), SAY(300, '1 large'), CAR(80, '1 small', 'carrot, in chunks'),
  BELL(80, '1 small', 'red bell pepper, in strips'), onion(80, '1 medium', 'onion, chopped'), garlic(12, '4 cloves'), ginger(10, '1 thumb', 'ginger, minced'),
  SPICE(6, '2 tsp', 'curry powder'), I('turmeric', 1, '¼ tsp', 'ground turmeric', 'Ground turmeric', None, 'Pantry'), patis(6, '1 tsp'), oil(9, '2 tsp')],
 fluid=dict(family=90, nd=90, hd=60, note='Curry sauce'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Cut everything into even bite-size chunks.'],
 steps=[dict(t='Bloom', d='Soften onion, garlic and ginger in the oil 3 minutes; stir in curry powder and turmeric 30 seconds.', cue='Fragrant, not dark.'),
  dict(t='Simmer', d='Add the chicken, stir to coat, then the water. Simmer 10 minutes. Add sayote and carrot; simmer 10 minutes more.', cue='Sayote just tender.'),
  dict(t='Finish', d='Add coconut milk, bell pepper and patis; simmer 3 minutes without boiling hard.'),
  dict(t='Plate by kidney need', d='Each plate gets 1 cup rice and a ladle of vegetables. Pre-dialysis plates 25 g chicken; dialysis plates 65 g, 2 egg whites and less sauce.', kidney='On dialysis, take the vegetables and chicken with a slotted spoon and only 4 tablespoons of sauce.')],
 swaps=[dict(**{'if': 'You want potato', 'do': 'Use 100 g potato cut small, boiled in a big pot of water 10 minutes and drained before adding (leaching).'})],
 swaps_for={'fish': 'Naturally fish-free if you use ¼ teaspoon salt instead of patis.', 'halal': HALAL},
 leftovers='Keeps 3 days in the fridge; reheat gently so the coconut does not split.', chef_note='Add the coconut milk last and keep it at a simmer.',
 links=[L_RX, L_POT], texture=TEX_CHICK, texture_note='Thin curry sauce; thicken it if your speech-language pathologist advised.', method=['Simmer'],
 flavor=dict(name='Pinoy yellow curry', layers=['Toasted curry powder.', 'Ginger-garlic.', 'Soft coconut.']), tuned=1))

# 3 Fish bistek
save(dict(slug='fish-bistek-calamansi', title='Fish bistek with calamansi and onion rings', kicker='Filipino · Bistek, made with fish',
 cuisine=FIL, style='Classic', tier='Sakto', meal=LD, time=dict(prep=10, cook=15), equipment='Nonstick pan',
 image='kk-fish-bistek', image_alt='Photograph of gently seared white fish fillets in a dark glossy calamansi-soy sauce topped with soft onion rings, beside rice and steamed sayote tops',
 summary='Bistek Tagalog without beef: tilapia fillets gently seared, then glazed in calamansi, a little reduced-sodium soy sauce and lots of onion rings.',
 why=['Fish instead of beef.', 'Calamansi does most of the work, so the soy sauce is 2 teaspoons for 4 plates.', 'Gently pan-seared in a teaspoon of oil, not fried.'],
 ingredients=[TIL(100, 30, 75), toyo(10, '2 tsp'), CAL(40, '8 pieces'), onion(150, '2 medium', 'onion, in thick rings'), garlic(9, '3 cloves'), pepper(), SUG(4, '1 tsp'), oil(9, '2 tsp'), water(60, '¼ cup'),
  I('cabbage', 200, '2 cups', 'cabbage, in wedges, steamed on the side', 'Cabbage', 'cabbage_scorpio')],
 fluid=dict(family=15, nd=15, hd=10, note='Sauce'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Mix calamansi, soy sauce, sugar, pepper and water. Pat the fish dry.'],
 steps=[dict(t='Onions', d='Soften the onion rings in 1 teaspoon oil 3 minutes; set aside.'),
  dict(t='Fish', d='Add the other teaspoon of oil and sear the fillets 2 minutes a side over medium heat.', cue='Opaque, flakes easily.'),
  dict(t='Glaze', d='Pour in the calamansi mix with the garlic, let it bubble 1 minute and return the onions on top.'),
  dict(t='Plate by kidney need', d='Each plate gets 1 cup rice and steamed cabbage. Pre-dialysis plates 30 g fish; dialysis plates 75 g and 2 egg whites.')],
 swaps=[dict(**{'if': 'Bangus lover', 'do': 'Use boneless bangus belly-free fillet; same steps.'})],
 swaps_for={'fish': 'Use thin chicken breast fillets; sear 3 minutes a side.', 'soy': 'Use ½ teaspoon patis.', 'halal': HAL_SEA},
 leftovers='Best fresh; keeps 1 day.', chef_note='Keep the onions soft but not brown; they should stay sweet.',
 links=[L_RX, L_NA], texture=TEX_FISH, texture_note=NOLIQ, method=['Gentle pan'],
 flavor=dict(name='Bistek', layers=['Calamansi.', 'Sweet onion rings.', 'Black pepper.']), tuned=1))

# 4 Shrimp salpicao
save(dict(slug='shrimp-salpicao-garlic', title='Shrimp salpicao with toasted garlic', kicker='Filipino-Spanish · Garlicky and quick',
 cuisine=FIL, style='Classic', tier='Handa', meal=LD, time=dict(prep=10, cook=10), equipment='Wide pan',
 image='kk-shrimp-salpicao', image_alt='Photograph of glossy pan-tossed shrimp with golden toasted garlic chips, red bell pepper and parsley, beside rice',
 summary='Salpicao is usually beef cubes in butter, garlic and Worcestershire. This one uses shrimp, a little butter, lots of toasted garlic and reduced-sodium soy sauce.',
 why=['Shrimp instead of beef.', 'No Worcestershire or oyster sauce; 2 teaspoons reduced-sodium soy sauce for 4 plates.', 'Toasted garlic chips give the punch.'],
 ingredients=[SHRIMP(100, 30, 70, 'shrimp, peeled and deveined'), garlic(30, '1 head', 'garlic, thinly sliced'), BUT(14, '1 tbsp'), oil(9, '2 tsp'), toyo(10, '2 tsp'),
  BELL(80, '1 small', 'red bell pepper, in squares'), pepper(), HERBS(5, '1 tbsp', 'parsley, chopped'), CAL(10, '2 pieces'),
  I('zucchini', 200, '1 medium', 'zucchini, sliced, sautéed on the side', 'Zucchini', None)],
 fluid=dict(family=0, nd=0, hd=0, note='No liquid'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Pat the shrimp very dry.'],
 steps=[dict(t='Garlic chips', d='Warm the oil and sliced garlic together over low heat until pale gold, 4 minutes. Lift out.', cue='Light gold; dark garlic turns bitter.'),
  dict(t='Shrimp', d='Raise the heat. Add the butter and shrimp; toss 2 minutes. Add bell pepper, soy sauce and pepper; toss 1 minute.', cue='Shrimp pink and curled.'),
  dict(t='Zucchini', d='Sauté the zucchini in the same pan 2 minutes.'),
  dict(t='Plate by kidney need', d='Top with garlic chips, parsley and calamansi. Each plate gets 1 cup rice and zucchini. Pre-dialysis plates 30 g shrimp (3 medium); dialysis plates 70 g and 2 egg whites.')],
 swaps=[dict(**{'if': 'Gout', 'do': 'Shrimp is moderate in purines; use chicken breast cubes instead.'})],
 swaps_for={'shellfish': 'Use chicken breast cubes; cook 5 minutes.', 'dairy': 'Use oil instead of butter.', 'soy': 'Use a pinch of salt.', 'halal': HAL_SEA},
 leftovers='Best fresh.', chef_note='Dry shrimp sear; wet shrimp steam.',
 links=[L_RX, L_NA], texture=TEX_SHRIMP, texture_note=NOLIQ, method=['Stir-fry'],
 flavor=dict(name='Garlic three ways', layers=['Toasted garlic chips.', 'Garlic butter.', 'Calamansi.']), tuned=1))

# 5 Fish sarciado
save(dict(slug='fish-sarciado-tomato-egg', title='Fish sarciado in tomato and egg sauce', kicker='Filipino · Leftover-fish classic, made fresh',
 cuisine=FIL, style='Comfort', tier='Tipid', meal=LD, time=dict(prep=10, cook=20), equipment='Wide pan with lid',
 image='kk-fish-sarciado', image_alt='Photograph of white fish fillets in a soft tomato sauce with ribbons of cooked egg and green onion, in a shallow pan, beside rice',
 summary='Sarciado is fried fish reheated in a tomato and egg sauce. Here the fillets are gently poached right in the sauce, no frying, with ribbons of egg stirred through.',
 why=['Poached in the sauce, not fried first.', 'Fresh tomatoes, no ketchup or sauce mix.', 'One egg for the whole pan: the ribbons go a long way.'],
 ingredients=[TIL(100, 25, 70), TOM(300, '4 medium', 'tomatoes, chopped'), onion(80, '1 medium', 'onion, chopped'), garlic(9, '3 cloves'), EGGI(50, '1 egg', 'egg, beaten'),
  patis(6, '1 tsp'), pepper(), water(120, '½ cup'), oil(9, '2 tsp'), GO(10, '2 stalks'), I('pechay', 200, '1 bunch', 'pechay, steamed on the side', 'Pechay', 'pechay_native')],
 fluid=dict(family=40, nd=40, hd=25, note='Sauce'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Cut the fillets in 2 pieces each.'],
 steps=[dict(t='Sauce', d='Soften onion and garlic in the oil, add tomatoes and cook 5 minutes until they collapse. Add water and patis.', cue='Soft, saucy tomatoes.'),
  dict(t='Poach', d='Nestle in the fish, cover and simmer 6 minutes.', cue='Fish opaque and flakes.'),
  dict(t='Egg ribbons', d='Drizzle the egg over the sauce, wait 20 seconds, then gently fold.', cue='Soft ribbons, no runny egg.'),
  dict(t='Plate by kidney need', d='Top with green onion. Each plate gets 1 cup rice and pechay. Pre-dialysis plates 25 g fish; dialysis plates 70 g and 2 egg whites.', kidney='Tomato has potassium; on a tight potassium limit take more fish and egg, less sauce.')],
 swaps=[dict(**{'if': 'High potassium (above 5.5)', 'do': 'Use 2 tomatoes and serve with cabbage instead of pechay.'})],
 swaps_for={'fish': 'Use chicken breast slices; simmer 10 minutes.', 'egg': 'Leave out the egg.', 'halal': HAL_SEA},
 leftovers='Keeps 1 day in the fridge.', chef_note='Do not stir the egg in right away; let it set into ribbons first.',
 links=[L_RX, L_POT], texture=TEX_FISH, texture_note=NOLIQ, method=['Simmer'],
 flavor=dict(name='Sarciado', layers=['Collapsed tomatoes.', 'Egg ribbons.', 'Green onion.']), tuned=1))

# 6 Baked sweet-and-sour tofu
save(dict(slug='baked-sweet-sour-tofu', title='Baked sweet-and-sour tofu with pineapple and peppers', kicker='Filipino-Chinese · Crisp-edged tofu, no frying',
 cuisine='Chinese', style='Comfort', tier='Tipid', meal=LD, time=dict(prep=15, cook=30), equipment='Oven or air fryer, pan',
 image='kk-sweet-sour-tofu', image_alt='Photograph of golden baked tofu cubes in a glossy red sweet-and-sour sauce with pineapple tidbits, green and red bell pepper and onion, beside rice',
 summary='Tokwa baked until crisp-edged, then tossed in a sweet-and-sour sauce made from vinegar, a little tomato paste and pineapple, instead of ketchup and a deep fryer.',
 why=['Baked or air-fried tofu instead of deep-fried.', 'Tomato paste and vinegar instead of ketchup.', 'Tofu is a plant protein with less absorbable phosphorus than meat.'],
 ingredients=[TOFU(120, 60, 120, 'firm tofu (tokwa), pressed and cubed'), CORN(16, '2 tbsp', 'cornstarch, for coating and sauce'), oil(9, '2 tsp'),
  I('pineapple_canned', 120, '½ cup', 'pineapple tidbits, drained (save 3 tbsp syrup)', 'Pineapple tidbits, canned', None, 'Bigas at pantry'),
  BELL(150, '1 large', 'bell peppers (red and green), in squares'), onion(80, '1 medium', 'onion, in wedges'), VIN(45, '3 tbsp'), I('tomato_paste', 16, '1 tbsp', 'tomato paste', 'Tomato paste', None, 'Pantry'),
  SUG(25, '2 tbsp'), toyo(5, '1 tsp'), garlic(9, '3 cloves'), water(120, '½ cup')],
 fluid=dict(family=30, nd=30, hd=20, note='Sauce'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Press the tofu 15 minutes under a weight; cube and toss with 1 tablespoon cornstarch and 1 teaspoon oil.',
       'Sauce: whisk vinegar, tomato paste, sugar, soy sauce, pineapple syrup, water and 1 tablespoon cornstarch.'],
 steps=[dict(t='Bake the tofu', d='Bake at 200 °C on a tray for 20 to 25 minutes, turning once, or air fry at 180 °C for 15 minutes, shaking twice.', cue='Golden, firm edges.'),
  dict(t='Sauce', d='Soften onion and garlic in 1 teaspoon oil 2 minutes, add bell pepper 1 minute, then the sauce. Stir until glossy.', cue='Coats a spoon.'),
  dict(t='Toss', d='Add pineapple and tofu; toss just to coat.'),
  dict(t='Plate by kidney need', d='Each plate gets 1 cup rice. Pre-dialysis plates 60 g tofu; dialysis plates 120 g tofu and 2 egg whites.')],
 swaps=[dict(**{'if': 'Diabetes', 'do': 'Use 1 tablespoon sugar and leave out the syrup.'})],
 swaps_for={'soy': 'Use chicken breast cubes, baked 15 minutes, and a pinch of salt instead of soy sauce.', 'vegan': 'Naturally vegan without the egg whites.', 'halal': 'Naturally halal.'},
 leftovers='Tofu softens in the sauce; keep them apart. Keeps 2 days.', chef_note='Toss in the sauce right before serving to keep the edges crisp.',
 links=[L_RX, L_P], texture=TEX_TOFU, texture_note=NOLIQ, method=['Bake'],
 flavor=dict(name='Sweet and sour', layers=['Crisp-edged tofu.', 'Pineapple.', 'Bright vinegar.']), tuned=1))

# 7 Ginisang togue with shrimp
save(dict(slug='ginisang-togue-hipon', title='Ginisang togue with shrimp and tokwa', kicker='Filipino · Quick bean sprout sauté',
 cuisine=FIL, style='Classic', tier='Tipid', meal=LD, time=dict(prep=10, cook=10), equipment='Wok or wide pan',
 image='kk-ginisang-togue', image_alt='Photograph of stir-fried mung bean sprouts with shrimp, tofu cubes, carrot strips and green onion in a wok',
 summary='The carinderia classic: mung bean sprouts sautéed with shrimp, tokwa, carrot and garlic, seasoned with a teaspoon of patis instead of a seasoning cube.',
 why=['Togue is low in potassium for a vegetable.', 'Shrimp and tokwa share the protein.', 'One teaspoon patis for the whole pan.'],
 ingredients=[SHRIMP(50, 20, 40, 'shrimp, peeled'), TOFU(50, 20, 40, 'firm tofu (tokwa), in small cubes'), I('togue', 300, '3 cups', 'togue (mung bean sprouts), tails picked', 'Togue', None),
  CAR(60, '1 small', 'carrot, in thin strips'), onion(60, '1 small', 'onion, sliced'), garlic(9, '3 cloves'), patis(6, '1 tsp'), pepper(), oil(9, '2 tsp'), water(60, '¼ cup'), GO(10, '2 stalks')],
 fluid=dict(family=15, nd=15, hd=10, note='Pan juices'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Rinse the togue and drain well.'],
 steps=[dict(t='Tokwa', d='Brown the tofu cubes in the oil 4 minutes; push aside.', cue='Light gold.'),
  dict(t='Sauté', d='Add garlic and onion 1 minute, then shrimp 1 minute, then carrot and water.'),
  dict(t='Togue', d='Add the togue and patis; toss over high heat 2 minutes only.', cue='Sprouts hot but still crunchy.'),
  dict(t='Plate by kidney need', d='Top with green onion. Each plate gets 1 cup rice. Pre-dialysis plates 20 g shrimp and 20 g tofu; dialysis plates 40 g each and 2 egg whites.')],
 swaps=[dict(**{'if': 'Gout', 'do': 'Use 2 times the tofu and leave out the shrimp.'})],
 swaps_for={'shellfish': 'Use chicken breast strips.', 'soy': 'Use chicken breast strips instead of the tofu.', 'halal': HAL_SEA},
 leftovers='Best fresh; sprouts go limp in the fridge.', chef_note='Two minutes for the togue, no more.',
 links=[L_RX, L_POT], texture=dict(soft='Cook the togue 3 minutes longer; chop the shrimp.', minced='Not suitable: sprouts are stringy.', pureed='Not suitable.'), texture_note=NOLIQ, method=['Stir-fry'],
 flavor=dict(name='Carinderia sauté', layers=['Golden tokwa.', 'Garlic-onion.', 'Crisp togue.']), tuned=1))

# 8 Air-fried tofu sisig
save(dict(slug='air-fried-tofu-sisig', title='Air-fried tofu sisig', kicker='Kapampangan-inspired · Sizzling tofu, no pork',
 cuisine='Filipino (Kapampangan)', style='Creative', tier='Tipid', meal=LD, time=dict(prep=15, cook=20), equipment='Air fryer or oven, pan',
 image='kk-tofu-sisig', image_alt='Photograph of chopped golden tofu sisig with red onion, green chili and calamansi on a cast-iron plate, without a raw egg, beside rice',
 summary='Sisig built on air-fried tokwa: crisp cubes tossed with onion, chili, calamansi, a little light mayonnaise and reduced-sodium soy sauce. No pork, no chicharon, no raw egg.',
 why=['No pig face, liver or chicharon.', 'Air-fried tofu gives the crunch.', 'Calamansi and chili for punch; 2 teaspoons soy sauce for 4 plates.'],
 ingredients=[TOFU(120, 60, 120, 'firm tofu (tokwa), pressed, in 1 cm cubes'), oil(9, '2 tsp'), onion(120, '1 large', 'red onion, finely chopped'),
  I('chili', 10, '2 pieces', 'long green chili, chopped', 'Long green chili', None), CHILI(2, '1 piece', 'siling labuyo, minced (optional)'), garlic(9, '3 cloves'),
  CAL(30, '6 pieces'), toyo(10, '2 tsp'), I('mayo_light', 15, '1 tbsp', 'light mayonnaise', 'Light mayonnaise', None, 'Bigas at pantry'), pepper(),
  CUC(150, '1 medium', 'cucumber, sliced, on the side')],
 fluid=dict(family=0, nd=0, hd=0, note='No liquid'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Press the tofu 15 minutes; cube small and toss with 1 teaspoon oil.'],
 steps=[dict(t='Air fry', d='Air fry the tofu at 180 °C for 15 minutes, shaking twice. Oven: 220 °C for 20 minutes on a tray, turning once.', cue='Golden and crisp outside.'),
  dict(t='Toss', d='Soften garlic and half the onion in 1 teaspoon oil. Off the heat, add tofu, chilies, soy sauce, calamansi, mayonnaise, pepper and the rest of the raw onion.'),
  dict(t='Plate by kidney need', d='Serve on a hot plate with cucumber. Each plate gets 1 cup rice. Pre-dialysis plates 60 g tofu; dialysis plates 120 g and 2 egg whites, cooked into the pan.')],
 swaps=[dict(**{'if': 'You miss the egg on top', 'do': 'Cook an egg white on the hot plate until fully set; no raw egg.'})],
 swaps_for={'soy': 'Use chicken breast, chopped and air-fried 12 minutes, and a pinch of salt.', 'egg': 'Leave out the mayonnaise; add 1 teaspoon oil.', 'vegan': 'Use oil instead of mayonnaise.', 'halal': 'Naturally halal.'},
 leftovers='Keeps 2 days; re-crisp in the air fryer 3 minutes.', chef_note='Dress the tofu off the heat so it stays crisp.',
 links=[L_RX, L_P], texture=TEX_TOFU, texture_note=NOLIQ, method=['Air fry'],
 flavor=dict(name='Sisig, tofu style', layers=['Crisp tokwa.', 'Sharp onion and chili.', 'Calamansi.']), tuned=1))

# 9 Baked fish tacos on rice-flour tortillas
save(dict(slug='baked-fish-tacos-rice-tortilla', title='Baked fish tacos on rice-flour tortillas', kicker='Mexican-inspired · Calamansi slaw and yogurt sauce',
 cuisine='Mexican', style='Creative', tier='Sakto', meal=LD, time=dict(prep=30, cook=15), equipment='Oven or air fryer, nonstick pan',
 image='kk-fish-tacos', image_alt='Photograph of three small soft white tortillas filled with flaked baked white fish, shredded cabbage slaw, a drizzle of white yogurt sauce and cilantro, with calamansi halves',
 summary='Tilapia baked with paprika and cumin, flaked into small homemade rice-flour tortillas with a calamansi cabbage slaw and a yogurt-garlic sauce.',
 why=['Homemade tortillas with a pinch of salt; store tortillas run about 700 mg sodium per 100 g.', 'Baked fish, not battered and fried.', 'Cabbage slaw is low in potassium.'],
 ingredients=[TIL(100, 30, 75), PAP(2, '1 tsp'), CUMIN(1, '½ tsp'), oil(9, '2 tsp'), *TORT(),
  CAB(200, '2 cups'), CAL(20, '4 pieces'), YOG(60, '¼ cup'), garlic(3, '1 clove', 'garlic, grated'), HERBS(5, '1 tbsp', 'cilantro, chopped'), onion(40, '½ small', 'red onion, thinly sliced')],
 fluid=dict(family=0, nd=0, hd=0, note='No liquid'), side=None, plate_extra={'hd': EGG_HD},
 mise=[TORT_MISE, 'Slaw: toss cabbage and onion with calamansi. Sauce: stir yogurt and garlic.'],
 steps=[dict(t='Bake the fish', d='Rub fillets with oil, paprika and cumin. Bake at 200 °C for 10 to 12 minutes, or air fry at 180 °C for 8 minutes.', cue='Opaque; flakes easily.'),
  dict(t='Fill', d='Flake the fish into the warm tortillas; top with slaw, a spoon of yogurt sauce and cilantro.'),
  dict(t='Plate by kidney need', d='Each plate gets 2 tacos. Pre-dialysis tacos hold 30 g fish in all; dialysis plates 75 g fish and 2 egg whites (scrambled into a third taco).')],
 swaps=[dict(**{'if': 'No time for tortillas', 'do': 'Serve the fish and slaw over 1 cup rice.'})],
 swaps_for={'fish': 'Use chicken breast strips, baked 15 minutes.', 'dairy': 'Use 1 tablespoon light mayonnaise thinned with calamansi.', 'egg': 'Bind the tortillas with 1 tablespoon more starch.', 'gluten': 'Naturally gluten-free.', 'halal': HAL_SEA},
 leftovers='Keep fish, slaw and tortillas apart; 1 day.', chef_note='Warm tortillas bend; cold ones crack.',
 links=[L_RX, L_NA], texture=TEX_TACO, texture_note=NOLIQ, method=['Bake'],
 flavor=dict(name='Taco night', layers=['Paprika-cumin fish.', 'Calamansi slaw.', 'Garlic yogurt.']), tuned=1))

# 10 Cantonese lemon chicken
save(dict(slug='cantonese-lemon-chicken-baked', title='Cantonese lemon chicken, baked', kicker='Chinese (Cantonese) · Crisp chicken, glossy lemon sauce',
 cuisine='Chinese (Cantonese)', style='Classic', tier='Sakto', meal=LD, time=dict(prep=15, cook=25), equipment='Oven or air fryer, small pot',
 image='kk-lemon-chicken-cantonese', image_alt='Photograph of sliced golden baked chicken breast with a glossy pale yellow lemon sauce, lemon slices and sesame seeds, beside rice and steamed bok choy',
 summary='The Chinese restaurant favorite, baked: cornstarch-coated chicken breast baked until golden and sliced, with a bright lemon sauce thickened with cornstarch.',
 why=['Baked or air-fried, not deep-fried in batter.', 'Lemon sauce from real lemons and a little sugar; no bottled sauce.', 'No soy sauce needed: the lemon carries it.'],
 ingredients=[CB(90, 25, 65, 'chicken breast, butterflied thin'), EGGI(25, '½ egg', 'egg, beaten, for coating'), CORN(30, '¼ cup', 'cornstarch, for coating and sauce'), oil(9, '2 tsp'), salt(1, '⅛ tsp'),
  LEMON(60, '1 lemon'), SUG(25, '2 tbsp'), water(120, '½ cup'), I('sesame_seeds', 3, '1 tsp', 'sesame seeds, toasted', 'Sesame seeds', None, 'Pantry'), GO(10, '2 stalks'),
  I('pechay', 200, '1 bunch', 'pechay Baguio or bok choy, steamed', 'Pechay', 'pechay_native')],
 fluid=dict(family=30, nd=30, hd=20, note='Lemon sauce'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Season the chicken with the salt. Dip in egg, then press into 3 tablespoons cornstarch.'],
 steps=[dict(t='Bake', d='Brush with oil and bake on an oiled rack at 220 °C for 15 to 18 minutes, turning once, or air fry at 180 °C for 12 to 14 minutes.', cue='Golden; no pink inside.'),
  dict(t='Lemon sauce', d='Simmer lemon juice, zest, sugar and water; stir in 1 tablespoon cornstarch mixed with water.', cue='Glossy and clear.'),
  dict(t='Plate by kidney need', d='Slice the chicken, pour sauce over, scatter sesame and green onion. Each plate gets 1 cup rice and greens. Pre-dialysis plates 25 g chicken; dialysis plates 65 g and 2 egg whites.')],
 swaps=[dict(**{'if': 'Diabetes', 'do': 'Use 1 tablespoon sugar in the sauce.'}), dict(**{'if': 'High potassium (above 5.5)', 'do': 'Serve with steamed cabbage instead of pechay.'})],
 swaps_for={'egg': 'Brush with oil instead of egg before the cornstarch.', 'sesame': 'Leave out the sesame.', 'halal': HALAL},
 leftovers='Keep sauce apart; re-crisp the chicken in the air fryer. 2 days.', chef_note='Sauce just before serving keeps the coating crisp.',
 links=[L_RX, L_NA], texture=TEX_CHICK, texture_note=NOLIQ, method=['Bake'],
 flavor=dict(name='Hong Kong lemon', layers=['Crisp coating.', 'Lemon zest.', 'Sesame.']), tuned=1))

# 11 Vietnamese lemongrass shrimp noodle bowl
save(dict(slug='lemongrass-shrimp-noodle-bowl', title='Lemongrass shrimp rice noodle bowl', kicker='Vietnamese · Bún-style, fresh and cool',
 cuisine='Vietnamese', style='Creative', tier='Sakto', meal=LD, time=dict(prep=25, cook=10), equipment='Pot, pan',
 image='kk-lemongrass-shrimp-bowl', image_alt='Photograph of a bowl of thin rice noodles topped with seared lemongrass shrimp, lettuce, cucumber and carrot ribbons, mint and a small dish of pale dipping sauce',
 summary='A bún bowl: thin rice noodles with seared lemongrass-garlic shrimp, crisp lettuce, cucumber, carrot and herbs, dressed with a diluted calamansi-patis sauce.',
 why=['The dressing is patis diluted with water, calamansi and sugar, so a spoonful is light.', 'Lots of crisp low-potassium vegetables.', 'Rice noodles are low in potassium and phosphorus.'],
 ingredients=[SHRIMP(100, 30, 70, 'shrimp, peeled'), LEMG(20, '2 stalks', 'tanglad (lemongrass), white part minced'), garlic(9, '3 cloves'), SUG(12, '1 tbsp'), oil(9, '2 tsp'),
  NOODLE(200, '200 g dry'), LET(100, '4 leaves', 'lettuce, shredded'), CUC(150, '1 medium', 'cucumber, in matchsticks'), CAR(60, '1 small', 'carrot, in ribbons'), HERBS(10, '½ cup', 'mint and basil leaves'),
  patis(6, '1 tsp'), CAL(40, '8 pieces'), water(60, '¼ cup', 'water, for the sauce'), CHILI(2, '1 piece', 'chili, sliced')],
 fluid=dict(family=20, nd=20, hd=15, note='Dressing'), side=None, plate_extra={'hd': EGG_HD},
 mise=['Toss the shrimp with lemongrass, garlic, 1 teaspoon sugar and 1 teaspoon oil.', 'Sauce: stir patis, calamansi, water, the rest of the sugar and chili.'],
 steps=[dict(t='Noodles', d='Cook the rice noodles 3 to 4 minutes; rinse in cold water and drain.', cue='Soft, not mushy.'),
  dict(t='Shrimp', d='Sear the shrimp in 1 teaspoon oil, 1 minute a side.', cue='Pink and curled.'),
  dict(t='Bowl', d='Noodles at the bottom, vegetables and herbs on top, then the shrimp. Spoon 1 tablespoon sauce over each bowl.'),
  dict(t='Plate by kidney need', d='Each bowl gets 50 g dry noodles. Pre-dialysis bowls 30 g shrimp; dialysis bowls 70 g and 2 egg whites (as a thin omelet, sliced).')],
 swaps=[dict(**{'if': 'Gout', 'do': 'Use chicken breast slices instead of shrimp.'})],
 swaps_for={'shellfish': 'Use thin chicken breast slices; sear 2 minutes a side.', 'fish': 'Use ¼ teaspoon salt in the sauce instead of patis.', 'gluten': 'Naturally gluten-free; check the noodle pack.', 'halal': HAL_SEA},
 leftovers='Keep parts separate; 1 day.', chef_note='Rinse the noodles cold so they do not clump.',
 links=[L_RX, L_NA], texture=TEX_NOOD, texture_note=NOLIQ, method=['Gentle pan'],
 flavor=dict(name='Saigon bowl', layers=['Lemongrass shrimp.', 'Cool herbs.', 'Sweet-sour calamansi sauce.']), tuned=1))

# 12 Greek chicken souvlaki bowl
save(dict(slug='chicken-souvlaki-bowl', title='Chicken souvlaki rice bowl with tzatziki', kicker='Greek · Lemon-oregano chicken, cucumber yogurt',
 cuisine='Mediterranean', style='Creative', tier='Sakto', meal=LD, time=dict(prep=20, cook=15), equipment='Oven or air fryer, skewers',
 image='kk-chicken-souvlaki-bowl', image_alt='Photograph of a rice bowl with lemon-oregano chicken skewer pieces, cucumber-yogurt tzatziki, tomato, red onion and lettuce',
 summary='Lemon, garlic and oregano chicken skewers, air-fried or baked, over rice with a thick cucumber tzatziki, tomato, red onion and lettuce.',
 why=['Lemon, garlic and oregano mean only a pinch of salt.', 'Air-fried or baked, not charred on a grill.', 'Tzatziki made with plain yogurt: no feta.'],
 ingredients=[CB(90, 25, 65, 'chicken breast, in 3 cm cubes'), LEMON(30, '½ lemon'), garlic(12, '4 cloves'), I('spices_dried', 2, '1 tsp', 'dried oregano', 'Spices', None, 'Pantry'), oil(13.6, '1 tbsp'), salt(1, '⅛ tsp'), pepper(),
  YOG(120, '½ cup', 'plain yogurt, for the tzatziki'), CUC(150, '1 medium', 'cucumber, half grated for tzatziki, half sliced'), HERBS(5, '1 tbsp', 'dill or mint, chopped'),
  TOM(150, '2 medium', 'tomato, in wedges'), onion(40, '½ small', 'red onion, thinly sliced'), LET(60, '3 leaves', 'lettuce, shredded')],
 fluid=dict(family=0, nd=0, hd=0, note='No liquid'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Marinate chicken in lemon, garlic, oregano, oil, salt and pepper at least 30 minutes.', 'Tzatziki: squeeze the grated cucumber dry; stir into yogurt with dill.'],
 steps=[dict(t='Cook', d='Thread on skewers. Air fry at 180 °C for 10 to 12 minutes, turning once. Oven: 220 °C for 15 minutes.', cue='Golden edges; no pink inside.'),
  dict(t='Bowl', d='Rice, lettuce, tomato, onion and cucumber, chicken on top, a spoon of tzatziki.'),
  dict(t='Plate by kidney need', d='Each bowl gets 1 cup rice. Pre-dialysis bowls 25 g chicken (2 cubes) and 2 tablespoons tzatziki; dialysis bowls 65 g, 2 egg whites and 2 tablespoons tzatziki.', kidney='Yogurt has phosphorus; 2 tablespoons per bowl is the measured amount.')],
 swaps=[dict(**{'if': 'High potassium (above 5.5)', 'do': 'Use 1 tomato and more lettuce and cucumber.'})],
 swaps_for={'dairy': 'Make the sauce with light mayonnaise, cucumber and lemon.', 'halal': HALAL},
 leftovers='Chicken keeps 2 days; tzatziki 2 days.', chef_note='Squeeze the cucumber hard or the tzatziki goes watery.',
 links=[L_RX, L_P], texture=TEX_CHICK, texture_note=NOLIQ, method=['Air fry'],
 flavor=dict(name='Athens street food', layers=['Lemon-oregano.', 'Cool cucumber yogurt.', 'Sharp red onion.']), tuned=1))

# 13 Egg korma
save(dict(slug='egg-korma-yogurt', title='Egg korma in a mild yogurt-onion sauce', kicker='Indian · Gentle, creamy, no cream',
 cuisine='Indian', style='Comfort', tier='Tipid', meal=LD, time=dict(prep=15, cook=25), equipment='Pan with lid',
 image='kk-egg-korma', image_alt='Photograph of halved hard-boiled eggs in a pale golden yogurt-onion korma sauce with cilantro, in a shallow pan, beside rice',
 summary='A mild korma of hard-boiled eggs in a sauce of slowly softened onion, ginger, garlic, gentle spices and yogurt, instead of cream and cashew paste.',
 why=['Yogurt instead of cream and cashews: less fat and potassium.', 'Mild spices, a pinch of salt.', 'Eggs are high-quality protein with a measured phosphorus load.'],
 ingredients=[EGGS(100, 50, 100, 'eggs, hard-boiled and peeled'), onion(160, '2 medium', 'onion, finely sliced'), garlic(9, '3 cloves'), ginger(10, '1 thumb', 'ginger, grated'),
  YOG(120, '½ cup'), SPICE(3, '1 tsp', 'garam masala or curry powder'), I('turmeric', 1, '¼ tsp', 'ground turmeric', 'Ground turmeric', None, 'Pantry'), CUMIN(1, '½ tsp'),
  oil(13.6, '1 tbsp'), salt(1, '⅛ tsp'), water(120, '½ cup'), HERBS(5, '1 tbsp', 'cilantro, chopped'), SAY(200, '1 medium', 'sayote, in batons, simmered in the sauce')],
 fluid=dict(family=40, nd=40, hd=25, note='Sauce'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Boil the eggs 10 minutes, cool and peel; halve them.', 'Stir the yogurt smooth with 2 tablespoons of the water.'],
 steps=[dict(t='Onions', d='Cook the onions slowly in the oil 10 minutes until soft and golden; add garlic, ginger and the spices for 1 minute.', cue='Jammy, golden onions.'),
  dict(t='Sauce', d='Add sayote and the water; cover and simmer 8 minutes. Off the heat, stir in the yogurt, then warm gently without boiling.', cue='Creamy; no curdling.'),
  dict(t='Eggs', d='Nestle in the eggs, cut side up; warm 2 minutes and scatter cilantro.'),
  dict(t='Plate by kidney need', d='Each plate gets 1 cup rice and sayote. Pre-dialysis plates 1 egg; dialysis plates 2 eggs and 2 egg whites.')],
 swaps=[dict(**{'if': 'High phosphorus', 'do': 'Use 1 whole egg plus 2 boiled egg whites per dialysis plate.'})],
 swaps_for={'egg': 'Use firm tofu cubes, 60 g per plate.', 'dairy': 'Use ¼ cup coconut milk thinned with water instead of yogurt.', 'halal': 'Naturally halal.'},
 leftovers='Keeps 2 days; reheat gently.', chef_note='Take the pan off the heat before adding the yogurt, or it splits.',
 links=[L_RX, L_P], texture=TEX_EGG, texture_note=NOLIQ, method=['Simmer'],
 flavor=dict(name='Mild korma', layers=['Slow onions.', 'Warm spice.', 'Tangy yogurt.']), tuned=1))

# 14 Tom kha talay
save(dict(slug='tom-kha-talay-light', title='Tom kha talay, light', kicker='Thai · Coconut-lemongrass seafood soup',
 cuisine='Thai', style='Comfort', tier='Handa', meal=LD, time=dict(prep=15, cook=15), equipment='Pot',
 image='kk-tom-kha-talay', image_alt='Photograph of a bowl of pale coconut soup with shrimp, squid rings, sliced shiitake, lemongrass and cilantro, a wedge of calamansi on the side',
 summary='Thai coconut soup with shrimp and squid, fragrant with lemongrass, ginger and calamansi. The coconut milk is diluted and the bowl is small, so it fits a fluid plan.',
 why=['Coconut milk thinned with water; ½ cup for 4 bowls.', 'Ginger stands in for galangal; calamansi for lime.', 'Small 1-cup bowls, counted as fluid.'],
 ingredients=[SHRIMP(60, 20, 40, 'shrimp, peeled'), SQUID(40, 10, 30, 'squid, cleaned, in rings'), GATA(120, '½ cup'), water(600, '2½ cups'), LEMG(30, '3 stalks', 'tanglad (lemongrass), bruised and cut'),
  ginger(20, '1 thumb', 'ginger, sliced'), I('shiitake', 8, '3 small dried', 'dried shiitake, soaked and sliced', 'Dried shiitake', None, 'Bigas at pantry'), onion(40, '½ small', 'onion, sliced'),
  TOM(75, '1 medium', 'tomato, in wedges'), patis(12, '2 tsp'), CAL(30, '6 pieces'), SUG(4, '1 tsp'), CHILI(2, '1 piece', 'chili, crushed'), HERBS(5, '1 tbsp', 'cilantro')],
 fluid=dict(family=240, nd=240, hd=150, note='Soup'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Soak the shiitake in hot water 15 minutes; slice.'],
 steps=[dict(t='Infuse', d='Simmer water, lemongrass, ginger, onion and shiitake 8 minutes.', cue='Fragrant broth.'),
  dict(t='Coconut', d='Add coconut milk and tomato; bring back to a gentle simmer.'),
  dict(t='Seafood', d='Add shrimp and squid; simmer 2 minutes only. Off the heat add patis, calamansi and sugar.', cue='Shrimp pink; squid just opaque.'),
  dict(t='Plate by kidney need', d='Each bowl is 1 cup soup with ½ cup rice on the side. Pre-dialysis bowls 20 g shrimp and 10 g squid; dialysis bowls 40 g and 30 g, ⅔ cup broth, and 2 egg whites.', kidney='On dialysis, count the soup toward your fluid; eat the seafood and leave some broth if your limit is tight.')],
 swaps=[dict(**{'if': 'Gout', 'do': 'Use chicken breast slices instead of shrimp and squid.'})],
 swaps_for={'shellfish': 'Use chicken breast slices and white fish.', 'fish': 'Use ¼ teaspoon salt instead of patis.', 'halal': HAL_SEA},
 leftovers='Best fresh; seafood toughens when reheated.', chef_note='Seafood goes in last and cooks off the heat.',
 links=[L_RX, L_NA], texture=TEX_SOUP, texture_note='Broth is a thin liquid. If your liquids must be thickened, thicken it the way your speech-language pathologist advised.', method=['Simmer'],
 flavor=dict(name='Bangkok coconut', layers=['Lemongrass.', 'Soft coconut.', 'Sour calamansi.']), tuned=1))

# 15 Korean dak bulgogi
save(dict(slug='dak-bulgogi-light', title='Dak bulgogi, light (Korean soy-garlic chicken)', kicker='Korean · Sweet soy-garlic chicken in lettuce',
 cuisine='Korean', style='Creative', tier='Sakto', meal=LD, time=dict(prep=15, cook=12), equipment='Wide pan',
 image='kk-dak-bulgogi', image_alt='Photograph of thin glossy soy-garlic chicken slices with onion and green onion and sesame seeds, beside lettuce cups and a bowl of rice',
 summary='Thin chicken thigh slices in a bulgogi marinade of grated apple, garlic, ginger, a little reduced-sodium soy sauce and sesame, stir-fried and wrapped in lettuce.',
 why=['Grated apple tenderizes and sweetens, so the soy sauce is 1 tablespoon (reduced-sodium) for 4 plates.', 'Stir-fried in a pan, not charcoal-grilled.', 'Lettuce wraps add crunch with little potassium.'],
 ingredients=[CT(90, 25, 65, 'chicken thigh, skinless and boneless, thinly sliced'), toyo(15, '1 tbsp'), I('apple', 60, '½ small', 'apple, grated', 'Apple', None, 'Prutas'), garlic(12, '4 cloves', 'garlic, grated'),
  ginger(5, '½ thumb', 'ginger, grated'), SUG(4, '1 tsp'), I('sesame_seeds', 4, '1 tsp', 'sesame seeds, toasted', 'Sesame seeds', None, 'Pantry'), oil(9, '2 tsp'), pepper(),
  onion(80, '1 medium', 'onion, sliced'), GO(15, '3 stalks', 'green onion, in 4 cm pieces'), LET(120, '8 leaves', 'lettuce leaves, for wrapping'), CUC(100, '½ medium', 'cucumber, in sticks')],
 fluid=dict(family=0, nd=0, hd=0, note='No liquid'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Marinate the chicken in soy sauce, apple, garlic, ginger, sugar and pepper 30 minutes.'],
 steps=[dict(t='Stir-fry', d='Heat the oil until shimmering. Add onion 1 minute, then the chicken in one layer; cook 3 minutes, toss 2 minutes more. Add green onion.', cue='Glossy, caramelized edges; no pink inside.'),
  dict(t='Wrap', d='Scatter sesame. Serve with lettuce cups, cucumber and rice.'),
  dict(t='Plate by kidney need', d='Each plate gets 1 cup rice and 2 lettuce cups. Pre-dialysis plates 25 g chicken; dialysis plates 65 g and 2 egg whites.')],
 swaps=[dict(**{'if': 'You like it spicy', 'do': 'Add 1 sliced siling labuyo; skip gochujang (it is salty).'})],
 swaps_for={'soy': 'Use ½ teaspoon salt and 1 teaspoon more sugar.', 'sesame': 'Leave out the sesame.', 'halal': HALAL},
 leftovers='Keeps 2 days; reheat in a hot pan.', chef_note='A hot pan and one layer of meat: crowded chicken stews.',
 links=[L_RX, L_NA], texture=TEX_CHICK, texture_note=NOLIQ, method=['Stir-fry'],
 flavor=dict(name='Seoul soy-garlic', layers=['Apple-garlic marinade.', 'Caramelized edges.', 'Cool lettuce.']), tuned=1))

# 16 Chicken tinga
save(dict(slug='chicken-tinga-rice-tortilla', title='Chicken tinga on rice-flour tortillas', kicker='Mexican · Smoky tomato shredded chicken',
 cuisine='Mexican', style='Classic', tier='Sakto', meal=LD, time=dict(prep=30, cook=30), equipment='Pot, nonstick pan',
 image='kk-chicken-tinga', image_alt='Photograph of small soft white tortillas topped with shredded chicken in a red smoky tomato sauce, sliced red onion, cilantro and cabbage',
 summary='Tinga: chicken poached and shredded, then simmered in no-salt-added tomatoes with onion, garlic, smoked paprika and cumin, served on homemade rice-flour tortillas.',
 why=['No-salt-added canned tomatoes and smoked paprika instead of canned chipotle in adobo sauce.', 'Homemade tortillas with a pinch of salt.', 'Poached chicken, then simmered: tender and lean.'],
 ingredients=[CB(90, 25, 65, 'chicken breast'), I('tomatoes_nsa', 200, '¾ can', 'canned tomatoes, no salt added', 'Tomatoes, canned, no salt added', None, 'Bigas at pantry'), onion(120, '1 large', 'onion, half sliced, half for topping'),
  garlic(9, '3 cloves'), PAP(3, '1½ tsp', 'smoked paprika'), CUMIN(1, '½ tsp'), I('spices_dried', 1, '½ tsp', 'dried oregano', 'Spices', None, 'Pantry'), BAY(0.2, '1 leaf'), salt(1, '⅛ tsp'), oil(9, '2 tsp'),
  *TORT(), CAB(100, '1 cup', 'cabbage, finely shredded'), HERBS(5, '1 tbsp', 'cilantro'), CAL(20, '4 pieces')],
 fluid=dict(family=0, nd=0, hd=0, note='No liquid'), side=None, plate_extra={'hd': EGG_HD},
 mise=[TORT_MISE, 'Poach the chicken with the bay leaf in water to cover, 15 minutes; shred. Keep ½ cup of the broth.'],
 steps=[dict(t='Sauce', d='Soften the sliced onion and garlic in the oil 5 minutes; add paprika, cumin and oregano 30 seconds, then the tomatoes. Simmer 8 minutes and mash smooth.', cue='Thick, brick-red sauce.'),
  dict(t='Tinga', d='Add the chicken, salt and a splash of the reserved broth; simmer 5 minutes.', cue='Moist, not soupy.'),
  dict(t='Plate by kidney need', d='Top warm tortillas with tinga, cabbage, raw onion, cilantro and calamansi. Each plate gets 2 tortillas. Pre-dialysis plates 25 g chicken; dialysis plates 65 g and 2 egg whites.')],
 swaps=[dict(**{'if': 'High potassium (above 5.5)', 'do': 'Use ½ can tomatoes plus 2 tablespoons tomato paste and water.'})],
 swaps_for={'egg': 'Bind the tortillas with 1 tablespoon more starch.', 'gluten': 'Naturally gluten-free.', 'halal': HALAL},
 leftovers='Tinga keeps 3 days and freezes 1 month.', chef_note='Mash the sauce so it clings to the shreds.',
 links=[L_RX, L_POT], texture=TEX_TACO, texture_note=NOLIQ, method=['Simmer'],
 flavor=dict(name='Puebla tinga', layers=['Smoky paprika.', 'Slow tomato.', 'Fresh onion and cilantro.']), tuned=1))

print('n14 saved 16')
