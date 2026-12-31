/* CKD meal-plan builder: the 7-day plan for the Nutrition Prescription Calculator.
   Edit THIS file (no build step). Tests: node tests/ckd_mealplan.test.cjs

   How it works (Dec 2026 rebuild; the old plan shuffled fixed dish cards):
   - Every dish is a list of foods from assets/ckd-foods.js (window.RCM_CKD_FOODS) with a
     role: s = starch (scaled to the energy target), p = protein food (scaled to the
     protein target), v = vegetable, f = fruit, o = cooking fat, x = fixed aromatics and
     seasonings. Nutrients are summed from the food table, so every number is traceable.
   - Each day: Breakfast, AM snack, Lunch, PM snack, Dinner. On hemodialysis days the
     snack at the session time becomes a protein snack. Night shift (session 'night'):
     the afternoon slot becomes an early, lighter dinner before the session and the
     dinner slot becomes the protein snack at dialysis, so no heavy meal is eaten during
     the run and the patient can sleep soon after getting home.
   - Each slot gets a share of the day's energy and protein; the dish that best fits the
     patient's limits (potassium, phosphorus, sodium, carbohydrate per meal with diabetes,
     fluid) is chosen, then portions are scaled. A day that is still short on energy gets
     more cooking fat, then more starch. Whatever still misses a target is flagged, never
     hidden.
   - Same profile and seed = same week (screen, print and PDF agree). "Swap" picks the
     next dish that fits.
   - Foods marked avoid in the food table (balimbing, kamias, salt substitute) never appear.
*/
(function (root) {
  'use strict';

  var FOODS = null, BY_ID = {};
  function foods() {
    if (FOODS) return FOODS;
    FOODS = root.RCM_CKD_FOODS || (typeof require === 'function' ? require('./ckd-foods.js') : []);
    FOODS.forEach(function (f) { BY_ID[f.id] = f; });
    return FOODS;
  }

  // ───────────────────────── Dish library ─────────────────────────
  // t: slot types (B breakfast, M lunch/dinner, S snack, PS protein snack for dialysis days)
  // i: [foodId, grams, role]; fl: mL of soup/drink that counts as fluid
  // tags: lp = suits low-protein diets; sweet = has added sugar (skipped with diabetes)
  // cost: 1 = cheapest palengke protein (egg, tokwa, galunggong, chicken), 3 = beef/premium
  var D = [
    // Breakfast
    { id: 'sinangag-itlog', n: 'Garlic rice with scrambled egg', t: 'B', cost: 1, i: [['rice_ck', 150, 's'], ['egg', 50, 'p'], ['garlic', 5, 'x'], ['oil', 5, 'o'], ['cucumber', 60, 'v']] },
    { id: 'arroz-caldo', n: 'Arroz caldo with chicken', t: 'B', cost: 1, fl: 200, i: [['rice_ck', 130, 's'], ['chicken_breast', 50, 'p'], ['ginger', 5, 'x'], ['garlic', 3, 'x'], ['oil', 3, 'o'], ['green_onion', 5, 'x']] },
    { id: 'lugaw-itlog', n: 'Lugaw with egg and ginger', t: 'B', cost: 1, fl: 220, i: [['rice_ck', 130, 's'], ['egg', 50, 'p'], ['ginger', 5, 'x'], ['green_onion', 5, 'x'], ['oil', 3, 'o']] },
    { id: 'pandesal-itlog', n: 'Pandesal with egg', t: 'B', cost: 1, i: [['pandesal', 60, 's'], ['egg', 50, 'p'], ['butter_unsalted', 4, 'o'], ['tomato', 30, 'v']] },
    { id: 'tokwa-scramble', n: 'Tokwa scramble with rice', t: 'B', cost: 1, i: [['rice_ck', 150, 's'], ['tofu', 80, 'p'], ['onion', 15, 'x'], ['tomato', 30, 'v'], ['oil', 5, 'o']] },
    { id: 'tilapia-almusal', n: 'Pan-fried tilapia with rice and tomato', t: 'B', cost: 2, i: [['rice_ck', 150, 's'], ['tilapia', 60, 'p'], ['tomato', 40, 'v'], ['oil', 5, 'o'], ['calamansi', 5, 'x']] },
    { id: 'chicken-tapa', n: 'Homemade chicken tapa with garlic rice', t: 'B', cost: 1, i: [['rice_ck', 150, 's'], ['chicken_breast', 60, 'p'], ['garlic', 5, 'x'], ['vinegar', 10, 'x'], ['oil', 5, 'o'], ['cucumber', 50, 'v']] },
    { id: 'oatmeal-apple', n: 'Oatmeal with apple', t: 'B', cost: 1, i: [['oats', 40, 's'], ['apple', 80, 'f'], ['egg', 50, 'p']] },
    { id: 'chicken-pandesal', n: 'Chicken pandesal sandwich', t: 'B', cost: 1, i: [['pandesal', 60, 's'], ['chicken_breast', 50, 'p'], ['cucumber', 30, 'v'], ['butter_unsalted', 4, 'o']] },
    { id: 'sotanghon-soup', n: 'Sotanghon soup with vegetables', t: 'B', cost: 1, fl: 220, tags: ['lp'], i: [['sotanghon', 40, 's'], ['sayote', 60, 'v'], ['carrot', 20, 'v'], ['egg', 25, 'p'], ['garlic', 3, 'x'], ['oil', 5, 'o']] },
    { id: 'pandesal-pipino', n: 'Pandesal with unsalted butter and cucumber', t: 'B', cost: 1, tags: ['lp'], i: [['pandesal', 60, 's'], ['butter_unsalted', 5, 'o'], ['cucumber', 50, 'v']] },
    { id: 'rice-sayote-egg', n: 'Rice with ginisang sayote and egg strips', t: 'B', cost: 1, tags: ['lp'], i: [['rice_ck', 150, 's'], ['sayote', 100, 'v'], ['egg', 25, 'p'], ['garlic', 3, 'x'], ['oil', 6, 'o']] },

    // Lunch and dinner
    { id: 'tinola', n: 'Tinolang manok with sayote', t: 'M', cost: 1, fl: 120, i: [['rice_ck', 158, 's'], ['chicken_breast', 80, 'p'], ['sayote', 80, 'v'], ['ginger', 5, 'x'], ['onion', 10, 'x'], ['garlic', 3, 'x'], ['oil', 3, 'o']], note: 'No malunggay or sili leaves when potassium is limited.' },
    { id: 'adobo-manok', n: 'Dry chicken adobo with ginisang upo', t: 'M', cost: 1, i: [['rice_ck', 158, 's'], ['chicken_thigh', 90, 'p'], ['vinegar', 15, 'x'], ['garlic', 5, 'x'], ['toyo', 5, 'x'], ['upo', 80, 'v'], ['oil', 5, 'o']] },
    { id: 'steamed-tilapia-upo', n: 'Steamed tilapia with ginisang upo', t: 'M', cost: 2, i: [['rice_ck', 158, 's'], ['tilapia', 90, 'p'], ['ginger', 5, 'x'], ['upo', 100, 'v'], ['garlic', 3, 'x'], ['oil', 5, 'o']] },
    { id: 'inihaw-bangus', n: 'Grilled bangus with cucumber-tomato salad', t: 'M', cost: 2, i: [['rice_ck', 158, 's'], ['bangus', 90, 'p'], ['cucumber', 60, 'v'], ['tomato', 20, 'v'], ['calamansi', 5, 'x'], ['vinegar', 5, 'x'], ['oil', 3, 'o']] },
    { id: 'sayote-pork', n: 'Ginisang sayote with pork', t: 'M', cost: 2, i: [['rice_ck', 158, 's'], ['pork', 55, 'p'], ['sayote', 100, 'v'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['oil', 5, 'o']] },
    { id: 'nilaga-baboy', n: 'Pork nilaga with cabbage and sayote', t: 'M', cost: 2, fl: 150, i: [['rice_ck', 158, 's'], ['pork', 60, 'p'], ['cabbage', 60, 'v'], ['sayote', 60, 'v'], ['onion', 15, 'x']] },
    { id: 'inasal', n: 'Chicken inasal with cucumber', t: 'M', cost: 1, i: [['rice_ck', 158, 's'], ['chicken_thigh', 100, 'p'], ['calamansi', 10, 'x'], ['garlic', 5, 'x'], ['oil', 5, 'o'], ['cucumber', 60, 'v']] },
    { id: 'tokwa-pechay', n: 'Tokwa and pechay stir-fry', t: 'M', cost: 1, i: [['rice_ck', 158, 's'], ['tofu', 100, 'p'], ['pechay', 80, 'v'], ['garlic', 5, 'x'], ['oil', 7, 'o']] },
    { id: 'sitaw-pork', n: 'Ginisang sitaw with pork', t: 'M', cost: 2, i: [['rice_ck', 158, 's'], ['pork', 50, 'p'], ['sitaw', 80, 'v'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['oil', 5, 'o']] },
    { id: 'pesang-isda', n: 'Pesang isda (ginger fish soup) with pechay Baguio', t: 'M', cost: 2, fl: 150, i: [['rice_ck', 158, 's'], ['tilapia', 90, 'p'], ['napa', 60, 'v'], ['ginger', 10, 'x'], ['onion', 10, 'x'], ['oil', 3, 'o']] },
    { id: 'galunggong-upo', n: 'Fried galunggong with ginisang upo', t: 'M', cost: 1, i: [['rice_ck', 158, 's'], ['galunggong', 80, 'p'], ['upo', 80, 'v'], ['garlic', 3, 'x'], ['oil', 7, 'o']] },
    { id: 'paksiw-isda', n: 'Paksiw na galunggong with eggplant', t: 'M', cost: 1, i: [['rice_ck', 158, 's'], ['galunggong', 80, 'p'], ['vinegar', 30, 'x'], ['ginger', 5, 'x'], ['talong', 50, 'v'], ['oil', 5, 'o']] },
    { id: 'ampalaya-beef', n: 'Ginisang ampalaya with beef', t: 'M', cost: 3, i: [['rice_ck', 158, 's'], ['beef', 60, 'p'], ['ampalaya', 80, 'v'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['toyo', 3, 'x'], ['oil', 5, 'o']] },
    { id: 'bistek', n: 'Bistek Tagalog with onions (light on toyo)', t: 'M', cost: 3, i: [['rice_ck', 158, 's'], ['beef', 70, 'p'], ['onion', 40, 'v'], ['calamansi', 10, 'x'], ['toyo', 5, 'x'], ['oil', 5, 'o']] },
    { id: 'chicken-sopas', n: 'Chicken sopas without milk', t: 'M', cost: 1, fl: 250, i: [['spaghetti', 55, 's'], ['chicken_breast', 60, 'p'], ['cabbage', 40, 'v'], ['carrot', 20, 'v'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['oil', 3, 'o']] },
    { id: 'pancit-bihon', n: 'Pancit bihon with chicken and vegetables', t: 'M', cost: 1, i: [['bihon', 65, 's'], ['chicken_breast', 50, 'p'], ['cabbage', 50, 'v'], ['carrot', 20, 'v'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['toyo', 5, 'x'], ['oil', 7, 'o']] },
    { id: 'sinigang-isda', n: 'Sinigang na bangus with fresh tamarind (no mix)', t: 'M', cost: 2, fl: 150, i: [['rice_ck', 158, 's'], ['bangus', 80, 'p'], ['labanos', 40, 'v'], ['sitaw', 30, 'v'], ['tomato', 20, 'v'], ['tamarind', 10, 'x'], ['oil', 3, 'o']] },
    { id: 'tortang-talong', n: 'Tortang talong', t: 'M', cost: 1, i: [['rice_ck', 158, 's'], ['egg', 50, 'p'], ['talong', 100, 'v'], ['oil', 8, 'o']] },
    { id: 'ginger-chicken-cabbage', n: 'Steamed ginger chicken with cabbage', t: 'M', cost: 1, i: [['rice_ck', 158, 's'], ['chicken_breast', 80, 'p'], ['cabbage', 80, 'v'], ['ginger', 5, 'x'], ['garlic', 3, 'x'], ['oil', 4, 'o']] },
    { id: 'monggo', n: 'Ginisang monggo with tomato', t: 'M', cost: 1, fl: 100, i: [['rice_ck', 158, 's'], ['monggo_dry', 30, 'p'], ['tomato', 20, 'v'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['oil', 5, 'o']] },
    { id: 'sotanghon-guisado', n: 'Sotanghon guisado with vegetables', t: 'M', cost: 1, tags: ['lp'], i: [['sotanghon', 60, 's'], ['cabbage', 60, 'v'], ['carrot', 20, 'v'], ['sayote', 50, 'v'], ['egg', 15, 'p'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['oil', 10, 'o']] },
    { id: 'upo-sotanghon', n: 'Upo and sotanghon soup with egg ribbons', t: 'M', cost: 1, fl: 150, tags: ['lp'], i: [['rice_ck', 100, 's'], ['sotanghon', 30, 's'], ['upo', 120, 'v'], ['egg', 25, 'p'], ['garlic', 3, 'x'], ['oil', 6, 'o']] },
    { id: 'rice-sayote-tokwa', n: 'Rice with ginisang sayote and a little tokwa', t: 'M', cost: 1, tags: ['lp'], i: [['rice_ck', 158, 's'], ['sayote', 120, 'v'], ['tofu', 30, 'p'], ['tomato', 20, 'v'], ['garlic', 3, 'x'], ['oil', 7, 'o']] },
    { id: 'pancit-gulay', n: 'Pancit bihon with vegetables (no meat)', t: 'M', cost: 1, tags: ['lp'], i: [['bihon', 60, 's'], ['cabbage', 60, 'v'], ['carrot', 20, 'v'], ['sayote', 40, 'v'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['toyo', 3, 'x'], ['oil', 8, 'o']] },
    { id: 'rice-upo', n: 'Rice with ginisang upo and tomato', t: 'M', cost: 1, tags: ['lp'], i: [['rice_ck', 158, 's'], ['upo', 120, 'v'], ['tomato', 20, 'v'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['oil', 7, 'o']] },
    { id: 'ensaladang-talong', n: 'Rice with grilled eggplant salad', t: 'M', cost: 1, tags: ['lp'], i: [['rice_ck', 158, 's'], ['talong', 100, 'v'], ['tomato', 20, 'v'], ['onion', 10, 'x'], ['vinegar', 5, 'x'], ['oil', 5, 'o']] },
    { id: 'cassava-gulay', n: 'Boiled cassava with ginisang repolyo', t: 'M', cost: 1, tags: ['lp'], i: [['cassava', 150, 's'], ['cabbage', 100, 'v'], ['egg', 15, 'p'], ['garlic', 3, 'x'], ['oil', 8, 'o']] },

    // Snacks
    { id: 'apple', n: 'Apple', t: 'S', cost: 1, tags: ['lp'], i: [['apple', 130, 'f']] },
    { id: 'pinya', n: 'Pineapple chunks', t: 'S', cost: 1, tags: ['lp'], i: [['pineapple', 100, 'f']] },
    { id: 'pakwan', n: 'Watermelon', t: 'S', cost: 1, fl: 130, tags: ['lp'], i: [['watermelon', 150, 'f']] },
    { id: 'papaya', n: 'Ripe papaya', t: 'S', cost: 1, tags: ['lp'], i: [['papaya_ripe', 100, 'f']] },
    { id: 'ubas', n: 'Grapes', t: 'S', cost: 2, tags: ['lp'], i: [['grapes', 80, 'f']] },
    { id: 'singkamas', n: 'Singkamas sticks with calamansi', t: 'S', cost: 1, tags: ['lp'], i: [['singkamas', 120, 'v'], ['calamansi', 5, 'x']] },
    { id: 'mangga', n: 'Ripe mango slices', t: 'S', cost: 1, tags: ['lp'], i: [['mango', 80, 'f']] },
    { id: 'skyflakes', n: 'Crackers', t: 'S', cost: 1, tags: ['lp'], i: [['crackers', 25, 's']] },
    { id: 'pandesal-butter', n: 'Pandesal with unsalted butter', t: 'S', cost: 1, tags: ['lp'], i: [['pandesal', 30, 's'], ['butter_unsalted', 5, 'o']] },
    { id: 'sago-gulaman', n: 'Sago drink (light syrup)', t: 'S', cost: 1, fl: 200, tags: ['lp', 'sweet'], i: [['sago', 20, 's'], ['sugar', 10, 'x']] },
    { id: 'kamote-cue', n: 'Kamote cue', t: 'S', cost: 1, tags: ['lp', 'sweet'], i: [['kamote', 80, 's'], ['brown_sugar', 8, 'x'], ['oil', 4, 'o']] },
    { id: 'cassava-sugar', n: 'Boiled cassava', t: 'S', cost: 1, tags: ['lp'], i: [['cassava', 80, 's']] },

    // Protein snacks for dialysis days
    { id: 'ps-pandesal-egg', n: 'Pandesal with egg', t: 'PS', cost: 1, i: [['pandesal', 30, 's'], ['egg', 50, 'p']] },
    { id: 'ps-eggwhite-sandwich', n: 'Egg-white sandwich', t: 'PS', cost: 1, i: [['bread_white', 50, 's'], ['egg_white', 66, 'p'], ['cucumber', 20, 'v']] },
    { id: 'ps-chicken-sandwich', n: 'Chicken sandwich', t: 'PS', cost: 1, i: [['bread_white', 50, 's'], ['chicken_breast', 40, 'p'], ['cucumber', 20, 'v']] },
    { id: 'ps-egg-crackers', n: 'Boiled egg with crackers', t: 'PS', cost: 1, i: [['egg', 50, 'p'], ['crackers', 15, 's']] },
    { id: 'ps-tokwa-rice', n: 'Small rice with tokwa', t: 'PS', cost: 1, i: [['rice_ck', 80, 's'], ['tofu', 60, 'p'], ['vinegar', 5, 'x'], ['onion', 5, 'x']] },

    // Texture-modified diets only (txOnly: never offered on a regular diet, so regular weeks do not change)
    { id: 'kamote-mash', n: 'Mashed boiled kamote', t: 'S', cost: 1, txOnly: true, tags: ['lp'], i: [['kamote', 80, 's']] },
    { id: 'lugaw-snack', n: 'Small bowl of plain lugaw', t: 'S', cost: 1, txOnly: true, lugaw: true, fl: 120, tags: ['lp'], i: [['rice_ck', 80, 's'], ['ginger', 3, 'x']] },
    { id: 'ps-egg-custard', n: 'Steamed egg custard (no milk)', t: 'PS', cost: 1, txOnly: true, i: [['egg', 50, 'p'], ['rice_ck', 60, 's']] },
    { id: 'ps-eggwhite-lugaw', n: 'Lugaw with egg white', t: 'PS', cost: 1, txOnly: true, lugaw: true, fl: 120, i: [['rice_ck', 80, 's'], ['egg_white', 66, 'p'], ['ginger', 3, 'x']] }
  ];
  ['arroz-caldo', 'lugaw-itlog'].forEach(function (id) { D.filter(function (d) { return d.id === id; })[0].lugaw = true; });

  // ───────────────────────── Cuisines (Dec 13 2026) ─────────────────────────
  // William: "I have non-Filipino patients", then "also include regional Filipino cuisines".
  // Every dish has a cuisine (c). No c = Filipino (the original library, unchanged). '*' = fits
  // any cuisine (plain fruit, crackers, simple sandwiches). A regional Filipino cuisine adds its
  // own dishes to the Filipino ones and favors them; an international cuisine uses its own
  // dishes plus the '*' ones, and borrows Filipino dishes only when a slot would be empty after
  // the patient's allergies, texture and protein limits (shown as "Also fits" in the notes).
  // A 4th item field is the display name (e.g. toyo shown as "soy sauce", upo as "bottle gourd").
  // Role d = a fixed side or sauce that is shown and counted but not scaled or leached
  // (gata, dal, beans, hummus, yogurt sauce, bagoong).
  var CUISINES = {
    ph: { label: 'Filipino (all regions)', group: 'Filipino', porridge: 'lugaw', sauce: 'patis', starchEx: '½ cup rice or 1 pandesal', lpEx: 'low-protein rice or more sotanghon, sago and cassava', energyEx: 'oil, sago, sotanghon, cassava',
      cautions: [
        'Patis, toyo, bagoong and seasoning mixes (sinigang mix, bouillon cubes, MSG) carry most of the sodium: 1 tbsp of patis is about 1,400 mg.',
        'Dried and salted fish (tuyo, daing, tinapa), canned meats, hotdogs, tocino and longganisa are high in sodium; most processed meats also carry phosphate additives.',
        'Malunggay, saluyot, kalabasa, gabi, saba, langka, avocado and buko juice are high in potassium. Upo, sayote, pechay, cabbage and sitaw, leached, are the lighter choices.',
        'Never eat balimbing (star fruit) or kamias: both are very high in oxalate and can injure the kidneys, and star fruit is also toxic to the brain in kidney disease.'
      ] },
    tagalog: { label: 'Tagalog (Metro Manila, Southern Tagalog)', group: 'Filipino', base: 'ph',
      cautions: [
        'Sinigang mix, bouillon cubes and patis carry most of the sodium: sour the soup with fresh sampalok or calamansi.',
        'Batangas lomi, sinaing na tulingan, tapa and tocino are high in sodium.',
        'Bulalo and pares: the fatty beef broth adds fat and fluid. Eat the lean meat and vegetables and leave most of the broth.',
        'Kamias and balimbing, used in some pinangat and sinaing recipes, are very high in oxalate: never use them.'
      ] },
    ilocano: { label: 'Ilocano', group: 'Filipino', base: 'ph',
      cautions: [
        'Bagoong isda (monamon) is the main salt in pinakbet and dinengdeng: use ½ tsp for the whole pot, or add it after the patient\'s portion is served.',
        'Bagnet, Vigan longganisa and Ilocos empanada are high in sodium and fat; store-bought longganisa usually carries phosphate additives.',
        'Saluyot, malunggay and kalabasa in dinengdeng are high in potassium: use upo, patola, sitaw and talong, leached.',
        'Igado and pinapaitan (organ meats) are high in purines and phosphorus.'
      ] },
    kapampangan: { label: 'Kapampangan', group: 'Filipino', base: 'ph',
      cautions: [
        'Buro (fermented rice with fish or shrimp) is very salty: a teaspoon for flavor, not a side dish.',
        'Sisig, chicharon and tocino are high in sodium and fat: homemade chicken versions are used here.',
        'Kare-kare: the peanut sauce adds potassium and phosphorus and the bagoong adds sodium. Keep both small.',
        'Pindang and store-bought tocino carry curing salts and phosphate additives.'
      ] },
    bicolano: { label: 'Bicolano', group: 'Filipino', base: 'ph',
      cautions: [
        'Laing and pinangat use taro leaves (natong), which are very high in potassium (about 650 mg per 100 g raw): avoid them when potassium is limited.',
        'Gata (coconut milk) adds potassium, phosphorus and saturated fat: keep it to 2 to 3 tbsp per serving, as in the dishes shown.',
        'Kalabasa and gabi in ginataan dishes are high in potassium: small portions, leached.',
        'Dried fish and bagoong served with gata dishes add sodium.'
      ] },
    cebuano: { label: 'Cebuano / Visayan', group: 'Filipino', base: 'ph',
      cautions: [
        'Danggit, buwad (dried fish) and chorizo Bisaya are very high in sodium; dried fish is also high in phosphorus.',
        'Lechon: the skin and sauce carry most of the sodium and fat. A small piece of lean meat now and then is the safer choice.',
        'Utan Bisaya often uses alugbati, malunggay and kalabasa, which are high in potassium: use upo, okra and sitaw, leached.',
        'Puso (hanging rice) counts as rice in the portions shown.'
      ] },
    ilonggo: { label: 'Ilonggo (Hiligaynon)', group: 'Filipino', base: 'ph',
      cautions: [
        'Batchoy: the broth, chicharon topping and organ meats are high in sodium, purines and phosphorus. Use lean meat, eat half the broth and skip the chicharon.',
        'KBL (kadyos, baboy, langka): kadyos (pigeon peas) and langka are high in potassium, and kadyos in phosphorus. Avoid it when either is limited.',
        'Binakol uses buko juice as the broth, which is high in potassium: use plain water or home-made broth.',
        'Inasal: the chicken oil and soy-calamansi dip add sodium. Use calamansi alone or ½ tsp of soy sauce.'
      ] },
    waray: { label: 'Waray', group: 'Filipino', base: 'ph',
      cautions: [
        'Kinilaw uses raw fish: only very fresh fish from a trusted source, and never after a kidney transplant or on medicines that lower immunity.',
        'Binagol and moron (taro, cacao and coconut sweets) are high in potassium and sugar: a small piece on special days.',
        'Tinuom and sinanglay are good steamed choices; keep gata to 2 to 3 tbsp per serving.',
        'Bulad (dried fish) and salted shrimp add sodium.'
      ] },
    moro: { label: 'Mindanao Muslim (Maranao, Maguindanaon, Tausug), halal', group: 'Filipino', base: 'ph', halal: true,
      cautions: [
        'Palapa is often salted: use a teaspoon, and make it at home without added salt.',
        'Burnt coconut (tiyula itum), grated coconut and gata add potassium and phosphorus: keep to the small amounts shown.',
        'Durian and marang are high in potassium (durian is about 440 mg per 100 g).',
        'No pork (halal). During Ramadan, ask the care team how to split the meals between suhoor and iftar, especially on dialysis days.'
      ] },
    thai: { label: 'Thai', group: 'International', porridge: 'jok', sauce: 'fish', starchEx: '½ cup rice', lpEx: 'low-protein rice or more rice noodles and glass noodles', energyEx: 'oil, rice noodles, glass noodles',
      cautions: [
        'Nam pla (fish sauce), kapi (shrimp paste), oyster sauce, seasoning sauces and MSG carry most of the sodium: 1 tbsp of fish sauce is about 1,400 mg.',
        'Coconut-milk curries add potassium, phosphorus and saturated fat; nam prik, som tam with salted crab, and pickled vegetables add sodium.',
        'Tamarind paste, morning glory (pak boong), coconut water and durian are high in potassium.',
        'Never eat star fruit (ma fueang): it can be fatal in kidney disease.'
      ] },
    vietnamese: { label: 'Vietnamese', group: 'International', porridge: 'chao', sauce: 'fish', starchEx: '½ cup rice', lpEx: 'low-protein rice or more rice vermicelli and glass noodles', energyEx: 'oil, rice vermicelli, glass noodles',
      cautions: [
        'Nuoc mam (fish sauce), nuoc cham, mam tom (shrimp paste) and pho broth seasoning carry most of the sodium: dip lightly and drink only part of the broth.',
        'Pho, bun and canh soups add fluid: a large bowl can use much of the day\'s fluid allowance.',
        'Taro stem, avocado smoothies (sinh to bo), coconut water and bananas are high in potassium.',
        'Never use star fruit (khe), sometimes added to canh chua: it can be fatal in kidney disease. Dua chua (pickles), cha lua and lap xuong are high in sodium.'
      ] },
    chinese: { label: 'Chinese', group: 'International', porridge: 'congee', sauce: 'soy', starchEx: '½ cup rice', lpEx: 'low-protein rice or more rice noodles and glass noodles', energyEx: 'oil, rice noodles, glass noodles',
      cautions: [
        'Soy sauce, oyster sauce, hoisin, chili bean paste and MSG carry most of the sodium: 1 tbsp of soy sauce is about 880 mg.',
        'Preserved vegetables (zha cai), salted duck eggs, century eggs, fermented tofu and Chinese sausage (lap cheong) are very high in sodium.',
        'Long-simmered soups add fluid. Many herbal remedies are unsafe in kidney disease (some contain aristolochic acid): check every herbal product with the nephrologist.',
        'Never eat star fruit (yang tao): it can be fatal in kidney disease.'
      ] },
    japanese: { label: 'Japanese', group: 'International', porridge: 'okayu', sauce: 'soy', starchEx: '½ cup rice or 1 small onigiri', lpEx: 'low-protein rice', energyEx: 'oil, rice',
      cautions: [
        'Miso, soy sauce, dashi granules and tsukemono (pickles) carry most of the sodium: 1 tbsp of miso is about 630 mg. Miso soup once a day at most, half a bowl.',
        'Umeboshi, salted salmon, mentaiko and instant ramen are very high in sodium.',
        'Seaweed (kombu, wakame, hijiki) is high in potassium and iodine, and hijiki can contain inorganic arsenic: keep seaweed small.',
        'Natto and edamame are high in potassium and phosphorus; tofu is the lighter soy choice.'
      ] },
    korean: { label: 'Korean', group: 'International', porridge: 'juk', sauce: 'soy', starchEx: '½ cup rice', lpEx: 'low-protein rice or more dangmyeon (glass noodles)', energyEx: 'oil, rice, dangmyeon',
      cautions: [
        'Kimchi, jangajji (pickles), gochujang, doenjang and ganjang (soy sauce) carry most of the sodium: a few pieces of kimchi, rinsed, and season after serving.',
        'Guk, jjigae and tang (soups and stews) add sodium and fluid: eat the solids and leave most of the broth.',
        'Banchan add up: count every small dish, especially jeotgal (salted seafood) and seasoned seaweed.',
        'Spinach namul, potato, sweet potato and seaweed are high in potassium; bean sprouts, radish, zucchini and cabbage are lighter choices.'
      ] },
    indian: { label: 'Indian / South Asian', group: 'International', porridge: 'kanji', sauce: 'salt', starchEx: '½ cup rice or 1 chapati', lpEx: 'low-protein rice or more sabudana (sago)', energyEx: 'oil, ghee, rice, sabudana',
      cautions: [
        'Achar (pickles), papad, chutneys, namkeen and ready masala mixes are high in sodium.',
        'Dal, rajma, chana and other pulses are high in potassium and phosphorus: keep to the portions shown (about ¼ to ½ cup cooked).',
        'Aloo (potato), palak (spinach), tomato-heavy gravies, coconut water and dried fruit are high in potassium.',
        'Paneer, milk and curd add phosphorus (tofu stands in for paneer here). Ayurvedic and other herbal medicines can contain heavy metals: check each one with the nephrologist.'
      ] },
    western: { label: 'Western / American', group: 'International', porridge: 'rice porridge', sauce: 'salt', starchEx: '1 slice of bread or ½ cup rice', lpEx: 'low-protein bread or pasta', energyEx: 'oil, unsalted butter, white bread, pasta',
      cautions: [
        'Deli meats, bacon, ham, sausages, hot dogs, canned soups and frozen meals are high in sodium, and many carry phosphate additives (look for "phos" on the ingredient list).',
        'Cheese, milk and processed cheese are high in phosphorus; cola drinks carry phosphoric acid.',
        'Potatoes, tomatoes and tomato sauce, bananas, oranges, avocado and dried fruit are high in potassium.',
        'Restaurant and fast-food meals can carry a full day of sodium. "Lite salt" and salt substitutes are potassium chloride: avoid them.'
      ] },
    mediterranean: { label: 'Mediterranean', group: 'International', porridge: 'rice porridge', sauce: 'salt', starchEx: '1 slice of bread or ½ cup couscous', lpEx: 'low-protein bread or pasta', energyEx: 'olive oil, bread, pasta, couscous',
      cautions: [
        'Olives, feta, cured meats (prosciutto, salami), anchovies and capers are very high in sodium.',
        'Tomato sauce, legumes (chickpeas, lentils, beans), nuts and dried fruit are high in potassium; legumes and nuts are also high in phosphorus.',
        'Cheese (feta, halloumi, parmesan) is high in phosphorus and sodium: a little for flavor only.',
        'Olive oil, fish, white bread, pasta and most vegetables suit a kidney diet: olive oil is how the plan reaches the energy target.'
      ] },
    middle_eastern: { label: 'Middle Eastern, halal', group: 'International', halal: true, porridge: 'rice porridge', sauce: 'salt', starchEx: '½ pita or ½ cup rice', lpEx: 'low-protein bread or more rice', energyEx: 'olive oil, pita, rice, bulgur',
      cautions: [
        'Pickles (torshi, kabees), olives, white cheese and salted za\'atar mixes are high in sodium.',
        'Dates, dried apricots, figs and other dried fruit are very high in potassium.',
        'Hummus, tahini, falafel and lentil dishes add potassium and phosphorus: about 2 tbsp of hummus is a kidney-friendly portion.',
        'No pork (halal). During Ramadan, ask the care team how to split the meals between suhoor and iftar, especially on dialysis days.'
      ] },
    latin: { label: 'Latin American / Mexican', group: 'International', porridge: 'rice porridge', sauce: 'salt', starchEx: '1 corn tortilla or ½ cup rice', lpEx: 'low-protein bread or more rice and yuca', energyEx: 'oil, corn tortillas, rice, yuca',
      cautions: [
        'Beans, avocado and guacamole, plantains, tomatoes and tropical fruit juices are high in potassium; beans are also high in phosphorus.',
        'Canned beans, salsas, bouillon (consomé) powder, queso, chorizo and cured meats are high in sodium.',
        'Corn tortillas are a lower-sodium starch than flour tortillas.',
        'Cola and other dark sodas carry phosphoric acid; agua fresca with little sugar is a better drink, counted as fluid.'
      ] }
  };
  var CUISINE_ORDER = ['ph', 'tagalog', 'ilocano', 'kapampangan', 'bicolano', 'cebuano', 'ilonggo', 'waray', 'moro', 'chinese', 'japanese', 'korean', 'thai', 'vietnamese', 'indian', 'western', 'mediterranean', 'middle_eastern', 'latin'];
  function cuisineOf(id) {
    var c = CUISINES[id] || CUISINES.ph, o = {};
    var base = c.base ? CUISINES[c.base] : null;
    for (var k in (base || {})) o[k] = base[k];
    for (var k2 in c) o[k2] = c[k2];
    o.id = CUISINES[id] ? id : 'ph';
    o.cautionsAll = base ? c.cautions.concat(base.cautions.slice(-1)) : c.cautions; // regional + the star fruit / kamias warning
    return o;
  }

  // Dishes for the other cuisines. Same format as above; c = cuisine id, tx = highest texture level (see TXMAX).
  var CD = [
    // ── Tagalog ──
    { id: 'tag-pinangat-isda', c: 'tagalog', n: 'Pinangat na isda (fish simmered with tomato and calamansi, no kamias)', t: 'M', cost: 2, tx: 3, fl: 60, i: [['rice_ck', 158, 's'], ['tilapia', 90, 'p'], ['tomato', 50, 'v'], ['onion', 15, 'x'], ['ginger', 5, 'x'], ['calamansi', 5, 'x'], ['oil', 3, 'o']] },
    { id: 'tag-bulanglang', c: 'tagalog', n: 'Bulanglang (Batangas vegetable soup) with grilled fish', t: 'M', cost: 2, tx: 1, fl: 150, i: [['rice_ck', 158, 's'], ['tilapia', 70, 'p', 'fish (raw weight)'], ['upo', 60, 'v'], ['okra', 20, 'v'], ['sitaw', 30, 'v'], ['kalabasa', 20, 'v'], ['tomato', 20, 'v'], ['onion', 10, 'x'], ['oil', 2, 'o']], note: 'No malunggay or alugbati when potassium is limited.' },
    { id: 'tag-pancit-habhab', c: 'tagalog', n: 'Pancit habhab, lighter (miki with chicken and vegetables)', t: 'M', cost: 1, tx: 1, i: [['canton', 65, 's', 'dry miki noodles'], ['chicken_breast', 50, 'p'], ['cabbage', 50, 'v'], ['carrot', 20, 'v'], ['sayote', 30, 'v'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['toyo', 4, 'x'], ['vinegar', 5, 'x'], ['oil', 7, 'o']] },
    { id: 'tag-beef-tapa', c: 'tagalog', n: 'Homemade beef tapa with garlic rice and tomato', t: 'B', cost: 3, tx: 1, i: [['rice_ck', 150, 's'], ['beef', 50, 'p', 'lean beef (raw weight)'], ['garlic', 6, 'x'], ['vinegar', 8, 'x'], ['toyo', 3, 'x'], ['oil', 5, 'o'], ['tomato', 30, 'v']], note: 'Store-bought tapa is cured with salt and phosphates; marinate fresh beef in vinegar, garlic and pepper.' },

    // ── Ilocano ──
    { id: 'ilo-poqui', c: 'ilocano', n: 'Poqui-poqui (grilled eggplant with egg and tomato)', t: 'M', cost: 1, tx: 2, i: [['rice_ck', 158, 's'], ['talong', 120, 'v'], ['egg', 50, 'p'], ['tomato', 30, 'v'], ['onion', 15, 'x'], ['garlic', 3, 'x'], ['oil', 6, 'o']] },
    { id: 'ilo-poqui-b', c: 'ilocano', n: 'Poqui-poqui with rice (breakfast)', t: 'B', cost: 1, tx: 2, tags: ['lp'], i: [['rice_ck', 150, 's'], ['talong', 100, 'v'], ['egg', 25, 'p'], ['tomato', 30, 'v'], ['onion', 10, 'x'], ['oil', 6, 'o']] },
    { id: 'ilo-pinakbet', c: 'ilocano', n: 'Pinakbet with grilled fish (little bagoong)', t: 'M', cost: 2, tx: 1, i: [['rice_ck', 158, 's'], ['tilapia', 70, 'p', 'fish (raw weight)'], ['talong', 40, 'v'], ['ampalaya', 30, 'v'], ['sitaw', 30, 'v'], ['okra', 20, 'v'], ['kalabasa', 30, 'v'], ['tomato', 20, 'v'], ['bagoong_isda', 3, 'd', 'bagoong isda'], ['garlic', 3, 'x'], ['oil', 5, 'o']], note: 'Use ½ tsp bagoong for the whole pot, or add it after the patient\'s portion is served.' },
    { id: 'ilo-dinengdeng', c: 'ilocano', n: 'Dinengdeng (upo, patola, sitaw) with grilled fish', t: 'M', cost: 2, tx: 1, fl: 150, i: [['rice_ck', 158, 's'], ['tilapia', 70, 'p', 'fish (raw weight)'], ['upo', 60, 'v'], ['patola', 40, 'v'], ['sitaw', 30, 'v'], ['bagoong_isda', 3, 'd', 'bagoong isda'], ['onion', 10, 'x'], ['oil', 2, 'o']], note: 'No saluyot or malunggay when potassium is limited.' },
    { id: 'ilo-chicken-longganisa', c: 'ilocano', n: 'Homemade chicken longganisa (Vigan-style garlic) with garlic rice', t: 'B', cost: 1, tx: 2, i: [['rice_ck', 150, 's'], ['chicken_thigh', 60, 'p', 'ground chicken (raw weight)'], ['garlic', 6, 'x'], ['vinegar', 8, 'x'], ['oil', 5, 'o'], ['tomato', 30, 'v']], note: 'Store-bought Vigan longganisa is very salty and usually carries phosphate additives.' },

    // ── Kapampangan ──
    { id: 'kap-sisig-chicken', c: 'kapampangan', n: 'Chicken sisig, lighter (no mayonnaise or chicharon)', t: 'M', cost: 1, tx: 2, i: [['rice_ck', 158, 's'], ['chicken_thigh', 90, 'p'], ['onion', 30, 'v'], ['calamansi', 10, 'x'], ['chili', 2, 'x'], ['garlic', 3, 'x'], ['oil', 5, 'o']] },
    { id: 'kap-bringhe', c: 'kapampangan', n: 'Bringhe (rice with chicken, turmeric and a little gata)', t: 'M', cost: 1, tx: 1, i: [['rice_ck', 158, 's', 'cooked rice (malagkit in the original)'], ['chicken_breast', 70, 'p'], ['coconut_milk', 40, 'd', 'gata'], ['bell_pepper', 20, 'v'], ['spices_dried', 1, 'x'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['oil', 3, 'o']] },
    { id: 'kap-kare-kare', c: 'kapampangan', n: 'Kare-kare, lighter (lean beef, vegetables, little peanut sauce)', t: 'M', cost: 3, tx: 1, i: [['rice_ck', 158, 's'], ['beef', 60, 'p', 'lean beef (raw weight)'], ['pechay', 40, 'v'], ['sitaw', 30, 'v'], ['talong', 40, 'v'], ['peanut_butter', 10, 'd', 'peanut butter for the sauce'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['oil', 3, 'o']], note: 'Bagoong on the side: ½ tsp at most.' },
    { id: 'kap-chicken-tocino', c: 'kapampangan', n: 'Homemade chicken tocino with rice and tomato', t: 'B', cost: 1, tx: 2, tags: ['sweet'], i: [['rice_ck', 150, 's'], ['chicken_breast', 60, 'p'], ['sugar', 6, 'x'], ['garlic', 3, 'x'], ['oil', 5, 'o'], ['tomato', 30, 'v']], note: 'Store-bought tocino carries curing salts and phosphate additives.' },

    // ── Bicolano ──
    { id: 'bic-express', c: 'bicolano', n: 'Bicol express, lighter (lean pork, sitaw, a little gata)', t: 'M', cost: 2, tx: 1, i: [['rice_ck', 158, 's'], ['pork', 55, 'p'], ['sitaw', 50, 'v'], ['coconut_milk', 40, 'd', 'gata'], ['chili', 5, 'x'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['oil', 3, 'o']] },
    { id: 'bic-ginataang-isda', c: 'bicolano', n: 'Ginataang tilapia with pechay (light gata)', t: 'M', cost: 2, tx: 3, i: [['rice_ck', 158, 's'], ['tilapia', 90, 'p'], ['pechay', 50, 'v'], ['coconut_milk', 40, 'd', 'gata'], ['ginger', 5, 'x'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['oil', 2, 'o']] },
    { id: 'bic-sitaw-kalabasa', c: 'bicolano', n: 'Ginataang sitaw at kalabasa with tokwa', t: 'M', cost: 1, tx: 1, i: [['rice_ck', 158, 's'], ['tofu', 60, 'p'], ['sitaw', 50, 'v'], ['kalabasa', 40, 'v'], ['coconut_milk', 40, 'd', 'gata'], ['garlic', 3, 'x'], ['onion', 10, 'x'], ['oil', 2, 'o']] },
    { id: 'bic-ginataang-upo', c: 'bicolano', n: 'Ginataang upo with sili (a low-potassium stand-in for laing)', t: 'M', cost: 1, tx: 3, tags: ['lp'], i: [['rice_ck', 158, 's'], ['upo', 120, 'v'], ['coconut_milk', 30, 'd', 'gata'], ['egg', 15, 'p'], ['chili', 2, 'x'], ['garlic', 3, 'x'], ['oil', 4, 'o']] },

    // ── Cebuano / Visayan ──
    { id: 'ceb-sinugba', c: 'cebuano', n: 'Sinugbang isda with puso and cucumber', t: 'M', cost: 2, tx: 1, i: [['rice_ck', 158, 's', 'puso (cooked rice)'], ['tilapia', 90, 'p', 'fish (raw weight)'], ['cucumber', 60, 'v'], ['calamansi', 5, 'x'], ['vinegar', 5, 'x'], ['oil', 3, 'o']] },
    { id: 'ceb-tinolang-isda', c: 'cebuano', n: 'Tinolang isda (ginger fish soup with tomato and upo)', t: 'M', cost: 2, tx: 3, fl: 150, i: [['rice_ck', 158, 's'], ['tilapia', 90, 'p', 'fish (raw weight)'], ['upo', 70, 'v'], ['tomato', 30, 'v'], ['ginger', 10, 'x'], ['lemongrass', 5, 'x'], ['green_onion', 5, 'x'], ['oil', 2, 'o']], note: 'No malunggay leaves when potassium is limited.' },
    { id: 'ceb-humba', c: 'cebuano', n: 'Humba, lighter (lean pork, less soy) with ginisang upo', t: 'M', cost: 2, tx: 3, i: [['rice_ck', 158, 's'], ['pork', 60, 'p'], ['toyo', 5, 'x'], ['sugar', 4, 'x'], ['vinegar', 8, 'x'], ['garlic', 3, 'x'], ['upo', 80, 'v'], ['oil', 3, 'o']], note: 'No tausi (salted black beans) or pork fat.' },
    { id: 'ceb-utan-bisaya', c: 'cebuano', n: 'Utan Bisaya (upo, okra, sitaw) with grilled fish', t: 'M', cost: 2, tx: 1, fl: 150, i: [['rice_ck', 158, 's'], ['tilapia', 70, 'p', 'fish (raw weight)'], ['upo', 50, 'v'], ['okra', 30, 'v'], ['sitaw', 30, 'v'], ['tomato', 20, 'v'], ['onion', 10, 'x'], ['ginger', 5, 'x'], ['oil', 2, 'o']] },
    { id: 'vis-suman', c: ['cebuano', 'ilonggo', 'waray'], n: 'Plain suman (sticky rice cake), small', t: 'S', cost: 1, tx: 0, tags: ['lp', 'sweet'], i: [['rice_ck', 80, 's', 'suman (glutinous rice)'], ['coconut_milk', 15, 'd', 'gata'], ['sugar', 5, 'x']] },

    // ── Ilonggo ──
    { id: 'ilg-batchoy', c: 'ilonggo', n: 'La Paz batchoy, lighter (lean pork and chicken, no offal, half the broth)', t: 'M', cost: 1, tx: 1, fl: 150, i: [['canton', 55, 's', 'dry miki noodles'], ['pork', 30, 'p'], ['chicken_breast', 30, 'p'], ['napa', 40, 'v'], ['green_onion', 5, 'x'], ['garlic', 5, 'x'], ['oil', 5, 'o']], note: 'No chicharon crumbs or bouillon; drink only half the broth.' },
    { id: 'ilg-laswa', c: 'ilonggo', n: 'Laswa (vegetable soup) with grilled fish', t: 'M', cost: 2, tx: 1, fl: 150, i: [['rice_ck', 158, 's'], ['tilapia', 70, 'p', 'fish (raw weight)'], ['okra', 30, 'v'], ['upo', 50, 'v'], ['sitaw', 30, 'v'], ['kalabasa', 20, 'v'], ['onion', 10, 'x'], ['oil', 2, 'o']], note: 'No alugbati or saluyot when potassium is limited.' },
    { id: 'ilg-molo', c: 'ilonggo', n: 'Pancit molo (chicken dumpling soup)', t: 'M', cost: 1, tx: 1, fl: 200, i: [['wrappers', 40, 's', 'molo wrappers'], ['chicken_breast', 60, 'p', 'ground chicken (raw weight)'], ['carrot', 15, 'v'], ['napa', 40, 'v'], ['green_onion', 5, 'x'], ['garlic', 5, 'x'], ['onion', 10, 'x'], ['oil', 3, 'o']] },

    // ── Waray ──
    { id: 'war-tinuom', c: 'waray', n: 'Tinuom na manok (chicken steamed in banana leaves with ginger and tanglad)', t: 'M', cost: 1, tx: 3, fl: 100, i: [['rice_ck', 158, 's'], ['chicken_thigh', 90, 'p'], ['sayote', 60, 'v'], ['tomato', 20, 'v'], ['ginger', 8, 'x'], ['lemongrass', 5, 'x'], ['onion', 15, 'x'], ['oil', 2, 'o']] },
    { id: 'war-sinanglay', c: 'waray', n: 'Sinanglay na tilapia (wrapped in pechay, light gata)', t: 'M', cost: 2, tx: 3, i: [['rice_ck', 158, 's'], ['tilapia', 90, 'p'], ['pechay', 50, 'v'], ['coconut_milk', 40, 'd', 'gata'], ['tomato', 20, 'v'], ['ginger', 5, 'x'], ['onion', 10, 'x']] },
    { id: 'war-kinilaw', c: 'waray', n: 'Kinilaw na isda (fresh fish in vinegar) with cucumber', t: 'M', cost: 2, tx: 0, i: [['rice_ck', 158, 's'], ['tilapia', 80, 'p', 'very fresh fish (raw weight)'], ['cucumber', 60, 'v'], ['vinegar', 20, 'x'], ['ginger', 5, 'x'], ['onion', 15, 'x'], ['calamansi', 5, 'x'], ['oil', 4, 'o']], note: 'Raw fish: skip it after a kidney transplant or on medicines that lower immunity.' },

    // ── Mindanao Muslim (halal) ──
    { id: 'mor-pastil', c: 'moro', n: 'Pastil (rice in banana leaf with shredded chicken)', t: 'B', cost: 1, tx: 2, i: [['rice_ck', 150, 's'], ['chicken_breast', 60, 'p'], ['onion', 10, 'x'], ['garlic', 3, 'x'], ['oil', 5, 'o'], ['cucumber', 40, 'v']] },
    { id: 'mor-pastil-m', c: 'moro', n: 'Pastil with sayote on the side', t: 'M', cost: 1, tx: 2, i: [['rice_ck', 158, 's'], ['chicken_breast', 70, 'p'], ['sayote', 80, 'v'], ['onion', 10, 'x'], ['garlic', 3, 'x'], ['oil', 6, 'o']] },
    { id: 'mor-satti', c: 'moro', n: 'Satti, lighter (chicken skewers with ta\'mu rice, small portion of sauce)', t: 'M', cost: 1, tx: 1, i: [['rice_ck', 158, 's', 'ta\'mu (rice cakes)'], ['chicken_thigh', 90, 'p'], ['tomato', 20, 'v'], ['spices_dried', 2, 'x'], ['chili', 2, 'x'], ['onion', 10, 'x'], ['oil', 6, 'o']] },
    { id: 'mor-piaparan', c: 'moro', n: 'Piaparan a manok (chicken with grated coconut and turmeric)', t: 'M', cost: 1, tx: 2, i: [['rice_ck', 158, 's'], ['chicken_breast', 80, 'p'], ['coconut_meat', 15, 'd', 'grated coconut'], ['sayote', 60, 'v'], ['spices_dried', 1, 'x'], ['ginger', 5, 'x'], ['onion', 15, 'x'], ['chili', 2, 'x'], ['oil', 3, 'o']] },
    { id: 'mor-tiyula-itum', c: 'moro', n: 'Tiyula itum, lighter (lean beef soup with burnt coconut)', t: 'M', cost: 3, tx: 3, fl: 150, i: [['rice_ck', 158, 's'], ['beef', 60, 'p', 'lean beef (raw weight)'], ['coconut_meat', 10, 'd', 'burnt coconut (kirimpis)'], ['ginger', 5, 'x'], ['lemongrass', 5, 'x'], ['spices_dried', 1, 'x'], ['onion', 10, 'x'], ['oil', 2, 'o']] },
    { id: 'mor-rendang', c: 'moro', n: 'Beef rendang, lean and lighter on gata', t: 'M', cost: 3, tx: 3, i: [['rice_ck', 158, 's'], ['beef', 60, 'p', 'lean beef (raw weight)'], ['coconut_milk', 40, 'd', 'gata'], ['lemongrass', 5, 'x'], ['ginger', 5, 'x'], ['garlic', 3, 'x'], ['chili', 3, 'x'], ['spices_dried', 2, 'x'], ['oil', 3, 'o'], ['upo', 60, 'v']] },
    { id: 'mor-kiyuning-fish', c: 'moro', n: 'Grilled fish with kiyuning (turmeric rice) and cucumber', t: 'M', cost: 2, tx: 1, i: [['rice_ck', 158, 's', 'kiyuning (turmeric rice)'], ['tilapia', 90, 'p', 'fish (raw weight)'], ['cucumber', 50, 'v'], ['spices_dried', 1, 'x'], ['calamansi', 5, 'x'], ['oil', 5, 'o']] },

    // ── Chinese ──
    { id: 'cn-congee-egg', c: 'chinese', n: 'Rice congee with egg and scallion', t: 'B', cost: 1, tx: 3, lugaw: true, fl: 220, i: [['rice_ck', 130, 's'], ['egg', 50, 'p'], ['ginger', 5, 'x'], ['green_onion', 5, 'x'], ['oil', 3, 'o']] },
    { id: 'cn-congee-fish', c: 'chinese', n: 'Fish congee with ginger', t: 'B', cost: 2, tx: 3, lugaw: true, fl: 220, i: [['rice_ck', 130, 's'], ['tilapia', 50, 'p', 'white fish (raw weight)'], ['ginger', 5, 'x'], ['green_onion', 5, 'x'], ['oil', 3, 'o']] },
    { id: 'cn-tomato-egg', c: 'chinese', n: 'Tomato and egg stir-fry with rice', t: 'B', cost: 1, tx: 2, i: [['rice_ck', 150, 's'], ['egg', 50, 'p'], ['tomato', 60, 'v'], ['green_onion', 5, 'x'], ['oil', 5, 'o']] },
    { id: 'cn-noodle-soup', c: 'chinese', n: 'Noodle soup with chicken and bok choy', t: 'B', cost: 1, tx: 1, fl: 200, i: [['canton', 40, 's', 'dry egg noodles'], ['chicken_breast', 40, 'p'], ['pechay', 50, 'v', 'bok choy'], ['ginger', 3, 'x'], ['toyo', 3, 'x', 'soy sauce'], ['oil', 3, 'o']], note: 'Home-made broth, no bouillon; leave some of the soup.' },
    { id: 'cn-napa-egg-b', c: 'chinese', n: 'Rice with stir-fried napa cabbage and egg ribbons', t: 'B', cost: 1, tx: 3, tags: ['lp'], i: [['rice_ck', 150, 's'], ['napa', 100, 'v', 'napa cabbage'], ['egg', 25, 'p'], ['garlic', 3, 'x'], ['oil', 6, 'o']] },
    { id: 'cn-steamed-fish', c: 'chinese', n: 'Steamed fish with ginger and scallion, bok choy', t: 'M', cost: 2, tx: 3, i: [['rice_ck', 158, 's'], ['tilapia', 90, 'p', 'white fish (raw weight)'], ['ginger', 8, 'x'], ['green_onion', 8, 'x'], ['toyo', 5, 'x', 'soy sauce'], ['pechay', 80, 'v', 'bok choy'], ['oil', 5, 'o']] },
    { id: 'cn-chicken-broccoli', c: 'chinese', n: 'Chicken and broccoli stir-fry (light sauce)', t: 'M', cost: 1, tx: 1, i: [['rice_ck', 158, 's'], ['chicken_breast', 80, 'p'], ['broccoli', 70, 'v'], ['garlic', 3, 'x'], ['ginger', 3, 'x'], ['toyo', 4, 'x', 'soy sauce'], ['oil', 6, 'o']] },
    { id: 'cn-chicken-cabbage', c: 'chinese', n: 'Chicken and cabbage stir-fry', t: 'M', cost: 1, tx: 3, i: [['rice_ck', 158, 's'], ['chicken_thigh', 80, 'p'], ['cabbage', 90, 'v'], ['garlic', 3, 'x'], ['toyo', 3, 'x', 'soy sauce'], ['oil', 6, 'o']] },
    { id: 'cn-braised-tofu', c: 'chinese', n: 'Home-style braised tofu with a little minced pork (no chili bean paste)', t: 'M', cost: 1, tx: 3, i: [['rice_ck', 158, 's'], ['tofu', 90, 'p'], ['pork', 30, 'p', 'minced pork (raw weight)'], ['green_onion', 5, 'x'], ['garlic', 3, 'x'], ['ginger', 3, 'x'], ['toyo', 4, 'x', 'soy sauce'], ['oil', 6, 'o']] },
    { id: 'cn-beef-pepper', c: 'chinese', n: 'Beef with bell pepper and onion', t: 'M', cost: 3, tx: 1, i: [['rice_ck', 158, 's'], ['beef', 60, 'p', 'lean beef (raw weight)'], ['bell_pepper', 50, 'v'], ['onion', 30, 'v'], ['garlic', 3, 'x'], ['toyo', 4, 'x', 'soy sauce'], ['oil', 6, 'o']] },
    { id: 'cn-egg-foo-young', c: 'chinese', n: 'Egg foo young with bean sprouts', t: 'M', cost: 1, tx: 1, i: [['rice_ck', 158, 's'], ['egg', 75, 'p'], ['togue', 60, 'v', 'bean sprouts'], ['green_onion', 5, 'x'], ['oil', 8, 'o']] },
    { id: 'cn-lo-mein', c: 'chinese', n: 'Chicken lo mein with cabbage and carrots', t: 'M', cost: 1, tx: 1, i: [['canton', 65, 's', 'dry egg noodles'], ['chicken_breast', 50, 'p'], ['cabbage', 50, 'v'], ['carrot', 20, 'v'], ['garlic', 3, 'x'], ['toyo', 5, 'x', 'soy sauce'], ['oil', 7, 'o']] },
    { id: 'cn-winter-melon', c: 'chinese', n: 'Winter melon soup with pork slices', t: 'M', cost: 2, tx: 3, fl: 150, i: [['rice_ck', 158, 's'], ['pork', 50, 'p'], ['upo', 120, 'v', 'winter melon or bottle gourd'], ['ginger', 5, 'x'], ['oil', 3, 'o']] },
    { id: 'cn-veg-rice-noodles', c: 'chinese', n: 'Stir-fried rice noodles with vegetables', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['bihon', 60, 's', 'dry rice noodles'], ['cabbage', 60, 'v'], ['carrot', 20, 'v'], ['togue', 40, 'v', 'bean sprouts'], ['egg', 15, 'p'], ['garlic', 3, 'x'], ['toyo', 3, 'x', 'soy sauce'], ['oil', 9, 'o']] },
    { id: 'cn-napa-glass', c: 'chinese', n: 'Napa cabbage with glass noodles and rice', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['rice_ck', 100, 's'], ['sotanghon', 30, 's', 'dry glass noodles'], ['napa', 100, 'v', 'napa cabbage'], ['tofu', 20, 'p'], ['garlic', 3, 'x'], ['oil', 8, 'o']] },
    { id: 'cn-garlic-bokchoy', c: 'chinese', n: 'Rice with garlic bok choy and egg', t: 'M', cost: 1, tx: 3, tags: ['lp'], i: [['rice_ck', 158, 's'], ['pechay', 100, 'v', 'bok choy'], ['egg', 15, 'p'], ['garlic', 5, 'x'], ['oil', 7, 'o']] },
    { id: 'cn-ps-congee', c: 'chinese', n: 'Small bowl of congee with egg', t: 'PS', cost: 1, tx: 3, lugaw: true, fl: 150, i: [['rice_ck', 80, 's'], ['egg', 50, 'p'], ['ginger', 3, 'x']] },

    // ── Japanese ──
    { id: 'jp-tamago-rice', c: 'japanese', n: 'Rice with tamagoyaki and cucumber', t: 'B', cost: 1, tx: 1, i: [['rice_ck', 150, 's'], ['egg', 75, 'p'], ['oil', 3, 'o'], ['cucumber', 50, 'v']] },
    { id: 'jp-salmon-b', c: 'japanese', n: 'Grilled salmon with rice and cabbage ohitashi', t: 'B', cost: 3, tx: 1, i: [['rice_ck', 150, 's'], ['salmon', 50, 'p'], ['cabbage', 60, 'v'], ['toyo', 2, 'x', 'soy sauce'], ['oil', 2, 'o']] },
    { id: 'jp-okayu', c: 'japanese', n: 'Okayu (rice porridge) with egg', t: 'B', cost: 1, tx: 3, lugaw: true, fl: 220, i: [['rice_ck', 130, 's'], ['egg', 50, 'p'], ['green_onion', 5, 'x'], ['oil', 3, 'o']] },
    { id: 'jp-onigiri-b', c: 'japanese', n: 'Onigiri (rice balls) with cucumber sunomono', t: 'B', cost: 1, tx: 0, tags: ['lp'], i: [['rice_ck', 170, 's'], ['cucumber', 80, 'v'], ['vinegar', 10, 'x'], ['sesame_seeds', 2, 'x'], ['oil', 3, 'o']] },
    { id: 'jp-teriyaki', c: 'japanese', n: 'Chicken teriyaki (light sauce) with cabbage', t: 'M', cost: 1, tx: 1, i: [['rice_ck', 158, 's'], ['chicken_thigh', 90, 'p'], ['toyo', 6, 'x', 'soy sauce'], ['sugar', 3, 'x'], ['ginger', 3, 'x'], ['cabbage', 80, 'v'], ['oil', 5, 'o']] },
    { id: 'jp-oyakodon', c: 'japanese', n: 'Oyakodon (chicken and egg rice bowl)', t: 'M', cost: 1, tx: 3, i: [['rice_ck', 158, 's'], ['chicken_breast', 50, 'p'], ['egg', 50, 'p'], ['onion', 40, 'v'], ['toyo', 5, 'x', 'soy sauce'], ['sugar', 2, 'x'], ['oil', 3, 'o']], note: 'Simmer in water with a little soy sauce, not instant dashi granules.' },
    { id: 'jp-salmon-daikon', c: 'japanese', n: 'Grilled salmon with daikon and rice', t: 'M', cost: 3, tx: 1, i: [['rice_ck', 158, 's'], ['salmon', 70, 'p'], ['labanos', 60, 'v', 'daikon'], ['toyo', 2, 'x', 'soy sauce'], ['oil', 2, 'o']] },
    { id: 'jp-tofu-steak', c: 'japanese', n: 'Tofu steak with ginger-soy and green beans', t: 'M', cost: 1, tx: 1, i: [['rice_ck', 158, 's'], ['tofu', 110, 'p'], ['baguio_beans', 70, 'v', 'green beans'], ['ginger', 3, 'x'], ['toyo', 4, 'x', 'soy sauce'], ['oil', 7, 'o']] },
    { id: 'jp-shogayaki', c: 'japanese', n: 'Shogayaki (ginger pork) with cabbage', t: 'M', cost: 2, tx: 1, i: [['rice_ck', 158, 's'], ['pork', 60, 'p'], ['ginger', 8, 'x'], ['toyo', 5, 'x', 'soy sauce'], ['onion', 20, 'v'], ['cabbage', 70, 'v'], ['oil', 5, 'o']] },
    { id: 'jp-soba', c: 'japanese', n: 'Warm soba with chicken and napa cabbage', t: 'M', cost: 1, tx: 1, fl: 150, i: [['soba_ck', 200, 's', 'cooked soba'], ['chicken_breast', 50, 'p'], ['napa', 50, 'v', 'napa cabbage'], ['green_onion', 10, 'x'], ['toyo', 5, 'x', 'soy sauce'], ['oil', 3, 'o']], note: 'Drink only part of the broth.' },
    { id: 'jp-nabe', c: 'japanese', n: 'Chicken and napa nabe (hot pot) with rice', t: 'M', cost: 1, tx: 3, fl: 150, i: [['rice_ck', 158, 's'], ['chicken_thigh', 70, 'p'], ['tofu', 40, 'p'], ['napa', 80, 'v', 'napa cabbage'], ['mushroom', 20, 'v'], ['ginger', 3, 'x'], ['toyo', 4, 'x', 'soy sauce'], ['oil', 2, 'o']], note: 'Eat the solids; leave most of the broth.' },
    { id: 'jp-nitsuke', c: 'japanese', n: 'Nitsuke (simmered white fish) with daikon', t: 'M', cost: 2, tx: 3, i: [['rice_ck', 158, 's'], ['tilapia', 90, 'p', 'white fish (raw weight)'], ['labanos', 60, 'v', 'daikon'], ['ginger', 5, 'x'], ['toyo', 6, 'x', 'soy sauce'], ['sugar', 3, 'x'], ['oil', 2, 'o']] },
    { id: 'jp-yasai-itame', c: 'japanese', n: 'Rice with yasai itame (stir-fried vegetables)', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['rice_ck', 158, 's'], ['cabbage', 70, 'v'], ['togue', 40, 'v', 'bean sprouts'], ['carrot', 20, 'v'], ['egg', 15, 'p'], ['toyo', 3, 'x', 'soy sauce'], ['oil', 9, 'o']] },
    { id: 'jp-soba-daikon', c: 'japanese', n: 'Soba with grated daikon and stir-fried cabbage', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['soba_ck', 220, 's', 'cooked soba'], ['labanos', 40, 'v', 'daikon'], ['cabbage', 60, 'v'], ['green_onion', 5, 'x'], ['toyo', 5, 'x', 'soy sauce'], ['oil', 6, 'o']] },
    { id: 'jp-onigiri-s', c: 'japanese', n: 'Small onigiri (rice ball)', t: 'S', cost: 1, tx: 0, tags: ['lp'], i: [['rice_ck', 90, 's'], ['sesame_seeds', 1, 'x']] },
    { id: 'jp-ps-onigiri-egg', c: 'japanese', n: 'Small onigiri with tamagoyaki', t: 'PS', cost: 1, tx: 0, i: [['rice_ck', 80, 's'], ['egg', 50, 'p']] },

    // ── Korean ──
    { id: 'kr-juk', c: 'korean', n: 'Dak-juk (chicken rice porridge)', t: 'B', cost: 1, tx: 3, lugaw: true, fl: 220, i: [['rice_ck', 130, 's'], ['chicken_breast', 50, 'p'], ['green_onion', 5, 'x'], ['garlic', 3, 'x'], ['oil', 3, 'o', 'sesame oil']] },
    { id: 'kr-gyeranjjim', c: 'korean', n: 'Gyeran-jjim (steamed egg) with rice and cucumber', t: 'B', cost: 1, tx: 2, fl: 40, i: [['rice_ck', 150, 's'], ['egg', 75, 'p'], ['green_onion', 5, 'x'], ['cucumber', 50, 'v'], ['oil', 3, 'o', 'sesame oil']] },
    { id: 'kr-toast', c: 'korean', n: 'Korean street toast (egg and cabbage)', t: 'B', cost: 1, tx: 0, i: [['bread_white', 56, 's'], ['egg', 50, 'p'], ['cabbage', 40, 'v'], ['butter_unsalted', 5, 'o']] },
    { id: 'kr-sprouts-rice', c: 'korean', n: 'Rice with kongnamul (bean sprout namul) and egg', t: 'B', cost: 1, tx: 1, tags: ['lp'], i: [['rice_ck', 150, 's'], ['togue', 80, 'v', 'bean sprouts'], ['egg', 25, 'p'], ['garlic', 3, 'x'], ['oil', 6, 'o', 'sesame oil'], ['sesame_seeds', 2, 'x']] },
    { id: 'kr-bulgogi', c: 'korean', n: 'Bulgogi (light marinade) with lettuce wraps', t: 'M', cost: 3, tx: 1, i: [['rice_ck', 158, 's'], ['beef', 70, 'p', 'lean beef (raw weight)'], ['onion', 30, 'v'], ['lettuce', 40, 'v'], ['toyo', 6, 'x', 'soy sauce'], ['sugar', 3, 'x'], ['garlic', 5, 'x'], ['oil', 5, 'o', 'sesame oil']], note: 'No ssamjang, or ½ tsp at most.' },
    { id: 'kr-dak-bulgogi', c: 'korean', n: 'Chicken bulgogi with cabbage', t: 'M', cost: 1, tx: 1, i: [['rice_ck', 158, 's'], ['chicken_thigh', 90, 'p'], ['cabbage', 70, 'v'], ['toyo', 5, 'x', 'soy sauce'], ['garlic', 5, 'x'], ['ginger', 3, 'x'], ['oil', 5, 'o', 'sesame oil']] },
    { id: 'kr-bibimbap', c: 'korean', n: 'Bibimbap with namul and egg (little gochujang)', t: 'M', cost: 1, tx: 1, i: [['rice_ck', 158, 's'], ['egg', 50, 'p'], ['tofu', 40, 'p'], ['togue', 40, 'v', 'bean sprouts'], ['carrot', 20, 'v'], ['zucchini', 40, 'v'], ['garlic', 3, 'x'], ['oil', 6, 'o', 'sesame oil'], ['sesame_seeds', 2, 'x']], note: 'Gochujang: ½ tsp at most. No spinach namul when potassium is limited.' },
    { id: 'kr-dubu-jorim', c: 'korean', n: 'Dubu-jorim (braised tofu) with zucchini', t: 'M', cost: 1, tx: 3, i: [['rice_ck', 158, 's'], ['tofu', 120, 'p'], ['zucchini', 60, 'v'], ['toyo', 5, 'x', 'soy sauce'], ['garlic', 3, 'x'], ['green_onion', 5, 'x'], ['oil', 6, 'o']] },
    { id: 'kr-godeungeo', c: 'korean', n: 'Godeungeo-gui (grilled mackerel) with radish salad', t: 'M', cost: 2, tx: 0, i: [['rice_ck', 158, 's'], ['mackerel', 80, 'p'], ['labanos', 60, 'v', 'Korean radish'], ['vinegar', 5, 'x'], ['oil', 3, 'o']], note: 'Fresh mackerel, not the salted kind.' },
    { id: 'kr-japchae', c: 'korean', n: 'Japchae (glass noodles) with beef and vegetables', t: 'M', cost: 3, tx: 1, i: [['sotanghon', 60, 's', 'dry dangmyeon (glass noodles)'], ['beef', 40, 'p', 'lean beef (raw weight)'], ['carrot', 20, 'v'], ['onion', 20, 'v'], ['pechay', 40, 'v', 'bok choy'], ['mushroom', 20, 'v'], ['toyo', 6, 'x', 'soy sauce'], ['sugar', 3, 'x'], ['oil', 9, 'o', 'sesame oil'], ['sesame_seeds', 2, 'x']] },
    { id: 'kr-japchae-veg', c: 'korean', n: 'Vegetable japchae', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['sotanghon', 60, 's', 'dry dangmyeon (glass noodles)'], ['carrot', 20, 'v'], ['onion', 20, 'v'], ['pechay', 40, 'v', 'bok choy'], ['mushroom', 20, 'v'], ['egg', 15, 'p'], ['toyo', 4, 'x', 'soy sauce'], ['oil', 10, 'o', 'sesame oil']] },
    { id: 'kr-baeksuk', c: 'korean', n: 'Dak-baeksuk (garlic chicken soup) with rice', t: 'M', cost: 1, tx: 3, fl: 200, i: [['rice_ck', 158, 's'], ['chicken_breast', 80, 'p'], ['garlic', 8, 'x'], ['ginger', 5, 'x'], ['green_onion', 8, 'x'], ['oil', 2, 'o']], note: 'No salt at the table; leave most of the broth.' },
    { id: 'kr-musaengchae', c: 'korean', n: 'Rice with musaengchae (radish salad) and egg strips', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['rice_ck', 158, 's'], ['labanos', 80, 'v', 'Korean radish'], ['vinegar', 5, 'x'], ['egg', 15, 'p'], ['oil', 6, 'o', 'sesame oil']] },
    { id: 'kr-hobak-pork', c: 'korean', n: 'Hobak-bokkeum (zucchini) with pork', t: 'M', cost: 2, tx: 3, i: [['rice_ck', 158, 's'], ['pork', 55, 'p'], ['zucchini', 90, 'v'], ['garlic', 3, 'x'], ['green_onion', 5, 'x'], ['oil', 5, 'o']] },
    { id: 'kr-ps-jumeokbap', c: 'korean', n: 'Jumeokbap (rice ball) with egg', t: 'PS', cost: 1, tx: 0, i: [['rice_ck', 80, 's'], ['egg', 50, 'p'], ['sesame_seeds', 1, 'x']] },

    // ── Thai ──
    { id: 'th-jok', c: 'thai', n: 'Jok (rice porridge) with chicken and ginger', t: 'B', cost: 1, tx: 3, lugaw: true, fl: 220, i: [['rice_ck', 130, 's'], ['chicken_breast', 50, 'p'], ['ginger', 5, 'x'], ['green_onion', 5, 'x'], ['oil', 3, 'o']] },
    { id: 'th-khao-tom', c: 'thai', n: 'Khao tom (rice soup) with fish', t: 'B', cost: 2, tx: 3, lugaw: true, fl: 220, i: [['rice_ck', 130, 's'], ['tilapia', 50, 'p', 'white fish (raw weight)'], ['garlic', 3, 'x'], ['herbs_fresh', 2, 'x'], ['oil', 4, 'o']] },
    { id: 'th-kai-jiao', c: 'thai', n: 'Kai jiao (Thai omelet) with rice and cucumber', t: 'B', cost: 1, tx: 1, i: [['rice_ck', 150, 's'], ['egg', 75, 'p'], ['patis', 2, 'x', 'fish sauce'], ['cucumber', 50, 'v'], ['oil', 6, 'o']] },
    { id: 'th-jok-plain', c: 'thai', n: 'Plain jok with ginger and fried garlic', t: 'B', cost: 1, tx: 3, lugaw: true, fl: 220, tags: ['lp'], i: [['rice_ck', 150, 's'], ['ginger', 5, 'x'], ['garlic', 5, 'x'], ['oil', 6, 'o']] },
    { id: 'th-krapow', c: 'thai', n: 'Gai pad krapow (holy basil chicken, light sauce) with rice and cucumber', t: 'M', cost: 1, tx: 2, i: [['rice_ck', 158, 's'], ['chicken_thigh', 90, 'p', 'minced chicken (raw weight)'], ['herbs_fresh', 3, 'x'], ['garlic', 5, 'x'], ['chili', 2, 'x'], ['patis', 3, 'x', 'fish sauce'], ['cucumber', 50, 'v'], ['oil', 6, 'o']], note: 'Fish sauce and oyster sauce ½ tsp each at most.' },
    { id: 'th-gaeng-jued', c: 'thai', n: 'Gaeng jued (clear soup) with tofu, napa cabbage and minced pork', t: 'M', cost: 1, tx: 3, fl: 150, i: [['rice_ck', 158, 's'], ['tofu', 60, 'p'], ['pork', 30, 'p', 'minced pork (raw weight)'], ['napa', 80, 'v', 'napa cabbage'], ['garlic', 3, 'x'], ['green_onion', 5, 'x'], ['oil', 3, 'o']] },
    { id: 'th-pla-neung', c: 'thai', n: 'Pla neung manao (steamed fish with lime and garlic) with rice', t: 'M', cost: 2, tx: 3, i: [['rice_ck', 158, 's'], ['tilapia', 90, 'p', 'white fish (raw weight)'], ['calamansi', 10, 'x', 'lime juice'], ['garlic', 5, 'x'], ['chili', 2, 'x'], ['patis', 3, 'x', 'fish sauce'], ['cabbage', 70, 'v'], ['oil', 4, 'o']] },
    { id: 'th-pad-thai', c: 'thai', n: 'Pad thai, lighter (rice noodles, egg, tofu, bean sprouts; no peanuts)', t: 'M', cost: 1, tx: 1, i: [['bihon', 70, 's', 'dry rice noodles'], ['egg', 50, 'p'], ['tofu', 40, 'p'], ['togue', 50, 'v', 'bean sprouts'], ['green_onion', 5, 'x'], ['tamarind', 5, 'x'], ['patis', 3, 'x', 'fish sauce'], ['sugar', 3, 'x'], ['oil', 9, 'o']] },
    { id: 'th-green-curry', c: 'thai', n: 'Green curry, lighter (chicken, eggplant, a little coconut milk) with rice', t: 'M', cost: 1, tx: 3, i: [['rice_ck', 158, 's'], ['chicken_breast', 80, 'p'], ['talong', 60, 'v', 'eggplant'], ['coconut_milk', 40, 'd', 'coconut milk'], ['herbs_fresh', 2, 'x'], ['patis', 2, 'x', 'fish sauce'], ['oil', 3, 'o']], note: 'Use 1 tsp curry paste: store-bought pastes are salty.' },
    { id: 'th-gai-yang', c: 'thai', n: 'Gai yang (grilled chicken) with rice and cucumber', t: 'M', cost: 1, tx: 1, i: [['rice_ck', 158, 's'], ['chicken_thigh', 90, 'p'], ['garlic', 5, 'x'], ['lemongrass', 3, 'x'], ['cucumber', 60, 'v'], ['oil', 5, 'o']], note: 'Sweet chili sauce or jaew: 1 tsp at most.' },
    { id: 'th-pad-pak', c: 'thai', n: 'Pad pak (stir-fried cabbage and carrots) with rice and egg', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['rice_ck', 158, 's'], ['cabbage', 90, 'v'], ['carrot', 20, 'v'], ['egg', 15, 'p'], ['garlic', 5, 'x'], ['patis', 2, 'x', 'fish sauce'], ['oil', 9, 'o']] },
    { id: 'th-yum-woonsen', c: 'thai', n: 'Yum woon sen (glass noodle salad) with rice', t: 'M', cost: 1, tx: 0, tags: ['lp'], i: [['rice_ck', 100, 's'], ['sotanghon', 40, 's', 'dry glass noodles'], ['cucumber', 50, 'v'], ['tomato', 20, 'v'], ['onion', 10, 'x'], ['egg', 15, 'p'], ['calamansi', 8, 'x', 'lime juice'], ['oil', 8, 'o']] },
    { id: 'th-tofu-pad-pak', c: 'thai', n: 'Stir-fried tofu with cabbage and carrots (soy sauce, no fish sauce)', t: 'M', cost: 1, tx: 1, i: [['rice_ck', 158, 's'], ['tofu', 110, 'p'], ['cabbage', 70, 'v'], ['carrot', 20, 'v'], ['garlic', 5, 'x'], ['toyo', 4, 'x', 'soy sauce'], ['oil', 7, 'o']] },
    { id: 'th-jok-tofu', c: 'thai', n: 'Jok (rice porridge) with soft tofu and ginger', t: 'B', cost: 1, tx: 3, lugaw: true, fl: 220, i: [['rice_ck', 130, 's'], ['tofu', 70, 'p'], ['ginger', 5, 'x'], ['green_onion', 5, 'x'], ['oil', 3, 'o']] },
    { id: 'th-egg-tofu-curry', c: 'thai', n: 'Yellow curry with tofu and eggplant, light coconut milk, with rice', t: 'M', cost: 1, tx: 3, i: [['rice_ck', 158, 's'], ['tofu', 90, 'p'], ['talong', 60, 'v', 'eggplant'], ['coconut_milk', 40, 'd', 'coconut milk'], ['spices_dried', 1, 'x'], ['oil', 3, 'o']], note: 'Use 1 tsp curry paste: store-bought pastes are salty.' },
    { id: 'th-ps-jok', c: 'thai', n: 'Small jok with egg', t: 'PS', cost: 1, tx: 3, lugaw: true, fl: 150, i: [['rice_ck', 80, 's'], ['egg', 50, 'p'], ['ginger', 3, 'x']] },

    // ── Vietnamese ──
    { id: 'vn-pho-ga', c: 'vietnamese', n: 'Pho ga (chicken pho), half the broth', t: 'B', cost: 1, tx: 1, fl: 200, i: [['bihon', 50, 's', 'dry rice noodles'], ['chicken_breast', 50, 'p'], ['togue', 30, 'v', 'bean sprouts'], ['herbs_fresh', 3, 'x'], ['ginger', 3, 'x'], ['onion', 10, 'x'], ['calamansi', 5, 'x', 'lime juice']], note: 'Home-made broth, no bouillon; skip the hoisin and fish sauce at the table.' },
    { id: 'vn-chao-ga', c: 'vietnamese', n: 'Chao ga (chicken rice porridge)', t: 'B', cost: 1, tx: 3, lugaw: true, fl: 220, i: [['rice_ck', 130, 's'], ['chicken_breast', 50, 'p'], ['ginger', 5, 'x'], ['green_onion', 5, 'x'], ['oil', 3, 'o']] },
    { id: 'vn-banh-mi-trung', c: 'vietnamese', n: 'Banh mi trung (egg baguette) with cucumber', t: 'B', cost: 1, tx: 0, i: [['bread_white', 56, 's'], ['egg', 75, 'p'], ['cucumber', 40, 'v'], ['herbs_fresh', 2, 'x'], ['oil', 4, 'o']], note: 'No pate, cha lua or Maggi seasoning: they are high in sodium and phosphate additives.' },
    { id: 'vn-su-su', c: 'vietnamese', n: 'Rice with garlic stir-fried chayote and egg', t: 'B', cost: 1, tx: 3, tags: ['lp'], i: [['rice_ck', 150, 's'], ['sayote', 100, 'v', 'chayote (su su)'], ['egg', 15, 'p'], ['garlic', 5, 'x'], ['oil', 7, 'o']] },
    { id: 'vn-bun-thit-nuong', c: 'vietnamese', n: 'Bun thit nuong (grilled pork on rice vermicelli with salad)', t: 'M', cost: 2, tx: 0, i: [['bihon', 65, 's', 'dry rice vermicelli'], ['pork', 60, 'p'], ['lettuce', 40, 'v'], ['cucumber', 40, 'v'], ['herbs_fresh', 3, 'x'], ['patis', 4, 'x', 'fish sauce (nuoc cham)'], ['sugar', 3, 'x'], ['oil', 5, 'o']], note: 'Nuoc cham: 1 tbsp to dip, not poured over.' },
    { id: 'vn-com-ga', c: 'vietnamese', n: 'Com ga (chicken rice) with cucumber', t: 'M', cost: 1, tx: 2, i: [['rice_ck', 158, 's'], ['chicken_breast', 90, 'p'], ['ginger', 5, 'x'], ['cucumber', 50, 'v'], ['herbs_fresh', 2, 'x'], ['oil', 5, 'o']] },
    { id: 'vn-ca-kho', c: 'vietnamese', n: 'Ca kho, lighter (braised fish, little fish sauce) with rice and cabbage', t: 'M', cost: 2, tx: 3, i: [['rice_ck', 158, 's'], ['tilapia', 90, 'p', 'fish (raw weight)'], ['patis', 4, 'x', 'fish sauce'], ['sugar', 3, 'x'], ['garlic', 3, 'x'], ['cabbage', 70, 'v'], ['oil', 4, 'o']] },
    { id: 'vn-canh-chua', c: 'vietnamese', n: 'Canh chua, lighter (sour fish soup with tomato and bean sprouts; no star fruit or taro stem)', t: 'M', cost: 2, tx: 1, fl: 150, i: [['rice_ck', 158, 's'], ['tilapia', 80, 'p', 'fish (raw weight)'], ['tomato', 30, 'v'], ['togue', 30, 'v', 'bean sprouts'], ['pineapple', 30, 'f'], ['tamarind', 5, 'x'], ['herbs_fresh', 2, 'x'], ['oil', 3, 'o']] },
    { id: 'vn-ga-xao-sa', c: 'vietnamese', n: 'Ga xao sa ot (lemongrass chili chicken) with rice', t: 'M', cost: 1, tx: 1, i: [['rice_ck', 158, 's'], ['chicken_thigh', 90, 'p'], ['lemongrass', 5, 'x'], ['chili', 2, 'x'], ['onion', 20, 'v'], ['patis', 3, 'x', 'fish sauce'], ['oil', 6, 'o'], ['cabbage', 50, 'v']] },
    { id: 'vn-dau-hu-sot-ca', c: 'vietnamese', n: 'Dau hu sot ca (tofu in light tomato sauce) with rice', t: 'M', cost: 1, tx: 3, i: [['rice_ck', 158, 's'], ['tofu', 120, 'p'], ['tomato', 50, 'v'], ['green_onion', 5, 'x'], ['patis', 2, 'x', 'fish sauce'], ['oil', 7, 'o']] },
    { id: 'vn-bo-luc-lac', c: 'vietnamese', n: 'Bo luc lac (shaking beef) with lettuce and rice', t: 'M', cost: 3, tx: 1, i: [['rice_ck', 158, 's'], ['beef', 70, 'p', 'lean beef (raw weight)'], ['onion', 30, 'v'], ['lettuce', 40, 'v'], ['garlic', 5, 'x'], ['toyo', 4, 'x', 'soy sauce'], ['oil', 6, 'o']] },
    { id: 'vn-bun-chay', c: 'vietnamese', n: 'Bun chay (rice vermicelli with vegetables and a little tofu)', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['bihon', 65, 's', 'dry rice vermicelli'], ['lettuce', 40, 'v'], ['cucumber', 40, 'v'], ['carrot', 20, 'v'], ['tofu', 25, 'p'], ['herbs_fresh', 3, 'x'], ['oil', 9, 'o']] },
    { id: 'vn-mien-xao', c: 'vietnamese', n: 'Mien xao (stir-fried glass noodles with cabbage)', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['sotanghon', 60, 's', 'dry glass noodles (mien)'], ['cabbage', 70, 'v'], ['carrot', 20, 'v'], ['egg', 15, 'p'], ['garlic', 3, 'x'], ['oil', 10, 'o']] },
    { id: 'vn-ps-com-ga', c: 'vietnamese', n: 'Small chicken rice', t: 'PS', cost: 1, tx: 2, i: [['rice_ck', 80, 's'], ['chicken_breast', 40, 'p'], ['ginger', 3, 'x']] },

    // ── Indian / South Asian ──
    { id: 'in-upma-egg', c: 'indian', n: 'Vegetable upma with a boiled egg', t: 'B', cost: 1, tx: 1, i: [['semolina', 45, 's', 'dry semolina (rava)'], ['carrot', 20, 'v'], ['baguio_beans', 20, 'v', 'green beans'], ['onion', 15, 'x'], ['egg', 50, 'p'], ['oil', 6, 'o']] },
    { id: 'in-upma', c: 'indian', n: 'Vegetable upma', t: 'B', cost: 1, tx: 1, tags: ['lp'], i: [['semolina', 50, 's', 'dry semolina (rava)'], ['carrot', 20, 'v'], ['baguio_beans', 20, 'v', 'green beans'], ['onion', 15, 'x'], ['oil', 7, 'o']] },
    { id: 'in-egg-bhurji', c: 'indian', n: 'Egg bhurji with chapati', t: 'B', cost: 1, tx: 0, i: [['chapati', 80, 's'], ['egg', 75, 'p'], ['onion', 20, 'x'], ['tomato', 30, 'v'], ['chili', 2, 'x'], ['spices_dried', 1, 'x'], ['oil', 5, 'o']] },
    { id: 'in-curd-rice', c: 'indian', n: 'Curd rice with cucumber', t: 'B', cost: 1, tx: 3, i: [['rice_ck', 150, 's'], ['yogurt', 80, 'p', 'plain curd (yogurt)'], ['cucumber', 40, 'v'], ['ginger', 3, 'x'], ['oil', 3, 'o', 'oil for tempering']] },
    { id: 'in-chicken-curry', c: 'indian', n: 'Home-style chicken curry (light on tomato) with rice', t: 'M', cost: 1, tx: 3, i: [['rice_ck', 158, 's'], ['chicken_thigh', 90, 'p'], ['onion', 30, 'v'], ['tomato', 30, 'v'], ['garlic', 3, 'x'], ['ginger', 3, 'x'], ['spices_dried', 2, 'x'], ['oil', 7, 'o']], note: 'No coconut milk or cream; spices are fine.' },
    { id: 'in-tandoori', c: 'indian', n: 'Tandoori-style chicken with chapati and cucumber', t: 'M', cost: 1, tx: 0, i: [['chapati', 80, 's'], ['chicken_breast', 90, 'p'], ['yogurt', 20, 'd', 'yogurt marinade'], ['cucumber', 60, 'v'], ['spices_dried', 2, 'x'], ['lemon', 5, 'x'], ['oil', 4, 'o']] },
    { id: 'in-fish-curry', c: 'indian', n: 'Fish curry with a little coconut milk, with rice', t: 'M', cost: 2, tx: 3, i: [['rice_ck', 158, 's'], ['tilapia', 90, 'p', 'fish (raw weight)'], ['coconut_milk', 40, 'd', 'coconut milk'], ['onion', 20, 'v'], ['tomato', 20, 'v'], ['ginger', 3, 'x'], ['garlic', 3, 'x'], ['tamarind', 5, 'x'], ['spices_dried', 2, 'x'], ['oil', 4, 'o']] },
    { id: 'in-dal-rice', c: 'indian', n: 'Dal with rice and cabbage poriyal', t: 'M', cost: 1, tx: 3, i: [['rice_ck', 158, 's'], ['lentils_ck', 80, 'p', 'cooked dal'], ['cabbage', 70, 'v'], ['tomato', 20, 'v'], ['onion', 10, 'x'], ['garlic', 3, 'x'], ['spices_dried', 1, 'x'], ['oil', 7, 'o']], note: 'Dal is high in potassium and phosphorus: keep to the portion shown.' },
    { id: 'in-egg-curry', c: 'indian', n: 'Egg curry with rice', t: 'M', cost: 1, tx: 3, i: [['rice_ck', 158, 's'], ['egg', 75, 'p'], ['onion', 30, 'v'], ['tomato', 30, 'v'], ['garlic', 3, 'x'], ['ginger', 3, 'x'], ['spices_dried', 2, 'x'], ['oil', 7, 'o']] },
    { id: 'in-lamb-curry', c: 'indian', n: 'Lean mutton or lamb curry with rice', t: 'M', cost: 3, tx: 3, i: [['rice_ck', 158, 's'], ['lamb', 70, 'p'], ['onion', 30, 'v'], ['tomato', 20, 'v'], ['garlic', 3, 'x'], ['ginger', 3, 'x'], ['spices_dried', 2, 'x'], ['oil', 6, 'o']] },
    { id: 'in-tofu-capsicum', c: 'indian', n: 'Tofu and capsicum masala with chapati', t: 'M', cost: 1, tx: 0, i: [['chapati', 80, 's'], ['tofu', 100, 'p', 'tofu (in place of paneer)'], ['bell_pepper', 50, 'v', 'capsicum'], ['onion', 20, 'v'], ['tomato', 20, 'v'], ['spices_dried', 2, 'x'], ['oil', 7, 'o']], note: 'Ask the dietitian before using paneer: it is higher in phosphorus and saturated fat.' },
    { id: 'in-lauki', c: 'indian', n: 'Lauki (bottle gourd) sabzi with chapati', t: 'M', cost: 1, tx: 0, tags: ['lp'], i: [['chapati', 80, 's'], ['upo', 150, 'v', 'lauki (bottle gourd)'], ['tomato', 20, 'v'], ['onion', 15, 'x'], ['spices_dried', 1, 'x'], ['oil', 8, 'o']] },
    { id: 'in-poriyal', c: 'indian', n: 'Rice with cabbage poriyal and a little dal', t: 'M', cost: 1, tx: 3, tags: ['lp'], i: [['rice_ck', 158, 's'], ['cabbage', 120, 'v'], ['lentils_ck', 20, 'd', 'cooked dal'], ['spices_dried', 1, 'x'], ['oil', 8, 'o']] },
    { id: 'in-bhindi', c: 'indian', n: 'Bhindi (okra) sabzi with rice', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['rice_ck', 158, 's'], ['okra', 100, 'v', 'bhindi (okra)'], ['onion', 15, 'x'], ['spices_dried', 1, 'x'], ['oil', 8, 'o']] },
    { id: 'in-chapati-ghee', c: 'indian', n: 'Chapati with a little ghee', t: 'S', cost: 1, tx: 0, tags: ['lp'], i: [['chapati', 40, 's'], ['ghee', 4, 'o']] },
    { id: 'in-ps-egg-chapati', c: 'indian', n: 'Chapati with a boiled egg', t: 'PS', cost: 1, tx: 0, i: [['chapati', 40, 's'], ['egg', 50, 'p']] },
    { id: 'in-ps-curd-rice', c: 'indian', n: 'Small curd rice', t: 'PS', cost: 1, tx: 3, i: [['rice_ck', 80, 's'], ['yogurt', 100, 'p', 'plain curd (yogurt)']] },

    // ── Western / American ──
    { id: 'we-eggs-toast', c: 'western', n: 'Scrambled eggs on toast with tomato slices', t: 'B', cost: 1, tx: 0, i: [['bread_white', 56, 's'], ['egg', 75, 'p'], ['butter_unsalted', 5, 'o'], ['tomato', 40, 'v']] },
    { id: 'we-breakfast-wrap', c: 'western', n: 'Egg and pepper breakfast wrap', t: 'B', cost: 1, tx: 0, i: [['tortilla_flour', 45, 's'], ['egg', 50, 'p'], ['bell_pepper', 30, 'v'], ['oil', 4, 'o']] },
    { id: 'we-toast-apple', c: 'western', n: 'Toast with unsalted butter and apple slices', t: 'B', cost: 1, tx: 0, tags: ['lp'], i: [['bread_white', 56, 's'], ['butter_unsalted', 6, 'o'], ['apple', 80, 'f']] },
    { id: 'we-roast-chicken', c: 'western', n: 'Roast chicken with rice and green beans', t: 'M', cost: 1, tx: 2, i: [['rice_ck', 158, 's'], ['chicken_breast', 90, 'p'], ['baguio_beans', 80, 'v', 'green beans'], ['garlic', 3, 'x'], ['herbs_fresh', 2, 'x'], ['oil', 6, 'o', 'olive oil']] },
    { id: 'we-turkey-sandwich', c: 'western', n: 'Fresh roast turkey sandwich with lettuce and cucumber (not deli meat)', t: 'M', cost: 2, tx: 0, i: [['bread_white', 84, 's'], ['turkey', 70, 'p', 'fresh turkey breast (raw weight)'], ['lettuce', 30, 'v'], ['cucumber', 40, 'v'], ['butter_unsalted', 5, 'o']], note: 'Deli turkey and ham carry sodium and phosphate additives: roast fresh meat instead.' },
    { id: 'we-pasta-chicken', c: 'western', n: 'Pasta with chicken, zucchini and garlic olive oil', t: 'M', cost: 1, tx: 1, i: [['spaghetti', 70, 's', 'dry pasta'], ['chicken_breast', 60, 'p'], ['zucchini', 80, 'v'], ['garlic', 5, 'x'], ['herbs_fresh', 2, 'x'], ['oil', 9, 'o', 'olive oil']] },
    { id: 'we-baked-cod', c: 'western', n: 'Baked cod with lemon, rice and carrots', t: 'M', cost: 3, tx: 3, i: [['rice_ck', 158, 's'], ['cod', 100, 'p'], ['carrot', 60, 'v'], ['lemon', 5, 'x'], ['herbs_fresh', 2, 'x'], ['oil', 6, 'o']] },
    { id: 'we-burger', c: 'western', n: 'Homemade lean beef burger on a bun with lettuce and onion', t: 'M', cost: 3, tx: 0, i: [['bread_white', 60, 's', 'burger bun'], ['beef', 80, 'p', 'lean ground beef (raw weight)'], ['lettuce', 20, 'v'], ['onion', 20, 'v'], ['tomato', 20, 'v'], ['oil', 3, 'o']], note: 'No cheese or pickles; ketchup and mustard 1 tsp each at most.' },
    { id: 'we-chicken-salad', c: 'western', n: 'Grilled chicken salad with a dinner roll', t: 'M', cost: 1, tx: 0, i: [['pandesal', 60, 's'], ['chicken_breast', 90, 'p'], ['lettuce', 60, 'v'], ['cucumber', 40, 'v'], ['bell_pepper', 20, 'v'], ['vinegar', 8, 'x'], ['oil', 8, 'o', 'olive oil']] },
    { id: 'we-pork-loin', c: 'western', n: 'Pan-seared pork loin with rice and steamed cabbage', t: 'M', cost: 2, tx: 2, i: [['rice_ck', 158, 's'], ['pork', 80, 'p', 'pork loin (raw weight)'], ['cabbage', 80, 'v'], ['garlic', 3, 'x'], ['oil', 6, 'o']] },
    { id: 'we-chicken-noodle-soup', c: 'western', n: 'Chicken noodle soup (homemade, no bouillon)', t: 'M', cost: 1, tx: 1, fl: 250, i: [['spaghetti', 50, 's', 'dry egg noodles or pasta'], ['chicken_breast', 70, 'p'], ['carrot', 30, 'v'], ['celery', 20, 'v'], ['onion', 15, 'x'], ['oil', 3, 'o']] },
    { id: 'we-primavera', c: 'western', n: 'Pasta primavera (olive oil, no cheese)', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['spaghetti', 70, 's', 'dry pasta'], ['zucchini', 60, 'v'], ['bell_pepper', 30, 'v'], ['garlic', 5, 'x'], ['herbs_fresh', 2, 'x'], ['oil', 10, 'o', 'olive oil']] },
    { id: 'we-rice-pilaf', c: 'western', n: 'Rice pilaf with green beans', t: 'M', cost: 1, tx: 2, tags: ['lp'], i: [['rice_ck', 158, 's'], ['baguio_beans', 80, 'v', 'green beans'], ['onion', 10, 'x'], ['egg', 15, 'p'], ['oil', 9, 'o']] },
    { id: 'we-toast-snack', c: ['western', 'mediterranean'], n: 'Toast with unsalted butter', t: 'S', cost: 1, tx: 0, tags: ['lp'], i: [['bread_white', 28, 's'], ['butter_unsalted', 5, 'o']] },

    // ── Mediterranean ──
    { id: 'med-yogurt-apple', c: 'mediterranean', n: 'Plain yogurt with apple and toast', t: 'B', cost: 1, tx: 0, i: [['yogurt', 120, 'p', 'plain yogurt'], ['bread_white', 28, 's'], ['apple', 60, 'f']] },
    { id: 'med-herb-omelet', c: 'mediterranean', n: 'Herb omelet with toast and cucumber', t: 'B', cost: 1, tx: 0, i: [['bread_white', 56, 's'], ['egg', 75, 'p'], ['herbs_fresh', 3, 'x'], ['cucumber', 50, 'v'], ['oil', 5, 'o', 'olive oil']] },
    { id: 'med-bread-oil', c: 'mediterranean', n: 'Bread with olive oil, cucumber and tomato', t: 'B', cost: 1, tx: 0, tags: ['lp'], i: [['bread_white', 70, 's'], ['oil', 8, 'o', 'olive oil'], ['cucumber', 60, 'v'], ['tomato', 30, 'v']] },
    { id: 'med-fish-couscous', c: 'mediterranean', n: 'Grilled white fish with couscous and zucchini', t: 'M', cost: 2, tx: 2, i: [['couscous_ck', 150, 's'], ['tilapia', 90, 'p', 'white fish (raw weight)'], ['zucchini', 80, 'v'], ['lemon', 5, 'x'], ['garlic', 3, 'x'], ['oil', 8, 'o', 'olive oil']] },
    { id: 'med-souvlaki', c: 'mediterranean', n: 'Chicken souvlaki with pita and tzatziki', t: 'M', cost: 1, tx: 0, i: [['pita', 60, 's'], ['chicken_breast', 90, 'p'], ['yogurt', 30, 'd', 'yogurt (tzatziki)'], ['cucumber', 50, 'v'], ['lemon', 5, 'x'], ['garlic', 3, 'x'], ['spices_dried', 1, 'x'], ['oil', 6, 'o', 'olive oil']] },
    { id: 'med-shrimp-pasta', c: 'mediterranean', n: 'Garlic shrimp pasta with zucchini', t: 'M', cost: 3, tx: 1, i: [['spaghetti', 70, 's', 'dry pasta'], ['shrimp', 70, 'p'], ['zucchini', 50, 'v'], ['garlic', 6, 'x'], ['herbs_fresh', 2, 'x'], ['oil', 10, 'o', 'olive oil']] },
    { id: 'med-lemon-chicken', c: 'mediterranean', n: 'Lemon-herb chicken with rice and green beans', t: 'M', cost: 1, tx: 2, i: [['rice_ck', 158, 's'], ['chicken_thigh', 90, 'p'], ['baguio_beans', 70, 'v', 'green beans'], ['lemon', 8, 'x'], ['garlic', 3, 'x'], ['herbs_fresh', 2, 'x'], ['oil', 6, 'o', 'olive oil']] },
    { id: 'med-eggplant-chicken', c: 'mediterranean', n: 'Eggplant and chicken bake with bulgur', t: 'M', cost: 1, tx: 2, i: [['bulgur_ck', 150, 's'], ['chicken_breast', 70, 'p'], ['talong', 100, 'v', 'eggplant'], ['tomato', 40, 'v'], ['onion', 20, 'x'], ['garlic', 3, 'x'], ['oil', 8, 'o', 'olive oil']] },
    { id: 'med-salmon-couscous', c: 'mediterranean', n: 'Baked salmon with couscous and cucumber salad', t: 'M', cost: 3, tx: 2, i: [['couscous_ck', 150, 's'], ['salmon', 70, 'p'], ['cucumber', 60, 'v'], ['lemon', 5, 'x'], ['herbs_fresh', 2, 'x'], ['oil', 3, 'o', 'olive oil']] },
    { id: 'med-lentil-soup', c: 'mediterranean', n: 'Lentil soup (small bowl) with bread', t: 'M', cost: 1, tx: 0, fl: 150, i: [['bread_white', 56, 's'], ['lentils_ck', 80, 'p', 'cooked lentils'], ['carrot', 20, 'v'], ['celery', 15, 'v'], ['onion', 15, 'x'], ['lemon', 5, 'x'], ['oil', 6, 'o', 'olive oil']], note: 'Lentils are high in potassium and phosphorus: keep to the portion shown.' },
    { id: 'med-bulgur-pilaf', c: 'mediterranean', n: 'Bulgur pilaf with zucchini', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['bulgur_ck', 200, 's'], ['zucchini', 80, 'v'], ['onion', 15, 'x'], ['egg', 15, 'p'], ['oil', 9, 'o', 'olive oil']] },
    { id: 'med-aglio-olio', c: 'mediterranean', n: 'Pasta aglio e olio with zucchini', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['spaghetti', 70, 's', 'dry pasta'], ['zucchini', 80, 'v'], ['garlic', 6, 'x'], ['herbs_fresh', 2, 'x'], ['chili', 1, 'x'], ['oil', 10, 'o', 'olive oil']] },
    { id: 'med-ps-yogurt-toast', c: 'mediterranean', n: 'Plain yogurt with toast', t: 'PS', cost: 1, tx: 0, i: [['yogurt', 120, 'p', 'plain yogurt'], ['bread_white', 28, 's']] },

    // ── Middle Eastern (halal) ──
    { id: 'me-egg-pita', c: 'middle_eastern', n: 'Boiled eggs with pita, cucumber and tomato', t: 'B', cost: 1, tx: 0, i: [['pita', 60, 's'], ['egg', 75, 'p'], ['cucumber', 60, 'v'], ['tomato', 30, 'v'], ['oil', 4, 'o', 'olive oil']] },
    { id: 'me-shakshuka', c: 'middle_eastern', n: 'Shakshuka (eggs in a light tomato-pepper sauce) with pita', t: 'B', cost: 1, tx: 0, i: [['pita', 60, 's'], ['egg', 75, 'p'], ['tomato', 80, 'v'], ['bell_pepper', 40, 'v'], ['onion', 20, 'x'], ['garlic', 3, 'x'], ['spices_dried', 1, 'x'], ['oil', 6, 'o', 'olive oil']], note: 'Tomato is moderately high in potassium: keep the sauce to the portion shown.' },
    { id: 'me-labneh', c: 'middle_eastern', n: 'Labneh-style yogurt with pita and cucumber', t: 'B', cost: 1, tx: 0, i: [['pita', 60, 's'], ['yogurt', 120, 'p', 'plain yogurt or labneh'], ['cucumber', 50, 'v'], ['herbs_fresh', 1, 'x'], ['oil', 5, 'o', 'olive oil']] },
    { id: 'me-zaatar-pita', c: 'middle_eastern', n: 'Pita with olive oil, za\'atar and cucumber', t: 'B', cost: 1, tx: 0, tags: ['lp'], i: [['pita', 60, 's'], ['oil', 8, 'o', 'olive oil'], ['spices_dried', 2, 'x'], ['cucumber', 60, 'v']], note: 'Choose za\'atar without added salt.' },
    { id: 'me-shawarma', c: 'middle_eastern', n: 'Chicken shawarma plate with rice, salad and garlic yogurt', t: 'M', cost: 1, tx: 2, i: [['rice_ck', 158, 's'], ['chicken_thigh', 90, 'p'], ['cucumber', 50, 'v'], ['tomato', 20, 'v'], ['yogurt', 20, 'd', 'garlic yogurt sauce'], ['garlic', 3, 'x'], ['spices_dried', 2, 'x'], ['lemon', 5, 'x'], ['oil', 6, 'o', 'olive oil']] },
    { id: 'me-kofta', c: 'middle_eastern', n: 'Lamb kofta with rice and grilled zucchini', t: 'M', cost: 3, tx: 1, i: [['rice_ck', 158, 's'], ['lamb', 80, 'p', 'lean ground lamb (raw weight)'], ['onion', 15, 'x'], ['herbs_fresh', 3, 'x'], ['spices_dried', 1, 'x'], ['zucchini', 80, 'v'], ['oil', 5, 'o', 'olive oil']] },
    { id: 'me-sayadieh', c: 'middle_eastern', n: 'Sayadieh-style fish with spiced rice and onions', t: 'M', cost: 2, tx: 3, i: [['rice_ck', 158, 's'], ['tilapia', 90, 'p', 'white fish (raw weight)'], ['onion', 40, 'v'], ['spices_dried', 2, 'x'], ['lemon', 5, 'x'], ['oil', 7, 'o', 'olive oil']] },
    { id: 'me-chicken-bulgur', c: 'middle_eastern', n: 'Chicken and bulgur pilaf with green beans', t: 'M', cost: 1, tx: 2, i: [['bulgur_ck', 180, 's'], ['chicken_breast', 80, 'p'], ['baguio_beans', 60, 'v', 'green beans'], ['onion', 15, 'x'], ['spices_dried', 1, 'x'], ['oil', 7, 'o', 'olive oil']] },
    { id: 'me-mujadara', c: 'middle_eastern', n: 'Mujadara (rice and lentils) with onions and cucumber salad', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['rice_ck', 130, 's'], ['lentils_ck', 60, 'p', 'cooked lentils'], ['onion', 40, 'v'], ['cucumber', 50, 'v'], ['spices_dried', 1, 'x'], ['oil', 9, 'o', 'olive oil']], note: 'Lentils are high in potassium and phosphorus: keep to the portion shown.' },
    { id: 'me-kousa', c: 'middle_eastern', n: 'Kousa mahshi (zucchini stuffed with rice and beef)', t: 'M', cost: 3, tx: 3, i: [['rice_ck', 100, 's'], ['zucchini', 150, 'v'], ['beef', 40, 'p', 'lean ground beef (raw weight)'], ['tomato', 30, 'v'], ['spices_dried', 1, 'x'], ['oil', 6, 'o', 'olive oil']] },
    { id: 'me-fattoush', c: 'middle_eastern', n: 'Fattoush salad with toasted pita and a little chicken', t: 'M', cost: 1, tx: 0, tags: ['lp'], i: [['pita', 60, 's'], ['lettuce', 60, 'v'], ['cucumber', 60, 'v'], ['tomato', 30, 'v'], ['chicken_breast', 20, 'p'], ['lemon', 8, 'x'], ['herbs_fresh', 3, 'x'], ['oil', 10, 'o', 'olive oil']], note: 'Sumac is fine; skip ready-salted dressings.' },
    { id: 'me-vermicelli-rice', c: 'middle_eastern', n: 'Vermicelli rice with green beans in a light tomato sauce', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['rice_ck', 158, 's'], ['baguio_beans', 80, 'v', 'green beans'], ['tomato', 30, 'v'], ['onion', 15, 'x'], ['spices_dried', 1, 'x'], ['oil', 9, 'o', 'olive oil']] },
    { id: 'me-hummus-cucumber', c: ['middle_eastern', 'mediterranean'], n: 'Hummus (2 tbsp) with cucumber sticks', t: 'S', cost: 1, tx: 0, tags: ['lp'], i: [['hummus', 30, 'd', 'hummus'], ['cucumber', 80, 'v']] },
    { id: 'me-ps-pita-egg', c: 'middle_eastern', n: 'Half pita with a boiled egg', t: 'PS', cost: 1, tx: 0, i: [['pita', 30, 's'], ['egg', 50, 'p']] },

    // ── Latin American / Mexican ──
    { id: 'la-huevos', c: 'latin', n: 'Huevos a la mexicana with corn tortillas', t: 'B', cost: 1, tx: 0, i: [['tortilla_corn', 52, 's'], ['egg', 75, 'p'], ['tomato', 40, 'v'], ['onion', 20, 'x'], ['chili', 3, 'x'], ['oil', 5, 'o']] },
    { id: 'la-breakfast-tacos', c: 'latin', n: 'Breakfast tacos with egg and a few black beans', t: 'B', cost: 1, tx: 0, i: [['tortilla_corn', 52, 's'], ['egg', 50, 'p'], ['black_beans_ck', 30, 'd', 'cooked black beans'], ['tomato', 20, 'v'], ['oil', 4, 'o']] },
    { id: 'la-toast-papaya', c: 'latin', n: 'Toast with butter and papaya', t: 'B', cost: 1, tx: 0, tags: ['lp'], i: [['bread_white', 56, 's'], ['butter_unsalted', 5, 'o'], ['papaya_ripe', 100, 'f']] },
    { id: 'la-arroz-pollo', c: 'latin', n: 'Arroz con pollo (chicken and rice)', t: 'M', cost: 1, tx: 3, i: [['rice_ck', 158, 's'], ['chicken_thigh', 90, 'p'], ['bell_pepper', 30, 'v'], ['tomato', 20, 'v'], ['onion', 20, 'x'], ['garlic', 3, 'x'], ['spices_dried', 1, 'x'], ['oil', 6, 'o']], note: 'No bouillon or sazón packets: they are mostly salt and MSG.' },
    { id: 'la-chicken-tacos', c: 'latin', n: 'Chicken tinga tacos (light tomato) with cabbage', t: 'M', cost: 1, tx: 0, i: [['tortilla_corn', 78, 's'], ['chicken_breast', 80, 'p'], ['tomato', 40, 'v'], ['onion', 20, 'x'], ['chili', 2, 'x'], ['cabbage', 50, 'v'], ['oil', 5, 'o']] },
    { id: 'la-fish-tacos', c: 'latin', n: 'Grilled fish tacos with cabbage slaw and lime', t: 'M', cost: 2, tx: 0, i: [['tortilla_corn', 78, 's'], ['tilapia', 90, 'p', 'white fish (raw weight)'], ['cabbage', 60, 'v'], ['calamansi', 5, 'x', 'lime juice'], ['chili', 1, 'x'], ['oil', 5, 'o']] },
    { id: 'la-carne-asada', c: 'latin', n: 'Carne asada with rice and grilled onions', t: 'M', cost: 3, tx: 1, i: [['rice_ck', 158, 's'], ['beef', 70, 'p', 'lean beef (raw weight)'], ['onion', 40, 'v'], ['calamansi', 5, 'x', 'lime juice'], ['garlic', 3, 'x'], ['oil', 5, 'o']] },
    { id: 'la-rice-beans-egg', c: 'latin', n: 'Rice with a small portion of black beans and a fried egg', t: 'M', cost: 1, tx: 3, i: [['rice_ck', 158, 's'], ['black_beans_ck', 50, 'd', 'cooked black beans'], ['egg', 50, 'p'], ['onion', 10, 'x'], ['oil', 6, 'o']], note: 'Beans are high in potassium and phosphorus: keep to the portion shown.' },
    { id: 'la-caldo-pollo', c: 'latin', n: 'Caldo de pollo (chicken soup) with chayote and carrot', t: 'M', cost: 1, tx: 3, fl: 200, i: [['rice_ck', 130, 's'], ['chicken_breast', 80, 'p'], ['sayote', 80, 'v', 'chayote'], ['carrot', 30, 'v'], ['onion', 15, 'x'], ['garlic', 3, 'x'], ['herbs_fresh', 2, 'x'], ['oil', 2, 'o']] },
    { id: 'la-calabacitas', c: 'latin', n: 'Pork with calabacitas (zucchini and corn) and rice', t: 'M', cost: 2, tx: 1, i: [['rice_ck', 158, 's'], ['pork', 60, 'p'], ['zucchini', 80, 'v'], ['corn', 30, 'v'], ['tomato', 20, 'v'], ['onion', 15, 'x'], ['oil', 5, 'o']] },
    { id: 'la-yuca-mojo', c: 'latin', n: 'Yuca con mojo with sautéed cabbage', t: 'M', cost: 1, tx: 1, tags: ['lp'], i: [['cassava', 150, 's', 'yuca (cassava)'], ['cabbage', 100, 'v'], ['onion', 20, 'x'], ['garlic', 5, 'x'], ['calamansi', 5, 'x', 'lime or sour orange juice'], ['egg', 15, 'p'], ['oil', 9, 'o']] },
    { id: 'la-arroz-verduras', c: 'latin', n: 'Mexican-style rice with zucchini and carrots', t: 'M', cost: 1, tx: 3, tags: ['lp'], i: [['rice_ck', 158, 's'], ['zucchini', 70, 'v'], ['carrot', 20, 'v'], ['tomato', 20, 'v'], ['onion', 10, 'x'], ['oil', 9, 'o']] },
    { id: 'la-jicama', c: 'latin', n: 'Jícama sticks with lime', t: 'S', cost: 1, tx: 0, tags: ['lp'], i: [['singkamas', 120, 'v', 'jícama'], ['calamansi', 5, 'x', 'lime juice']] },
    { id: 'la-ps-egg-taco', c: 'latin', n: 'Egg taco', t: 'PS', cost: 1, tx: 0, i: [['tortilla_corn', 26, 's'], ['egg', 50, 'p']] },
    // Low-protein energy for very low-protein diets (the Filipino list uses sotanghon, sago and cassava)
    { id: 'intl-tapioca', c: ['chinese', 'japanese', 'korean', 'thai', 'vietnamese', 'indian', 'western', 'mediterranean', 'middle_eastern', 'latin'], n: 'Tapioca pearls in light syrup (made with water, not milk)', t: 'S', cost: 1, tx: 0, fl: 150, tags: ['lp', 'sweet'], i: [['sago', 25, 's', 'dry tapioca pearls'], ['sugar', 10, 'x']] },
    { id: 'cn-congee-plain', c: 'chinese', n: 'Plain congee with scallion and ginger', t: 'B', cost: 1, tx: 3, lugaw: true, fl: 220, tags: ['lp'], i: [['rice_ck', 150, 's'], ['ginger', 5, 'x'], ['green_onion', 5, 'x'], ['oil', 5, 'o']] },
    { id: 'cn-glass-noodle-soup', c: 'chinese', n: 'Glass noodle soup with napa cabbage', t: 'M', cost: 1, tx: 1, fl: 150, tags: ['lp'], i: [['sotanghon', 60, 's', 'dry glass noodles'], ['napa', 80, 'v', 'napa cabbage'], ['carrot', 20, 'v'], ['egg', 15, 'p'], ['garlic', 3, 'x'], ['oil', 8, 'o']] },
    { id: 'jp-okayu-plain', c: 'japanese', n: 'Plain okayu (rice porridge) with green onion', t: 'B', cost: 1, tx: 3, lugaw: true, fl: 220, tags: ['lp'], i: [['rice_ck', 150, 's'], ['green_onion', 5, 'x'], ['oil', 5, 'o']] },
    { id: 'jp-harusame', c: 'japanese', n: 'Harusame salad (glass noodles, cucumber, carrot) with rice', t: 'M', cost: 1, tx: 0, tags: ['lp'], i: [['rice_ck', 100, 's'], ['sotanghon', 40, 's', 'dry harusame (glass noodles)'], ['cucumber', 60, 'v'], ['carrot', 20, 'v'], ['egg', 15, 'p'], ['vinegar', 10, 'x'], ['oil', 8, 'o', 'sesame oil']] },
    { id: 'kr-juk-plain', c: 'korean', n: 'Plain juk (rice porridge) with sesame', t: 'B', cost: 1, tx: 3, lugaw: true, fl: 220, tags: ['lp'], i: [['rice_ck', 150, 's'], ['sesame_seeds', 2, 'x'], ['oil', 5, 'o', 'sesame oil']] },
    { id: 'in-sabudana', c: 'indian', n: 'Sabudana khichdi (sago with cumin and a little potato)', t: 'B', cost: 1, tx: 1, tags: ['lp'], i: [['sago', 50, 's', 'dry sabudana (sago)'], ['potato', 40, 'v'], ['chili', 2, 'x'], ['spices_dried', 1, 'x'], ['oil', 9, 'o']], note: 'No peanuts when potassium or phosphorus is limited.' },
    { id: 'we-rice-veg-soup', c: ['western', 'mediterranean'], n: 'Rice and vegetable soup (no bouillon)', t: 'M', cost: 1, tx: 1, fl: 200, tags: ['lp'], i: [['rice_ck', 158, 's'], ['carrot', 30, 'v'], ['celery', 20, 'v'], ['zucchini', 50, 'v'], ['onion', 15, 'x'], ['egg', 15, 'p'], ['oil', 9, 'o', 'olive oil']] },
    { id: 'me-rice-zucchini', c: 'middle_eastern', n: 'Rice with sautéed zucchini and onion', t: 'M', cost: 1, tx: 3, tags: ['lp'], i: [['rice_ck', 158, 's'], ['zucchini', 100, 'v'], ['onion', 20, 'x'], ['spices_dried', 1, 'x'], ['oil', 9, 'o', 'olive oil']] },
    { id: 'la-yuca-b', c: 'latin', n: 'Boiled yuca with sautéed onions', t: 'B', cost: 1, tx: 1, tags: ['lp'], i: [['cassava', 120, 's', 'yuca (cassava)'], ['onion', 30, 'v'], ['egg', 15, 'p'], ['oil', 7, 'o']] },
    { id: 'intl-rice-porridge', c: ['western', 'mediterranean', 'middle_eastern'], n: 'Rice porridge with cinnamon and apple (no milk)', t: 'B', cost: 1, tx: 3, lugaw: true, fl: 200, tags: ['lp', 'sweet'], i: [['rice_ck', 150, 's'], ['apple', 60, 'f'], ['sugar', 5, 'x'], ['butter_unsalted', 5, 'o']] },
    { id: 'la-arroz-huevo', c: 'latin', n: 'Arroz con huevo (rice with a fried egg and fresh salsa)', t: 'B', cost: 1, tx: 2, i: [['rice_ck', 150, 's'], ['egg', 50, 'p'], ['tomato', 30, 'v'], ['onion', 10, 'x'], ['oil', 5, 'o']] },
    { id: 'la-pan-huevo', c: 'latin', n: 'Pan con huevo (bread with scrambled egg and tomato)', t: 'B', cost: 1, tx: 0, i: [['bread_white', 56, 's'], ['egg', 75, 'p'], ['tomato', 30, 'v'], ['oil', 4, 'o']] },
    { id: 'la-ps-arroz-pollo', c: 'latin', n: 'Small rice with shredded chicken', t: 'PS', cost: 1, tx: 3, i: [['rice_ck', 80, 's'], ['chicken_breast', 40, 'p'], ['onion', 5, 'x']] },
    { id: 'la-ps-chicken-taco', c: 'latin', n: 'Chicken taco', t: 'PS', cost: 1, tx: 0, i: [['tortilla_corn', 26, 's'], ['chicken_breast', 40, 'p']] }
  ];
  // Plain fruit, crackers and simple sandwiches fit every cuisine
  ['oatmeal-apple', 'apple', 'pinya', 'pakwan', 'papaya', 'ubas', 'mangga', 'skyflakes', 'ps-eggwhite-sandwich', 'ps-chicken-sandwich', 'ps-egg-crackers', 'ps-egg-custard'].forEach(function (id) { D.filter(function (d) { return d.id === id; })[0].c = '*'; });
  // Chicken inasal is an Ilonggo dish already in the Filipino list: favor it for Ilonggo too
  D.filter(function (d) { return d.id === 'inasal'; })[0].c = ['ph', 'ilonggo'];
  D = D.concat(CD);

  // ───────────────────────── Food texture (IDDSI levels) ─────────────────────────
  // Highest texture-modified level a dish can be prepared at: 0 regular only, 1 soft and
  // bite-sized (IDDSI 6), 2 minced and moist (IDDSI 5), 3 pureed (IDDSI 4). Dishes with
  // bread, crackers, many fine fish bones (bangus, galunggong), grilled or tough meat,
  // raw fibrous or mixed-consistency fruit (pineapple, watermelon, grapes, singkamas) or
  // sago pearls stay at 0. Noodles stay at 1 (chopped noodles in broth are a mixed consistency).
  var TXMAX = {
    'sinangag-itlog': 2, 'arroz-caldo': 3, 'lugaw-itlog': 3, 'tokwa-scramble': 3, 'tilapia-almusal': 3, 'chicken-tapa': 3,
    'oatmeal-apple': 3, 'sotanghon-soup': 1, 'rice-sayote-egg': 3,
    'tinola': 3, 'adobo-manok': 3, 'steamed-tilapia-upo': 3, 'sayote-pork': 3, 'nilaga-baboy': 3, 'inasal': 1, 'tokwa-pechay': 3,
    'sitaw-pork': 1, 'pesang-isda': 3, 'chicken-sopas': 1, 'pancit-bihon': 1, 'tortang-talong': 3, 'ginger-chicken-cabbage': 3,
    'monggo': 3, 'sotanghon-guisado': 1, 'upo-sotanghon': 1, 'rice-sayote-tokwa': 3, 'pancit-gulay': 1, 'rice-upo': 3,
    'ensaladang-talong': 1, 'cassava-gulay': 1,
    'apple': 3, 'papaya': 3, 'mangga': 3, 'cassava-sugar': 1,
    'ps-tokwa-rice': 3,
    'kamote-mash': 3, 'lugaw-snack': 3, 'ps-egg-custard': 3, 'ps-eggwhite-lugaw': 3
  };
  CD.forEach(function (d) { if (d.tx) TXMAX[d.id] = d.tx; });
  var TEXTURES = {
    regular: { level: 0, label: 'Regular' },
    soft: { level: 1, label: 'Soft and bite-sized (IDDSI 6)' },
    minced: { level: 2, label: 'Minced and moist (IDDSI 5)' },
    pureed: { level: 3, label: 'Pureed (IDDSI 4)' }
  };
  var TXNOTE = [
    '',
    'Soft and bite-sized: cook until a fork mashes it; cut into pieces no bigger than 1.5 cm; no bones, skin or crusts.',
    'Minced and moist: mince solids to 4 mm, moisten with sauce (no runny liquid). Cook the rice as thick lugaw with ½ cup (120 mL) extra water per cup of rice.',
    'Pureed: blend with ¼ cup (60 mL) broth or cooking liquid until smooth, with no lumps. Cook the rice as lugaw and blend it.'
  ];
  // Raw sides swapped for cooked ones on texture-modified diets
  var TXSUB = { cucumber: 'sayote' };
  function texDish(d, L) {
    if (!L) return d;
    var c = {}; for (var k in d) c[k] = d[k];
    var swapped = false;
    c.i = d.i.map(function (it) { if (TXSUB[it[0]]) { swapped = true; return [TXSUB[it[0]], it[1], it[2]]; } return it; });
    if (swapped) c.n = d.n.replace(/cucumber-tomato salad|cucumber/i, EN ? 'soft-cooked chayote' : 'soft-cooked sayote');
    if (d.id === 'apple') c.n = L >= 3 ? 'Applesauce (peeled, cooked)' : 'Stewed apple (peeled)';
    if (d.id === 'oatmeal-apple') c.n = L >= 3 ? 'Smooth oatmeal with applesauce' : 'Oatmeal with stewed apple';
    return c;
  }

  // Allergen and preference tags, derived from foods so a dish cannot be mislabeled.
  var FOOD_TAGS = {
    fish: ['cod', 'tilapia', 'bangus', 'galunggong', 'mackerel', 'tuna', 'salmon', 'patis', 'tinapa', 'tuyo', 'dilis', 'sardines_oil', 'sardines_tomato', 'tuna_water', 'tuna_oil', 'bagoong_isda', 'fishball'],
    shellfish: ['shrimp', 'squid', 'crab', 'mussels', 'clams', 'bagoong', 'oyster_sauce'],
    egg: ['egg', 'egg_white', 'egg_yolk', 'duck_egg', 'quail_egg', 'mayonnaise'],
    dairy: ['milk', 'evap', 'condensed', 'milk_powder', 'cream', 'cheddar', 'cheese_process', 'butter', 'butter_unsalted', 'yogurt', 'parmesan', 'buttermilk', 'ghee'],
    nuts: ['peanuts', 'peanut_butter', 'walnuts', 'pecans', 'pine_nuts'],
    soy: ['tofu', 'toyo', 'toyo_low', 'miso'],
    gluten: ['pandesal', 'bread_white', 'bread_wheat', 'flour', 'spaghetti', 'misua', 'canton', 'wrappers', 'bread_crumbs', 'crackers', 'toyo', 'toyo_low', 'barley', 'oats', 'tortilla_flour', 'pita', 'chapati', 'bulgur_ck', 'couscous_ck', 'soba_ck', 'semolina'],
    pork: ['pork', 'ground_pork', 'pork_belly', 'pork_hock', 'pork_liver', 'longganisa', 'tocino', 'chorizo', 'bacon', 'ham', 'chicharon', 'luncheon', 'hotdog'],
    beef: ['beef', 'ground_beef', 'beef_shank', 'oxtail', 'tripe', 'corned_beef', 'tapa'],
    chicken: ['chicken', 'chicken_breast', 'chicken_thigh', 'chicken_wing', 'chicken_liver', 'chicken_gizzard', 'chicken_skin'],
    othermeat: ['lamb', 'turkey']
  };
  var MEAT = ['pork', 'beef', 'chicken'];
  var HIGH_PURINE = ['chicken_liver', 'pork_liver', 'tinapa', 'dilis', 'sardines_oil', 'sardines_tomato', 'mussels', 'shrimp', 'mackerel'];
  // Never in a plan for kidney disease (food table carries the reason in f.avoid)
  var BLOCK = ['starfruit', 'kamias', 'salt_sub'];
  var SHOW_X = ['toyo', 'sugar', 'brown_sugar'];
  var NUTS = ['kcal', 'protein', 'carb', 'sodium', 'potassium', 'phosphorus'];

  function dishTags(d) {
    var t = {};
    d.i.forEach(function (it) {
      for (var k in FOOD_TAGS) if (FOOD_TAGS[k].indexOf(it[0]) >= 0) t[k] = true;
      if (HIGH_PURINE.indexOf(it[0]) >= 0) t.purine = true;
      var f = BY_ID[it[0]];
      if (!f || BLOCK.indexOf(it[0]) >= 0) t.blocked = true;
    });
    return t;
  }

  // ───────────────────────── Helpers ─────────────────────────
  function rng(seed) { // mulberry32
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) >>> 0;
      var t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function hash(s) { var h = 2166136261; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
  function over(v, lim) { return lim ? Math.max(0, (v - lim) / lim) : 0; }

  function itemNut(id, g, leach) {
    var f = BY_ID[id], o = {};
    NUTS.forEach(function (k) { var v = f.per100[k]; o[k] = v === null || v === undefined ? null : v * g / 100; });
    if (leach && f.leach && o.potassium !== null) o.potassium *= (1 - f.leach);
    return o;
  }
  function sum(items) {
    var s = { unknown: [] };
    NUTS.forEach(function (k) { s[k] = 0; });
    items.forEach(function (it) {
      NUTS.forEach(function (k) { if (it.n[k] === null) { if (s.unknown.indexOf(k) < 0) s.unknown.push(k); } else s[k] += it.n[k]; });
    });
    return s;
  }

  // Household measure for display
  var FRAC = [[0, ''], [0.25, '¼'], [0.5, '½'], [0.75, '¾']]; // PDF fonts carry Latin-1 fractions only
  function frac(x) {
    var w = Math.floor(x + 1e-6), r = x - w, best = FRAC[0], bd = 9;
    FRAC.concat([[1, '']]).forEach(function (c) { var d = Math.abs(r - c[0]); if (d < bd) { bd = d; best = c; } });
    if (best[0] === 1) { w += 1; best = FRAC[0]; }
    return (w ? String(w) : '') + best[1] || '0';
  }
  var PIECE_FOODS = { egg: 'egg', egg_white: 'egg white', pandesal: 'pandesal', bread_white: 'slice bread', tortilla_corn: 'corn tortilla', tortilla_flour: 'flour tortilla', pita: 'pita', chapati: 'chapati' };
  var TBSP_FOODS = ['coconut_milk', 'peanut_butter', 'hummus', 'coconut_meat', 'bagoong_isda', 'miso', 'lentils_ck', 'black_beans_ck', 'yogurt'];
  var CUP_FOODS = ['rice_ck', 'sayote', 'upo', 'cabbage', 'pechay', 'napa', 'sitaw', 'talong', 'ampalaya', 'labanos', 'pineapple', 'watermelon', 'papaya_ripe', 'grapes', 'singkamas', 'mango', 'couscous_ck', 'bulgur_ck', 'soba_ck'];
  function measure(id, g) {
    var f = BY_ID[id];
    if (PIECE_FOODS[id]) {
      var per = id === 'bread_white' ? f.portions.slice : f.portions.pc;
      var n = g / per, lbl = EN && id === 'pandesal' ? 'dinner roll' : PIECE_FOODS[id];
      var txt = frac(Math.round(n * 2) / 2), many = n > 1.25;
      if (id === 'bread_white') return txt + (many ? ' slices' : ' slice') + ' of bread';
      return txt + ' ' + lbl + (many && lbl.slice(-1) !== 's' ? 's' : '');
    }
    if (CUP_FOODS.indexOf(id) >= 0 && f.portions.cup) {
      return frac(Math.round(g / f.portions.cup * 4) / 4) + ' cup';
    }
    if (TBSP_FOODS.indexOf(id) >= 0 && f.portions.tbsp && g < 60) return g < f.portions.tbsp * 0.4 ? frac(Math.max(0.25, Math.round(g / (f.portions.tbsp / 3) * 4) / 4)) + ' tsp' : frac(Math.round(g / f.portions.tbsp * 2) / 2) + ' tbsp';
    if (id === 'oil' || id === 'butter_unsalted' || id === 'ghee') return frac(Math.round(g / 4.5 * 2) / 2) + ' tsp';
    if (id === 'toyo' || id === 'vinegar' || id === 'calamansi' || id === 'sugar' || id === 'brown_sugar') return frac(Math.round(g / 5 * 2) / 2) + ' tsp';
    return Math.round(g) + ' g';
  }
  // Filipino food names in Filipino plans; English names for the international cuisines
  var EN = false;
  var EN_NAMES = { toyo: 'soy sauce', napa: 'napa cabbage', tofu: 'tofu', pechay: 'bok choy', upo: 'bottle gourd', sayote: 'chayote', talong: 'eggplant', sitaw: 'long beans', ampalaya: 'bitter melon', labanos: 'radish', singkamas: 'jícama', calamansi: 'lime juice', sotanghon: 'dry glass noodles', bihon: 'dry rice noodles', spaghetti: 'dry pasta', canton: 'dry egg noodles', sago: 'dry tapioca pearls', kamote: 'sweet potato', cassava: 'cassava', monggo_dry: 'dry mung beans', patis: 'fish sauce' };
  function itemName(it) { return PIECE_FOODS[it.id] ? '' : (it.lab || shortName(it.id)); }
  function shortName(id) {
    var f = BY_ID[id];
    if (EN && EN_NAMES[id]) return EN_NAMES[id];
    var names = { rice_ck: 'cooked rice', toyo: 'toyo', butter_unsalted: 'unsalted butter', oil: 'oil', chicken_breast: 'chicken breast (raw weight)', chicken_thigh: 'chicken thigh (raw weight)', pork: 'lean pork (raw weight)', beef: 'lean beef (raw weight)', tilapia: 'tilapia (raw weight)', bangus: 'bangus (raw weight)', galunggong: 'galunggong (raw weight)', tofu: 'tokwa', monggo_dry: 'dry monggo', sotanghon: 'dry sotanghon', bihon: 'dry bihon', spaghetti: 'dry macaroni', oats: 'rolled oats', egg_white: '', egg: '', pandesal: '', bread_white: '', tortilla_corn: '', tortilla_flour: '', pita: '', chapati: '', yogurt: 'plain yogurt', couscous_ck: 'cooked couscous', bulgur_ck: 'cooked bulgur', soba_ck: 'cooked soba', semolina: 'dry semolina', lentils_ck: 'cooked lentils', black_beans_ck: 'cooked black beans', lamb: 'lean lamb (raw weight)', turkey: 'turkey breast (raw weight)', cod: 'cod (raw weight)', crackers: 'crackers', cassava: 'cassava', kamote: 'kamote', sago: 'dry sago', papaya_ripe: 'ripe papaya', napa: 'pechay Baguio' };
    if (names[id] !== undefined) return names[id];
    var nm = f.name.replace(/,.*$/, ''), par = nm.match(/\(([^)\/]+)\)$/);
    if (par && !EN && !/e\.g\./.test(par[1])) return par[1].toLowerCase();
    return nm.replace(/\s*\(.*\)$/, '').toLowerCase();
  }

  // ───────────────────────── Profile → plan settings ─────────────────────────
  function settings(p) {
    p = p || {};
    var s = {};
    s.kcal = p.energy ? (p.pew || p.weightGoal === 'gain' ? p.energy.lo + (p.energy.hi - p.energy.lo) * 0.7 : (p.energy.lo + p.energy.hi) / 2) : 1800;
    s.kcalLo = p.energy ? p.energy.lo : null; s.kcalHi = p.energy ? p.energy.hi : null;
    s.prot = p.protein ? (p.protein.lo + p.protein.hi) / 2 : 60;
    s.protMid = s.prot;
    s.protLo = p.protein ? p.protein.lo : null; s.protHi = p.protein ? p.protein.hi : null;
    s.na = p.sodiumMax || 2000;
    s.naFood = s.na * 0.55; // leave room for seasoning
    s.k = p.potassiumMax || null; s.p = p.phosphorusMax || null; s.fluid = p.fluidMax || null;
    s.leach = !!s.k && s.k <= 2500;
    s.dm = !!p.dm;
    s.carbMeal = s.dm ? (p.sex === 'M' ? 75 : 60) : null;
    s.carbSnack = s.dm ? 25 : null;
    s.mode = p.proteinMode || 'standard';
    s.lowProt = s.mode === 'lpd' || s.mode === 'vlpd';
    s.hdDays = (p.hdDays || []).slice().sort(function (a, b) { return a - b; });
    // Dialysis days (Dec 2026, William chose "protein only"): protein at the top of the range
    // on HD days (HD is catabolic and loses amino acids; intradialytic feeding restores
    // balance: Ikizler 2002, Pupim 2006, ISRNM 2018). The potassium limit stays the same
    // every day: a timed extra allowance was offered and declined (no trial data).
    s.serumK = p.serumK === undefined || p.serumK === null || p.serumK === '' ? null : Number(p.serumK);
    s.kExtra = 0; // timed dialysis-day potassium allowance: off (William, Dec 11 2026)
    s.longGapDay = null;
    if (s.hdDays.length >= 2) {
      var best = -1;
      s.hdDays.forEach(function (d, i) { var nx = s.hdDays[(i + 1) % s.hdDays.length], gap = (nx - d + 7) % 7 || 7; if (gap > best) { best = gap; s.longGapDay = d; } });
      var gaps = s.hdDays.map(function (d, i) { var nx = s.hdDays[(i + 1) % s.hdDays.length]; return (nx - d + 7) % 7 || 7; });
      if (Math.max.apply(null, gaps) === Math.min.apply(null, gaps)) s.longGapDay = null;
    }
    s.session = p.session === 'pm' || p.session === 'night' ? p.session : 'am';
    s.budget = p.budget || 'moderate';
    var avoid = {};
    (p.avoid || []).forEach(function (a) { avoid[a] = true; });
    if (avoid.vegetarian) { avoid.pork = avoid.beef = avoid.chicken = avoid.fish = avoid.shellfish = true; }
    s.cuisine = CUISINES[p.cuisine] ? p.cuisine : 'ph';
    s.cu = cuisineOf(s.cuisine);
    if (s.cu.halal) avoid.pork = true;
    s.avoid = avoid;
    s.purine = !!p.purine;
    s.texture = TEXTURES[p.texture] ? p.texture : 'regular';
    s.tex = TEXTURES[s.texture].level;
    s.otherAvoid = String(p.otherAvoid || '').toLowerCase().split(/[,;\/\n]+|\band\b/).map(function (x) { return x.trim(); }).filter(function (x) { return x.length > 2; });
    return s;
  }

  function allowed(d, s) {
    var t = dishTags(d);
    if (t.blocked) return false;
    for (var a in s.avoid) if (s.avoid[a] && t[a]) return false;
    if (s.avoid.vegetarian && t.othermeat) return false; // lamb, turkey (kept out of the avoid keys so Filipino weeks keep their seed)
    if (s.purine && t.purine) return false;
    if (s.dm && d.tags && d.tags.indexOf('sweet') >= 0) return false;
    if (s.budget === 'tight' && d.cost >= 3) return false;
    if (s.otherAvoid.length) {
      var hay = d.n.toLowerCase();
      d.i.forEach(function (it) { var f = BY_ID[it[0]]; hay += ' ' + (f.name + ' ' + (f.aliases || []).join(' ') + ' ' + f.id).toLowerCase(); });
      for (var j = 0; j < s.otherAvoid.length; j++) if (hay.indexOf(s.otherAvoid[j]) >= 0) return false;
    }
    return true;
  }

  // ───────────────────────── Portioning ─────────────────────────
  // Scale protein foods toward the slot's protein target, then starch toward its energy
  // target (respecting the diabetes carbohydrate cap), then round to household measures.
  function portion(d, tgt, s) {
    var items = d.i.map(function (it) { return { id: it[0], g: it[1], role: it[2], lab: it[3] }; });
    function nut() { return sum(items.map(function (it) { return { n: itemNut(it.id, it.g, s.leach && it.role === 'v') }; })); }
    var sF = 1, pF = 1, oF = 1;
    var pMax = s.lowProt ? 1.0 : 1.6, pMin = s.lowProt ? 0 : 0.4;
    for (var pass = 0; pass < 3; pass++) {
      var base = nut();
      // protein
      var pProt = 0, pBase = 0;
      items.forEach(function (it) { if (it.role === 'p') { var v = itemNut(it.id, it.g, false).protein; pProt += v; pBase += v / (it.scale || 1); } });
      if (pBase > 0 && tgt.prot !== null) {
        var need = tgt.prot - (base.protein - pProt);
        pF = Math.max(pMin, Math.min(pMax, need / pBase));
        items.forEach(function (it, i) { if (it.role === 'p') { it.scale = pF; it.g = d.i[i][1] * pF; } });
      }
      // starch
      base = nut();
      var sKcal = 0, sBase = 0, sCarb = 0;
      items.forEach(function (it) { if (it.role === 's') { var n = itemNut(it.id, it.g, false); sKcal += n.kcal; sCarb += n.carb; sBase += n.kcal / (it.scale || 1); } });
      if (sBase > 0) {
        var needK = tgt.kcal - (base.kcal - sKcal);
        sF = Math.max(0.4, Math.min(d.t === 'S' || d.t === 'PS' ? 1.5 : 2.0, needK / sBase));
        if (tgt.carb) {
          var otherCarb = base.carb - sCarb, carbPerF = sCarb / (items.filter(function (it) { return it.role === 's'; })[0].scale || 1);
          var cap = (tgt.carb - otherCarb) / (carbPerF || 1);
          if (cap > 0.4) sF = Math.min(sF, cap); else sF = 0.4;
        }
        items.forEach(function (it, i) { if (it.role === 's') { it.scale = sF; it.g = d.i[i][1] * sF; } });
      }
    }
    roundItems(items);
    return items;
  }
  function roundItems(items) {
    items.forEach(function (it) {
      var f = BY_ID[it.id];
      if (it.id === 'egg') it.g = Math.max(25, Math.round(it.g / 25) * 25);
      else if (it.id === 'egg_white') it.g = Math.max(33, Math.round(it.g / 33) * 33);
      else if (it.id === 'pandesal') it.g = Math.max(15, Math.round(it.g / 15) * 15);
      else if (it.id === 'bread_white') it.g = Math.max(14, Math.round(it.g / 14) * 14);
      else if (CUP_FOODS.indexOf(it.id) >= 0 && f.portions.cup) it.g = Math.max(f.portions.cup / 4, Math.round(it.g / (f.portions.cup / 4)) * (f.portions.cup / 4));
      else if (it.role === 'o') it.g = Math.max(2.25, Math.round(it.g / 2.25) * 2.25);
      else if (it.role === 'p' || it.role === 's') it.g = Math.max(it.role === 'p' ? 10 : 10, Math.round(it.g / 5) * 5);
    });
  }

  function mealFrom(d, items, s, slot) {
    var withN = items.map(function (it) { var n = itemNut(it.id, it.g, s.leach && it.role === 'v'); return { id: it.id, g: it.g, role: it.role, lab: it.lab, n: n }; });
    var tot = sum(withN);
    tot.fluid = (d.fl || 0) * (items.filter(function (it) { return it.role === 's'; }).length ? 1 : 1);
    var notes = [];
    // Texture: rice cooked as lugaw (minced, pureed) and blending liquid (pureed) count as fluid
    if (s.tex) {
      var rice = 0; items.forEach(function (it) { if (it.id === 'rice_ck') rice += it.g; });
      var add = 0;
      if (s.tex >= 2 && rice && !d.lugaw) add += Math.round(rice * 120 / 158 / 10) * 10;
      if (s.tex >= 3 && (d.t === 'B' || d.t === 'M')) add += 60;
      tot.fluid += add;
      if (add && s.fluid) notes.push((s.tex >= 3 ? cap(s.cu.porridge) + ' and blending liquid' : 'Rice cooked as ' + s.cu.porridge) + ': about ' + add + ' mL more fluid.');
      if (s.tex >= 3 && /sayote|cabbage|pechay|upo|talong|sitaw|ampalaya/.test(d.i.map(function (it) { return it[0]; }).join(' '))) notes.push('Blend the vegetables smooth, with the meat or on their own.');
    }
    if (d.note && s.k) notes.push(d.note);
    if (s.leach && items.some(function (it) { return it.role === 'v' && BY_ID[it.id].leach; })) notes.push('Leach the vegetables: cut, soak 2 hours, boil in fresh water, drain.');
    if (d.fl && s.fluid) notes.push('The ' + (d.lugaw ? s.cu.porridge : d.t === 'S' ? (d.i.some(function (it) { return it[2] === 'f'; }) ? 'fruit' : 'drink') : d.fl >= 200 ? 'soup' : 'broth') + ' counts as about ' + d.fl + ' mL of fluid.');
    if (slot.dialysis && slot.session === 'night') notes.push('Eat it early in the night session, not near the end, if the unit allows food; keep it light so sleep comes easily after the run. Skip it if blood pressure tends to drop during dialysis.');
    else if (slot.dialysis) notes.push('Eat early in the session or right after it, if the unit allows food. Skip it if blood pressure tends to drop during dialysis.');
    if (slot.early) notes.push('Eat about 1 to 2 hours before leaving for dialysis, a regular-sized meal but not a heavy one, so nothing large is digesting during the run.');
    if (slot.dialysis && s.p) notes.push('Take the phosphate binder with this snack.');
    return {
      slot: slot.key, slotType: slot.type, slotLabel: slot.label, dishId: d.id, name: d.n,
      items: withN.map(function (it) { var nm = itemName(it), m = measure(it.id, it.g); return { id: it.id, grams: it.g, role: it.role, lab: it.lab, text: (m + (nm ? ' ' + nm : '')).trim() }; }),
      text: withN.filter(function (it) { return it.role !== 'x' || SHOW_X.indexOf(it.id) >= 0; }).map(function (it) { var nm = itemName(it); return (measure(it.id, it.g) + (nm ? ' ' + nm : '')).trim(); }).join(' · '),
      nut: tot, notes: notes
    };
  }

  function score(m, tgt, s) {
    var n = m.nut, pen = 0;
    pen += 4 * over(n.potassium, tgt.k) + 3 * over(n.phosphorus, tgt.p) + 2 * over(n.sodium, tgt.na);
    pen += tgt.carb ? 3 * over(n.carb, tgt.carb) : 0;
    pen += 1.5 * Math.abs(n.protein - tgt.prot) / Math.max(tgt.prot, 3);
    if (s.lowProt) pen += 6 * over(n.protein, Math.max(tgt.prot * 1.15, 2));
    pen += 1.5 * Math.abs(n.kcal - tgt.kcal) / Math.max(tgt.kcal, 50);
    pen += tgt.fluid ? 1.5 * over(m.nut.fluid, tgt.fluid) : 0;
    return pen;
  }

  var SLOTS = [
    { key: 'B', label: 'Breakfast', type: 'B', e: 0.24, p: 0.24 },
    { key: 'AM', label: 'Morning snack', type: 'S', e: 0.08, p: 0.04 },
    { key: 'L', label: 'Lunch', type: 'M', e: 0.30, p: 0.33 },
    { key: 'PM', label: 'Afternoon snack', type: 'S', e: 0.08, p: 0.04 },
    { key: 'D', label: 'Dinner', type: 'M', e: 0.30, p: 0.35 }
  ];
  var DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];

  function slotsFor(day, s) {
    var hd = s.hdDays.indexOf(day) >= 0;
    return SLOTS.map(function (sl) {
      var o = { key: sl.key, label: sl.label, type: sl.type, e: sl.e, p: sl.p, dialysis: false, session: s.session };
      if (hd && ((s.session === 'am' && sl.key === 'AM') || (s.session === 'pm' && sl.key === 'PM') || (s.session === 'night' && sl.key === 'D'))) {
        o.type = 'PS'; o.dialysis = true; o.label = 'At dialysis'; o.e = 0.12; o.p = 0.16;
      }
      if (hd && s.session === 'night' && sl.key === 'PM') {
        o.type = 'M'; o.early = true; o.label = 'Early dinner'; o.e = 0.28; o.p = 0.30;
      }
      return o;
    });
  }

  function slotTargets(sl, slots, s) {
    var eSum = 0, pSum = 0;
    slots.forEach(function (x) { eSum += x.e; pSum += x.p; });
    var main = sl.type === 'B' || sl.type === 'M';
    return {
      kcal: s.kcal * sl.e / eSum, prot: s.prot * sl.p / pSum,
      k: s.k ? s.k * sl.e / eSum * 1.05 + (s.kSlots && s.kSlots.indexOf(sl.key) >= 0 ? s.kAllow / s.kSlots.length : 0) : null, p: s.p ? s.p * sl.e / eSum * 1.05 : null,
      na: s.naFood * sl.e / eSum, carb: s.dm ? (main ? s.carbMeal : s.carbSnack) : null,
      fluid: s.fluid ? s.fluid * 0.15 : null
    };
  }

  function dishCuisines(d) { return [].concat(d.c || 'ph'); }
  function fitsCuisine(d, s) { var c = dishCuisines(d); return c.indexOf('*') >= 0 || c.indexOf(s.cuisine) >= 0 || (!!s.cu.base && c.indexOf(s.cu.base) >= 0); }
  // Regional Filipino dishes are favored for their region; borrowed Filipino dishes (international
  // cuisine with too few dishes left after the patient's limits) are a last resort.
  function cuisinePen(d, s) {
    if (s.cuisine === 'ph') return 0;
    var c = dishCuisines(d);
    if (c.indexOf(s.cuisine) >= 0) return s.cu.base ? -0.7 : 0;
    return fitsCuisine(d, s) ? 0 : 1.2;
  }
  function candidates(type, s) {
    var pool = D.filter(function (d) {
      if (d.t !== type) return false;
      if (s.tex ? (TXMAX[d.id] || 0) < s.tex : d.txOnly) return false;
      if (!allowed(d, s)) return false;
      return true;
    });
    var own = pool.filter(function (d) { return fitsCuisine(d, s); });
    if (!s.cu.base && s.cuisine !== 'ph' && own.length < (type === 'M' ? 4 : 2)) own = own.concat(pool.filter(function (d) { return !fitsCuisine(d, s) && dishCuisines(d).indexOf('ph') >= 0; }));
    return own.map(function (d) { return texDish(d, s.tex); });
  }

  // Per-day settings: dialysis days get top-of-range protein and, when allowed, a timed potassium allowance.
  function daySettings(s, di) {
    var d = {};
    for (var k in s) d[k] = s[k];
    d.hd = s.hdDays.indexOf(di) >= 0;
    d.kAllow = 0; d.kSlots = [];
    if (d.hd) {
      if (s.protHi) d.prot = s.protHi;
      if (s.kExtra > 0 && s.k && (s.serumK === null || s.serumK < 5.5) && di !== s.longGapDay) {
        d.kAllow = s.kExtra;
        d.kSlots = s.session === 'am' ? ['B', 'AM'] : s.session === 'night' ? ['PM', 'D'] : ['L', 'PM'];
      }
    }
    d.kDay = s.k ? s.k + d.kAllow : null;
    return d;
  }

  // ───────────────────────── Build ─────────────────────────
  function build(profile, opts) {
    foods();
    opts = opts || {};
    var s = settings(profile);
    EN = s.cu.group === 'International';
    var seed = hash(JSON.stringify([profile && profile.seedKey || '', s.kcal | 0, s.prot | 0, s.k, s.p, s.mode, Object.keys(s.avoid).sort(), s.hdDays, s.budget].concat(s.tex ? [s.tex] : []).concat(s.cuisine !== 'ph' ? [s.cuisine] : []))) ^ (opts.seed || 0);
    var R = rng(seed);
    var overrides = opts.overrides || {};
    var recent = {}; // slot key -> [dish ids of previous 2 days]
    var weekUse = {}; // dish id -> times used this week
    var days = [];
    for (var di = 0; di < 7; di++) {
      var sd = daySettings(s, di);
      var slots = slotsFor(di, s), meals = [], usedProt = {}, usedDish = {};
      slots.forEach(function (sl) {
        var tgt = slotTargets(sl, slots, sd);
        var pool = candidates(sl.type, s);
        if (s.mode === 'vlpd' && sl.type !== 'PS') {
          var lp = pool.filter(function (d) { return d.tags && d.tags.indexOf('lp') >= 0; });
          if (lp.length >= 2) pool = lp;
        }
        if (!pool.length) { meals.push(null); return; }
        var ranked = pool.map(function (d) {
          var m = mealFrom(d, portion(d, tgt, sd), sd, sl);
          var pen = score(m, tgt, sd);
          var r = recent[sl.key] || [];
          if (r.indexOf(d.id) >= 0) pen += 0.6;
          var mainP = (d.i.filter(function (it) { return it[2] === 'p'; })[0] || [])[0];
          if (mainP && usedProt[mainP] && sl.type === 'M') pen += 0.4;
          if (usedDish[d.id]) pen += 1.5;
          pen += cuisinePen(d, sd);
          if (!sd.lowProt && d.c && d.c !== '*' && d.tags && d.tags.indexOf('lp') >= 0) pen += 0.3; // low-protein dishes of the other cuisines: mainly for LPD/VLPD
          pen += 0.25 * (weekUse[d.id] || 0);
          return { d: d, m: m, pen: pen + R() * 0.25 };
        }).sort(function (a, b) { return a.pen - b.pen; });
        var oKey = di + '-' + sl.key, pick = ranked[0];
        if (overrides[oKey]) { var f = ranked.filter(function (x) { return x.d.id === overrides[oKey]; })[0]; if (f) pick = f; }
        pick.m.alts = ranked.filter(function (x) { return x !== pick; }).slice(0, 5).map(function (x) { return { id: x.d.id, name: x.d.n }; });
        pick.m.target = { kcal: Math.round(tgt.kcal), protein: Math.round(tgt.prot) };
        var mp = (pick.d.i.filter(function (it) { return it[2] === 'p'; })[0] || [])[0];
        if (mp) usedProt[mp] = true;
        usedDish[pick.d.id] = true;
        weekUse[pick.d.id] = (weekUse[pick.d.id] || 0) + 1;
        meals.push(pick.m);
      });
      meals = meals.filter(Boolean);
      rebalance(meals, sd);
      slots.forEach(function (sl) { var m = meals.filter(function (x) { return x.slot === sl.key; })[0]; if (m) { recent[sl.key] = [m.dishId].concat(recent[sl.key] || []).slice(0, 2); } });
      days.push(finishDay(di, meals, sd));
    }
    return { days: days, settings: s, seed: seed, flags: weekFlags(days, s) };
  }

  // Energy short after portioning: add cooking fat to the main meals (up to 2 tsp each),
  // then a little more starch where the diabetes cap allows.
  function rebalance(meals, s) {
    function total() { var t = 0; meals.forEach(function (m) { t += m.nut.kcal; }); return t; }
    var lo = s.kcalLo || s.kcal * 0.9;
    var guard = 0;
    while (total() < Math.min(lo + 30, s.kcal) && guard++ < 8) {
      var changed = false;
      meals.forEach(function (m) {
        if (total() >= Math.min(lo + 30, s.kcal)) return;
        var oil = m.items.filter(function (it) { return it.role === 'o'; })[0];
        var main = m.slotType === 'B' || m.slotType === 'M';
        if (oil && main && oil.extra === undefined) { oil.extra = 4.5; oil.grams += 4.5; changed = true; }
        else if (oil && main && oil.extra < 13.5) { oil.extra += 4.5; oil.grams += 4.5; changed = true; }
        recompute(m, s);
      });
      if (!changed) break;
    }
    guard = 0;
    while (total() < lo && guard++ < 4) {
      var any = false;
      meals.forEach(function (m) {
        if (total() >= lo) return;
        var st = m.items.filter(function (it) { return it.role === 's'; })[0];
        if (!st) return;
        var f = BY_ID[st.id];
        var stepG = CUP_FOODS.indexOf(st.id) >= 0 ? f.portions.cup / 4 : (st.id === 'pandesal' ? 15 : 10);
        var carbAdd = f.per100.carb * stepG / 100;
        var cap = s.dm ? ((m.slotType === 'B' || m.slotType === 'M') ? s.carbMeal : s.carbSnack) : null;
        if (cap && m.nut.carb + carbAdd > cap) return;
        if (s.lowProt && s.protHi && dayProtein(meals) + f.per100.protein * stepG / 100 > s.protHi) return;
        st.grams += stepG; any = true; recompute(m, s);
      });
      if (!any) break;
    }
  }
  function dayProtein(meals) { var t = 0; meals.forEach(function (m) { t += m.nut.protein; }); return t; }
  function recompute(m, s) {
    var withN = m.items.map(function (it) { return { n: itemNut(it.id, it.grams, s.leach && it.role === 'v') }; });
    var fl = m.nut.fluid;
    m.nut = sum(withN); m.nut.fluid = fl;
    m.items.forEach(function (it) { var nm = itemName(it); it.text = (measure(it.id, it.grams) + (nm ? ' ' + nm : '')).trim(); });
    m.text = m.items.filter(function (it) { return it.role !== 'x' || SHOW_X.indexOf(it.id) >= 0; }).map(function (it) { return it.text; }).join(' · ');
  }

  function finishDay(di, meals, s) {
    var t = { kcal: 0, protein: 0, carb: 0, sodium: 0, potassium: 0, phosphorus: 0, fluid: 0, unknown: [] };
    meals.forEach(function (m) {
      ['kcal', 'protein', 'carb', 'sodium', 'potassium', 'phosphorus', 'fluid'].forEach(function (k) { t[k] += m.nut[k] || 0; });
      (m.nut.unknown || []).forEach(function (u) { if (t.unknown.indexOf(u) < 0) t.unknown.push(u); });
    });
    var seasonMg = Math.max(0, Math.floor((s.na - t.sodium) / 50) * 50);
    var flags = [];
    if (s.kcalLo && t.kcal < s.kcalLo - 25) flags.push({ level: 'warn', key: 'kcal', text: 'Energy about ' + Math.round(s.kcalLo - t.kcal) + ' kcal below the target. Add a starch snack (for example ' + s.cu.starchEx + ')' + (s.dm ? ' and keep carbohydrate per meal within the limit.' : '.') });
    if (s.kcalHi && t.kcal > s.kcalHi + 50) flags.push({ level: 'warn', key: 'kcal', text: 'Energy about ' + Math.round(t.kcal - s.kcalHi) + ' kcal above the target: use the smaller rice portion.' });
    if (s.protLo && t.protein < s.protLo - 3) flags.push({ level: 'warn', key: 'protein', text: 'Protein ' + Math.round(s.protLo - t.protein) + ' g below the target.' });
    if (s.protHi && t.protein > s.protHi + 3) flags.push({ level: s.lowProt ? 'high' : 'warn', key: 'protein', text: 'Protein ' + Math.round(t.protein - s.protHi) + ' g above the target' + (s.lowProt ? ': rice and vegetables alone carry this much protein. Ask the dietitian about ' + s.cu.lpEx + '.' : '.') });
    if (s.kDay && t.potassium > s.kDay) flags.push({ level: 'high', key: 'potassium', text: 'Potassium ' + Math.round(t.potassium - s.kDay) + ' mg above the limit: swap the highest-potassium meal.' });
    if (s.p && t.phosphorus > s.p) flags.push({ level: 'high', key: 'phosphorus', text: 'Phosphorus ' + Math.round(t.phosphorus - s.p) + ' mg above the limit: take binders with meals as prescribed.' });
    if (t.sodium > s.na) flags.push({ level: 'high', key: 'sodium', text: 'Sodium from food alone is above the limit: no added ' + sauceWords(s) + ' today.' });
    if (s.fluid && t.fluid > s.fluid * 0.6) flags.push({ level: 'warn', key: 'fluid', text: (s.tex >= 2 ? 'Soups, ' + s.cu.porridge + ' and blending liquid use ' : 'Soups use ') + '' + Math.round(t.fluid) + ' of ' + s.fluid + ' mL: drink less water today.' });
    var carbOver = s.dm ? meals.filter(function (m) { var main = m.slotType === 'B' || m.slotType === 'M'; return m.nut.carb > (main ? s.carbMeal : s.carbSnack) + 5; }) : [];
    if (carbOver.length) flags.push({ level: 'warn', key: 'carb', text: 'Carbohydrate is above the per-meal limit at ' + carbOver.map(function (m) { return m.slotLabel.toLowerCase(); }).join(', ') + '.' });
    return {
      index: di, label: DAYS[di], dialysis: s.hdDays.indexOf(di) >= 0, meals: meals,
      limits: { potassium: s.kDay, kAllow: s.kAllow, kSlots: s.kSlots, protein: Math.round(s.prot), longGap: s.longGapDay === di },
      totals: { kcal: Math.round(t.kcal), protein: Math.round(t.protein), carb: Math.round(t.carb), sodium: Math.round(t.sodium), potassium: Math.round(t.potassium), phosphorus: Math.round(t.phosphorus), fluid: Math.round(t.fluid), unknown: t.unknown },
      seasoning: { sodiumMg: seasonMg, parts: seasonMg >= 200 ? seasoningParts(seasonMg, s) : [], text: seasoningText(seasonMg, s) },
      flags: flags
    };
  }

  // Sodium left for cooking, in household terms (USDA: salt 2,325 mg/tsp, patis ~1,410 mg/tbsp, low-sodium toyo ~575 mg/tbsp)
  function cap(t) { return t.charAt(0).toUpperCase() + t.slice(1); }
  // Seasonings this patient may use: the cuisine's own sauces minus anything on the avoid list
  // (patis and fish sauce are fish; soy sauce is soy and wheat). Jan 1 2027.
  function seasonings(s) {
    var w = s && s.cu ? s.cu.sauce : 'patis', av = (s && s.avoid) || {}, other = (s && s.otherAvoid) || [];
    function named(re) { return other.some(function (o) { return re.test(o); }); }
    var out = [{ id: 'salt', name: 'salt' }];
    if ((w === 'patis' || w === 'fish') && !av.fish && !named(/patis|fish/)) out.push({ id: 'patis', name: w === 'fish' ? 'fish sauce' : 'patis' });
    if ((w === 'patis' || w === 'soy') && !av.soy && !av.gluten && !named(/toyo|soy|gluten|wheat/)) out.push({ id: 'toyo', name: w === 'soy' ? 'soy sauce' : 'toyo' });
    return out;
  }
  function seasoningNames(s, joiner) {
    var n = seasonings(s).map(function (x) { return x.name; });
    return n.length < 2 ? n[0] : n.slice(0, -1).join(', ') + ' ' + (joiner || 'or') + ' ' + n[n.length - 1];
  }
  function sauceWords(s) { return seasoningNames(s, 'or'); }
  // Every amount is rounded DOWN to a kitchen measure, so it never carries more sodium than is left.
  function seasoningParts(mg, s) {
    var out = [];
    seasonings(s).forEach(function (x) {
      if (x.id === 'toyo' && s && s.cu && s.cu.sauce === 'patis') return; // the household list keeps salt or patis, as before
      var perTsp = x.id === 'salt' ? 2325 : x.id === 'patis' ? 1410 / 3 : BY_ID.toyo.per100.sodium * BY_ID.toyo.portions.tbsp / 300;
      var step = x.id !== 'salt' ? 0.5 : mg / perTsp >= 0.25 ? 0.25 : 0.125, tsp = Math.floor(mg / perTsp / step + 1e-9) * step;
      if (tsp > 0 && x.id !== 'salt' && tsp >= 1.5) tsp = Math.floor(tsp / 1.5) * 1.5; // half tablespoons
      if (tsp <= 0) return;
      out.push({ id: x.id, name: x.name, tsp: tsp, sodiumMg: Math.round(tsp * perTsp), text: (x.id !== 'salt' && tsp >= 1.5 ? frac(tsp / 3) + ' tbsp ' : (tsp === 0.125 ? '1/8' : frac(tsp)) + ' tsp ') + x.name });
    });
    return out;
  }
  function seasoningText(mg, s) {
    var parts = mg >= 200 ? seasoningParts(mg, s) : [];
    if (!parts.length) return mg >= 200 ? 'About ' + mg + ' mg sodium left for cooking: less than the smallest spoon measure, so add no ' + sauceWords(s) + ' today.' : 'No room for added ' + sauceWords(s) + ' today.';
    return 'About ' + mg.toLocaleString('en-US') + ' mg sodium left for cooking: no more than ' + parts.map(function (x) { return x.text; }).join(', or ') + ', for the whole day. Serve the patient\'s portion before the family\'s seasoning goes in.';
  }

  function weekFlags(days, s) {
    var out = [];
    var short = days.filter(function (d) { return d.flags.some(function (f) { return f.key === 'kcal' && /below/.test(f.text); }); }).length;
    if (short >= 4) out.push('Energy falls short on ' + short + ' of 7 days with these limits. Ask the dietitian about energy-dense, low-potassium foods (' + s.cu.energyEx + ').');
    return out;
  }

  // ───────────────────────── Formula plans: tube feeding and full liquid ─────────────────────────
  // Formula composition per 1,000 mL. These are APPROXIMATE values for each type of formula
  // (not a brand): the page asks the clinician to replace them with the label of the product
  // actually used. "blend" (home blenderized / osterized feeding) is computed from the food table.
  var FORMULAS = {
    standard: { label: 'Standard (1.0 kcal/mL)', kcalMl: 1.0, protein: 44, carb: 155, sodium: 930, potassium: 1570, phosphorus: 760, water: 835 },
    renal_hd: { label: 'Renal, for dialysis (1.8 kcal/mL, higher protein, low electrolyte)', kcalMl: 1.8, protein: 81, carb: 161, sodium: 1060, potassium: 1060, phosphorus: 720, water: 727 },
    renal_lp: { label: 'Renal, low protein (1.8 kcal/mL, for CKD not on dialysis)', kcalMl: 1.8, protein: 45, carb: 196, sodium: 790, potassium: 1120, phosphorus: 720, water: 738 },
    diabetes: { label: 'Diabetes-specific (1.2 kcal/mL, lower carbohydrate)', kcalMl: 1.2, protein: 60, carb: 114, sodium: 1100, potassium: 1900, phosphorus: 800, water: 805 },
    blend: { label: 'Home blenderized (osterized) feeding, made from the food table', blend: true }
  };

  // Home blend: rice + one protein food + cooked low-potassium vegetables + oil, blended with
  // water to about 1 kcal/mL so it passes the tube. Protein food follows the allergy filters.
  function blendRecipe(s) {
    var pf = !s.avoid.chicken ? 'chicken_breast' : !s.avoid.fish ? 'tilapia' : !s.avoid.egg ? 'egg' : 'tofu';
    var veg = s.k && s.k <= 2500 ? [['sayote', 150]] : [['sayote', 100], ['carrot', 50]];
    var oilG = Math.round(s.kcal * 0.25 / 8.84);
    var items = [['rice_ck', 300, 's'], [pf, 100, 'p']].concat(veg.map(function (v) { return [v[0], v[1], 'v']; })).concat([['oil', oilG, 'o']]);
    for (var pass = 0; pass < 4; pass++) {
      var n = sum(items.map(function (it) { return { n: itemNut(it[0], it[1], s.leach && it[2] === 'v') }; }));
      var pi = items[1], pProt = itemNut(pi[0], pi[1]).protein;
      pi[1] = Math.max(0, Math.round((s.prot - (n.protein - pProt)) / (BY_ID[pi[0]].per100.protein / 100) / 5) * 5);
      n = sum(items.map(function (it) { return { n: itemNut(it[0], it[1], s.leach && it[2] === 'v') }; }));
      var ri = items[0], rK = itemNut('rice_ck', ri[1]).kcal;
      ri[1] = Math.max(80, Math.round((s.kcal - (n.kcal - rK)) / (BY_ID.rice_ck.per100.kcal / 100) / 5) * 5);
    }
    var withN = items.map(function (it) { return { id: it[0], g: it[1], role: it[2], n: itemNut(it[0], it[1], s.leach && it[2] === 'v') }; });
    var tot = sum(withN), solids = 0;
    withN.forEach(function (it) { solids += it.g; });
    var water = Math.max(0, Math.round((tot.kcal - solids) / 50) * 50);
    var vol = solids + water;
    return {
      protein: pf, items: withN.map(function (it) { var nm = shortName(it.id); return { id: it.id, grams: it.g, text: (measure(it.id, it.g) + (nm ? ' ' + nm : '')).trim() + ' (' + Math.round(it.g) + ' g)' }; }),
      water: water, volume: vol,
      per1000: { kcalMl: tot.kcal / vol, protein: tot.protein / vol * 1000, carb: tot.carb / vol * 1000, sodium: tot.sodium / vol * 1000, potassium: tot.potassium / vol * 1000, phosphorus: tot.phosphorus / vol * 1000, water: (water + solids * 0.75) / vol * 1000 }
    };
  }

  function clock(h) { h = ((h % 24) + 24) % 24; var hh = Math.floor(h), mm = Math.round((h - hh) * 60); if (mm === 60) { hh = (hh + 1) % 24; mm = 0; } var ap = hh < 12 ? 'AM' : 'PM', h12 = hh % 12 || 12; return h12 + ':' + (mm < 10 ? '0' : '') + mm + ' ' + ap; }

  // opts: { mode: 'tube'|'oral', route, formula, method: 'bolus'|'continuous', feeds, hours, flush, label: {kcalMl, protein, carb, sodium, potassium, phosphorus} }
  function feeding(profile, opts) {
    foods();
    opts = opts || {};
    var s = settings(profile);
    var oral = opts.mode === 'oral';
    var key = FORMULAS[opts.formula] ? opts.formula : (s.hdDays.length || (profile && profile.dialysis) ? 'renal_hd' : s.lowProt ? 'renal_lp' : 'standard');
    if (oral && key === 'blend') key = 'standard';
    var F = FORMULAS[key], recipe = null, lab = {};
    if (F.blend) { recipe = blendRecipe(s); lab = recipe.per1000; }
    else { for (var k in F) lab[k] = F[k]; var L = opts.label || {}; ['kcalMl', 'protein', 'carb', 'sodium', 'potassium', 'phosphorus'].forEach(function (k) { var v = Number(L[k]); if (isFinite(v) && v > 0) lab[k] = v; }); }
    var cont = !oral && opts.method === 'continuous';
    var feeds = Math.max(3, Math.min(8, Math.round(Number(opts.feeds) || (oral ? 5 : 6))));
    var hours = Math.max(8, Math.min(24, Math.round(Number(opts.hours) || 20)));
    var flush = oral ? 0 : Math.max(0, Math.min(100, Math.round(Number(opts.flush) >= 0 && opts.flush !== '' && opts.flush !== undefined ? Number(opts.flush) : 30)));
    var volume = s.kcal / lab.kcalMl, perFeed = null, rate = null, schedule = [];
    if (cont) {
      rate = Math.max(5, Math.round(volume / hours / 5) * 5); volume = rate * hours;
      var start = 18; // overnight-friendly default start: 6:00 PM
      schedule.push({ time: clock(start), text: 'Start the pump at ' + rate + ' mL/hour' });
      schedule.push({ time: clock(start + hours), text: 'Stop' + (hours < 24 ? ' (' + (24 - hours) + ' hours off the pump)' : '') });
    } else {
      perFeed = Math.max(oral ? 50 : 50, Math.round(volume / feeds / 10) * 10); volume = perFeed * feeds;
      // whole-hour steps from 6:00 AM: 6 feeds = every 3 hours to 9:00 PM, 5 = every 4 hours to 10:00 PM
      var step = feeds <= 6 ? Math.min(8, Math.floor(16 / (feeds - 1))) : 3;
      for (var i = 0; i < feeds; i++) schedule.push({ time: clock(6 + i * step), text: (oral ? 'Drink ' : 'Give ') + perFeed + ' mL' });
    }
    var tot = {
      kcal: Math.round(volume * lab.kcalMl), protein: Math.round(volume * lab.protein / 1000), carb: Math.round(volume * lab.carb / 1000),
      sodium: Math.round(volume * lab.sodium / 1000), potassium: Math.round(volume * lab.potassium / 1000), phosphorus: Math.round(volume * lab.phosphorus / 1000)
    };
    var nFlush = cont ? Math.ceil(hours / 4) : feeds * 2;
    var fl = { formula: Math.round(volume), flushes: flush * nFlush, flushCount: nFlush, total: Math.round(volume) + flush * nFlush, freeWater: Math.round(volume * (lab.water || 800) / 1000) + flush * nFlush };
    var flags = [];
    if (s.kcalLo && tot.kcal < s.kcalLo - 25) flags.push({ level: 'warn', key: 'kcal', text: 'Energy ' + (s.kcalLo - tot.kcal) + ' kcal below the target.' });
    if (s.protLo && tot.protein < s.protLo - 3) flags.push({ level: 'warn', key: 'protein', text: 'Protein ' + (s.protLo - tot.protein) + ' g below the target with this formula: ' + (key === 'renal_lp' && !s.lowProt ? 'use a dialysis renal formula, or ' : '') + 'ask the dietitian about a protein module.' });
    var dial = !!(profile && profile.dialysis) || s.hdDays.length > 0;
    if (s.protHi && tot.protein > s.protHi + 3) flags.push({ level: s.lowProt ? 'high' : 'warn', key: 'protein', text: 'Protein ' + (tot.protein - s.protHi) + ' g above the target: ' + (dial ? 'the volume is set by the energy target; on dialysis this is usually acceptable, so confirm it with the dietitian.' : key === 'renal_lp' ? 'review the volume with the dietitian.' : 'a low-protein renal formula fits this prescription better.') });
    if (s.k && tot.potassium > s.k) flags.push({ level: 'high', key: 'potassium', text: 'Potassium ' + (tot.potassium - s.k) + ' mg above the limit: a renal (low-electrolyte) formula fits better.' });
    if (s.p && tot.phosphorus > s.p) flags.push({ level: 'high', key: 'phosphorus', text: 'Phosphorus ' + (tot.phosphorus - s.p) + ' mg above the limit.' });
    if (tot.sodium > s.na) flags.push({ level: 'high', key: 'sodium', text: 'Sodium ' + (tot.sodium - s.na) + ' mg above the limit.' });
    if (s.dm && key !== 'diabetes' && key !== 'renal_hd' && key !== 'renal_lp') flags.push({ level: 'warn', key: 'carb', text: 'Diabetes: ' + tot.carb + ' g carbohydrate a day. A diabetes-specific or renal formula has less; check blood sugar as advised.' });
    if (s.fluid && fl.total > s.fluid) flags.push({ level: 'high', key: 'fluid', text: 'Formula and flushes give ' + fl.total + ' mL, above the ' + s.fluid + ' mL allowance. ' + (F.blend ? 'A home blend needs about 1 mL of water per kcal to pass the tube; a 1.8–2.0 kcal/mL renal formula fits the allowance better.' : lab.kcalMl < 1.8 ? 'A 1.8–2.0 kcal/mL renal formula needs less volume.' : 'Agree the flush volume with the team; medicine flushes add more.') });
    return {
      mode: oral ? 'oral' : 'tube', route: opts.route || 'ngt', formula: key, formulaLabel: F.label, label: lab, recipe: recipe,
      method: cont ? 'continuous' : 'bolus', feeds: cont ? null : feeds, hours: cont ? hours : null, perFeed: perFeed, rate: rate, flush: flush,
      volume: Math.round(volume), schedule: schedule, totals: tot, fluid: fl, flags: flags, settings: s,
      targets: { kcal: Math.round(s.kcal), protein: Math.round(s.prot) }
    };
  }

  root.RCMMealPlan = { CUISINES: CUISINES, CUISINE_ORDER: CUISINE_ORDER, cuisine: cuisineOf, build: build, feeding: feeding, FORMULAS: FORMULAS, TEXTURES: TEXTURES, TXMAX: TXMAX, settings: settings, seasoningNames: seasoningNames, seasoningText: seasoningText, seasoningParts: seasoningParts, DISHES: D, dishTags: function (d) { foods(); return dishTags(d); }, allowed: function (d, p) { foods(); return allowed(d, settings(p)); }, DAYS: DAYS };
  if (typeof module !== 'undefined' && module.exports) module.exports = root.RCMMealPlan;
})(typeof window !== 'undefined' ? window : globalThis);
