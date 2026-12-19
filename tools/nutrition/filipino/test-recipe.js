// Run with node tools/nutrition/filipino/test-recipe.js from the repository root.
const assert = require('node:assert/strict');
const core = require('../../../assets/ckd-nutrition-core.js');
const base = require('../../../assets/ckd-foods.js');
global.window = {};
require('../../../assets/ckd-filipino.js');
const entries = window.RCM_FILIPINO_FOODS;
const foods = base.concat(entries);
assert.equal(new Set(entries.map(row => row.id)).size, 42);
for (const entry of entries) {
  const recipe = core.analyzeRecipe('75.5 g ' + entry.name, 1, foods, {});
  assert.equal(recipe.lines[0].food.id, entry.id);
  assert.equal(recipe.lines[0].grams, 75.5);
  for (const [key, value] of Object.entries(entry.per100)) {
    if (value === null) assert.equal(recipe.unknown[key].length, 1);
    else assert.ok(Math.abs(recipe.perServing[key] - value * .755) < 1e-6, entry.id + key);
  }
}
