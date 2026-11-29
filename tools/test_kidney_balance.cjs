// Tests for assets/kidney-balance-core.js. Run: node tools/test_kidney_balance.cjs
// Expected values are computed by hand from the blueprint fixtures, not by the implementation.
const K = require('../assets/kidney-balance-core.js');
let pass = 0, fail = 0;
function near(a, b, tol, name) {
  const ok = typeof a === 'number' && isFinite(a) && Math.abs(a - b) <= tol;
  ok ? pass++ : (fail++, console.log('FAIL', name, 'got', a, 'expected', b));
}
function is(a, b, name) { a === b ? pass++ : (fail++, console.log('FAIL', name, 'got', a, 'expected', b)); }
function hasErr(r, field, name) { (!r.ok && r.errors.some(e => e.field === field)) ? pass++ : (fail++, console.log('FAIL', name, JSON.stringify(r))); }

// Fixture: GFR 125, PNa 140, excretion 150 mmol/day
let r = K.filteredLoad({ gfr: 125, conc: 140, concUnit: 'mmolL', excretion: 150, excUnit: 'mmol' });
near(r.filteredVolumeLday, 180, 1e-9, 'filtered volume 180 L/day');
near(r.filteredLoad, 25200, 1e-9, 'filtered Na 25,200 mmol/day');
near(r.recoveryPct, 99.4047619047619, 1e-9, 'apparent net recovery 99.4047619%');
near(r.netRemoval, 25050, 1e-9, 'net removal 25,050 mmol/day');
is(r.status, 'net-recovery', 'status net-recovery');

// Water returned in the 1.5 L scenario: (180-1.5)/180
near((180 - 1.5) / 180 * 100, 99.16666666666667, 1e-9, 'water returned 99.1667%');

// mg/dL route: glucose 100 mg/dL, GFR 125 -> 125*100*14.4 = 180,000 mg/day
r = K.filteredLoad({ gfr: 125, conc: 100, concUnit: 'mgdL', mw: 180.16 });
near(r.filteredLoad, 180000, 1e-6, 'glucose filtered 180,000 mg/day');
near(r.filteredLoadAlt, 180000 / 180.16, 1e-6, 'glucose filtered in mmol/day');
is(r.loadUnit, 'mg', 'mg family');

// Net secretion is a valid modeled result (creatinine)
r = K.filteredLoad({ gfr: 100, conc: 1, concUnit: 'mgdL', excretion: 1600, excUnit: 'mg', mw: 113.12 });
near(r.filteredLoad, 1440, 1e-9, 'creatinine filtered 1,440 mg/day');
is(r.status, 'net-secretion', 'net secretion status');
near(r.recoveryPct, 100 * (1440 - 1600) / 1440, 1e-9, 'negative apparent recovery');

// Complete reabsorption, no secretion -> zero excretion -> 100% recovery
r = K.filteredLoad({ gfr: 125, conc: 5, concUnit: 'mmolL', excretion: 0, excUnit: 'mmol' });
near(r.recoveryPct, 100, 1e-12, 'complete reabsorption 100%');

// Invariant: doubling GFR doubles load at fixed concentration
const a = K.filteredLoad({ gfr: 60, conc: 140, concUnit: 'mmolL' }).filteredLoad;
const b = K.filteredLoad({ gfr: 120, conc: 140, concUnit: 'mmolL' }).filteredLoad;
near(b / a, 2, 1e-12, 'doubling GFR doubles filtered load');

// Validation: blanks are not zero; zero/negative denominators rejected
hasErr(K.filteredLoad({ gfr: null, conc: 140, concUnit: 'mmolL' }), 'gfr', 'blank GFR rejected');
hasErr(K.filteredLoad({ gfr: 0, conc: 140, concUnit: 'mmolL' }), 'gfr', 'zero GFR rejected');
hasErr(K.filteredLoad({ gfr: -5, conc: 140, concUnit: 'mmolL' }), 'gfr', 'negative GFR rejected');
hasErr(K.filteredLoad({ gfr: 100, conc: -1, concUnit: 'mmolL' }), 'conc', 'negative conc rejected');
hasErr(K.filteredLoad({ gfr: 100, conc: 1, concUnit: 'mgdL', excretion: 10, excUnit: 'mmol' }), 'excretion', 'mixed units need MW');
// Zero filtered load with excretion: no division
r = K.filteredLoad({ gfr: 100, conc: 0, concUnit: 'mmolL', excretion: 5, excUnit: 'mmol' });
is(r.recoveryPct, null, 'no recovery % when load is zero');
is(r.status, 'secretion-only', 'secretion-only status');

// parseNum
is(K.parseNum('').blank, true, 'blank string is blank');
is(K.parseNum('   ').blank, true, 'spaces are blank');
is(K.parseNum('abc').invalid, true, 'text invalid');
is(K.parseNum('1e999').invalid, true, 'infinity invalid');
near(K.parseNum('1,440.5').value, 1440.5, 1e-12, 'thousands separator');
near(K.parseNum('0').value, 0, 0, 'zero parses as zero');

// Unit conversion round trips
near(K.convertConc(K.convertConc(140, 'mmolL', 'mgdL', 22.99), 'mgdL', 'mmolL', 22.99), 140, 1e-9, 'Na round trip');
near(K.convertConc(5.5, 'mmolL', 'mgdL', 180.16), 99.088, 1e-9, 'glucose 5.5 mmol/L = 99.088 mg/dL');
near(K.convertAmount(K.convertAmount(250, 'mg', 'mmol', 60.06), 'mmol', 'mg', 60.06), 250, 1e-9, 'urea amount round trip');
let threw = false; try { K.convertConc(1, 'mmolL', 'mgdL', null); } catch (e) { threw = true; }
is(threw, true, 'conversion without MW throws');

// Water–solute fixtures
near(K.waterSolute({ osmoles: 600, uosm: 100 }).volumeLday, 6, 1e-12, '600/100 = 6 L/day');
near(K.waterSolute({ osmoles: 600, uosm: 600 }).volumeLday, 1, 1e-12, '600/600 = 1 L/day');
const v1 = K.waterSolute({ osmoles: 700, uosm: 350 }).volumeLday, v2 = K.waterSolute({ osmoles: 700, uosm: 700 }).volumeLday;
near(v1 / v2, 2, 1e-12, 'doubling Uosm halves volume');
hasErr(K.waterSolute({ osmoles: 600, uosm: 0 }), 'uosm', 'zero Uosm rejected');
hasErr(K.waterSolute({ osmoles: null, uosm: 300 }), 'osmoles', 'blank osmoles rejected');

// Clearances fixture: Uosm 600, Posm 300, V 1 -> Cosm 2, CH2O -1
r = K.clearances({ uosm: 600, posm: 300, v: 1 });
near(r.cosm, 2, 1e-12, 'Cosm 2 mL/min'); near(r.ch2o, -1, 1e-12, 'CH2O -1 mL/min');
r = K.clearances({ uosm: 100, posm: 300, v: 6 });
near(r.cosm, 2, 1e-12, 'dilute Cosm 2'); near(r.ch2o, 4, 1e-12, 'dilute CH2O +4');
hasErr(K.clearances({ uosm: 600, posm: 0, v: 1 }), 'posm', 'zero Posm rejected');
near(K.urineFlow(1440, 1440), 1, 1e-12, 'urine flow 1 mL/min');

// De-indexing fixture: 90 x 2.0 / 1.73 = 104.0462427...
r = K.deindex({ egfr: 90, bsa: 2.0 });
near(r.absolute, 104.04624277456648, 1e-9, 'de-indexed 104.04624 mL/min');
near(K.bsaMosteller(180, 80), Math.sqrt(4), 1e-12, 'Mosteller 180 cm 80 kg = 2.0');
r = K.deindex({ egfr: 90, heightCm: 180, weightKg: 80 });
is(r.method, 'Mosteller', 'method label'); near(r.absolute, 104.04624277456648, 1e-9, 'de-index via height/weight');
hasErr(K.deindex({ egfr: 90 }), 'bsa', 'missing BSA rejected');
near(K.deindex({ egfr: 60, bsa: 1.73 }).absolute, 60, 1e-12, 'BSA 1.73 leaves value unchanged');

// Display never shows NaN/Infinity
is(K.fmt(NaN, 1), '—', 'NaN shown as dash'); is(K.fmt(Infinity, 1), '—', 'Infinity shown as dash');
is(K.fmt(25200, 0), '25,200', 'thousands formatting');

console.log(`${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
