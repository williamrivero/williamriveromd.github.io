/* Tests for Palengke Plate draft data (foods + patients).  node tests/palengke_data.test.cjs */
"use strict";
const assert = require("assert");
const path = require("path");
const A = path.resolve(__dirname, "..", "palengke-plate", "assets");
const M = require(path.join(A, "model.js"));
const FOODS = require(path.join(A, "foods.js"));
const PROFILES = require(path.join(A, "profiles.js"));
const byId = Object.fromEntries(FOODS.map(f => [f.id, f]));

// foods: count, stalls, fields
assert.ok(FOODS.length >= 40 && FOODS.length <= 50, "40-50 foods, got " + FOODS.length);
assert.strictEqual(new Set(FOODS.map(f => f.id)).size, FOODS.length, "unique ids");
const STALLS = ["gulayan", "prutasan", "isdaan", "sarisari", "karinderya"];
for (const s of STALLS) assert.ok(FOODS.filter(f => f.stall === s).length >= 6, s + " has at least six foods");
const NUM = ["k", "phos", "na", "fluid", "protein"];
const PREPS = ["leach", "rinse", "noSauce", "halfSabaw"];
for (const f of FOODS) {
  for (const key of ["id", "name", "english", "stall", "portion", "phosClass", "source", "note"]) assert.ok(typeof f[key] === "string" && f[key].length, f.id + "." + key);
  for (const key of NUM) assert.ok(typeof f[key] === "number" && f[key] >= 0 && Number.isFinite(f[key]), f.id + "." + key);
  assert.ok(STALLS.includes(f.stall), f.id + " stall");
  assert.ok(["additive", "animal", "plant"].includes(f.phosClass), f.id + " phosClass");
  assert.ok(["RCM", "PhilFCT", "USDA"].includes(f.source), f.id + " source");
  assert.ok(Array.isArray(f.preps) && f.preps.every(p => PREPS.includes(p)), f.id + " preps");
  if (f.sauceNa !== undefined) assert.ok(typeof f.sauceNa === "number" && f.sauceNa >= 0, f.id + ".sauceNa");
  if (f.preps.includes("noSauce")) assert.ok(f.sauceNa > 0, f.id + " noSauce needs sauceNa");
  assert.ok((f.flags || []).every(x => ["raw", "tacrolimus"].includes(x)), f.id + " flags");
}
// sari-sari labels: at least five carry a "phos" ingredient
const labeled = FOODS.filter(f => f.stall === "sarisari" && (f.label || []).some(l => /phos/i.test(l)));
assert.ok(labeled.length >= 5, "at least five sari-sari items with a phos ingredient, got " + labeled.length);
assert.ok(labeled.every(f => f.phosClass === "additive"), "phos-labeled items are additive class");
// ktx foods that the rules act on exist
assert.ok(FOODS.some(f => (f.flags || []).includes("raw")), "a raw-flagged food exists");
assert.ok(FOODS.some(f => f.sauce === "patis" && f.sauceNa > 0), "a patis-sauced food exists");
assert.ok(FOODS.some(f => f.sauce === "toyo" && f.sauceNa > 0), "a toyo-sauced food exists");
for (const f of FOODS) if (f.sauceNa !== undefined) assert.ok(["toyo", "patis"].includes(f.sauce), f.id + " names its sauce");
const cola = FOODS.find(f => /cola/i.test(f.id));
assert.ok(cola && cola.phosClass === "additive" && cola.fluid > 0 && cola.label.some(l => /phosphoric/i.test(l)), "cola is additive with phosphoric acid label and fluid");
assert.ok(FOODS.some(f => (f.flags || []).includes("tacrolimus")), "a tacrolimus-flagged food exists");

// profiles
assert.deepStrictEqual(PROFILES.map(p => p.id), ["ckd3a", "ckd4k", "ckd5p", "hd", "pd", "ktx"]);
const P = Object.fromEntries(PROFILES.map(p => [p.id, p]));
for (const p of PROFILES) {
  for (const key of ["name", "summary", "lesson", "contrast"]) assert.ok(typeof p[key] === "string" && p[key].length, p.id + "." + key);
  assert.ok(Number.isInteger(p.age) && p.age >= 18, p.id + ".age");
  assert.ok(/not a fluid prescription/.test(p.fluidNote || ""), p.id + ".fluidNote");
  assert.ok(Array.isArray(p.labs) && p.labs.length >= 2 && p.labs.every(l => l.length === 2), p.id + ".labs");
  for (const key of NUM) assert.ok(p.targets[key] === null || (typeof p.targets[key] === "number" && p.targets[key] > 0), p.id + ".targets." + key);
}
assert.strictEqual(P.ckd3a.targets.k, null, "ckd3a has no potassium cap");
for (const id of ["ckd4k", "ckd5p", "hd", "pd", "ktx"]) assert.ok(P[id].targets.k > 0, id + " has a potassium cap");
const maxProtein = Math.max(...PROFILES.map(p => p.targets.protein));
assert.strictEqual(P.pd.targets.protein, maxProtein, "pd protein target is the highest");
assert.deepStrictEqual(P.ktx.rules.slice().sort(), ["noRaw", "noTacrolimusFruit"]);

// seeded PRNG (mulberry32), no dependencies
function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const MEALS = ["breakfast", "lunch", "dinner", "merienda"];
function randomPlate(r, foods, guided) {
  const plate = [];
  for (const meal of MEALS) {
    const n = meal === "merienda" ? Math.floor(r() * 3) : 1 + Math.floor(r() * 3);
    for (let i = 0; i < n; i++) {
      const f = foods[Math.floor(r() * foods.length)];
      const preps = f.preps.filter(() => (guided ? r() < 0.5 : r() < 0.3));
      plate.push({meal, foodId: f.id, preps});
    }
  }
  return plate;
}
const TRIES = 20000;
for (const p of PROFILES) {
  const r = rng(20261206 + p.id.length * 97 + p.age);
  let three = 0;
  const red = {k: false, phos: false, na: false, fluid: false};
  for (let i = 0; i < TRIES; i++) {
    const plate = randomPlate(r, FOODS, i % 2 === 0);
    if (M.stars(plate, byId, p) === 3) three++;
    const z = M.zones(M.totals(plate, byId), p.targets);
    for (const m of Object.keys(red)) if (p.targets[m] != null && z[m] === "red") red[m] = true;
  }
  assert.ok(three >= 1, p.id + ": at least one three-star plate in " + TRIES + " seeded tries");
  for (const m of Object.keys(red)) if (p.targets[m] != null) assert.ok(red[m], p.id + ": a plate reaches red on " + m);
}

// ktx rules: raw / tacrolimus foods can never score above zero stars
{
  const r = rng(77);
  const raw = FOODS.filter(f => (f.flags || []).includes("raw"));
  const tac = FOODS.filter(f => (f.flags || []).includes("tacrolimus"));
  const safe = FOODS.filter(f => !(f.flags || []).length);
  for (const bad of [...raw, ...tac]) {
    for (let i = 0; i < 200; i++) {
      const plate = randomPlate(r, safe, true).concat([{meal: "merienda", foodId: bad.id, preps: []}]);
      assert.strictEqual(M.stars(plate, byId, P.ktx), 0, bad.id + " zeroes ktx stars");
    }
  }
}

console.log("palengke_data: all assertions passed");
