"""New dishes batch 6 (Dec 20 2026): seafood in kidney-sized portions (squid, crab, pompano, salmon, tuna).
William (voice): "squid, crab, salmon, tuna, pampano... in the right amounts, these foods can be included."
Gentle methods only; no raw fish; fish cooked to opaque. Mercury note from FDA/EPA Advice about Eating Fish (revised Oct 2021)."""
import sys; sys.path.insert(0, '/home/user/kkgen')
from common import *
from n1 import L_RX, TEX_FISH, NOLIQ
from n2 import SUG, CORN, GO
from n3 import L_POT
from n4 import CAL, LMG
FIL = 'Filipino'
L_GOUT = ['/guides/gout-uric-acid', 'Gout and uric acid']
L_P = ['/guides/phosphorus-ckd', 'Phosphorus and your kidneys']
HAL_SEA = 'Seafood needs no halal slaughter; check that the soy sauce and other bottled items are halal-certified.'
TEX_SQUID = dict(soft='Squid stays chewy: not suitable as written. Use the sauce and vegetables over soft rice.', minced='Not suitable: squid does not mince to 4 mm safely.', pureed='Not suitable.')
TEX_CRAB = dict(soft='Use picked crab meat only; check for shell bits by hand.', minced='Mince the picked crab meat 4 mm and moisten with broth.', pureed='Blend the picked meat with a little broth until smooth.')
MERC = ('Mercury: FDA and EPA list yellowfin tuna as a "Good Choice" fish. If you are pregnant, breastfeeding or feeding a child, keep it to 1 serving a week '
        '(Advice about Eating Fish, revised October 2021).')
VIN = lambda g, h, l='cane vinegar': I('vinegar', g, h, l, 'Vinegar', None, 'Pantry')

save(dict(slug='ginisang-pusit-pechay', title='Squid sautéed with ginger, tomato and pechay', kicker='Filipino · Quick stir-fry, no squid ink',
 cuisine=FIL, style='Classic', tier='Sakto', meal='Lunch or dinner', time=dict(prep=15, cook=10), equipment='Wok or wide pan',
 image='kk-pusit-pechay', image_alt='Photograph of tender white squid rings stir-fried with ginger, tomato wedges and bright green pechay in a light glossy sauce, beside a cup of rice',
 summary='Squid rings, cooked fast with ginger and tomato, then tossed with pechay. A small portion of squid gives real seafood flavor; the ink and the salty adobo sauce are left out.',
 why=['Squid is a lean protein. A pre-dialysis plate has about 30 g, which keeps phosphorus and purines small.',
      'No squid ink and no bagoong: the sauce is ginger, tomato, calamansi and 1 teaspoon reduced-sodium soy sauce per plate at most.',
      'Cooked fast over high heat, about 2 minutes, so it stays tender.',
      'Squid counts as shellfish (a mollusk) for allergies, and it is one of the seafoods people with gout are asked to limit.'],
 ingredients=[P('squid', 100, 30, 70, 'squid, cleaned and cut into rings', 'Squid', 'squid'), ginger(20, '1 thumb', 'ginger, in thin matchsticks'), garlic(9, '3 cloves'), onion(60, '½ medium'),
  I('tomato', 120, '1 large', 'tomato, in wedges', 'Tomato', 'tomato'), I('pechay', 250, '1 bunch', 'pechay, stems and leaves separated', 'Pechay', 'pechay_native'),
  toyo(16, '1 tbsp'), CAL(15, '3 pieces'), SUG(2, '½ tsp'), CORN(4, '1 tsp', 'cornstarch, mixed with 2 tbsp water'), oil(13.6, '1 tbsp'), pepper()],
 fluid=dict(family=0, nd=0, hd=0, note='No liquid'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Pat the squid rings very dry; this keeps them from stewing.', 'Leach the pechay stems: boil 2 minutes in plenty of water, drain.'],
 steps=[dict(t='Aromatics', d='Heat the oil in the wok over medium-high heat. Cook ginger, garlic and onion 1 minute.', cue='Fragrant, not brown.'),
  dict(t='Tomato', d='Add tomato and cook 2 minutes until it starts to soften.'),
  dict(t='Squid', d='Add squid and stir-fry 90 seconds, just until the rings turn white and curl.', cue='Opaque white all through.', chef='Stop at 2 minutes. Squid turns rubbery between 2 and 20 minutes of cooking.'),
  dict(t='Greens and gloss', d='Add pechay, soy sauce, sugar and pepper; toss 1 minute. Stir in the cornstarch water until glossy, then the calamansi off the heat.'),
  dict(t='Plate by kidney need', d='Each plate gets 1 cup rice and a quarter of the vegetables. Pre-dialysis plates get 30 g squid (about 4 rings); dialysis plates 70 g and 2 scrambled egg whites.')],
 swaps=[dict(**{'if': 'Gout or high uric acid', 'do': 'Use chicken breast strips instead, or keep to the pre-dialysis portion during a flare-free time only.'}),
        dict(**{'if': 'High potassium', 'do': 'Use cabbage instead of pechay and leave out the tomato.'})],
 swaps_for={'shellfish': 'Use tilapia fillet or chicken breast strips; cook 3 to 4 minutes.', 'soy': 'Leave out the soy sauce; add ½ tsp more calamansi and a pinch of salt.', 'wheat': 'Leave out the soy sauce; add ½ tsp more calamansi and a pinch of salt.', 'halal': HAL_SEA},
 leftovers='Squid toughens on reheating. Cook only what you will eat; refrigerate leftovers within 2 hours and eat within 1 day.',
 chef_note='A very hot pan and dry squid give a light sear without frying.',
 links=[L_RX, L_GOUT, L_POT], texture=TEX_SQUID, texture_note=NOLIQ, method=['Stir-fry'],
 flavor=dict(name='Ginger and calamansi', layers=['Ginger matchsticks.', 'Soft tomato.', 'Calamansi squeezed in off the heat.']), tuned=1))

save(dict(slug='sinabawang-alimasag-upo', title='Crab and upo soup with ginger and malunggay', kicker='Filipino · Light seafood sabaw',
 cuisine=FIL, style='Comfort', tier='Handa', meal='Lunch or dinner', time=dict(prep=15, cook=25), equipment='Soup pot',
 image='kk-alimasag-upo', image_alt='Photograph of a bowl of clear ginger broth with two halves of orange-shelled blue crab, pale green upo chunks and a few malunggay leaves',
 summary='Alimasag simmered in a clear ginger broth with upo and a handful of malunggay. The crab flavors the whole pot, so each plate needs only a little crab meat.',
 why=['Crab is high in phosphorus and has some natural sodium, so the portion is small: about 25 g of picked meat on a pre-dialysis plate.',
      'Upo (bottle gourd) is low in potassium, and the broth is seasoned with ginger, not bagoong.',
      'Dialysis plates get a small cup of broth to keep fluid in check.',
      'Crab is shellfish for allergies, and a seafood to limit with gout.'],
 ingredients=[P('crab', 90, 25, 60, 'blue crabs (alimasag), scrubbed and halved', 'Crab (alimasag)', refuse=0.65, refuse_src='edible share of whole crab used by the site Recipe Analyzer (35%)'),
  ginger(30, '2 thumbs'), garlic(9, '3 cloves'), onion(60, '½ medium'), I('upo', 400, '½ medium', 'upo (bottle gourd), peeled, in chunks', 'Upo'),
  I('malunggay', 20, '½ cup leaves', 'malunggay leaves', 'Malunggay'), patis(6, '1 tsp'), pepper(), oil(6.8, '½ tbsp'), water(1000, '4 cups')],
 fluid=dict(family=250, nd=200, hd=100, note='Broth'), side=RICE, plate_extra={'hd': EGG_HD},
 mise=['Scrub the crabs under running water; pull off the apron and halve them.'],
 steps=[dict(t='Aromatics', d='Warm the oil over medium heat. Cook ginger, garlic and onion 2 minutes.'),
  dict(t='Simmer the crab', d='Add water and bring to a simmer. Add the crabs, cover and simmer gently 10 minutes.', cue='Shells bright orange, meat white and firm.'),
  dict(t='Upo', d='Add upo and simmer 8 minutes. Season with patis and pepper; add malunggay for the last minute.', cue='Upo translucent and soft.'),
  dict(t='Plate by kidney need', d='Pre-dialysis plates: 1 crab half (about 25 g picked meat), upo and 1 cup broth. Dialysis plates: 2 to 3 crab halves (about 60 g meat), upo, ½ cup broth and 2 scrambled egg whites.')],
 swaps=[dict(**{'if': 'Fluid limit (dialysis)', 'do': 'Serve the crab and upo with a few spoons of broth only.'}),
        dict(**{'if': 'High phosphorus', 'do': 'Keep the crab to the pre-dialysis portion and take your binder with the meal.'})],
 swaps_for={'shellfish': 'Use tilapia or another white fish, in slices; simmer 6 minutes.', 'fish': 'Leave out the patis; use a pinch of salt.', 'halal': HAL_SEA},
 leftovers='Refrigerate within 2 hours; reheat to a full boil. Eat within 1 day.',
 chef_note='Crack the claws before simmering so the broth takes their sweetness.',
 links=[L_RX, L_P, ['/guides/fluid-management-dialysis', 'Fluid between dialysis sessions']], texture=TEX_CRAB, texture_note=LIQ, method=['Simmer'],
 flavor=dict(name='Sweet crab and ginger', layers=['Ginger broth.', 'Crab shell sweetness.', 'Malunggay at the end.']), tuned=1))

save(dict(slug='pinaputok-na-pompano', title='Baked pompano pinaputok with tomato, onion and ginger', kicker='Filipino · Baked in a parcel',
 cuisine=FIL, style='Classic', tier='Handa', meal='Lunch or dinner', time=dict(prep=15, cook=25), equipment='Oven, banana leaf or foil, baking tray',
 image='kk-pompano-pinaputok', image_alt='Photograph of a whole lightly browned pompano opened in a banana-leaf parcel, filled with diced tomato, onion and ginger, cooked through with moist white flesh',
 summary='Pinaputok means "made to pop": a fish stuffed with tomato, onion and ginger, wrapped and cooked until the parcel puffs. Here it bakes in banana leaf or foil, so it steams in its own juices.',
 why=['Baked in a parcel, so the fish steams gently with no frying and no grill char.',
      'Pompano is an oily fish with omega-3 fats; a pre-dialysis plate has about 30 g of flesh.',
      'Seasoned with calamansi, ginger and a pinch of salt; no soy sauce in the parcel.'],
 ingredients=[P('pompano', 100, 30, 70, 'pompano, cleaned and scaled (weights are edible flesh)', 'Pompano'), I('tomato', 120, '1 large', 'tomato, diced', 'Tomato', 'tomato'), onion(60, '½ medium', 'onion, diced'),
  ginger(20, '1 thumb', 'ginger, minced'), GO(10, '2 stalks'), CAL(15, '3 pieces'), salt(1, '⅙ tsp'), pepper(), oil(6.8, '½ tbsp'),
  I('sayote', 300, '1 large', 'sayote, in wedges, for steaming', 'Sayote', 'sayote')],
 fluid=dict(family=0, nd=0, hd=0, note='No liquid'), side=RICE,
 mise=['Heat the oven to 200°C.', 'Rub the fish inside and out with calamansi, salt and pepper; rest 10 minutes.', 'Mix tomato, onion, ginger and green onion for the stuffing.'],
 steps=[dict(t='Stuff and wrap', d='Fill the belly and both sides with the stuffing. Brush the leaf or foil with the oil, wrap the fish snugly and fold the edges tight.'),
  dict(t='Bake', d='Bake 20 to 25 minutes, until the parcel puffs. Steam the sayote over boiling water for 8 minutes meanwhile.', cue='Flesh opaque white all the way to the bone and flakes easily; 63°C at the thickest part.'),
  dict(t='Plate by kidney need', d='Open at the table. Pre-dialysis plates get 30 g of flesh (about 2 tablespoons flaked); dialysis plates 70 g, with sayote, the stuffing and 1 cup rice.')],
 swaps=[dict(**{'if': 'High potassium', 'do': 'Use half the tomato and add more onion.'}),
        dict(**{'if': 'Blood sugar (diabetes)', 'do': 'Use ½ cup rice and add more sayote.'})],
 swaps_for={'fish': 'Use chicken breast, butterflied; bake 25 minutes to 74°C.', 'halal': HAL_SEA},
 leftovers='Refrigerate the flaked fish within 2 hours; eat within 1 day, reheated until steaming.',
 chef_note='Score the fish twice on each side so the stuffing flavors the flesh.',
 links=[L_RX, L_POT], texture=TEX_FISH, texture_note=NOLIQ, method=['Bake'],
 flavor=dict(name='Tomato, ginger and calamansi', layers=['Calamansi rub.', 'Juicy tomato stuffing.', 'Banana-leaf aroma.']), tuned=1))

save(dict(slug='baked-salmon-calamansi-garlic', title='Baked salmon with calamansi, garlic and singkamas salad', kicker='International · Sheet-pan, 15 minutes',
 cuisine='International', style='Creative', tier='Handa', meal='Lunch or dinner', time=dict(prep=15, cook=15), equipment='Oven, baking tray',
 image='kk-salmon-calamansi', image_alt='Photograph of a small piece of baked salmon glazed with calamansi and garlic, flaking pink in the center, beside a crisp singkamas and cucumber salad and rice',
 summary='A small salmon portion baked with a calamansi, garlic and light sugar glaze, served with a crisp singkamas and cucumber salad. Fast, bright and gentle.',
 why=['Salmon is rich in omega-3 fats. The pre-dialysis plate is 30 g, enough to taste and to count.',
      'Baked at moderate heat, not pan-seared, so the glaze caramelizes lightly without char.',
      'Singkamas and cucumber are among the lower-potassium vegetables.'],
 ingredients=[P('salmon', 100, 30, 70, 'salmon fillet, skin on, in 4 pieces', 'Salmon'), CAL(30, '6 pieces', 'calamansi juice (half for the glaze, half for the salad)'), garlic(6, '2 cloves'),
  SUG(8, '2 tsp'), toyo(8, '½ tbsp'), oil(6.8, '½ tbsp'), pepper(),
  I('singkamas', 200, '1 medium', 'singkamas (jicama), in thin sticks', 'Singkamas', 'singkamas'), I('cucumber', 150, '1 small', 'cucumber, in thin sticks', 'Cucumber'),
  VIN(15, '1 tbsp'), GO(10, '2 stalks')],
 fluid=dict(family=0, nd=0, hd=0, note='No liquid'), side=RICE,
 mise=['Heat the oven to 200°C.', 'Mix half the calamansi, garlic, half the sugar, soy sauce and oil for the glaze.', 'Toss singkamas and cucumber with the rest of the calamansi, vinegar and sugar; chill.'],
 steps=[dict(t='Glaze', d='Set the salmon skin-side down on a lined tray and brush with the glaze.'),
  dict(t='Bake', d='Bake 10 to 12 minutes, brushing once more halfway.', cue='Flakes easily; opaque pink all through; 63°C in the center.'),
  dict(t='Plate by kidney need', d='Pre-dialysis plates get 30 g salmon (a piece about the size of two fingers); dialysis plates 70 g. Add the salad, green onion and 1 cup rice.')],
 swaps=[dict(**{'if': 'High phosphorus', 'do': 'Keep to the pre-dialysis portion and add more salad.'}),
        dict(**{'if': 'Blood sugar (diabetes)', 'do': 'Leave the sugar out of the glaze.'})],
 swaps_for={'fish': 'Use chicken breast cutlets; bake 15 minutes to 74°C.', 'soy': 'Leave out the soy sauce; add a pinch of salt.', 'wheat': 'Leave out the soy sauce; add a pinch of salt.', 'halal': HAL_SEA},
 leftovers='Refrigerate within 2 hours; eat cold flaked over rice within 2 days. Keep the salad separate.',
 chef_note='Take the salmon out when it just flakes. It keeps cooking on the tray.',
 links=[L_RX, L_P], texture=TEX_FISH, texture_note=NOLIQ, method=['Bake'],
 flavor=dict(name='Calamansi-garlic glaze', layers=['Sweet-sour glaze.', 'Rich salmon.', 'Cold crisp singkamas.']), tuned=1))

save(dict(slug='tuna-sinaing-ginger', title='Tuna braised in ginger and cane vinegar, sinaing-style', kicker='Filipino · Batangas-inspired, no pork fat',
 cuisine=FIL, style='Classic', tier='Handa', meal='Lunch or dinner', time=dict(prep=10, cook=35), equipment='Heavy pot with lid',
 image='kk-tuna-sinaing', image_alt='Photograph of chunks of tuna braised to a pale brown with ginger slices and a few calamansi halves in a small clay pot, with steamed okra and rice',
 summary='Sinaing na tuna is slow-cooked in salt, vinegar and pork fat. This version braises tuna gently in cane vinegar, ginger, lemongrass and calamansi, with no pork fat and only a pinch of salt.',
 why=['No pork fat and no rock-salt layer: sodium stays low, and the flavor comes from ginger, lemongrass and vinegar.',
      'A pre-dialysis plate has about 30 g of tuna; tuna is high in phosphorus, so the portion is small.',
      'Braised slowly in a covered pot until cooked through, never raw.',
      MERC],
 ingredients=[P('tuna', 100, 30, 70, 'fresh tuna, in 4 thick chunks', 'Tuna, fresh loin'), ginger(40, '3 thumbs'), LMG(20, '2 stalks'), garlic(9, '3 cloves', 'garlic, smashed'),
  VIN(60, '¼ cup'), CAL(15, '3 pieces', 'calamansi, halved'), water(240, '1 cup'), salt(1, '⅙ tsp'), I('black_pepper', 1, '½ tsp', 'whole peppercorns', 'Black pepper', None, 'Pantry'),
  oil(6.8, '½ tbsp'), I('okra', 150, '10 pods', 'okra, steamed on the side', 'Okra')],
 fluid=dict(family=20, nd=20, hd=10, note='Sauce'), side=RICE,
 mise=['Line the pot with half the ginger and the lemongrass.'],
 steps=[dict(t='Layer', d='Lay the tuna on the ginger. Top with garlic, the rest of the ginger, peppercorns and calamansi halves.'),
  dict(t='Braise', d='Add vinegar, water, salt and oil. Bring to a boil uncovered for 2 minutes, then cover and simmer on low 25 to 30 minutes.', cue='Tuna firm and pale brown all the way through; no pink.', chef='Do not stir; shake the pot so the chunks stay whole.'),
  dict(t='Sides', d='Steam the okra 5 minutes while the tuna rests.'),
  dict(t='Plate by kidney need', d='Pre-dialysis plates get 30 g tuna (a chunk the size of a thumb and a half); dialysis plates 70 g. Add 1 tablespoon sauce, okra and 1 cup rice.')],
 swaps=[dict(**{'if': 'High phosphorus', 'do': 'Keep to the pre-dialysis portion and take your binder with the meal.'}),
        dict(**{'if': 'Pregnant or breastfeeding', 'do': 'Keep tuna to 1 serving a week (FDA and EPA advice).'})],
 swaps_for={'fish': 'Use chicken thigh fillet; braise 25 minutes.', 'halal': HAL_SEA},
 leftovers='Keeps 3 days in the fridge in its sauce; flake into rice or a sandwich.',
 chef_note='Ask the fish seller for a center loin cut. Belly and panga carry more fat.',
 links=[L_RX, L_P, ['/guides/vinegar-acv-guide', 'Vinegar and kidneys']], texture=TEX_FISH, texture_note=NOLIQ, method=['Braise'],
 flavor=dict(name='Ginger and lemongrass', layers=['Lemongrass bed.', 'Mellow cane vinegar.', 'Calamansi brightness.']), tuned=1))
