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
    if (swapped) c.n = d.n.replace(/cucumber-tomato salad|cucumber/i, 'soft-cooked sayote');
    if (d.id === 'apple') c.n = L >= 3 ? 'Applesauce (peeled, cooked)' : 'Stewed apple (peeled)';
    if (d.id === 'oatmeal-apple') c.n = L >= 3 ? 'Smooth oatmeal with applesauce' : 'Oatmeal with stewed apple';
    return c;
  }

  // Allergen and preference tags, derived from foods so a dish cannot be mislabeled.
  var FOOD_TAGS = {
    fish: ['tilapia', 'bangus', 'galunggong', 'mackerel', 'tuna', 'salmon', 'patis', 'tinapa', 'tuyo', 'dilis', 'sardines_oil', 'sardines_tomato', 'tuna_water', 'tuna_oil', 'bagoong_isda', 'fishball'],
    shellfish: ['shrimp', 'squid', 'crab', 'mussels', 'clams', 'bagoong', 'oyster_sauce'],
    egg: ['egg', 'egg_white', 'egg_yolk', 'duck_egg', 'quail_egg', 'mayonnaise'],
    dairy: ['milk', 'evap', 'condensed', 'milk_powder', 'cream', 'cheddar', 'cheese_process', 'butter', 'butter_unsalted', 'yogurt', 'parmesan', 'buttermilk'],
    nuts: ['peanuts', 'peanut_butter', 'walnuts', 'pecans', 'pine_nuts'],
    soy: ['tofu', 'toyo', 'toyo_low'],
    gluten: ['pandesal', 'bread_white', 'bread_wheat', 'flour', 'spaghetti', 'misua', 'canton', 'wrappers', 'bread_crumbs', 'crackers', 'toyo', 'toyo_low', 'barley', 'oats'],
    pork: ['pork', 'ground_pork', 'pork_belly', 'pork_hock', 'pork_liver', 'longganisa', 'tocino', 'chorizo', 'bacon', 'ham', 'chicharon', 'luncheon', 'hotdog'],
    beef: ['beef', 'ground_beef', 'beef_shank', 'oxtail', 'tripe', 'corned_beef', 'tapa'],
    chicken: ['chicken', 'chicken_breast', 'chicken_thigh', 'chicken_wing', 'chicken_liver', 'chicken_gizzard', 'chicken_skin']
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
  var PIECE_FOODS = { egg: 'egg', egg_white: 'egg white', pandesal: 'pandesal', bread_white: 'slice bread' };
  var CUP_FOODS = ['rice_ck', 'sayote', 'upo', 'cabbage', 'pechay', 'napa', 'sitaw', 'talong', 'ampalaya', 'labanos', 'pineapple', 'watermelon', 'papaya_ripe', 'grapes', 'singkamas', 'mango'];
  function measure(id, g) {
    var f = BY_ID[id];
    if (PIECE_FOODS[id]) {
      var per = id === 'bread_white' ? f.portions.slice : f.portions.pc;
      var n = g / per, lbl = PIECE_FOODS[id];
      var txt = frac(Math.round(n * 2) / 2);
      return txt + ' ' + lbl + (n > 1.25 && lbl.slice(-1) !== 's' ? 's' : '');
    }
    if (CUP_FOODS.indexOf(id) >= 0 && f.portions.cup) {
      return frac(Math.round(g / f.portions.cup * 4) / 4) + ' cup';
    }
    if (id === 'oil' || id === 'butter_unsalted') return frac(Math.round(g / 4.5 * 2) / 2) + ' tsp';
    if (id === 'toyo' || id === 'vinegar' || id === 'calamansi' || id === 'sugar' || id === 'brown_sugar') return frac(Math.round(g / 5 * 2) / 2) + ' tsp';
    return Math.round(g) + ' g';
  }
  function shortName(id) {
    var f = BY_ID[id];
    var names = { rice_ck: 'cooked rice', toyo: 'toyo', butter_unsalted: 'unsalted butter', oil: 'oil', chicken_breast: 'chicken breast (raw weight)', chicken_thigh: 'chicken thigh (raw weight)', pork: 'lean pork (raw weight)', beef: 'lean beef (raw weight)', tilapia: 'tilapia (raw weight)', bangus: 'bangus (raw weight)', galunggong: 'galunggong (raw weight)', tofu: 'tokwa', monggo_dry: 'dry monggo', sotanghon: 'dry sotanghon', bihon: 'dry bihon', spaghetti: 'dry macaroni', oats: 'rolled oats', egg_white: '', egg: '', pandesal: '', bread_white: '', crackers: 'crackers', cassava: 'cassava', kamote: 'kamote', sago: 'dry sago', papaya_ripe: 'ripe papaya', napa: 'pechay Baguio' };
    if (names[id] !== undefined) return names[id];
    var nm = f.name.replace(/,.*$/, ''), par = nm.match(/\(([^)\/]+)\)$/);
    if (par && !/e\.g\./.test(par[1])) return par[1].toLowerCase();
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
    var items = d.i.map(function (it) { return { id: it[0], g: it[1], role: it[2] }; });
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
    var withN = items.map(function (it) { var n = itemNut(it.id, it.g, s.leach && it.role === 'v'); return { id: it.id, g: it.g, role: it.role, n: n }; });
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
      if (add && s.fluid) notes.push((s.tex >= 3 ? 'Lugaw and blending liquid' : 'Rice cooked as lugaw') + ': about ' + add + ' mL more fluid.');
      if (s.tex >= 3 && /sayote|cabbage|pechay|upo|talong|sitaw|ampalaya/.test(d.i.map(function (it) { return it[0]; }).join(' '))) notes.push('Blend the vegetables smooth, with the meat or on their own.');
    }
    if (d.note && s.k) notes.push(d.note);
    if (s.leach && items.some(function (it) { return it.role === 'v' && BY_ID[it.id].leach; })) notes.push('Leach the vegetables: cut, soak 2 hours, boil in fresh water, drain.');
    if (d.fl && s.fluid) notes.push('The ' + (d.lugaw ? 'lugaw' : d.fl >= 200 ? 'soup' : 'broth') + ' counts as about ' + d.fl + ' mL of fluid.');
    if (slot.dialysis && slot.session === 'night') notes.push('Eat it early in the night session, not near the end, if the unit allows food; keep it light so sleep comes easily after the run. Skip it if blood pressure tends to drop during dialysis.');
    else if (slot.dialysis) notes.push('Eat early in the session or right after it, if the unit allows food. Skip it if blood pressure tends to drop during dialysis.');
    if (slot.early) notes.push('Eat about 1 to 2 hours before leaving for dialysis, a regular-sized meal but not a heavy one, so nothing large is digesting during the run.');
    if (slot.dialysis && s.p) notes.push('Take the phosphate binder with this snack.');
    return {
      slot: slot.key, slotType: slot.type, slotLabel: slot.label, dishId: d.id, name: d.n,
      items: withN.map(function (it) { var nm = shortName(it.id), m = measure(it.id, it.g); return { id: it.id, grams: it.g, role: it.role, text: (m + (nm ? ' ' + nm : '')).trim() }; }),
      text: withN.filter(function (it) { return it.role !== 'x' || SHOW_X.indexOf(it.id) >= 0; }).map(function (it) { var nm = shortName(it.id); return (measure(it.id, it.g) + (nm ? ' ' + nm : '')).trim(); }).join(' · '),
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

  function candidates(type, s) {
    return D.filter(function (d) {
      if (d.t !== type) return false;
      if (s.tex ? (TXMAX[d.id] || 0) < s.tex : d.txOnly) return false;
      if (!allowed(d, s)) return false;
      return true;
    }).map(function (d) { return texDish(d, s.tex); });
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
    var seed = hash(JSON.stringify([profile && profile.seedKey || '', s.kcal | 0, s.prot | 0, s.k, s.p, s.mode, Object.keys(s.avoid).sort(), s.hdDays, s.budget].concat(s.tex ? [s.tex] : []))) ^ (opts.seed || 0);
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
    m.items.forEach(function (it) { var nm = shortName(it.id); it.text = (measure(it.id, it.grams) + (nm ? ' ' + nm : '')).trim(); });
    m.text = m.items.filter(function (it) { return it.role !== 'x' || SHOW_X.indexOf(it.id) >= 0; }).map(function (it) { return it.text; }).join(' · ');
  }

  function finishDay(di, meals, s) {
    var t = { kcal: 0, protein: 0, carb: 0, sodium: 0, potassium: 0, phosphorus: 0, fluid: 0, unknown: [] };
    meals.forEach(function (m) {
      ['kcal', 'protein', 'carb', 'sodium', 'potassium', 'phosphorus', 'fluid'].forEach(function (k) { t[k] += m.nut[k] || 0; });
      (m.nut.unknown || []).forEach(function (u) { if (t.unknown.indexOf(u) < 0) t.unknown.push(u); });
    });
    var seasonMg = Math.max(0, Math.round((s.na - t.sodium) / 50) * 50);
    var flags = [];
    if (s.kcalLo && t.kcal < s.kcalLo - 25) flags.push({ level: 'warn', key: 'kcal', text: 'Energy about ' + Math.round(s.kcalLo - t.kcal) + ' kcal below the target. Add a starch snack (for example ½ cup rice or 1 pandesal)' + (s.dm ? ' and keep carbohydrate per meal within the limit.' : '.') });
    if (s.kcalHi && t.kcal > s.kcalHi + 50) flags.push({ level: 'warn', key: 'kcal', text: 'Energy about ' + Math.round(t.kcal - s.kcalHi) + ' kcal above the target: use the smaller rice portion.' });
    if (s.protLo && t.protein < s.protLo - 3) flags.push({ level: 'warn', key: 'protein', text: 'Protein ' + Math.round(s.protLo - t.protein) + ' g below the target.' });
    if (s.protHi && t.protein > s.protHi + 3) flags.push({ level: s.lowProt ? 'high' : 'warn', key: 'protein', text: 'Protein ' + Math.round(t.protein - s.protHi) + ' g above the target' + (s.lowProt ? ': rice and vegetables alone carry this much protein. Ask the dietitian about low-protein rice or more sotanghon, sago and cassava.' : '.') });
    if (s.kDay && t.potassium > s.kDay) flags.push({ level: 'high', key: 'potassium', text: 'Potassium ' + Math.round(t.potassium - s.kDay) + ' mg above the limit: swap the highest-potassium meal.' });
    if (s.p && t.phosphorus > s.p) flags.push({ level: 'high', key: 'phosphorus', text: 'Phosphorus ' + Math.round(t.phosphorus - s.p) + ' mg above the limit: take binders with meals as prescribed.' });
    if (t.sodium > s.na) flags.push({ level: 'high', key: 'sodium', text: 'Sodium from food alone is above the limit: no added salt, patis or toyo today.' });
    if (s.fluid && t.fluid > s.fluid * 0.6) flags.push({ level: 'warn', key: 'fluid', text: (s.tex >= 2 ? 'Soups, lugaw and blending liquid use ' : 'Soups use ') + '' + Math.round(t.fluid) + ' of ' + s.fluid + ' mL: drink less water today.' });
    var carbOver = s.dm ? meals.filter(function (m) { var main = m.slotType === 'B' || m.slotType === 'M'; return m.nut.carb > (main ? s.carbMeal : s.carbSnack) + 5; }) : [];
    if (carbOver.length) flags.push({ level: 'warn', key: 'carb', text: 'Carbohydrate is above the per-meal limit at ' + carbOver.map(function (m) { return m.slotLabel.toLowerCase(); }).join(', ') + '.' });
    return {
      index: di, label: DAYS[di], dialysis: s.hdDays.indexOf(di) >= 0, meals: meals,
      limits: { potassium: s.kDay, kAllow: s.kAllow, kSlots: s.kSlots, protein: Math.round(s.prot), longGap: s.longGapDay === di },
      totals: { kcal: Math.round(t.kcal), protein: Math.round(t.protein), carb: Math.round(t.carb), sodium: Math.round(t.sodium), potassium: Math.round(t.potassium), phosphorus: Math.round(t.phosphorus), fluid: Math.round(t.fluid), unknown: t.unknown },
      seasoning: { sodiumMg: seasonMg, text: seasoningText(seasonMg) },
      flags: flags
    };
  }

  // Sodium left for cooking, in household terms (USDA: salt 2,325 mg/tsp, patis ~1,410 mg/tbsp, low-sodium toyo ~575 mg/tbsp)
  function seasoningText(mg) {
    if (mg < 200) return 'No room for added salt, patis or toyo today.';
    var saltTsp = mg / 2325;
    return 'About ' + mg.toLocaleString('en-US') + ' mg sodium left for cooking: roughly ' + frac(Math.max(0.25, Math.floor(saltTsp * 4) / 4)) + ' tsp salt, or ' + frac(Math.max(0.5, Math.floor(mg / 1410 * 2) / 2)) + ' tbsp patis, for the whole day. Serve the patient\'s portion before the family\'s seasoning goes in.';
  }

  function weekFlags(days, s) {
    var out = [];
    var short = days.filter(function (d) { return d.flags.some(function (f) { return f.key === 'kcal' && /below/.test(f.text); }); }).length;
    if (short >= 4) out.push('Energy falls short on ' + short + ' of 7 days with these limits. Ask the dietitian about energy-dense, low-potassium foods (oil, sago, sotanghon, cassava).');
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

  root.RCMMealPlan = { build: build, feeding: feeding, FORMULAS: FORMULAS, TEXTURES: TEXTURES, TXMAX: TXMAX, settings: settings, DISHES: D, dishTags: function (d) { foods(); return dishTags(d); }, allowed: function (d, p) { foods(); return allowed(d, settings(p)); }, DAYS: DAYS };
  if (typeof module !== 'undefined' && module.exports) module.exports = root.RCMMealPlan;
})(typeof window !== 'undefined' ? window : globalThis);
