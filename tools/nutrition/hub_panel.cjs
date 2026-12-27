#!/usr/bin/env node
/* Numbers for the Nutrition Tools landing panel (/nutrition-tools), computed by the tools' own engine from the tools' own
   samples, for one fictional patient. Prints JSON; tools/nutrition/build_hub.py writes the result into the page. */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const A = path.join(__dirname, '..', '..', 'assets'), read = f => fs.readFileSync(path.join(A, f), 'utf8');
const w = {}; w.window = w; vm.createContext(w);
vm.runInContext(read('ckd-nutrition-core.js'), w);
vm.runInContext(read('ckd-foods.js'), w);
const literal = (file, name) => {
  const s = read(file), i = s.indexOf('var ' + name + ' = {'), j = s.indexOf('\n  };', i);
  if (i < 0 || j < 0) throw new Error(name + ' not found in ' + file);
  return vm.runInNewContext('(' + s.slice(s.indexOf('{', i), j + 4) + ')');
};
const N = w.RCMNutri, F = w.RCM_CKD_FOODS;
const patient = { stage: 'hd', weight: 58, height: 158, sex: 'F', age: 56, serumK: 5.6, serumP: 6.1, urineOutput: 200 };
const t = N.targets(patient), b = N.mealBudget(t);
const dish = process.argv[2] || 'tinola', pack = process.argv[3] || 'noodles';
const ex = literal('ckd-recipe.js', 'EXAMPLES')[dish], sm = literal('ckd-label.js', 'SAMPLES')[pack];
const r = N.analyzeRecipe(ex[2], ex[1], F, { leach: false, sabawShare: 1 });
const L = N.parseLabel(sm[1]), adds = N.scanIngredients(L.ingredients || '');
const keys = ['sodium', 'potassium', 'phosphorus', 'protein'];
const lim = { sodium: b.sodium, potassium: b.potassium, phosphorus: b.phosphorus, protein: b.proteinLo };
const judge = (v, k) => v === null || v === undefined ? { v: null, level: 'unknown', pct: null } : Object.assign({ v }, (({ level, pct }) => ({ level, pct }))(N.rate(v, lim[k], k === 'protein')));
const top = k => (r.lines.filter(l => !l.skip && l.nut && l.nut[k] !== null).sort((a, c) => c.nut[k] - a.nut[k])[0] || {}).raw;
const out = { patient, day: { sodium: t.sodium.max, potassium: t.potassium.max, phosphorus: t.phosphorus.max, proteinLo: t.protein.lo, proteinHi: t.protein.hi, fluid: t.fluid.max },
  meal: lim,
  dish: { name: ex[0], serves: ex[1], values: {}, unknown: {}, top: { sodium: top('sodium'), potassium: top('potassium') } },
  pack: { name: sm[0].replace(/ \(sample\)$/, ''), serving: L.serving, values: {}, additives: adds.map(a => ({ kind: a.kind, text: a.text })) } };
keys.forEach(k => { out.dish.values[k] = judge(r.perServing[k], k); out.dish.unknown[k] = (r.unknown[k] || []).length; out.pack.values[k] = judge(L[k], k); });
process.stdout.write(JSON.stringify(out, null, 1));
