// Tests for assets/ckd-mealplan.js (7-day plan builder for the Nutrition Prescription Calculator)
// Run: node tests/ckd_mealplan.test.cjs   (exits 1 on any failure)
const path = require('path');
const F = require(path.join(__dirname, '..', 'assets', 'ckd-foods.js'));
const MP = require(path.join(__dirname, '..', 'assets', 'ckd-mealplan.js'));
let fail = 0, pass = 0;
function ok(c, m) { if (c) pass++; else { fail++; console.log('FAIL:', m); } }
const byId = {}; F.forEach(f => byId[f.id] = f);

// Every dish uses foods that exist and are not on the avoid list
MP.DISHES.forEach(d => d.i.forEach(it => {
  ok(byId[it[0]], d.id + ': food ' + it[0] + ' exists');
  ok(!(byId[it[0]] || {}).avoid, d.id + ': ' + it[0] + ' is not an avoid food');
}));
ok(new Set(MP.DISHES.map(d => d.id)).size === MP.DISHES.length, 'dish ids are unique');

const HD = { energy: { lo: 1500, hi: 2100 }, protein: { lo: 60, hi: 72 }, sodiumMax: 2000, potassiumMax: 2000, phosphorusMax: 1000, fluidMax: 800, dm: true, sex: 'F', hdDays: [0, 2, 4], session: 'am', avoid: ['shellfish', 'beef'] };
const w = MP.build(HD);
ok(w.days.length === 7, 'seven days');
ok(JSON.stringify(MP.build(HD)) === JSON.stringify(w), 'same profile gives the same week');
ok(JSON.stringify(MP.build(HD, { seed: 7 })) !== JSON.stringify(w), 'a new seed gives a different week');
w.days.forEach(d => {
  ok(d.meals.length === 5, d.label + ': five meals');
  ok(d.totals.potassium <= 2000, d.label + ': potassium within 2,000 mg (' + d.totals.potassium + ')');
  ok(d.totals.phosphorus <= 1000, d.label + ': phosphorus within 1,000 mg (' + d.totals.phosphorus + ')');
  ok(d.totals.sodium < 2000, d.label + ': food sodium under the limit');
  ok(d.totals.protein >= 57 && d.totals.protein <= 75, d.label + ': protein near 60–72 g (' + d.totals.protein + ')');
  ok(d.totals.kcal >= 1450, d.label + ': energy near the 1,500 floor (' + d.totals.kcal + ')');
  const ps = d.meals.filter(m => m.slotLabel === 'At dialysis');
  ok(d.dialysis ? ps.length === 1 : ps.length === 0, d.label + ': protein snack only on dialysis days');
  d.meals.forEach(m => {
    const main = ['B', 'L', 'D'].includes(m.slot);
    ok(m.nut.carb <= (main ? 60 : 25) + 6, d.label + ' ' + m.slotLabel + ': diabetes carb cap (' + Math.round(m.nut.carb) + ' g)');
    ok(!MP.dishTags(MP.DISHES.find(x => x.id === m.dishId)).shellfish, 'no shellfish');
    ok(!MP.dishTags(MP.DISHES.find(x => x.id === m.dishId)).beef, 'no beef');
    ok(!(MP.DISHES.find(x => x.id === m.dishId).tags || []).includes('sweet'), 'no sweet dishes with diabetes');
  });
  ok(new Set(d.meals.map(m => m.dishId)).size === d.meals.length, d.label + ': no dish twice in a day');
});

// Dialysis days: more protein; timed potassium allowance only mid-week and only below K 5.5
const hdP = w.days.filter(d => d.dialysis).map(d => d.totals.protein), offP = w.days.filter(d => !d.dialysis).map(d => d.totals.protein);
const avg = a => a.reduce((x, y) => x + y, 0) / a.length;
ok(avg(hdP) > avg(offP) + 2, 'dialysis days carry more protein (' + avg(hdP).toFixed(1) + ' vs ' + avg(offP).toFixed(1) + ')');
ok(w.days.every(d => d.limits.kAllow === 0 && d.limits.potassium === 2000), 'potassium limit is the same every day (no dialysis-day allowance)');
w.days.forEach(d => ok(d.totals.potassium <= 2000, d.label + ': potassium within the limit'));
ok(w.days[0].meals.find(m => m.slotLabel === 'At dialysis').notes.some(n => /binder/.test(n)), 'binder reminder on the dialysis snack');

// Pork allergy removes every pork dish (old plan bug: none were tagged)
const pork = MP.DISHES.filter(d => MP.dishTags(d).pork);
ok(pork.length >= 3, 'pork dishes are tagged from their foods');
ok(pork.every(d => !MP.allowed(d, { avoid: ['pork'] })), 'pork-free removes pork dishes');
const wp = MP.build(Object.assign({}, HD, { avoid: ['pork'] }));
ok(wp.days.every(d => d.meals.every(m => !MP.dishTags(MP.DISHES.find(x => x.id === m.dishId)).pork)), 'pork-free week has no pork');

// Vegetarian, other foods to avoid, budget
const veg = MP.build({ energy: { lo: 1600, hi: 2200 }, protein: { lo: 50, hi: 60 }, sodiumMax: 2000, avoid: ['vegetarian'], otherAvoid: 'ampalaya, talong' });
veg.days.forEach(d => d.meals.forEach(m => {
  const t = MP.dishTags(MP.DISHES.find(x => x.id === m.dishId));
  ok(!t.pork && !t.beef && !t.chicken && !t.fish, 'vegetarian: no meat or fish (' + m.name + ')');
  ok(!m.items.some(it => it.id === 'ampalaya' || it.id === 'talong'), 'other foods to avoid are honored (' + m.name + ')');
}));
ok(!MP.allowed(MP.DISHES.find(d => d.id === 'bistek'), { budget: 'tight' }), 'tight budget drops beef dishes');

// Very low-protein diet: protein stays near target, energy is met from low-protein starches
const vl = MP.build({ energy: { lo: 1375, hi: 1925 }, protein: { lo: 15, hi: 24 }, sodiumMax: 2000, phosphorusMax: 1000, proteinMode: 'vlpd' });
vl.days.forEach(d => {
  ok(d.totals.protein <= 27, d.label + ': VLPD protein (' + d.totals.protein + ')');
  ok(d.totals.kcal >= 1375, d.label + ': VLPD energy met (' + d.totals.kcal + ')');
});

// Low-protein diet (0.55–0.6 g/kg): protein lands near the target, not far below it
const lpd = MP.build({ energy: { lo: 1500, hi: 1900 }, protein: { lo: 33, hi: 36 }, sodiumMax: 2000, potassiumMax: 2000, phosphorusMax: 1000, proteinMode: 'lpd', dm: true, sex: 'M' });
lpd.days.forEach(d => ok(d.totals.protein >= 27 && d.totals.protein <= 40, d.label + ': LPD protein (' + d.totals.protein + ')'));

// Off-target days are flagged, never hidden
const tight = MP.build({ energy: { lo: 2600, hi: 3000 }, protein: { lo: 60, hi: 70 }, sodiumMax: 2000, potassiumMax: 1500, phosphorusMax: 800, dm: true, sex: 'F' });
ok(tight.days.some(d => d.flags.some(f => f.key === 'kcal')), 'an unreachable energy target is flagged');

// Leaching lowers potassium of vegetables only when potassium is limited
const kd = MP.build(Object.assign({}, HD, { avoid: [] }), { overrides: { '1-L': 'tokwa-pechay' } });
const kn = MP.build(Object.assign({}, HD, { avoid: [], potassiumMax: null }), { overrides: { '1-L': 'tokwa-pechay' } });
const pk = w => w.days[1].meals.find(m => m.slot === 'L');
ok(pk(kd).dishId === 'tokwa-pechay' && pk(kn).dishId === 'tokwa-pechay', 'override picks the swapped dish');
ok(pk(kd).notes.some(n => /Leach/.test(n)), 'leaching note shown when potassium is limited');
ok(!pk(kn).notes.some(n => /Leach/.test(n)), 'no leaching note without a potassium limit');

// Seasoning budget is what is left of the sodium limit
w.days.forEach(d => ok(d.seasoning.sodiumMg <= 2000 - d.totals.sodium + 50, d.label + ': seasoning budget within the limit'));

// Texture-modified diets (IDDSI): only dishes that can be prepared at that level; regular weeks never get texture-only dishes
w.days.forEach(d => d.meals.forEach(m => ok(!MP.DISHES.find(x => x.id === m.dishId).txOnly, 'regular diet: no texture-only dish (' + m.dishId + ')')));
['soft', 'minced', 'pureed'].forEach((t, i) => {
  const tw = MP.build(Object.assign({}, HD, { texture: t }));
  tw.days.forEach(d => {
    ok(d.meals.length === 5, t + ' ' + d.label + ': five meals');
    d.meals.forEach(m => {
      ok((MP.TXMAX[m.dishId] || 0) >= i + 1, t + ': ' + m.dishId + ' can be made ' + t);
      ok(!/cucumber/.test(m.text + m.name), t + ': no raw cucumber');
      ok(!m.items.some(it => ['pandesal', 'bread_white', 'crackers', 'bangus', 'galunggong', 'grapes', 'singkamas', 'pineapple', 'watermelon', 'sago'].includes(it.id)), t + ': no bread, crackers, bony fish or high-risk fruit (' + m.dishId + ')');
    });
  });
  if (i >= 1) ok(tw.days.every(d => d.totals.fluid > w.days[d.index].totals.fluid), t + ': lugaw and blending liquid count as fluid');
});
const ve = MP.build(Object.assign({}, HD, { texture: 'pureed', avoid: ['vegetarian', 'egg'] }));
ok(ve.days.every(d => d.meals.length >= 4), 'pureed + vegetarian + egg-free still fills the day');

// Formula plans (tube feeding, full liquid)
const HDp = Object.assign({}, HD, { dialysis: true });
const rf = MP.feeding(HDp, {});
ok(rf.formula === 'renal_hd', 'dialysis defaults to a renal dialysis formula');
ok(Math.abs(rf.totals.kcal - 1800) < 60, 'volume meets the energy target (' + rf.totals.kcal + ')');
ok(rf.perFeed * rf.feeds === rf.volume && rf.schedule.length === 6, 'six bolus feeds that add up');
ok(rf.fluid.total === rf.volume + 30 * 12, 'flushes counted: 30 mL before and after each feed');
ok(rf.flags.some(f => f.key === 'fluid'), 'over the dialysis fluid allowance is flagged');
const sf = MP.feeding(HDp, { formula: 'standard' });
ok(sf.flags.some(f => f.key === 'potassium') && sf.flags.some(f => f.key === 'phosphorus'), 'standard formula flags potassium and phosphorus over the limits');
const lab = MP.feeding(HDp, { formula: 'renal_hd', label: { kcalMl: 2, protein: 90 } });
ok(lab.label.kcalMl === 2 && lab.volume < rf.volume, 'label values replace the typical ones');
const ct = MP.feeding(HDp, { method: 'continuous', hours: 20 });
ok(ct.rate * 20 === ct.volume && ct.feeds === null, 'continuous rate x hours = volume');
const bl = MP.feeding(Object.assign({}, HD, { avoid: ['chicken'] }), { formula: 'blend' });
ok(bl.recipe && bl.recipe.protein === 'tilapia', 'blend follows allergy filters');
ok(Math.abs(bl.totals.protein - 66) <= 6, 'blend protein near the target (' + bl.totals.protein + ')');
ok(Math.abs(bl.recipe.volume - bl.totals.kcal) < 120, 'blend is about 1 kcal/mL');
const or = MP.feeding(HD, { mode: 'oral', formula: 'blend' });
ok(or.mode === 'oral' && or.formula !== 'blend' && or.fluid.flushes === 0, 'oral full-liquid plan: no blend, no flushes');

// Night shift: early dinner before the session, protein snack at dialysis in the dinner slot.
const NW = MP.build(Object.assign({}, HD, { session: 'night' }), { seed: 7 });
NW.days.forEach((d, di) => {
  const by = k => d.meals.filter(m => m.slot === k)[0];
  if (HD.hdDays.indexOf(di) >= 0) {
    ok(by('D') && by('D').slotLabel === 'At dialysis', d.label + ': night session puts the protein snack in the dinner slot');
    ok(by('PM') && by('PM').slotLabel === 'Early dinner', d.label + ': afternoon slot becomes an early dinner');
    ok(by('D').nut.kcal < by('L').nut.kcal && by('D').nut.kcal < by('PM').nut.kcal, d.label + ': nothing heavy at dialysis');
    ok(Math.abs(d.totals.protein - 72) <= 10, d.label + ': protein near top of range on a night HD day (' + d.totals.protein + ')');
    ok(by('D').notes.some(n => /night session/.test(n)), d.label + ': night note on the dialysis snack');
  } else {
    ok(by('D').slotLabel === 'Dinner' && by('PM').slotLabel !== 'Early dinner', d.label + ': non-dialysis day unchanged');
  }
});
ok(NW.days.every(d => !d.flags.some(f => f.key === 'carb' && /early dinner/.test(f.text))), 'early dinner uses the main-meal carbohydrate limit');
ok(NW.days.every(d => d.meals.every(m => m.slotType)), 'every meal carries its slot type');
const AMW = MP.build(HD, { seed: 7 });
ok(AMW.days[1].meals.map(m => m.dishId).join() === MP.build(HD, { seed: 7 }).days[1].meals.map(m => m.dishId).join(), 'morning weeks unchanged and repeatable');

// Cuisines (Dec 13 2026): every cuisine fills a full week inside the limits; halal has no pork;
// international plans use English food names; regional Filipino plans include regional dishes.
const dishC = id => [].concat(MP.DISHES.find(x => x.id === id).c || 'ph');
ok(MP.CUISINE_ORDER.length === 19 && MP.CUISINE_ORDER[0] === 'ph', '19 cuisines, Filipino first (default)');
ok(JSON.stringify(MP.build(HD)) === JSON.stringify(MP.build(Object.assign({ cuisine: 'ph' }, HD))), 'Filipino is the default cuisine');
const FIL_WORDS = /\b(kamatis|sibuyas|bawang|luya|pakwan|pinya|tokwa|pechay Baguio|dry sotanghon|dry bihon|repolyo)\b/;
MP.CUISINE_ORDER.forEach(cu => {
  const C = MP.cuisine(cu);
  ok(C.cautionsAll.length >= 4, cu + ': kidney cautions listed');
  [HD, { energy: { lo: 1700, hi: 2100 }, protein: { lo: 50, hi: 60 }, sodiumMax: 2000, potassiumMax: 2500, phosphorusMax: 900 }].forEach((P, pi) => {
    const wk = MP.build(Object.assign({ cuisine: cu }, P));
    wk.days.forEach(d => {
      ok(d.meals.length === 5, cu + ' ' + pi + ' ' + d.label + ': five meals');
      ok(!d.flags.some(f => f.key === 'potassium' || f.key === 'sodium'), cu + ' ' + pi + ' ' + d.label + ': potassium and sodium within limits');
      ok(!d.flags.some(f => f.key === 'phosphorus' && /\d+/.test(f.text) && +f.text.match(/\d+/)[0] > 120), cu + ' ' + pi + ' ' + d.label + ': phosphorus within ~12% of the limit');
      d.meals.forEach(m => {
        const t = MP.dishTags(MP.DISHES.find(x => x.id === m.dishId));
        if (C.halal) ok(!t.pork, cu + ': no pork (' + m.name + ')');
        if (C.group === 'International') ok(!FIL_WORDS.test(m.text), cu + ': English food names (' + m.text + ')');
        const c = dishC(m.dishId);
        if (C.group === 'International') ok(c.includes(cu) || c.includes('*'), cu + ' ' + pi + ': dish fits the cuisine (' + m.dishId + ')');
      });
    });
    const own = wk.days.reduce((n, d) => n + d.meals.filter(m => dishC(m.dishId).includes(cu)).length, 0);
    if (cu !== 'ph') ok(own >= (C.base ? 4 : 18), cu + ' ' + pi + ': enough dishes of this cuisine (' + own + ')');
  });
});
ok(/soy sauce/.test(MP.build(Object.assign({ cuisine: 'japanese' }, HD)).days[0].seasoning.text), 'Japanese seasoning line uses soy sauce');
ok(!/patis/.test(MP.build(Object.assign({ cuisine: 'indian' }, HD)).days[0].seasoning.text), 'Indian seasoning line has no patis');
ok(/fish sauce/.test(MP.build(Object.assign({ cuisine: 'thai' }, HD)).days[0].seasoning.text), 'Thai seasoning line uses fish sauce');
ok(MP.allowed(MP.DISHES.find(d => d.id === 'me-kofta'), { cuisine: 'middle_eastern' }) && !MP.allowed(MP.DISHES.find(d => d.id === 'cn-winter-melon'), { cuisine: 'middle_eastern' }), 'halal cuisine removes pork dishes');
ok(!MP.allowed(MP.DISHES.find(d => d.id === 'me-kofta'), { avoid: ['vegetarian'] }), 'vegetarian removes lamb and turkey dishes');
// Texture-modified diet still fills the week for an international cuisine (borrowing Filipino dishes if needed)
const txw = MP.build({ energy: { lo: 1600, hi: 2000 }, protein: { lo: 55, hi: 70 }, sodiumMax: 2000, potassiumMax: 2500, texture: 'pureed', cuisine: 'western' });
txw.days.forEach(d => { ok(d.meals.length === 5, 'pureed western: five meals'); d.meals.forEach(m => ok((MP.TXMAX[m.dishId] || 0) >= 3, 'pureed western: ' + m.dishId + ' can be pureed')); });

// Seasoning line (Jan 1 2027): never more sodium than is left, and nothing on the avoid list
[0, 150, 200, 250, 300, 350, 450, 500, 700, 950, 1400, 1900].forEach(mg => MP.CUISINE_ORDER.concat(['ph']).forEach(cu => {
  const st = MP.settings({ cuisine: cu, sodiumMax: 2000 });
  MP.seasoningParts(mg, st).forEach(x => ok(x.sodiumMg <= mg, cu + ' ' + mg + ' mg left: ' + x.text + ' carries ' + x.sodiumMg));
  ['fish', 'soy', 'gluten'].forEach(a => {
    const t = MP.seasoningText(mg, MP.settings({ cuisine: cu, sodiumMax: 2000, avoid: [a] }));
    ok(!(a === 'fish' ? /patis|fish/i : /toyo|soy/i).test(t), cu + ' ' + mg + ' without ' + a + ': ' + t);
  });
}));
ok(/1\/8 tsp salt, or ½ tsp patis/.test(MP.seasoningText(300, MP.settings({ sodiumMax: 2000 }))), '300 mg left: ' + MP.seasoningText(300, MP.settings({ sodiumMax: 2000 })));
['ph', 'thai', 'vietnamese'].forEach(cu => {
  const nf = MP.build({ energy: { lo: 1600, hi: 2100 }, protein: { lo: 50, hi: 60 }, sodiumMax: 2000, avoid: ['fish'], cuisine: cu });
  ok(!/patis|fish/i.test(JSON.stringify(nf.days.map(d => [d.seasoning, d.flags, d.meals.map(m => [m.name, m.text])])).replace(/no fish sauce/g, '')), cu + ': fish-free week names no fish or fish sauce');
  nf.days.forEach(d => ok(d.totals.sodium + d.seasoning.sodiumMg <= 2000, cu + ' ' + d.label + ': seasoning fits the day'));
});

console.log(pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
