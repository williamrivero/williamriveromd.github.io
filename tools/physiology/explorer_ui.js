/* Kidney Balance Explorer — page script. Calculation core: assets/kidney-balance-core.js (KBCore).
   Nothing entered here is stored, sent, or written to the URL. */
(function () {
  'use strict';
  var K = window.KBCore; if (!K) return;
  function $(id) { return document.getElementById(id); }
  function num(id) { var r = K.parseNum($(id).value); return r; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function clearErrs(prefix) {
    document.querySelectorAll('[id^="' + prefix + '"]').forEach(function (el) {
      if (el.classList.contains('kbx-err')) { el.textContent = ''; el.classList.remove('on'); }
      if (el.matches('input,select')) el.removeAttribute('aria-invalid');
    });
  }
  function showErr(prefix, field, msg, inputId) {
    var e = $(prefix + field + '-err'); if (e) { e.textContent = msg; e.classList.add('on'); }
    var i = $(inputId || (prefix + field)); if (i) i.setAttribute('aria-invalid', 'true');
  }
  // Read a field: returns {v} (number or null for blank) or {bad:msg}
  function field(id) {
    var r = num(id);
    if (r.ok) return { v: r.value };
    if (r.blank) return { v: null };
    return { bad: 'Enter a number (digits and an optional decimal point).' };
  }
  function setPressed(groupBtns, on) { groupBtns.forEach(function (b) { b.setAttribute('aria-pressed', b === on ? 'true' : 'false'); }); }
  function copyText(text, btn) {
    function done() { var t = btn.textContent; btn.textContent = 'Copied'; setTimeout(function () { btn.textContent = t; }, 1400); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () { fallback(); });
    else fallback();
    function fallback() { var ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); done(); } catch (e) {} ta.remove(); }
  }
  function bar(label, value, max, cls, txt) {
    var pct = max > 0 ? Math.max(value > 0 ? 0.6 : 0, Math.min(100, 100 * value / max)) : 0;
    return '<div class="kbx-bar"><span>' + label + '</span><span><span class="t" role="img" aria-label="' + esc(label + ': ' + txt) + '"><span class="f ' + (cls || '') + '" style="width:' + pct.toFixed(2) + '%"></span></span> <b>' + txt + '</b></span></div>';
  }

  /* ---------------- Tool 1: filtered load ---------------- */
  var concUnit = 'mmolL', excUnit = 'mmol';
  var cuBtns = [$('kbl-cu-mmol'), $('kbl-cu-mg')], euBtns = [$('kbl-eu-mmol'), $('kbl-eu-mg')];
  function mwFor() {
    var key = $('kbl-sol').value, s = K.SOLUTES[key];
    if (s.mw) return s.mw;
    var r = K.parseNum($('kbl-mw').value); return r.ok && r.value > 0 ? r.value : null;
  }
  function syncSolute() {
    var key = $('kbl-sol').value, s = K.SOLUTES[key];
    $('kbl-sol-note').textContent = s.note;
    var mw = $('kbl-mw');
    if (s.mw) { mw.value = String(s.mw); mw.readOnly = true; mw.setAttribute('aria-readonly', 'true'); }
    else { if (mw.readOnly) mw.value = ''; mw.readOnly = false; mw.removeAttribute('aria-readonly'); }
  }
  // Switching a unit converts the value already typed (needs a molecular weight).
  function switchConc(to, btn) {
    if (to === concUnit) return;
    var r = K.parseNum($('kbl-conc').value), mw = mwFor();
    if (r.ok) {
      if (!mw) { clearErrs('kbl-'); showErr('kbl-', 'mw', 'Enter the molecular weight first, so the value can be converted.'); return; }
      $('kbl-conc').value = String(+K.convertConc(r.value, concUnit, to, mw).toPrecision(6));
    }
    concUnit = to; setPressed(cuBtns, btn);
  }
  function switchExc(to, btn) {
    if (to === excUnit) return;
    var r = K.parseNum($('kbl-exc').value), mw = mwFor();
    if (r.ok) {
      if (!mw) { clearErrs('kbl-'); showErr('kbl-', 'mw', 'Enter the molecular weight first, so the value can be converted.'); return; }
      $('kbl-exc').value = String(+K.convertAmount(r.value, excUnit, to, mw).toPrecision(6));
    }
    excUnit = to; setPressed(euBtns, btn);
  }
  cuBtns[0].addEventListener('click', function () { switchConc('mmolL', cuBtns[0]); });
  cuBtns[1].addEventListener('click', function () { switchConc('mgdL', cuBtns[1]); });
  euBtns[0].addEventListener('click', function () { switchExc('mmol', euBtns[0]); });
  euBtns[1].addEventListener('click', function () { switchExc('mg', euBtns[1]); });
  $('kbl-sol').addEventListener('change', syncSolute);
  syncSolute();

  var lastLoad = '';
  function runLoad(isExample) {
    clearErrs('kbl-');
    var g = field('kbl-gfr'), c = field('kbl-conc'), e = field('kbl-exc'), bad = false;
    [['gfr', g], ['conc', c], ['exc', e]].forEach(function (p) { if (p[1].bad) { showErr('kbl-', p[0], p[1].bad); bad = true; } });
    if (bad) return;
    var key = $('kbl-sol').value, mw = mwFor();
    if (key === 'custom' && $('kbl-mw').value.trim() !== '' && !mw) { showErr('kbl-', 'mw', 'Molecular weight must be a number greater than zero.'); return; }
    var res = K.filteredLoad({ gfr: g.v, conc: c.v, concUnit: concUnit, excretion: e.v, excUnit: excUnit, mw: mw });
    if (!res.ok) { res.errors.forEach(function (x) { showErr('kbl-', x.field === 'excretion' ? 'exc' : x.field, x.message); }); $('kbl-out').innerHTML = ''; return; }
    var U = res.loadUnit === 'mmol' ? 'mmol/day' : 'mg/day', dp = res.filteredLoad >= 1000 ? 0 : 1;
    var unusual = g.v > 250 || (key === 'sodium' && concUnit === 'mmolL' && (c.v < 100 || c.v > 180));
    var h = '<div class="kbx-res">';
    if (isExample) h += '<span class="kbx-scn">Fictional scenario</span>';
    h += '<div class="kbx-kpis">' +
      '<div class="kbx-kpi"><div class="v">' + K.fmt(res.filteredVolumeLday, 1) + '<small>L/day</small></div><div class="l">Fluid filtered</div></div>' +
      '<div class="kbx-kpi"><div class="v">' + K.fmt(res.filteredLoad, dp) + '<small>' + U + '</small></div><div class="l">Filtered load of ' + esc(K.SOLUTES[key].label) + '</div></div>';
    if (res.hasExcretion) {
      h += res.recoveryPct === null ? '' : '<div class="kbx-kpi"><div class="v">' + K.fmt(res.recoveryPct, 4) + '<small>%</small></div><div class="l">Apparent net recovery from the filtrate</div></div>';
      h += '<div class="kbx-kpi"><div class="v">' + K.fmt(Math.abs(res.netRemoval), dp) + '<small>' + U + '</small></div><div class="l">' + (res.netRemoval < 0 ? 'Net added to the urine by the tubules' : 'Net taken back from the filtrate') + '</div></div>';
    }
    h += '</div>';
    if (res.hasExcretion) {
      var max = Math.max(res.filteredLoad, res.excretion);
      h += '<div class="kbx-bars">' + bar('Filtered', res.filteredLoad, max, '', K.fmt(res.filteredLoad, dp) + ' ' + U) + bar('In urine', res.excretion, max, 'ex', K.fmt(res.excretion, dp) + ' ' + U + (res.excretedPct != null ? ' (' + K.fmt(res.excretedPct, 2) + '% of filtered)' : '')) + '</div>';
    }
    var f = concUnit === 'mmolL' ? '1.44' : '14.4';
    h += '<div class="kbx-steps">Step 1. Filtered volume = <code>' + K.fmt(g.v, 2) + ' mL/min × 1.44 = ' + K.fmt(res.filteredVolumeLday, 2) + ' L/day</code><br>' +
      'Step 2. Filtered load = <code>' + K.fmt(g.v, 2) + ' × ' + K.fmt(c.v, 3) + ' ' + (concUnit === 'mmolL' ? 'mmol/L' : 'mg/dL') + ' × ' + f + ' = ' + K.fmt(res.filteredLoad, 2) + ' ' + U + '</code>' +
      (res.filteredLoadAlt != null ? ' <span class="kbx-hint">(' + K.fmt(res.filteredLoadAlt, 2) + (res.loadUnit === 'mmol' ? ' mg/day' : ' mmol/day') + ')</span>' : '') +
      (res.hasExcretion && res.recoveryPct !== null ? '<br>Step 3. Net recovery = <code>100 × (' + K.fmt(res.filteredLoad, 2) + ' − ' + K.fmt(res.excretion, 2) + ') ÷ ' + K.fmt(res.filteredLoad, 2) + ' = ' + K.fmt(res.recoveryPct, 4) + '%</code>' : '') + '</div>';
    var read = '';
    if (!res.hasExcretion) read = 'Each day, about ' + K.fmt(res.filteredLoad, dp) + ' ' + U + ' enters the tubules in ' + K.fmt(res.filteredVolumeLday, 1) + ' liters of filtrate. Add a urinary excretion to see how much the tubules keep.';
    else if (res.status === 'net-recovery') read = 'The tubules return ' + K.fmt(res.recoveryPct, 2) + '% of what was filtered. A small change in that percentage makes a large change in what leaves the body: 1% of this filtered load is ' + K.fmt(res.filteredLoad / 100, dp) + ' ' + U + '.';
    else if (res.status === 'no-net-transport') read = 'Excretion equals the filtered load: under this model the tubules neither added nor removed any of it on balance.';
    else if (res.status === 'none') read = 'Nothing was filtered and nothing was excreted.';
    h += '<p class="kbx-read">' + read + '</p>';
    if (res.status === 'net-secretion' || res.status === 'secretion-only') h += '<div class="kbx-flag sec"><strong>Net secretion under the model assumptions.</strong> More left in the urine than was filtered, so the tubules must have added some. That is real for creatinine, which the proximal tubule secretes. It can also come from samples taken at different times, an incomplete urine collection, a changing (non-steady) state, or a substance made inside the kidney.</div>';
    if (unusual) h += '<div class="kbx-flag scn"><strong>Scenario values.</strong> These inputs sit outside typical adult physiology. The arithmetic still holds; read the result as an exploration, not as a description of a real person.</div>';
    if (K.SOLUTES[key].free === null) h += '<div class="kbx-flag scn">You chose "Other solute". The model is valid only if the substance is freely filtered and not bound to plasma proteins.</div>';
    h += '</div>';
    $('kbl-out').innerHTML = h;
    lastLoad = 'Kidney Balance Explorer · Filtered load (' + K.SOLUTES[key].label + ')\nAbsolute GFR: ' + g.v + ' mL/min\nPlasma: ' + c.v + (concUnit === 'mmolL' ? ' mmol/L' : ' mg/dL') + '\nFiltered volume: ' + K.fmt(res.filteredVolumeLday, 2) + ' L/day\nFiltered load: ' + K.fmt(res.filteredLoad, 2) + ' ' + U +
      (res.hasExcretion ? '\nExcretion: ' + K.fmt(res.excretion, 2) + ' ' + U + (res.recoveryPct !== null ? '\nApparent net recovery: ' + K.fmt(res.recoveryPct, 4) + '%' : '') + (res.status === 'net-secretion' ? '\nNet secretion under the model assumptions' : '') : '') +
      '\nEducational model (renalcarematters.com). Not a diagnosis or treatment recommendation.';
    $('kbl-copy').hidden = false;
  }
  $('kbl-go').addEventListener('click', function () { runLoad(false); });
  $('kbl-copy').addEventListener('click', function () { copyText(lastLoad, this); });

  /* ---------------- Tool 2: water–solute ---------------- */
  var lastW = '';
  var preBtns = Array.prototype.slice.call(document.querySelectorAll('#water .kbx-presets button'));
  preBtns.forEach(function (b) { b.addEventListener('click', function () { $('kbw-uosm').value = b.getAttribute('data-u'); setPressed(preBtns, b); runW(false); }); });
  function runW(isExample) {
    clearErrs('kbw-');
    var o = field('kbw-osm'), u = field('kbw-uosm');
    if (o.bad) { showErr('kbw-', 'osm', o.bad); return; } if (u.bad) { showErr('kbw-', 'uosm', u.bad); return; }
    var res = K.waterSolute({ osmoles: o.v, uosm: u.v });
    if (!res.ok) { res.errors.forEach(function (x) { showErr('kbw-', x.field, x.message); }); $('kbw-out').innerHTML = ''; return; }
    preBtns.forEach(function (b) { b.setAttribute('aria-pressed', String(+b.getAttribute('data-u') === u.v)); });
    var set = [100, 300, 600, 900]; if (set.indexOf(u.v) < 0) set.push(u.v); set.sort(function (a, b) { return a - b; });
    var max = o.v / set[0];
    var h = '<div class="kbx-res">' + (isExample ? '<span class="kbx-scn">Fictional scenario</span>' : '') +
      '<div class="kbx-kpis"><div class="kbx-kpi"><div class="v">≈ ' + K.fmt(res.volumeLday, 2) + '<small>L/day</small></div><div class="l">Urine volume needed to carry ' + K.fmt(o.v, 0) + ' mOsm at ' + K.fmt(u.v, 0) + ' mOsm/kg</div></div></div>' +
      '<div class="kbx-bars">' + set.map(function (x) { var vol = o.v / x; return bar(K.fmt(x, 0) + ' mOsm/kg', vol, max, x === u.v ? 'cur' : '', '≈ ' + K.fmt(vol, 2) + ' L/day'); }).join('') + '</div>' +
      '<div class="kbx-steps">Volume = <code>' + K.fmt(o.v, 0) + ' mOsm/day ÷ ' + K.fmt(u.v, 0) + ' mOsm/kg = ' + K.fmt(res.volumeLday, 3) + ' kg/day ≈ ' + K.fmt(res.volumeLday, 3) + ' L/day</code> (water ≈ 1 kg per liter)</div>' +
      '<p class="kbx-read">The same solute leaves in less water when the urine is more concentrated. Vasopressin sets how concentrated the urine can be; diet and metabolism set how much solute there is to carry. This is a model of urine, not a drinking target: it does not tell anyone how much to drink.</p>';
    if (u.v > 1400 || u.v < 40) h += '<div class="kbx-flag scn"><strong>Scenario value.</strong> This urine osmolality is outside what most adult kidneys produce. The arithmetic holds; treat it as an exploration.</div>';
    h += '</div>';
    $('kbw-out').innerHTML = h;
    lastW = 'Kidney Balance Explorer · Water–solute balance\nOsmole excretion: ' + o.v + ' mOsm/day\nUrine osmolality: ' + u.v + ' mOsm/kg\nModeled urine volume: ≈ ' + K.fmt(res.volumeLday, 3) + ' L/day\nEducational model (renalcarematters.com). Not a fluid recommendation.';
    $('kbw-copy').hidden = false;
  }
  $('kbw-go').addEventListener('click', function () { runW(false); });
  $('kbw-copy').addEventListener('click', function () { copyText(lastW, this); });

  /* ---------------- Tool 3: clearances ---------------- */
  var lastC = '';
  function runC(isExample) {
    clearErrs('kbc-');
    var u = field('kbc-uosm'), p = field('kbc-posm'), v = field('kbc-v'), vol = field('kbc-vol'), mn = field('kbc-min');
    var bad = false;
    [['uosm', u], ['posm', p], ['v', v]].forEach(function (q) { if (q[1].bad) { showErr('kbc-', q[0], q[1].bad); bad = true; } });
    if (vol.bad || mn.bad) { showErr('kbc-', 'vol', 'Enter the collection volume and minutes as numbers.', 'kbc-vol'); bad = true; }
    if (bad) return;
    var vNote = '';
    if (v.v === null && (vol.v !== null || mn.v !== null)) {
      if (vol.v === null || mn.v === null) { showErr('kbc-', 'vol', 'Enter both the collected volume (mL) and the minutes.', 'kbc-vol'); return; }
      var flow = K.urineFlow(vol.v, mn.v);
      if (flow === null) { showErr('kbc-', 'vol', 'Minutes must be greater than zero, and volume cannot be negative.', 'kbc-vol'); return; }
      v = { v: flow }; $('kbc-v').value = String(+flow.toPrecision(6)); vNote = 'V = ' + K.fmt(vol.v, 0) + ' mL ÷ ' + K.fmt(mn.v, 0) + ' min = ' + K.fmt(flow, 3) + ' mL/min. ';
    }
    var res = K.clearances({ uosm: u.v, posm: p.v, v: v.v });
    if (!res.ok) { res.errors.forEach(function (x) { showErr('kbc-', x.field, x.message); }); $('kbc-out').innerHTML = ''; return; }
    var sign = res.ch2o > 1e-9 ? 'positive' : (res.ch2o < -1e-9 ? 'negative' : 'zero');
    var read = sign === 'positive' ? 'Free-water clearance is positive: the urine is more dilute than plasma, so the kidneys are removing water free of solute. This is the expected direction after a large drink, when vasopressin is low.'
      : sign === 'negative' ? 'Free-water clearance is negative: the urine is more concentrated than plasma, so the kidneys are keeping water and returning it to the body. This is the expected direction overnight or when vasopressin is high.'
      : 'Free-water clearance is zero: the urine has the same osmolality as plasma, so no water is being added or kept apart from the solute.';
    $('kbc-out').innerHTML = '<div class="kbx-res">' + (isExample ? '<span class="kbx-scn">Fictional scenario</span>' : '') +
      '<div class="kbx-kpis"><div class="kbx-kpi"><div class="v">' + K.fmt(res.cosm, 2) + '<small>mL/min</small></div><div class="l">Osmolar clearance (Cosm)</div></div>' +
      '<div class="kbx-kpi"><div class="v">' + (res.ch2o > 0 ? '+' : '') + K.fmt(res.ch2o, 2) + '<small>mL/min</small></div><div class="l">Solute-free water clearance (CH₂O)</div></div>' +
      '<div class="kbx-kpi"><div class="v">' + K.fmt(res.ratio, 2) + '</div><div class="l">Urine-to-plasma osmolality ratio</div></div></div>' +
      '<div class="kbx-steps">' + vNote + 'Cosm = <code>' + K.fmt(u.v, 0) + ' × ' + K.fmt(v.v, 3) + ' ÷ ' + K.fmt(p.v, 0) + ' = ' + K.fmt(res.cosm, 3) + ' mL/min</code><br>CH₂O = <code>' + K.fmt(v.v, 3) + ' − ' + K.fmt(res.cosm, 3) + ' = ' + K.fmt(res.ch2o, 3) + ' mL/min</code></div>' +
      '<p class="kbx-read">' + read + '</p><div class="kbx-flag scn">This counts every measured osmole, including urea. To ask how urine changes the serum sodium, use <a href="calc-efw-clearance.html">electrolyte-free water clearance</a> instead.</div></div>';
    lastC = 'Kidney Balance Explorer · Osmolar and free-water clearance\nUosm ' + u.v + ' mOsm/kg · Posm ' + p.v + ' mOsm/kg · V ' + K.fmt(v.v, 3) + ' mL/min\nCosm: ' + K.fmt(res.cosm, 3) + ' mL/min\nCH2O: ' + K.fmt(res.ch2o, 3) + ' mL/min\nEducational model (renalcarematters.com).';
    $('kbc-copy').hidden = false;
  }
  $('kbc-go').addEventListener('click', function () { runC(false); });
  $('kbc-copy').addEventListener('click', function () { copyText(lastC, this); });

  /* ---------------- Tool 4: indexed ↔ absolute ---------------- */
  var lastI = '', lastAbs = null;
  function runI(isExample) {
    clearErrs('kbi-');
    var ix = field('kbi-ix'), b = field('kbi-bsa'), hc = field('kbi-hcm'), wk = field('kbi-wkg');
    if (ix.bad) { showErr('kbi-', 'ix', ix.bad); return; }
    if (b.bad) { showErr('kbi-', 'bsa', b.bad); return; }
    if (hc.bad || wk.bad) { showErr('kbi-', 'bsa', 'Height and weight must be numbers.'); return; }
    var res = K.deindex({ egfr: ix.v, bsa: b.v, heightCm: b.v === null ? hc.v : null, weightKg: b.v === null ? wk.v : null });
    if (!res.ok) { res.errors.forEach(function (x) { showErr('kbi-', x.field === 'egfr' ? 'ix' : x.field, x.message); }); $('kbi-out').innerHTML = ''; return; }
    lastAbs = res.absolute;
    $('kbi-out').innerHTML = '<div class="kbx-res">' + (isExample ? '<span class="kbx-scn">Fictional scenario</span>' : '') +
      '<div class="kbx-kpis"><div class="kbx-kpi"><div class="v">' + K.fmt(res.absolute, 1) + '<small>mL/min</small></div><div class="l">Absolute GFR (estimated)</div></div>' +
      '<div class="kbx-kpi"><div class="v">' + K.fmt(res.bsa, 2) + '<small>m²</small></div><div class="l">BSA (' + (res.method === 'Mosteller' ? 'Mosteller formula, an approximation' : 'as entered') + ')</div></div></div>' +
      '<div class="kbx-steps">' + (res.method === 'Mosteller' ? 'BSA = <code>√(' + K.fmt(hc.v, 1) + ' × ' + K.fmt(wk.v, 1) + ' ÷ 3600) = ' + K.fmt(res.bsa, 3) + ' m²</code><br>' : '') + 'Absolute GFR = <code>' + K.fmt(ix.v, 1) + ' × ' + K.fmt(res.bsa, 3) + ' ÷ 1.73 = ' + K.fmt(res.absolute, 3) + ' mL/min</code></div>' +
      '<p class="kbx-read">Indexed eGFR compares people of different sizes by scaling everyone to 1.73 m². To work out how much a particular person filters, as Tool 1 needs, scale back by their own body surface area.</p>' +
      '<div class="kbx-flag scn">This is an estimate of filtration, not a creatinine clearance, and this page gives no dosing advice. Adult eGFR equations are not for children, during pregnancy, or when kidney function is changing quickly.</div></div>';
    lastI = 'Kidney Balance Explorer · Indexed to absolute GFR\nIndexed eGFR: ' + ix.v + ' mL/min/1.73 m²\nBSA: ' + K.fmt(res.bsa, 3) + ' m² (' + res.method + ')\nAbsolute GFR: ' + K.fmt(res.absolute, 3) + ' mL/min\nEducational model (renalcarematters.com).';
    $('kbi-copy').hidden = false; $('kbi-send').hidden = false;
  }
  $('kbi-go').addEventListener('click', function () { runI(false); });
  $('kbi-copy').addEventListener('click', function () { copyText(lastI, this); });
  $('kbi-send').addEventListener('click', function () {
    if (lastAbs === null) return;
    $('kbl-gfr').value = String(+lastAbs.toPrecision(5));
    var t = document.getElementById('load'); if (t) t.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    $('kbl-gfr').focus({ preventScroll: true });
  });

  /* ---------------- Fictional examples ---------------- */
  var EX = {
    na: function () { $('kbl-sol').value = 'sodium'; syncSolute(); if (concUnit !== 'mmolL') switchConc('mmolL', cuBtns[0]); if (excUnit !== 'mmol') switchExc('mmol', euBtns[0]); $('kbl-gfr').value = '125'; $('kbl-conc').value = '140'; $('kbl-exc').value = '150'; runLoad(true); },
    cr: function () { $('kbl-sol').value = 'creatinine'; syncSolute(); concUnit = 'mgdL'; setPressed(cuBtns, cuBtns[1]); excUnit = 'mg'; setPressed(euBtns, euBtns[1]); $('kbl-gfr').value = '100'; $('kbl-conc').value = '1'; $('kbl-exc').value = '1600'; runLoad(true); },
    w: function () { $('kbw-osm').value = '600'; $('kbw-uosm').value = '600'; runW(true); },
    c: function () { $('kbc-uosm').value = '600'; $('kbc-posm').value = '300'; $('kbc-v').value = '1'; $('kbc-vol').value = ''; $('kbc-min').value = ''; runC(true); },
    i: function () { $('kbi-ix').value = '90'; $('kbi-bsa').value = '2.0'; $('kbi-hcm').value = ''; $('kbi-wkg').value = ''; runI(true); }
  };
  document.querySelectorAll('[data-ex]').forEach(function (b) { b.addEventListener('click', function () { EX[b.getAttribute('data-ex')](); }); });
  // Enter key runs the unit's calculation
  [['kbl-', runLoad], ['kbw-', runW], ['kbc-', runC], ['kbi-', runI]].forEach(function (p) {
    document.querySelectorAll('input[id^="' + p[0] + '"]').forEach(function (i) { i.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); p[1](false); } }); });
  });
})();
