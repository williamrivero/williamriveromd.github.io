// Tests for assets/ckd-nutrition-core.js + assets/ckd-foods.js
// Run: node tests/ckd_nutrition_core.test.cjs   (exits 1 on any failure)
const path = require('path');
const N = require(path.join(__dirname, '..', 'assets', 'ckd-nutrition-core.js'));
const F = require(path.join(__dirname, '..', 'assets', 'ckd-foods.js'));
let fail = 0, pass = 0;
function ok(cond, msg) { if (cond) pass++; else { fail++; console.log('FAIL:', msg); } }
function near(a, b, tol, msg) { ok(a !== null && Math.abs(a - b) <= tol, msg + ' (got ' + a + ', want ' + b + '±' + tol + ')'); }
const line = s => N.parseLine(s, F);
const id = s => { const l = line(s); return l && l.food ? l.food.id : null; };

// ── Audit failures (Dec 8 2026) must never come back ──
ok(id('4 cups chicken broth') === 'broth_canned', 'chicken broth is broth, not chicken');
ok(id('1 red bell pepper') === 'bell_pepper', 'bell pepper is not black pepper');
ok(id('1/4 tsp ground black pepper') === 'black_pepper', 'black pepper');
ok(id('100g longganisa') === 'longganisa', 'longganisa recognised');
ok(id('2 tbsp low sodium soy sauce') === 'toyo_low', 'low-sodium soy sauce is its own food');
ok(id('1 cup uncooked rice') === 'rice_raw', 'uncooked rice');
ok(id('2 cups cooked rice') === 'rice_ck', 'cooked rice');
ok(id('2 cups kanin') === 'rice_ck', 'kanin = cooked rice');
ok(id('2 medium eggplants (talong)') === 'talong', 'eggplant is not egg');
ok(id('2 whole eggs') === 'egg', 'eggs');
ok(id('1 tbsp oil') === 'oil', 'oil');
ok(id('boil until tender') === null, '"boil" does not match oil');
ok(id('1 cup coconut milk') === 'coconut_milk', 'coconut milk is not milk');
ok(id('1 cup buko juice') === 'coconut_water', 'buko juice');
ok(id('2 tbsp sinigang mix') === 'sinigang_mix', 'sinigang mix');
ok(id('1 pack sinigang sa sampalok mix') === 'sinigang_mix', 'sinigang sa sampalok mix (not fresh tamarind)');
ok(id('1 tsp salt substitute') === 'salt_sub', 'salt substitute flagged separately from salt');
ok(id('1 sachet Magic Sarap') === 'bouillon', 'Magic Sarap = seasoning granules');
ok(id('3 pcs balimbing') === 'starfruit', 'star fruit');
ok(line('3 pcs balimbing').food.avoid, 'star fruit carries an avoid warning');
ok(id('1 bunch pechay baguio') === 'napa', 'pechay baguio is napa, not pechay');
ok(id('1 bunch pechay') === 'pechay', 'pechay');
ok(id('1 kg pork belly') === 'pork_belly', 'pork belly');
ok(id('500 g pork') === 'pork', 'pork');
ok(id('6 pcs tahong') === 'mussels', 'tahong');
ok(id('2 pcs tilapia') === 'tilapia', 'tilapia');
ok(id('1 can corned beef') === 'corned_beef', 'corned beef');
ok(id('1 tbsp patis (fish sauce)') === 'patis', 'patis with parenthetical');
ok(id('mysterious powder 2 tbsp') === null, 'unknown food stays unmatched');

// ── Quantities and units ──
near(line('300g chicken breast').grams, 300, 0.01, 'grams');
near(line('1 1/2 cups cooked rice').grams, 1.5 * 158, 0.5, 'mixed fraction cups');
near(line('½ cup cooked rice').grams, 79, 0.5, 'unicode half');
near(line('2-3 cloves garlic').grams, 7.5, 0.01, 'range midpoint');
near(line('1 thumb ginger').grams, 15, 0.01, 'thumb of ginger');
near(line('1 tbsp patis').grams, 18, 0.01, 'tbsp patis by its own grams');
near(line('1 kilo pork').grams, 1000, 0.01, 'kilo');
near(line('300g chicken thighs, bone-in').grams, 210, 0.5, 'bone-in edible portion 70%');
ok(line('300g chicken thighs, bone-in').flags.includes('edible-portion'), 'edible-portion flag');
ok(line('salt to taste').flags.includes('assumed-amount'), 'to taste is flagged as assumed');
ok(line('2 stalks tanglad').flags.includes('infusion'), 'lemongrass counted as infusion');
near(line('1 large egg').grams, 50 * 1.35, 0.1, 'size word scales piece');

// ── Nutrients: known values, unknown never 0 ──
const tsal = N.lineNutrients(line('1 tsp salt'));
near(tsal.sodium, 6 * 387.58, 1, 'salt 1 tsp sodium');
const tpat = N.lineNutrients(line('1 tbsp patis'));
near(tpat.sodium, 18 * 78.51, 1, 'patis 1 tbsp sodium');
const tegg = N.lineNutrients(line('1 salted egg'));
ok(tegg.potassium === null && tegg.phosphorus === null, 'label-only food: K and P unknown (null), not 0');
const r1 = N.analyzeRecipe('1 salted egg\n1 cup cooked rice', 1, F);
ok(r1.unknown.potassium.length === 1, 'recipe reports which line has unknown potassium');
ok(r1.perServing.potassium > 0, 'known potassium still summed');
const r2 = N.analyzeRecipe('2 cups rice\nmysterious powder 2 tbsp', 2, F);
ok(r2.unmatched.length === 1, 'unmatched line reported');
ok(r2.unknown.sodium.includes('mysterious powder 2 tbsp'), 'unmatched line listed as unknown sodium');

// Chicken tinola, 4 servings: sanity range per serving
const tinola = N.analyzeRecipe(['300g chicken thighs, bone-in', '1 medium sayote, cubed', '1 cup malunggay leaves', '1 tbsp patis (fish sauce)',
  '3 cloves garlic, minced', '1 medium onion, sliced', '1 thumb-size ginger, julienned', '1 tbsp vegetable oil', '4 cups water', 'salt to taste'].join('\n'), 4, F);
ok(tinola.unmatched.length === 0, 'tinola fully matched: ' + tinola.unmatched.join('; '));
ok(tinola.perServing.sodium > 350 && tinola.perServing.sodium < 600, 'tinola sodium/serving plausible: ' + Math.round(tinola.perServing.sodium));
ok(tinola.perServing.potassium > 150 && tinola.perServing.potassium < 450, 'tinola potassium/serving plausible: ' + Math.round(tinola.perServing.potassium));
near(tinola.fluidPerServing, 240, 1, 'tinola fluid per serving = 1 cup water');
// leaching lowers potassium of leachable vegetables only
const sinig = '400g pork belly\n2 medium tomatoes\n1 medium radish (labanos)\n2 pcs eggplant (talong)\n2 cups kangkong\n1 pack sinigang mix\n6 cups water';
const a = N.analyzeRecipe(sinig, 4, F), b = N.analyzeRecipe(sinig, 4, F, { leach: true });
ok(b.perServing.potassium < a.perServing.potassium, 'leaching lowers potassium');
ok(Math.abs(b.perServing.sodium - a.perServing.sodium) < 0.001, 'leaching leaves sodium alone');
ok(a.unknown.potassium.some(s => /sinigang/.test(s)), 'sinigang mix potassium flagged unknown');

// ── Paprika recipe test (Dec 8 2026): lines written the way online recipes write them ──
const pl = s => N.parseLine(s, F);
const g = s => { const l = pl(s); return l && l.grams !== null ? Math.round(l.grams) : null; };
ok(pl('BEEF PAPPARDELLE') === null && pl('Beef Papaitan Ingredients') === null && pl('To cook the fish:') === null && pl('FILLING') === null, 'section headings are skipped, not counted as food');
ok(pl('Salt') !== null && pl('Pepper') !== null, 'one-word ingredients are not headings');
near(g('1 (28 ounce) can crushed tomatoes'), 794, 2, 'can size in parentheses is used');
near(g('2 (6-ounce) cans solid, waterpacked tuna'), 340, 2, 'per-can weight times count');
near(g('8 unpeeled jumbo shrimp (about 1/2 pound)'), 227, 2, '"about" weight is the total');
near(g('2 skinless salmon fillets 6 ounces each'), 340, 2, '"each" weight times count');
near(g('1/2 box (400g) graham crackers'), 200, 2, 'half of a 400 g box');
near(g('1/4 to 1/2 kg pork tenderloin'), 375, 1, 'fraction range midpoint');
near(g('1-1/2 cups panko bread crumbs'), 162, 2, '1-1/2 is one and a half; panko is dry crumbs');
near(g('1 and 1/2 kilograms beef brisket'), 1500, 1, '"1 and 1/2"');
ok(id('3 cups steamed short grain rice') === 'rice_ck' && id('4 cups day-old rice') === 'rice_ck', 'steamed / day-old rice is cooked rice');
ok(id('1 Knorr beef cube') === 'bouillon' && id('500 g beef cubes') === 'beef', 'bouillon cube vs beef cubes');
ok(id('1.25 tsp Vegeta, vegetable or chicken stock powder') === 'bouillon', 'stock powder is bouillon, not broth');
ok(id('2 cups Shredded Chicken (pre-cooked by boiling chicken breast in water with salt and pepper)') !== 'salt', 'food is read before the note in parentheses');
ok(id('1/3 cup apple cider vinegar') === 'vinegar' && id('½ teaspoon red-pepper flakes') === 'paprika' && id('1 inch piece lemon grass') === 'lemongrass', 'compound names');
ok(id('½ cup peanut oil') === 'oil' && id('3 tablespoons potato starch') === 'cornstarch' && id('1 pack tamarind soup mix') === 'sinigang_mix', 'oil, starch, soup mix');
ok(id('1 teaspoon Italian seasoning') === 'spices_dried', 'Italian seasoning is herbs, not bouillon');
ok(['1/2 cup sweet chili sauce', '4 tablespoons milk chocolate morsels', '1/2 cup dry red wine', '4 tablespoons Knorr Liquid Seasoning', '2 cups water chestnuts'].every(s => !pl(s).food), 'foods not in the table stay unknown, never a wrong match');
ok(pl('napa cabbage (or lettuce, for lining steamer)').grams === null, 'lining or serving-only lines are not counted');
near(g('Juice of 1 lemon'), 45, 1, 'juice of one lemon');
ok(pl('1 cup kosher salt').flags.includes('bulk-salt'), 'brine-size salt is flagged');
ok(pl('Ingredients 2.5 lb chuck beef, cut into 6-8 pieces 1 tbsp salt + black pepper 2 tbsp oil').flags.includes('run-on'), 'several ingredients on one line are flagged');
ok(id('1/2 cup grated parmesan cheese') === 'parmesan' && id('1 cup frozen green peas') === 'peas' && id('3 tablespoons Worcestershire sauce') === 'worcestershire' && id('1 cup kimchi') === 'kimchi', 'new foods');
near(g('1 bunch green beans'), 250, 1, 'bunch of green beans');

// ── Targets (KDIGO 2024 / KDOQI 2020) ──
let t = N.targets({ stage: 'g4', weight: 60, height: 160, sex: 'F' });
ok(t.protein.lo === 48 && t.protein.hi === 48, 'G4 default 0.8 g/kg (KDIGO 2024)');
t = N.targets({ stage: 'g4', weight: 60, height: 160, sex: 'F', proteinStrategy: 'lpd' });
ok(t.protein.lo === 33 && t.protein.hi === 36, 'LPD 0.55–0.6 g/kg');
t = N.targets({ stage: 'g4', weight: 60, height: 160, sex: 'F', proteinStrategy: 'vlpd' });
ok(t.protein.lo === 17 && t.protein.hi === 26, 'VLPD 0.28–0.43 g/kg');
t = N.targets({ stage: 'pd', weight: 60, height: 160, sex: 'M' });
ok(t.protein.lo === 60 && t.protein.hi === 72, 'PD 1.0–1.2 g/kg (KDOQI 2020)');
ok(t.potassium.restrict === false, 'PD without high K: no potassium restriction');
t = N.targets({ stage: 'hd', weight: 60, height: 160, sex: 'M', urineOutput: 300 });
ok(t.fluid.max === 800, 'HD fluid = 500 + urine output');
ok(t.potassium.restrict && t.potassium.assumed, 'HD without serum K: assumed restriction, labelled');
t = N.targets({ stage: 'g3a', weight: 70, height: 165, sex: 'M', serumK: 4.4, serumP: 3.6 });
ok(!t.potassium.restrict && !t.phosphorus.restrict, 'normal serum K and P: no restriction (KDOQI 2020)');
ok(t.calcium.lo === 800 && t.calcium.hi === 1000, 'calcium 800–1,000 mg total (KDOQI 2020)');
// Synthetic cases modeled on real diet prescriptions (fictional values)
t = N.targets({ stage: 'g3a', weight: 52, height: 155, sex: 'F', serumK: 3.3 });
ok(!t.potassium.restrict && t.potassium.low && /is low/.test(t.potassium.src) && !/normal/.test(t.potassium.src), 'low serum K: no restriction, labeled low (not normal)');
t = N.targets({ stage: 'g3a', weight: 44, height: 148, sex: 'F', serumK: 4.9, hyperkalemia: true, diabetes: true });
ok(t.potassium.restrict && t.potassium.max === 2000 && /history of hyperkalemia/.test(t.potassium.src), 'prior hyperkalemia with normal K: still restricted');
ok(t.energy.lo === 1100 && t.energy.hi === 1540, 'low-weight older adult: 25–35 kcal/kg on actual weight');
t = N.targets({ stage: 'g4', weight: 67, height: 165, sex: 'M', diabetes: true });
ok(t.protein.lo === 54 && t.sodium.max === 2000, 'G4 with diabetes: 0.8 g/kg = 54 g, sodium <2 g');
t = N.targets({ stage: 'g4', weight: 67, height: 165, sex: 'M', diabetes: true, proteinStrategy: 'dm' });
ok(t.protein.lo === 40 && t.protein.hi === 54, 'diabetes option 0.6–0.8 g/kg');
t = N.targets({ stage: 'g3b', weight: 70, height: 165, sex: 'M', serumK: 5.8 });
ok(t.potassium.restrict && t.potassium.max === 2000, 'high serum K: restrict');
ok(N.targets({ stage: 'g3b', weight: 70 }).sodium.max === 2000, 'sodium <2 g/day (KDIGO 2024)');
t = N.targets({ stage: 'g4', weight: 110, height: 160, sex: 'F' });
ok(t.weightBasis.kg < 110 && /Adjusted/.test(t.weightBasis.note), 'BMI >30 uses adjusted body weight');

// ── Label reading ──
const L1 = N.parseLabel(`Nutrition Facts\nServing size 1 pack (55 g)\nServings per container 1\nAmount per serving\nEnergy 1050 kJ\nTotal Fat 14 g 18%\nSodium 1450 mg 63%\nTotal Carbohydrate 38 g\nProtein 6 g\nIngredients: Noodles (wheat flour, palm oil, salt, potassium carbonate, sodium tripolyphosphate), seasoning (salt, monosodium glutamate, disodium inosinate)`);
near(L1.kcal, 251, 1, 'kJ converted to kcal');
ok(L1.sodium === 1450, 'sodium read');
ok(L1.potassium === null && L1.phosphorus === null, 'K and P not on label → null, never 0');
ok(L1.servingG === 55, 'serving grams read');
const add = N.scanIngredients(L1.ingredients);
ok(add.some(a => a.kind === 'phosphorus'), 'sodium tripolyphosphate detected');
ok(add.some(a => a.kind === 'potassium'), 'potassium carbonate detected');
ok(add.some(a => a.kind === 'sodium'), 'MSG detected');
ok(N.scanIngredients('salt, sugar, pepper').length === 0, 'plain ingredients: no additive flags');
ok(N.scanIngredients('salt, potassium chloride, INS 451').length === 2, 'KCl and INS 451');
const L2 = N.parseLabel('Nutrition Information\nper 100 g\nEnergy 450 kcal\nProtein 9 g\nSalt 2.5 g');
ok(L2.per100 === true, 'per 100 g label detected');
near(L2.sodium, 983, 1, 'sodium from salt g × 393');
// Jan 1 2027: the basis printed on the label wins over a serving size printed beside it; two columns are asked about
{ const P = x => N.parseLabel('Nutrition Information\n' + x);
  const a = P('Serving size: 250 mL\nper 100 mL\nEnergy 20 kcal\nSodium 480 mg');
  ok(a.per100 && a.basis === '100g' && a.servingG === 250 && a.sodium === 480 && !a.ambiguous, 'serving size 250 mL with values per 100 mL: per 100');
  ok(P('Per 100g\nServing size 30 g\nSodium 480 mg').per100, 'Per 100g');
  ok(P('Average quantity per 100 ml serving\nSodium 48 mg').per100, 'per 100 ml serving');
  const s = P('Serving size 250 mL\nPer serving\nSodium 480 mg'); ok(!s.per100 && s.basis === 'serving' && !s.ambiguous, 'per serving');
  ok(!P('Serving size 30 g\nServings per pack 4\nSodium 95 mg').per100, 'serving size alone: per serving');
  const two = P('Serving size 30 g\n          Per serving   Per 100 g\nSodium 144 mg 480 mg'); ok(two.ambiguous && two.basis === null && !two.per100 && /more than one column/.test(two.notes.join()), 'two columns: ask');
}

// ── Ratings ──
ok(N.rate(null, 600).level === 'unknown', 'unknown value rated unknown');
ok(N.rate(500, 600).level === 'ok' && N.rate(800, 600).level === 'caution' && N.rate(1000, 600).level === 'high', 'rating bands');


// Cut-up chicken is bought with bone: edible fraction applies by default; boneless does not
{ const a = N.parseLine('1 kilo chicken, cut up', F), b = N.parseLine('1 kilo boneless chicken', F), c = N.parseLine('2 pcs tilapia', F), d = N.parseLine('200 g tilapia fillet', F);
  ok(Math.abs(a.grams - 700) < 1, 'cut-up chicken edible 700 g, got ' + a.grams);
  ok(b.grams === 1000 || b.food.id === 'chicken_breast', 'boneless chicken keeps full weight, got ' + b.grams + ' ' + (b.food && b.food.id));
  ok(Math.abs(c.grams - 250) < 1, 'two whole tilapia edible 250 g, got ' + c.grams);
  ok(d.grams === 200, 'tilapia fillet keeps 200 g, got ' + d.grams); }

// Thousands separators on labels
{ const a = N.parseLabel('Serving size 1 pack (55 g)\nSodium 1,380 mg\nPotassium 1,020 mg\nEnergy 1,046 kJ');
  ok(a.sodium === 1380, 'sodium 1,380 read as 1380, got ' + a.sodium);
  ok(a.potassium === 1020, 'potassium 1,020, got ' + a.potassium);
  ok(a.kcal === 250, 'kJ with comma converted, got ' + a.kcal);
  const b = N.parseLabel('Protein 2,5 g'); ok(b.protein === 2.5, 'decimal comma 2,5 g, got ' + b.protein); }
ok(N.parseQty('1,000 g rice').q === 1000, 'parseQty 1,000 g');
ok(N.parseQty('1,5 kg pork').q === 1.5, 'parseQty decimal comma');
{ const a = N.parseLabel('Serving size 1 pack (55 q)\nEnergy 250 kcai\nSodium 420 mq'); ok(a.servingG === 55 && a.kcal === 250 && a.sodium === 420, 'OCR slips q/kcai/mq ' + JSON.stringify([a.servingG, a.kcal, a.sodium])); }
// Label percentages: PH % REI/RNI (PDRI 2015), % RENI (2002), US % Daily Value
{ const a = N.parseLabel('Amount/serving % Daily Value\nSodium 790mg 34%\nIncl. 0g Added Sugars 0%\nProtein 10g\nVitamin D 0% • Calcium 10% • Iron 6% • Potassium 2%');
  ok(a.reference.key === 'dv' && a.sodium === 790 && a.potassium === 94 && a.fromPct.potassium.pct === 2, 'US 2016 DV: K 2% -> 94 mg, got ' + a.potassium); }
{ const a = N.parseLabel('% Daily Value\nSodium 10%\nPotassium 5%');
  ok(a.reference.key === 'dvOld' && a.sodium === 240 && a.potassium === 175, 'older US DV: Na 2400, K 3500 ' + JSON.stringify([a.sodium, a.potassium])); }
{ const a = N.parseLabel('Amount per Serving %REI/RNI*\nCalories 84 kcal 3%\nSodium 320 mg\nTotal Protein 8 g 11%\n*Percent REI/RNI values are based on PDRI 2015');
  ok(a.reference.key === 'pdri' && a.kcal === 84 && a.sodium === 320 && a.protein === 8 && !Object.keys(a.fromPct).length, 'PDRI label with amounts keeps the amounts'); }
{ const a = N.parseLabel('%REI/RNI\nSodium 10%\nPotassium 5%\nTotal Protein 11%');
  ok(a.sodium === 200 && a.potassium === 100 && a.protein === 7.8, 'PDRI 2015 percent-only: Na 2000, K 2000, protein 71 g ' + JSON.stringify([a.sodium, a.potassium, a.protein])); }
{ const a = N.parseLabel('%RENI\nSodium 15%\nPotassium 8%\nProtein 9%');
  ok(a.reference.key === 'reni' && a.sodium === null && a.potassium === null && a.protein === 6 && a.notes.some(n => /no amount we can convert/.test(n)), 'RENI 2002: Na/K not converted, protein 67 g ' + JSON.stringify([a.sodium, a.potassium, a.protein])); }
{ const a = N.parseLabel('%REI/RNI based on PDRI 2015 reference for children 6-9 years\nSodium 10%');
  ok(a.sodium === null && a.reference.child, 'children reference: sodium not converted'); }
{ const a = N.parseLabel('%REI/RNI based on PDRI 2015 reference for children 6-9 years\nPhosphorus 10%\nProtein 20%');
  ok(a.phosphorus === 50 && a.protein === 6, 'children 6-9 y: Annex A values (P 500 mg, protein 30 g)'); }
{ const a = N.parseLabel('Sodium 10%'); ok(a.sodium === null && a.reference === null, 'no reference named: no conversion'); }

// ── Real-chart formats (synthetic repros from the Dec 8 2026 test on local patient folders) ──
{ const t = N.targets({ stage: 'g4', weight: 70, serumP: 2.1, serumPUnit: 'mmol/L' }); ok(t.phosphorus.restrict && /6\.5 mg\/dL/.test(t.phosphorus.src), 'P 2.1 mmol/L = 6.5 mg/dL: restrict'); }
ok(N.targets({ stage: 'g4', weight: 70, serumP: '2.1 mmol/L' }).phosphorus.restrict, 'P with mmol/L in the value converts');
ok(N.num('5,8') === 5.8 && N.num('0,95') === 0.95 && N.num('1,380') === 1380, 'decimal comma vs thousands');
ok(N.targets({ stage: 'hd', weight: 60, serumK: '5,8' }).potassium.restrict, 'K "5,8" read as 5.8');
ok(N.heightCm(1.58) === 158 && N.heightCm('1.58 m') === 158 && N.heightCm(5.2) === 158.5 && N.heightCm('5\'4"') === 162.6 && N.heightCm(160) === 160, 'height in metres / feet / ft-in / cm');
{ const w = N.weightBasis({ weight: 95, height: 1.6, sex: 'F' }); ok(/Adjusted/.test(w.note), 'height in metres: obese weight adjusted'); }
{ const t = N.targets({ stage: 'g3a', weight: 80, height: 122, sex: 'F' }); ok(t.energy.lo > 1100, 'height < 152 cm: IBW from BMI 22, no collapse (got ' + t.energy.lo + ')'); }
ok(N.targets({ stage: 'g3a', weight: -60 }).energy === null, 'negative weight ignored');
ok(N.weightKg('150 lb') === 68 && N.weightKg(500) === null, 'weight in pounds; implausible weight');
ok(N.targets({ stage: 'G4', weight: 60 }).stage === 'g4' && N.targets({ stage: '5D', weight: 60 }).stage === 'hd' && N.targets({ stage: 'g2', weight: 60 }).stage === 'g1' && N.targets({ stage: 'CKD 3B', weight: 60 }).stage === 'g3b', 'stage keys: G4, 5D, g2, CKD 3B');
ok(/not recognized/.test(N.targets({ stage: 'zz', weight: 60 }).notes.join()), 'unknown stage is flagged');
{ const a = N.weightBasis({ weight: 50, height: 160, sex: 'Female' }), b = N.weightBasis({ weight: 90, height: 160, sex: 'female' }), c = N.weightBasis({ weight: 90, height: 160, sex: 'M' }); ok(b.kg < c.kg, 'sex "female" gets the female IBW'); }
{ const a = N.parseLabel('Serving size 30 g\nEnergy 120 kcal\nProtina 4 g\nSodyum 300 mg\nK 150 mg\nPhos. 90 mg\nVitamin K 5 mcg'); ok(a.protein === 4 && a.sodium === 300 && a.potassium === 150 && a.phosphorus === 90, 'label: Protina, Sodyum, K, Phos.'); }
ok(N.parseLabel('Na 200mg').sodium === 200, 'label: Na');
['1 cup ginisang monggo', '1 bowl sinigang na baboy', '2 pcs turon', '1 cup laing', '1 cup champorado'].forEach(function (l) { const r = N.parseLine(l, F); ok(!r.food && r.flags.indexOf('dish') >= 0, 'cooked dish asks for ingredients: ' + l); });
ok(N.parseLine('1 pack sinigang mix', F).food.id === 'sinigang_mix' && N.parseLine('1 cup monggo', F).food.id === 'monggo_dry', 'ingredient names still match');
ok(N.parseLabel('Sangkap / INGREDIENTS: Pork, water, salt, sugar, sodium nitrite (250), spices.\n\nAllergen: soy').sugar === null, 'label: INS code in ingredient list is not a nutrient value');
{ const a = N.parseLabel('INGREDIENTS: sugar, salt\nNutrition Facts\nSugars 3 g\nSodium 200 mg'); ok(a.sugar === 3 && a.sodium === 200 && a.ingredients === 'sugar, salt', 'label: panel after ingredients still read'); }
{ const a = N.parseLabel('INGREDIENTS: wheat flour, sugar   Total Fat 10 g\nsalt, MSG (621)   Sodium 900 mg\n\nContains: wheat'); ok(a.sodium === 900 && a.fat === 10, 'label: side-by-side panel lines with units are kept'); }
ok(N.parseLabel('Protein 7g\n\nINGREDIENTS\n\nPork, Water,\nSalt, Sodium Phosphates').ingredients === 'Pork, Water, Salt, Sodium Phosphates', 'label: header on its own line (white-on-dark panels)');
ok(N.parseLabel('INGREDIENTS: NOODLES: WHEAT, SALT.\n\nSEASONING: SUGAR, MSG.\n\nCONTAINS: WHEAT').ingredients === 'NOODLES: WHEAT, SALT. SEASONING: SUGAR, MSG.', 'label: list continues past a blank line into SEASONING:');
ok(N.parseLabel('No artificial ingredients\nSodium 200 mg').ingredients === null, 'label: the word ingredients in prose is not a header');

// ── Food-quality check (Dec 19 2026) ──
{ const q = N.foodQuality({ stage: '3a', protein: '45–50', potassium: '3,000–4,000', sodium: '< 2,000' });
  ok(q.mode === 'full' && q.more.length === 6 && q.limit.length === 6, 'G3a: full checklist');
  ok(/45–50 g/.test(q.more.find(x => x.key === 'legumes').text) && /not added on top/.test(q.more.find(x => x.key === 'legumes').text), 'legumes counted inside the protein target');
  ok(!/potassium limit/.test(q.more.find(x => x.key === 'veg').text), 'G3a, no K flag: no potassium caveat');
  ok(!('score' in q) && !/\d+\s*\/\s*\d+\s*points/.test(JSON.stringify(q)), 'no numeric score'); }
{ const q = N.foodQuality({ stage: '4', potassium: '2,000–3,000' }); ok(q.mode === 'full' && /potassium limit \(2,000–3,000 mg/.test(q.more[0].text), 'G4: vegetables tied to the potassium limit'); }
['HD', 'PD', 'hd', 'pd'].forEach(s => { const q = N.foodQuality({ stage: s }); ok(q.mode === 'limits' && q.more.length === 0 && /dialysis/i.test(q.why), s + ': limit items only'); });
{ const q = N.foodQuality({ stage: '3a', hyperkalemia: true }); ok(q.mode === 'limits' && q.more.length === 0 && /high potassium/.test(q.why), 'hyperkalemia flag: limit items only'); }
{ const q = N.foodQuality({ stage: 'tx' }); ok(q.mode === 'full' && q.limit.some(x => x.key === 'starfruit'), 'transplant: full checklist, star fruit warning'); }
{ const q = N.foodQuality({ stage: 'healthy' }); ok(q.mode === 'full' && !q.limit.some(x => x.key === 'starfruit') && /variety/.test(q.more[0].text), 'no CKD: plain healthy-eating wording'); }
ok(/not validated/.test(N.foodQuality({ stage: 'g4' }).note) && /targets above always come first/.test(N.foodQuality({ stage: 'hd' }).note), 'label says not validated, targets win');
// ── Potassium policy (Dec 27 2026): one table for every tool; edit the policy and this table together ──
[ // stage, serum K, hyperkalemia flag -> band, max, shown target
  ['g4', 3.4, 0, 'low', null], ['g4', 3.4, 1, 'low', null], ['g4', 3.5, 0, 'normal', null], ['g4', 5.0, 0, 'normal', null],
  ['g4', 5.1, 0, 'mild', 2500], ['g4', 5.4, 0, 'mild', 2500], ['g4', 5.5, 0, 'high', 2000], ['g4', 5.6, 0, 'high', 2000], ['g4', '5,5', 0, 'high', 2000],
  ['g3a', 5.5, 0, 'high', 2000], ['hd', 5.5, 0, 'high', 2000], ['pd', 5.5, 0, 'high', 2000], ['none', 5.8, 0, 'high', 2000],
  ['g4', 4.6, 1, 'high', 2000], ['g4', null, 1, 'high', 2000], ['hd', null, 1, 'high', 2000],
  ['hd', null, 0, 'hd-unknown', 2500], ['pd', null, 0, 'unknown', null], ['g5', null, 0, 'unknown', null], ['g3b', '', 0, 'unknown', null], ['g4', 0, 0, 'unknown', null]
].forEach(function (c) {
  const p = { stage: c[0], serumK: c[1], hyperkalemia: !!c[2], weight: 60 }, k = N.potassiumPolicy(p);
  ok(k.band === c[3] && k.max === c[4] && k.restrict === (c[4] !== null), 'potassium policy ' + JSON.stringify(c) + ' got ' + k.band + ' ' + k.max);
  ok(JSON.stringify(N.targets(p).potassium) === JSON.stringify(k), 'targets() uses the policy: ' + JSON.stringify(c));
});
ok(N.potassiumPolicy({ stage: '4', serumK: '5.5' }).max === 2000, 'calculator stage key "4" reads the same policy');
{ const a = { stage: 'g4', weight: '60', serumK: '5.5', sex: 'F' };
  ok(N.profileSig(a) === N.profileSig({ stage: '4', weight: 60, serumK: 5.5, sex: 'F', proteinStrategy: 'kdigo', diabetes: false, allergies: ['egg'] }), 'profile signature ignores format and non-clinical fields');
  ok(N.profileSig(a) !== N.profileSig(Object.assign({}, a, { serumK: 5.4 })) && N.profileSig(a) !== N.profileSig(Object.assign({}, a, { hyperkalemia: true })) && N.profileSig(null) === null, 'profile signature changes with K, the hyperkalemia flag, and removal'); }
{ const q = N.foodQuality({ stage: '4', potassium: 'No limit', potassiumRestrict: false }); ok(!/potassium limit/.test(JSON.stringify(q.more)), 'G4 with normal K: no potassium limit text'); }
// The calculator page must not carry its own potassium numbers.
{ const page = require('fs').readFileSync(require('path').join(__dirname, '..', 'guides', 'calc-ckd-nutrition-rx.html'), 'utf8');
  const code = page.slice(page.indexOf('// ── POTASSIUM ──'), page.indexOf('// ── PHOSPHORUS ──'));
  ok(/potassiumPolicy\(/.test(code) && !/\b[2-4],000/.test(code), 'calculator takes potassium from the shared policy, no numbers of its own'); }

console.log(pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
