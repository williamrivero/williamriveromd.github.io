/* Shared UI for the CKD nutrition tools: the patient-targets card and result tiles.
   Needs assets/ckd-nutrition-core.js first. Edit this file (no build step). */
(function () {
  'use strict';
  var N = window.RCMNutri;
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var fmt = function (v, d) { return v === null || v === undefined ? '—' : Number(v).toLocaleString('en-US', { maximumFractionDigits: d || 0 }); };

  var STAGE_OPTS = [['g1', 'CKD G1–G2 (eGFR ≥60)'], ['g3a', 'CKD G3a (eGFR 45–59)'], ['g3b', 'CKD G3b (eGFR 30–44)'], ['g4', 'CKD G4 (eGFR 15–29)'],
    ['g5', 'CKD G5, not on dialysis (eGFR <15)'], ['hd', 'Hemodialysis'], ['pd', 'Peritoneal dialysis'], ['tx', 'Kidney transplant'], ['none', 'No CKD']];

  /* profileCard(host, onChange): renders the "Whose targets?" card. */
  function profileCard(host, onChange, opts) {
    opts = opts || {};   // opts.compact (Label Scanner / Cibus, Dec 12 2026): once set, one summary line; the meal budget folds
    var saved = N.loadProfile();
    var p = saved ? saved.p : { stage: 'g3a', sex: 'F' };
    var editing = !saved;
    function stageSel() { return STAGE_OPTS.map(function (o) { return '<option value="' + o[0] + '"' + (p.stage === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join(''); }
    function protOpts() {
      return Object.keys(N.PROTEIN).map(function (k) { return '<option value="' + k + '"' + ((p.proteinStrategy || 'kdigo') === k ? ' selected' : '') + '>' + esc(N.PROTEIN[k].label) + '</option>'; }).join('');
    }
    function render() {
      var t = N.targets(p), b = N.mealBudget(t);
      var late = ['g3a', 'g3b', 'g4', 'g5'].indexOf(p.stage) >= 0;
      var html = '<h3>Whose targets?</h3>';
      if (!editing && opts.compact) {
        html = '<div class="cn-prof-line"><span class="cn-prof-for">Judging for</span><b>' + esc(t.stageLabel) + '</b>' +
          (p.weight ? '<span>' + fmt(p.weight, 1) + ' kg</span>' : '') + (p.serumK ? '<span>K ' + esc(p.serumK) + '</span>' : '') +
          (p.serumP ? '<span>P ' + esc(p.serumP) + ' mg/dL</span>' : '') + (p.diabetes ? '<span>Diabetes</span>' : '') +
          '<button type="button" class="cn-linkbtn cn-noprint" id="cnp-edit">Change</button></div>' +
          '<div class="cx-coll cn-prof-more"><button type="button" class="cx-coll-t" aria-expanded="false" aria-controls="cnp-budget">Targets for one meal</button><div class="cx-coll-b" id="cnp-budget" hidden>' +
          '<div class="cn-budget" aria-label="Targets for one meal">' +
          '<div>Sodium<b>≤ ' + fmt(b.sodium) + ' mg</b></div>' +
          '<div>Potassium<b>' + (b.potassium ? '≤ ' + fmt(b.potassium) + ' mg' : 'Not restricted') + '</b></div>' +
          '<div>Phosphorus<b>' + (b.phosphorus ? '≤ ' + fmt(b.phosphorus) + ' mg' : 'Not restricted') + '</b></div>' +
          '<div>Protein<b>' + (b.proteinHi ? (Math.round(b.proteinLo) === Math.round(b.proteinHi) ? '≈ ' : fmt(b.proteinLo) + '–') + fmt(b.proteinHi) + ' g' : 'Enter weight') + '</b></div>' +
          (b.fluid ? '<div>Fluid<b>≤ ' + fmt(b.fluid) + ' mL</b></div>' : '') + '</div>' +
          '<p class="cn-src">One meal = 30% of the day (three meals and a snack). Sodium: ' + esc(t.sodium.src) + '. Potassium: ' + esc(t.potassium.src) + '. Phosphorus: ' + esc(t.phosphorus.src) + '. Protein: ' + esc(t.protein.src) + (t.weightBasis.kg ? ' (' + esc(t.weightBasis.note) + ')' : '') + '.</p>' +
          '<div class="cn-row cn-noprint">' + (saved ? '<button type="button" class="cn-btn cn-ghost" id="cnp-clear">Forget on this device</button>' : '') +
          '<a class="cn-hint" href="/guides/calc-ckd-nutrition-rx">Full prescription: Nutrition Prescription Calculator</a></div></div></div>';
        host.classList.add('cn-prof-compact');
        host.innerHTML = html;
        host.querySelector('#cnp-edit').addEventListener('click', function () { editing = true; render(); });
        if (host.querySelector('#cnp-clear')) host.querySelector('#cnp-clear').addEventListener('click', function () { N.clearProfile(); saved = null; editing = true; render(); });
        return;
      }
      host.classList.remove('cn-prof-compact');
      if (!editing) {
        html += '<div class="cn-prof-sum"><span><b>' + esc(t.stageLabel) + '</b></span>' +
          (p.weight ? '<span>Weight <b>' + fmt(p.weight, 1) + ' kg</b></span>' : '') +
          (p.serumK ? '<span>Serum K <b>' + esc(p.serumK) + '</b></span>' : '') +
          (p.serumP ? '<span>Serum P <b>' + esc(p.serumP) + ' mg/dL</b></span>' : '') +
          (p.diabetes ? '<span><b>Diabetes</b></span>' : '') + '</div>';
      } else {
        html += '<p class="cn-sub">Enter the patient\'s stage and, if you have them, weight and the latest serum potassium and phosphorus. The tool then judges food against that patient\'s own targets for one meal.</p>' +
          '<div class="cn-grid">' +
          '<div class="cn-field"><label for="cnp-stage">CKD stage or dialysis</label><select id="cnp-stage">' + stageSel() + '</select></div>' +
          '<div class="cn-field"><label for="cnp-wt">Weight, kg (dry weight on dialysis)</label><input id="cnp-wt" type="number" inputmode="decimal" min="25" max="250" step="0.1" placeholder="e.g. 58" value="' + esc(p.weight || '') + '"></div>' +
          '<div class="cn-field"><label for="cnp-ht">Height, cm</label><input id="cnp-ht" type="number" inputmode="decimal" min="120" max="220" placeholder="e.g. 158" value="' + esc(p.height || '') + '"></div>' +
          '<div class="cn-field"><label for="cnp-sex">Sex</label><select id="cnp-sex"><option value="F"' + (p.sex === 'F' ? ' selected' : '') + '>Female</option><option value="M"' + (p.sex === 'M' ? ' selected' : '') + '>Male</option></select></div>' +
          '<div class="cn-field"><label for="cnp-k">Serum potassium, mmol/L</label><input id="cnp-k" type="number" inputmode="decimal" step="0.1" min="2" max="9" placeholder="optional" value="' + esc(p.serumK || '') + '"></div>' +
          '<div class="cn-field"><label for="cnp-p">Serum phosphorus</label><div style="display:flex;gap:6px"><input id="cnp-p" type="number" inputmode="decimal" step="0.01" min="0.2" max="15" placeholder="optional" style="flex:1;min-width:0" value="' + esc(p.serumP || '') + '"><select id="cnp-p-unit" aria-label="Phosphorus unit" style="width:auto;flex:none"><option value="mgdl">mg/dL</option><option value="mmol">mmol/L</option></select></div></div>' +
          (p.stage === 'hd' ? '<div class="cn-field"><label for="cnp-uo">Urine output, mL/day</label><input id="cnp-uo" type="number" inputmode="numeric" min="0" max="3000" placeholder="0 if anuric" value="' + esc(p.urineOutput || '') + '"></div>' : '') +
          (late ? '<div class="cn-field" style="grid-column:1/-1"><label for="cnp-prot">Protein strategy (chosen by the clinician)</label><select id="cnp-prot">' + protOpts() + '</select><span class="cn-hint">Default 0.8 g/kg/day (KDIGO 2024). Low- and very low-protein diets (KDOQI 2020) need dietitian supervision.</span></div>' : '') +
          '</div>' +
          '<div class="cn-row"><label class="cn-check"><input type="checkbox" id="cnp-dm"' + (p.diabetes ? ' checked' : '') + '> Diabetes</label>' +
          '<label class="cn-check"><input type="checkbox" id="cnp-save"' + (saved || !('save' in p) ? ' checked' : '') + '> Remember on this device (stays in this browser only)</label></div>';
      }
      html += '<div class="cn-budget" aria-label="Targets for one meal">' +
        '<div>Sodium per meal<b>≤ ' + fmt(b.sodium) + ' mg</b></div>' +
        '<div>Potassium per meal<b>' + (b.potassium ? '≤ ' + fmt(b.potassium) + ' mg' : 'Not restricted') + '</b></div>' +
        '<div>Phosphorus per meal<b>' + (b.phosphorus ? '≤ ' + fmt(b.phosphorus) + ' mg' : 'Not restricted') + '</b></div>' +
        '<div>Protein per meal<b>' + (b.proteinHi ? (Math.round(b.proteinLo) === Math.round(b.proteinHi) ? '≈ ' : fmt(b.proteinLo) + '–') + fmt(b.proteinHi) + ' g' : 'Enter weight') + '</b></div>' +
        (b.fluid ? '<div>Fluid per meal<b>≤ ' + fmt(b.fluid) + ' mL</b></div>' : '') +
        '</div>' +
        '<p class="cn-src">One meal = 30% of the day (three meals and a snack). Sodium: ' + esc(t.sodium.src) + '. Potassium: ' + esc(t.potassium.src) + '. Phosphorus: ' + esc(t.phosphorus.src) + '. Protein: ' + esc(t.protein.src) + (t.weightBasis.kg ? ' (' + esc(t.weightBasis.note) + ')' : '') + '.</p>' +
        '<div class="cn-row cn-noprint">' + (editing
          ? '<button type="button" class="cn-btn" id="cnp-apply">Use these targets</button>'
          : '<button type="button" class="cn-btn cn-ghost" id="cnp-edit">Change patient details</button>' + (saved ? '<button type="button" class="cn-btn cn-ghost" id="cnp-clear">Forget on this device</button>' : '')) +
        '<a class="cn-hint" href="/guides/calc-ckd-nutrition-rx">Full prescription: Nutrition Prescription Calculator</a></div>';
      host.innerHTML = html;
      var $ = function (id) { return host.querySelector('#' + id); };
      if (editing) {
        $('cnp-stage').addEventListener('change', function () { read(); render(); });
        $('cnp-apply').addEventListener('click', function () {
          read();
          var keep = $('cnp-save') ? $('cnp-save').checked : true;
          if (keep) { N.saveProfile(p); saved = N.loadProfile(); } else { N.clearProfile(); saved = null; }
          editing = false; render(); onChange(p);
        });
      } else {
        $('cnp-edit').addEventListener('click', function () { editing = true; render(); });
        if ($('cnp-clear')) $('cnp-clear').addEventListener('click', function () { N.clearProfile(); saved = null; editing = true; render(); });
      }
    }
    function read() {
      var g = function (id) { var el = host.querySelector('#' + id); return el ? el.value : undefined; };
      p = { stage: g('cnp-stage') || p.stage, weight: N.num(g('cnp-wt')), height: N.num(g('cnp-ht')), sex: g('cnp-sex') || p.sex,
        serumK: N.num(g('cnp-k')), serumP: N.phosMgdl(g('cnp-p'), g('cnp-p-unit')), urineOutput: N.num(g('cnp-uo')),
        proteinStrategy: g('cnp-prot') || p.proteinStrategy, diabetes: !!(host.querySelector('#cnp-dm') || {}).checked, hyperkalemia: p.hyperkalemia };
    }
    render();
    return { get: function () { return p; }, isSet: function () { return !editing; } };
  }

  var MIN_WORD = { ok: 'Meets goal', caution: 'Below goal', low: 'Well below goal' };
  var LEVEL_WORD = { ok: 'Within target', caution: 'Above target', high: 'Well above', low: 'Low', unknown: 'Unknown', info: 'For information' };

  /* tile({name, value, unit, budget, isMin, unknownNote, budgetLabel, extra}) */
  function tile(o) {
    var r = N.rate(o.value, o.budget, o.isMin);
    var lvl = r.level;
    if (o.value !== null && o.unknownNote && lvl === 'ok') lvl = 'caution';
    var pct = r.pct === null ? 0 : Math.min(100, r.pct);
    var v = o.value === null ? 'Not known' : fmt(o.value, o.unit === 'g' ? 1 : 0) + ' <small>' + o.unit + '</small>';
    return '<div class="cn-tile ' + lvl + '"><div class="n"><span>' + esc(o.name) + '</span><span class="cn-tag ' + lvl + '">' + (o.value !== null && o.unknownNote && r.level === 'ok' ? 'At least' : (o.isMin ? MIN_WORD[r.level] || LEVEL_WORD[r.level] : LEVEL_WORD[r.level])) + '</span></div>' +
      '<div class="v">' + (o.value !== null && o.unknownNote ? '≥ ' : '') + v + '</div>' +
      (o.budget ? '<div class="cn-bar" aria-hidden="true"><i style="width:' + pct.toFixed(0) + '%"></i></div><div class="b">' + (r.pct !== null ? Math.round(r.pct) + '% of ' : '') + (o.budgetLabel || 'target for one meal') + ' (' + fmt(o.budget, o.unit === 'g' ? 1 : 0) + ' ' + o.unit + ')</div>'
        : '<div class="b">' + esc(o.noBudget || 'No restriction set for this patient') + '</div>') +
      (o.unknownNote ? '<div class="b" style="margin-top:4px">' + esc(o.unknownNote) + '</div>' : '') +
      (o.extra ? '<div class="b" style="margin-top:4px">' + o.extra + '</div>' : '') + '</div>';
  }

  window.RCMNutriUI = { profileCard: profileCard, tile: tile, esc: esc, fmt: fmt };
})();
