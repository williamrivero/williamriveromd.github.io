#!/usr/bin/env node
/* Kidney Kitchen reference record per dish (Phase 26 SEO, Dec 20 2026).
   One stable "reference plate" per recipe: 1 family plate as written (the recipe divided by its plates), dish only,
   no rice and no dialysis extras. Computed with the SAME food table and the SAME arithmetic as the on-page label
   (compute() and costPerPlate() in assets/kidney-kitchen.js), so the static HTML, the Recipe JSON-LD and the
   interactive label agree. tests/kitchen_seo_check.py compares this file with the live label in a browser.
   Unknown values stay unknown (null + the ingredients that lack them), never 0.
   Usage: node tools/kitchen/reference_nutrition.cjs  -> writes tools/kitchen/reference.json */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const ROOT = path.resolve(__dirname, '..', '..');
const ctx = { window: {}, console, location: { pathname: "/kidney-kitchen/", search: "", hash: "" }, document: {readyState: "loading", addEventListener() {}} };
ctx.self = ctx.window;
vm.createContext(ctx);
for (const f of ['assets/ckd-foods.js', 'assets/ckd-filipino.js', 'assets/kidney-kitchen-data.js', 'assets/ckd-nutrition-core.js', 'assets/kidney-kitchen.js']) {
  vm.runInContext(fs.readFileSync(path.join(ROOT, f), 'utf8'), ctx, { filename: f });
}
const W = ctx.window;
const FOODS = (W.RCM_CKD_FOODS || []).concat(W.RCM_FILIPINO_FOODS || []);
const D = W.RCMKitchenData;
if (!FOODS.length || !D) throw new Error('food table or kitchen data did not load');
const FOOD = {}; FOODS.forEach(f => { FOOD[f.id] = f; });
const NUTS = ['kcal', 'protein', 'fat', 'carb', 'sodium', 'potassium', 'phosphorus'];
// Extra label rows: same rules as compute() in kidney-kitchen.js (range when an ingredient has no reported value).
const XNUTS = ['satfat', 'fiber', 'sugar', 'chol'], XCAP = { satfat: 'fat', fiber: 'carb', sugar: 'carb' }, XOVR = { rcm3498: { chol: 0, fiber: 1.0, satfat: 0.01 } };

// Mirror of compute() in assets/kidney-kitchen.js
function plateGrams(r, i, plate) { return i.plate ? i.plate[plate === 'family' ? 'family' : plate] : i.g / r.servings; }
function compute(r, plate, rice) {
  const t = {}, unk = {}, items = [], hi = {};
  NUTS.concat(XNUTS).forEach(n => { t[n] = 0; unk[n] = []; hi[n] = 0; });
  function add(fid, g, name) {
    const f = FOOD[fid]; if (!f) { NUTS.concat(XNUTS).forEach(n => { unk[n].push(name); hi[n] = Infinity; }); return; }
    items.push({ f, g });
    NUTS.forEach(n => { const v = f.per100[n]; if (v === null || v === undefined) unk[n].push(name); else t[n] += v * g / 100; });
    XNUTS.forEach(n => {
      let v = f.per100[n]; if ((v === null || v === undefined) && XOVR[fid]) v = XOVR[fid][n];
      if (v !== null && v !== undefined) { t[n] += v * g / 100; hi[n] += v * g / 100; return; }
      unk[n].push(name);
      const cap = XCAP[n] ? f.per100[XCAP[n]] : null;
      hi[n] += (cap === null || cap === undefined) ? Infinity : cap * g / 100;
    });
  }
  r.ingredients.forEach(i => add(i.food, plateGrams(r, i, plate), i.label));
  ((r.plate_extra || {})[plate] || []).forEach(i => add(i.food, i.g, i.label));
  if (rice && r.side) add(r.side.food, r.side.g, r.side.label);
  const grams = items.reduce((a, x) => a + (x.f.liquid ? 0 : x.g), 0);
  const fluid = (r.fluid && r.fluid[plate]) || 0;
  return { t, unk, hi, grams, fluid };
}
const out = { generated_by: 'tools/kitchen/reference_nutrition.cjs', basis: '1 family plate as written (recipe divided by its plates), dish only: no rice, no dialysis extras; raw-ingredient values, cooking losses not counted',
  price_source: D.priceSource, price_url: D.priceUrl, price_week: D.priceWeek, recipes: {} };
for (const slug of Object.keys(D.recipes).sort()) {
  const r = D.recipes[slug];
  const c = compute(r, 'family', false);
  const withRice = r.side ? compute(r, 'family', true) : null;
  const nut = {}, missing = {};
  NUTS.forEach(n => {
    nut[n] = c.unk[n].length ? null : Math.round(c.t[n] * 10) / 10;
    if (c.unk[n].length) missing[n] = [...new Set(c.unk[n])];
  });
  const cost = W.RCMKitchen.costPerPlate(r, 'family', 'low');
  const high = W.RCMKitchen.costPerPlate(r, 'family', 'high');
  out.recipes[slug] = {
    servings: r.servings,
    serving_g: Math.round(c.grams / 5) * 5,   // same rounding as the label
    fluid_ml: c.fluid,
    per_plate: nut,
    // satfat/fiber/sugar g, chol mg: value when known (or when the range rounds to one value), else null + range [low, high or null]
    extra: Object.fromEntries(XNUTS.map(n => { const lo = Math.round(c.t[n] * 10) / 10, h = c.hi[n] === Infinity ? null : Math.round(c.hi[n] * 10) / 10;
      return [n, (!c.unk[n].length || lo === h) ? lo : null]; })),
    extra_range: Object.fromEntries(XNUTS.filter(n => c.unk[n].length).map(n => [n, [Math.round(c.t[n] * 10) / 10, c.hi[n] === Infinity ? null : Math.round(c.hi[n] * 10) / 10, [...new Set(c.unk[n])]]])),
    missing,
    rice_side: r.side ? { label: r.side.label, g: r.side.g, kcal: Math.round(withRice.t.kcal - c.t.kcal), protein: Math.round((withRice.t.protein - c.t.protein) * 10) / 10, potassium: Math.round(withRice.t.potassium - c.t.potassium), phosphorus: Math.round(withRice.t.phosphorus - c.t.phosphorus), sodium: Math.round(withRice.t.sodium - c.t.sodium), carb: Math.round(withRice.t.carb - c.t.carb) } : null,
    cost: { per_plate_php: Math.round(cost.per * 100) / 100, upper_php: Math.round(high.per * 100) / 100, includes_rice: !!r.side, complete: cost.major.length === 0, not_priced_major: cost.major, not_priced: [...new Set(cost.unpriced)] },
    proxies: r.ingredients.filter(i => i.proxy).map(i => i.proxy),
  };
}
fs.writeFileSync(path.join(ROOT, 'tools/kitchen/reference.json'), JSON.stringify(out, null, 1) + '\n');
console.log('reference.json:', Object.keys(out.recipes).length, 'recipes');
