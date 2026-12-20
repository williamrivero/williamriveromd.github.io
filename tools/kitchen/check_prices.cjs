// Run from the repository root after rebuilding the recipe data and reference.
const assert = require('node:assert/strict');
global.window = global;
global.document = {readyState: 'loading', addEventListener() {}};
require('../../assets/ckd-nutrition-core.js');
require('../../assets/kidney-kitchen-data.js');
require('../../assets/kidney-kitchen.js');
const {recipes, psa} = RCMKitchenData;
const ref = require('./reference.json').recipes;
const {costPerPlate, potList} = RCMKitchen;
const cents = n => Math.round(n * 100);
let count = 0;
for (const region of Object.keys(psa.regions)) {
  global.localStorage = {getItem: key => key === 'rcm-kitchen-region' ? region : null};
  for (const [slug, r] of Object.entries(recipes)) {
    for (const plate of ['nd','hd','family']) {
      const low = costPerPlate(r, plate, 'low');
      const high = costPerPlate(r, plate, 'high');
      const label = [region, slug, plate].join(' ');
      assert(!low.thin && !low.major.length, label);
      for (const key of ['per','whole']) {
        assert(low[key] > 0 && high[key] >= low[key] && Number.isFinite(high[key]), label);
      }
      if (r.side) assert(costPerPlate(r, plate, 'low', false).per < low.per, label);
      if (region === 'NCR' && plate === 'family') {
        assert.equal(cents(low.per), cents(ref[slug].cost.per_plate_php), label);
        assert.equal(cents(high.per), cents(ref[slug].cost.upper_php), label);
      }
      count++;
    }
  }
}
const fried = recipes['egg-fried-rice-cabbage'];
const cabbage = potList(fried, fried.servings, 0).find(x => x.i.food === 'cabbage');
assert.equal(cabbage.bought, cabbage.g / 0.8);
console.log(count, 'regional plate prices checked');
