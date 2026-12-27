/* Shared UI for the CKD nutrition tools: the patient-targets card and result tiles.
   Needs assets/ckd-nutrition-core.js first. Edit this file (no build step). */
(function () {
  'use strict';
  var N = window.RCMNutri;
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var fmt = function (v, d) { return v === null || v === undefined ? '—' : Number(v).toLocaleString('en-US', { maximumFractionDigits: d || 0 }); };

  var STAGE_OPTS = [['g1', 'CKD G1–G2 (eGFR ≥60)'], ['g3a', 'CKD G3a (eGFR 45–59)'], ['g3b', 'CKD G3b (eGFR 30–44)'], ['g4', 'CKD G4 (eGFR 15–29)'],
    ['g5', 'CKD G5, not on dialysis (eGFR <15)'], ['hd', 'Hemodialysis'], ['pd', 'Peritoneal dialysis'], ['tx', 'Kidney transplant'], ['none', 'No CKD']];

  var CONFIRM_HOURS = 12;   // a tab or installed app left open asks again after this long

  /* profileCard(host, onChange, opts): the "Whose targets?" card.
     Patient safety (Dec 27 2026): get() returns a profile only after the person confirms it on this page, and null
     otherwise. Callers must show no personalized verdict when it is null. Confirmation ends when another tab changes
     or removes the saved profile, on Forget or Change, on reload, and after CONFIRM_HOURS. */
  function profileCard(host, onChange, opts) {
    opts = opts || {};   // opts.compact (Label Scanner / Cibus, Dec 12 2026): once set, one summary line; the meal budget folds
    var BLANK = { sex: 'F' };
    var saved = N.loadProfile();
    var state = usable(saved) ? 'ask' : 'edit';   // ask = saved profile waiting for a yes; edit = form; on = confirmed
    var p = saved ? saved.p : BLANK;      // what the card shows; judged against only when state is 'on'
    var base = sigOf(saved);              // the stored profile this view was built from
    var since = 0, fresh = !saved, remember = true, why = '';

    function usable(s) { return !!(s && N.stageKey(s.p.stage)); }
    function sigOf(s) { return s ? N.profileSig(s.p) : null; }
    function stageSel() {
      return (p.stage ? '' : '<option value="" selected>Choose…</option>') +
        STAGE_OPTS.map(function (o) { return '<option value="' + o[0] + '"' + (p.stage === o[0] ? ' selected' : '') + '>' + o[1] + '</option>'; }).join('');
    }
    function protOpts() {
      return Object.keys(N.PROTEIN).map(function (k) { return '<option value="' + k + '"' + ((p.proteinStrategy || 'kdigo') === k ? ' selected' : '') + '>' + esc(N.PROTEIN[k].label) + '</option>'; }).join('');
    }
    // Go back to an unconfirmed view of whatever is stored now.
    function reset(msg) {
      saved = N.loadProfile(); base = sigOf(saved); since = 0; why = msg || '';
      state = usable(saved) ? 'ask' : 'edit'; p = saved ? saved.p : BLANK; fresh = !saved;
    }
    // True when the confirmed (or shown) profile no longer matches the device, or the confirmation is too old.
    function stale() {
      if (state === 'edit' && base === null) return false;   // typing a new patient: nothing here came from storage
      var now = N.loadProfile();
      if (sigOf(now) !== base) { reset(now ? 'The saved profile was changed in another tab or tool.' : 'The saved profile was removed.'); return true; }
      if (state === 'on' && Date.now() - since > CONFIRM_HOURS * 3600000) { reset('It has been more than ' + CONFIRM_HOURS + ' hours since this profile was confirmed.'); return true; }
      return false;
    }
    function refresh() { if (stale()) { render(); onChange(null); } }

    function facts() {
      return [p.weight ? fmt(p.weight, 1) + ' kg' : '', p.serumK ? 'K ' + p.serumK : 'K not entered', p.serumP ? 'P ' + p.serumP + ' mg/dL' : '',
        p.diabetes ? 'Diabetes' : '', p.hyperkalemia ? 'History of high potassium' : ''].filter(Boolean);
    }
    function budget(t, b) {
      return '<div class="cn-budget" aria-label="Targets for one meal">' +
        '<div>Sodium per meal<b>≤ ' + fmt(b.sodium) + ' mg</b></div>' +
        '<div>Potassium per meal<b>' + (b.potassium ? '≤ ' + fmt(b.potassium) + ' mg' : (t.potassium.assumed ? 'No serum K entered' : 'Not restricted')) + '</b></div>' +
        '<div>Phosphorus per meal<b>' + (b.phosphorus ? '≤ ' + fmt(b.phosphorus) + ' mg' : 'Not restricted') + '</b></div>' +
        '<div>Protein per meal<b>' + (b.proteinHi ? (Math.round(b.proteinLo) === Math.round(b.proteinHi) ? '≈ ' : fmt(b.proteinLo) + '–') + fmt(b.proteinHi) + ' g' : 'Enter weight') + '</b></div>' +
        (b.fluid ? '<div>Fluid per meal<b>≤ ' + fmt(b.fluid) + ' mL</b></div>' : '') + '</div>' +
        '<p class="cn-src">One meal = 30% of the day (three meals and a snack). Sodium: ' + esc(t.sodium.src) + '. Potassium: ' + esc(t.potassium.src) + '. Phosphorus: ' + esc(t.phosphorus.src) + '. Protein: ' + esc(t.protein.src) + (t.weightBasis.kg ? ' (' + esc(t.weightBasis.note) + ')' : '') + '.</p>';
    }
    var LINK = '<a class="cn-hint" href="/guides/calc-ckd-nutrition-rx">Full prescription: Nutrition Prescription Calculator</a>';
    function clearBtn() { return saved ? '<button type="button" class="cn-btn cn-ghost" id="cnp-clear">Forget on this device</button>' : ''; }

    function askHtml(t) {
      return '<h3>Is this the right patient?</h3>' + (why ? '<div class="cn-alert warn" role="status">' + esc(why) + ' Confirm whose targets to use.</div>' : '') +
        '<p class="cn-sub">Saved on this device' + (saved.at ? ' ' + esc(new Date(saved.at).toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric' })) : '') + ':</p>' +
        '<div class="cn-prof-sum"><span><b>' + esc(t.stageLabel) + '</b></span>' + facts().map(function (x) { return '<span>' + esc(x) + '</span>'; }).join('') + '</div>' +
        '<p class="cn-sub">Food is not judged until you confirm. Check that the potassium and phosphorus are the latest results.</p>' +
        '<div class="cn-row cn-noprint"><button type="button" class="cn-btn" id="cnp-yes">Yes, use this profile</button>' +
        '<button type="button" class="cn-btn cn-ghost" id="cnp-edit">Update details</button><button type="button" class="cn-btn cn-ghost" id="cnp-new">Different patient</button>' + clearBtn() + '</div>';
    }
    function editHtml() {
      var late = ['g3a', 'g3b', 'g4', 'g5'].indexOf(p.stage) >= 0;
      return '<h3>Whose targets?</h3>' + (why ? '<div class="cn-alert warn" role="status">' + esc(why) + ' Enter whose targets to use.</div>' : '') +
        '<p class="cn-sub">Enter the patient\'s stage and, if you have them, weight and the latest serum potassium and phosphorus. The tool then judges food against that patient\'s own targets for one meal.</p>' +
        '<div class="cn-grid">' +
        '<div class="cn-field"><label for="cnp-stage">CKD stage or dialysis</label><select id="cnp-stage" aria-describedby="cnp-need">' + stageSel() + '</select><span class="cn-need" id="cnp-need" role="alert"></span></div>' +
        '<div class="cn-field"><label for="cnp-wt">Weight, kg (dry weight on dialysis)</label><input id="cnp-wt" type="number" inputmode="decimal" min="25" max="250" step="0.1" placeholder="e.g. 58" value="' + esc(p.weight || '') + '"></div>' +
        '<div class="cn-field"><label for="cnp-ht">Height, cm</label><input id="cnp-ht" type="number" inputmode="decimal" min="120" max="220" placeholder="e.g. 158" value="' + esc(p.height || '') + '"></div>' +
        '<div class="cn-field"><label for="cnp-sex">Sex</label><select id="cnp-sex"><option value="F"' + (p.sex === 'F' ? ' selected' : '') + '>Female</option><option value="M"' + (p.sex === 'M' ? ' selected' : '') + '>Male</option></select></div>' +
        '<div class="cn-field"><label for="cnp-k">Serum potassium, mmol/L</label><input id="cnp-k" type="number" inputmode="decimal" step="0.1" min="2" max="9" placeholder="optional" value="' + esc(p.serumK || '') + '"></div>' +
        '<div class="cn-field"><label for="cnp-p">Serum phosphorus</label><div style="display:flex;gap:6px"><input id="cnp-p" type="number" inputmode="decimal" step="0.01" min="0.2" max="15" placeholder="optional" style="flex:1;min-width:0" value="' + esc(p.serumP || '') + '"><select id="cnp-p-unit" aria-label="Phosphorus unit" style="width:auto;flex:none"><option value="mgdl">mg/dL</option><option value="mmol">mmol/L</option></select></div></div>' +
        (p.stage === 'hd' ? '<div class="cn-field"><label for="cnp-uo">Urine output, mL/day</label><input id="cnp-uo" type="number" inputmode="numeric" min="0" max="3000" placeholder="0 if anuric" value="' + esc(p.urineOutput || '') + '"></div>' : '') +
        (late ? '<div class="cn-field" style="grid-column:1/-1"><label for="cnp-prot">Protein strategy (chosen by the clinician)</label><select id="cnp-prot">' + protOpts() + '</select><span class="cn-hint">Default 0.8 g/kg/day (KDIGO 2024). Low- and very low-protein diets (KDOQI 2020) need dietitian supervision.</span></div>' : '') +
        '</div>' +
        '<div class="cn-row"><label class="cn-check"><input type="checkbox" id="cnp-dm"' + (p.diabetes ? ' checked' : '') + '> Diabetes</label>' +
        '<label class="cn-check"><input type="checkbox" id="cnp-hk"' + (p.hyperkalemia ? ' checked' : '') + '> History of high potassium (5.5 or higher)</label>' +
        '<label class="cn-check"><input type="checkbox" id="cnp-save"' + (remember ? ' checked' : '') + '> Remember on this device (stays in this browser only)</label></div>' +
        '<div class="cn-row cn-noprint"><button type="button" class="cn-btn" id="cnp-apply">Use these targets</button>' + clearBtn() + LINK + '</div>';
    }
    function onHtml(t, b) {
      if (opts.compact) {
        return '<div class="cn-prof-line"><span class="cn-prof-for">Judging for</span><b>' + esc(t.stageLabel) + '</b>' + facts().map(function (x) { return '<span>' + esc(x) + '</span>'; }).join('') +
          '<button type="button" class="cn-linkbtn cn-noprint" id="cnp-edit">Change</button></div>' +
          '<div class="cx-coll cn-prof-more"><button type="button" class="cx-coll-t" aria-expanded="false" aria-controls="cnp-budget">Targets for one meal</button><div class="cx-coll-b" id="cnp-budget" hidden>' +
          budget(t, b) + '<div class="cn-row cn-noprint">' + clearBtn() + LINK + '</div></div></div>';
      }
      return '<h3>Whose targets?</h3><div class="cn-prof-sum"><span><b>' + esc(t.stageLabel) + '</b></span>' + facts().map(function (x) { return '<span>' + esc(x) + '</span>'; }).join('') + '</div>' +
        budget(t, b) + '<div class="cn-row cn-noprint"><button type="button" class="cn-btn cn-ghost" id="cnp-edit">Change patient details</button>' + clearBtn() + LINK + '</div>';
    }

    function render() {
      var t = p.stage ? N.targets(p) : null;
      host.classList.toggle('cn-prof-compact', state === 'on' && !!opts.compact);
      host.innerHTML = state === 'ask' ? askHtml(t) : state === 'edit' ? editHtml() : onHtml(t, N.mealBudget(t));
      var on = function (id, ev, fn) { var el = host.querySelector('#' + id); if (el) el.addEventListener(ev, fn); };
      on('cnp-yes', 'click', function () {
        if (stale()) { render(); onChange(null); return; }   // changed between showing the question and the tap
        state = 'on'; since = Date.now(); why = ''; render(); onChange(p);
      });
      on('cnp-edit', 'click', function () { state = 'edit'; fresh = false; why = ''; render(); onChange(null); });
      on('cnp-new', 'click', function () { state = 'edit'; p = BLANK; base = null; fresh = true; why = ''; render(); onChange(null); });
      on('cnp-clear', 'click', function () { N.clearProfile(); reset(''); render(); onChange(null); });
      on('cnp-stage', 'change', function () { read(); render(); });
      on('cnp-apply', 'click', function () {
        read();
        if (!p.stage) { host.querySelector('#cnp-need').textContent = 'Choose the stage, or "No CKD".'; host.querySelector('#cnp-stage').focus(); return; }
        // A different patient replaces the stored one; without this, saved allergies and diet would carry over.
        if (fresh || !remember) N.clearProfile();
        if (remember) N.saveProfile(p);
        saved = N.loadProfile(); base = sigOf(saved);
        state = 'on'; since = Date.now(); why = ''; render(); onChange(p);
      });
    }
    function read() {
      var g = function (id) { var el = host.querySelector('#' + id); return el ? el.value : undefined; };
      var c = function (id) { return !!(host.querySelector('#' + id) || {}).checked; };
      remember = c('cnp-save');
      p = { stage: g('cnp-stage') || p.stage, weight: N.num(g('cnp-wt')), height: N.num(g('cnp-ht')), sex: g('cnp-sex') || p.sex,
        serumK: N.num(g('cnp-k')), serumP: N.phosMgdl(g('cnp-p'), g('cnp-p-unit')), urineOutput: N.num(g('cnp-uo')),
        proteinStrategy: g('cnp-prot') || p.proteinStrategy, diabetes: c('cnp-dm'), hyperkalemia: c('cnp-hk') || undefined };
    }
    render();
    window.addEventListener('storage', function (e) { if (e.key === null || e.key === N.PROFILE_KEY) refresh(); });
    window.addEventListener('focus', refresh);
    window.addEventListener('pageshow', refresh);
    document.addEventListener('visibilitychange', function () { if (!document.hidden) refresh(); });
    setInterval(refresh, 60000);
    return {
      // The confirmed profile, or null. Checks the device every time, so a missed event cannot leave an old patient in use.
      get: function () {
        if (stale()) { render(); setTimeout(function () { onChange(null); }, 0); }
        return state === 'on' ? p : null;
      },
      // One line saying who the food was judged for (saved scans, print).
      who: function () { return state === 'on' ? [N.targets(p).stageLabel].concat(facts()).join(', ') : ''; },
      ask: function () { host.scrollIntoView({ behavior: 'smooth', block: 'center' }); var b = host.querySelector('#cnp-yes, #cnp-stage'); if (b) b.focus({ preventScroll: true }); }
    };
  }

  /* What a tool shows in place of a verdict while no profile is confirmed. The tool wires [data-cn-ask] to card.ask(). */
  function needProfile(text) {
    return '<div class="cn-alert warn cn-needprofile" role="status"><b>No verdict yet.</b> ' + esc(text) +
      '<div class="cn-row cn-noprint"><button type="button" class="cn-btn" data-cn-ask>Confirm the patient</button></div></div>';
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

  window.RCMNutriUI = { profileCard: profileCard, needProfile: needProfile, tile: tile, esc: esc, fmt: fmt };
})();
