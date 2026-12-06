/* Tests for the Palengke Plate meter model.  node tests/palengke_model.test.cjs */
"use strict";
const assert = require("assert");
const path = require("path");
const M = require(path.resolve(__dirname, "..", "palengke-plate", "assets", "model.js"));

const foods = {
  add:  {id: "add",  k: 100, phos: 100, phosClass: "additive", na: 200, sauceNa: 300, fluid: 50,  protein: 10, preps: ["noSauce", "rinse", "halfSabaw"], stall: "grill", flags: []},
  pot:  {id: "pot",  k: 400, phos: 200, phosClass: "plant",    na: 100, fluid: 0,   protein: 5,  preps: ["leach"], stall: "veg", flags: ["raw"]},
  rice: {id: "rice", k: 50,  phos: 100, phosClass: "animal",   na: 10,  fluid: 0,   protein: 4,  preps: [], stall: "rice", flags: []},
  tac:  {id: "tac",  k: 10,  phos: 10,  phosClass: "plant",    na: 1,   fluid: 0,   protein: 1,  preps: [], stall: "fruit", flags: ["tacrolimus"]},
  soup: {id: "soup", k: 10,  phos: 10,  phosClass: "plant",    na: 100, fluid: 200, protein: 1,  preps: ["halfSabaw"], stall: "soup", flags: []},
};
const item = (meal, foodId, preps = []) => ({meal, foodId, preps});

// weights and prep table
assert.deepStrictEqual(M.PHOS_WEIGHT, {additive: 0.9, animal: 0.5, plant: 0.3});
assert.deepStrictEqual(M.PREP, {leach: {k: 0.7}, rinse: {na: 0.7}, noSauce: {dropSauce: true}, halfSabaw: {fluid: 0.5, na: 0.5}});

// effective
assert.strictEqual(M.effective(foods.add, []).phosAbsorbed, 90);
assert.strictEqual(M.effective(foods.add, []).phosListed, 100);
assert.strictEqual(M.effective(foods.pot, ["leach"]).k, 280);
assert.strictEqual(M.effective(foods.rice, ["leach"]).k, 50, "leach ignored when food does not allow it");
assert.strictEqual(M.effective(foods.add, []).na, 500, "sauceNa included by default");
assert.strictEqual(M.effective(foods.add, ["noSauce"]).na, 200, "noSauce drops sauceNa");
assert.strictEqual(M.effective(foods.add, ["rinse"]).na, 350);
assert.strictEqual(M.effective(foods.add, ["halfSabaw"]).fluid, 25);
assert.strictEqual(M.effective(foods.add, ["halfSabaw"]).na, 250);
assert.strictEqual(M.effective(foods.pot, ["noSauce"]).na, 100, "noSauce ignored when not allowed");

// totals, linear sums
let plate = [item("breakfast", "add"), item("lunch", "pot", ["leach"]), item("dinner", "rice")];
assert.deepStrictEqual(M.totals(plate, foods), {k: 100 + 280 + 50, phos: 90 + 60 + 50, na: 500 + 100 + 10, fluid: 50, protein: 19});
const ten = Array.from({length: 10}, () => item("lunch", "rice"));
assert.deepStrictEqual(M.totals(ten, foods), {k: 500, phos: 500, na: 100, fluid: 0, protein: 40});
assert.deepStrictEqual(M.totals([], foods), {k: 0, phos: 0, na: 0, fluid: 0, protein: 0});

// zones
const T = {k: 1000, phos: 1000, na: 1000, fluid: 1000, protein: 100};
const z = (v, key = "k") => M.zones({k: 0, phos: 0, na: 0, fluid: 0, protein: 100, [key]: v}, T)[key];
assert.strictEqual(z(1000), "green");
assert.strictEqual(z(1150), "amber");
assert.strictEqual(z(1160), "red");
assert.strictEqual(z(1151), "red");
assert.strictEqual(z(1000, "fluid"), "green");
assert.strictEqual(z(89, "protein"), "amber");
assert.strictEqual(z(90, "protein"), "green");
assert.strictEqual(z(120, "protein"), "green");
assert.strictEqual(z(121, "protein"), "red");
assert.strictEqual(M.zones({k: 99999, phos: 0, na: 0, fluid: 0, protein: 100}, {...T, k: null}).k, "green");
assert.strictEqual(M.zones({k: 0, phos: 0, na: 0, fluid: 0, protein: 5}, {...T, protein: null}).protein, "green");

// canServe
assert.deepStrictEqual(M.canServe([item("breakfast", "rice"), item("lunch", "rice")]), {ok: false, missing: ["dinner"]});
assert.deepStrictEqual(M.canServe([]), {ok: false, missing: ["breakfast", "lunch", "dinner"]});
assert.deepStrictEqual(M.canServe([item("breakfast", "rice"), item("lunch", "rice"), item("dinner", "rice")]), {ok: true, missing: []});
assert.strictEqual(M.canServe([item("merienda", "rice"), item("lunch", "rice"), item("dinner", "rice")]).ok, false);

// stars. Protein target 20 (green 18-24), caps 1000.
const P = {targets: {k: 1000, phos: 1000, na: 1000, fluid: 1000, protein: 20}};
const sf = {
  a: {id: "a", k: 100, phos: 100, phosClass: "plant", na: 100, fluid: 100, protein: 6, preps: [], stall: "s1", flags: []},
  b: {id: "b", k: 100, phos: 100, phosClass: "plant", na: 100, fluid: 100, protein: 6, preps: [], stall: "s2", flags: []},
  c: {id: "c", k: 100, phos: 100, phosClass: "plant", na: 100, fluid: 100, protein: 6, preps: [], stall: "s3", flags: []},
  big: {id: "big", k: 1200, phos: 100, phosClass: "plant", na: 100, fluid: 100, protein: 0, preps: [], stall: "s1", flags: []},
  amb: {id: "amb", k: 750, phos: 0, phosClass: "plant", na: 0, fluid: 0, protein: 0, preps: [], stall: "s1", flags: []},
  raw: {id: "raw", k: 1, phos: 1, phosClass: "plant", na: 1, fluid: 1, protein: 1, preps: [], stall: "s4", flags: ["raw"]},
  tac: {id: "tac", k: 1, phos: 1, phosClass: "plant", na: 1, fluid: 1, protein: 1, preps: [], stall: "s5", flags: ["tacrolimus"]},
};
const base = [item("breakfast", "a"), item("lunch", "b"), item("dinner", "c")]; // protein 18 -> 90%, all green
assert.strictEqual(M.stars(base, sf, P), 3);
// red meter -> 0
assert.strictEqual(M.stars([...base, item("merienda", "big")], sf, P), 0);
// no red, protein amber (below 90%) -> 1
assert.strictEqual(M.stars([item("breakfast", "a"), item("lunch", "b"), item("dinner", "b")], sf, {targets: {...P.targets, protein: 30}}), 1);
// protein green, one amber cap -> 2
assert.strictEqual(M.stars([...base, item("merienda", "amb")], sf, P), 2);
// all green but only two stalls -> 2
assert.strictEqual(M.stars([item("breakfast", "a"), item("lunch", "b"), item("dinner", "b")], sf, P), 2);
// incomplete plate -> 0
assert.strictEqual(M.stars([item("breakfast", "a"), item("lunch", "b")], sf, P), 0);
// rules
const rawPlate = [...base, item("merienda", "raw")];
assert.strictEqual(M.stars(rawPlate, sf, P), 3, "raw ok without rule");
assert.strictEqual(M.stars(rawPlate, sf, {...P, rules: ["noRaw"]}), 0);
const tacPlate = [...base, item("merienda", "tac")];
assert.strictEqual(M.stars(tacPlate, sf, P), 3);
assert.strictEqual(M.stars(tacPlate, sf, {...P, rules: ["noTacrolimusFruit"]}), 0);
assert.strictEqual(M.stars(rawPlate, sf, {...P, rules: ["noTacrolimusFruit"]}), 3, "unrelated rule does not trigger");

console.log("palengke_model: all assertions passed");
