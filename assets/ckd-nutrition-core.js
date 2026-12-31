/* CKD nutrition core: shared engine for the Nutrition Prescription Calculator,
   the CKD Recipe Nutrition Analyzer and the CKD Nutrition Label Scanner.
   Edit THIS file (no build step). Tests: node tests/ckd_nutrition_core.test.cjs

   Rules this engine keeps (William, Dec 8 2026: "make sure the engines are tight"):
   - A value that is not known is null, never 0. Sums carry an "unknown" list so the
     page can say "at least N mg" instead of a false total.
   - Food matching is on whole words; the longest matching alias wins; an
     ingredient that matches nothing is reported, never silently given a profile.
   - Targets come from KDIGO 2024 (CKD), KDOQI 2020 (nutrition) and KDIGO 2021 (BP),
     with the source printed beside each number. Protein for CKD 3-5 not on dialysis:
     clinician-selected strategy, default 0.8 g/kg (William chose this, Dec 8 2026).
*/
(function (root) {
  'use strict';

  // ───────────────────────── Profile and targets ─────────────────────────
  var STAGES = {
    g1:  { label: 'CKD G1–G2',  dialysis: false, ckd: true,  late: false },
    g3a: { label: 'CKD G3a',    dialysis: false, ckd: true,  late: true  },
    g3b: { label: 'CKD G3b',    dialysis: false, ckd: true,  late: true  },
    g4:  { label: 'CKD G4',     dialysis: false, ckd: true,  late: true  },
    g5:  { label: 'CKD G5 (not on dialysis)', dialysis: false, ckd: true, late: true },
    hd:  { label: 'Hemodialysis', dialysis: true, ckd: true, late: true, hd: true },
    pd:  { label: 'Peritoneal dialysis', dialysis: true, ckd: true, late: true, pd: true },
    tx:  { label: 'Kidney transplant', dialysis: false, ckd: true, late: false, tx: true },
    none:{ label: 'No CKD', dialysis: false, ckd: false, late: false }
  };

  // Protein strategies for CKD G3-G5 not on dialysis (g/kg/day).
  var PROTEIN = {
    kdigo:  { lo: 0.8,  hi: 0.8,  label: 'Standard 0.8 g/kg/day', src: 'KDIGO 2024 (avoid >1.3 g/kg/day if at risk of progression)' },
    lpd:    { lo: 0.55, hi: 0.6,  label: 'Low-protein diet 0.55–0.6 g/kg/day', src: 'KDOQI 2020, metabolically stable, under dietitian supervision' },
    vlpd:   { lo: 0.28, hi: 0.43, label: 'Very low-protein diet 0.28–0.43 g/kg/day + ketoanalogues', src: 'KDOQI 2020, with ketoacid/amino acid analogues, close supervision' },
    dm:     { lo: 0.6,  hi: 0.8,  label: 'Diabetes 0.6–0.8 g/kg/day', src: 'KDOQI 2020, CKD G3–G5 with diabetes' }
  };

  function num(v) {
    if (v === null || v === undefined || v === '') return null;
    if (typeof v === 'number') return isFinite(v) ? v : null;
    var s = String(v).trim();
    // "5,8" or "0,95" is a decimal comma (European/hospital printouts); "1,380" and "12,000" are thousands
    if (/^-?\d+,\d{1,2}$/.test(s) || /^-?0,\d+$/.test(s)) s = s.replace(',', '.');
    else s = s.replace(/,/g, '');
    var n = parseFloat(s);
    return isFinite(n) ? n : null;
  }

  // Accept the ways a chart writes stage and sex: 'G4', 'g4', '4', '3B', 'CKD 5D', 'HD', 'Female', 'f'.
  function stageKey(v) {
    var s = String(v || '').toLowerCase().replace(/ckd|stage|\s|-/g, '');
    if (STAGES[s]) return s;
    if (/^(5d|g5d|hd|hemodialysis|haemodialysis|dialysis)$/.test(s)) return 'hd';
    if (/^(pd|capd|apd|g5dpd|peritonealdialysis)$/.test(s)) return 'pd';
    if (/^(tx|transplant|kt|ktx|kidneytransplant)$/.test(s)) return 'tx';
    var m = /^g?([1-5])([ab])?$/.exec(s);
    if (m) { if (m[1] === '1' || m[1] === '2') return 'g1'; if (m[1] === '3') return m[2] === 'b' ? 'g3b' : 'g3a'; return 'g' + m[1]; }
    if (/^(none|no|healthy|nockd)$/.test(s)) return 'none';
    return null;
  }
  function sexKey(v) { return /^\s*f/i.test(String(v || '')) ? 'F' : /^\s*m/i.test(String(v || '')) ? 'M' : null; }
  // Height in cm; a value under 3 is metres and 3-8 is feet (5.4 = 5.4 ft); "5'4" / "5 ft 4 in" also read.
  function heightCm(v) {
    if (v === null || v === undefined || v === '') return null;
    var s = String(v), m = /(\d+(?:\.\d+)?)\s*(?:'|ft|feet|’)\s*(?:(\d+(?:\.\d+)?)\s*(?:"|in|inches|”|'')?)?/i.exec(s);
    if (m && typeof v !== 'number') return Math.round(((+m[1]) * 12 + (+(m[2] || 0))) * 2.54 * 10) / 10;
    var n = num(s.replace(/\s*cm\s*$/i, ''));
    if (n === null || n <= 0) return null;
    if (/\bm\s*$/i.test(s) || n < 3) n *= 100;
    else if (n < 8) n *= 30.48;
    n = Math.round(n * 10) / 10;
    return n >= 45 && n <= 250 ? n : null;
  }
  function weightKg(v) {
    if (v === null || v === undefined || v === '') return null;
    var s = String(v), n = num(s.replace(/\s*(kg|kgs|kilos?|lbs?|pounds?)\s*$/i, ''));
    if (n === null) return null;
    if (/(lbs?|pounds?)\s*$/i.test(s)) n = n * 0.4536;
    n = Math.round(n * 10) / 10;
    return n >= 2 && n <= 350 ? n : null;
  }
  // Serum phosphorus in mg/dL; unit 'mmol' (or a value written with mmol/L) converts (x 3.097).
  function phosMgdl(v, unit) {
    var s = String(v === null || v === undefined ? '' : v), n = num(s.replace(/\s*(mg\/dl|mmol\/l)\s*$/i, ''));
    if (n === null || n <= 0) return null;
    if (/mmol/i.test(unit || '') || /mmol/i.test(s)) n = Math.round(n * 3.097 * 10) / 10;
    return n <= 25 ? n : null;
  }

  // Body weight used for per-kg targets. KDOQI 2020 leaves the choice to judgment;
  // we use actual weight at BMI 18.5–30 and adjusted weight (IBW + 0.4 × excess) above 30.
  function weightBasis(p) {
    var wt = weightKg(p.weight), ht = heightCm(p.height);
    if (!wt) return { kg: null, note: num(p.weight) !== null ? 'Weight ' + p.weight + ' is not a usable body weight (kg)' : 'Weight not given' };
    if (!ht) return { kg: wt, note: num(p.height) !== null ? 'Actual weight (height ' + p.height + ' not usable)' : 'Actual weight (height not given)' };
    var bmi = wt / Math.pow(ht / 100, 2);
    var inches = ht / 2.54;
    // Devine IBW holds from 152 cm (60 in); below that it collapses, so use BMI 22 x height squared instead
    var ibw = inches >= 60 ? (sexKey(p.sex) === 'F' ? 45.5 : 50) + 2.3 * (inches - 60) : 22 * Math.pow(ht / 100, 2);
    if (bmi > 30 && ibw > 0) {
      var adj = ibw + 0.4 * (wt - ibw);
      return { kg: Math.round(adj * 10) / 10, bmi: bmi, note: 'Adjusted body weight (BMI ' + bmi.toFixed(1) + ')' };
    }
    var dry = p.stage === 'hd' || p.stage === 'pd';
    return { kg: wt, bmi: bmi, note: (dry ? 'Dry weight' : 'Actual weight') + ' (BMI ' + bmi.toFixed(1) + (bmi < 18.5 ? '; underweight: energy may need to be set above this from ideal weight, by clinical judgment' : '') + ')' };
  }

  // ───────────────────────── Potassium policy (one source for every nutrition tool) ─────────────────────────
  // Dec 27 2026: the Nutrition Calculator, Recipe Analyzer, Label Scanner (Cibus) and Kidney Kitchen all read this
  // function. Do not write potassium numbers anywhere else. The serum level decides, not the CKD stage: KDOQI 2020
  // (statement 6.4) and KDIGO 2024 give no fixed mg/day, so the mg figures are starting points set by the clinician.
  //   target = what the prescription shows; max = the one number meals are judged and planned against.
  var K_LOW = 3.5, K_MILD = 5.0, K_HIGH = 5.5;   // mmol/L: below K_LOW; above K_MILD; at or above K_HIGH
  function potassiumPolicy(p) {
    p = p || {};
    var k = num(p.serumK), st = STAGES[stageKey(p.stage)] || {}, r;
    if (k !== null && k <= 0) k = null;
    var at = 'Serum K ' + k + ' mmol/L';
    if (k !== null && k < K_LOW) {
      r = { band: 'low', target: 'No limit', max: null, low: true, src: at + ' is low: do not restrict potassium. Ask your doctor about the cause; no potassium supplements or potassium salt substitutes unless prescribed' };
    } else if (k !== null && (k >= K_HIGH || p.hyperkalemia)) {
      r = { band: 'high', target: '2,000 mg', max: 2000, src: at + (k < K_HIGH ? ' with a history of hyperkalemia' : '') + ': restrict. 2,000 mg/day is a common starting point; KDOQI 2020 sets no fixed number' };
    } else if (k !== null && k > K_MILD) {
      r = { band: 'mild', target: '2,000–3,000 mg', max: 2500, src: at + ': moderate restriction (starting point 2,000–3,000 mg/day; meals are judged against 2,500)' };
    } else if (k !== null) {
      r = { band: 'normal', target: 'No limit', max: null, src: at + ' is normal: no restriction needed (KDOQI 2020)' };
    } else if (p.hyperkalemia) {
      r = { band: 'high', target: '2,000 mg', max: 2000, src: 'Recurrent hyperkalemia: restrict (starting point 2,000 mg/day)' };
    } else if (st.hd) {
      r = { band: 'hd-unknown', target: '2,000–3,000 mg', max: 2500, assumed: true, src: 'Hemodialysis, no serum K entered: 2,000–3,000 mg/day starting point (meals are judged against 2,500); adjust to serum K' };
    } else {
      r = { band: 'unknown', target: 'No limit until measured', max: null, assumed: true,
        src: st.pd ? 'Peritoneal dialysis: low potassium is common; restrict only if serum K is high' : 'No serum K entered: restrict only if serum K is high (KDOQI 2020)' };
    }
    r.restrict = r.max !== null; r.unit = 'mg/day';
    return r;
  }

  /* targets(profile) → daily targets with sources.
     profile: {stage, weight, height, sex, age, diabetes, proteinStrategy,
               serumK, serumP, urineOutput (mL/day), edema} */
  function targets(p) {
    p = p || {};
    var sk = stageKey(p.stage), q = {};
    for (var key0 in p) q[key0] = p[key0];
    q.stage = sk || 'none'; q.sex = sexKey(p.sex);
    q.serumP = phosMgdl(p.serumP, p.serumPUnit);
    var kv = num(p.serumK); q.serumK = kv !== null && kv > 0 && kv < 12 ? kv : null;
    var badK = num(p.serumK) !== null && q.serumK === null, badP = num(p.serumP) !== null && q.serumP === null;
    var origStage = p.stage; p = q;
    var st = STAGES[p.stage];
    var wb = weightBasis(p);
    var kg = wb.kg;
    var t = { stage: p.stage, stageLabel: st.label, weightBasis: wb, notes: [] };
    if (origStage && !sk) t.notes.push('Stage "' + origStage + '" was not recognized; targets are for no CKD');
    if (badK) t.notes.push('Serum K was not a plausible value and was ignored');
    if (badP) t.notes.push('Serum P was not a plausible value and was ignored');
    if (/mmol/i.test(String(p.serumPUnit || '')) && p.serumP !== null) t.notes.push('Serum P converted from mmol/L to ' + p.serumP + ' mg/dL');

    // Energy: KDOQI 2020 25–35 kcal/kg/day by age, sex, activity, body composition.
    t.energy = kg ? { lo: Math.round(kg * 25), hi: Math.round(kg * 35), unit: 'kcal/day', src: 'KDOQI 2020: 25–35 kcal/kg/day' } : null;

    // Protein
    var pr;
    if (st.dialysis) {
      pr = { lo: 1.0, hi: 1.2, label: '1.0–1.2 g/kg/day', src: 'KDOQI 2020, hemodialysis and peritoneal dialysis' };
    } else if (st.late && p.stage !== 'g1') {
      var key = p.proteinStrategy && PROTEIN[p.proteinStrategy] ? p.proteinStrategy : 'kdigo';
      pr = PROTEIN[key];
      t.proteinStrategy = key;
    } else if (st.ckd) {
      pr = { lo: 0.8, hi: 0.8, label: '0.8 g/kg/day', src: 'KDIGO 2024 (avoid >1.3 g/kg/day)' };
    } else {
      pr = { lo: 0.8, hi: 0.8, label: '0.8 g/kg/day', src: 'Adult RDA' };
    }
    t.protein = kg ? { lo: Math.round(kg * pr.lo), hi: Math.round(kg * pr.hi), perKg: pr, unit: 'g/day', src: pr.src } : { lo: null, hi: null, perKg: pr, unit: 'g/day', src: pr.src };

    // Sodium: KDIGO 2024 and KDIGO 2021 BP: <2 g/day; KDOQI 2020: <2.3 g/day.
    t.sodium = st.ckd
      ? { max: 2000, unit: 'mg/day', src: 'KDIGO 2024: <2 g/day (KDOQI 2020: <2.3 g/day)' }
      : { max: 2300, unit: 'mg/day', src: 'Adult upper limit' };

    t.potassium = potassiumPolicy(p);

    // Phosphorus: KDOQI 2020: adjust intake to keep serum P normal; prefer natural foods.
    var ph = num(p.serumP);
    if (ph !== null && ph > 4.5) {
      t.phosphorus = { max: 1000, restrict: true, unit: 'mg/day', src: 'Serum P ' + ph + ' mg/dL is high: restrict (800–1,000 mg/day starting point); avoid phosphate additives' };
    } else if (ph !== null) {
      t.phosphorus = { max: null, restrict: false, unit: 'mg/day', src: 'Serum P ' + ph + ' mg/dL is normal: no restriction needed; still limit phosphate additives' };
    } else if (st.dialysis || p.stage === 'g4' || p.stage === 'g5') {
      t.phosphorus = { max: 1000, restrict: true, assumed: true, unit: 'mg/day', src: 'No serum P entered: 800–1,000 mg/day starting point; adjust to serum P (KDOQI 2020)' };
    } else {
      t.phosphorus = { max: null, restrict: false, assumed: true, unit: 'mg/day', src: 'No restriction unless serum P is high (KDOQI 2020)' };
    }

    // Calcium: KDOQI 2020: total 800–1,000 mg/day incl. binders, CKD G3–G4 not on active vitamin D.
    t.calcium = (p.stage === 'g3a' || p.stage === 'g3b' || p.stage === 'g4')
      ? { lo: 800, hi: 1000, unit: 'mg/day total (food + binders + supplements)', src: 'KDOQI 2020, CKD G3–G4 not taking active vitamin D' }
      : { lo: null, hi: null, unit: 'mg/day', src: st.dialysis ? 'Individualize with serum calcium and binder dose' : 'Adult RDA 1,000–1,200 mg/day' };

    // Fluid
    var uo = num(p.urineOutput);
    if (st.hd) {
      t.fluid = { max: 500 + (uo || 0), unit: 'mL/day', assumed: uo === null, src: '500 mL + daily urine output' + (uo === null ? ' (urine output not entered, counted as 0)' : '') };
    } else if (st.pd) {
      t.fluid = { max: null, unit: 'mL/day', src: 'Set by the PD team from ultrafiltration and urine output' };
    } else {
      t.fluid = { max: null, unit: 'mL/day', src: p.edema ? 'Edema: restrict as advised by your doctor' : 'No routine restriction' };
    }
    return t;
  }

  // Per-meal share of the day: 3 meals + 1 snack → each meal 30 %.
  var MEAL_SHARE = 0.3;
  function mealBudget(t, share) {
    share = share || MEAL_SHARE;
    var b = { share: share };
    b.sodium = t.sodium && t.sodium.max ? t.sodium.max * share : null;
    b.potassium = t.potassium && t.potassium.restrict ? t.potassium.max * share : null;
    b.phosphorus = t.phosphorus && t.phosphorus.restrict ? t.phosphorus.max * share : null;
    b.proteinHi = t.protein && t.protein.hi ? t.protein.hi * share : null;
    b.proteinLo = t.protein && t.protein.lo ? t.protein.lo * share : null;
    b.fluid = t.fluid && t.fluid.max ? t.fluid.max * share : null;
    b.energyLo = t.energy ? t.energy.lo * share : null;
    b.energyHi = t.energy ? t.energy.hi * share : null;
    return b;
  }

  // level: 'ok' ≤100 % of budget, 'caution' ≤150 %, 'high' >150 %, 'unknown', 'info' (no budget).
  function rate(value, budget, isMin) {
    if (value === null || value === undefined) return { level: 'unknown', pct: null };
    if (!budget) return { level: 'info', pct: null };
    var pct = value / budget * 100;
    if (isMin) return { level: pct >= 100 ? 'ok' : (pct >= 60 ? 'caution' : 'low'), pct: pct };
    return { level: pct <= 100 ? 'ok' : (pct <= 150 ? 'caution' : 'high'), pct: pct };
  }

  // ───────────────────────── Profile storage ─────────────────────────
  var KEY = 'rcm-ckd-nutri-profile';
  // Kidney Kitchen keeps allergies, eating style, dislikes, conditions and texture in the same profile. Tools that
  // save without those keys (the Nutrition Calculator) keep the saved ones instead of wiping them (Dec 20 2026).
  var KEEP = ['allergies', 'diet', 'dislikes', 'conditions', 'texture'];
  function saveProfile(p) {
    try { var old = loadProfile(); if (old && old.p && p) KEEP.forEach(function (k) { if (p[k] === undefined && old.p[k] !== undefined) p[k] = old.p[k]; }); } catch (e) {}
    try { localStorage.setItem(KEY, JSON.stringify({ v: 1, at: Date.now(), p: p })); return true; } catch (e) { return false; }
  }
  function loadProfile() {
    try { var o = JSON.parse(localStorage.getItem(KEY) || 'null'); return o && o.p ? o : null; } catch (e) { return null; }
  }
  function clearProfile() { try { localStorage.removeItem(KEY); } catch (e) {} }
  // The clinical part of a profile as one string: two profiles with the same signature give the same targets.
  // Tools compare it with the stored profile to notice that another tab changed or removed the patient.
  function profileSig(p) {
    if (!p) return null;
    return JSON.stringify([stageKey(p.stage), num(p.weight), num(p.height), sexKey(p.sex), num(p.serumK), num(p.serumP), num(p.urineOutput),
      p.proteinStrategy || 'kdigo', !!p.diabetes, !!p.hyperkalemia, !!p.edema]);
  }

  // ───────────────────────── Ingredient parsing ─────────────────────────
  var FRAC = { '½': 0.5, '¼': 0.25, '¾': 0.75, '⅓': 1 / 3, '⅔': 2 / 3, '⅛': 0.125, '⅜': 0.375, '⅝': 0.625, '⅞': 0.875 };
  var MASS = { g: 1, gm: 1, gms: 1, gr: 1, gram: 1, grams: 1, gramo: 1, kg: 1000, kgs: 1000, kilo: 1000, kilos: 1000, kilogram: 1000, kilograms: 1000,
    mg: 0.001, oz: 28.35, ounce: 28.35, ounces: 28.35, lb: 453.6, lbs: 453.6, pound: 453.6, pounds: 453.6 };
  var VOL = { ml: 1, mls: 1, milliliter: 1, milliliters: 1, cc: 1, l: 1000, liter: 1000, liters: 1000, litro: 1000,
    cup: 240, cups: 240, tasa: 240, c: 240, tbsp: 15, tbs: 15, tbsps: 15, tablespoon: 15, tablespoons: 15, kutsara: 15, t: 15,
    tsp: 5, tsps: 5, teaspoon: 5, teaspoons: 5, kutsarita: 5 };
  // Count words → portion key on the food record.
  var COUNT = { piece: 'pc', pieces: 'pc', pc: 'pc', pcs: 'pc', piraso: 'pc', whole: 'pc', buo: 'pc', head: 'head', heads: 'head',
    clove: 'clove', cloves: 'clove', butil: 'clove', thumb: 'thumb', thumbs: 'thumb', stalk: 'stalk', stalks: 'stalk', tangkay: 'stalk',
    bunch: 'bunch', bunches: 'bunch', bundle: 'bunch', bundles: 'bunch', tali: 'bunch', can: 'can', cans: 'can', lata: 'can', tin: 'can', sachet: 'pack', sachets: 'pack',
    pack: 'pack', packs: 'pack', packet: 'pack', packets: 'pack', pouch: 'pack', cube: 'cube', cubes: 'cube', slice: 'slice', slices: 'slice',
    fillet: 'pc', fillets: 'pc', link: 'pc', links: 'pc', leaf: 'leaf', leaves: 'leaf', sprig: 'leaf', sprigs: 'leaf',
    pinch: 'pinch', dash: 'pinch', kurot: 'pinch' };
  var SIZE = { small: 0.7, maliit: 0.7, medium: 1, katamtaman: 1, large: 1.35, malaki: 1.35, big: 1.35, jumbo: 1.6 };

  function words(s) {
    return String(s).toLowerCase()
      .replace(/[’']/g, '')
      .replace(/[^a-z0-9ñ]+/g, ' ')
      .trim().split(' ').filter(Boolean);
  }

  function parseQty(s) {
    s = s.trim().replace(/^[-–•*·]\s*/, '');
    s = s.replace(/(\d)([½¼¾⅓⅔⅛⅜⅝⅞])/g, '$1 $2');
    s = s.replace(/^(\d+(?:[.,]\d+)?)\s*([a-zA-Z])/, '$1 $2');
    s = s.replace(/^(\d+)\s+and\s+(\d+\/\d+)/i, '$1 $2');
    s = s.replace(/^(\d+)-(\d+\/\d+)(?!\s*(?:-|–|to)\s*\d)/, '$1 $2');
    var m;
    if ((m = s.match(/^(\d+)\/(\d+)\s*(?:-|–|to)\s*(\d+)\/(\d+)\s*(.*)$/))) return { q: (+m[1] / +m[2] + +m[3] / +m[4]) / 2, rest: m[5], range: true };
    if ((m = s.match(/^(\d+)\s+(\d+)\/(\d+)\s*(.*)$/))) return { q: +m[1] + +m[2] / +m[3], rest: m[4] };
    if ((m = s.match(/^(\d+)\/(\d+)\s*(.*)$/))) return { q: +m[1] / +m[2], rest: m[3] };
    if ((m = s.match(/^(\d+(?:[.,]\d+)?)\s*(?:-|–|to)\s*(\d+(?:[.,]\d+)?)\s*(.*)$/))) return { q: (+m[1].replace(',', '.') + +m[2].replace(',', '.')) / 2, rest: m[3], range: true };
    if ((m = s.match(/^(\d+)\s+([½¼¾⅓⅔⅛⅜⅝⅞])\s*(.*)$/))) return { q: +m[1] + FRAC[m[2]], rest: m[3] };
    if ((m = s.match(/^([½¼¾⅓⅔⅛⅜⅝⅞])\s*(.*)$/))) return { q: FRAC[m[1]], rest: m[2] };
    if ((m = s.match(/^(\d{1,3}(?:,\d{3})+(?![\d.])|\d+(?:[.,]\d+)?)\s*(.*)$/))) return { q: /^\d{1,3}(?:,\d{3})+$/.test(m[1]) ? +m[1].replace(/,/g, '') : +m[1].replace(',', '.'), rest: m[2] };
    if ((m = s.match(/^(a|an|isang|isa)\s+(.*)$/i))) return { q: 1, rest: m[2] };
    if ((m = s.match(/^(half|kalahati)\s+(?:a\s+|of\s+)?(.*)$/i))) return { q: 0.5, rest: m[2] };
    return { q: null, rest: s };
  }

  var ALIAS_INDEX = null;
  function buildIndex(foods) {
    var idx = [];
    foods.forEach(function (f) {
      [f.name].concat(f.aliases || []).forEach(function (a) {
        var w = words(a);
        if (w.length) idx.push({ w: w, food: f, len: w.join(' ').length });
      });
    });
    idx.sort(function (a, b) { return b.w.length - a.w.length || b.len - a.len; });
    return idx;
  }

  function stem(w) { // plural → singular for matching only
    if (w.length > 4 && /ies$/.test(w)) return w.slice(0, -3) + 'y';
    if (w.length > 4 && /(ches|shes|oes|ses)$/.test(w)) return w.slice(0, -2);
    if (w.length > 3 && /s$/.test(w) && !/ss$/.test(w)) return w.slice(0, -1);
    return w;
  }

  // Find the best alias as a contiguous whole-word run inside the ingredient text.
  function matchFood(text, foods) {
    if (!ALIAS_INDEX || ALIAS_INDEX.foods !== foods) { ALIAS_INDEX = buildIndex(foods); ALIAS_INDEX.foods = foods; }
    var tw = words(text).map(stem);
    var best = null;
    for (var i = 0; i < ALIAS_INDEX.length; i++) {
      var e = ALIAS_INDEX[i];
      if (best && (e.w.length < best.w.length)) break; // index sorted by word count
      var aw = e.w.map(stem);
      for (var j = 0; j + aw.length <= tw.length; j++) {
        var ok = true;
        for (var k = 0; k < aw.length; k++) if (tw[j + k] !== aw[k]) { ok = false; break; }
        if (ok) {
          if (!best || e.w.length > best.w.length || (e.w.length === best.w.length && j < best.pos)) best = { w: e.w, food: e.food, pos: j };
          break;
        }
      }
    }
    return best ? best.food : null;
  }

  // Filipino cooked dishes: list their ingredients instead (pancit is left out: it also names dry noodles)
  var DISH = /\b(ginisang|ginisa|guisado|ginataang|ginataan|sinigang|tinola|tinolang|nilaga|nilagang|adobo|adobong|laing|champorado|turon|dinengdeng|pinakbet|pakbet|puto|lugaw|arroz caldo|goto|kare[\s-]?kare|bulalo|menudo|afritada|kaldereta|caldereta|lumpia|sopas|paksiw|sisig|bicol express|tortang|halo[\s-]?halo|biko|suman|bibingka|palabok)\b/i;
  var NOISE = /\b(to taste|optional|for garnish|garnish|as needed|kung gusto)\b/i;

  // Section headings inside an ingredient list ("FILLING", "Beef Papaitan Ingredients", "To cook the fish:").
  function isHeading(raw) {
    if (/\d/.test(raw)) return false;
    var t = raw.replace(/[*_#]/g, '').trim();
    if (/:\s*$/.test(t)) return true;
    if (/\b(ingredients?|sangkap|recipe|you will need)\b/i.test(t)) return true;
    if (/^(to (cook|make|serve|assemble|finish)|for the)\b/i.test(t)) return true;
    var letters = t.replace(/[^A-Za-z]/g, '');
    return letters.length >= 3 && letters === letters.toUpperCase();
  }
  // Named but not eaten in a counted amount ("napa cabbage, for lining the steamer").
  var SERVE_ONLY = /\b(for (lining|serving|dipping|brushing|greasing|dusting|deep[- ]?frying|frying)|to serve|lining)\b/i;
  // Foods this table does not hold that would otherwise hit a wrong entry.
  var NOT_IN_TABLE = /\b(liquid seasoning|water chestnuts?|chocolate|sriracha|chili sauce|chilli sauce|hot sauce|wine(?! vinegar)|sake|mirin|beer|rum|brandy|pork blood|blood|zest|rind|peel(?!ed)|vanilla)\b/i;
  var WT_UNIT = { oz: 28.35, ounce: 28.35, ounces: 28.35, lb: 453.6, lbs: 453.6, pound: 453.6, pounds: 453.6, g: 1, gram: 1, grams: 1, kg: 1000, ml: 1, l: 1000 };
  // A weight written beside a count or can: "1 (28 ounce) can", "1 crab (about 2 lbs)", "2 fillets, 6 ounces each".
  function statedWeight(raw) {
    var re = /(\d+(?:\.\d+)?(?:\s+\d\/\d)?|\d\/\d)\s*-?\s*(oz|ounces?|lbs?|pounds?|grams?|g|kg|ml|l)\b/gi, m;
    while ((m = re.exec(raw))) {
      var n = m[1].indexOf('/') > -1 ? m[1].split(/\s+/).reduce(function (a, x) { var f = x.split('/'); return a + (f.length > 1 ? +f[0] / +f[1] : +x); }, 0) : +m[1];
      var u = m[2].toLowerCase(); if (u === 'ounce') u = 'oz';
      var before = raw.slice(0, m.index), after = raw.slice(re.lastIndex, re.lastIndex + 8);
      var each = /^\s*each\b/i.test(after) || (!/\babout\b|\bapprox/i.test(before) &&
        /^\s*[\d\/.\s½¼¾⅓⅔-]+(?:(?:small|medium|large|big)\s+)?(?:(?:cans?|box(?:es)?|packs?|packages?|jars?|bottles?|sticks?|tins?|pouch(?:es)?|sachets?|bags?|blocks?|bricks?)\s*)?\(\s*$/i.test(before));
      return { g: n * (WT_UNIT[u] || 1), each: each, ml: u === 'ml' || u === 'l' };
    }
    return null;
  }

  /* parseLine(line, foods) → {raw, qty, unit, grams, food, flags[], ml, edible}
     grams = edible grams eaten from the recipe (before dividing by servings). */
  function parseLine(line, foods) {
    var raw = line.trim();
    var out = { raw: raw, qty: null, unit: null, grams: null, food: null, flags: [], ml: null };
    if (!raw) return null;
    if (isHeading(raw)) return null;
    // Several ingredients pasted on one line: split them before analyzing.
    if (raw.length > 80 && (raw.match(/\d+(?:[.\/]\d+)?\s*(?:lbs?|pounds?|tbsp|tablespoons?|tsp|teaspoons?|cups?|grams?|g|kg|oz|ounces?)\b/gi) || []).length >= 2) {
      out.flags.push('run-on'); out.flags.push('unmatched'); return out;
    }
    var toTaste = /to taste|as needed|kung gusto|pinch|dash|kurot/i.test(raw);
    var body = raw.replace(/\([^)]*\)/g, function (m) { return ' ' + m.slice(1, -1) + ' '; });
    var pq = parseQty(body);
    var tokens = words(pq.rest);
    var size = 1, unit = null, i = 0;
    while (i < tokens.length && i < 3) {
      var t = tokens[i];
      if (SIZE[t] !== undefined && unit === null) { size = SIZE[t]; i++; continue; }
      if (unit === null && (MASS[t] !== undefined || VOL[t] !== undefined || COUNT[t] !== undefined)) {
        // "t" and "c" alone are units only right after a number
        if ((t === 't' || t === 'c') && pq.q === null) break;
        unit = t; i++; continue;
      }
      if (t === 'of' || t === 'ng' || t === 'na') { i++; continue; }
      break;
    }
    var name = tokens.slice(i).join(' ');
    var juice = raw.match(/\bjuice (?:of|from) (\d+|one|two|three|a|an|half)?\s*(?:\w+\s)?(lemons?|limes?|calamansi|kalamansi)\b/i);
    var outside = raw.replace(/\([^)]*\)/g, ' ').replace(/,.*$/, '');  // the food is named before notes and commas
    var food = NOT_IN_TABLE.test(outside) && !juice ? null : (juice ? matchFood('lemon juice', foods) : (matchFood(outside, foods) || matchFood(name || pq.rest, foods)));
    out.qty = pq.q; out.unit = unit; out.name = name;
    // A cooked dish ("1 cup ginisang monggo", "1 bowl sinigang") is not its raw ingredient: matching it to
    // dry monggo would count about three cups' worth. Ask for the dish's ingredients instead.
    var dm = DISH.exec(name || pq.rest);
    if (dm) {
      var dw = dm[0].toLowerCase().replace(/[\s-]+/g, ' ');
      var own = food && (food.name + ' ' + (food.aliases || []).join(' ')).toLowerCase().replace(/[\s-]+/g, ' ').indexOf(dw) >= 0;
      if (!own) { out.flags.push('unmatched', 'dish'); out.dish = dm[0]; return out; }
    }
    if (!food) { out.flags.push('unmatched'); return out; }
    // Cooked-rice words win over the generic "rice" (raw) entry.
    if (food.id === 'rice_raw' && /\b(steamed|cooked|day[- ]old|leftover|cold|fried|kanin)\b/i.test(raw)) {
      food = foods.filter(function (x) { return x.id === 'rice_ck'; })[0] || food;
    }
    if (food.id === 'broth_canned' && /\b(powder|granules|cubes?|vegeta)\b/i.test(outside)) food = foods.filter(function (x) { return x.id === 'bouillon'; })[0] || food;
    if (food.id === 'corn' && /\bbaby corn\b/i.test(raw)) size = 0.1;
    // "1 Knorr beef cube" is a bouillon cube, not beef cubes.
    if (food.group === 'protein' && (!unit || COUNT[unit]) && pq.q !== null && pq.q <= 4 && (/\b(knorr|maggi|bouillon|stock cubes?|broth cubes?)\b/i.test(raw) || (/\bcube\b/i.test(raw) && !/\bcubes\b/i.test(raw) && pq.q !== null && pq.q <= 2 && !unit))) {
      food = foods.filter(function (x) { return x.id === 'bouillon'; })[0] || food;
    }
    if (food.id === 'onion' && /\bshallots?\b/i.test(raw) && !/\bfried\b/i.test(raw)) size = 0.3;
    out.food = food;
    var q = pq.q;
    if (juice) {
      var jn = { one: 1, two: 2, three: 3, a: 1, an: 1, half: 0.5 }[String(juice[1] || '').toLowerCase()] || +juice[1] || 1;
      var per = /lime/i.test(juice[2]) ? 30 : /lemon/i.test(juice[2]) ? 45 : 5;
      out.grams = jn * per; out.ml = food.liquid ? out.grams : null; out.flags.push('juice-of');
      return out;
    }
    if (pq.q === null && SERVE_ONLY.test(raw)) { out.flags.push('serve-only'); return out; }
    var sw = (!unit || COUNT[unit]) ? statedWeight(raw) : null;
    if (sw) {
      var gw = sw.g * (sw.each ? (q || 1) : 1);
      out.grams = gw * (food.bone && /\b(bone[- ]?in|whole|with bones?)\b/i.test(raw) && !/\bboneless\b/i.test(raw) ? food.bone : 1);
      out.ml = food.liquid ? gw / (sw.ml ? 1 : (food.density || 1)) : null;
      out.flags.push('stated-weight');
      return out;
    }
    var inch = /^\s*(?:inch|inches|in|cm)\b/i.test(tokens.slice(0, 1).join(' ')) || /^\s*(?:[- ]?inch|-in)\b/i.test(pq.rest);
    if (inch && !unit) { var por0 = food.portions || {}; if (por0.thumb) { out.grams = q * por0.thumb; } else if (por0.pc) { out.grams = q * por0.pc * 0.12; } out.flags.push('inch-piece'); if (out.grams !== null) return out; }
    if (q === null) {
      if (toTaste || unit === 'pinch') { q = 1; if (!unit) unit = 'pinch'; out.flags.push('assumed-amount'); }
      else { q = 1; out.flags.push('assumed-one'); }
    }
    if (pq.range) out.flags.push('range-midpoint');
    var g = null, ml = null;
    var por = food.portions || {};
    if (unit && MASS[unit] !== undefined) {
      g = q * MASS[unit];
    } else if (unit && VOL[unit] !== undefined) {
      ml = q * VOL[unit];
      var vk = VOL[unit] === 240 ? 'cup' : VOL[unit] === 15 ? 'tbsp' : VOL[unit] === 5 ? 'tsp' : null;
      if (vk && por[vk]) g = q * por[vk];
      else if (food.density) g = ml * food.density;
      else if (por.cup) g = ml / 240 * por.cup;
      else { g = ml; out.flags.push('volume-as-water'); }
    } else if (unit && COUNT[unit]) {
      var key = COUNT[unit];
      if (key === 'pinch') g = q * (por.pinch || 0.4);
      else if (por[key]) g = q * por[key] * (key === 'pc' ? size : 1);
      else if (key === 'cube' && por.pc) g = q * por.pc;
      else if (por.pc) { g = q * por.pc * size; out.flags.push('portion-guess'); }
      else { out.flags.push('no-portion'); }
    } else {
      if (unit === 'pinch' || (toTaste && pq.q === null)) g = q * (por.pinch || por.tsp * 0.25 || 0.5);
      else if (por.pc) g = q * por.pc * size;
      else { out.flags.push('no-portion'); }
    }
    // Edible portion: bone-in meat and whole fish
    var edible = 1;
    // Cut-up chicken, wings, pata, bulalo and shellfish are bought with bone or shell; whole fish counted by the piece too.
    if (g !== null && food.bone && !/\b(boneless|fillets?|filleted|walang buto|deboned|meat only|shelled|peeled|flaked|shredded|pulled|laman)\b/i.test(raw) &&
        (/\b(bone[- ]?in|with bones?|may buto|whole|buo|buong)\b/i.test(raw) || food.boneDefault || (food.boneCount && COUNT[unit]))) { edible = food.bone; out.flags.push('edible-portion'); }
    if (g !== null && food.infuse) { edible *= food.infuse; out.flags.push('infusion'); }
    out.grams = g === null ? null : g * edible;
    if (food.id === 'salt' && out.grams !== null && out.grams > 18) out.flags.push('bulk-salt');
    out.ml = food.liquid ? (ml !== null ? ml : (g !== null ? g / (food.density || 1) : null)) : null;
    if (toTaste) out.flags.push('to-taste');
    return out;
  }

  var NUTRIENTS = ['kcal', 'protein', 'fat', 'carb', 'sodium', 'potassium', 'phosphorus'];

  // Nutrients for one parsed line (whole recipe amounts). Unknown → null.
  function lineNutrients(l, opts) {
    var r = {};
    NUTRIENTS.forEach(function (n) { r[n] = null; });
    if (!l || !l.food || l.grams === null) return r;
    var f = l.food, fac = l.grams / 100;
    NUTRIENTS.forEach(function (n) {
      var v = f.per100 ? f.per100[n] : null;
      r[n] = (v === null || v === undefined) ? null : v * fac;
    });
    if (opts && opts.leach && f.leach && r.potassium !== null) r.potassium *= (1 - f.leach);
    return r;
  }

  /* analyzeRecipe(text, servings, foods, opts) → per-serving totals + lines.
     totals[n] = sum of known values; unknown[n] = names of lines with no value. */
  function analyzeRecipe(text, servings, foods, opts) {
    opts = opts || {};
    servings = Math.max(1, Math.round(num(servings) || 1));
    var lines = String(text || '').split(/\r?\n|;/).map(function (s) { return s.trim(); }).filter(function (s) { return s && !/^(ingredients?|sangkap|mga sangkap)\s*:?$/i.test(s); });
    var parsed = lines.map(function (l, i) {
      var p = parseLine(l, foods);
      if (p && opts.overrides && opts.overrides[i]) {
        var o = opts.overrides[i];
        if (o.foodId) { var f = foods.filter(function (x) { return x.id === o.foodId; })[0]; if (f) { p.food = f; p.flags = p.flags.filter(function (x) { return x !== 'unmatched'; }); if (p.grams === null) p.grams = o.grams || null; } }
        if (o.grams !== undefined && o.grams !== null) { p.grams = o.grams; p.flags.push('edited'); }
        if (o.skip) p.skip = true;
      }
      return p;
    }).filter(Boolean);
    var tot = {}, unknown = {};
    NUTRIENTS.forEach(function (n) { tot[n] = 0; unknown[n] = []; });
    var fluid = 0, fluidUnknown = false, additive = false, unmatched = [];
    parsed.forEach(function (p) {
      p.nut = lineNutrients(p, opts);
      if (p.skip) return;
      if (!p.food) { unmatched.push(p.raw); NUTRIENTS.forEach(function (n) { unknown[n].push(p.raw); }); return; }
      if (p.grams === null) { NUTRIENTS.forEach(function (n) { unknown[n].push(p.raw); }); }
      NUTRIENTS.forEach(function (n) {
        if (p.nut[n] === null) { if (p.grams !== null) unknown[n].push(p.raw); }
        else tot[n] += p.nut[n];
      });
      if (p.food.liquid) { if (p.ml !== null) fluid += p.ml; else fluidUnknown = true; }
      if (p.food.additive) additive = true;
    });
    var per = {};
    NUTRIENTS.forEach(function (n) { per[n] = tot[n] / servings; });
    var sabaw = opts.sabawShare === undefined ? 1 : opts.sabawShare;
    return {
      servings: servings, lines: parsed, perServing: per, unknown: unknown, unmatched: unmatched,
      fluidPerServing: fluid / servings * sabaw, fluidUnknown: fluidUnknown, hasAdditiveFoods: additive
    };
  }

  // ───────────────────────── Label reading ─────────────────────────
  // Additives a kidney patient should know about, matched on the ingredient list.
  var ADDITIVES = [
    // Phosphate additives: INS 338–343, 450–452, 542; absorbed 70–100 %.
    { kind: 'phosphorus', re: /\b(phosphoric acid|(?:mono|di|tri|tetra)?(?:sodium|potassium|calcium|ammonium|magnesium|aluminum|aluminium)\s+(?:acid\s+)?(?:pyro|tripoly|poly|hexameta|meta|ortho)?phosphates?|(?:pyro|tripoly|poly|hexameta)phosphates?|phosphates?)\b/i, label: 'Phosphate additive' },
    { kind: 'phosphorus', re: /\b(?:ins|e)\s?-?\s?(338|339|340|341|343|450|451|452|542)\b/i, label: 'Phosphate additive (INS code)' },
    // Potassium additives
    { kind: 'potassium', re: /\bpotassium chloride\b|\b(?:ins|e)\s?-?\s?508\b|\bkcl\b/i, label: 'Potassium chloride (salt substitute)' },
    { kind: 'potassium', re: /\bpotassium (?:lactate|citrate|carbonate|bicarbonate|phosphate|hydroxide|acetate|glutamate)\b|\b(?:ins|e)\s?-?\s?(326|332|501|525|622)\b|\blye water\b|\bkansui\b/i, label: 'Potassium additive' },
    // Sodium sources beyond salt
    { kind: 'sodium', re: /\b(monosodium glutamate|msg|disodium (?:inosinate|guanylate|5[’']?-?ribonucleotides?)|sodium (?:benzoate|bicarbonate|nitrite|nitrate|erythorbate|ascorbate|carbonate|citrate|alginate|caseinate|propionate))\b|\b(?:ins|e)\s?-?\s?(621|627|631|635|211|500|250|251)\b/i, label: 'Added sodium compound' }
  ];

  function scanIngredients(text) {
    var found = [];
    if (!text) return found;
    var t = String(text).replace(/\s+/g, ' ');
    ADDITIVES.forEach(function (a) {
      var re = new RegExp(a.re.source, 'gi'), m, seen = {};
      while ((m = re.exec(t))) {
        var k = m[0].toLowerCase();
        if (seen[k]) continue; seen[k] = 1;
        if (a.kind === 'phosphorus' && /\bpotassium phosphate\b/i.test(k)) { /* counted below too */ }
        found.push({ kind: a.kind, text: m[0], label: a.label });
      }
    });
    // potassium phosphate is both
    if (/potassium\s+phosphate/i.test(t) && !found.some(function (f) { return f.kind === 'potassium' && /phosphate/i.test(f.text); }))
      found.push({ kind: 'potassium', text: 'potassium phosphate', label: 'Potassium additive' });
    return found;
  }

  // Parse a Nutrition Facts panel from OCR text.
  // Returns values per serving where possible; null when not on the label.
  // "1,380" is one thousand three hundred eighty; "2,5" (decimal comma) is 2.5
  function labelNum(x) { return /^\d{1,3}(?:,\d{3})+$/.test(x) ? +x.replace(/,/g, '') : +x.replace(',', '.'); }
  // Reference amounts behind label percentages.
  // PH: FDA Circular No. 2023-009 adopts PDRI 2015 (% REI/RNI); general foods use males 19–29 years:
  //     energy 2,530 kcal, protein 71 g; sodium 2,000 mg (WHO 2012, as PDRI 2015 has no sodium RNI); potassium AI 2,000 mg;
  //     phosphorus RNI 700 mg. Older labels show % RENI (2002 RENI, Bureau Circular 16 s. 2005): energy 2,490 kcal, protein 67 g,
  //     phosphorus 700 mg; RENI 2002 sodium and potassium are not converted.
  // US: % Daily Value. 2016 format (shows "Added Sugars"): sodium 2,300, potassium 4,700, phosphorus 1,250 mg, protein 50 g, 2,000 kcal.
  //     Older format: sodium 2,400, potassium 3,500, phosphorus 1,000 mg.
  // PDRI 2015 values checked against FDA Circular No. 2023-009 and its Annex A (FNRI summary tables, rev. 2018):
  // general foods = men 19-29 y; sodium = WHO 2012 limit (sec. VI.G, no RNI); children's foods = 6-9 y.
  // RENI 2002 values checked against Barba & Cabrera, Asia Pac J Clin Nutr 2008;17(S2):399-404, Tables 1-2 (men 19-29 y).
  var LABEL_REFS = {
    pdri: { short: 'REI/RNI', name: 'Philippine % REI/RNI (PDRI 2015, men 19–29 years)', values: { kcal: 2530, protein: 71, sodium: 2000, potassium: 2000, phosphorus: 700 } },
    reni: { short: 'RENI', name: 'Philippine % RENI (2002 RENI)', values: { kcal: 2490, protein: 67, phosphorus: 700 } },
    dv: { short: 'Daily Value', name: 'US % Daily Value (2016 format)', values: { kcal: 2000, protein: 50, sodium: 2300, potassium: 4700, phosphorus: 1250 } },
    dvOld: { short: 'Daily Value', name: 'US % Daily Value (older format)', values: { kcal: 2000, protein: 50, sodium: 2400, potassium: 3500, phosphorus: 1000 } }
  };
  function labelReference(t) {
    var r = null;
    if (/RE[I1lVYU]{0,2}\s*\/?\s*RN[I1lE']?|\bPDR[I1lY]\b|\bPOR[I1lY]?\s*20/i.test(t)) r = LABEL_REFS.pdri;
    else if (/\bR\s?E\s?N\s?[I1l]\b/.test(t)) r = LABEL_REFS.reni;
    else if (/daily\s*val|%\s*DV\b/i.test(t)) r = /added\s*sugar/i.test(t) ? LABEL_REFS.dv : LABEL_REFS.dvOld;
    if (!r) return null;
    var out = { key: r === LABEL_REFS.pdri ? 'pdri' : r === LABEL_REFS.reni ? 'reni' : r === LABEL_REFS.dv ? 'dv' : 'dvOld', short: r.short, name: r.name, values: r.values };
    if ((out.key === 'pdri' || out.key === 'reni') && /\b6\s*[-–]\s*9\s*y/i.test(t)) {
      out.child = true;
      // Annex A, boys 6-9 y (the higher of the two); WHO scales the children's sodium limit by energy needs, so sodium is not converted
      if (out.key === 'pdri') { out.name = 'Philippine % REI/RNI (PDRI 2015, children 6–9 years)'; out.values = { kcal: 1600, protein: 30, potassium: 1600, phosphorus: 500 }; }
      else out.values = {};
    }
    return out;
  }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }

  function parseLabel(text) {
    var raw = String(text || '');
    var t = raw.replace(/[|]/g, ' ').replace(/(\d)\s*[oO](?=\s*m?g\b)/g, '$10').replace(/\r/g, '')
      // common OCR slips on labels: "55 q" for g, "mq" for mg, "kcai/kcaI/kcat" for kcal
      .replace(/(\d)\s?q\b/g, '$1 g').replace(/(\d)\s?mq\b/gi, '$1 mg').replace(/\bkca[iIlt1]\b/g, 'kcal')
      // more slips seen on curved cans: "84 koa/kod/kad/keel" for kcal, "Protsin", "Sodum", "Dally Value"
      .replace(/(\d)\s*(?:koa[l1]?|kod|kad|keel|kcai)\b/gi, '$1 kcal').replace(/\bprot[a-z1]{2,4}\b/gi, function (w) { return /^prot(?:ein|sin|eln|ien|ain|e1n)$/i.test(w) ? 'Protein' : w; })
      .replace(/\bsod[iu1l]{0,2}u?m\b/gi, function (w) { return /^sod(?:ium|um|lum|1um|ivm)$/i.test(w) ? 'Sodium' : w; }).replace(/\bda[il1]{1,2}y\s*va/gi, 'Daily Va');
    // a gram nutrient read as "09" / "139" with no unit: the trailing 9 is a misread "g"
    t = t.split('\n').map(function (l) {
      return /\b(fat|carbo\w*|protein|sugars?|fib(?:er|re))\b/i.test(l) && !/calor|energy|kcal/i.test(l) ? l.replace(/\b(\d{1,2})9\b(?!\s*(?:m?g|%))/g, '$1 g') : l;
    }).join('\n');
    // keep ingredient-list numbers (E/INS codes such as "nitrite (250)") out of the nutrient values:
    // blank the list's lines unless a line also carries a unit, as in a panel read side by side with it
    t = t.replace(/((?:(?:ingredients?|mga\s+sangkap|sangkap)\s*[:;.]|(?:^|\n)[ \t]*(?:ingredients?|mga\s+sangkap|sangkap)[ \t]*(?=\n))\s*)([\s\S]{3,1500}?)(?=\n\s*\n(?![ \t]*(?!(?:contains|allergens?|nutrition|manufactured|distributed|store|net|best)\b)[A-Z][A-Za-z ]{2,24}:)|contains\b(?!\s*(?:\d|less|not more|one or more))|allergen|nutrition\s*(?:facts|information)|manufactured|distributed|best\s*before|$)/gi, function (m, head, body) {
      return head + body.split('\n').map(function (l) { return /\d\s*(?:m?g|kcal|kj|%)\b/i.test(l) ? l : ''; }).join('\n');
    });
    var res = { serving: null, servingG: null, servingsPerPack: null, per100: false, basis: 'serving', basisSeen: null, ambiguous: false,
      kcal: null, protein: null, fat: null, carb: null, sugar: null, sodium: null, potassium: null, phosphorus: null, notes: [] };
    var lower = t.toLowerCase();
    var m;
    if ((m = t.match(/serving\s*size[^\n\d]{0,20}([^\n]{0,40})/i))) {
      res.serving = m[1].trim();
      var g = m[1].match(/(\d+(?:[.,]\d+)?)\s*(g|ml)\b/i);
      if (g) res.servingG = +g[1].replace(',', '.');
    }
    if ((m = t.match(/servings?\s*per\s*(?:container|pack|package|bottle|can)?\D{0,12}(?:about\s*)?(\d+(?:[.,]\d+)?)/i))) res.servingsPerPack = +m[1].replace(',', '.');
    // The basis the label itself states. A serving size alone never overrides an explicit "per 100 mL"; both printed = two columns, so ask.
    var has100 = /(?:\b(?:per|each|every|kada|bawat|sa)|\/)\s*100\s*(?:g|gm|gms|grams?|ml|milliliters?|millilitres?)\b/i.test(lower) || /(?:^|\n)[^\n\da-z]*100\s*(?:g|ml)\b(?!\s*\w*\s*(?:pack|net))[^\n]*\b(?:serv|%|re[n]?i|rni|dv)/i.test(lower);
    var hasServ = /\b(?:per|each|kada|bawat)\s*(?:\d+(?:[.,]\d+)?\s*(?:g|ml)\s*)?serv(?:ing|e)?\b(?!\w)/i.test(lower.replace(/per\s*100\s*(?:g|ml)\s*serv\w*/g, 'per 100 g')) || /amount\s*per\s*serv/i.test(lower);
    if (has100 && hasServ) {
      res.ambiguous = true; res.basis = null;
      res.notes.push('This label shows more than one column (per serving and per 100 g or mL). Choose which one the values below came from');
    } else if (has100) { res.per100 = true; res.basis = res.basisSeen = '100g'; }
    else if (hasServ) res.basisSeen = 'serving';

    function lineOf(nameRe) {
      var lines = t.split('\n');
      for (var i = 0; i < lines.length; i++) if (nameRe.test(lines[i])) return lines[i];
      return null;
    }
    // first number after the nutrient name on its line; unit checked
    // try every line naming the nutrient (an ingredient list such as "Sodium Nitrite" can come first)
    function grab(nameRe, strict) {
      var lines = t.split('\n');
      for (var i = 0; i < lines.length; i++) if (nameRe.test(lines[i])) { var r = grab1(lines[i], nameRe, strict); if (r) return r; }
      return null;
    }
    function grab1(L, nameRe, strict) {
      var after = L.replace(nameRe, '\u0000').split('\u0000')[1] || '';
      var re = /(<\s*)?(\d{1,3}(?:,\d{3})+(?![\d.])|\d+(?:[.,]\d+)?)\s*(kcal|kj|cal|mg|mcg|µg|g|%)?/gi, mm;
      while ((mm = re.exec(after))) {
        var unit = (mm[3] || '').toLowerCase();
        var v = labelNum(mm[2]);
        if (unit === '%') continue;
        if (strict && /^(kcal|kj|cal)$/.test(unit)) return null; // an energy figure on this line, not this nutrient
        // a bare number with no unit must sit right after the name (photo reads leave stray digits further along)
        if (!unit && strict && /\S/.test(after.slice(0, mm.index).replace(/[:\s]/g, ''))) return null;
        if (mm[1]) v = 0; // "<1 g" / "<5 mg" treated as trace
        return { v: v, unit: unit, line: L };
      }
      return null;
    }
    // Energy: prefer kcal; convert kJ.
    // skip "Calories from Fat" lines, however the "from" was read
    var tE = t.split('\n').filter(function (l) { return !(/\bfat\b/i.test(l) && /calor|kcal|energy/i.test(l)); }).join('\n');
    var en = null, kc = tE.match(/(\d{1,3}(?:,\d{3})+|\d+(?:[.,]\d+)?)\s*kcal/i), kj = tE.match(/(\d{1,3}(?:,\d{3})+|\d+(?:[.,]\d+)?)\s*kj/i);
    var tSave = t; t = tE; var cal = grab(/\b(calories|energy|enerhiya)\b/i); t = tSave;
    if (kc) en = labelNum(kc[1]);
    else if (cal && cal.unit !== 'kj') en = cal.v;
    else if (kj) { en = Math.round(labelNum(kj[1]) / 4.184); res.notes.push('Energy converted from kJ'); }
    res.kcal = en;
    var pr = grab(/\bprote[iy]na?\b|\bprotina\b/i, 1); if (pr && (pr.unit === 'g' || !pr.unit)) res.protein = pr.v;
    var fa = grab(/\btotal\s*fat\b/i, 1) || grab(/^(?!.*(?:satur|sermt|trans|calor|poly|mono|from)).*\bfat\b/i, 1); if (fa && (fa.unit === 'g' || !fa.unit)) res.fat = fa.v;
    var ca = grab(/\btotal\s*carbo\w*|\bcarbo\w*|\bcarbs?\b/i, 1); if (ca && (ca.unit === 'g' || !ca.unit)) res.carb = ca.v;
    var su = grab(/\b(?:total\s*)?sugars?\b/i); if (su && (su.unit === 'g' || !su.unit)) res.sugar = su.v;
    var na = grab(/\bsodium\b|\bsodyo\b|\bsodyum\b|\bNa\b(?!\s*[A-Za-z])/i, 1);
    if (na) res.sodium = na.unit === 'g' ? na.v * 1000 : na.v;
    else {
      var salt = grab(/\bsalt\b/i);
      if (salt && salt.unit === 'g') { res.sodium = Math.round(salt.v * 393); res.notes.push('Sodium calculated from salt (g × 393)'); }
    }
    var k = grab(/\bpotassium\b|\bpotasyo\b|\bpotasyum\b|(?<!vitamin\s?)\bK\b(?!\s*[A-Za-z])/i, 1); if (k) res.potassium = k.unit === 'g' ? k.v * 1000 : k.v;
    var p = grab(/\bphosph(?:orus|orous|ate)\b|\bphos\b\.?|\bposporo\b|\bpospor[uo]s\b/i, 1); if (p) res.phosphorus = p.unit === 'g' ? p.v * 1000 : p.v;
    // Percent-only values: convert with the label's own reference (PH % REI/RNI or % RENI, or US % Daily Value).
    res.reference = labelReference(t);
    res.fromPct = {};
    function grabPct(nameRe) {
      var L = lineOf(nameRe);
      if (!L) return null;
      var after = L.replace(nameRe, '\u0000').split('\u0000')[1] || '';
      var mm = after.match(/^[^%]*?(<\s*)?(\d+(?:[.,]\d+)?)\s*%/);
      // the percent must belong to this nutrient: no other nutrient name between the name and the number
      if (!mm || /[a-z]{4,}/i.test(after.slice(0, after.indexOf(mm[0]) + mm[0].length).replace(/\b(mg|mcg|g|less|than|about)\b/gi, ''))) return null;
      return mm[1] ? 0 : labelNum(mm[2]);
    }
    if (res.reference) {
      [['sodium', /\bsodium\b/i], ['potassium', /\bpotassium\b/i], ['phosphorus', /\bphosph(?:orus|orous)\b/i], ['protein', /\bprotein\b/i], ['kcal', /\b(calories|energy|enerhiya)\b/i]].forEach(function (x) {
        if (res[x[0]] !== null) return;
        var pc = grabPct(x[1]), ref = res.reference.values[x[0]];
        if (pc === null) return;
        if (!ref) { res.notes.push(cap(x[0] === 'kcal' ? 'energy' : x[0]) + ' is given only as ' + pc + '% ' + res.reference.short + ', which has no amount we can convert reliably; check the pack'); return; }
        var v = Math.round(pc / 100 * ref * (x[0] === 'protein' ? 10 : 1)) / (x[0] === 'protein' ? 10 : 1);
        res[x[0]] = v;
        res.fromPct[x[0]] = { pct: pc, ref: ref };
        var unit = x[0] === 'protein' ? 'g' : x[0] === 'kcal' ? 'kcal' : 'mg';
        res.notes.push(cap(x[0] === 'kcal' ? 'energy' : x[0]) + ' estimated from ' + pc + '% ' + res.reference.short + ' (' + pc + '% of ' + ref.toLocaleString('en-US') + ' ' + unit + ' = about ' + v.toLocaleString('en-US') + ' ' + unit + '); label percentages are rounded, so this is approximate');
      });
      if (Object.keys(res.fromPct).length) res.notes.unshift('Label percentages read as ' + res.reference.name);
      if (res.reference.child && res.reference.key === 'reni') res.notes.push('This label uses the children\'s reference (6–9 years); percentages were not converted');
    }
    // ingredient list
    var ing = raw.match(/(?:(?:ingredients?|mga\s+sangkap|sangkap)\s*[:;.]|(?:^|\n)[ \t]*(?:ingredients?|mga\s+sangkap|sangkap)[ \t]*(?=\n))\s*([\s\S]{3,1500}?)(?:\n\s*\n(?![ \t]*(?!(?:contains|allergens?|nutrition|manufactured|distributed|store|net|best)\b)[A-Z][A-Za-z ]{2,24}:)|contains\b(?!\s*(?:\d|less|not more|one or more))|allergen|nutrition\s*(?:facts|information)|manufactured|distributed|best\s*before|$)/i);
    res.ingredients = ing ? ing[1].replace(/\s+/g, ' ').replace(/\bsait\b/gi, 'salt').trim() : null;
    return res;
  }

  // ── Food-quality check (Dec 19 2026) ──
  // A no-number checklist built from components shared by AHEI-2010, the alternate Mediterranean score,
  // DASH and the healthful plant-based diet index. Every "aim for" item is framed WITHIN the patient's
  // own prescription, so it can never earn credit for going past a potassium, phosphorus, protein or
  // fluid target. On dialysis, or with the hyperkalemia flag, only the limit items are shown.
  // o: { stage, hyperkalemia, potassiumRestrict (from potassiumPolicy), hyperphosphatemia, potassium:'≤ 2,000', protein:'45–50', sodium:'< 2,000' }
  function foodQuality(o) {
    o = o || {};
    var sk = stageKey(o.stage) || 'g3a', st = STAGES[sk];
    var dial = !!st.dialysis, hk = !!o.hyperkalemia, hp = !!o.hyperphosphatemia;
    var mode = (dial || hk) ? 'limits' : 'full';
    var kRestrict = hk || (o.potassiumRestrict !== undefined ? !!o.potassiumRestrict : (dial || sk === 'g3b' || sk === 'g4' || sk === 'g5'));
    var pTxt = o.protein ? ' (' + o.protein + ' g a day)' : '';
    var kTxt = o.potassium ? ' (' + o.potassium + ' mg a day)' : '';
    var naTxt = o.sodium ? ' (' + o.sodium + ' mg a day)' : '';
    var more = [], limit = [];
    if (mode === 'full') {
      more.push({ key: 'veg', title: 'Vegetables at most meals',
        text: st.ckd ? 'Pick them from your allowed list' + (kRestrict ? ', soak and boil the higher-potassium ones, and stay inside your potassium limit' + kTxt : '') + '.' : 'A variety of colors through the day.' });
      more.push({ key: 'fruit', title: 'Whole fruit, not juice',
        text: st.ckd ? '1 to 2 servings a day from your allowed list' + (kRestrict ? ', choosing the lower-potassium fruits' : '') + '.' : '2 or more servings a day.' });
      more.push({ key: 'grains', title: 'Some whole grains',
        text: 'Brown or red rice, oats or whole-wheat bread for part of your rice and bread' + (st.ckd && (hp || kRestrict) ? '; they carry more phosphorus and potassium, so count them in your limits' : '') + '.' });
      more.push({ key: 'legumes', title: 'Beans, tofu and unsalted nuts as part of your protein',
        text: st.ckd ? 'Counted inside your protein target' + pTxt + (kRestrict ? ' and your potassium limit' : '') + ', not added on top. Plant phosphorus is less well absorbed than phosphorus from meat or additives.' : 'Monggo, tofu and unsalted nuts a few times a week.' });
      more.push({ key: 'fish', title: 'Fish about twice a week',
        text: 'Fresh fish, counted in your protein' + pTxt + '. Dried, salted fish (tuyo, daing) counts as salty food.' });
      more.push({ key: 'oils', title: 'Vegetable oils for cooking',
        text: 'Canola, olive or soybean oil in place of lard, butter or oil reused for deep frying.' });
    }
    limit.push({ key: 'salt', title: 'Salt and salty condiments',
      text: 'Patis, toyo, bagoong, seasoning cubes and powders' + (naTxt ? '; sodium limit' + naTxt : '') + '.' });
    limit.push({ key: 'processed', title: 'Processed meat',
      text: 'Hotdog, longganisa, tocino, ham, luncheon meat and corned beef: high in salt and phosphate additives.' });
    limit.push({ key: 'additives', title: 'Phosphate additives',
      text: 'Ingredient names with "phos" (sodium phosphate, phosphoric acid). Nearly all of this phosphorus is absorbed.' });
    limit.push({ key: 'drinks', title: 'Sugary drinks',
      text: 'Soft drinks (dark colas also carry phosphoric acid), sweetened juice drinks, milk tea and 3-in-1 coffee.' });
    limit.push({ key: 'upf', title: 'Ultra-processed and instant food',
      text: 'Instant noodles, chips, packaged snacks and ready meals.' });
    if (st.ckd) limit.push({ key: 'starfruit', title: 'Star fruit (balimbing) and kamias',
      text: 'Avoid completely: they can harm the kidneys and the brain when kidney function is low.' });
    var why = mode === 'limits'
      ? (dial ? 'On dialysis' : 'With high potassium') + ', the "eat more" parts of these diet scores can push potassium, phosphorus or fluid past your targets' + (dial ? ', and in a large hemodialysis study these scores did not predict survival' : '') + '. Only the foods to limit are shown. Your dietitian adds healthy foods that fit your limits.'
      : null;
    return {
      mode: mode, more: more, limit: limit, why: why,
      note: 'Built from parts of validated diet-quality scores (AHEI-2010, Mediterranean, DASH and the healthful plant-based diet index). This check itself is not validated and has no score. Your targets above always come first: nothing here counts if it takes you past a potassium, phosphorus, protein or fluid target.'
    };
  }

  root.RCMNutri = {
    STAGES: STAGES, PROTEIN: PROTEIN, MEAL_SHARE: MEAL_SHARE, NUTRIENTS: NUTRIENTS,
    num: num, stageKey: stageKey, sexKey: sexKey, heightCm: heightCm, weightKg: weightKg, phosMgdl: phosMgdl, weightBasis: weightBasis, targets: targets, potassiumPolicy: potassiumPolicy, mealBudget: mealBudget, rate: rate,
    PROFILE_KEY: KEY, saveProfile: saveProfile, loadProfile: loadProfile, clearProfile: clearProfile, profileSig: profileSig,
    words: words, parseQty: parseQty, matchFood: matchFood, parseLine: parseLine,
    lineNutrients: lineNutrients, analyzeRecipe: analyzeRecipe,
    scanIngredients: scanIngredients, parseLabel: parseLabel, LABEL_REFS: LABEL_REFS, foodQuality: foodQuality
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = root.RCMNutri;
})(typeof window !== 'undefined' ? window : globalThis);
