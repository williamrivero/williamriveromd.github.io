"""New dishes batch 15 (Dec 22 2026, Manila). William: a Florence-style potato and chickpea soup he cooked and liked
("Leech the potatoes"), and stuffed kalabasa blossoms ("What if you stuff something in the blossom?").
Source dish for the soup: shared online by Giovanni Siracusa; the method and amounts here are our own.
Imports common.py only, so running it touches just these two recipes."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
L_RX = ['/guides/calc-ckd-nutrition-rx', 'CKD Nutrition Calculator and Meal Planner']
L_BASICS = ['/kidney-kitchen/learn-basics', 'Kidney kitchen basics: how to leach root crops']
L_K = ['/guides/potassium-hyperkalemia-ckd', 'Potassium and high potassium']
L_PLANT = ['/guides/plant-forward-renal-diet', 'Plant-forward eating for kidneys']
BETHKE = ['Bethke, P. C., &amp; Jansky, S. H. (2008). The effects of boiling and leaching on the content of potassium and other minerals in potatoes. <i>Journal of Food Science, 73</i>(5), H80–H85.', 'https://doi.org/10.1111/j.1750-3841.2008.00782.x']
MP = ['Martínez-Pineda, M., Yagüe-Ruiz, C., &amp; Vercet-Tormo, A. (2020). Is it possible to include potato in the diet of chronic kidney disease patients? New culinary alternatives for limiting potassium content. <i>Journal of Renal Nutrition, 30</i>(3), 251–260.', 'https://doi.org/10.1053/j.jrn.2019.07.001']
whites = lambda n: [dict(food='egg_white', g=33 * n, label=f'{n} extra egg whites (save the yolks for family plates)', buy_label='Eggs', price='egg_white_medium_pc', per_piece=33, section='Karne at isda')]

# 1 Potato and chickpea soup
save(dict(slug='potato-chickpea-soup-rosemary', title='Tuscan potato and chickpea soup with rosemary croutons', kicker='Italian · Creamy without cream',
 cuisine='Italian', style='Comfort', tier='Tipid', meal='Lunch or dinner', time=dict(prep=20, cook=50), equipment='Two pots, baking tray',
 image='kk-potato-chickpea-soup', image_alt='Photograph of a bowl of creamy potato and chickpea soup topped with small golden croutons, a thread of olive oil and a sprig of rosemary',
 summary='A family-run trattoria soup from Florence, made kidney-friendly: the potatoes are cut small and leached, the chickpeas are rinsed, and rosemary, garlic and lemon do the work of salt and broth. Inspired by the version cook Giovanni Siracusa shared online.',
 why=['The potatoes are leached: cut into small cubes and boiled in plenty of water that you throw away. Boiling cubes removed about half of the potassium in a laboratory study, and the label counts them that way.',
      'Canned chickpeas are drained and rinsed. They bring plant protein and fiber, and part of their phosphorus is phytate, which the gut absorbs less well.',
      'Fresh water, onion, garlic, bay and rosemary replace store-bought vegetable broth, which has about 300 mg of sodium per 100 g (USDA).',
      'It is creamy because some of the potato breaks down, so there is no cream or cheese to add phosphorus.'],
 ingredients=[I('potato_leached', 480, '3 medium', 'potatoes, peeled, in 1 cm cubes, leached (step 1)', 'Potatoes', 'potato'),
  P('chickpeas', 100, 60, 60, 'canned chickpeas (garbanzos), drained and rinsed', 'Garbanzos, canned', None, 'Gulay'),
  onion(80, '1 medium', 'onion, finely chopped'), garlic(12, '4 cloves', 'garlic, chopped'),
  I('lemon', 30, '2 tbsp', 'lemon juice', 'Lemon', None),
  I('herbs_fresh', 6, '2 sprigs', 'fresh rosemary, 1 sprig whole and 1 chopped', 'Fresh herbs', None),
  I('bay_leaf', 0.4, '2 leaves', 'bay leaves (laurel)', 'Laurel', None, 'Pantry'), salt(0.8, '⅛ tsp'), pepper(1, '½ tsp'),
  oil(41, '3 tbsp', 'olive oil: 1½ tbsp for the pot, 1 tbsp for the croutons, ½ tbsp to finish'),
  I('bread_white', 112, '4 slices', 'white bread, in small cubes', 'White bread', None, 'Bigas at pantry'),
  water(720, '3 cups', 'fresh water, for the soup')],
 fluid=dict(family=180, nd=180, hd=100, note='Soup'), side=None, plate_extra={'hd': whites(3)},
 mise=['Peel the potatoes, cut them into 1 cm cubes and rinse them. Small pieces lose more potassium.', 'Drain the chickpeas and rinse them under running water for 30 seconds.'],
 steps=[dict(t='Leach the potatoes', d='Put the cubes in a big pot with at least 2.5 liters of water. Boil 10 minutes, then drain and throw the water away. Cover the cubes with fresh hot water, leave them 10 minutes, and drain again.', cue='Just tender, still holding their shape.', kidney='The potassium is now in the water you threw away. Never use it as the soup base.'),
  dict(t='Bake the croutons', d='Toss the bread with 1 tablespoon oil and the chopped rosemary. Bake at 180 °C for 8 to 10 minutes.', cue='Pale gold and crisp.'),
  dict(t='Soften', d='Warm 1½ tablespoons oil over medium-low heat. Cook the onion and garlic 6 minutes without browning.', cue='Soft and sweet.'),
  dict(t='Build the soup', d='Add the chickpeas, lemon juice, whole rosemary sprig, bay, salt and pepper; stir 1 minute. Pour in the 3 cups of fresh water and simmer, covered, 15 minutes.'),
  dict(t='Make it creamy', d='Add the leached potatoes and simmer 10 minutes. Press about a third of them against the side of the pot and stir. Take out the rosemary and bay.', cue='Thick enough to coat the spoon.'),
  dict(t='Plate by kidney need', d='Each plate gets a quarter of the potatoes, a handful of croutons and a thread of olive oil. Pre-dialysis plates get about ⅓ cup chickpeas; family plates a little more. For each dialysis plate, stir 3 egg whites into its simmering portion for 2 minutes until set, and serve it thick, with less liquid.', kidney='One bowl is the portion. Leaching lowers the potassium in potato; it does not remove it.')],
 swaps=[dict(**{'if': 'High potassium (above 5.5)', 'do': 'Use half the potato and add peeled sayote cubes in its place.'}),
        dict(**{'if': 'You cook with wine', 'do': 'The original uses dry white wine. If alcohol is allowed for you, use ⅓ cup instead of the lemon juice and let it bubble until almost dry. Some alcohol stays, so skip it if you avoid alcohol or your medicines do not mix with it.'}),
        dict(**{'if': 'Diabetes', 'do': 'Potato, chickpeas and bread all count as carbohydrate. Have the soup as the whole meal, without rice, and use half the croutons.'}),
        dict(**{'if': 'You want to use store-bought broth', 'do': 'Choose no-salt-added and read the ingredients: some low-sodium broths use potassium chloride, which adds potassium.'})],
 swaps_for={'wheat': 'Leave out the croutons and serve with ½ cup cooked rice.', 'egg': 'On dialysis, add 60 g cooked chicken breast in place of the egg whites.', 'vegan': 'Leave out the egg whites; on dialysis, ask your dietitian where the rest of your protein will come from.', 'halal': 'Naturally halal when made with lemon juice, not wine.'},
 leftovers='Keeps 3 days in the fridge. It thickens as it stands; loosen it with a little water. Keep the croutons apart in a dry jar.', chef_note='Leach the potatoes first and start the soup with fresh water. The creaminess comes from crushing some of the potato, not from the boiling water.',
 links=[L_BASICS, L_RX, L_K, L_PLANT], texture=dict(soft='Skip the croutons; crush the chickpeas lightly with a fork.', minced='Mash the potato and chickpeas to 4 mm; skip the croutons.', pureed='Blend until completely smooth and pass through a sieve to catch the chickpea skins.'),
 texture_note='The soup has a thin liquid part. If your liquids must be thickened, thicken it the way your speech-language pathologist advised.', method=['Simmer', 'Bake'],
 flavor=dict(name='Rosemary and slow onion', layers=['Sweet, slow-cooked onion and garlic.', 'Rosemary in the pot and on the croutons.', 'Lemon and a thread of olive oil at the end.']),
 refs=[BETHKE, MP], tuned=1))

# 2 Stuffed blossoms
save(dict(slug='stuffed-kalabasa-blossoms', title='Baked kalabasa blossoms stuffed with chicken and tofu', kicker='Filipino · Bulaklak ng kalabasa, not deep-fried',
 cuisine='Filipino', style='Creative', tier='Sakto', meal='Lunch or dinner', time=dict(prep=30, cook=15), equipment='Oven or air fryer, tray',
 image='kk-stuffed-kalabasa-blossoms', image_alt='Photograph of four baked squash blossoms with golden edges, filled with minced chicken and tofu, beside white rice and a small dish of calamansi-vinegar dip',
 summary='Bulaklak ng kalabasa filled with ground chicken, tofu, singkamas and ginger, twisted closed and baked until the petals crisp at the edges. No batter, no deep-frying and no salty cheese.',
 why=['The blossoms are light: 15 kcal and 173 mg of potassium per 100 g raw, about half the potassium of kalabasa flesh (340 mg) (USDA). Four large blossoms weigh only about 20 g.',
      'Chicken and tofu instead of cheese: cheese fillings add sodium and phosphorus.',
      'The filling is portioned by the blossom, so each plate gets the right protein: 3 before dialysis, 4 for the family, 6 on dialysis.',
      'Brushed with oil and baked or air-fried, not battered and deep-fried.'],
 ingredients=[P('kalabasa_flower', 20, 15, 30, 'large kalabasa blossoms, cleaned (about 5 g each)', 'Squash blossoms (bulaklak ng kalabasa)', None, 'Gulay', price_note='online produce shop price; market bundles (tali) are priced by the bundle'),
  P('chicken_breast', 32, 24, 48, 'ground chicken breast', 'Ground chicken', None),
  P('tofu', 20, 15, 30, 'firm tofu (tokwa), pressed and mashed', 'Firm tofu (tokwa)', None),
  I('singkamas', 80, '½ medium', 'singkamas (jicama), finely diced and squeezed', 'Singkamas', 'singkamas'),
  I('carrot', 40, '½ small', 'carrot, finely grated', 'Carrot', 'carrot'),
  I('green_onion', 20, '2 stalks', 'green onion, sliced', 'Green onion', None), garlic(9), ginger(10, '1 thumb', 'ginger, grated'),
  I('cornstarch', 16, '2 tbsp', 'cornstarch, to bind', 'Cornstarch', None, 'Pantry'), toyo(10, '2 tsp'), pepper(),
  oil(27, '2 tbsp', 'cooking oil, for brushing'),
  I('calamansi', 40, '8 pieces', 'calamansi juice, for the dip', 'Calamansi', 'calamansi'), I('vinegar', 30, '2 tbsp', 'cane vinegar, for the dip', 'Vinegar', None, 'Pantry'),
  I('sugar', 8, '2 tsp', 'sugar, for the dip', 'Sugar', 'sugar_refined', 'Pantry')],
 fluid=dict(family=0, nd=0, hd=0, note='Dip'), side=RICE, plate_extra={'hd': whites(2)},
 mise=['Use blossoms sold as food, never from a florist or a sprayed garden. Open each one, check for insects, pinch out the center (pistil or stamens), rinse quickly and pat dry.', 'Heat the oven to 200 °C, or the air fryer to 180 °C.'],
 steps=[dict(t='Mix the filling', d='Mix the chicken, tofu, singkamas, carrot, green onion, garlic, ginger, cornstarch, soy sauce and pepper until sticky.', chef='Squeeze the tofu and singkamas well; a wet filling splits the petals.'),
  dict(t='Stuff', d='Spoon about 1½ tablespoons of filling into each blossom. Fold the petals over and twist the tips closed.', cue='Full, but the petals still meet.'),
  dict(t='Bake or air fry', d='Brush all over with the oil and set apart on a lined tray. Bake at 200 °C for 15 minutes, turning once, or air fry at 180 °C for 10 to 12 minutes.', cue='Petal edges golden; 74 °C in the center of the filling.'),
  dict(t='Stir the dip', d='Mix calamansi juice, vinegar and sugar. Add sliced chili if you like.'),
  dict(t='Plate by kidney need', d='Each plate gets 1 cup rice and a small dish of dip. Pre-dialysis plates get 3 blossoms, family plates 4, and dialysis plates 6 with 2 scrambled egg whites.', kidney='The dip has no patis or soy sauce, so you can use all of it.')],
 swaps=[dict(**{'if': 'You want it saucy', 'do': 'Simmer the stuffed blossoms gently in ½ cup coconut milk and ½ cup water for 12 minutes instead of baking (ginataan).'}),
        dict(**{'if': 'You want fish instead', 'do': 'Use minced tilapia fillet in place of the chicken, the same weight.'}),
        dict(**{'if': 'A blossom tastes bitter', 'do': 'Spit it out and throw the batch away. Bitter squash can hold cucurbitacins, natural toxins that cooking does not remove.'})],
 swaps_for={'poultry': 'Vegetarian: use tofu for all of the filling and add 1 egg white to bind.', 'soy': 'Leave out the tofu and soy sauce; use a little more chicken and a pinch of salt.', 'wheat': 'Use a pinch of salt instead of the soy sauce, which contains wheat.', 'egg': 'On dialysis, have 2 more blossoms instead of the egg whites.', 'halal': 'Use halal-certified chicken and soy sauce.'},
 leftovers='Best fresh, while the petals are crisp. Keeps 1 day in the fridge; reheat in the oven until steaming.', chef_note='Dry petals and a dry filling. That is what keeps a baked blossom crisp without batter.',
 links=[L_RX, L_K, ['/guides/phosphorus-ckd', 'Phosphorus and your kidneys']], texture=dict(soft='Steam the blossoms instead of baking and cut them into 1.5 cm pieces with a little dip.', minced='Serve the filling only, steamed and minced to 4 mm, moistened with broth.', pureed='Blend the steamed filling with a little warm broth until smooth; leave out the petals.'),
 texture_note='No thin liquid in this dish.', method=['Bake', 'Air fry'],
 flavor=dict(name='Ginger, green onion and crisp petals', layers=['Ginger and garlic in the filling.', 'Crunchy singkamas.', 'Sour-sweet calamansi and vinegar dip.']), tuned=1))
