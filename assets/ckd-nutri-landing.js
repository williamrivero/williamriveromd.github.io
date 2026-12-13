/* CKD nutrition tools landing: reel + live right panel (tools/nutrition/landing_composition.py, Dec 8 2026).
   Every value is computed by the tools' own engine (assets/ckd-nutrition-core.js) from the tools' own samples
   (window.RCMRecipeExamples, window.RCMLabelSamples) or the fictional patients in #cnh-data, so the hero always
   agrees with the tool. Edit this file, then re-run the script (it refreshes the ?v= hash). */
(function () {
  'use strict';
  function start() {
    var dataEl = document.getElementById('cnh-data'), r = document.querySelector('.cnh-visual'), N = window.RCMNutri;
    if (!dataEl || !r || !N) return;
    var D; try { D = JSON.parse(dataEl.textContent); } catch (e) { return; }
    var hero = r.closest('.cnh-hero') || r, de = document.documentElement, $ = function (id) { return document.getElementById(id); };
    var items = build(D, N);
    if (!items || !items.length) return;   // tool not ready: keep the plain first sheet
    var NI = items.length, cur = 0, timer = 0, paused = false, hold = false, vis = true, wasStill = null, started = false;
    var paper = r.querySelector('.cnh-paper'), box = r.querySelector('.cnh-sheets'), pb = r.querySelector('.cnh-ppause'),
      reading = $('cnh-reading'), rt = $('cnh-rt'), ctr = hero.querySelector('.cnh-controls'), live = $('cnh-status'),
      rm = matchMedia('(prefers-reduced-motion: reduce)');
    var sheets = items.map(function (it) {
      var el = document.createElement('div');
      el.className = 'cnh-sheet';
      el.innerHTML = '<ol class="cnh-rows">' + it.rows.map(function (x, j) {
        return '<li style="--i:' + j + '"><span class="cnh-rn">' + esc(x.n) + (x.sub ? '<small>' + esc(x.sub) + '</small>' : '') + '</span><span class="cnh-rv">' +
          esc(x.v) + (x.u ? ' <small>' + esc(x.u) + '</small>' : '') + '</span><span class="cnh-badge" data-s="' + esc(x.s) + '">' + esc(x.b) + '</span></li>';
      }).join('') + '</ol>';
      return el;
    });
    box.innerHTML = ''; sheets.forEach(function (s) { box.appendChild(s); });
    r.classList.add('cnh-js'); pb.hidden = false; ctr.hidden = false;

    function fx() { return !!hero.querySelector('.rcm-fx-toggle[aria-pressed="true"]'); }
    function low() { return rm.matches || de.dataset.shade === 'dim' || de.dataset.shade === 'epaper' || de.dataset.motion === 'off' || !!(navigator.connection && navigator.connection.saveData); }
    function still() { return low() || fx(); }
    function on() { return !still() && !paused && !hold && vis && !document.hidden; }
    function render(animate) {
      var it = items[cur], s = sheets[cur];
      sheets.forEach(function (x, i) { x.setAttribute('data-s', i === cur ? 'on' : 'off'); x.setAttribute('aria-hidden', i === cur ? 'false' : 'true'); });
      $('cnh-position').textContent = pad(cur + 1) + ' / ' + pad(NI);
      $('cnh-topic').textContent = it.label; $('cnh-topic-desc').textContent = it.desc;
      $('cnh-ppos').textContent = it.label; $('cnh-psec').textContent = it.label.toUpperCase(); $('cnh-psub').textContent = it.head;
      rt.innerHTML = it.reading;
      if (animate && !still()) {
        sheets.forEach(function (x) { x.classList.remove('cnh-done'); });
        reading.classList.add('cnh-wait'); paper.classList.remove('cnh-scanning'); void paper.offsetWidth; paper.classList.add('cnh-scanning');
        setTimeout(function () { s.classList.add('cnh-done'); }, 120);
        setTimeout(function () { reading.classList.remove('cnh-wait'); }, 300 + it.rows.length * 260);
      } else { sheets.forEach(function (x) { x.classList.add('cnh-done'); }); reading.classList.remove('cnh-wait'); }
    }
    function schedule() { clearTimeout(timer); timer = 0; if (on()) timer = setTimeout(function () { timer = 0; cur = (cur + 1) % NI; render(true); schedule(); }, 7500); }
    function go(i) { cur = (i + NI) % NI; render(true); live.textContent = items[cur].label; schedule(); }
    function sync() {
      var s = still();
      r.classList.toggle('cnh-still', s);
      if (s !== wasStill) { wasStill = s; if (s) render(false); }
      var pl = pb.querySelector('.cnh-plbl'), pp = $('cnh-pause');
      pl.textContent = paused ? 'Play' : 'Pause'; pb.firstElementChild.textContent = paused ? '▶' : 'Ⅱ';
      pb.setAttribute('aria-pressed', String(paused)); pp.setAttribute('aria-pressed', String(paused));
      pp.textContent = paused ? '▶' : 'Ⅱ'; pp.setAttribute('aria-label', paused ? 'Play the preview' : 'Pause the preview');
      pb.hidden = s;
      if (!on()) { clearTimeout(timer); timer = 0; }
      else if (!timer) { if (!started) { started = true; render(true); } schedule(); }
    }
    function toggle() { paused = !paused; sync(); }
    pb.addEventListener('click', toggle); $('cnh-pause').addEventListener('click', toggle);
    $('cnh-prev').addEventListener('click', function () { go(cur - 1); });
    $('cnh-next').addEventListener('click', function () { go(cur + 1); });
    // "Load this example": the tool's own sample chip, so the tool shows exactly what the hero showed.
    $('cnh-topic-link').addEventListener('click', function () {
      var it = items[cur];
      if (!it.chip) return;
      var bt = document.querySelector(it.chip);
      if (bt) setTimeout(function () { bt.click(); }, 0);
    });
    [r, hero.querySelector('.cnh-reel')].forEach(function (el) {
      if (!el) return;
      el.addEventListener('pointerenter', function () { hold = true; sync(); });
      el.addEventListener('pointerleave', function () { hold = false; sync(); });
      el.addEventListener('focusin', function () { hold = true; sync(); });
      el.addEventListener('focusout', function () { hold = false; sync(); });
    });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { vis = e[0].isIntersecting; sync(); }).observe(r);
    document.addEventListener('visibilitychange', sync);
    if (rm.addEventListener) rm.addEventListener('change', sync);
    new MutationObserver(sync).observe(de, { attributes: true, attributeFilter: ['data-shade', 'data-motion', 'data-theme'] });
    hero.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('.rcm-fx-toggle')) setTimeout(sync, 0); });
    render(false);
    sync();
  }

  // ── helpers ──
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function pad(n) { return String(n).padStart(2, '0'); }
  function f(v, d) { if (v === null || v === undefined || isNaN(v)) return '—'; var m = Math.pow(10, d || 0); return (Math.round(v * m) / m).toLocaleString('en-US'); }
  var WORD = { ok: 'Within target', caution: 'Above target', high: 'Well above', low: 'Well below goal', unknown: 'Not on label', info: 'For information' };
  var MINW = { ok: 'Meets goal', caution: 'Below goal', low: 'Well below goal' };
  var RANK = { high: 4, low: 4, caution: 3, unknown: 2, ok: 1, info: 0, min: 0 };
  function patientLine(p) {
    return (N0().STAGES[p.stage] || {}).label.toUpperCase() + ' · ' + p.weight + ' KG · K ' + p.serumK + ' · P ' + p.serumP;
  }
  function N0() { return window.RCMNutri; }
  function judged(name, v, unit, budget, isMin, unknown, budgetWord) {
    var rt = N0().rate(v, budget, isMin), s = rt.level, b = isMin ? (MINW[s] || WORD[s]) : WORD[s];
    if (v !== null && unknown && s === 'ok') b = 'At least';
    return { n: name, sub: rt.pct !== null ? Math.round(rt.pct) + '% of ' + (budgetWord || 'target for one meal') : '', v: v === null ? 'Not listed' : (unknown ? '≥ ' : '') + f(v), u: v === null ? '' : unit, s: s, b: b, pct: rt.pct, raw: v, budget: budget };
  }
  function worstOf(rows) { return rows.slice().sort(function (a, b) { return (RANK[b.s] || 0) - (RANK[a.s] || 0); })[0]; }

  // ── per-page item builders ──
  function build(D, N) {
    try {
      if (D.kind === 'calc') return calcItems(D, N);
      if (D.kind === 'recipe') return recipeItems(D, N);
      if (D.kind === 'label') return labelItems(D, N);
    } catch (e) { return null; }
    return null;
  }

  function calcItems(D, N) {
    return D.items.map(function (it) {
      var t = N.targets(it.p), b = N.mealBudget(t), dia = N.STAGES[t.stage].dialysis, rows = [];
      var pr = t.protein, en = t.energy;
      rows.push({ n: 'Protein', sub: pr.perKg.label.replace(/ \+ ketoanalogues/, ' + KA'), v: pr.lo === pr.hi ? f(pr.lo) : f(pr.lo) + '–' + f(pr.hi), u: 'g/day',
        s: dia ? 'min' : 'ok', b: (dia ? '≥ ' + f(b.proteinLo) : (pr.lo === pr.hi ? '≤ ' + f(b.proteinHi) : f(b.proteinLo) + '–' + f(b.proteinHi))) + ' g/meal' });
      rows.push({ n: 'Energy', sub: '25–35 kcal/kg/day', v: f(en.lo) + '–' + f(en.hi), u: 'kcal', s: 'min', b: f(b.energyLo, -1) + '–' + f(b.energyHi, -1) + '/meal' });
      rows.push({ n: 'Sodium', sub: t.stage === 'none' ? '' : 'KDIGO 2024', v: '< ' + f(t.sodium.max), u: 'mg/day', s: 'ok', b: '≤ ' + f(b.sodium) + ' mg/meal' });
      rows.push(t.potassium.restrict
        ? { n: 'Potassium', sub: 'serum K ' + it.p.serumK + ' mmol/L', v: '< ' + f(t.potassium.max), u: 'mg/day', s: 'ok', b: '≤ ' + f(b.potassium) + ' mg/meal' }
        : { n: 'Potassium', sub: 'serum K ' + it.p.serumK + ' mmol/L', v: 'No limit', u: '', s: 'info', b: 'Follow serum K' });
      rows.push(t.phosphorus.restrict
        ? { n: 'Phosphorus', sub: 'serum P ' + it.p.serumP + ' mg/dL', v: '< ' + f(t.phosphorus.max), u: 'mg/day', s: 'ok', b: '≤ ' + f(b.phosphorus) + ' mg/meal' }
        : { n: 'Phosphorus', sub: 'serum P ' + it.p.serumP + ' mg/dL', v: 'No limit', u: '', s: 'info', b: 'Limit additives' });
      rows.push(t.fluid.max
        ? { n: 'Fluid', sub: '500 mL + urine output', v: '< ' + f(t.fluid.max), u: 'mL/day', s: 'ok', b: '≤ ' + f(b.fluid) + ' mL/meal' }
        : { n: 'Fluid', sub: '', v: N.STAGES[t.stage].pd ? 'PD team' : 'No limit', u: '', s: 'info', b: N.STAGES[t.stage].pd ? 'Set by PD team' : 'As advised' });
      var reading = '<b>Protein ' + esc(pr.perKg.label) + '.</b> ' + esc(pr.src) + '. <span class="cnh-src">' + esc(t.weightBasis.note) + ' · ' + esc(t.potassium.src) + '</span>';
      return { label: it.label, desc: it.desc, head: it.head, rows: rows, reading: reading, chip: null };
    });
  }

  function recipeItems(D, N) {
    var X = window.RCMRecipeExamples, F = window.RCM_CKD_FOODS;
    if (!X || !F) return null;
    var p = D.patient, t = N.targets(p), b = N.mealBudget(t), who = patientLine(p);
    return Object.keys(X).map(function (k) {
      var e = X[k], r = N.analyzeRecipe(e[2], e[1], F, { leach: false, sabawShare: 1 });
      var per = r.perServing, unk = function (n) { return r.unknown[n] && r.unknown[n].length > 0; };
      var na = judged('Sodium', per.sodium, 'mg', b.sodium, false, unk('sodium')),
        kk = judged('Potassium', per.potassium, 'mg', b.potassium, false, unk('potassium')),
        pp = judged('Phosphorus', per.phosphorus, 'mg', b.phosphorus, false, unk('phosphorus')),
        pr = judged('Protein', per.protein, 'g', b.proteinLo, true, unk('protein'), 'dialysis meal goal'),
        fl = judged('Fluid (sabaw)', r.fluidUnknown ? null : r.fluidPerServing, 'mL', b.fluid, false, false);
      var rows = [na, kk, pp, pr, fl], top = worstOf([na, kk, pp, fl]), reading;
      if (top && (top.s === 'high' || top.s === 'caution')) {
        var key = { Sodium: 'sodium', Potassium: 'potassium', Phosphorus: 'phosphorus' }[top.n], src = '';
        if (key) {
          var best = r.lines.filter(function (l) { return !l.skip && l.nut && l.nut[key] !== null; }).sort(function (a, c) { return c.nut[key] - a.nut[key]; })[0];
          if (best) src = ' Most of it comes from “' + esc(best.raw) + '”.';
        } else src = ' Eat the solids and take only a few spoonfuls of sabaw.';
        reading = '<b>' + esc(top.n) + ' ' + top.v + ' ' + top.u + ' · ' + esc(top.b) + '.</b> ' + Math.round(top.pct) + '% of this patient’s ' + f(top.budget) + ' ' + top.u + ' target for one meal, per serving.' + src;
      } else {
        reading = '<b>Fits this patient’s targets for one meal.</b> Sodium ' + na.v + ' mg, potassium ' + kk.v + ' mg and phosphorus ' + pp.v + ' mg per serving.';
      }
      return { label: e[0], desc: 'Serves ' + e[1] + '. Per serving, for a fictional 58 kg woman on hemodialysis with high potassium and phosphorus.',
        head: 'SERVES ' + e[1] + ' · ' + who, rows: rows, reading: reading, chip: '[data-ex="' + k + '"]' };
    });
  }

  function labelItems(D, N) {
    var S = window.RCMLabelSamples;
    if (!S) return null;
    var p = D.patient, t = N.targets(p), b = N.mealBudget(t), who = patientLine(p);
    return Object.keys(S).map(function (k) {
      var e = S[k], L = N.parseLabel(e[1]), adds = N.scanIngredients(L.ingredients || '');
      var aP = adds.filter(function (a) { return a.kind === 'phosphorus'; }), aK = adds.filter(function (a) { return a.kind === 'potassium'; }), aNa = adds.filter(function (a) { return a.kind === 'sodium'; });
      var na = judged('Sodium', L.sodium, 'mg', b.sodium, false, false),
        kk = judged('Potassium', L.potassium, 'mg', b.potassium, false, false),
        pp = judged('Phosphorus', L.phosphorus, 'mg', b.phosphorus, false, false),
        pr = { n: 'Protein', sub: 'counts toward the day’s goal', v: f(L.protein, 1), u: 'g', s: L.protein === null ? 'unknown' : 'info', b: L.protein === null ? 'Not on label' : 'For information' };
      if (L.potassium === null && aK.length) kk.sub = 'additive: ' + aK[0].text;
      if (L.phosphorus === null && aP.length) pp.sub = 'additive: ' + aP[0].text;
      var ad = { n: 'Additives', sub: adds.slice(0, 2).map(function (a) { return a.text; }).join(', '), v: String(adds.length), u: adds.length === 1 ? 'found' : 'found',
        s: aP.length || aK.length ? 'caution' : (adds.length ? 'info' : 'ok'), b: aP.length ? 'Phosphate' : (aK.length ? 'Potassium' : (aNa.length ? 'Sodium only' : 'None found')) };
      var rows = [na, kk, pp, pr, ad];
      var top = worstOf([na, kk, pp]), parts = [];
      if (top && (top.s === 'high' || top.s === 'caution'))
        parts.push('<b>' + esc(top.n) + ' ' + top.v + ' ' + top.u + ' · ' + esc(top.b) + '.</b> ' + Math.round(top.pct) + '% of this patient’s ' + f(top.budget) + ' ' + top.u + ' target for one meal, in one serving.');
      if (L.phosphorus === null && aP.length)
        parts.push((parts.length ? '' : '<b>Phosphorus is not on the label, but it is not zero.</b> ') + 'The ingredients list ' + esc(aP.map(function (a) { return a.text; }).slice(0, 2).join(' and ')) + (parts.length ? ', so phosphorus is not zero even though the label leaves it out.' : ': phosphate additives are absorbed almost completely.'));
      else if (L.potassium === null && aK.length)
        parts.push((parts.length ? '' : '<b>Potassium is not on the label, but it is not zero.</b> ') + 'The ingredients list ' + esc(aK[0].text) + (parts.length ? ', so potassium is not zero even though the label leaves it out.' : '.'));
      if (!parts.length) parts.push(L.potassium === null || L.phosphorus === null
        ? '<b>Sodium fits; potassium and phosphorus are unknown.</b> They are not on the label, so the scanner does not count them as zero.'
        : '<b>Fits this patient’s targets for one meal.</b> One serving: sodium ' + na.v + ' mg, potassium ' + kk.v + ' mg.');
      var reading = parts.join(' ');
      return { label: e[0].replace(/ \(sample\)$/, ''), desc: 'Sample label' + (L.serving ? ', serving ' + L.serving : '') + '. One serving, for a fictional 58 kg woman on hemodialysis.',
        head: (L.servingG ? 'SERVING ' + L.servingG + (/ml/i.test(L.serving || '') ? ' ML' : ' G') + ' · ' : '') + who, rows: rows, reading: reading, chip: '[data-sample="' + k + '"]' };
    });
  }

  // Start only after every deferred script has run: the tools' samples (ckd-label.js, the recipe analyzer) load AFTER this
  // file, and a setTimeout at readyState 'interactive' could fire between deferred scripts, leaving the panel on its empty
  // placeholder (seen live Dec 12 2026). DOMContentLoaded fires after all deferred scripts; load is the fallback.
  var booted = false;
  function boot() { if (booted || !window.RCMNutri) return; booted = true; start(); }
  if (document.readyState === 'complete') setTimeout(boot, 0);
  else { document.addEventListener('DOMContentLoaded', boot); window.addEventListener('load', boot); }
})();
