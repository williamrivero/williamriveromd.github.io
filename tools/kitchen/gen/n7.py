"""New dishes batch 7 (Dec 20 2026): William (voice) "ginisang monggo, bean dishes, ginisang or sarciadong ampalaya".
No pork or beef: shrimp, egg, tofu or chicken instead. Beans soaked and boiled in fresh water, first water discarded."""
import sys; sys.path.insert(0, '/home/user/kkgen')
from common import *
from n1 import L_RX, HALAL, TEX_CHICK, NOLIQ
from n2 import SUG, GO, CAB, CAR
from n3 import L_POT
from n4 import CAL, EGGI
FIL = 'Filipino'
L_P = ['/guides/phosphorus-ckd', 'Phosphorus and your kidneys']
L_PLANT = ['/guides/plant-forward-renal-diet', 'Plant-forward eating for kidneys']
L_GOUT = ['/guides/gout-uric-acid', 'Gout and uric acid']
SOAK = 'Soak the beans 8 hours or overnight, drain, then boil in fresh water and drain again before cooking. Soaking and boiling in plenty of water lowers the potassium a little; the label counts the beans as if none was lost, so the numbers are on the safe side.'
TEX_BEAN = dict(soft='Cook the beans until they mash easily with a fork.', minced='Mash the beans and vegetables to 4 mm lumps with a little broth.', pureed='Blend until smooth with a little broth.')

save(dict(slug='ginisang-monggo-hipon-malunggay', title='Ginisang monggo with shrimp and malunggay', kicker='Filipino · Friday monggo, kidney-sized',
 cuisine=FIL, style='Comfort', tier='Tipid', meal='Lunch or dinner', time=dict(prep=15, cook=50), equipment='Pot, colander',
 image='kk-ginisang-monggo', image_alt='Photograph of a bowl of thick, creamy mung bean stew with a few pink shrimp, sliced tomato and bright malunggay leaves, beside a cup of rice',
 summary='The Friday classic: mung beans simmered soft with garlic, onion and tomato, finished with malunggay. A few shrimp replace the usual pork and chicharon, and the beans are soaked and boiled first.',
 why=['No pork, no chicharon and no pork cubes: the savory taste comes from shrimp, garlic and a teaspoon of patis.',
      'Monggo is high in potassium and phosphorus, so a pre-dialysis plate has 25 g dry beans (about ⅓ cup cooked).',
      'Plant phosphorus is partly bound as phytate, so the body absorbs less of it than from meat or dairy.',
      'Shrimp is shellfish, and mung beans and shrimp both carry purines: keep the portion if you have gout.'],
 ingredients=[P('monggo_dry', 40, 25, 25, 'monggo (mung beans), dry', 'Monggo', 'monggo', section='Bigas at pantry'),
  P('shrimp', 25, 10, 30, 'small shrimp, peeled', 'Shrimp', None), garlic(12, '4 cloves'), onion(80, '1 medium'),
  I('tomato', 150, '2 medium', 'tomato, sliced', 'Tomato', 'tomato'), I('malunggay', 30, '1 cup leaves', 'malunggay leaves', 'Malunggay'),
  patis(6, '1 tsp'), pepper(), oil(13.6, '1 tbsp'), water(900, '3½ cups', 'fresh water, for simmering')],
 fluid=dict(family=150, nd=150, hd=80, note='Broth'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=[SOAK, 'Pick over the beans for stones.'],
 steps=[dict(t='Boil and drain', d='Boil the soaked beans in plenty of fresh water for 10 minutes, then drain and discard the water.'),
  dict(t='Simmer soft', d='Add 3½ cups fresh water and simmer, covered, 30 to 35 minutes, stirring now and then.', cue='Beans split and creamy.'),
  dict(t='Sauté', d='In a pan, warm the oil over medium heat. Cook garlic until golden, then onion and tomato 3 minutes until soft.'),
  dict(t='Shrimp and greens', d='Stir the sauté into the beans. Add shrimp and patis and simmer 3 minutes; add malunggay and pepper for the last minute.', cue='Shrimp pink and curled.'),
  dict(t='Plate by kidney need', d='Each plate gets 1 cup rice. Pre-dialysis and dialysis plates get ¾ cup monggo; dialysis plates take half a cup of broth at most and 2 scrambled egg whites.')],
 swaps=[dict(**{'if': 'High potassium', 'do': 'Use ½ cup monggo with more rice, and cabbage instead of malunggay.'}),
        dict(**{'if': 'Gout or high uric acid', 'do': 'Leave out the shrimp; use flaked tilapia.'})],
 swaps_for={'shellfish': 'Use flaked tilapia or small cubes of chicken breast.', 'fish': 'Leave out the patis; add a pinch of salt.', 'vegetarian': 'Use cubed firm tofu (contains soy) and a pinch of salt instead of shrimp and patis.', 'halal': HALAL},
 leftovers='Thickens overnight; loosen with water when reheating. Keeps 3 days in the fridge.',
 chef_note='Brown the garlic well. It carries the whole pot.',
 links=[L_RX, L_P, L_POT, L_PLANT], texture=TEX_BEAN, texture_note=LIQ, method=['Simmer'],
 flavor=dict(name='Golden garlic and malunggay', layers=['Creamy beans.', 'Sweet shrimp.', 'Fresh malunggay at the end.']), tuned=1))

save(dict(slug='sarciadong-ampalaya-itlog', title='Sarciadong ampalaya with egg and tomato', kicker='Filipino · Bitter melon in a soft tomato-egg sauce',
 cuisine=FIL, style='Classic', tier='Tipid', meal='Lunch or dinner', time=dict(prep=20, cook=12), equipment='Wide pan',
 image='kk-sarciadong-ampalaya', image_alt='Photograph of thin green ampalaya slices folded into soft scrambled egg and tomato on a plate, beside a cup of rice',
 summary='Ampalaya sliced thin, salted and squeezed to tame the bitterness, then cooked in a sarciado of tomato and onion with soft egg. No pork, and the salt is rinsed away.',
 why=['Ampalaya is one of the lower-potassium vegetables in our tables, and salting then rinsing pulls out some of its water and bitterness.',
      'The salt used for squeezing is rinsed off; only ⅙ teaspoon goes into the dish.',
      'Egg is the protein, so dialysis plates add egg whites for more protein without the yolk\u2019s phosphorus.'],
 ingredients=[I('ampalaya', 400, '2 medium', 'ampalaya, seeded and sliced thin', 'Ampalaya', 'ampalaya'), EGGI(150, '3', 'eggs, beaten'), I('tomato', 200, '2 large', 'tomato, chopped', 'Tomato', 'tomato'), onion(80, '1 medium'), garlic(9, '3 cloves'),
  salt(1, '⅙ tsp'), pepper(), oil(13.6, '1 tbsp'), water(60, '¼ cup')],
 fluid=dict(family=0, nd=0, hd=0, note='No liquid'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Toss the ampalaya with 1 teaspoon salt, rest 10 minutes, squeeze hard, then rinse twice in cold water and squeeze again. The squeezing salt is rinsed away, so it is not counted on the label.'],
 steps=[dict(t='Sarciado base', d='Warm the oil over medium heat. Cook garlic 1 minute, onion 2 minutes, then tomato with ¼ cup water 4 minutes until saucy.', cue='Tomato broken down.'),
  dict(t='Ampalaya', d='Add the ampalaya and cook 3 minutes.', cue='Bright green and just tender.'),
  dict(t='Egg', d='Pour the eggs over, wait 20 seconds, then fold gently until just set. Season with salt and pepper.', chef='Pull it off the heat while the egg still looks a little wet.'),
  dict(t='Plate by kidney need', d='Each plate gets 1 cup rice and a quarter of the pan. Dialysis plates add 2 scrambled egg whites.')],
 swaps=[dict(**{'if': 'High phosphorus', 'do': 'Use 2 whole eggs plus 2 egg whites.'}), dict(**{'if': 'Too bitter for you', 'do': 'Salt and squeeze twice, and blanch 1 minute before cooking.'})],
 swaps_for={'egg': 'Use crumbled firm tofu (contains soy), cooked 3 minutes.', 'halal': 'Naturally halal.'},
 leftovers='Best fresh; refrigerate within 2 hours and eat within 1 day.',
 chef_note='Slice the ampalaya thin and evenly so it cooks in 3 minutes and keeps its color.',
 links=[L_RX, L_POT, L_P], texture=dict(soft='Cook the ampalaya 3 minutes longer until very soft.', minced='Chop to 4 mm after cooking.', pureed='Not suitable.'), texture_note=NOLIQ, method=['Stir-fry'],
 flavor=dict(name='Tomato sarciado', layers=['Rinsed, tamed bitterness.', 'Sweet tomato and onion.', 'Soft egg folds.']), tuned=1))

save(dict(slug='chicken-pochero-garbanzos', title='Chicken pochero with garbanzos, cabbage and baguio beans', kicker='Filipino · Tomato stew, no pork, no chorizo',
 cuisine=FIL, style='Comfort', tier='Sakto', meal='Lunch or dinner', time=dict(prep=15, cook=40), equipment='Heavy pot',
 image='kk-chicken-pochero', image_alt='Photograph of chicken pieces in a light tomato sauce with chickpeas, cabbage wedges and green beans in a deep bowl, beside rice',
 summary='Pochero without the pork, chorizo or potatoes: chicken braised in a light tomato sauce with garbanzos, cabbage and baguio beans. A few chickpeas go a long way for body and flavor.',
 why=['No pork, no chorizo de bilbao and no potatoes or saba: those add sodium, phosphate additives or a lot of potassium.',
      'Canned garbanzos are drained and rinsed, which removes much of the canning salt.',
      'Cabbage and baguio beans are lower-potassium vegetables.'],
 ingredients=[P('chicken', 110, 25, 80, 'chicken thighs and drumsticks, skin removed', 'Chicken, cut up (bone in)', 'chicken_whole', **BONE),
  I('chickpeas', 120, '½ can, drained', 'canned garbanzos, drained and rinsed', 'Garbanzos, canned'), I('tomato', 250, '3 medium', 'tomato, chopped', 'Tomato', 'tomato'),
  onion(80, '1 medium'), garlic(12, '4 cloves'), CAB(300, '¼ head', 'cabbage, in wedges'), I('baguio_beans', 150, '1 cup', 'baguio beans, cut', 'Baguio beans', 'baguio_beans'),
  patis(6, '1 tsp'), SUG(4, '1 tsp'), pepper(), oil(13.6, '1 tbsp'), water(480, '2 cups')],
 fluid=dict(family=60, nd=60, hd=30, note='Sauce'), side=RICE,
 mise=['Drain and rinse the garbanzos under running water for 30 seconds.'],
 steps=[dict(t='Sauté', d='Warm the oil over medium heat. Cook garlic and onion 2 minutes, then tomato 5 minutes until saucy.'),
  dict(t='Braise', d='Add chicken, water, patis and sugar. Simmer covered 25 minutes.', cue='Chicken tender at the bone.'),
  dict(t='Garbanzos and vegetables', d='Add garbanzos and baguio beans 5 minutes, then cabbage 4 minutes.', cue='Cabbage tender, beans bright.'),
  dict(t='Plate by kidney need', d='Each plate gets 1 cup rice, vegetables and 2 tablespoons garbanzos. Pre-dialysis plates get half a drumstick (about 25 g meat); dialysis plates 1 thigh and 1 drumstick.')],
 swaps=[dict(**{'if': 'High potassium', 'do': 'Use half the tomato and add more cabbage.'})],
 swaps_for={'poultry': 'Vegetarian: use firm tofu (contains soy) and double the garbanzos; simmer 10 minutes.', 'fish': 'Leave out the patis; add a pinch of salt.', 'halal': HALAL},
 leftovers='Keeps 3 days in the fridge; reheat until boiling.',
 chef_note='Let the tomato cook down before the water goes in. That is where the pochero flavor comes from.',
 links=[L_RX, L_POT, L_PLANT], texture=TEX_CHICK, texture_note=NOLIQ, method=['Braise'],
 flavor=dict(name='Slow tomato and garlic', layers=['Cooked-down tomato.', 'Nutty garbanzos.', 'Sweet cabbage.']), tuned=1))

save(dict(slug='red-lentil-dal-kalabasa', title='Lentil dal with kalabasa and ginger', kicker='International · Indian-style, gentle spice',
 cuisine='International', style='Creative', tier='Tipid', meal='Lunch or dinner', time=dict(prep=10, cook=30), equipment='Pot',
 image='kk-lentil-dal', image_alt='Photograph of a bowl of golden lentil dal with soft orange squash cubes, a swirl of cumin-garlic oil and cilantro, beside rice',
 summary='Canned lentils, drained and rinsed, simmer into a soft golden dal in 20 minutes with kalabasa, sayote, ginger and turmeric, finished with garlic and cumin warmed in oil. A meatless main with a measured lentil portion.',
 why=['Lentils give plant protein; their phosphorus is partly bound as phytate, so less is absorbed than from meat.',
      'The portion is set for kidneys: about ⅓ cup cooked lentils on a pre-dialysis plate.',
      'Seasoned with spices and lemon, with only a pinch of salt.'],
 ingredients=[P('lentils_ck', 100, 60, 90, 'canned lentils, drained and rinsed (about 1½ cans for the pot)', 'Lentils, canned', section='Bigas at pantry'),
  I('kalabasa', 150, '1¼ cups cubed', 'kalabasa (squash), in 2 cm cubes', 'Kalabasa', 'kalabasa'), I('sayote', 100, '1 small', 'sayote, in 2 cm cubes (lowers the potassium)', 'Sayote', 'sayote'), ginger(15, '1 thumb', 'ginger, grated'), garlic(9, '3 cloves'),
  onion(80, '1 medium', 'onion, chopped'), I('spices_dried', 4, '1 tsp each', 'ground turmeric and cumin', 'Ground spices', None, 'Pantry'), salt(1.5, '¼ tsp'),
  I('lemon', 20, '½ lemon', 'lemon juice', 'Lemon'), I('herbs_fresh', 5, 'a few sprigs', 'cilantro', 'Cilantro'), oil(13.6, '1 tbsp'), water(720, '3 cups')],
 fluid=dict(family=60, nd=60, hd=30, note='Dal'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Drain the canned lentils and rinse under running water for 30 seconds; this removes much of the canning salt.'],
 steps=[dict(t='Simmer', d='Put lentils, kalabasa, sayote, ginger, turmeric and water in the pot. Simmer 20 minutes, stirring now and then.', cue='Lentils broken down, squash tender.'),
  dict(t='Tempering', d='Warm the oil over medium-low heat. Cook onion 4 minutes, then garlic and cumin 1 minute.', cue='Fragrant, garlic pale gold.'),
  dict(t='Finish', d='Stir the onion oil into the dal with salt and lemon juice; top with cilantro.'),
  dict(t='Plate by kidney need', d='Each plate gets 1 cup rice. Pre-dialysis plates get ½ cup dal; dialysis plates ¾ cup and 2 scrambled egg whites.')],
 swaps=[dict(**{'if': 'High potassium', 'do': 'Use sayote instead of kalabasa.'}), dict(**{'if': 'Diabetes', 'do': 'Use ½ cup rice and add steamed cabbage.'})],
 swaps_for={'halal': 'Naturally halal.'},
 leftovers='Keeps 3 days in the fridge; thin with water when reheating.',
 chef_note='Add the spiced oil at the end, not the start. That last sizzle is the flavor.',
 links=[L_RX, L_P, L_PLANT], texture=TEX_BEAN, texture_note=NOLIQ, method=['Simmer'],
 flavor=dict(name='Cumin-garlic tadka', layers=['Ginger and turmeric.', 'Sweet kalabasa.', 'Sizzled cumin oil and lemon.']), tuned=1))
