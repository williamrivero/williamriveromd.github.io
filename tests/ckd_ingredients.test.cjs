// Ingredient-list checker (assets/ckd-ingredients.js). Run: node tests/ckd_ingredients.test.cjs
const I = require('../assets/ckd-ingredients.js');
let pass = 0, fail = 0;
function ok(c, m) { if (c) pass++; else { fail++; console.log('FAIL', m); } }
const ids = (r) => r.items.map((i) => i.id);
const lvl = (r, id) => (r.items.find((i) => i.id === id) || {}).level;

// every entry has sources that resolve, and a reason
I.ENTRIES.forEach((e) => {
  ok(e.src && e.src.length, e.id + ' has sources');
  (e.src || []).forEach((k) => ok(I.REFS[k] && I.REFS[k].c, e.id + ' ref ' + k + ' resolves'));
  ok(e.why && e.why.length > 40, e.id + ' has a reason');
  if (e.cat === 'kidney') ok(e.lv, e.id + ' has levels by context');
  if (e.iarc) ok(['1', '2A', '2B'].includes(e.iarc), e.id + ' IARC group valid');
});
ok(I.ENTRIES.some((e) => e.herb === 'aristolochia'), 'herbs from Rx Check generated');

// phosphate additives by name and INS code, levels by stage
const noodles = 'Ingredients: wheat flour, palm oil, salt, potassium carbonate, sodium tripolyphosphate, stabilizers (451, 452), raising agent (500(ii)), antioxidant (E320), MSG';
let r = I.scan(noodles, { stage: 'hd' });
ok(lvl(r, 'phosphate-additive') === 'avoid', 'HD: phosphate additive = avoid');
ok(r.items.find((i) => i.id === 'phosphate-additive').matches.includes('INS 451'), 'bare code (451) read as INS 451');
ok(ids(r).includes('bha'), 'E320 → BHA');
ok(ids(r).includes('na-additive'), 'MSG / 500(ii) → sodium additive');
ok(lvl(I.scan(noodles, { stage: 'g3b' }), 'phosphate-additive') === 'limit', 'CKD G3b: phosphate additive = limit');
ok(lvl(I.scan(noodles, { stage: 'tx' }), 'phosphate-additive') === 'note', 'transplant: phosphate additive = note');
ok(lvl(I.scan(noodles, { stage: 'none' }), 'phosphate-additive') === 'note', 'no CKD: kidney flags are notes');
ok(lvl(I.scan(noodles, { stage: 'none' }), 'salt') === 'note', 'no CKD: no position upgrade');

// potassium: salt substitute, hyperkalemia upgrade, PD lower
r = I.scan('Ingredients: potassium chloride, salt, spices', { stage: 'hd' });
ok(lvl(r, 'kcl') === 'avoid', 'HD: KCl = avoid');
ok(lvl(I.scan('Ingredients: lite salt, pepper', { stage: 'pd' }), 'kcl') === 'note', 'PD: lite salt = note');
ok(lvl(I.scan('Ingredients: lite salt, pepper', { stage: 'pd', hyperkalemia: true }), 'kcl') === 'limit', 'PD + hyperkalemia: upgraded');
ok(lvl(I.scan('Ingredients: water, banana puree, sugar', { stage: 'hd' }), 'high-k-food') === 'limit', 'banana among first 3 → limit');
ok(lvl(I.scan('Ingredients: water, sugar, flour, oil, banana flavor powder, tomato powder', { stage: 'hd' }), 'high-k-food') === 'note', 'tomato late in list → note');

// Filipino names
r = I.scan('Sangkap: tubig, toyo, patis, bagoong, vetsin, asin', { stage: 'g4' });
ok(ids(r).includes('salt') && ids(r).includes('na-additive'), 'toyo/patis/bagoong/vetsin recognized');
ok(I.scan('Ingredients: kamias extract, sugar', { stage: 'g3a' }).items[0].id === 'kamias', 'kamias = top flag');
ok(lvl(I.scan('Ingredients: balimbing, sugar', { stage: 'hd' }), 'herb-star-fruit') === 'avoid', 'balimbing = avoid');

// processed meat rule and nitrite
r = I.scan('Ingredients: pork, water, salt, sodium phosphate, sodium nitrite, sodium erythorbate', { stage: 'hd' });
ok(ids(r).includes('processed-meat') && ids(r).includes('nitrite'), 'cured meat → processed meat (IARC 1) + nitrite (2A)');
ok(r.general.find((i) => i.id === 'processed-meat').iarc === '1', 'processed meat Group 1');
ok(!ids(I.scan('Ingredients: water, sodium nitrite', { stage: 'hd' })).includes('processed-meat'), 'nitrite without meat: no processed-meat flag');

// general flags
r = I.scan('Ingredients: water, sugar, sodium benzoate, ascorbic acid, caffeine, taurine, tartrazine, caramel color (150d), aspartame, titanium dioxide, potassium bromate, partially hydrogenated palm oil, erythritol', { stage: 'pd' });
['benzene-pair', 'caffeine', 'azo-dyes', 'caramel-color', 'aspartame', 'tio2', 'bromate', 'pho', 'erythritol-gen', 'sugar-alcohol'].forEach((id) => ok(ids(r).includes(id), 'general flag ' + id));
ok(lvl(r, 'bromate') === 'avoid' && lvl(r, 'pho') === 'avoid', 'bromate and PHO = avoid');

// false positives
['Ingredients: rice, water, sugar, pepper, garlic', 'Ingredients: wine vinegar, water', 'Ingredients: decaffeinated coffee', 'Ingredients: noodles, aluminum foil packed', 'Serving size 330 mL. Ingredients: water, 250 mg vitamin C']
  .forEach((t) => ok(!I.scan(t, { stage: 'hd' }).items.some((i) => ['alcohol', 'caffeine', 'aluminum', 'na-additive', 'nitrite'].includes(i.id)), 'no false flag: ' + t));
ok(I.scan('Ingredients: sugar, salt', { stage: 'hd' }).items.every((i) => i.id === 'salt'), 'plain list: only salt');
ok(!I.scan('Ingredients: flour, sugar, potassium sorbate', { stage: 'pd' }).items.length, 'PD: sorbate not flagged');
ok(I.scan('Ingredients: oil, FD&C Red 40 lake', { stage: 'hd' }).items.some((i) => i.id === 'aluminum'), 'color lake → aluminum');

console.log(pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
