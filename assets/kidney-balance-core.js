/* Kidney Balance Explorer: pure calculation core (no DOM).
 * renalcarematters.com · Normal Kidney Physiology course · v1.0 (Nov 30, 2026)
 * Educational model only. Not a clinical decision tool; no prescriptions are produced.
 * Used by guides/calc-kidney-balance-explorer.html and tested by tools/test_kidney_balance.cjs.
 */
(function (root, factory) {
  var api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.KBCore = api;
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var MIN_PER_DAY = 1440;          // minutes in a day
  var DL_PER_L = 10;               // deciliters in a liter

  // Molecular weights (g/mol) used only for mg/dL <-> mmol/L conversion of the named substance.
  var SOLUTES = {
    sodium:     { label: 'Sodium (Na⁺)',       mw: 22.99,  free: true,  note: 'Freely filtered; reabsorbed along the whole nephron.' },
    potassium:  { label: 'Potassium (K⁺)',     mw: 39.10,  free: true,  note: 'Freely filtered; mostly reabsorbed early, then secreted or reabsorbed distally.' },
    glucose:    { label: 'Glucose',            mw: 180.16, free: true,  note: 'Freely filtered; normally reabsorbed almost completely in the proximal tubule.' },
    urea:       { label: 'Urea',               mw: 60.06,  free: true,  note: 'Freely filtered; partly reabsorbed and recycled in the medulla.' },
    creatinine: { label: 'Creatinine',         mw: 113.12, free: true,  note: 'Freely filtered and also secreted by the proximal tubule, so excretion can exceed the filtered load.' },
    custom:     { label: 'Other solute',       mw: null,   free: null,  note: 'You must confirm the solute is freely filtered (not protein-bound) for this model to apply.' }
  };

  function parseNum(raw) {
    if (raw === null || raw === undefined) return { ok: false, blank: true };
    var s = String(raw).trim();
    if (s === '') return { ok: false, blank: true };
    if (!/^[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?$/.test(s.replace(/,/g, ''))) return { ok: false, invalid: true };
    var v = Number(s.replace(/,/g, ''));
    if (!isFinite(v)) return { ok: false, invalid: true };
    return { ok: true, value: v };
  }

  // Convert a concentration between mmol/L and mg/dL for a substance of molecular weight mw.
  function convertConc(value, from, to, mw) {
    if (from === to) return value;
    if (!(mw > 0)) throw new Error('A molecular weight is needed to convert between mmol/L and mg/dL.');
    if (from === 'mmolL' && to === 'mgdL') return value * mw / DL_PER_L;
    if (from === 'mgdL' && to === 'mmolL') return value * DL_PER_L / mw;
    throw new Error('Unknown unit');
  }
  // Convert an amount per day between mmol/day and mg/day.
  function convertAmount(value, from, to, mw) {
    if (from === to) return value;
    if (!(mw > 0)) throw new Error('A molecular weight is needed to convert between mmol/day and mg/day.');
    if (from === 'mmol' && to === 'mg') return value * mw;
    if (from === 'mg' && to === 'mmol') return value / mw;
    throw new Error('Unknown unit');
  }

  function err(field, msg) { return { field: field, message: msg }; }

  /* Filtered load and tubular recovery.
   * inp: { gfr (absolute mL/min), conc, concUnit ('mmolL'|'mgdL'), excretion (optional), excUnit ('mmol'|'mg'), mw (optional) }
   */
  function filteredLoad(inp) {
    var errors = [];
    var gfr = inp.gfr, conc = inp.conc, exc = inp.excretion;
    if (gfr === null || gfr === undefined) errors.push(err('gfr', 'Enter an absolute GFR in mL/min.'));
    else if (!(gfr > 0)) errors.push(err('gfr', 'GFR must be greater than zero.'));
    if (conc === null || conc === undefined) errors.push(err('conc', 'Enter the plasma concentration.'));
    else if (conc < 0) errors.push(err('conc', 'A concentration cannot be negative.'));
    if (exc !== null && exc !== undefined && exc < 0) errors.push(err('excretion', 'Excretion cannot be negative.'));
    if (inp.concUnit !== 'mmolL' && inp.concUnit !== 'mgdL') errors.push(err('conc', 'Choose mmol/L or mg/dL.'));
    var hasExc = exc !== null && exc !== undefined;
    // An excretion unit that differs from the concentration family needs a molecular weight.
    var concFamily = inp.concUnit === 'mmolL' ? 'mmol' : 'mg';
    if (hasExc && inp.excUnit !== concFamily && !(inp.mw > 0)) errors.push(err('excretion', 'To compare mg and mmol amounts, choose a named solute or enter its molecular weight.'));
    if (errors.length) return { ok: false, errors: errors };

    var filteredVolumeLday = gfr * MIN_PER_DAY / 1000;          // = GFR × 1.44
    var load = inp.concUnit === 'mmolL'
      ? gfr * conc * MIN_PER_DAY / 1000                          // mmol/day = GFR × P × 1.44
      : gfr * conc * MIN_PER_DAY / 100;                          // mg/day = GFR × P(mg/dL) × 14.4
    var out = {
      ok: true,
      filteredVolumeLday: filteredVolumeLday,
      filteredLoad: load,
      loadUnit: concFamily,                                      // 'mmol' or 'mg' per day
      hasExcretion: hasExc
    };
    if (inp.mw > 0) out.filteredLoadAlt = convertAmount(load, concFamily, concFamily === 'mmol' ? 'mg' : 'mmol', inp.mw);
    if (hasExc) {
      var excSame = convertAmount(exc, inp.excUnit, concFamily, inp.mw);
      out.excretion = excSame;
      if (load === 0) {
        out.status = excSame === 0 ? 'none' : 'secretion-only';
        out.netRemoval = -excSame;
        out.recoveryPct = null;
      } else {
        out.netRemoval = load - excSame;                         // net removal from the filtrate
        out.recoveryPct = 100 * (load - excSame) / load;         // apparent net fractional recovery
        out.excretedPct = 100 * excSame / load;
        out.status = excSame > load ? 'net-secretion' : (excSame === load ? 'no-net-transport' : 'net-recovery');
      }
    }
    return out;
  }

  /* Water–solute balance: urine volume (L/day) ≈ osmole excretion (mOsm/day) ÷ urine osmolality (mOsm/kg). */
  function waterSolute(inp) {
    var errors = [];
    if (inp.osmoles === null || inp.osmoles === undefined) errors.push(err('osmoles', 'Enter the daily osmole excretion.'));
    else if (!(inp.osmoles > 0)) errors.push(err('osmoles', 'Osmole excretion must be greater than zero.'));
    if (inp.uosm === null || inp.uosm === undefined) errors.push(err('uosm', 'Enter a urine osmolality.'));
    else if (!(inp.uosm > 0)) errors.push(err('uosm', 'Urine osmolality must be greater than zero.'));
    if (errors.length) return { ok: false, errors: errors };
    return { ok: true, volumeLday: inp.osmoles / inp.uosm };
  }

  /* Osmolar clearance and solute-free water clearance. V in mL/min; Uosm and Posm in the same unit (mOsm/kg). */
  function clearances(inp) {
    var errors = [];
    if (inp.uosm === null || inp.uosm === undefined) errors.push(err('uosm', 'Enter the urine osmolality.'));
    else if (inp.uosm < 0) errors.push(err('uosm', 'Osmolality cannot be negative.'));
    if (inp.posm === null || inp.posm === undefined) errors.push(err('posm', 'Enter the plasma osmolality.'));
    else if (!(inp.posm > 0)) errors.push(err('posm', 'Plasma osmolality must be greater than zero.'));
    if (inp.v === null || inp.v === undefined) errors.push(err('v', 'Enter the urine flow in mL/min.'));
    else if (inp.v < 0) errors.push(err('v', 'Urine flow cannot be negative.'));
    if (errors.length) return { ok: false, errors: errors };
    var cosm = inp.uosm * inp.v / inp.posm;
    return { ok: true, cosm: cosm, ch2o: inp.v - cosm, ratio: inp.uosm / inp.posm };
  }

  /* Urine flow from a timed collection: V (mL/min) = total volume (mL) ÷ minutes. */
  function urineFlow(totalMl, minutes) {
    if (!(totalMl >= 0) || !(minutes > 0)) return null;
    return totalMl / minutes;
  }

  /* Body surface area, Mosteller convention: √(height cm × weight kg ÷ 3600). */
  function bsaMosteller(heightCm, weightKg) {
    if (!(heightCm > 0) || !(weightKg > 0)) return null;
    return Math.sqrt(heightCm * weightKg / 3600);
  }

  /* De-index an indexed eGFR: absolute (mL/min) = indexed (mL/min/1.73 m²) × BSA ÷ 1.73. */
  function deindex(inp) {
    var errors = [];
    if (inp.egfr === null || inp.egfr === undefined) errors.push(err('egfr', 'Enter the indexed eGFR.'));
    else if (!(inp.egfr > 0)) errors.push(err('egfr', 'eGFR must be greater than zero.'));
    var bsa = inp.bsa;
    var method = 'entered';
    if ((bsa === null || bsa === undefined) && inp.heightCm != null && inp.weightKg != null) {
      bsa = bsaMosteller(inp.heightCm, inp.weightKg); method = 'Mosteller';
      if (bsa === null) errors.push(err('bsa', 'Height and weight must both be greater than zero.'));
    }
    if (bsa === null || bsa === undefined) { if (!errors.some(function (e) { return e.field === 'bsa'; })) errors.push(err('bsa', 'Enter a BSA, or height and weight.')); }
    else if (!(bsa > 0)) errors.push(err('bsa', 'BSA must be greater than zero.'));
    if (errors.length) return { ok: false, errors: errors };
    return { ok: true, bsa: bsa, method: method, absolute: inp.egfr * bsa / 1.73 };
  }

  function round(x, dp) { var f = Math.pow(10, dp); return Math.round(x * f) / f; }
  function fmt(x, dp) {
    if (x === null || x === undefined || !isFinite(x)) return '—';
    return Number(x).toLocaleString('en-US', { minimumFractionDigits: dp, maximumFractionDigits: dp });
  }

  return {
    VERSION: '1.0',
    SOLUTES: SOLUTES,
    parseNum: parseNum,
    convertConc: convertConc,
    convertAmount: convertAmount,
    filteredLoad: filteredLoad,
    waterSolute: waterSolute,
    clearances: clearances,
    urineFlow: urineFlow,
    bsaMosteller: bsaMosteller,
    deindex: deindex,
    round: round,
    fmt: fmt
  };
});
