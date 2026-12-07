/* Rx Check: renal dose & safety before you prescribe (/drugs/rx-check), Dec 7 2026.
   Hero: dose heat map (real reviewed levels for eight drugs; a scan column steps through kidney-function bands).
   Tool: kidney function (CKD-EPI 2021, Cockcroft-Gault), setting, drugs to prescribe, current medicines -> per-drug
   traffic light with the reviewed kidney dosing text (verbatim from data/drugs/renal via rx-check-data.json) and
   graded interactions from the Interaction Analyzer data. Nothing is stored or sent. Built by tools/drugdb/rx_check.py. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function nrm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }

  /* ───────── hero: dose heat map ───────── */
  function hero() {
    var grid = document.querySelector('.rxh-grid'); if (!grid) return;
    var cols = ['Kidney function ≥60', 'Kidney function 30–59', 'Kidney function 15–29', 'Kidney function <15', 'Hemodialysis', 'Peritoneal dialysis'];
    var scan = grid.querySelector('.rxh-scan'), band = document.querySelector('.rxh-band'), tally = document.querySelector('.rxh-tally');
    var cells = Array.prototype.slice.call(grid.querySelectorAll('.rxh-cell'));
    var heads = Array.prototype.slice.call(grid.querySelectorAll('.rxh-head .rxh-col'));
    var host = grid.closest('.dl-hero') || grid, reduce = matchMedia('(prefers-reduced-motion: reduce)');
    var col = 0, timer = 0;
    function show(c) {
      col = c;
      cells.forEach(function (x) { x.classList.toggle('on', +x.getAttribute('data-c') === c); });
      heads.forEach(function (h, i) { h.classList.toggle('on', i === c); });
      var first = grid.querySelector('.rxh-cell[data-c="' + c + '"]');
      if (first && scan) { scan.style.transform = 'translateX(' + first.offsetLeft + 'px)'; scan.style.width = first.offsetWidth + 'px'; }
      var n = { none: 0, adjust: 0, avoid: 0, nodata: 0 };
      cells.forEach(function (x) { if (+x.getAttribute('data-c') === c) ['none', 'adjust', 'avoid', 'nodata'].forEach(function (k) { if (x.classList.contains('l-' + k)) n[k]++; }); });
      if (band) band.textContent = cols[c];
      if (tally) tally.textContent = '· ' + [[n.none, 'usual'], [n.adjust, 'adjust'], [n.avoid, 'avoid'], [n.nodata, 'no data']].filter(function (p) { return p[0]; }).map(function (p) { return p[0] + ' ' + p[1]; }).join(' · ');
    }
    function still() { return reduce.matches || host.classList.contains('rcm-fx-still') || document.documentElement.getAttribute('data-shade') === 'epaper' || document.hidden; }
    function tick() { if (!still()) show((col + 1) % cols.length); timer = setTimeout(tick, 2600); }
    heads.forEach(function (h, i) { h.tabIndex = 0; h.addEventListener('click', function () { show(i); }); h.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(i); } }); });
    grid.classList.add('rxh-ready');
    requestAnimationFrame(function () { show(0); timer = setTimeout(tick, 2600); });
    addEventListener('resize', function () { show(col); });
  }

  /* ───────── tool ───────── */
  var root = $('rxc'); if (!root) { hero(); return; }
  hero();
  var DATA = null, BY = {}, IDX = null, IX = null, IXP = null, MAP = null, RX = [], CUR = [], DOSE = {};
  function dataMap() { if (!MAP) MAP = fetch('/drugs/data-v.json').then(function (r) { return r.ok ? r.json() : {}; }).catch(function () { return {}; }); return MAP; }
  function getData(name) { return dataMap().then(function (m) { return fetch(m[name] || name); }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); }
  fetch(root.getAttribute('data-src')).then(function (r) { return r.json(); }).then(function (j) {
    DATA = j; j.drugs.forEach(function (d) { BY[d.s] = d; d.nn = nrm(d.n); });
    browse(); update();
  }).catch(function () { $('rxc-out').innerHTML = '<p class="rxc-empty">Rx Check data could not load. Check your connection and reload.</p>'; });
  function loadIdx() { if (!IDX) IDX = getData('/drugs/search-index.json').then(function (j) { return j.filter(function (d) { return d && d.s; }).map(function (d) { d.nn = nrm(d.n); return d; }); }).catch(function () { return []; }); return IDX; }
  function loadIX() {
    if (!IXP) IXP = getData('/drugs/interactions.json').then(function (j) {
      IX = j; IX.byOwner = {}; j.rows.forEach(function (r, i) { (IX.byOwner[r[0]] = IX.byOwner[r[0]] || []).push(i); }); update(); return j;
    }).catch(function () { IX = { failed: 1 }; update(); });
    return IXP;
  }
  function name(s) { if (BY[s]) return BY[s].n; if (IX && IX.g && IX.g[s] && IX.g[s].n) return IX.g[s].n; var e = idxBy[s]; return e ? e.n : s.replace(/-/g, ' '); }
  var idxBy = {};

  function browse() {
    var h = DATA.groups.map(function (g) {
      return '<div class="rxc-bg"><h3>' + esc(g) + '</h3><div class="rxc-qchips">' + DATA.drugs.filter(function (d) { return d.grp === g; }).map(function (d) {
        return '<button type="button" class="rxc-q" data-add="' + esc(d.s) + '">+ ' + esc(d.n) + '</button>';
      }).join('') + '</div></div>';
    }).join('');
    $('rxc-browse').innerHTML = h;
  }

  /* typeahead */
  function combo(input, list, mode) {
    var act = -1;
    function results(v) {
      var t = nrm(v); if (t.length < 2) return Promise.resolve([]);
      return loadIdx().then(function (idx) {
        idx.forEach(function (d) { idxBy[d.s] = d; });
        var res = [], seen = {};
        if (mode === 'rx') DATA && DATA.drugs.forEach(function (d) {
          var sc = d.nn.indexOf(t) === 0 ? 100 : (' ' + d.nn).indexOf(' ' + t) >= 0 ? 70 : 0;
          if (sc) { res.push({ s: d.s, lab: d.n, via: '', sc: sc + 1, ok: 1 }); seen[d.s] = 1; }
        });
        idx.forEach(function (d) {
          var sc = 0, via = '';
          if (mode !== 'rx') { if (d.nn.indexOf(t) === 0) sc = 100; else if ((' ' + d.nn).indexOf(' ' + t) >= 0) sc = 70; }
          (d.b || []).forEach(function (b) { var bn = nrm(b), s2 = bn === t ? 95 : bn.indexOf(t) === 0 ? 85 : 0; if (s2 > sc) { sc = s2; via = b; } });
          if (mode === 'rx' && !via) return;
          if (!sc || (seen[d.s] && !via)) return;
          res.push({ s: d.s, lab: d.n, via: via, sc: sc - d.n.length / 100, ok: mode !== 'rx' || !!BY[d.s] });
        });
        res.sort(function (a, b) { return (b.ok - a.ok) || (b.sc - a.sc); });
        var out = [], k = {};
        res.forEach(function (o) { var key = o.s + '|' + o.via; if (!k[key] && out.length < 8) { k[key] = 1; out.push(o); } });
        return out;
      });
    }
    function close() { list.hidden = true; input.setAttribute('aria-expanded', 'false'); act = -1; }
    function paint() {
      results(input.value).then(function (m) {
        if (!m.length) { list.innerHTML = nrm(input.value).length >= 2 && mode === 'rx' ? '<li class="rxc-none">Not in Rx Check yet. Check the <a href="/drugs/">Drug Index</a> monograph.</li>' : ''; list.hidden = !list.innerHTML; input.setAttribute('aria-expanded', list.hidden ? 'false' : 'true'); return; }
        list.innerHTML = m.map(function (o, i) {
          return '<li role="option" id="' + list.id + '-o' + i + '" aria-selected="false" data-s="' + esc(o.s) + '"' + (o.ok ? '' : ' aria-disabled="true" class="rxc-off"') + '>' +
            (o.via ? '<strong>' + esc(o.via) + '</strong> <span>→ ' + esc(o.lab) + '</span>' : '<strong>' + esc(o.lab) + '</strong>') +
            (o.ok ? '' : ' <em>not covered yet</em>') + '</li>';
        }).join('');
        list.hidden = false; input.setAttribute('aria-expanded', 'true'); act = -1;
      });
    }
    function pick(li) {
      if (!li || li.getAttribute('aria-disabled')) return;
      var s = li.getAttribute('data-s'); if (mode === 'rx') addRx(s); else addCur(s);
      input.value = ''; close(); input.focus();
    }
    input.addEventListener('input', paint);
    input.addEventListener('focus', function () { loadIdx(); });
    input.addEventListener('keydown', function (e) {
      var o = list.querySelectorAll('[role=option]');
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        if (!o.length) return; e.preventDefault(); act = (act + (e.key === 'ArrowDown' ? 1 : -1) + o.length) % o.length;
        Array.prototype.forEach.call(o, function (x, i) { x.setAttribute('aria-selected', i === act ? 'true' : 'false'); });
        input.setAttribute('aria-activedescendant', o[act].id);
      } else if (e.key === 'Enter') { e.preventDefault(); if (o.length) pick(o[Math.max(act, 0)]); }
      else if (e.key === 'Escape') close();
    });
    list.addEventListener('mousedown', function (e) { var li = e.target.closest('[role=option]'); if (li) { e.preventDefault(); pick(li); } });
    document.addEventListener('click', function (e) { if (!e.target.closest('.rxc-add')) close(); });
  }
  combo($('rxc-q'), $('rxc-sug'), 'rx');
  combo($('rxc-cq'), $('rxc-csug'), 'cur');

  function addRx(s) { if (!BY[s] || RX.indexOf(s) >= 0) return; RX.push(s); if (CUR.indexOf(s) >= 0) CUR.splice(CUR.indexOf(s), 1); loadIX(); update(); }
  function addCur(s) { if (CUR.indexOf(s) >= 0 || RX.indexOf(s) >= 0) return; CUR.push(s); loadIX(); update(); }
  root.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    if (b.hasAttribute('data-add')) { addRx(b.getAttribute('data-add')); }
    else if (b.hasAttribute('data-rmrx')) { var s = b.getAttribute('data-rmrx'); RX.splice(RX.indexOf(s), 1); delete DOSE[s]; update(); }
    else if (b.hasAttribute('data-rmcur')) { var c = b.getAttribute('data-rmcur'); CUR.splice(CUR.indexOf(c), 1); update(); }
  });
  root.addEventListener('input', function (e) {
    if (e.target.matches('.rxc-dose')) { DOSE[e.target.getAttribute('data-s')] = e.target.value; paintOut(); return; }
    if (e.target.closest('#rxc-form')) update();
  });
  root.addEventListener('change', function (e) { if (e.target.closest('#rxc-form') && !e.target.matches('.rxc-dose')) update(); });

  /* kidney function */
  function num(id) { var v = parseFloat(($(id) || {}).value); return isFinite(v) ? v : null; }
  function kidney() {
    var scr = num('rxc-scr'), age = num('rxc-age'), sex = $('rxc-sex').value, wt = num('rxc-wt'), ht = num('rxc-ht');
    if (scr != null && $('rxc-scru').value === 'umol') scr = scr / 88.4;
    var k = { scr: scr, age: age, sex: sex, wt: wt, ht: ht, notes: [] };
    if (scr && scr > 0 && age && age >= 18 && sex) {
      var f = sex === 'f', ka = f ? 0.7 : 0.9, al = f ? -0.241 : -0.302, x = scr / ka;
      k.egfrCalc = 142 * Math.pow(Math.min(x, 1), al) * Math.pow(Math.max(x, 1), -1.2) * Math.pow(0.9938, age) * (f ? 1.012 : 1);
    }
    if (ht && ht >= 152.4 && sex) { var inch = ht / 2.54; k.ibw = (sex === 'f' ? 45.5 : 50) + 2.3 * (inch - 60); }
    if (k.ibw && wt && wt > k.ibw) k.adj = k.ibw + 0.4 * (wt - k.ibw);
    if (ht && wt) { k.bsa = 0.007184 * Math.pow(wt, 0.425) * Math.pow(ht, 0.725); if (k.egfrCalc) k.egfrAbs = k.egfrCalc * k.bsa / 1.73; }
    var use = $('rxc-wuse').value, w = use === 'ibw' ? k.ibw : use === 'adj' ? (k.adj || (k.ibw && wt ? Math.min(wt, k.ibw) : null)) : wt;
    if (use !== 'actual' && !k.ibw) k.notes.push('Ideal and adjusted body weight need height (152 cm or more) and sex; actual weight used.');
    if (use !== 'actual' && !k.ibw) w = wt;
    k.wUsed = use !== 'actual' && k.ibw ? use : 'actual';
    if (scr && scr > 0 && age && age >= 18 && sex && w) k.crclCalc = (140 - age) * w * (sex === 'f' ? 0.85 : 1) / (72 * scr);
    var ei = num('rxc-egfr-in'), ci = num('rxc-crcl-in');
    k.egfr = ei != null ? ei : k.egfrCalc; k.egfrTyped = ei != null;
    k.crcl = ci != null ? ci : k.crclCalc; k.crclTyped = ci != null;
    if (age != null && age < 18) k.notes.push('Rx Check covers adults (18 years and older); the equations and doses here do not apply to children.');
    return k;
  }
  function bandOf(v) { if (v == null) return null; var r = Math.round(v); return r >= 60 ? 'ge60' : r >= 30 ? '30_59' : r >= 15 ? '15_29' : 'lt15'; }
  function r0(v) { return v == null ? '–' : String(Math.round(v)); }
  function paintKf(k) {
    var h = '';
    if (k.egfr != null || k.crcl != null) {
      h += '<div class="rxc-kfv"><span><b>' + r0(k.egfr) + '</b> eGFR, mL/min/1.73 m²<small>' + (k.egfrTyped ? 'typed' : 'CKD-EPI 2021') + '</small></span>' +
        '<span><b>' + r0(k.crcl) + '</b> CrCl, mL/min<small>' + (k.crclTyped ? 'typed' : 'Cockcroft–Gault, ' + (k.wUsed === 'ibw' ? 'ideal' : k.wUsed === 'adj' ? 'adjusted' : 'actual') + ' weight') + '</small></span>' +
        (k.egfrAbs ? '<span><b>' + r0(k.egfrAbs) + '</b> eGFR, mL/min<small>not indexed (BSA ' + k.bsa.toFixed(2) + ' m²)</small></span>' : '') + '</div>';
      if (k.ibw) h += '<p class="rxc-hint">Ideal body weight ' + k.ibw.toFixed(1) + ' kg' + (k.adj ? ', adjusted ' + k.adj.toFixed(1) + ' kg' : '') + ' (Devine).</p>';
    } else h += '<p class="rxc-hint">Enter creatinine, age, sex and weight (or type eGFR / CrCl) to calculate.</p>';
    k.notes.forEach(function (n) { h += '<p class="rxc-warn">' + esc(n) + '</p>'; });
    $('rxc-kf').innerHTML = h;
  }

  var LV = { none: ['Usual dose', 'l-none'], adjust: ['Adjust', 'l-adjust'], avoid: ['Avoid', 'l-avoid'], nodata: ['No data', 'l-nodata'] };
  var MODN = { hd: 'Hemodialysis', pd: 'Peritoneal dialysis', crrt: 'CRRT' };
  var BANDN = { ge60: '60 or more', '30_59': '30 to 59', '15_29': '15 to 29', lt15: 'below 15' };
  var RENALCLS = ['kraise', 'ksupp', 'ksparing', 'mra', 'ace', 'arb', 'aliskiren', 'nsaid', 'diuretic', 'loop', 'thiazide', 'nephrotoxic', 'aminoglycoside', 'contrast'];
  var RENALTXT = /kidney|renal|potassium|hyperkal|creatinine|nephro|lactic/i;
  var GR = { ci: ['Contraindicated', 'g-ci', 4], avoid: ['Avoid', 'g-avoid', 3], adjust: ['Adjust or monitor', 'g-adjust', 2], minor: ['Minor', 'g-minor', 1] };

  function verdict(d, k, m) {
    if (m === 'hd' || m === 'pd' || m === 'crrt') {
      var c = d[m];
      return c ? { l: c.l, sh: c.sh, t: c.t, where: MODN[m], basis: null } : { l: 'nodata', sh: 'No reviewed entry', t: 'No reviewed dosing for ' + MODN[m] + ' in this drug\'s kidney dosing. Check the label and seek specialist input.', where: MODN[m] };
    }
    var want = d.basis, v = want === 'crcl' ? k.crcl : k.egfr, used = want, fb = false;
    if (v == null) { v = want === 'crcl' ? k.egfr : k.crcl; used = want === 'crcl' ? 'egfr' : 'crcl'; fb = v != null; }
    var b = bandOf(v); if (!b) return null;
    var x = d.b[b], tt = x.t, sh = x.sh, order = ['ge60', '30_59', '15_29', 'lt15'];
    /* "As above" in a band refers to the band before it in the monograph table: show that band's text with it */
    var i = order.indexOf(b), cur = x;
    while (/^as above/i.test(cur.t) && i > 0) { i--; var p = d.b[order[i]]; tt += ' ' + p.r + ': ' + p.t; if (/^as above/i.test(sh) && !/^as above/i.test(p.sh)) sh = 'As for ' + p.r.replace(/\s*\(.*\)$/, '') + ': ' + p.sh; cur = p; }
    return { l: x.l, sh: sh, t: tt, where: x.r, basis: used, val: v, fb: fb };
  }

  function rowHits(A, B) {
    var ga = IX.g[A], gb = IX.g[B], hits = []; if (!ga || !gb) return hits;
    (ga.ow || []).forEach(function (o) {
      (IX.byOwner[o] || []).forEach(function (i) {
        var r = IX.rows[i]; if (r[7]) return;
        var hm = (r[5] || []).filter(function (x) { return (gb.m || []).indexOf(x) >= 0; }), hc = (r[6] || []).filter(function (x) { return (gb.c || []).indexOf(x) >= 0; });
        if ((r[6] || []).indexOf('alloral') >= 0 && gb.o) hc.push('alloral');
        if (hm.length || hc.length) hits.push({ i: i, a: A, b: B, c: hc, m: hm });
      });
    });
    return hits;
  }
  function cls(s, c) { return !!(IX && IX.g && IX.g[s] && (IX.g[s].c || []).indexOf(c) >= 0); }

  var LAST = null;
  function update() {
    var k = kidney(); paintKf(k);
    var m = (root.querySelector('input[name=rxc-mod]:checked') || {}).value || 'none';
    LAST = { k: k, m: m, aki: $('rxc-aki').checked, kp: num('rxc-k'), preg: $('rxc-preg').checked };
    paintLists(); paintOut();
  }
  function paintLists() {
    $('rxc-rx').innerHTML = RX.map(function (s) {
      return '<div class="rxc-rxi"><span class="rxc-rxn">' + esc(name(s)) + '</span><label class="rxc-dl"><span class="dd-hidden">Intended dose and frequency for ' + esc(name(s)) + '</span>' +
        '<input class="rxc-dose" data-s="' + esc(s) + '" type="text" placeholder="Intended dose & frequency (optional)" value="' + esc(DOSE[s] || '') + '"></label>' +
        '<button type="button" class="rxc-x" data-rmrx="' + esc(s) + '" aria-label="Remove ' + esc(name(s)) + '">✕</button></div>';
    }).join('');
    $('rxc-cur').innerHTML = CUR.map(function (s) { return '<span class="rxc-chip">' + esc(name(s)) + '<button type="button" class="rxc-x" data-rmcur="' + esc(s) + '" aria-label="Remove ' + esc(name(s)) + '">✕</button></span>'; }).join('');
    Array.prototype.forEach.call(document.querySelectorAll('#rxc-browse [data-add]'), function (b) { var on = RX.indexOf(b.getAttribute('data-add')) >= 0; b.disabled = on; b.textContent = (on ? '✓ ' : '+ ') + name(b.getAttribute('data-add')); });
  }

  function paintOut() {
    var out = $('rxc-out'); if (!DATA || !LAST) return;
    var k = LAST.k, m = LAST.m, dial = m === 'hd' || m === 'pd' || m === 'crrt';
    if (!RX.length) { out.innerHTML = '<p class="rxc-empty">Add at least one drug to prescribe' + (dial || k.egfr != null || k.crcl != null ? '' : ', and kidney function,') + ' to see the check.</p>'; return; }
    if (!dial && k.egfr == null && k.crcl == null) { out.innerHTML = '<p class="rxc-empty">Add kidney function (creatinine, age, sex and weight, or a typed eGFR or CrCl), or choose a dialysis setting, to see the check.</p>'; return; }
    var h = '', txt = [];
    var setting = m === 'none' ? 'No dialysis' : m === 'tx' ? 'Kidney transplant' : MODN[m];
    var kfLine = (k.egfr != null ? 'eGFR ' + r0(k.egfr) + ' mL/min/1.73 m²' : '') + (k.crcl != null ? (k.egfr != null ? ' · ' : '') + 'CrCl ' + r0(k.crcl) + ' mL/min' : '');
    h += '<div class="rxc-sum"><h2>Rx Check summary</h2><p>' + esc(setting) + (kfLine && !dial ? ' · ' + esc(kfLine) : '') + (LAST.aki ? ' · <strong>AKI / changing creatinine</strong>' : '') + (LAST.kp != null ? ' · K⁺ ' + LAST.kp + ' mmol/L' : '') +
      ' · <span class="rxc-date">' + new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }) + '</span></p>';
    txt.push('Rx Check summary (renalcarematters.com/drugs/rx-check)', setting + (kfLine && !dial ? ' | ' + kfLine : '') + (LAST.aki ? ' | AKI / changing creatinine' : '') + (LAST.kp != null ? ' | K+ ' + LAST.kp : ''));
    var rows = '';
    RX.forEach(function (s) { var d = BY[s], v = verdict(d, k, m); var lv = v ? LV[v.l] : LV.nodata;
      rows += '<tr><th scope="row"><a href="#rxc-d-' + esc(s) + '">' + esc(d.n) + '</a>' + (DOSE[s] ? '<small>' + esc(DOSE[s]) + '</small>' : '') + '</th><td><span class="rxc-tl ' + lv[1] + '">' + lv[0] + '</span></td><td>' + esc(v ? v.sh : '') + '</td></tr>';
      txt.push('- ' + d.n + (DOSE[s] ? ' (' + DOSE[s] + ')' : '') + ': ' + lv[0].toUpperCase() + (v ? ' — ' + v.sh + ' [' + v.where + ']' : ''));
    });
    h += '<table class="rxc-sumt"><thead><tr><th scope="col">Drug</th><th scope="col">Result</th><th scope="col">Reviewed kidney dosing</th></tr></thead><tbody>' + rows + '</tbody></table></div>';

    /* setting-wide alerts */
    var al = [];
    if (LAST.aki) al.push('<li class="rxc-a-warn"><strong>Not steady state.</strong> Creatinine-based eGFR and CrCl assume stable creatinine; in acute kidney injury they can overestimate function while creatinine is rising. KDIGO 2024 (Practice Point 4.2.5) advises considering and adapting drug dosing in this setting. Recheck as kidney function changes.</li>');
    if (m === 'tx') al.push('<li><strong>Transplant.</strong> Doses below use the eGFR or CrCl bands. Check every new drug against the calcineurin inhibitor or mTOR inhibitor and its levels; interactions with tacrolimus are listed first.</li>');
    if (m === 'crrt') al.push('<li><strong>CRRT.</strong> Drug removal depends on the effluent rate and filter; the lines below state the conditions their sources studied.</li>');
    if (k.egfr != null && k.crcl != null && !dial) { var be = bandOf(k.egfr), bc = bandOf(k.crcl); if (be !== bc) al.push('<li><strong>eGFR and CrCl fall in different bands</strong> (eGFR ' + BANDN[be] + ', CrCl ' + BANDN[bc] + '). Each drug below uses the measure its label uses; see <a href="#rxc-about">Which number to use</a>.</li>'); }
    if (LAST.preg) al.push('<li><strong>Pregnancy or breastfeeding.</strong> Rx Check does not grade pregnancy or lactation safety. Open each drug\'s monograph pregnancy section (linked below).</li>');
    if (al.length) h += '<ul class="rxc-alerts">' + al.join('') + '</ul>';

    /* combination checks */
    var all = RX.concat(CUR), ck = [];
    if (IX && IX.g) {
      var kr = all.filter(function (s) { return cls(s, 'kraise'); });
      if (kr.length > 1 || (kr.length && LAST.kp != null)) ck.push('<li class="rxc-a-k"><strong>Potassium:</strong> ' + kr.length + ' medicine' + (kr.length > 1 ? 's' : '') + ' that raise potassium (' + kr.map(name).map(esc).join(', ') + ')' + (LAST.kp != null ? ', with serum potassium ' + esc(LAST.kp) + ' mmol/L' : '') + '. See the graded interactions and each drug\'s monitoring below.</li>');
      var ns = all.filter(function (s) { return cls(s, 'nsaid'); }), ra = all.filter(function (s) { return cls(s, 'ace') || cls(s, 'arb'); }), di = all.filter(function (s) { return cls(s, 'diuretic'); });
      if (ns.length && ra.length && di.length) ck.push('<li class="rxc-a-warn"><strong>"Triple whammy":</strong> an NSAID (' + ns.map(name).map(esc).join(', ') + '), an ACE inhibitor or ARB (' + ra.map(name).map(esc).join(', ') + ') and a diuretic (' + di.map(name).map(esc).join(', ') + ') together.</li>');
      var nx = all.filter(function (s) { return IX.nx && IX.nx[s]; });
      if (nx.length > 1) ck.push('<li><strong>' + nx.length + ' medicines with a kidney injury warning:</strong> ' + nx.map(function (s) { return esc(name(s)) + ' <small>(' + IX.nx[s].map(function (x) { return esc((IX.nxl || {})[x] || x); }).join(', ') + ')</small>'; }).join('; ') + '. Monitor serum creatinine.</li>');
      var dup = {}; all.forEach(function (s) { ((IX.g[s] || {}).m || []).forEach(function (x) { (dup[x] = dup[x] || []).push(s); }); });
      Object.keys(dup).forEach(function (x) { if (dup[x].length > 1) ck.push('<li><strong>Same ingredient twice:</strong> ' + esc(x.replace(/-/g, ' ')) + ' (' + dup[x].map(name).map(esc).join(', ') + '). Check the total daily dose.</li>'); });
    }
    if (ck.length) h += '<section class="rxc-card rxc-combo"><h2>Kidney-relevant combinations</h2><ul>' + ck.join('') + '</ul></section>';

    /* per-drug cards */
    RX.forEach(function (s) {
      var d = BY[s], v = verdict(d, k, m), lv = v ? LV[v.l] : LV.nodata;
      h += '<article class="rxc-drug ' + lv[1] + '" id="rxc-d-' + esc(s) + '"><header><span class="rxc-light" aria-hidden="true"><i></i><i></i><i></i></span><div><h3>' + esc(d.n) + (DOSE[s] ? ' <small>' + esc(DOSE[s]) + '</small>' : '') + '</h3>' +
        '<p><span class="rxc-tl ' + lv[1] + '">' + lv[0] + '</span> ' + esc(v ? v.sh : '') + '</p></div></header>';
      if (v) {
        var bl = v.basis ? (v.basis === 'crcl' ? 'CrCl ' : 'eGFR ') + r0(v.val) + (v.fb ? ' (the label uses ' + (d.basis === 'crcl' ? 'CrCl' : 'eGFR') + '; add weight or type it for a matching number)' : '') : '';
        h += '<div class="rxc-dose-box"><p class="rxc-where">' + esc(v.where) + (bl ? ' · <span>' + esc(bl) + '</span>' : '') + '</p><p>' + esc(v.t) + '</p></div>';
      }
      if (!dial && (d.hd || d.pd)) { var tl = ''; if (d.hd) tl += '<li><strong>Hemodialysis:</strong> ' + esc(d.hd.t) + '</li>'; if (d.pd) tl += '<li><strong>Peritoneal dialysis:</strong> ' + esc(d.pd.t) + '</li>'; if (d.crrt) tl += '<li><strong>CRRT:</strong> ' + esc(d.crrt.t) + '</li>'; h += '<details class="rxc-more"><summary>If the patient is on dialysis or CRRT</summary><ul>' + tl + '</ul></details>'; }
      h += '<dl class="rxc-facts">' + (d.dz ? '<dt>Dialyzable</dt><dd>' + esc(d.dz) + '</dd>' : '') + (d.mon ? '<dt>Monitoring</dt><dd>' + esc(d.mon) + '</dd>' : '') + (d.bn ? '<dt>Kidney measure in the label</dt><dd>' + esc(d.bn) + '</dd>' : '');
      if (IX && IX.nx && IX.nx[s]) h += '<dt>Kidney injury warning</dt><dd>' + IX.nx[s].map(function (x) { return esc((IX.nxl || {})[x] || x); }).join(', ') + ' (<a href="/drugs/' + esc(s) + '#kidney-injury">US label quote</a>)</dd>';
      h += '</dl>';
      /* interactions for this drug */
      if (IX && IX.g) {
        var hits = [], seen = {};
        all.forEach(function (B) { if (B === s) return; rowHits(s, B).concat(rowHits(B, s)).forEach(function (x) { var r = IX.rows[x.i], key = r[0] + r[2] + r[3]; if (seen[key]) return; seen[key] = 1; x.other = B; hits.push(x); }); });
        hits.forEach(function (x) { var r = IX.rows[x.i]; x.ren = (r[6] || []).some(function (c) { return RENALCLS.indexOf(c) >= 0; }) || RENALTXT.test(r[3] + ' ' + r[4]) || (m === 'tx' && (x.a === 'tacrolimus' || x.b === 'tacrolimus')); x.g = (GR[r[1]] || GR.adjust)[2]; });
        hits.sort(function (a, b) { return (b.ren - a.ren) || (b.g - a.g); });
        if (hits.length) h += '<div class="rxc-ix"><h4>Interactions with this list (' + hits.length + ')</h4><ul>' + hits.map(function (x) {
          var r = IX.rows[x.i], g = GR[r[1]] || GR.adjust;
          return '<li><span class="rxc-g ' + g[1] + '">' + g[0] + '</span>' + (x.ren ? ' <span class="rxc-kid">kidney-relevant</span>' : '') + ' <strong>' + esc(name(x.other)) + '</strong>: ' + esc(r[3]) + ' <em>' + esc(r[4]) + '</em> <small>From the <a href="/drugs/' + esc(r[0]) + '#interactions">' + esc(name(r[0])) + '</a> monograph (' + esc(r[2]) + ').</small></li>';
        }).join('') + '</ul></div>';
        else if (all.length > 1) h += '<p class="rxc-hint">No interaction with the other medicines here in the reviewed lists. No result does not mean no interaction.</p>';
      } else if (all.length > 1) h += '<p class="rxc-hint">' + (IX && IX.failed ? 'Interaction data could not load.' : 'Loading interactions…') + '</p>';
      h += '<p class="rxc-links"><a href="/drugs/' + esc(s) + '#kidney-dosing">Full monograph</a>' + (LAST.preg ? ' · <a href="/drugs/' + esc(s) + '#pregnancy">Pregnancy &amp; lactation</a>' : '') +
        d.calc.map(function (c) { return ' · <a href="' + esc(c[0]) + '">' + esc(c[1]) + ' calculator</a>'; }).join('') +
        (d.g.length ? ' · Patient guides: ' + d.g.map(function (g) { return '<a href="' + esc(g[1]) + '">' + esc(g[0]) + '</a>'; }).join(', ') : '') + '</p>';
      h += '<details class="rxc-src"><summary>Sources · reviewed ' + esc(fmtDate(d.rv)) + '</summary><ol>' + d.src.map(function (x) { return '<li>' + esc(x.c) + (x.u ? ' <a href="' + esc(x.u) + '" rel="noopener" target="_blank">Link</a>' : '') + '</li>'; }).join('') + '</ol><p>Reviewed by ' + esc(d.by) + '.</p></details></article>';
    });
    var curOnly = CUR.filter(function (s) { return !BY[s]; });
    if (curOnly.length) h += '<p class="rxc-hint">Current medicines are checked for interactions only. For their kidney dosing, open them in the <a href="/drugs/interactions?d=' + all.map(encodeURIComponent).join(',') + '">Interaction Analyzer</a>.</p>';
    h += '<p class="rxc-foot">Decision support, not a substitute for clinical judgment. Confirm against the full prescribing information. Kidney dosing reviewed ' + esc(fmtDate(DATA.oldest)) + ' to ' + esc(fmtDate(DATA.reviewed)) + '.</p>';
    txt.push('', 'Decision support, not a substitute for clinical judgment. Confirm against the full prescribing information.');
    out.innerHTML = h; out.setAttribute('data-text', txt.join('\n'));
  }
  function fmtDate(s) { var p = String(s || '').split('-'); if (p.length !== 3) return s; return new Date(+p[0], +p[1] - 1, +p[2]).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }); }

  /* ───────── start from a prescription: paste, PDF or photo (OCR by med-scheduler-import.js), samples ─────────
     Everything stays in this page's memory. Only fields that are still empty are filled; the reader checks them. */
  var SAMPLES = {
    ckd: 'Sample patient (fictional)\nAge/Sex: 68 / M\nWeight: 62 kg   Height: 165 cm\nCreatinine: 1.8 mg/dL\n\nRx\n1. Metformin 500 mg tablet, 1 tab BID with meals\n2. Neurontin 300 mg capsule, 1 cap at bedtime\n3. Losartan 50 mg tablet, 1 tab OD\n4. Spironolactone 25 mg tablet, 1 tab OD\n5. Ibuprofen 400 mg tablet, 1 tab TID PRN for pain\n6. Furosemide 40 mg tablet, 1 tab OD',
    hd: 'Sample patient (fictional)\nAge/Sex: 59 / F\nWeight: 55 kg\nOn hemodialysis, Mon-Wed-Fri\n\nRx\n1. Gabapentin 100 mg capsule, 1 cap after each HD\n2. Enoxaparin 40 mg SC once daily\n3. Allopurinol 100 mg tablet, 1 tab OD\n4. Famotidine 20 mg tablet, 1 tab OD\n5. Sevelamer 800 mg tablet, 1 tab TID with meals\n6. Amlodipine 10 mg tablet, 1 tab OD',
    tx: 'Sample patient (fictional), kidney transplant recipient\nAge/Sex: 45 / M\nWeight: 70 kg   Height: 172 cm\nCreatinine: 1.4 mg/dL   Potassium: 5.2 mmol/L\n\nRx\n1. Clarithromycin 500 mg tablet, 1 tab BID for 7 days\n2. Valganciclovir 450 mg tablet, 1 tab OD\n3. Tacrolimus 1 mg capsule, 2 caps BID\n4. Mycophenolate mofetil 500 mg tablet, 2 tabs BID\n5. Prednisone 5 mg tablet, 1 tab OD'
  };
  var ALIAS = { 'co trimoxazole': 'sulfamethoxazole-trimethoprim', 'cotrimoxazole': 'sulfamethoxazole-trimethoprim', 'tmp smx': 'sulfamethoxazole-trimethoprim', 'smx tmp': 'sulfamethoxazole-trimethoprim', 'kcl': 'potassium-chloride', 'pip tazo': 'piperacillin-tazobactam', 'mmf': 'mycophenolate-mofetil', 'tenofovir': 'tenofovir-disoproxil', 'tdf': 'tenofovir-disoproxil', 'hctz': 'hydrochlorothiazide', 'alendronate': 'alendronic-acid', 'sacubitril': 'sacubitril-valsartan' };
  var STOPW = /^(tab|tabs|tablet|tablets|cap|caps|capsule|capsules|daily|once|twice|with|after|before|meals|meal|bedtime|night|morning|noon|pain|fever|sachet|syrup|drops|cream|oral|take|give|dose|hours|days|week|weeks|each|days|patient|sample|weight|height|creatinine|sex|male|female|date|name|address|disp|refills|sig)$/;
  var TERMS = null;
  function terms() {
    if (TERMS) return Promise.resolve(TERMS);
    return loadIdx().then(function (idx) {
      var t = [], seen = {};
      function add(term, s, brand) { term = nrm(term); if (term.length < 3 || STOPW.test(term) || seen[term]) return; if (brand && (term.length < 4 || !/[a-z]{4}/.test(term))) return; seen[term] = 1; t.push({ t: term, s: s, b: brand ? 1 : 0 }); }
      DATA.drugs.forEach(function (d) { add(d.n, d.s); });
      idx.forEach(function (d) { idxBy[d.s] = d; add(d.n, d.s); });
      Object.keys(ALIAS).forEach(function (a) { if (BY[ALIAS[a]] || idxBy[ALIAS[a]]) add(a, ALIAS[a]); });
      idx.forEach(function (d) { (d.b || []).forEach(function (b) { add(b, d.s, 1); }); });
      t.sort(function (a, b) { return b.t.length - a.t.length; });
      return (TERMS = t);
    });
  }
  var NOTMED = /^\s*(pt\b|mr\.?\s|mrs\.?\s|ms\.?\s|age|sex|name|patient|sample|weight|wt\b|height|ht\b|creatinine|crea\b|s\.?\s*cr|scr\b|egfr|crcl|k\+?\s*[:=]|potassium\s*[:=]|serum|date|diagnosis|dx\b|address|lic|ptr|s2|on (hemo|peritoneal)|rx\s*$|signature|prescriber|clinic)/i;
  function setIf(id, v, label, filled) { var el = $(id); if (el && v != null && isFinite(v) && el.value === '') { el.value = String(v); filled.push(label); } }
  function readPatient(txt, filled) {
    var m, num1 = function (x) { return parseFloat(String(x).replace(',', '.')); };
    if ((m = txt.match(/\bage\s*(?:\/\s*sex)?\s*[:\-]?\s*(\d{2,3})\b/i) || txt.match(/\b(\d{2,3})\s*(?:y\/?o\b|yrs?\b|years?\s+old)/i))) { var a = +m[1]; if (a >= 18 && a <= 120) setIf('rxc-age', a, 'age ' + a, filled); }
    if (!$('rxc-sex').value && ((m = txt.match(/\bage\s*\/\s*sex\s*[:\-]?\s*\d{2,3}\s*\/\s*(m|f|male|female)\b/i)) || (m = txt.match(/\bsex\s*[:\-]\s*(m|f|male|female)\b/i)) || (m = txt.match(/\b(male|female)\b/i)))) {
      var sx = m[1].charAt(0).toLowerCase(); $('rxc-sex').value = sx; filled.push(sx === 'f' ? 'female' : 'male');
    }
    if ((m = txt.match(/\b(?:weight|wt|bw)\.?\s*[:\-=]?\s*(\d{2,3}(?:[.,]\d)?)\s*(kgs?|lbs?)?\b/i))) { var w = num1(m[1]); if (/lb/i.test(m[2] || '')) w = Math.round(w * 0.4536 * 10) / 10; if (w >= 20 && w <= 350) setIf('rxc-wt', w, 'weight ' + w + ' kg', filled); }
    if ((m = txt.match(/\b(?:height|ht)\.?\s*[:\-=]?\s*(\d{3}(?:[.,]\d)?)\s*cm\b/i))) { var hgt = num1(m[1]); if (hgt >= 100 && hgt <= 230) setIf('rxc-ht', hgt, 'height ' + hgt + ' cm', filled); }
    var scrFound = false;
    if ((m = txt.match(/\b(?:serum\s+)?(?:creatinine|crea|s\.?\s*cr|scr)\b\.?\s*[:\-=]?\s*(\d+(?:[.,]\d+)?)\s*(mg\s*\/\s*dl|[uµμ]mol\s*\/\s*l)?/i))) {
      var c = num1(m[1]), um = /mol/i.test(m[2] || '') || (!m[2] && c > 20);
      if (c > 0 && $('rxc-scr').value === '') { $('rxc-scr').value = String(c); $('rxc-scru').value = um ? 'umol' : 'mg'; filled.push('creatinine ' + c + (um ? ' µmol/L' : ' mg/dL')); scrFound = true; }
    }
    if (!scrFound && !$('rxc-scr').value && (m = txt.match(/\begfr\b[^0-9\n]{0,20}(\d{1,3}(?:[.,]\d)?)/i))) { var e = num1(m[1]); if (e >= 0 && e <= 200) { setIf('rxc-egfr-in', e, 'eGFR ' + e, filled); $('rxc-egfr-in').closest('details').open = true; } }
    if (!scrFound && !$('rxc-scr').value && (m = txt.match(/\bcrcl\b[^0-9\n]{0,20}(\d{1,3}(?:[.,]\d)?)/i))) { var cc = num1(m[1]); if (cc >= 0 && cc <= 250) { setIf('rxc-crcl-in', cc, 'CrCl ' + cc, filled); $('rxc-crcl-in').closest('details').open = true; } }
    if ((m = txt.match(/\b(?:serum\s+)?(?:potassium|k\+?)\s*[:\-=]?\s*(\d(?:[.,]\d)?)\s*(?:mmol|meq|mEq)/i) || txt.match(/\bpotassium\s*[:=]\s*(\d(?:[.,]\d)?)\b/i))) { var kp = num1(m[1]); if (kp >= 1.5 && kp <= 9) setIf('rxc-k', kp, 'potassium ' + kp + ' mmol/L', filled); }
    var cur = (root.querySelector('input[name=rxc-mod]:checked') || {}).value || 'none', mod = '';
    if (/transplant/i.test(txt)) mod = 'tx';
    else if (/\b(hemodialysis|haemodialysis|on HD|post[- ]?HD|after (?:each )?HD|HD days?|maintenance HD)\b/i.test(txt)) mod = 'hd';
    else if (/peritoneal dialysis|\bCAPD\b|\bAPD\b/i.test(txt)) mod = 'pd';
    else if (/\b(CRRT|CVVHD?F?|CVVH)\b/i.test(txt)) mod = 'crrt';
    if (mod && cur === 'none') { var r = root.querySelector('input[name=rxc-mod][value=' + mod + ']'); if (r) { r.checked = true; filled.push({ tx: 'kidney transplant', hd: 'hemodialysis', pd: 'peritoneal dialysis', crrt: 'CRRT' }[mod]); } }
  }
  function nameRe(term) { return new RegExp(term.split(' ').map(function (w) { return w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }).join('[^a-z0-9]+'), 'i'); }
  function readRx() {
    var box = $('dd-ix-ta'), msg = $('rxc-import-msg'), txt = box.value;
    if (!txt.trim()) { msg.innerHTML = '<p class="rxc-warn">Paste or import a prescription first.</p>'; return; }
    if (!DATA) { msg.innerHTML = '<p class="rxc-hint">Rx Check is still loading. Try again in a moment.</p>'; return; }
    msg.innerHTML = '<p class="rxc-hint">Reading…</p>';
    terms().then(function (T) {
      var filled = []; readPatient(txt, filled);
      var toCur = $('rxc-import-cur').checked, addedRx = [], addedCur = [], missed = [];
      txt.split(/\n|;|(?=\s\d{1,2}[.)]\s+[A-Za-z])/).forEach(function (raw) {
        var line = raw.replace(/^\s*(?:[-–•*#]|\d{1,2}[.)])\s*/, '').trim();
        if (!line || !/[a-z]{3}/i.test(line) || NOTMED.test(line)) return;
        var nl = ' ' + nrm(line) + ' ', hit = null;
        for (var i = 0; i < T.length; i++) if (nl.indexOf(' ' + T[i].t + ' ') >= 0) { hit = T[i]; break; }
        if (!hit) { if (!/\b(y\/o|age|sex|wt|weight|crea|creatinine|egfr|crcl)\b/i.test(line) && /\d/.test(line) && /\b(mg|mcg|g|ml|units?|iu|tabs?|caps?|tablet|capsule)\b/i.test(line)) missed.push(line); return; }
        var rest = line.replace(nameRe(hit.t), ' ').replace(/\s+/g, ' ').replace(/^[\s,;:\-–]+|[\s,;:\-–]+$/g, '');
        var dose = rest + (hit.b ? (rest ? ' ' : '') + '(as ' + line.match(nameRe(hit.t))[0] + ')' : '');
        var s = hit.s;
        if (!toCur && BY[s]) { if (RX.indexOf(s) < 0) { RX.push(s); addedRx.push(s); } if (dose && !DOSE[s]) DOSE[s] = dose; var ci = CUR.indexOf(s); if (ci >= 0) CUR.splice(ci, 1); }
        else if (RX.indexOf(s) < 0 && CUR.indexOf(s) < 0) { CUR.push(s); addedCur.push(s); }
      });
      if (addedRx.length || addedCur.length) loadIX();
      update();
      var h = '';
      var n = addedRx.length + addedCur.length;
      h += '<p><strong>' + (n ? 'Found ' + n + ' medicine' + (n > 1 ? 's' : '') + '.' : 'No new medicines found.') + '</strong>' + (filled.length ? ' Filled in: ' + esc(filled.join(', ')) + '.' : '') + '</p>';
      if (addedRx.length) h += '<p>Added to <a href="#rxc-rx">Drugs to prescribe</a>: ' + addedRx.map(name).map(esc).join(', ') + '.</p>';
      if (addedCur.length) h += '<p>Added to <a href="#rxc-cur">Current medicines</a>' + (toCur ? '' : ' (Rx Check has no reviewed kidney dosing for these yet, so they are checked for interactions only)') + ': ' + addedCur.map(name).map(esc).join(', ') + '.</p>';
      if (missed.length) h += '<p class="rxc-warn">Not recognized, add by hand if needed: ' + missed.slice(0, 8).map(esc).join('; ') + (missed.length > 8 ? '; …' : '') + '</p>';
      h += '<p class="rxc-hint">Check every medicine, dose and value against the original prescription.</p>';
      msg.innerHTML = h;
      if (RX.length) msg.insertAdjacentHTML('beforeend', '<p><a class="rxc-btn rxc-see" href="#rxc-out">See the check</a></p>');
    });
  }
  $('dd-ix-parse').addEventListener('click', readRx);
  Array.prototype.forEach.call(document.querySelectorAll('.rxc-sample'), function (b) {
    b.addEventListener('click', function () {
      RX = []; CUR = []; DOSE = {}; $('rxc-form').reset(); $('dd-ix-ta').value = SAMPLES[b.getAttribute('data-sample')] || ''; $('ms-import-status').textContent = '';
      Array.prototype.forEach.call(document.querySelectorAll('.rxc-direct'), function (d) { d.open = false; });
      update(); readRx();
    });
  });

  $('rxc-print').addEventListener('click', function () { window.print(); });
  $('rxc-copy').addEventListener('click', function () {
    var b = this, t = $('rxc-out').getAttribute('data-text') || '';
    if (!t) return;
    (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy summary text'; }, 1800); }, function () { window.prompt('Copy this summary', t); });
  });
  $('rxc-clear').addEventListener('click', function () { RX = []; CUR = []; DOSE = {}; $('rxc-form').reset(); $('dd-ix-ta').value = ''; $('rxc-import-msg').innerHTML = ''; $('ms-import-status').textContent = ''; update(); $('rxc-scr').focus(); });
  /* a drug can be preloaded from a link: /drugs/rx-check?d=metformin,apixaban (drug names only, never patient data) */
  try { var q = new URLSearchParams(location.search).get('d'); if (q) { var pre = q.split(',').filter(function (s) { return /^[a-z0-9-]+$/.test(s); }); var iv = setInterval(function () { if (DATA) { clearInterval(iv); pre.forEach(addRx); } }, 50); setTimeout(function () { clearInterval(iv); }, 8000); } } catch (e) { }
})();
