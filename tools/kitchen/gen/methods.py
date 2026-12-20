"""Gentle cooking methods (William, Dec 20 2026): steam, simmer/poach, braise, stir-fry, bake, gentle pan.
No deep-frying, grilling/inihaw, broiling, charring or high-heat searing. Runs after tune.py, before build_kitchen.py.
Idempotent: every change is a full field set or an exact replacement that no longer matches once applied."""
import json, glob, re
OUT = '/home/user/williamrivero/williamriveromd.github.io/tools/kitchen/recipes/'

METHOD = {
 'adobong-manok-sa-dilaw': ['Braise'], 'aglio-olio-shrimp': ['Simmer', 'Stir-fry'], 'apple-cinnamon-turon': ['Bake'], 'arroz-caldo-manok': ['Simmer'],
 'arroz-con-pollo': ['Braise'], 'bibimbap-chicken': ['Simmer', 'Stir-fry'], 'chicken-batchoy-style': ['Simmer'], 'chicken-burger-homemade': ['Bake'],
 'chicken-fajitas': ['Stir-fry'], 'chicken-giniling-sayote': ['Stir-fry'], 'chicken-humba': ['Braise'], 'chicken-inasal': ['Bake'],
 'chicken-kare-kare': ['Braise'], 'chicken-pastil': ['Simmer', 'Stir-fry'], 'chicken-piaparan': ['Braise'], 'chicken-shawarma-bowl': ['Bake'],
 'chicken-sisig-calamansi': ['Simmer', 'Stir-fry'], 'chicken-sopas': ['Simmer'], 'chicken-teriyaki': ['Braise'], 'chicken-tikka-raita': ['Bake'],
 'chicken-tiyula-itum': ['Simmer'], 'chicken-tocino-homemade': ['Simmer'], 'crispy-tilapia-sawsawan': ['Bake'], 'egg-fried-rice-cabbage': ['Stir-fry'],
 'egg-white-scramble-sayote': ['Gentle pan'], 'fish-escabeche': ['Steam'], 'ginisang-pechay-tofu': ['Stir-fry'], 'ginisang-upo-manok': ['Stir-fry'],
 'gyeran-mari': ['Gentle pan'], 'herb-lemon-chicken-couscous': ['Bake'], 'herb-roast-chicken': ['Bake'], 'lemon-rice-with-egg': ['Simmer', 'Stir-fry'],
 'lumpiang-sariwa': ['Stir-fry', 'Gentle pan'], 'maja-blanca-light': ['Simmer'], 'misua-patola-manok': ['Simmer'], 'oyakodon': ['Simmer'],
 'paksiw-na-bangus': ['Braise'], 'pancit-bihon-manok': ['Stir-fry'], 'pho-style-chicken-soup': ['Simmer'], 'pinakbet-lower-potassium': ['Braise'],
 'seared-tuna-kinilaw': ['Simmer'], 'shakshuka-lighter': ['Simmer'], 'sinigang-na-isda-sampalok': ['Simmer'], 'steamed-fish-ginger-scallion': ['Steam'],
 'thai-basil-chicken-green-beans': ['Stir-fry'], 'thai-green-curry-light': ['Simmer'], 'tinolang-manok-sayote': ['Simmer'], 'tokwa-bicol-express': ['Simmer'],
 'tortang-talong': ['Steam', 'Gentle pan'], 'white-cut-chicken-ginger': ['Simmer'],
}

# whole-step rewrites: slug -> {step title as it is now: new step}
STEP = {
 'adobong-manok-sa-dilaw': {'Brown the chicken': dict(t='Start the chicken', d='Heat the oil over medium heat. Cook the chicken skin side down for 3 minutes until it just turns pale gold, then turn. Add the garlic for the last minute.', cue='Pale gold, not dark brown.', chef='Medium heat is enough; the flavor comes from the braise.')},
 'apple-cinnamon-turon': {'Fry': dict(t='Bake', d='Heat the oven to 190°C. Lay the turon on a lined tray, brush each one with oil and bake 15 to 18 minutes, turning once.', cue='Wrapper golden and crisp; filling bubbling at the ends.', chef='Brushing with oil gives the crunch without a pan of hot oil.'),
                          'Caramelize': dict(t='Glaze', d='Warm the rest of the brown sugar with 1 tablespoon water in a small pan over low heat until it melts into a syrup. Brush it over the hot turon.', cue='Shiny glaze that sets as it cools.')},
 'arroz-caldo-manok': {'Brown the chicken': dict(t='Start the chicken', d='In the same oil, over medium heat, cook the onion, the rest of the garlic and the ginger for 2 minutes. Add the chicken and stir 3 minutes until it turns opaque on the outside.', cue='Chicken opaque outside, onion soft.')},
 'arroz-con-pollo': {'Brown': dict(t='Start the chicken', d='Cook the chicken in the oil over medium heat 4 minutes, turning, until it turns opaque and pale gold; set aside.', cue='Pale gold, not dark brown.')},
 'chicken-humba': {'Brown': dict(t='Start the chicken', d='Cook the chicken in the oil over medium heat 4 minutes, turning, until pale gold. Add garlic and onion for 1 minute.', cue='Pale gold, not dark brown.')},
 'chicken-piaparan': {'Brown the chicken': dict(t='Start the chicken', d='Heat the oil over medium heat. Cook the chicken 3 to 4 minutes until it turns opaque, then add the garlic, onion and the ginger-turmeric paste and cook 2 minutes.', cue='Chicken opaque; paste fragrant.')},
 'tinolang-manok-sayote': {'Brown the chicken': dict(t='Start the chicken', d='Keep the heat at medium. Add the chicken and stir 3 minutes until it turns opaque on the outside.', cue='Opaque outside; no dark browning needed for a clear tinola.')},
 'chicken-burger-homemade': {'Cook': dict(t='Bake', d='Heat the oven to 190°C. Lay the patties on a lightly oiled tray and bake 18 to 20 minutes, turning once.', cue='Light golden; 74°C inside or no pink.', chef='Press a dimple in the center so the patty stays flat.')},
 'chicken-fajitas': {'Char the vegetables': dict(t='Stir-fry the vegetables', d='Heat half the oil over medium-high heat. Stir-fry the peppers and onion 4 minutes until just tender. Set aside.', cue='Bright and tender-crisp, not blackened.', chef='Keep them moving; color comes from the peppers and smoked paprika, not from char.'),
                     'Chicken': dict(t='Chicken', d='Add the rest of the oil and stir-fry the chicken over medium heat 5 to 6 minutes until cooked through. Return the vegetables for 1 minute.', cue='No pink inside; edges just golden.')},
 'chicken-inasal': {'Grill': dict(t='Bake', d='Heat the oven to 190°C. Lay the chicken on a rack over a tray and bake 35 to 40 minutes, turning and basting with the atsuete oil every 10 minutes.', cue='Juices run clear at the bone; 74°C at the thickest part.', chef='Basting is what gives inasal its color and gloss, so the oven does the job without grill flames.')},
 'chicken-shawarma-bowl': {'Sear': dict(t='Bake', d='Heat the oven to 190°C. Spread the chicken on a lined tray in one layer and bake 20 to 22 minutes, stirring once.', cue='Cooked through; edges golden, not dark.', chef='One layer with space between pieces so they bake instead of stew.')},
 'chicken-sisig-calamansi': {'Grill': dict(t='Simmer, then chop', d='Simmer the thighs in water with a splash of vinegar and the bay leaf for 20 minutes. Lift out, cool a little, and chop fine. Then stir the chopped chicken in a wide pan over medium heat for 5 minutes until the edges dry slightly.', cue='Cooked through; chopped chicken lightly dry at the edges.', chef='Boiling first is the old Pampanga way; the pan only finishes it.')},
 'chicken-teriyaki': {'Crisp the skin': dict(t='Simmer in the sauce', d='Pull off the skin. Lay the chicken in the pan with the oil over medium heat for 2 minutes per side, add the sauce and ¼ cup water, cover and simmer 10 minutes. Uncover and spoon the sauce over until it glazes.', cue='Glossy glaze; 74°C inside.', chef='Low, wet heat keeps it juicy; the glaze gives the shine.')},
 'chicken-tikka-raita': {'Char': dict(t='Bake', d='Heat the oven to 190°C. Spread the marinated chicken on a lined tray and bake 18 to 20 minutes, turning once.', cue='Cooked through; spice coat set and lightly golden.', chef='The yogurt-spice coat carries the tikka flavor without high-heat char.')},
 'chicken-tiyula-itum': {'Burn the coconut': dict(t='Toast the coconut', d='Keep toasting the coconut over low heat, stirring, until it turns very dark brown, 20 to 25 minutes.', cue='Very dark brown and oily, smelling roasted, not acrid.', chef='Low heat and patience: dark and even, never smoking.'),
                         'Sear the chicken': dict(t='Start the chicken', d='In a pot over medium heat, stir the chicken with 2 tablespoons of the paste for 3 minutes.')},
 'crispy-tilapia-sawsawan': {'Fry': dict(t='Bake', d='Heat the oven to 200°C. Lay the coated fish on a lined, oiled tray, brush the tops with oil and bake 12 to 15 minutes without turning.', cue='Light golden coat; flesh flakes at the thickest part.', chef='A hot oven and a thin cornstarch coat give a crisp top with a spoonful of oil, not a pan of it.')},
 'egg-fried-rice-cabbage': {'Scramble the eggs': dict(t='Scramble the eggs', d='Heat 1 tbsp oil over medium heat. Scramble the eggs (and extra whites) until just set. Remove.', cue='Soft curds, still glossy.'),
                            'Fry the vegetables': dict(t='Stir-fry the vegetables', d='Add the rest of the oil over medium-high heat. Stir-fry the garlic 30 seconds, then the carrot and cabbage 2 to 3 minutes.', cue='Cabbage wilted but still bright.')},
 'fish-escabeche': {'Fry the fish': dict(t='Steam the fish', d='Steam the fish over boiling water, covered, 8 to 10 minutes. Move to a plate.', cue='Flesh opaque and flakes at the thickest part.', chef='Steamed escabeche is a classic too; the sauce brings all the color.')},
 'ginisang-pechay-tofu': {'Brown the tofu': dict(t='Warm the tofu', d='Heat 1 tbsp oil over medium heat. Add the tofu and turn it gently 3 minutes until warmed through. Set aside.', cue='Warm through; no need to brown.')},
 'herb-lemon-chicken-couscous': {'Grill': dict(t='Bake and sauté', d='Heat the oven to 190°C. Bake the chicken on a lined tray 18 to 20 minutes. Meanwhile cook the zucchini in a pan with a little oil over medium heat 3 to 4 minutes.', cue='Chicken cooked through; zucchini tender.')},
 'herb-roast-chicken': {'Roast': dict(t='Bake', d='Lay the vegetables in the tray with the lemon halves and garlic cloves; chicken on top. Bake at 180°C for 55 to 60 minutes.', cue='Skin golden; juices clear; cabbage tender.', chef='Bake on the vegetables so they baste in the chicken juices.')},
 'lumpiang-sariwa': {'Cook the filling': None},
 'seared-tuna-kinilaw': {'Sear': dict(t='Poach', d='Bring 2 cups water with a splash of vinegar to a gentle simmer. Lower in the tuna cubes and poach 3 to 4 minutes, until opaque all the way through with no pink in the center. Drain well.', cue='Opaque through; no pink in the center.', chef='Poaching cooks the fish fully for dialysis and transplant safety and keeps it tender.')},
 'steamed-fish-ginger-scallion': {'Sizzle': None},
 'tokwa-bicol-express': {'Brown the tofu': dict(t='Warm the tofu', d='Warm the tofu in 1 tbsp oil over medium heat 3 minutes, turning gently. Set aside.')},
 'tortang-talong': {'Char the eggplant': dict(t='Steam the eggplant', d='Steam the whole eggplants, covered, 10 to 12 minutes until very soft. Cool a little and peel.', cue='Collapses when pressed; skin slips off.', chef='Steaming gives a silky eggplant; smoked paprika in the egg brings back a hint of smoke.'),
                    'Fry': dict(t='Cook the omelet', d='Heat ½ tbsp oil per eggplant over medium-low heat. Lay the eggplant in, spoon the remaining egg over, and cook 2 to 3 minutes per side.', cue='Light golden and set.')},
}

# exact text replacements inside any string field (finishes, kickers, summaries, cues)
TXT = {
 '*': [('until it just smokes', 'until it shimmers'), ('fry the sliced garlic until crisp', 'toast the sliced garlic over low heat until pale gold'),
       ('Fry the garlic in oil until golden', 'Warm the garlic in the oil over low heat until pale gold'), ('Fry the garlic in the oil until golden', 'Warm the garlic in the oil over low heat until pale gold'),
       ('Fry the sliced garlic until crisp', 'Toast the sliced garlic over low heat until pale gold'), ('Fry garlic and chili in the oil until crisp', 'Warm garlic and chili in the oil over low heat until fragrant'),
       ('Toast the sliced garlic until golden', 'Toast the sliced garlic over low heat until pale gold'), ('Toast the sliced garlic in a dry pan until golden', 'Toast the sliced garlic in a dry pan over low heat until pale gold'),
       ('Char the green onion whole in a dry pan, chop it and', 'Slice the green onion thin and'), ('Char the green onion in a dry pan, chop it and scatter', 'Slice the green onion thin and scatter'),
       ('Char the extra tomato and onion in a dry pan until blackened in spots, then add them', 'Slice the extra tomato and onion and add them'),
       ('Char the extra tomato in a dry pan, add it', 'Chop the extra tomato and add it'), ('Char the onion slices in a dry pan, chop and mix', 'Chop the onion fine and mix'),
       ('Char the onion rings briefly and serve', 'Soak the onion rings in a little vinegar 10 minutes and serve'),
       ('Charred-scallion', 'Fresh-scallion'), ('charred-scallion', 'fresh-scallion'), ('charred scallion', 'fresh scallion'), ('Charred onion relish', 'Quick onion relish'),
       ('Charred onion and lemon', 'Pickled onion and lemon'), ('charred tomato', 'fresh tomato'), ('Charred tomato', 'Fresh tomato'), ('Charred-ginger broth', 'Ginger broth'),
       ('Charred lemongrass and fresh chili', 'Bruised lemongrass and fresh chili'), ('and charred chili', 'and fresh chili'), ('Crispy garlic and chili crunch', 'Garlic-chili oil'),
       ('Crispy garlic', 'Toasted garlic'), ('crisp garlic', 'toasted garlic'), ('Crisp garlic', 'Toasted garlic')],
 'apple-cinnamon-turon': [('Frying pan', 'Oven, baking tray'), ('Crisp caramel turon', 'Oven-crisp caramel turon'), ('Golden and blistered.', '')],
 'bibimbap-chicken': [('Pot, frying pan', 'Pot, small saucepan'), ('Fry the eggs: ', ''), ('Fry the eggs in the rest of the oil, sunny side up but set. Dialysis plates: fry the extra whites alongside.', 'Simmer the eggs 7 minutes for a jammy center; cool in cold water and peel. Dialysis plates: scramble the extra whites gently in a little oil over low heat.')],
 'chicken-burger-homemade': [('Frying pan or grill', 'Oven, baking tray')],
 'chicken-fajitas': [('Latin American · Sizzling', 'Latin American · Weeknight'), ('Smoky spiced chicken with charred peppers and onions', 'Smoked-paprika spiced chicken with tender peppers and onions'), ('Cast-iron or heavy pan', 'Wide pan or wok')],
 'chicken-inasal': [('Charcoal grill, grill pan or oven broiler', 'Oven, rack over a tray'), ('Ilonggo classic · Grill', 'Ilonggo classic · Oven-baked'), ('Bacolod-style grilled chicken', 'Bacolod-style chicken')],
 'chicken-sisig-calamansi': [('Grill pan or broiler, cast-iron or sizzling plate', 'Pot, wide pan'), ('Kapampangan favorite · Sizzling', 'Kapampangan favorite · Simmered'), ('Grilled chicken thigh chopped fine', 'Simmered chicken thigh chopped fine')],
 'chicken-shawarma-bowl': [('Wide pan or oven', 'Oven, baking tray'), ('Warm-spiced chicken with crisp edges', 'Warm-spiced baked chicken')],
 'chicken-teriyaki': [('Frying pan', 'Wide pan with a lid'), ('chicken thigh, boneless, skin on', 'chicken thigh, boneless, skinless')],
 'chicken-tikka-raita': [('Oven or grill pan', 'Oven, baking tray'), (', then charred.', ', then baked.')],
 'chicken-tiyula-itum': [('Burnt grated coconut (pamapa itum)', 'Slow-toasted grated coconut (pamapa itum)')],
 'chicken-tocino-homemade': [('dialysis plates 6 slices and a fried egg', 'dialysis plates 6 slices and a boiled egg')],
 'crispy-tilapia-sawsawan': [('Nonstick frying pan', 'Oven, baking tray'), ('Filipino everyday · Pan-fried', 'Filipino everyday · Oven-baked'), ('Golden, crisp fish', 'Oven-crisp fish')],
 'egg-fried-rice-cabbage': [('Wok or large frying pan', 'Wok or wide pan')],
 'fish-escabeche': [('Nonstick pan, small pot', 'Steamer, small pot'), ('Pan-fried fish in a bright', 'Steamed fish in a bright')],
 'herb-lemon-chicken-couscous': [('Grill pan, pot', 'Oven, pan, pot'), ('on grilled chicken, with herby couscous and charred zucchini', 'on baked chicken, with herby couscous and soft zucchini')],
 'herb-roast-chicken': [('Western comfort · Sunday roast', 'Western comfort · Sunday bake'), ('Golden roast chicken', 'Golden baked chicken'), ('roasted on a bed of', 'baked on a bed of')],
 'lumpiang-sariwa': [('Fry the tofu strips in oil until golden.', 'Warm the tofu strips in the oil over medium heat 2 minutes.')],
 'pancit-bihon-manok': [('Heat the oil in the wok over medium-high heat.', 'Heat the oil in the wok over medium heat.')],
 'pho-style-chicken-soup': [('Vietnamese comfort · Charred-spice broth', 'Vietnamese comfort · Toasted-spice broth'), ('built on charred onion and ginger', 'built on dry-toasted onion and ginger'), ('charred onion and ginger', 'toasted onion and ginger'), ('Charred onion and fresh herbs', 'Toasted onion and fresh herbs')],
 'seared-tuna-kinilaw': [('Seared tuna kinilaw', 'Poached tuna kinilaw'), ('with the tuna seared first', 'with the tuna poached first'), ('Heavy pan', 'Small pot')],
 'thai-basil-chicken-green-beans': [('Fry the eggs first (dialysis plates)', 'Boil the eggs first (dialysis plates)')],
 'tokwa-bicol-express': [('Bicol express with fried tofu', 'Bicol express with tofu')],
 'tortang-talong': [('Gas flame or grill, frying pan', 'Steamer, nonstick pan'), ('Smoky grilled eggplant', 'Silky steamed eggplant')],
}
FRIED_EGG_STEP = {'thai-basil-chicken-green-beans': dict(t='Boil the eggs first (dialysis plates)', d='Simmer the eggs 7 minutes for a jammy center; cool in cold water and peel.', cue='Set white, soft yolk.')}

# second pass: flavor notes, titles and the steps the first pass did not cover
def _a(slug, *pairs): TXT.setdefault(slug, []).extend(pairs)
_a('arroz-caldo-manok', ('Fry half the garlic, stirring, until golden.', 'Toast half the garlic, stirring, until light gold.'))
_a('chicken-batchoy-style', ('Charred green onion adds a smoky note.', 'Fresh green onion adds a clean bite.'))
_a('chicken-burger-homemade', ('A charred onion relish replaces ketchup.', 'A quick onion relish replaces ketchup.'))
_a('chicken-fajitas', ('Chicken fajitas with charred peppers', 'Chicken fajitas with soft peppers'), ('Charred lime and cilantro', 'Lime and cilantro'), ('Char the lime halves in the pan and squeeze over; add cilantro.', 'Squeeze fresh lime over and add cilantro.'), ('Peppers are charred in a very hot pan.', 'Peppers are stir-fried just until tender.'), ('Lime and cilantro finish.', 'Fresh lime and cilantro finish.'))
_a('chicken-giniling-sayote', ('Charred green onion adds a grilled note.', 'Fresh green onion adds a clean bite.'))
_a('chicken-inasal', ('Atsuete oil basted while grilling.', 'Atsuete oil basted while it bakes.'))
_a('chicken-sisig-calamansi', ('Chicken skin is charred for crunch.', 'Chicken is simmered, then chopped and dried in the pan.'))
_a('chicken-tikka-raita', ('Grilled hot for char.', 'Baked so the spice coat sets.'))
_a('crispy-tilapia-sawsawan', ('Crispy pan-fried tilapia', 'Oven-crisp tilapia'), ('Fish is pan-fried until a crust forms.', 'Fish is baked in a thin cornstarch coat until crisp on top.'))
_a('egg-fried-rice-cabbage', ('Charred cabbage and garlic oil', 'Garlic-scallion oil'), ('Fry the sliced garlic until golden at the start', 'Warm the sliced garlic in the oil over low heat until pale gold at the start'), ('Cabbage is left in the hot wok until it chars at the edges.', 'Cabbage is stir-fried until just wilted.'), ('Rice is pressed against the wok so it toasts.', 'Day-old rice is tossed until hot and separate.'))
_a('fish-escabeche', ('Fish is fried crisp.', 'Fish is steamed just to the flake.'))
_a('herb-lemon-chicken-couscous', ('Zucchini is charred.', 'Zucchini is cooked until just tender.'))
_a('pho-style-chicken-soup', ('Onion and ginger are charred for the broth.', 'Onion and ginger are dry-toasted for the broth.'))
_a('seared-tuna-kinilaw', ('Tuna is seared hard on the outside.', 'Tuna is gently poached until opaque through.'))
_a('sinigang-na-isda-sampalok', ('Extra tomato and onion are charred and added for a sweeter, smoky sourness.', 'Extra tomato and onion go in for a sweeter sourness.'))
_a('steamed-fish-ginger-scallion', ('Ginger and scallion are sizzled with very hot oil.', 'Hot oil is poured over the ginger and scallion.'))
_a('thai-basil-chicken-green-beans', ('Fry the sliced garlic in the leftover pan oil until golden and crisp', 'Toast the sliced garlic in the leftover pan oil over low heat until pale gold'), ('fried egg on top', 'jammy boiled egg on top'), ('fried egg', 'boiled egg'), ('Garlic and chili are fried until fragrant', 'Garlic and chili are bloomed in oil until fragrant'), ('fry the garlic-chili paste', 'stir the garlic-chili paste'))
_a('thai-green-curry-light', ('Fry the paste in the oil', 'Stir the paste in the oil'), ('Frying the paste', 'Blooming the paste'), ('Paste is fried until fragrant.', 'Paste is bloomed in oil until fragrant.'))
_a('tokwa-bicol-express', ('Tofu is browned before it meets the gata.', 'Tofu is warmed, then simmered in the gata.'), ('Chilies are charred in the pan first.', 'Long green chilies cook in the sauce.'))
_a('tortang-talong', ('Eggplant is charred on an open flame for smokiness.', 'Eggplant is steamed until silky.'))
_a('chicken-pastil', ('Dry-fry the chicken', 'Dry the chicken flakes'))
STEP.setdefault('bibimbap-chicken', {})['Fry the eggs'] = 'RENAME:Cook the eggs'
STEP.setdefault('thai-green-curry-light', {})['Fry the paste'] = 'RENAME:Bloom the paste'
STEP.setdefault('chicken-inasal', {})['Baste'] = dict(t='Finish', d='Brush once more with atsuete oil as it comes out of the oven and rest 5 minutes.', cue='Glossy orange.')
STEP.setdefault('chicken-sisig-calamansi', {})['Sizzle'] = dict(t='Toss', d='Heat the oil in a wide pan over medium heat. Add the garlic and half the onion for 1 minute, then the chicken, soy sauce and chili. Toss 2 minutes.')
STEP.setdefault('egg-fried-rice-cabbage', {})['Fry the rice'] = dict(t='Stir-fry the rice', d='Add the rice over medium-high heat and toss 3 to 4 minutes until hot and the grains separate.', cue='Grains separate and hot through.', chef='Cold, day-old rice stays separate without extra oil.')
STEP.setdefault('thai-basil-chicken-green-beans', {})['Sear the chicken'] = dict(t='Stir-fry the chicken', d='Turn the heat to medium-high. Add the chicken and stir-fry 4 to 5 minutes, breaking it up.', cue='No pink left.')

# third pass (Dec 20): swaps, why-lines and ingredient labels the first two passes missed
_a('chicken-inasal', ('and grill 4 minutes per side', 'and bake at 200°C for 15 to 18 minutes, basting once'))
_a('chicken-tikka-raita', ('grill 6 minutes', 'bake at 200°C for 12 minutes'))
_a('herb-lemon-chicken-couscous', ('cabbage wedges, grilled,', 'cabbage wedges, roasted at 180°C,'), ('grilled 3 minutes per side', 'baked at 200°C for 10 to 12 minutes'))
_a('chicken-sisig-calamansi', ('grilled tuna or bangus belly, flaked', 'poached tuna or bangus belly, flaked'), ('boneless, grilled and finely chopped', 'boneless, simmered and finely chopped'), ('pan-fried crisp and chopped', 'browned in a little oil over medium heat and chopped'))
_a('crispy-tilapia-sawsawan', ('Shallow-fried in 2 tablespoons of oil for four fillets, not deep-fried', 'Baked with 2 tablespoons of oil brushed over four fillets, never fried'))
_a('fish-escabeche', ('The fish is pan-fried in 2 tablespoons of oil, all counted on the label', 'The fish is steamed; the 2 tablespoons of oil go into the sauce and are all counted on the label'))
TXT['*'] = TXT['*'] + [('cubed and pan-fried', 'cubed and browned gently in a little oil'), ('in strips, pan-fried first', 'in strips, browned gently in a little oil first'), ('pan-fried firm tofu', 'gently browned firm tofu'), ('pan-fried tofu', 'gently browned tofu')]

_a('apple-cinnamon-turon', ('shallow-fried in measured oil', 'baked with measured oil'), ('and pan-fry gently; skip the caramel', 'and bake at 200°C for 12 minutes; skip the caramel'))
_a('lumpiang-sariwa', ('cut into strips and pan-fried', 'cut into strips and browned gently in a little oil'))

def walk(x, f):
    if isinstance(x, str): return f(x)
    if isinstance(x, list): return [walk(v, f) for v in x]
    if isinstance(x, dict): return {k: walk(v, f) for k, v in x.items()}
    return x

changed = []
for fn in sorted(glob.glob(OUT + '*.json')):
    r = json.load(open(fn)); s = r['slug']; before = json.dumps(r, ensure_ascii=False)
    r['method'] = METHOD.get(s) or r['method']
    steps = []
    for st in r['steps']:
        rw = STEP.get(s, {})
        if st['t'] in rw:
            if rw[st['t']] is None: steps.append(st); continue
            if isinstance(rw[st['t']], str): st = dict(st, t=rw[st['t']][7:]); steps.append(st); continue
            new = dict(rw[st['t']]); [new.setdefault(k, st[k]) for k in ('kidney',) if k in st]; steps.append(new)
        elif s in FRIED_EGG_STEP and st['t'].startswith('Fry the eggs first'): steps.append(FRIED_EGG_STEP[s])
        else: steps.append(st)
    r['steps'] = steps
    pairs = TXT['*'] + TXT.get(s, [])
    def f(t):
        for a, b in pairs: t = t.replace(a, b)
        return t
    r = walk(r, f)
    if s == 'seared-tuna-kinilaw': r['title'] = r['title'].replace('Seared', 'Poached')
    after = json.dumps(r, ensure_ascii=False)
    if after != before: changed.append(s)
    json.dump(r, open(fn, 'w'), ensure_ascii=False, indent=1)
print(len(changed), 'changed')
# report anything that still reads like high heat
bad = re.compile(r'deep-fr|deep fr|\bgrill|broil|\bchar(red|ring)?\b|\bsear|very hot|screaming|smokes|blacken|\bfry\b|\bfried\b|pan-fried', re.I)
for fn in sorted(glob.glob(OUT + '*.json')):
    r = json.load(open(fn))
    for st in r['steps']:
        t = ' '.join(str(st.get(k, '')) for k in ('t', 'd', 'cue', 'chef'))
        if bad.search(t): print('CHECK', r['slug'], '|', t[:160])
    for k in ('title', 'kicker', 'summary', 'equipment'):
        if bad.search(r[k]): print('CHECK', r['slug'], k, '|', r[k][:120])
    if r.get('flavor') and bad.search(json.dumps(r['flavor'])): print('CHECK', r['slug'], 'flavor |', json.dumps(r['flavor'], ensure_ascii=False)[:200])
