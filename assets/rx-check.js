/* Renal Rx Check: renal dose & safety before you prescribe (/drugs/rx-check), Dec 7 2026.
   Hero: dose heat map (real reviewed levels for eight drugs; a scan column steps through kidney-function bands).
   Tool: kidney function (CKD-EPI 2021, Cockcroft-Gault), setting, drugs to prescribe, current medicines -> per-drug
   traffic light with the reviewed kidney dosing text (verbatim from data/drugs/renal via rx-check-data.json) and
   graded interactions from the Interaction Analyzer data. Nothing is sent; only a list sent to the Med Scheduler is kept on the device, for up to 2 hours. Built by tools/drugdb/rx_check.py. */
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
  var DATA = null, BY = {}, IDX = null, IX = null, IXP = null, MAP = null, RX = [], CUR = [], DOSE = {}, DEC = {}, ADJ = {}, IXD = {}, HERB = [], SUP = null, SUPBY = {}, HB = {};
  function dataMap() { if (!MAP) MAP = fetch('/drugs/data-v.json').then(function (r) { return r.ok ? r.json() : {}; }).catch(function () { return {}; }); return MAP; }
  function getData(name) { return dataMap().then(function (m) { return fetch(m[name] || name); }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); }
  fetch(root.getAttribute('data-src')).then(function (r) { return r.json(); }).then(function (j) {
    DATA = j; j.drugs.forEach(function (d) { BY[d.s] = d; d.nn = nrm(d.n); });
    (j.herbs || []).forEach(function (h) { HB[h.id] = h; h.akn = [h.n].concat(h.aka).map(nrm); });
    browse(); update();
  }).catch(function () { $('rxc-out').innerHTML = '<p class="rxc-empty">Renal Rx Check data could not load. Check your connection and reload.</p>'; });
  function loadIdx() { if (!IDX) IDX = getData('/drugs/search-index.json').then(function (j) { return j.filter(function (d) { return d && d.s; }).map(function (d) { d.nn = nrm(d.n); idxBy[d.s] = d; return d; }); }).catch(function () { return []; }); return IDX; }
  function loadIX() {
    if (!IXP) IXP = getData('/drugs/interactions.json').then(function (j) {
      IX = j; IX.byOwner = {}; j.rows.forEach(function (r, i) { (IX.byOwner[r[0]] = IX.byOwner[r[0]] || []).push(i); }); update(); return j;
    }).catch(function () { IX = { failed: 1 }; update(); });
    return IXP;
  }
  function loadSup() { if (!SUP) SUP = getData('/drugs/supplements/search-index.json').then(function (j) { return j.filter(function (d) { return d && d.s; }).map(function (d) { d.nn = nrm(d.n); SUPBY[d.s] = d; return d; }); }).catch(function () { return []; }); return SUP; }
  /* herbs named in a text (a supplement's ingredient list), whole words only */
  function herbsIn(text) { var t = ' ' + nrm(text) + ' ', out = []; (DATA.herbs || []).forEach(function (h) { if (h.akn.some(function (a) { return a && t.indexOf(' ' + a + ' ') >= 0; })) out.push(h); }); return out; }
  function hName(it) { return it.charAt(0) === 'h' ? (HB[it.slice(2)] || {}).n || it : (SUPBY[it.slice(2)] || {}).n || it.slice(2).replace(/-/g, ' '); }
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
    function results(v, md) {
      md = md || mode;
      var t = nrm(v); if (t.length < 2) return Promise.resolve([]);
      /* one box for everything (Dr. Rivero, Dec 7 2026: "Can that not be in like one input interface?") */
      if (md === 'all') return Promise.all([results(v, 'rx'), results(v, 'herb').catch(function () { return []; })]).then(function (a) {
        var m = a[0].concat(a[1].map(function (o) { o.sc -= 6; return o; })); m.sort(function (x, y) { return y.sc - x.sc; }); return m.slice(0, 8); });
      function sc1(x) { return x === t ? 100 : x.indexOf(t) === 0 ? 90 : (' ' + x).indexOf(' ' + t) >= 0 ? 70 : 0; }
      function top(res) { res.sort(function (a, b) { return b.sc - a.sc; }); var out = [], k = {}; res.forEach(function (o) { var key = o.s + '|' + o.via; if (!k[key] && out.length < 8) { k[key] = 1; out.push(o); } }); return out; }
      if (md === 'herb') return loadSup().then(function (sup) {
        var res = [];
        (DATA.herbs || []).forEach(function (h) { var best = 0, via = ''; h.akn.forEach(function (a, i) { var x = sc1(a); if (x > best) { best = x; via = i ? h.aka[i - 1] : ''; } }); if (best) res.push({ s: 'h:' + h.id, lab: h.n, via: via, sc: best + 5, tag: 'herb or remedy' }); });
        sup.forEach(function (d) { var x = sc1(d.nn); if (!x) return; var nt = DATA.snotes && DATA.snotes[d.s]; res.push({ s: 's:' + d.s, lab: d.n, via: '', sc: x - 2 - d.n.length / 100 + (nt ? 3 : 0), tag: 'registered supplement' + (nt ? ' · kidney note' : '') }); });
        return top(res);
      });
      return loadIdx().then(function (idx) {
        idx.forEach(function (d) { idxBy[d.s] = d; });
        var res = [], seen = {};
        DATA && DATA.drugs.forEach(function (d) { var x = sc1(d.nn); if (x) { res.push({ s: d.s, lab: d.n, via: '', sc: x + 1, rev: 1 }); seen[d.s] = 1; } });
        idx.forEach(function (d) {
          var x = seen[d.s] ? 0 : sc1(d.nn), via = '';
          (d.b || []).forEach(function (b) { var bx = sc1(nrm(b)) - 5; if (bx > x) { x = bx; via = b; } });
          if (!x || (seen[d.s] && !via)) return;
          res.push({ s: d.s, lab: d.n, via: via, sc: x - d.n.length / 100 + (BY[d.s] ? 1 : 0), rev: !!BY[d.s] });
        });
        return top(res);
      });
    }
    function close() { list.hidden = true; input.setAttribute('aria-expanded', 'false'); act = -1; }
    function paint() {
      results(input.value).then(function (m) {
        if (!m.length) { list.innerHTML = nrm(input.value).length >= 2 ? '<li class="rxc-none">' + (mode === 'herb' ? 'Not found. Try another name, or the main ingredient.' : mode === 'all' ? 'Not found in the Drug Reference, the herbs list or the supplement registrations. Check the spelling, or try the generic name or main ingredient.' : 'Not in the Drug Reference. Check the spelling or try the generic name.') + '</li>' : ''; list.hidden = !list.innerHTML; input.setAttribute('aria-expanded', list.hidden ? 'false' : 'true'); return; }
        list.innerHTML = m.map(function (o, i) {
          return '<li role="option" id="' + list.id + '-o' + i + '" aria-selected="false" data-s="' + esc(o.s) + '">' +
            (o.via ? '<strong>' + esc(o.via) + '</strong> <span>→ ' + esc(o.lab) + '</span>' : '<strong>' + esc(o.lab) + '</strong>') +
            (o.tag ? ' <em>' + esc(o.tag) + '</em>' : o.rev ? ' <em class="rxc-revt">kidney dose reviewed</em>' : '') + '</li>';
        }).join('');
        list.hidden = false; input.setAttribute('aria-expanded', 'true'); act = -1;
      });
    }
    function pick(li) {
      if (!li || li.getAttribute('aria-disabled')) return;
      var s = li.getAttribute('data-s'); if (mode === 'all') { if (/^[hs]:/.test(s)) addHerb(s); else addRx(s); } else if (mode === 'rx') addRx(s); else if (mode === 'herb') addHerb(s); else addCur(s);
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
  combo($('rxc-q'), $('rxc-sug'), 'all');

  function addHerb(s) { if (HERB.indexOf(s) >= 0) return; HERB.push(s); loadIX(); update(); }
  function addRx(s) { if (RX.indexOf(s) >= 0) return; RX.push(s); if (CUR.indexOf(s) >= 0) CUR.splice(CUR.indexOf(s), 1); loadIX(); update(); }
  function addCur(s) { if (CUR.indexOf(s) >= 0 || RX.indexOf(s) >= 0) return; CUR.push(s); loadIX(); update(); }
  root.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    if (b.hasAttribute('data-add')) { addRx(b.getAttribute('data-add')); }
    else if (b.hasAttribute('data-rmrx')) { var s = b.getAttribute('data-rmrx'); RX.splice(RX.indexOf(s), 1); delete DOSE[s]; delete DEC[s]; delete ADJ[s]; delete DECL[s]; delete STALE[s]; update(); }
    else if (b.hasAttribute('data-tocur')) { var t1 = b.getAttribute('data-tocur'); if (RX.indexOf(t1) >= 0) { RX.splice(RX.indexOf(t1), 1); CUR.push(t1); update(); } }
    else if (b.hasAttribute('data-torx')) { var t2 = b.getAttribute('data-torx'); if (CUR.indexOf(t2) >= 0) { CUR.splice(CUR.indexOf(t2), 1); RX.push(t2); update(); } }
    else if (b.hasAttribute('data-rmcur')) { var c = b.getAttribute('data-rmcur'); CUR.splice(CUR.indexOf(c), 1); update(); }
    else if (b.hasAttribute('data-rmherb')) { var hh = b.getAttribute('data-rmherb'); HERB.splice(HERB.indexOf(hh), 1); update(); }
  });
  root.addEventListener('input', function (e) {
    if (e.target.matches('#rxc-form input, #rxc-form select')) { var fid = e.target.name === 'rxc-mod' ? 'rxc-mod' : e.target.id === 'rxc-scru' ? 'rxc-scr' : e.target.id; if (fid) settleField(fid); }
    if(e.target.matches('#rxc-egfr-in,#rxc-crcl-in'))$('rxc-confirm-method').checked=false;
    if (e.target.matches('.rxc-dose')) { DOSE[e.target.getAttribute('data-s')] = e.target.value; paintOut(); return; }
    if (e.target.matches('.rxc-adjin')) { ADJ[e.target.getAttribute('data-s')] = e.target.value; return; }
    if (e.target.closest('#rxc-form')) update();
  });
  root.addEventListener('change', function (e) {
    if (e.target.matches('.rxc-decx')) { var s = e.target.getAttribute('data-s'), k = e.target.value; DEC[s] = e.target.checked ? k : undefined; if (!DEC[s]) delete DEC[s];
      paintOut(); var f = root.querySelector(DEC[s] === 'adjust' ? '.rxc-adjin[data-s="' + s + '"]' : '.rxc-decx[data-s="' + s + '"][value="' + k + '"]'); if (f) f.focus({ preventScroll: true }); return; }
    if (e.target.matches('.rxc-adjin')) { paintOut(); return; }
    if (e.target.matches('.rxc-ixx')) { var kk = e.target.getAttribute('data-k'), val = e.target.value, prev = IXD[kk];
      if (prev && prev.indexOf('stop:') === 0 && DEC[prev.slice(5)] === 'stop') delete DEC[prev.slice(5)];
      if (e.target.checked) { IXD[kk] = val; if (val.indexOf('stop:') === 0) DEC[val.slice(5)] = 'stop'; } else delete IXD[kk];
      paintOut(); var f2 = root.querySelector('.rxc-ixx[data-k="' + kk + '"][value="' + val + '"]'); if (f2) f2.focus({ preventScroll: true }); return; }
    if (e.target.closest('#rxc-form') && !e.target.matches('.rxc-dose')) update(); });

  /* kidney function */
  function num(id) { var v = parseFloat(($(id) || {}).value); return isFinite(v) ? v : null; }
  function kidney() {
    var scr = num('rxc-scr'), age = num('rxc-age'), sex = $('rxc-sex').value, wt = num('rxc-wt'), ht = num('rxc-ht');
    if (scr != null && $('rxc-scru').value === 'umol') scr = scr / 88.4;
    var k = { scr: scr, age: age, sex: sex, wt: wt, ht: ht, notes: [] };
    const calc=window.DosisClearance;
    var gate=patientGate(k);
    if(gate && (PCONF.length || (age!=null && age<18))){ k.blocked=true; k.gate=gate; k.notes.push(gate.t); return k; }
    if(!calc || $('rxc-aki').checked || ['hd','pd','crrt'].includes(root.querySelector('input[name=rxc-mod]:checked')?.value)
      || [ 'age','wt','ht','egfr-in','crcl-in' ].some(id=>!$('rxc-'+id).validity.valid)
      || $('rxc-scr').validity.badInput || (scr!=null && (scr<=0 || scr>100))){
      k.blocked=true;
      k.notes.push('Estimates withheld. Check the adult inputs, units, kidney stability and dialysis setting.');
      return k;
    }
    if (ht && ht >= 152.4 && sex) { var inch = ht / 2.54; k.ibw = (sex === 'f' ? 45.5 : 50) + 2.3 * (inch - 60); }
    if (k.ibw && wt && wt > k.ibw) k.adj = k.ibw + 0.4 * (wt - k.ibw);
    var use = $('rxc-wuse').value, w = use === 'ibw' ? k.ibw : use === 'adj' ? (k.adj || (k.ibw && wt ? Math.min(wt, k.ibw) : null)) : wt;
    if (use !== 'actual' && !k.ibw) k.notes.push('Enter height and sex for the selected weight method.');
    k.wUsed=use;
    const values=calc.estimate(age,sex,scr,wt,ht);
    k.egfrCalc=values.egfr;
    k.bsa=values.bsa;
    k.egfrAbs=values.absolute;
    k.adjusted=values.adjusted;
    k.crclCalc=calc.estimate(age,sex,scr,w).crcl;
    var ei = num('rxc-egfr-in'), ci = num('rxc-crcl-in');
    $('rxc-confirm-method').disabled=ei==null && ci==null;
    if(ei==null && ci==null)$('rxc-confirm-method').checked=false;
    k.egfr = ei != null ? ei : k.egfrCalc; k.egfrTyped = ei != null;
    k.crcl = ci != null ? ci : k.crclCalc; k.crclTyped = ci != null;
    if(k.egfrTyped)k.egfrAbs=undefined;
    if (age == null && (k.egfrTyped || k.crclTyped)) k.notes.push(patientGate(k).t);
    return k;
  }
  /* liver function (optional): Child-Pugh from 5 items; SGPT/SGOT as multiples of the lab's upper limit; NCI-ODWG class */
  function liver() {
    var bili = num('rxc-bili'), alb = num('rxc-alb'), inr = num('rxc-inr'), asc = +$('rxc-asc').value || 0, enc = +$('rxc-enc').value || 0, biln = num('rxc-biln');
    if (bili != null && $('rxc-biliu').value === 'umol') { bili = bili / 17.1; if (biln != null) biln = biln / 17.1; }
    if (alb != null && $('rxc-albu').value === 'gl') alb = alb / 10;
    var L = { alt: num('rxc-alt'), altu: num('rxc-altu'), ast: num('rxc-ast'), astu: num('rxc-astu') }, got = [bili, alb, inr].filter(function (x) { return x != null; }).length + (asc ? 1 : 0) + (enc ? 1 : 0);
    L.n = got;
    if (got === 5) {
      L.score = (bili < 2 ? 1 : bili <= 3 ? 2 : 3) + (alb > 3.5 ? 1 : alb >= 2.8 ? 2 : 3) + (inr < 1.7 ? 1 : inr <= 2.3 ? 2 : 3) + asc + enc;
      L.cp = L.score <= 6 ? 'A' : L.score <= 9 ? 'B' : 'C';
    }
    if (L.alt != null && L.altu) L.altx = L.alt / L.altu;
    if (L.ast != null && L.astu) L.astx = L.ast / L.astu;
    if (bili != null && biln) { var r = bili / biln; L.nci = r > 3 ? 'severe' : r > 1.5 ? 'moderate' : r > 1 ? 'mild' : L.astx > 1 ? 'mild' : L.astx != null ? 'normal' : null; }
    L.any = !!(L.cp || L.altx != null || L.astx != null || L.nci);
    return L;
  }
  function x1(v) { return (Math.round(v * 10) / 10).toFixed(1) + '× ULN'; }
  function tile(v, lab) { return '<span><b>' + (Math.round(v * 10) / 10).toFixed(1) + '×</b> ' + lab + '<small>times the upper limit of normal</small></span>'; }
  function paintLf(L) {
    var h = '', t = '';
    if (L.cp) t += '<span><b>' + L.cp + '</b> Child-Pugh class<small>' + L.score + ' points (' + { A: 'mild', B: 'moderate', C: 'severe' }[L.cp] + ' hepatic impairment)</small></span>';
    if (L.altx != null) t += tile(L.altx, 'SGPT (ALT)');
    if (L.astx != null) t += tile(L.astx, 'SGOT (AST)');
    if (t) h += '<div class="rxc-kfv">' + t + '</div>';
    if (L.n && L.n < 5) h += '<p class="rxc-hint">' + L.n + ' of 5 Child-Pugh items entered; fill all five for the class.</p>';
    if (L.nci) h += '<p class="rxc-hint">NCI Organ Dysfunction Working Group: ' + L.nci + (L.nci === 'normal' ? ' liver function' : ' hepatic impairment') + '.</p>';
    if ((num('rxc-alt') != null && !num('rxc-altu')) || (num('rxc-ast') != null && !num('rxc-astu'))) h += '<p class="rxc-hint">Add your lab\'s upper limit of normal to see SGPT or SGOT as a multiple of it.</p>';
    $('rxc-lf').innerHTML = h;
  }
  var HEP = null, HEPP = null;
  function loadHep() { if (!HEPP) HEPP = fetch(root.getAttribute('data-hep')).then(function (r) { return r.json(); }).then(function (j) { HEP = j; paintOut(); }).catch(function () { HEP = {}; }); return HEPP; }
  var CLSRE = { A: /\bmild\b|class A\b|Child[s]?[- ]?Pugh[- ]?(?:class )?A\b|\bCP-?A\b/i, B: /\bmoderate\b|class B\b|Child[s]?[- ]?Pugh[- ]?(?:class )?B\b|\bCP-?B\b/i, C: /\bsevere\b|class C\b|Child[s]?[- ]?Pugh[- ]?(?:class )?C\b|\bCP-?C\b/i };
  function markCls(t, c) { if (!c) return t; return t.split(/(?<=[.;])\s+/).map(function (x) { return CLSRE[c].test(x) ? '\u0001' + x + '\u0002' : x; }).join(' '); }
  function bandOf(v) { if (v == null) return null; var r = v; return r >= 60 ? 'ge60' : r >= 30 ? '30_59' : r >= 15 ? '15_29' : 'lt15'; }
  /* bands use the unrounded value (29.9 is below 30); a value that would round across a cutoff keeps one decimal so the number shown matches its band */
  function r0(v) { if (v == null) return '–'; var r = Math.round(v); return bandOf(r) !== bandOf(v) ? (Math.floor(v * 10) / 10).toFixed(1) : String(r); }
  function paintKf(k) {
    var h = '';
    if (k.egfr != null || k.crcl != null) {
      h += '<div class="rxc-kfv"><span><b>' + r0(k.egfr) + '</b> eGFR, mL/min/1.73 m²<small>' + (k.egfrTyped ? 'typed' : 'CKD-EPI 2021') + '</small></span>' +
        '<span><b>' + r0(k.crcl) + '</b> CrCl, mL/min<small>' + (k.crclTyped ? 'typed' : 'Cockcroft–Gault, ' + (k.wUsed === 'ibw' ? 'ideal' : k.wUsed === 'adj' ? 'adjusted' : 'actual') + ' weight') + '</small></span>' +
        (k.egfrAbs ? '<span><b>' + r0(k.egfrAbs) + '</b> eGFR, mL/min<small>not indexed (BSA ' + k.bsa.toFixed(2) + ' m²)</small></span>' : '') + '</div>';
      var both = [];
      if (k.egfrTyped && k.egfrCalc != null && !kfSame(k.egfr, k.egfrCalc)) both.push('eGFR ' + r0(k.egfrCalc) + ' (CKD-EPI 2021)');
      if (k.crclTyped && k.crclCalc != null && !kfSame(k.crcl, k.crclCalc)) both.push('CrCl ' + r0(k.crclCalc) + ' (Cockcroft–Gault)');
      if (both.length) h += '<p class="rxc-warn">The creatinine on screen gives ' + both.join(' and ') + '. The typed value' + (both.length > 1 ? 's are' : ' is') + ' used for dosing. Clear the typed value to use the calculation.</p>';
      if (k.ibw) h += '<p class="rxc-hint">Ideal body weight ' + k.ibw.toFixed(1) + ' kg' + (k.adj ? ', adjusted ' + k.adj.toFixed(1) + ' kg' : '') + ' (Devine).</p>';
    } else h += '<p class="rxc-hint">Enter creatinine, age, sex and weight (or type eGFR / CrCl) to calculate.</p>';
    k.notes.forEach(function (n) { h += '<p class="rxc-warn">' + esc(n) + '</p>'; });
    const calc=window.DosisClearance;
    if(calc && !k.blocked)RX.concat(CUR).forEach(s=>{
      const d=BY[s], key=d&&calc.method(s,d.bn);
      const needs=key==='egfr'?'age, sex and serum creatinine':key==='crcl'?'age, sex, serum creatinine and weight':'age, sex, serum creatinine, weight and height';
      const value=key==='absolute'?k.egfrAbs:k[key];
      const result=key && key===d.basis ? verdict(d,k,'none') : null;
      let text='Verify the dosing method in the monograph.';
      if(result)text=result.manual?result.t+(k[key+'Typed']?'':' Required inputs: '+needs+'.'):measureText(result,k);
      else if(key)text=calc.titles[key]+' · '+(Number.isFinite(value)?value.toFixed(2)+' '+calc.units(key):'Enter '+needs)+'. Check table units manually. No automatic band.';
      h+='<p><strong>'+esc(name(s))+'</strong> · '+esc(text)+'</p>';
    });
    $('rxc-kf').innerHTML = h;
  }

  var LV = { none: ['Usual dose', 'l-none'], adjust: ['Adjust', 'l-adjust'], avoid: ['Avoid', 'l-avoid'], nodata: ['No data', 'l-nodata'] };
  var MODN = { hd: 'Hemodialysis', pd: 'Peritoneal dialysis', crrt: 'CRRT' };
  var BANDN = { ge60: '60 or more', '30_59': '30 to 59', '15_29': '15 to 29', lt15: 'below 15' };
  var RENALCLS = ['kraise', 'ksupp', 'ksparing', 'mra', 'ace', 'arb', 'aliskiren', 'nsaid', 'diuretic', 'loop', 'thiazide', 'nephrotoxic', 'aminoglycoside', 'contrast'];
  var RENALTXT = /kidney|renal|potassium|hyperkal|creatinine|nephro|lactic/i;
  var GR = { ci: ['Contraindicated', 'g-ci', 4], avoid: ['Avoid', 'g-avoid', 3], adjust: ['Adjust or monitor', 'g-adjust', 2], minor: ['Minor', 'g-minor', 1] };

  function measureText(v,k){
    const typed=k[v.basis+'Typed'];
    return (typed?(v.basis==='crcl'?'Entered CrCl':'Entered indexed eGFR'):DosisClearance.titles[v.basis])+
      ' '+r0(v.val)+' '+DosisClearance.units(v.basis);
  }
  function verdict(d, k, m) {
    var gate=patientGate(k);
    if(gate) return {l:'nodata',manual:true,where:'Manual review',sh:gate.sh,t:gate.t};

    if (m === 'hd' || m === 'pd' || m === 'crrt') {
      var c = d[m];
      return c ? { l: c.l, sh: c.sh, t: c.t, where: MODN[m], basis: null } : { l: 'nodata', sh: 'No reviewed entry', t: 'No reviewed dosing for ' + MODN[m] + ' in this drug\'s kidney dosing. Check the label and seek specialist input.', where: MODN[m] };
    }
    const calc=window.DosisClearance;
    const used=calc?.method(d.s,d.bn);
    const stop=reason=>({l:'nodata',sh:reason,t:reason,where:'Manual review',manual:true});
    if(!used || used!==d.basis) return stop('Check the dosing method in the monograph. No automatic band selected.');
    if(k[used+'Typed'] && !$('rxc-confirm-method')?.checked)
      return stop('Confirm the entered equation and units under direct entry before matching a band.');
    if(used==='crcl' && /actual/.test(d.bn) && (k.wUsed!=='actual'||k.crclTyped))return stop('Calculate CrCl using actual body weight.');
    const v=k[used];
    if(!Number.isFinite(v))return stop('Missing '+calc.titles[used]+'. Enter the matching inputs.');
    var b = bandOf(v); if (!b) return null;
    var x = d.b[b], tt = x.t, sh = x.sh, order = ['ge60', '30_59', '15_29', 'lt15'];
    /* "As above" in a band refers to the band before it in the monograph table: show that band's text with it */
    var i = order.indexOf(b), cur = x;
    while (/^as above/i.test(cur.t) && i > 0) { i--; var p = d.b[order[i]]; tt += ' ' + p.r + ': ' + p.t; if (/^as above/i.test(sh) && !/^as above/i.test(p.sh)) sh = 'As for ' + p.r.replace(/\s*\(.*\)$/, '') + ': ' + p.sh; cur = p; }
    return { l: x.l, sh: sh, t: tt, where: x.r, basis: used, val: v };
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

  var LAST = null; var SENDV = {}; var PDFD = null;
  /* Patient details from a pasted prescription that disagree with the form (Dr. Rivero, Dec 16 2026: a pasted "Age: 16"
     left the age blank, or kept 68, and an adult dose band showed). A pasted value never silently replaces a typed one,
     and a typed age is never silently kept for a new prescription: each item waits for the prescriber's choice, and
     dose bands plus the Med Scheduler hand-off are held until every item is settled. */
  var PCONF = [];
  function patientGate(k) {
    if (PCONF.length) return { sh: 'Settle the pasted patient details first', t: 'Dose bands are held: the pasted prescription and the form disagree on ' + PCONF.map(function (c) { return /^(eGFR|CrCl)$/.test(c.lab) ? c.lab : c.lab.toLowerCase(); }).join(', ') + '. Choose which value is right under Check the patient details.' };
    var a = k ? k.age : null;
    if (a == null) return { sh: 'Enter the age to match a dose band', t: 'Enter the patient\'s age. Renal Rx Check matches kidney doses for adults (18 years and older) only.' };
    if (a < 18) return { sh: 'Under 18: no adult dose band', t: 'Patient under 18 years: Renal Rx Check gives adult kidney doses only, and its equations and doses do not apply to children. Use a pediatric dosing reference.' };
    if (a > 120 || !Number.isInteger(a)) return { sh: 'Check the age entered', t: 'Check the age entered (whole years, 18 to 120). No adult dose band is selected.' };
    return null;
  }
  function update() {
    var k = kidney(); paintKf(k); var lf = liver(); paintLf(lf); if (lf.any && !HEP) loadHep();
    var m = (root.querySelector('input[name=rxc-mod]:checked') || {}).value || 'none';
    LAST = { lf: lf, k: k, m: m, aki: $('rxc-aki').checked, kp: num('rxc-k'), preg: $('rxc-preg').checked };
    paintLists(); paintOut();
  }
  function paintLists() {
    function drugRow(s, cur) {
      return '<div class="rxc-rxi' + (cur ? ' is-cur' : '') + '"><span class="rxc-rxn">' + esc(name(s)) + '</span>' +
        '<span class="rxc-nc" role="group" aria-label="' + esc(name(s)) + ': new or current"><button type="button" data-torx="' + esc(s) + '" aria-pressed="' + (cur ? 'false' : 'true') + '">New</button><button type="button" data-tocur="' + esc(s) + '" aria-pressed="' + (cur ? 'true' : 'false') + '">Current</button></span>' +
        '<label class="rxc-dl"><span class="dd-hidden">Dose and frequency for ' + esc(name(s)) + '</span>' +
        '<input class="rxc-dose" data-s="' + esc(s) + '" type="text" placeholder="Dose & frequency (optional)" value="' + esc(DOSE[s] || '') + '"></label>' +
        '<span class="rxc-revtag' + (BY[s] ? '' : ' nr') + '">' + (BY[s] ? 'kidney dose reviewed' : 'interactions only') + '</span>' +
        '<button type="button" class="rxc-x" data-' + (cur ? 'rmcur' : 'rmrx') + '="' + esc(s) + '" aria-label="Remove ' + esc(name(s)) + '">✕</button></div>';
    }
    $('rxc-rx').innerHTML = RX.map(function (s) { return drugRow(s, false); }).join('') + CUR.map(function (s) { return drugRow(s, true); }).join('') +
      HERB.map(function (s) { return '<div class="rxc-rxi is-herb"><span class="rxc-rxn">' + esc(hName(s)) + '</span><span class="rxc-revtag nr">' + (s.charAt(0) === 'h' ? 'herb or remedy' : 'supplement') + '</span><button type="button" class="rxc-x" data-rmherb="' + esc(s) + '" aria-label="Remove ' + esc(hName(s)) + '">✕</button></div>'; }).join('');
    Array.prototype.forEach.call(document.querySelectorAll('#rxc-browse [data-add]'), function (b) { var on = RX.indexOf(b.getAttribute('data-add')) >= 0; b.disabled = on; b.textContent = (on ? '✓ ' : '+ ') + name(b.getAttribute('data-add')); });
  }

  var LV2 = { nr: ['Not reviewed', 'l-nr'], kf: ['Needs kidney function', 'l-nodata'], sup: ['Check', 'l-nr'], held: ['Held: check patient', 'l-nodata'] };
  var RANK = { avoid: 4, adjust: 3, nodata: 2, none: 1 };
  /* herbs in effect: chosen herbs plus herbs found in a chosen supplement's ingredients */
  function herbsInEffect() {
    var out = [], at = {};
    function put(h, from) { if (!at[h.id]) { at[h.id] = { h: h, from: [] }; out.push(at[h.id]); } if (from && at[h.id].from.indexOf(from) < 0) at[h.id].from.push(from); }
    HERB.forEach(function (it) {
      if (it.charAt(0) === 'h') { if (HB[it.slice(2)]) put(HB[it.slice(2)], ''); }
      else { var d = SUPBY[it.slice(2)]; if (d) herbsIn((d.i || []).join(' | ') + ' | ' + d.n).forEach(function (h) { put(h, d.n); }); }
    });
    return out;
  }
  function herbMeds(rule, all) {
    return all.filter(function (s) {
      var g = (IX && IX.g && IX.g[s]) || {}, ing = (g.m || []).concat([s]);
      return (rule.cls || []).some(function (c) { return (g.c || []).indexOf(c) >= 0; }) || (rule.drugs || []).some(function (x) { return ing.indexOf(x) >= 0; });
    });
  }
  function srcList(list) { return '<ol>' + list.map(function (x) { return '<li>' + esc(x.c) + (x.u ? ' <a href="' + esc(x.u) + '" rel="noopener"' + (/^https?:/.test(x.u) ? ' target="_blank"' : '') + '>Link</a>' : '') + '</li>'; }).join('') + '</ol>'; }
  function nxLine(s) {
    if (!(IX && IX.nx && IX.nx[s])) return '';
    return '<dt>Kidney injury warning</dt><dd>' + IX.nx[s].map(function (x) { var mm = (DATA.nxm || {})[x]; return '<strong>' + esc(mm ? mm[0] : (IX.nxl || {})[x] || x) + '.</strong> ' + esc(mm ? mm[1] : ''); }).join('<br>') + ' (<a href="/drugs/' + esc(s) + '#kidney-injury">US label quote</a>)</dd>';
  }

  var LBL = null, LBLP = null;
  function loadLbl() { if (!LBLP) LBLP = fetch(root.getAttribute('data-labels')).then(function (r) { return r.json(); }).then(function (j) { LBL = j; paintOut(); }).catch(function () { LBL = {}; }); return LBLP; }
  function firstSent(t) { var m2 = String(t || '').match(/^.*?[.!?](\s|$)/); return (m2 ? m2[0] : String(t || '')).trim(); }
  function clip(t, n) { t = String(t || ''); return t.length > n ? t.slice(0, n).replace(/\s+\S*$/, '') + '…' : t; }
  var MEAL = { before: 'before meals', 'with': 'with meals', after: 'after meals', empty: 'on an empty stomach', between: 'between meals' };
  var TOD = { bedtime: 'at bedtime', morning: 'in the morning' };
  var DURRE = /[^.]*\b(?:for (?:up to |at least |a maximum of )?\d+(?:\s*(?:to|–|-)\s*\d+)?\s*(?:days?|weeks?|months?)|duration|maximum (?:of )?\d+\s*(?:days|weeks|doses)|course|single dose|do not exceed \d+\s*(?:days|weeks))[^.]*\./i;
  function hrs(n) { return n === 1 ? '1 hour' : n + ' hours'; }
  /* recommended adjustments for one medicine: [[heading, [[recommendation, reason], ...]], ...] */
  function adjOf(s, v, k, m, hasKf, hits) {
    var d = BY[s], T = (DATA.timing || {})[s] || {}, A = [], dose = [], tim = [], dur = [], mon = [];
    var basisTxt = v && v.basis ? ' Used '+measureText(v,k)+'.' : '';
    if (d) {
      if (!hasKf && k.blocked) dose.push(['No automatic kidney match. Check the clinical setting and inputs.',d.bn]);
      else if (!hasKf) dose.push(['Add kidney function (or choose a dialysis setting) to see the reviewed dose.', '']);
      else if (v) dose.push([v.where + ': ' + v.t, v.manual ? d.bn : clip(d.sum, 420) + basisTxt]);
      if (m === 'none' && d.hd && v && !v.manual && v.l !== 'none') dose.push(['If dialysis starts: ' + d.hd.sh + '.', 'From the reviewed hemodialysis entry.']);
    } else {
      var L = LBL && LBL[s];
      if (!LBL) dose.push(['Loading the US label kidney text…', '']);
      else if (L) dose.push(['No physician-reviewed adjustment in Renal Rx Check. The US label (' + (L.b || 'label') + ') says: “' + clip(L.t, 600) + '”', 'Verbatim from the renal impairment section of the US label; check it against the full prescribing information.']);
      else dose.push(['No reviewed kidney dosing in Renal Rx Check, and no kidney section in the US label on file.', 'Check the kidney dosing section of the monograph and the full prescribing information.']);
    }
    var why = T.quote ? 'US label' + (T.brand ? ' (' + T.brand + ')' : '') + ': “' + clip(T.quote, 260) + '”' : '';
    if (T.meal || T.tod) tim.push(['Take ' + [MEAL[T.meal] || T.meal, TOD[T.tod] || T.tod].filter(Boolean).join(', ') + '.', T.practice ? 'Practice default: ' + T.practice : why]);
    if (T.note) tim.push([T.note, why]);
    if (T.ev) tim.push([firstSent(T.ev), 'Evidence: ' + T.ev.replace(firstSent(T.ev), '').trim() + ' ' + (T.evc || []).join(' ')]);
    if (T.hd && (m === 'hd' || m === 'pd')) tim.push([T.hd === 'after' ? 'On dialysis days, give the dose after the session.' : T.hd === 'unit' ? 'Given in the dialysis unit.' : 'Timing around dialysis does not matter.', d && d.hd ? 'Reviewed hemodialysis entry: “' + clip(d.hd.t, 240) + '”' : why]);
    if (d && m === 'hd' && d.hd && /after (?:each |the )?(?:hemo)?dialysis|post[- ]?(?:hd|dialysis)/i.test(d.hd.t) && !(T.hd)) tim.push(['On dialysis days, give the dose after the session.', 'Reviewed hemodialysis entry: “' + clip(d.hd.t, 220) + '”']);
    ((DATA.sep || {})[s] || []).forEach(function (x) { var p2 = []; if (x[1]) p2.push(hrs(x[1]) + ' before'); if (x[2]) p2.push(hrs(x[2]) + ' after'); tim.push(['Keep apart from ' + x[0].toLowerCase() + ': take it at least ' + p2.join(' or ') + '.', 'US label spacing rule (absorption).']); });
    if (!tim.length) tim.push(['No specific meal, time-of-day or dialysis timing in the label rules on file.', '']);
    var dsrc = (v ? v.t : '') + ' ' + (d && m === 'hd' && d.hd ? d.hd.t : ''), dm = dsrc.match(DURRE);
    if (!d && LBL && LBL[s]) dm = LBL[s].t.match(DURRE);
    if (dm) dur.push([dm[0].trim(), d ? 'From the reviewed kidney dosing.' : 'From the US label.']);
    else dur.push(['Per indication; ' + (d ? 'the reviewed kidney dosing sets no kidney-specific limit.' : 'no kidney-specific limit found in the label text on file.'), '']);
    if (d && d.mon) mon.push([d.mon, 'From the reviewed kidney dosing.']);
    (IX && IX.nx && IX.nx[s] || []).forEach(function (x) { var mm = (DATA.nxm || {})[x]; if (mm) mon.push([mm[1], 'The US label warns of ' + mm[0].toLowerCase() + '.']); });
    var kh = hits.filter(function (x) { return (x.a === s || x.b === s) && (x.ren || x.g >= 3); }).slice(0, 4);
    kh.forEach(function (x) { var r = IX.rows[x.i]; mon.push([r[4], 'Interaction with ' + name(x.a === s ? x.b : x.a) + ': ' + r[3]]); });
    if (!mon.length) mon.push(['No kidney-specific monitoring in the data on file.', '']);
    A.push(['Dose and frequency', dose], ['Timing and scheduling', tim], ['Duration', dur], ['Monitoring', mon]);
    var lf = LAST.lf, liv = [];
    if (lf && lf.any) {
      var H = HEP && HEP[s];
      if (!HEP) liv.push(['Loading the US label liver text…', '']);
      else {
        if (lf.cp || lf.nci) {
          var cw = (lf.cp ? 'Child-Pugh class ' + lf.cp + ' (' + lf.score + ' points)' : '') + (lf.nci ? (lf.cp ? '; ' : '') + 'NCI criteria: ' + lf.nci : '') + '. ';
          if (H && H.t) liv.push(['US label (' + (H.b || 'label') + '): “' + markCls(clip(H.t, 900), lf.cp || { mild: 'A', moderate: 'B', severe: 'C' }[lf.nci]) + '”', cw + 'Verbatim from the hepatic impairment section of the US label; sentences for this class are highlighted. Not physician-reviewed.']);
          else liv.push(['No hepatic impairment section in the US label on file.', cw + 'Check the full prescribing information.']);
        }
        if ((lf.altx > 1 || lf.astx > 1) && H && H.w) liv.push(['Liver injury warning: “' + H.w.join(' ') + '”', [lf.altx != null ? 'SGPT ' + x1(lf.altx) : '', lf.astx != null ? 'SGOT ' + x1(lf.astx) : ''].filter(Boolean).join(', ') + '. Verbatim from the US label warnings; any stop or monitoring threshold is the label\'s own.']);
        if (!liv.length) liv.push(['No liver injury warning in the US label text on file.', '']);
      }
      A.push(['Liver (hepatic)', liv]);
    }
    return A;
  }
  function adjHtml(A) {
    return '<dl class="rxc-adj">' + A.map(function (a) { return '<dt>' + esc(a[0]) + '</dt>' + a[1].map(function (x) { return '<dd>' + esc(x[0]).replace(/\u0001/g, '<mark>').replace(/\u0002/g, '</mark>') + (x[1] ? '<span class="rxc-why"><b>Why:</b> ' + esc(x[1]) + '</span>' : '') + '</dd>'; }).join(''); }).join('') + '</dl>';
  }

  /* Decisions on each finding (Dr. Rivero, Dec 7 2026: "When there is a finding, add check boxes for adjustment choices or
     discontinuation if need be"). One choice per medicine; the prescriber's, recorded on the page only, and carried into the
     summary text, the print and the Med Scheduler hand-over. */
  var DECN = { adjust: 'Adjust the dose', keep: 'Keep the intended dose', stop: 'Stop (discontinue)' };
  var CLEANDOSE = /^\d+(?:[.,]\d+)?\s*(?:mg|mcg|g|units?|IU)\s+(?:once daily|twice daily|daily|q\s?(?:6|8|12|24)h|every (?:6|8|12|24) hours)$/i;
  /* A decision belongs to the check it answered: when the kidney check for that medicine changes (new eGFR, CrCl,
     dialysis setting...), the decision is cleared and the prescriber decides again (Dr. Rivero's test, Dec 8 2026). */
  var DECL = {}, STALE = {};
  function decHtml(s, cls, sh, nix) {
    var note = '';
    if (DEC[s] && DECL[s] && DECL[s] !== cls) { delete DEC[s]; delete ADJ[s]; delete DECL[s]; STALE[s] = 1; }
    if (DEC[s]) { DECL[s] = cls; delete STALE[s]; }
    if (STALE[s]) note = '<p class="rxc-warn rxc-stale">The check for this medicine changed since you decided, so your earlier decision was cleared. Decide again.</p>';
    if (cls === 'l-none' && !nix) return note;
    var order = cls === 'l-avoid' ? ['stop', 'adjust', 'keep'] : ['adjust', 'keep', 'stop'], lab = { adjust: 'Adjust the dose', keep: cls === 'l-avoid' ? 'Keep (my decision)' : cls === 'l-none' ? 'Keep, and monitor' : 'Keep the intended dose', stop: 'Stop (discontinue)' };
    var d = DEC[s], h = '<fieldset class="rxc-dec no-print-empty' + (d ? ' has-dec' : '') + '"><legend>Your decision</legend><div class="rxc-decb">' + order.map(function (k) {
      return '<label class="rxc-decc rxc-dec-' + k + '"><input type="checkbox" class="rxc-decx" data-s="' + esc(s) + '" value="' + k + '"' + (d === k ? ' checked' : '') + '> ' + lab[k] + '</label>'; }).join('') + '</div>';
    if (d === 'adjust') { var pre = ADJ[s] != null ? ADJ[s] : (sh && CLEANDOSE.test(sh.trim()) ? sh.trim() : ''); ADJ[s] = pre;
      h += '<label class="rxc-decd"><span>Adjusted dose and frequency</span><input type="text" class="rxc-adjin" data-s="' + esc(s) + '" value="' + esc(pre) + '" placeholder="Type the dose you chose, e.g. 250 mg q12h"></label>'; }
    return h + note + '</fieldset>';
  }
  /* Interaction choices (Dr. Rivero, Dec 7 2026: "if the medications can be separated by intake, then there should be a
     checkbox also for what to do about the interaction"). One choice per pair, shared by both medicines' cards.
     "Separate the doses" is offered only when the label row or the label spacing rules talk about timing. */
  var SEPRE = /separat|apart|stagger|\b\d+\s*(?:to\s*\d+\s*)?hours?\s+(?:before|after)|(?:before|after) (?:taking|administration|the dose)/i;
  function ixKey(a, b) { return [a, b].sort().join('|'); }
  function sepHint(a, b, r) {
    var out = '';
    [[a, b], [b, a]].forEach(function (p) { ((DATA.sep || {})[p[0]] || []).forEach(function (x) { var pn = name(p[1]).toLowerCase().split(/[ (]/)[0]; if (!out && x[0].toLowerCase().indexOf(pn) >= 0) { var q = []; if (x[1]) q.push(hrs(x[1]) + ' before'); if (x[2]) q.push(hrs(x[2]) + ' after'); out = 'Take ' + name(p[0]) + ' at least ' + q.join(' or ') + ' ' + name(p[1]) + ' (US label spacing rule).'; } }); });
    if (!out && r && SEPRE.test((r[3] || '') + ' ' + (r[4] || ''))) out = 'Space the doses as the label says: ' + clip(r[4] || r[3], 200);
    return out;
  }
  function ixDec(s, o, r) {
    var k = ixKey(s, o), cur = IXD[k] || (DEC[o] === 'stop' ? 'stop:' + o : DEC[s] === 'stop' ? 'stop:' + s : ''), sh = sepHint(s, o, r), opts = [];
    if (sh) opts.push(['sep', 'Separate the doses']);
    opts.push(['mon', 'Keep both and monitor'], ['stop:' + o, 'Stop ' + name(o)], ['stop:' + s, 'Stop ' + name(s)]);
    return '<div class="rxc-ixdec" role="group" aria-label="Your decision on ' + esc(name(s)) + ' with ' + esc(name(o)) + '">' + opts.map(function (x) {
      return '<label class="rxc-decc"><input type="checkbox" class="rxc-ixx" data-k="' + esc(k) + '" value="' + esc(x[0]) + '"' + (cur === x[0] ? ' checked' : '') + '> ' + esc(x[1]) + '</label>'; }).join('') +
      (cur === 'sep' && sh.indexOf('Space the doses') !== 0 ? '<p class="rxc-ixsep">' + esc(sh) + '</p>' : '') + '</div>';
  }
  function sepNotes() {
    var N = {};
    Object.keys(IXD).forEach(function (k) { if (IXD[k] !== 'sep') return; var p = k.split('|'), h = sepHint(p[0], p[1], null) || ('Keep apart from the other medicine, as the label says');
      (N[p[0]] = N[p[0]] || []).push('Separate from ' + name(p[1])); (N[p[1]] = N[p[1]] || []).push('Separate from ' + name(p[0])); });
    return N;
  }
  function adjRx() {
    return RX.concat(CUR).filter(function (s, i, a) { return a.indexOf(s) === i; }).map(function (s) {
      var dk = DEC[s], x = SENDV[s] || {}, flagged = x.lv && (x.lv[1] === 'l-adjust' || x.lv[1] === 'l-avoid');
      return { s: s, dk: dk, dose: dk === 'adjust' ? (ADJ[s] || '').trim() : DOSE[s] || '', undec: !dk && flagged };
    });
  }
  function paintOut() {
    var out = $('rxc-out'); if (!DATA || !LAST) return;
    var k = LAST.k, m = LAST.m, dial = m === 'hd' || m === 'pd' || m === 'crrt', hasKf = dial || k.egfr != null || k.crcl != null;
    var all = RX.concat(CUR), HE = herbsInEffect();
    if (!all.length && !HERB.length) { out.innerHTML = '<p class="rxc-empty">Add kidney function and at least one medicine, herb or supplement to see the check.</p>'; return; }
    var h = '', txt = [];
    var setting = m === 'none' ? 'No dialysis' : m === 'tx' ? 'Kidney transplant' : MODN[m];
    var kfLine = (k.egfr != null ? 'eGFR ' + r0(k.egfr) + ' mL/min/1.73 m²' : '') + (k.crcl != null ? (k.egfr != null ? ' · ' : '') + 'CrCl ' + r0(k.crcl) + ' mL/min' : '');
    h += '<div class="rxc-sum"><h2>Renal Rx Check summary: recommended adjustments</h2><p>' + esc(setting) + (kfLine && !dial ? ' · ' + esc(kfLine) : '') + (LAST.aki ? ' · <strong>AKI / changing creatinine</strong>' : '') + (LAST.kp != null ? ' · K⁺ ' + LAST.kp + ' mmol/L' : '') +
      ' · <span class="rxc-date">' + new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }) + '</span></p>';
    h += '<p class="rxc-hint"><strong>Kidney suitability:</strong> recommendations based on kidney clearance and interactions' + (LAST.lf && LAST.lf.any ? ', plus US label liver text (not physician-reviewed)' : '; liver dosing appears if you add liver function') + '. Heart and other organ-specific safety are not checked. <a href="#rxc-limits">Limits</a></p>';
    var pg = patientGate(k); if (pg && (hasKf || k.gate)) h += '<p class="rxc-warn rxc-gate"><strong>No adult dose band shown.</strong> ' + esc(pg.t) + (PCONF.length ? ' <a href="#rxc-pconf">Check the patient details</a>' : '') + '</p>';
    if (!hasKf && !k.blocked) h += '<p class="rxc-warn">Add kidney function (creatinine, age, sex and weight, or a typed eGFR or CrCl), or choose a dialysis setting, to see the reviewed kidney doses. Interactions are checked below.</p>';
    txt.push('Renal Rx Check summary (renalcarematters.com/drugs/rx-check)', setting + (kfLine && !dial ? ' | ' + kfLine : '') + (LAST.aki ? ' | AKI / changing creatinine' : '') + (LAST.kp != null ? ' | K+ ' + LAST.kp : ''));
    var NIX = {}, hits = [];
    if (IX && IX.g && all.length > 1) {
      var seen = {};
      for (var i = 0; i < all.length; i++) for (var j = i + 1; j < all.length; j++) {
        rowHits(all[i], all[j]).concat(rowHits(all[j], all[i])).forEach(function (x) { var r = IX.rows[x.i], key = r[0] + '|' + r[2] + '|' + r[3] + '|' + [x.a, x.b].sort().join(); if (seen[key]) return; seen[key] = 1; hits.push(x); });
      }
      hits.forEach(function (x) { var r = IX.rows[x.i]; x.ren = (r[6] || []).some(function (c) { return RENALCLS.indexOf(c) >= 0; }) || RENALTXT.test(r[3] + ' ' + r[4]) || (m === 'tx' && (x.a === 'tacrolimus' || x.b === 'tacrolimus')); x.g = (GR[r[1]] || GR.adjust)[2]; NIX[x.a] = (NIX[x.a] || 0) + 1; NIX[x.b] = (NIX[x.b] || 0) + 1; });
      hits.sort(function (a, b) { return (b.ren - a.ren) || (b.g - a.g); });
    }
    if (all.some(function (s) { return !BY[s]; }) && !LBL) loadLbl();
    var V = {}, ACT = [];
    // Action list (Dr. Rivero, Dec 7 2026: "the report seems too overwhelming"; chose "Action list first, details folded"):
    // one line per item, most urgent first; reasons and every adjustment fold open on tap.
    var ORD = { 'l-avoid': 0, 'l-adjust': 1, 'l-nr': 2, 'l-nodata': 2, 'l-none': 3 };
    function actItem(lv, nm, sub, line, A, id, nix, dec) {
      var heads = []; A.forEach(function (a) { if (heads.indexOf(a[0]) < 0) heads.push(a[0]); });
      return { o: ORD[lv[1]] != null ? ORD[lv[1]] : 2, h: '<li class="rxc-act-i ' + lv[1] + '"><div class="rxc-act-h"><span class="rxc-tl ' + lv[1] + '">' + lv[0] + '</span> <strong>' + nm + '</strong>' + (sub ? ' <small>' + sub + '</small>' : '') +
        '</div>' + (line ? '<p class="rxc-act-do">' + esc(line) + '</p>' : '') + (nix || '') + (dec || '') +
        (A.length ? '<details class="rxc-act-more"><summary>Why, and all adjustments <small>' + heads.map(esc).join(' · ') + '</small></summary>' + adjHtml(A) + '<p class="rxc-links"><a href="#' + esc(id) + '">Full details</a></p></details>' : '') + '</li>' };
    }
    all.forEach(function (s) {
      var d = BY[s], v = d && hasKf ? verdict(d, k, m) : null, lv, sh;
      if (!d) { lv = LV2.nr; sh = 'No reviewed kidney dosing in Renal Rx Check; check the monograph'; }
      else if (pg && (hasKf || k.gate)) { lv = LV2.held; sh = pg.sh; }
      else if (!hasKf) { lv = LV2.kf; sh = k.blocked?'No automatic kidney match': 'Add kidney function to see the reviewed dose'; }
      else { lv = v ? LV[v.l] : LV.nodata; sh = v ? v.sh : ''; }
      V[s] = { v: v, lv: lv, sh: sh };
      var cur = CUR.indexOf(s) >= 0, A = adjOf(s, v, k, m, hasKf, hits);
      // its interactions with the rest of the list, under its kidney dose (Dr. Rivero, Dec 7 2026: "the renal clearance and then the interactions together")
      var pseen = {}, mine = hits.filter(function (x) { if (x.a !== s && x.b !== s) return false; var o = x.a === s ? x.b : x.a; if (pseen[o]) return false; return (pseen[o] = 1); }), ixall = hits.filter(function (x) { return x.a === s || x.b === s; }).length, ixh = '';
      if (mine.length) ixh = '<ul class="rxc-act-ixl">' + mine.slice(0, 3).map(function (x) { var r = IX.rows[x.i], g = GR[r[1]] || GR.adjust;
        var pn = name(x.a === s ? x.b : x.a), cl = r[2] && /\band other\b/i.test(r[2]) && r[2].toLowerCase().indexOf(pn.toLowerCase().split(/[ (]/)[0]) < 0 ? ' <small>(matched as “' + esc(r[2]) + '” in the ' + esc(name(r[0])) + ' label)</small>' : '';
        return '<li><span class="rxc-g ' + g[1] + '">' + g[0] + '</span> with <strong>' + esc(pn) + '</strong>' + cl + ': ' + esc(r[4] || r[3]) + ixDec(s, x.a === s ? x.b : x.a, r) + '</li>'; }).join('') +
        (ixall > Math.min(mine.length, 3) ? '<li class="rxc-act-ixm"><a href="#rxc-ix">See all ' + ixall + ' interactions for ' + esc(name(s)) + '</a></li>' : '') + '</ul>';
      ACT.push(actItem(lv, esc(name(s)), (DOSE[s] ? esc(DOSE[s]) : '') + (cur ? (DOSE[s] ? ' · ' : '') + 'current medicine' : ''), sh, A, 'rxc-d-' + s, ixh, decHtml(s, lv[1], sh, mine.length)));
      ACT[ACT.length - 1].p = { lv: lv, nm: name(s), s: s, sub: [DOSE[s] ? 'Intended: ' + DOSE[s] : '', cur ? 'current medicine' : 'new'].filter(Boolean).join(' · '), line: sh, A: A,
        ix: mine.slice(0, 3).map(function (x) { var r = IX.rows[x.i], o = x.a === s ? x.b : x.a, kk = ixKey(s, o); return { g: (GR[r[1]] || GR.adjust)[0], o: name(o), t: r[4] || r[3], d: IXD[kk] ? (IXD[kk] === 'sep' ? 'Separate the doses' : IXD[kk] === 'mon' ? 'Keep both and monitor' : 'Stop ' + name(IXD[kk].slice(5))) : '' }; }) };
      txt.push('', name(s) + (DOSE[s] ? ' (intended: ' + DOSE[s] + ')' : '') + (cur ? ' [current]' : '') + ': ' + lv[0].toUpperCase() + (v ? ' [' + v.where + ']' : ''));
      if (DEC[s]) txt.push('  Prescriber decision: ' + DECN[DEC[s]] + (DEC[s] === 'adjust' && ADJ[s] ? ': ' + ADJ[s] : ''));
      A.forEach(function (a) { a[1].forEach(function (x) { txt.push('  ' + a[0] + ': ' + x[0].replace(/[\u0001\u0002]/g, '') + (x[1] ? ' (Why: ' + x[1] + ')' : '')); }); });
    });
    HERB.forEach(function (it) {
      var lv, sh, nm = hName(it);
      if (it.charAt(0) === 'h') { var hb = HB[it.slice(2)]; lv = LV[hb.l]; sh = hb.sh; }
      else {
        var sl = it.slice(2), d = SUPBY[sl], hs = d ? herbsIn((d.i || []).join(' | ') + ' | ' + d.n) : [], worst = null;
        hs.forEach(function (x) { if (!worst || RANK[x.l] > RANK[worst.l]) worst = x; });
        if (worst) { lv = LV[worst.l]; sh = 'Contains ' + hs.map(function (x) { return x.n; }).join(', ') + ': ' + worst.sh; }
        else { lv = LV2.sup; sh = DATA.snotes[sl] ? 'Reviewed kidney note below' : 'No reviewed kidney note; check the ingredients'; }
      }
      var hwhy = it.charAt(0) === 'h' ? firstSent(HB[it.slice(2)].t) : sh;
      var hrec = lv[1] === 'l-avoid' ? 'Ask the patient to stop it.' : lv[1] === 'l-adjust' ? 'Use with caution; avoid large or prolonged intake.' : 'No reviewed kidney recommendation; check the ingredients.';
      ACT.push(actItem(lv, esc(nm), it.charAt(0) === 'h' ? 'herb or remedy' : 'supplement', lv[1] === 'l-adjust' ? sh : hrec + ' ' + sh, [['Why', [[hwhy, '']]]], 'rxc-h-' + it.replace(':', '-'), 0));
      ACT[ACT.length - 1].p = { lv: lv, nm: nm, sub: it.charAt(0) === 'h' ? 'herb or remedy' : 'supplement', line: lv[1] === 'l-adjust' ? sh : hrec + ' ' + sh, A: [['Why', [[hwhy, '']]]], ix: [] };
      txt.push('- ' + nm + ' [' + (it.charAt(0) === 'h' ? 'herb' : 'supplement') + ']: ' + lv[0].toUpperCase() + ' — ' + sh);
    });
    SENDV = V;
    ACT.forEach(function (x, i) { x.i = i; });
    ACT.sort(function (a, b) { return (a.o - b.o) || (a.i - b.i); });
    var cO = [0, 0, 0, 0]; ACT.forEach(function (x) { cO[x.o]++; });
    var gC = {}; hits.forEach(function (x) { var g = (GR[IX.rows[x.i][1]] || GR.adjust)[0]; gC[g] = (gC[g] || 0) + 1; });
    var bl = [cO[0] ? cO[0] + ' to avoid' : '', cO[1] ? cO[1] + ' to adjust' : '', cO[2] ? cO[2] + (pg && (hasKf || k.gate) ? ' held, no adult dose band' : ' not reviewed for kidney dosing') : '', cO[3] ? cO[3] + ' at the usual dose' : ''].filter(Boolean).join(', ');
    var bi = hits.length ? hits.length + ' interaction' + (hits.length > 1 ? 's' : '') + ' (' + ['Contraindicated', 'Avoid', 'Adjust or monitor', 'Minor'].filter(function (g) { return gC[g]; }).map(function (g) { return gC[g] + ' ' + g.toLowerCase(); }).join(', ') + ')' : (all.length > 1 && IX && IX.g ? 'no listed interactions' : '');
    h += '<p class="rxc-bl"><strong>Bottom line:</strong> ' + ACT.length + ' item' + (ACT.length > 1 ? 's' : '') + ': ' + esc(bl) + (bi ? '; ' + esc(bi) : '') + '.</p>';
    txt.splice(2, 0, 'Bottom line: ' + ACT.length + ' items: ' + bl + (bi ? '; ' + bi : '') + '.');
    h += '<ol class="rxc-act">' + ACT.map(function (x) { return x.h; }).join('') + '</ol>';
    var AP = adjRx();
    if (AP.some(function (r) { return r.dk; }) || Object.keys(IXD).length) {
      h += '<div class="rxc-arx"><h3>Adjusted prescription <small>from your decisions</small></h3><ul>' + AP.map(function (r) {
        return '<li class="' + (r.dk === 'stop' ? 'rxc-arx-stop' : '') + '"><strong>' + esc(name(r.s)) + '</strong> ' + (r.dk === 'stop' ? '<em>stopped</em>' : esc(r.dose || (r.dk === 'adjust' ? 'adjusted dose not typed yet' : r.undec ? 'no decision yet' : ''))) + (r.dk === 'adjust' ? ' <small>(adjusted)</small>' : '') + '</li>'; }).join('') + '</ul>' +
        '<p class="no-print"><button type="button" class="rxc-btn" data-send-now="1">Send this to the Med Scheduler</button></p></div>';
      var IXL = Object.keys(IXD).filter(function (k) { var p = k.split('|'); return all.indexOf(p[0]) >= 0 && all.indexOf(p[1]) >= 0; }).map(function (k) { var p = k.split('|'), v2 = IXD[k];
        return name(p[0]) + ' + ' + name(p[1]) + ': ' + (v2 === 'sep' ? 'separate the doses' : v2 === 'mon' ? 'keep both and monitor' : 'stop ' + name(v2.slice(5))); });
      if (IXL.length) h = h.replace(/(<\/ul>)(<p class="no-print"><button type="button" class="rxc-btn" data-send-now)(?![\s\S]*data-send-now)/, '$1<p class="rxc-arx-ix"><strong>Interactions:</strong> ' + IXL.map(esc).join('; ') + '</p>$2');
      txt.push('', 'Adjusted prescription:'); AP.forEach(function (r) { txt.push('- ' + name(r.s) + ': ' + (r.dk === 'stop' ? 'STOPPED' : (r.dose || (r.undec ? '(no decision yet)' : '')) + (r.dk === 'adjust' ? ' (adjusted)' : ''))); });
      if (IXL.length) txt.push('Interactions: ' + IXL.join('; '));
    }
    h += '</div>';

    /* setting-wide alerts */
    var al = [];
    if (LAST.aki) al.push('<li class="rxc-a-warn"><strong>Not steady state.</strong> Creatinine-based eGFR and CrCl assume stable creatinine; in acute kidney injury they can overestimate function while creatinine is rising. KDIGO 2024 (Practice Point 4.2.5) advises considering and adapting drug dosing in this setting. Recheck as kidney function changes.</li>');
    if (m === 'tx') al.push('<li><strong>Transplant.</strong> Doses below use the eGFR or CrCl bands. Check every new drug against the calcineurin inhibitor or mTOR inhibitor and its levels; interactions with tacrolimus are listed first.</li>');
    if (m === 'crrt') al.push('<li><strong>CRRT.</strong> Drug removal depends on the effluent rate and filter; the lines below state the conditions their sources studied.</li>');
    if (k.egfr != null && k.crcl != null && !dial) { var be = bandOf(k.egfr), bc = bandOf(k.crcl); if (be !== bc) al.push('<li><strong>eGFR and CrCl fall in different bands</strong> (eGFR ' + BANDN[be] + ', CrCl ' + BANDN[bc] + '). Each drug below uses the measure its label uses; see <a href="#rxc-about">Which number to use</a>.</li>'); }
    if (LAST.preg) al.push('<li><strong>Pregnancy or breastfeeding.</strong> Renal Rx Check does not grade pregnancy or lactation safety. Open each drug\'s monograph pregnancy section (linked below).</li>');
    if (LAST.lf && LAST.lf.cp) al.push('<li><strong>Liver: Child-Pugh class ' + LAST.lf.cp + ' (' + LAST.lf.score + ' points).</strong> Each medicine\'s hepatic-impairment text from its US label is in the summary, word for word and not physician-reviewed.</li>');


    /* combination checks */
    var ck = [], cktxt = [];
    var avoidH = HE.filter(function (x) { return x.h.l === 'avoid'; });
    if (avoidH.length) { ck.push('<li class="rxc-a-warn"><strong>Herbs to avoid in kidney disease:</strong> ' + avoidH.map(function (x) { return esc(x.h.n) + (x.from.length ? ' <small>(in ' + x.from.map(esc).join(', ') + ')</small>' : ''); }).join('; ') + '. See <a href="#rxc-herbs">Herbs and supplements</a>.</li>'); cktxt.push('Herbs to avoid: ' + avoidH.map(function (x) { return x.h.n; }).join(', ')); }
    if (IX && IX.g) {
      var kr = all.filter(function (s) { return cls(s, 'kraise'); }), krn = kr.map(name).concat(HE.filter(function (x) { return x.h.k; }).map(function (x) { return x.h.n; }));
      if (krn.length > 1 || (krn.length && LAST.kp != null)) { ck.push('<li class="rxc-a-k"><strong>Potassium:</strong> ' + krn.length + (krn.length > 1 ? ' items that raise' : ' item that raises') + ' potassium (' + krn.map(esc).join(', ') + ')' + (LAST.kp != null ? ', with serum potassium ' + esc(LAST.kp) + ' mmol/L' : '') + '. See the graded interactions and each drug\'s monitoring below.</li>'); cktxt.push('Potassium-raising: ' + krn.join(', ')); }
      var ns = all.filter(function (s) { return cls(s, 'nsaid'); }), ra = all.filter(function (s) { return cls(s, 'ace') || cls(s, 'arb'); }), di = all.filter(function (s) { return cls(s, 'diuretic'); });
      if (ns.length && ra.length && di.length) { ck.push('<li class="rxc-a-warn"><strong>"Triple whammy":</strong> an NSAID (' + ns.map(name).map(esc).join(', ') + '), an ACE inhibitor or ARB (' + ra.map(name).map(esc).join(', ') + ') and a diuretic (' + di.map(name).map(esc).join(', ') + ') together.</li>'); cktxt.push('Triple whammy: ' + ns.concat(ra, di).map(name).join(', ')); }
      var ain = all.filter(function (s) { return IX.nx && (IX.nx[s] || []).indexOf('ain') >= 0; });
      if (ain.length > 1) { ck.push('<li class="rxc-a-warn"><strong>Interstitial nephritis:</strong> ' + ain.length + ' medicines whose US labels warn of acute interstitial nephritis (' + ain.map(name).map(esc).join(', ') + '). ' + esc(((DATA.nxm || {}).ain || ['', ''])[1]) + ' With several started together, any of them can be the cause.</li>'); cktxt.push('Interstitial nephritis warnings: ' + ain.map(name).join(', ')); }
      var nx = all.filter(function (s) { return IX.nx && IX.nx[s]; });
      if (nx.length > 1) { ck.push('<li><strong>' + nx.length + ' medicines with a kidney injury warning:</strong> ' + nx.map(function (s) { return esc(name(s)) + ' <small>(' + IX.nx[s].map(function (x) { return esc((IX.nxl || {})[x] || x); }).join(', ') + ')</small>'; }).join('; ') + '. Monitor serum creatinine.</li>'); cktxt.push('Kidney injury warnings: ' + nx.map(name).join(', ')); }
      var dup = {}; all.forEach(function (s) { ((IX.g[s] || {}).m || []).forEach(function (x) { (dup[x] = dup[x] || []).push(s); }); });
      Object.keys(dup).forEach(function (x) { if (dup[x].length > 1) { ck.push('<li><strong>Same ingredient twice:</strong> ' + esc(x.replace(/-/g, ' ')) + ' (' + dup[x].map(name).map(esc).join(', ') + '). Check the total daily dose.</li>'); cktxt.push('Same ingredient twice: ' + x.replace(/-/g, ' ')); } });
      HE.forEach(function (x) { (x.h.ix || []).forEach(function (r) { var md = herbMeds(r, all); if (md.length) { ck.push('<li class="rxc-a-warn"><strong>' + esc(x.h.n) + ' with ' + md.map(name).map(esc).join(', ') + ':</strong> ' + esc(r.t) + '</li>'); cktxt.push(x.h.n + ' + ' + md.map(name).join(', ') + ': ' + r.t); } }); });
    }
    var lf0 = LAST.lf;
    if (lf0 && (lf0.altx > 1 || lf0.astx > 1) && HEP) { var lw = all.filter(function (s) { return HEP[s] && HEP[s].w; }); if (lw.length) { ck.push('<li class="rxc-a-warn"><strong>Raised ' + [lf0.altx > 1 ? 'SGPT ' + x1(lf0.altx) : '', lf0.astx > 1 ? 'SGOT ' + x1(lf0.astx) : ''].filter(Boolean).join(' and ') + '</strong> with ' + lw.length + ' medicine' + (lw.length > 1 ? 's' : '') + ' whose US labels warn of liver injury: ' + lw.map(name).map(esc).join(', ') + '. Each label\'s own rule is quoted under Liver in the summary.</li>'); cktxt.push('Raised transaminases with liver-injury warnings: ' + lw.map(name).join(', ')); } }
    var sev = hits.filter(function (x) { return (GR[IX.rows[x.i][1]] || GR.adjust)[2] >= 3; });
    sev.forEach(function (x) { var r = IX.rows[x.i], g = GR[r[1]] || GR.adjust; ck.push('<li class="rxc-a-warn"><span class="rxc-g ' + g[1] + '">' + g[0] + '</span> <strong>' + esc(name(x.a)) + ' + ' + esc(name(x.b)) + '</strong>: ' + esc(r[3]) + '</li>'); });
    var chk = al.concat(ck);
    if (chk.length) h += '<section class="rxc-card rxc-combo"><h2>Check before prescribing</h2><ul>' + chk.join('') + '</ul></section>';
    if (cktxt.length) { txt.push('', 'Kidney-relevant combinations:'); cktxt.forEach(function (t) { txt.push('- ' + t); }); }

    /* every interaction across the whole list */
    if (IX && IX.g && all.length > 1) {
      var cnt = {}; hits.forEach(function (x) { var g = (GR[IX.rows[x.i][1]] || GR.adjust)[0]; cnt[g] = (cnt[g] || 0) + 1; });
      h += '<details class="rxc-fold rxc-ixall" id="rxc-ix"><summary>All interactions in this list' + (hits.length ? ' (' + hits.length + ')' : ': none found') + '</summary>';
      if (hits.length) {
        h += '<p class="rxc-hint">' + ['Contraindicated', 'Avoid', 'Adjust or monitor', 'Minor'].filter(function (g) { return cnt[g]; }).map(function (g) { return cnt[g] + ' ' + g.toLowerCase(); }).join(' · ') + '. Kidney-relevant interactions first, then by grade. Every pair on the list was checked.</p><ul>' + hits.map(function (x) {
          var r = IX.rows[x.i], g = GR[r[1]] || GR.adjust;
          return '<li><span class="rxc-g ' + g[1] + '">' + g[0] + '</span>' + (x.ren ? ' <span class="rxc-kid">kidney-relevant</span>' : '') + ' <strong>' + esc(name(x.a)) + ' + ' + esc(name(x.b)) + '</strong>: ' + esc(r[3]) + ' <em>' + esc(r[4]) + '</em> <small>From the <a href="/drugs/' + esc(r[0]) + '#interactions">' + esc(name(r[0])) + '</a> monograph (' + esc(r[2]) + ').</small></li>';
        }).join('') + '</ul>';
        txt.push('', 'Interactions (' + hits.length + '):'); hits.forEach(function (x) { var r = IX.rows[x.i]; txt.push('- ' + name(x.a) + ' + ' + name(x.b) + ': ' + (GR[r[1]] || GR.adjust)[0] + ' — ' + r[3]); });
      } else h += '<p class="rxc-hint">No interaction between these medicines in the reviewed interaction lists. No result does not mean no interaction.</p>';
      h += '<p class="rxc-hint">Interactions come from the reviewed lists in each <a href="/drugs/">Drug Reference</a> monograph (the same data as the <a href="/drugs/interactions?d=' + all.map(encodeURIComponent).join(',') + '">Interaction Analyzer</a>). A medicine with no reviewed list is checked only through the other medicines\' lists.</p></details>';
    } else if (all.length > 1) h += '<p class="rxc-hint">' + (IX && IX.failed ? 'Interaction data could not load.' : 'Loading interactions…') + '</p>';

    /* per-medicine cards (folded) */
    h += '<details class="rxc-fold" id="rxc-detail"><summary>Full details for each ' + (HERB.length ? 'medicine, herb and supplement' : 'medicine') + ' (' + (all.length + HERB.length) + ')</summary>';
    all.forEach(function (s) {
      var d = BY[s], o = V[s], lv = o.lv, v = o.v, cur = CUR.indexOf(s) >= 0;
      var ixl = NIX[s] ? '<p class="rxc-hint"><a href="#rxc-ix">' + NIX[s] + ' interaction' + (NIX[s] > 1 ? 's' : '') + ' with this list</a></p>' : '';
      h += '<article class="rxc-drug ' + lv[1] + '" id="rxc-d-' + esc(s) + '"><header><span class="rxc-light" aria-hidden="true"><i></i><i></i><i></i></span><div><h3>' + esc(name(s)) + (DOSE[s] ? ' <small>' + esc(DOSE[s]) + '</small>' : '') + (cur ? ' <small>· current medicine</small>' : '') + '</h3>' +
        '<p><span class="rxc-tl ' + lv[1] + '">' + lv[0] + '</span> ' + esc(d ? o.sh : 'Renal Rx Check has no reviewed kidney dosing for this medicine yet. Check the kidney dosing section of its monograph and the full prescribing information.') + '</p></div></header>';
      if (!d) {
        var f = nxLine(s);
        h += (f ? '<dl class="rxc-facts">' + f + '</dl>' : '') + ixl + '<p class="rxc-links"><a href="/drugs/' + esc(s) + '#kidney-dosing">Monograph: kidney dosing</a> · <a href="/drugs/' + esc(s) + '#interactions">Interactions</a>' + (LAST.preg ? ' · <a href="/drugs/' + esc(s) + '#pregnancy">Pregnancy &amp; lactation</a>' : '') + '</p></article>';
        return;
      }
      if (v) {
        var bl = v.basis ? measureText(v,k) : '';
        h += '<div class="rxc-dose-box"><p class="rxc-where">' + esc(v.where) + (bl ? ' · <span>' + esc(bl) + '</span>' : '') + '</p><p>' + esc(v.t) + '</p></div>';
      }
      if (!dial && (d.hd || d.pd)) { var tl = ''; if (d.hd) tl += '<li><strong>Hemodialysis:</strong> ' + esc(d.hd.t) + '</li>'; if (d.pd) tl += '<li><strong>Peritoneal dialysis:</strong> ' + esc(d.pd.t) + '</li>'; if (d.crrt) tl += '<li><strong>CRRT:</strong> ' + esc(d.crrt.t) + '</li>'; h += '<details class="rxc-more"><summary>If the patient is on dialysis or CRRT</summary><ul>' + tl + '</ul></details>'; }
      h += '<dl class="rxc-facts">' + (d.dz ? '<dt>Dialyzable</dt><dd>' + esc(d.dz) + '</dd>' : '') + (d.mon ? '<dt>Monitoring</dt><dd>' + esc(d.mon) + '</dd>' : '') + (d.bn ? '<dt>Kidney measure in the label</dt><dd>' + esc(d.bn) + '</dd>' : '') + nxLine(s) + '</dl>' + ixl;
      h += '<p class="rxc-links"><a href="/drugs/' + esc(s) + '#kidney-dosing">Full monograph</a>' + (LAST.preg ? ' · <a href="/drugs/' + esc(s) + '#pregnancy">Pregnancy &amp; lactation</a>' : '') +
        d.calc.map(function (c) { return ' · <a href="' + esc(c[0]) + '">' + esc(c[1]) + ' calculator</a>'; }).join('') +
        (d.g.length ? ' · Patient guides: ' + d.g.map(function (g) { return '<a href="' + esc(g[1]) + '">' + esc(g[0]) + '</a>'; }).join(', ') : '') + '</p>';
      h += '<details class="rxc-src"><summary>Sources · reviewed ' + esc(fmtDate(d.rv)) + '</summary><ol>' + d.src.map(function (x) { return '<li>' + esc(x.c) + (x.u ? ' <a href="' + esc(x.u) + '" rel="noopener" target="_blank">Link</a>' : '') + '</li>'; }).join('') + '</ol><p>Reviewed by ' + esc(d.by) + '.</p></details></article>';
    });

    /* herbs, supplements and remedies */
    if (HERB.length) {
      h += '<h2 class="rxc-hh" id="rxc-herbs">Herbs and supplements</h2>';
      function herbBody(hb) {
        var b = '<p>' + esc(hb.t) + '</p>';
        (hb.ix || []).forEach(function (r) { var md = herbMeds(r, all); if (md.length) b += '<p class="rxc-warn"><strong>With ' + md.map(name).map(esc).join(', ') + ':</strong> ' + esc(r.t) + '</p>'; });
        return b;
      }
      HERB.forEach(function (it) {
        var id = 'rxc-h-' + it.replace(':', '-');
        if (it.charAt(0) === 'h') {
          var hb = HB[it.slice(2)], lv = LV[hb.l];
          h += '<article class="rxc-drug ' + lv[1] + '" id="' + esc(id) + '"><header><span class="rxc-light" aria-hidden="true"><i></i><i></i><i></i></span><div><h3>' + esc(hb.n) + '</h3><p><span class="rxc-tl ' + lv[1] + '">' + lv[0] + '</span> ' + esc(hb.sh) + '</p></div></header>' + herbBody(hb) +
            '<p class="rxc-links"><a href="/guides/herbal-nephropathy">Herbal Nephropathy guide</a></p><details class="rxc-src"><summary>Sources · reviewed ' + esc(fmtDate(DATA.herbRv)) + '</summary>' + srcList(hb.src.map(function (x) { return DATA.herbSrc[x]; })) + '<p>Reviewed by ' + esc(DATA.herbBy) + '.</p></details></article>';
        } else {
          var sl = it.slice(2), d = SUPBY[sl] || { n: sl, i: [] }, nt = DATA.snotes[sl], hs = herbsIn((d.i || []).join(' | ') + ' | ' + d.n), worst = null;
          hs.forEach(function (x) { if (!worst || RANK[x.l] > RANK[worst.l]) worst = x; });
          var lv = worst ? LV[worst.l] : LV2.sup;
          h += '<article class="rxc-drug ' + lv[1] + '" id="' + esc(id) + '"><header><span class="rxc-light" aria-hidden="true"><i></i><i></i><i></i></span><div><h3>' + esc(d.n) + ' <small>registered supplement</small></h3><p><span class="rxc-tl ' + lv[1] + '">' + lv[0] + '</span> ' +
            esc(worst ? 'Contains ' + hs.map(function (x) { return x.n; }).join(', ') : nt ? 'Reviewed kidney note below' : 'No reviewed kidney note; check the ingredients against the patient\'s kidney function') + '</p></div></header>';
          h += '<dl class="rxc-facts">' + ((d.i || []).length ? '<dt>Ingredients (FDA registration)</dt><dd>' + d.i.map(esc).join(', ') + '</dd>' : '') + ((d.co || []).length ? '<dt>Company</dt><dd>' + d.co.map(esc).join(', ') + '</dd>' : '') + ((d.r || []).length ? '<dt>Registration</dt><dd>' + d.r.map(esc).join(', ') + '</dd>' : '') + '</dl>';
          hs.forEach(function (hb) { h += '<div class="rxc-dose-box"><p class="rxc-where">Contains ' + esc(hb.n) + ' · <span class="rxc-tl ' + LV[hb.l][1] + '">' + LV[hb.l][0] + '</span></p>' + herbBody(hb) + '</div>'; });
          if (nt) h += '<div class="rxc-note"><h4>Reviewed kidney note</h4><p>' + esc(nt.sum) + '</p>' + (nt.cau.length ? '<ul>' + nt.cau.map(function (c) { return '<li>' + esc(c) + '</li>'; }).join('') + '</ul>' : '') + (nt.bl ? '<p><strong>Bottom line:</strong> ' + esc(nt.bl) + '</p>' : '') + '<details class="rxc-src"><summary>Sources · reviewed ' + esc(fmtDate(nt.rv)) + '</summary>' + srcList(nt.src) + '</details></div>';
          h += '<p class="rxc-links"><a href="/drugs/supplements/view?b=' + encodeURIComponent(sl) + '">Supplement page</a>' + (hs.length ? ' · <a href="/guides/herbal-nephropathy">Herbal Nephropathy guide</a>' : '') + '</p>' +
            (hs.length ? '<details class="rxc-src"><summary>Herb sources · reviewed ' + esc(fmtDate(DATA.herbRv)) + '</summary>' + srcList(hs.reduce(function (a, hb) { hb.src.forEach(function (x) { if (a.indexOf(x) < 0) a.push(x); }); return a; }, []).map(function (x) { return DATA.herbSrc[x]; })) + '</details>' : '') + '</article>';
        }
      });
    }
    h += '</details>';
    var DISC = 'For health professionals. Renal Rx Check checks kidney suitability (dosing by kidney clearance and dialysis, kidney injury warnings, interactions); its results are recommendations, and the prescriber decides. Liver dosing appears only if liver function was added, as US label text that is not physician-reviewed. It does not check heart or other organ-specific safety, allergies, pregnancy safety or the indication. The package insert of the product dispensed takes precedence; drugs with a narrow margin need measured levels. Not for poisoning or overdose. Confirm against the full prescribing information and clinical judgment.';
    h += '<p class="rxc-foot"><strong>Scope:</strong> ' + esc(DISC) + ' Kidney dosing reviewed ' + esc(fmtDate(DATA.oldest)) + ' to ' + esc(fmtDate(DATA.reviewed)) + '.</p>';
    txt.push('', DISC);
    out.innerHTML = h; out.setAttribute('data-text', txt.join('\n'));
    PDFD = { setting: setting, kfLine: kfLine, k: k, m: m, dial: dial, hasKf: hasKf, aki: LAST.aki, kp: LAST.kp, lf: LAST.lf, bl: ACT.length + ' item' + (ACT.length > 1 ? 's' : '') + ': ' + bl + (bi ? '; ' + bi : '') + '.',
      items: ACT.map(function (x) { return x.p; }), AP: AP, IXL: typeof IXL !== 'undefined' && IXL ? IXL : [], alerts: chk, disc: DISC,
      hits: hits.map(function (x) { var r = IX.rows[x.i]; return { g: (GR[r[1]] || GR.adjust)[0], ren: x.ren, a: name(x.a), b: name(x.b), t: r[3], act: r[4], from: name(r[0]) }; }),
      src: all.filter(function (s) { return BY[s]; }).map(function (s) { var d = BY[s]; return { n: name(s), rv: d.rv, by: d.by, src: d.src }; }) };
  }
  /* Clinical PDF (Dec 8 2026, Dr. Rivero approved): the shared medical-document layout in assets/rcm-pdf-kit.js
     (Care Loop header, patient box, numbered tables with status tags, signature line with PRC number, running
     headers and footers). Built in the browser from the summary on screen; nothing is uploaded. */
  var TONEOF = { 'l-avoid': 'danger', 'l-adjust': 'warn', 'l-none': 'ok', 'l-nodata': 'info', 'l-nr': 'neutral' };
  var GTONE = { 'Contraindicated': 'danger', 'Avoid': 'danger', 'Adjust or monitor': 'warn', 'Minor': 'info' };
  function noMark(t) { return String(t || '').replace(/[\u0001\u0002]/g, ''); }
  function makePdf() {
    var P = PDFD, K, C = RCMPdf.C, today = new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });
    var k = P.k, sexN = k.sex === 'f' ? 'Female' : k.sex === 'm' ? 'Male' : '';
    var scr = $('rxc-scr').value.trim() ? $('rxc-scr').value.trim() + ($('rxc-scru').value === 'umol' ? ' µmol/L' : ' mg/dL') : '';
    K = RCMPdf.create({ kicker: 'Renal Rx Check · kidney dose and safety', title: 'Renal Rx Check Summary', subtitle: 'Recommended adjustments before prescribing',
      label: 'Renal Rx Check Summary', date: today,
      disclaimer: 'Recommendations on kidney suitability for the prescriber, who decides. Confirm against the full prescribing information. Not evaluated as a medical device.' });
    K.header();
    var F = [['Patient', ''], ['Age / sex', [k.age != null ? k.age + ' years' : '', sexN].filter(Boolean).join(', ')], ['Weight', k.wt != null ? k.wt + ' kg' + (k.ht ? ' · ' + k.ht + ' cm' : '') : ''], ['Serum creatinine', scr],
      ['eGFR', k.egfr != null ? r0(k.egfr) + ' mL/min/1.73 m²' + (k.egfrTyped ? ' (typed)' : ' (CKD-EPI 2021)') : 'Not calculated'],
      ['CrCl', k.crcl != null ? r0(k.crcl) + ' mL/min' + (k.crclTyped ? ' (typed)' : ' (Cockcroft–Gault, ' + (k.wUsed === 'ibw' ? 'ideal' : k.wUsed === 'adj' ? 'adjusted' : 'actual') + ' weight)') : 'Not calculated'],
      ['Setting', P.setting + (P.aki ? ' · AKI / changing creatinine' : '')], ['Serum potassium', P.kp != null ? P.kp + ' mmol/L' : 'Not entered']];
    if (P.lf && P.lf.any) F.push(['Liver', [P.lf.cp ? 'Child-Pugh ' + P.lf.cp + ' (' + P.lf.score + ' points)' : '', P.lf.altx != null ? 'SGPT ' + x1(P.lf.altx) : '', P.lf.astx != null ? 'SGOT ' + x1(P.lf.astx) : ''].filter(Boolean).join(' · ')]);
    if (LAST.preg) F.push(['Pregnancy', 'Pregnant or breastfeeding (not graded here)']);
    F.push(['Date', today]);
    while (F.length % 4) F.push(['', ' ']);
    K.fields(F, 4);
    K.callout({ tone: P.items.some(function (x) { return x.lv[1] === 'l-avoid'; }) ? 'danger' : P.items.some(function (x) { return x.lv[1] === 'l-adjust'; }) ? 'warn' : 'ok', title: 'Bottom line', text: P.bl });
    var sec = 0;
    K.section('Action list, with reasons', ++sec, 30);
    var SKIP = /^(Per indication; (the reviewed kidney dosing sets no|no kidney-specific limit)|No specific meal, time-of-day or dialysis timing)/;
    function reasons(x) {
      var seen = {}, out = [];
      x.A.forEach(function (a) { a[1].forEach(function (y) {
        var t = noMark(y[0]).trim(), why = (y[1] || '').trim();
        if (!t || SKIP.test(t) || (!P.dial && /^If dialysis starts:/.test(t)) || /^Interaction with /.test(why) || seen[t]) return; seen[t] = 1;
        if (t.length > 320) t = t.slice(0, 320).replace(/\s+\S*$/, '') + '…';
        if (why.length > 180) why = why.slice(0, 180).replace(/\s+\S*$/, '') + '…';
        out.push(a[0] + ': ' + t + (why && why !== t ? ' Why: ' + why : ''));
      }); });
      return out;
    }
    K.table([{ h: 'Status', w: 22 }, { h: 'Medicine', w: 34 }, { h: 'Recommendation and reasons' }, { h: 'Your decision', w: 32 }], P.items.map(function (x) {
      var dk = x.s && DEC[x.s], ixs = x.ix.map(function (i) { return i.g + ' with ' + i.o + (i.d ? ' (decision: ' + i.d + ')' : ''); }).join('; ');
      return [{ tag: { t: x.lv[0], tone: TONEOF[x.lv[1]] || 'neutral' } }, { t: x.nm, b: true, sub: x.sub }, { t: noMark(x.line), b: true, lines: reasons(x), note: ixs ? 'Interactions: ' + ixs : '' },
        dk ? { t: DECN[dk], b: true, color: dk === 'stop' ? C.red : C.ink, sub: dk === 'adjust' ? (ADJ[x.s] || 'adjusted dose not typed') : '' } : { t: x.s && (x.lv[1] === 'l-adjust' || x.lv[1] === 'l-avoid') ? 'Not decided' : '–', color: C.muted }];
    }), { size: 7.4 });
    var decided = P.AP.some(function (r) { return r.dk; }) || P.IXL.length;
    if (decided) {
      K.section('Adjusted prescription', ++sec, 24);
      K.table([{ h: 'Medicine', w: 52 }, { h: 'Dose and frequency' }, { h: 'Status', w: 34 }], P.AP.map(function (r) {
        return [{ t: name(r.s), b: true }, r.dk === 'stop' ? { t: 'Stopped', color: C.red, b: true } : { t: r.dose || (r.dk === 'adjust' ? 'Adjusted dose not typed yet' : r.undec ? 'No decision yet' : 'As intended'), b: r.dk === 'adjust' },
          { tag: { t: r.dk === 'stop' ? 'Stopped' : r.dk === 'adjust' ? 'Adjusted' : r.undec ? 'Undecided' : 'Unchanged', tone: r.dk === 'stop' ? 'danger' : r.dk === 'adjust' ? 'warn' : r.undec ? 'info' : 'ok' } }];
      }), { size: 7.6, after: P.IXL.length ? 2 : 5 });
      if (P.IXL.length) K.list(P.IXL.map(function (t) { var i = t.indexOf(': '); return '<b>' + t.slice(0, i + 1) + '</b> ' + t.slice(i + 2); }), { size: 7.6 });
    }
    if (P.alerts.length) { K.section('Check before prescribing', ++sec, 20); K.callout({ tone: 'warn', items: P.alerts.map(function (a) { return RCMPdf.clean(a); }), size: 7.6 }); }
    if (P.hits.length) {
      K.section('Interactions in this list (' + P.hits.length + ')', ++sec, 24);
      K.table([{ h: 'Grade', w: 30 }, { h: 'Medicines', w: 42 }, { h: 'Effect and action' }], P.hits.map(function (h) {
        return [{ tag: { t: h.g, tone: GTONE[h.g] || 'neutral' }, t: h.ren ? 'kidney-relevant' : '', color: C.muted }, { t: h.a + ' + ' + h.b, b: true, sub: 'From the ' + h.from + ' monograph' }, { t: h.t, sub: h.act }];
      }), { size: 7.2 });
    }
    var lim = document.querySelectorAll('#rxc-limits li'), beta = $('rxc-beta');
    if (lim.length) {
      K.section('Limits and responsibilities', ++sec, 24);
      if (beta) K.para(beta.textContent.replace(/^\s*Beta\s*/, ''), { size: 7.4, color: C.muted, after: 2 });
      K.list(Array.prototype.map.call(lim, function (li) { var b = li.querySelector('strong'), t = li.textContent.trim(); return b ? '<b>' + b.textContent.trim() + '</b> ' + t.slice(b.textContent.trim().length).trim() : t; }), { numbered: true, size: 7.2 });
    }
    K.ensure(40);
    K.writeBox('Prescriber notes', 2);
    K.signature([{ label: 'Prescriber (name and signature)' }, { label: 'PRC license no.' }, { label: 'Date', value: today }]);
    var seen = {}, refs = [];
    P.src.forEach(function (d) { (d.src || []).forEach(function (x) { if (!seen[x.c]) { seen[x.c] = 1; refs.push(x.c + (x.u && x.c.indexOf(x.u) < 0 && !/doi\.org/.test(x.c) ? ' ' + x.u : '')); } }); });
    if (refs.length) K.references(refs, 'Sources for the kidney dosing above · reviewed ' + fmtDate(DATA.oldest) + ' to ' + fmtDate(DATA.reviewed));
    K.para(P.disc, { size: 6.6, color: C.muted, after: 0 });
    K.finish('rx-check-summary-' + new Date().toISOString().slice(0, 10) + '.pdf');
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#rxc-"]'); if (!a) return;
    var t = document.getElementById(a.getAttribute('href').slice(1));
    for (var n = t; n; n = n.parentElement) if (n.tagName === 'DETAILS') n.open = true;
  });
  function fmtDate(s) { var p = String(s || '').split('-'); if (p.length !== 3) return s; return new Date(+p[0], +p[1] - 1, +p[2]).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }); }

  /* ───────── start from a prescription: paste, PDF or photo (OCR by med-scheduler-import.js), samples ─────────
     Everything stays in this page's memory. Only fields that are still empty are filled; the reader checks them. */
  var SAMPLES = {
    ckd: 'Sample patient (fictional)\nAge/Sex: 68 / M\nWeight: 62 kg   Height: 165 cm\nCreatinine: 1.8 mg/dL\n\nRx\n1. Metformin 500 mg tablet, 1 tab BID with meals\n2. Neurontin 300 mg capsule, 1 cap at bedtime\n3. Losartan 50 mg tablet, 1 tab OD\n4. Spironolactone 25 mg tablet, 1 tab OD\n5. Ibuprofen 400 mg tablet, 1 tab TID PRN for pain\n6. Furosemide 40 mg tablet, 1 tab OD\n7. Omeprazole 20 mg capsule, 1 cap OD before breakfast\n\nAlso taking (self-started): sambong capsule daily, star fruit juice',
    hd: 'Sample patient (fictional)\nAge/Sex: 59 / F\nWeight: 55 kg\nOn hemodialysis, Mon-Wed-Fri\n\nRx\n1. Gabapentin 100 mg capsule, 1 cap after each HD\n2. Enoxaparin 40 mg SC once daily\n3. Allopurinol 100 mg tablet, 1 tab OD\n4. Famotidine 20 mg tablet, 1 tab OD\n5. Sevelamer 800 mg tablet, 1 tab TID with meals\n6. Amlodipine 10 mg tablet, 1 tab OD',
    tx: 'Sample patient (fictional), kidney transplant recipient\nAge/Sex: 45 / M\nWeight: 70 kg   Height: 172 cm\nCreatinine: 1.4 mg/dL   Potassium: 5.2 mmol/L\n\nRx\n1. Clarithromycin 500 mg tablet, 1 tab BID for 7 days\n2. Valganciclovir 450 mg tablet, 1 tab OD\n3. Tacrolimus 1 mg capsule, 2 caps BID\n4. Mycophenolate mofetil 500 mg tablet, 2 tabs BID\n5. Prednisone 5 mg tablet, 1 tab OD'
  };
  var ALIAS = { 'acetylsalicylic acid': 'aspirin', 'coq10': 'ubidecarenone', 'coenzyme q10': 'ubidecarenone', 'co trimoxazole': 'sulfamethoxazole-trimethoprim', 'cotrimoxazole': 'sulfamethoxazole-trimethoprim', 'tmp smx': 'sulfamethoxazole-trimethoprim', 'smx tmp': 'sulfamethoxazole-trimethoprim', 'kcl': 'potassium-chloride', 'pip tazo': 'piperacillin-tazobactam', 'mmf': 'mycophenolate-mofetil', 'tenofovir': 'tenofovir-disoproxil', 'tdf': 'tenofovir-disoproxil', 'hctz': 'hydrochlorothiazide', 'alendronate': 'alendronic-acid', 'sacubitril': 'sacubitril-valsartan' };
  var STOPW = /^(tab|tabs|tablet|tablets|cap|caps|capsule|capsules|daily|once|twice|with|after|before|meals|meal|bedtime|night|morning|noon|pain|fever|sachet|syrup|drops|cream|oral|take|give|dose|hours|days|week|weeks|each|days|patient|sample|weight|height|creatinine|sex|male|female|date|name|address|disp|refills|sig)$/;
  var TERMS = null, TMAP = {};
  function terms() {
    if (TERMS) return Promise.resolve(TERMS);
    return Promise.all([loadIdx(), loadSup()]).then(function (r) {
      var idx = r[0], sup = r[1] || [], t = [], seen = {}, gen = {};
      function add(term, s, brand) {
        term = nrm(term); if (term.length < 3 || STOPW.test(term) || seen[term]) return;
        if (brand) {
          if (term.length < 4 || !/[a-z]{4}/.test(term)) return;
          /* a "brand" that is a generic name plus a salt (a registry swap, e.g. brand "Losartan Potassium") must not win over the generic */
          var w = term.split(' '); if (w.length > 1 && (gen[w[0]] || gen[w[0] + ' ' + w[1]])) return;
        } else { gen[term] = 1; if (!TMAP[term]) TMAP[term] = s; }
        seen[term] = 1; t.push({ t: term, s: s, b: brand ? 1 : 0 });
      }
      DATA.drugs.forEach(function (d) { add(d.n, d.s); });
      idx.forEach(function (d) { idxBy[d.s] = d; add(d.n, d.s); });
      Object.keys(ALIAS).forEach(function (a) { if (BY[ALIAS[a]] || idxBy[ALIAS[a]]) add(a, ALIAS[a]); });
      idx.forEach(function (d) { (d.b || []).forEach(function (b) { add(b, d.s, 1); }); });
      (DATA.herbs || []).forEach(function (h) { h.aka.forEach(function (a) { add(a, 'h:' + h.id); }); });
      /* registered supplement brands: used only when a line names no medicine */
      sup.forEach(function (d) { var n = nrm(d.n); if (n.length >= 5 && /[a-z]{4}/.test(n) && !seen[n]) { seen[n] = 1; t.push({ t: n, s: 's:' + d.s, b: 1, sp: 1 }); } });
      t.sort(function (a, b) { return b.t.length - a.t.length; });
      return (TERMS = t);
    });
  }
  /* devices and test supplies on a prescription are not medicines */
  var DEVICE = /\b(glucose (meter|monitoring|test)|glucometer|test strips?|strips and lancets|lancets?|lancing device|pen needles|insulin needles|sensors?|syringes? only|freestyle libre)\b/i;
  function comboSlug(list) { var k = list.map(function (h) { return h.s; }).sort().join('-'); return (BY[k] || idxBy[k]) ? k : null; }
  function covers(combo, s) { var n = ' ' + nrm(name(combo)) + ' ', g = nrm(name(s)); return /^co /.test(g) || n.indexOf(' ' + g + ' ') >= 0; }
  var COMBOS = null;
  /* the combination product whose every ingredient is named on the line (most ingredients wins) */
  function comboOn(nl) {
    if (!COMBOS) { COMBOS = []; Object.keys(idxBy).forEach(function (k) { var n = idxBy[k].n; if (/ \+ /.test(n)) COMBOS.push({ s: k, p: n.split(' + ').map(nrm) }); }); }
    var best = null;
    COMBOS.forEach(function (c) { if ((!best || c.p.length > best.p.length) && c.p.every(function (x) { return x.length > 2 && nl.indexOf(' ' + x + ' ') >= 0; })) best = c; });
    return best;
  }
  var SALT = /([A-Za-z]{4,})[ \t]+(calcium|sodium|potassium|magnesium)\b/gi, MINERAL = /^(zinc|selenium|calcium|magnesium|iron|vitamin|multivitamin|folic|chromium|glucosamine|chondroitin|copper)/;
  var SIGW = /^(daily|morning|evening|night|nightly|bedtime|meals|breakfast|lunch|dinner|needed|weekly|monthly|tablets?|capsules?|orally|times|hours|before|after|days|weeks|months?|dialysis|sessions?|alternate|continue|maintenance)$/i;
  /* Words that open or fill a Sig, never a medicine name (Jan 1 2027). A line after a recognized medicine that opens with any
     other word, and looks like a prescription line, is reported as not recognized instead of being taken for a wrapped Sig. */
  var SIGV = /^(?:sig|take|taken|taking|give|given|inject|injected|apply|instill|inhale|spray|chew|dissolve|dissolved|swallow|drink|mix|mixed|use|add|start|started|stop|hold|held|skip|then|and|or|plus|with|without|within|while|when|whenever|if|for|from|to|until|till|up|by|on|off|in|into|at|as|per|every|each|once|twice|thrice|one|two|three|four|five|six|half|quarter|first|second|third|last|next|full|same|other|alternate|daily|day|days|week|weeks|weekly|month|months|monthly|hour|hours|hourly|minute|minutes|morning|noon|afternoon|evening|night|nightly|bedtime|midnight|today|tomorrow|before|after|during|between|breakfast|lunch|dinner|supper|snack|meal|meals|food|milk|water|juice|glass|empty|stomach|mouth|orally|oral|sublingual|subcutaneous|subcutaneously|intravenous|intravenously|intramuscular|topical|topically|rectal|nasal|left|right|both|eye|eyes|ear|ears|affected|area|site|tab|tabs|tablet|tablets|cap|caps|capsule|capsules|sachet|sachets|puff|puffs|drop|drops|vial|vials|ampule|ampoule|ampules|bottle|box|pen|pens|patch|unit|units|dose|doses|dosing|dosage|total|max|maximum|minimum|not|more|less|than|about|only|also|again|increase|increased|increasing|decrease|decreased|reduce|reduced|titrate|taper|repeat|repeated|continue|continued|continuous|maintain|maintenance|resume|adjust|adjusted|target|goal|check|recheck|monitor|follow|return|avoid|limit|may|must|should|will|can|please|the|this|that|these|a|an|it|is|are|be|of|per|via|pain|fever|cough|itching|itch|headache|dizziness|nausea|vomiting|swelling|edema|cramps|constipation|allergy|allergies|hypertension|diabetes|anemia|gout|infection|blood|pressure|sugar|glucose|heart|kidney|needed|necessary|prn|od|bid|tid|qid|qam|qpm|qhs|hs|ac|pc|tiw|weekday|dialysis|hemodialysis|session|sessions|post|pre|non|monday|tuesday|wednesday|thursday|friday|saturday|sunday|mon|tue|wed|thu|fri|sat|sun|mwf|tths|refill|refills|quantity|qty|dispense|disp|supply|good|valid|generic|brand|equivalent|substitute|inom|inumin|uminom|isang|dalawang|dalawa|tatlong|beses|araw|gabi|umaga|tanghali|hapon|bago|pagkatapos|kumain|kain|tuwing|kada|kung|para|sa|ng|ang|matulog|oras|linggo|buwan|injection|solution|suspension|cream|ointment|gel|syrup|powder|treat|contact|clinic|call|notify|hospital|doctor|physician|nephrologist|refrigerate|store|rinse|shake|insert|remove|wear|keep|see|bring|consult|emergency|seizure|sleep|sleeping|rash|breath|breathing|hyperkalemia|anticoagulation|supplement|binder)$/i;
  var RXQ = /(?:\d|½|\b(?:one|two|half)\b)[\d.,\/\s]*(?:mg|mcg|µg|ug|g|gm|ml|iu|units?|u|meq|mmol|%|tabs?|tablets?|caps?|capsules?|sachets?|puffs?|drops?|vials?|ampules?|ampoules?)(?![a-z])|\b(?:od|bid|tid|qid|prn|qam|qpm|qhs|hs|tiw|once|twice|daily|weekly|monthly|every|q\d+h?)\b/i;
  function unknownRx(line) {
    var t = String(line).replace(/^[\s\d.)(\-–•*#]+/, ''), w = t.match(/^[A-Za-z][A-Za-z\-']*(?:\s+[A-Za-z][A-Za-z\-']*)*/), ws = w ? w[0].split(/\s+/) : [];
    if (/^(?:take|give|inject|add|start|inom|uminom)$/i.test(ws[0] || '') && ws[1] && ws[1].length >= 5 && !SIGV.test(ws[1])) { t = t.replace(/^\S+\s+/, ''); ws.shift(); }
    if (!ws.length || ws[0].length < 4 || SIGV.test(ws[0]) || SIGW.test(ws[0])) return false;
    if (RXQ.test(t.slice(ws[0].length))) { var k = 0; while (k < ws.length && !SIGV.test(ws[k])) k++; return k <= 4; }   /* name, then a strength, a quantity or a frequency */
    if (/\d/.test(t)) return false;
    return ws.length === 1 ? ws[0].length > 4 : ws.length === 2 && !SIGV.test(ws[1]) && !/^[A-Z]\S* [A-Z]/.test(t);
  }
  var NOTMED = /^\s*(pt\b|mr\.?\s|mrs\.?\s|ms\.?\s|age|sex|name|patient|sample|weight|wt\b|height|ht\b|creatinine|crea\b|s\.?\s*cr|scr\b|egfr|crcl|k\+?\s*[:=]|potassium\s*[:=]|serum|date|diagnosis|dx\b|address|lic|ptr|s2|on (hemo|peritoneal)|rx\s*$|signature|prescriber|clinic)/i;
  /* Ages written on a prescription: "Age: 16", "Age/Sex: 16/F", "Sex/Age: F/16", "16 y/o", "16yo", "16 yrs", "16 years",
     "16-year-old", "8 months", "1 yr 6 mos", "16/F". Returns every distinct age found (in years) so two different ages are
     reported, not guessed between. Sig and dose lines are skipped ("for 2 years", "over 65 years old"). */
  var AGEU = '(y\\.?\\s*\\/?\\s*o\\.?|yo|yrs?\\.?|years?|year|y|mos?\\.?|months?|m\\.?\\s*\\/\\s*o|wks?|weeks?|days?|d)';
  function ageYears(n, u) {
    u = String(u || '').toLowerCase().replace(/[\s.]/g, '');
    if (/^(mos?|months?|m\/o)$/.test(u)) return n / 12;
    if (/^(wks?|weeks?)$/.test(u)) return n / 52;
    if (/^(days?|d)$/.test(u)) return n / 365;
    return n;
  }
  function ageText(y) { return y >= 2 ? Math.floor(y) + ' years' : y >= 1 ? Math.round(y * 12) + ' months' : Math.max(0, Math.round(y * 12)) + ' months'; }
  function findAges(txt) {
    var out = [], seen = {};
    function add(y, raw) { if (!isFinite(y)) return; var key = Math.round(y * 100) / 100; if (seen[key] != null) return; seen[key] = 1; out.push({ y: y, raw: raw.replace(/\s+/g, ' ').trim() }); }
    var DOSELINE = /\b(mg|mcg|µg|ml|units?|iu|tabs?|tablets?|caps?|capsules?|sig|take|daily|bid|tid|od|prn|every|for \d)\b/i;
    String(txt).split(/\n/).forEach(function (line) {
      var m, lab = false, re;
      re = new RegExp('\\bage\\b\\s*(?:\\/\\s*sex\\b)?\\s*[:\\-=]?\\s*(\\d{1,3}(?:[.,]\\d+)?)\\s*(?:' + AGEU + '\\b\\.?(?:\\s*old)?)?(?:\\s*,?\\s*(\\d{1,2})\\s*(mos?|months?)\\b)?', 'gi');
      while ((m = re.exec(line))) { lab = true; var y = ageYears(parseFloat(m[1].replace(',', '.')), m[2]); if (m[3]) y += (+m[3]) / 12; add(y, m[0]); }
      re = /\bsex\s*\/\s*age\s*[:\-=]?\s*(?:m|f|male|female)\s*\/\s*(\d{1,3})\b/gi;
      while ((m = re.exec(line))) { lab = true; add(+m[1], m[0]); }
      if (lab || DOSELINE.test(line)) return;
      re = new RegExp('(^|[^\\w>≥<≤])(\\d{1,3})\\s*-?\\s*(y\\.?\\s*\\/?\\s*o\\.?|yo|yrs?\\.?|years?|year|mos?\\.?|months?|m\\.?\\s*\\/\\s*o)(?:\\s*-?\\s*old)?(?:\\s*,?\\s*(\\d{1,2})\\s*(mos?|months?)\\b)?(?![\\w\\/])', 'gi');
      while ((m = re.exec(line))) {
        var before = line.slice(0, m.index + m[1].length);
        if (/\b(for|x|since|past|over|above|under|below|than|aged|within|last|ago)\s*$/i.test(before) || /^\s*(ago|of|after|before)\b/i.test(line.slice(m.index + m[0].length))) continue;
        var y2 = ageYears(+m[2], m[3]); if (m[4]) y2 += (+m[4]) / 12; add(y2, m[0].slice(m[1].length));
      }
      re = /(?:^|[\s,;(])(\d{1,3})\s*\/\s*(m|f|male|female)\b/gi;
      while ((m = re.exec(line))) add(+m[1], m[0]);
    });
    return out;
  }
  /* fill an empty field; a field that already holds a different value is never overwritten: the difference is listed */
  function fillOrAsk(o) {
    var el = $(o.id); if (!el || o.v == null || !isFinite(o.v)) return;
    var cur = o.cur ? o.cur() : el.value;
    if (cur === '' || cur == null) { (o.set || function () { el.value = String(o.v); })(); o.filled.push(o.label); return; }
    if (o.same ? o.same(cur) : Math.abs(parseFloat(cur) - o.v) < 1e-9) return;
    PCONF.push({ id: o.id, lab: o.lab, kind: 'diff', p: o.show, c: o.showCur ? o.showCur(cur) : cur, use: o.set || function () { el.value = String(o.v); } });
  }
  /* eGFR and CrCl the form would calculate now (adult inputs only), using the pasted creatinine when the paste has one */
  var PSCR = null;
  function calcNow() {
    var C = window.DosisClearance; if (!C) return {};
    var scr = PSCR ? PSCR.mg : num('rxc-scr'); if (!PSCR && scr != null && $('rxc-scru').value === 'umol') scr = scr / 88.4;
    var use = $('rxc-wuse').value, wt = num('rxc-wt'), ht = num('rxc-ht'), sex = $('rxc-sex').value, w = wt;
    if (use !== 'actual' && ht && ht >= 152.4 && sex) { var ibw = (sex === 'f' ? 45.5 : 50) + 2.3 * (ht / 2.54 - 60); w = use === 'ibw' ? ibw : (wt && wt > ibw ? ibw + 0.4 * (wt - ibw) : Math.min(wt || ibw, ibw)); }
    var e = C.estimate(num('rxc-age'), sex, scr, wt, ht), cg = C.estimate(num('rxc-age'), sex, scr, w);
    return { egfr: e.egfr, crcl: cg.crcl };
  }
  function scrShow() { var v = $('rxc-scr').value; return v === '' ? '' : v + ($('rxc-scru').value === 'umol' ? ' µmol/L' : ' mg/dL'); }
  function kfSame(a, b) { return Math.round(a) === Math.round(b) && bandOf(a) === bandOf(b); }
  function kfPaste(o) {
    var el = $(o.id), ti = num(o.id), openD = function () { el.closest('details').open = true; };
    var set = function () { el.value = String(o.v); openD(); $('rxc-confirm-method').checked = false; };
    if (o.v != null) {
      if (ti != null && !kfSame(ti, o.v)) { openD(); PCONF.push({ id: o.id, lab: o.lab, kind: 'diff', p: String(o.v), c: String(ti), use: set }); return; }
      if (o.calc != null && !kfSame(o.calc, o.v)) {
        PCONF.push({ id: o.id, lab: o.lab, kind: 'calc', p: String(o.v), cv: r0(o.calc), how: o.how, src: o.src, use: set, keep: function () { el.value = ''; } }); return; }
      if (ti == null && o.calc == null) { set(); o.filled.push(o.lab + ' ' + o.v); }
      return;
    }
    if (ti != null) PCONF.push({ id: o.id, lab: o.lab, kind: 'stale', c: String(ti), what: o.lab, calc: o.calc != null ? r0(o.calc) : null, how: o.how, keepT: 'Keep ' + ti + ' for this patient', clearT: o.calc != null ? 'Clear it (use the calculated ' + r0(o.calc) + ')' : 'Clear it' });
  }
  function readPatient(txt, filled, skipped) {
    $('rxc-confirm-method').checked=false;
    PCONF = []; PSCR = null;
    var m, num1 = function (x) { return parseFloat(String(x).replace(',', '.')); };
    var ages = findAges(txt), ageEl = $('rxc-age');
    if (ages.length > 1) PCONF.push({ id: 'rxc-age', lab: 'Age', kind: 'multi', opts: ages, c: ageEl.value });
    else if (ages.length === 1) {
      var y = ages[0].y, yi = Math.floor(y + 1e-9);
      if (y > 120) skipped.push('age ' + ages[0].raw + ' (check it)');
      else fillOrAsk({ id: 'rxc-age', v: yi, label: 'age ' + ageText(y) + (y < 18 ? ' (under 18)' : ''), lab: 'Age', show: ageText(y), showCur: function (c) { return c + ' years'; }, filled: filled });
    } else if (ageEl.value !== '') PCONF.push({ id: 'rxc-age', lab: 'Age', kind: 'stale', c: ageEl.value });
    if (!ages.length && /\b(dob|d\.o\.b\.?|date of birth|birth\s*date|birthday)\b/i.test(txt)) skipped.push('date of birth found but no age (type the age)');
    if ((m = txt.match(/\bage\s*\/\s*sex\s*[:\-]?\s*\d{1,3}\s*\/\s*(m|f|male|female)\b/i)) || (m = txt.match(/\bsex\s*(?:\/\s*age)?\s*[:\-]\s*(m|f|male|female)\b/i)) || (m = txt.match(/(?:^|[\s,;(])\d{1,3}\s*\/\s*(m|f|male|female)\b/i)) || (m = txt.match(/\b(male|female)\b/i))) {
      var sx = m[1].charAt(0).toLowerCase(), SXN = { f: 'female', m: 'male' };
      fillOrAsk({ id: 'rxc-sex', v: 1, label: SXN[sx], lab: 'Sex', show: SXN[sx], showCur: function (c) { return SXN[c] || c; }, filled: filled, same: function (c) { return c === sx; }, set: function () { $('rxc-sex').value = sx; } });
    }
    if ((m = txt.match(/\b(?:weight|wt|bw)\.?\s*[:\-=]?\s*(\d{1,3}(?:[.,]\d)?)\s*(kgs?|lbs?)?\b/i))) { var w = num1(m[1]); if (/lb/i.test(m[2] || '')) w = Math.round(w * 0.4536 * 10) / 10;
      if (w >= 20 && w <= 350) fillOrAsk({ id: 'rxc-wt', v: w, label: 'weight ' + w + ' kg', lab: 'Weight', show: w + ' kg', showCur: function (c) { return c + ' kg'; }, filled: filled });
      else skipped.push('weight ' + w + ' kg (outside the adult range of 20 to 350 kg)'); }
    if ((m = txt.match(/\b(?:height|ht)\.?\s*[:\-=]?\s*(\d{2,3}(?:[.,]\d)?)\s*cm\b/i))) { var hgt = num1(m[1]);
      if (hgt >= 100 && hgt <= 230) fillOrAsk({ id: 'rxc-ht', v: hgt, label: 'height ' + hgt + ' cm', lab: 'Height', show: hgt + ' cm', showCur: function (c) { return c + ' cm'; }, filled: filled });
      else skipped.push('height ' + hgt + ' cm (outside 100 to 230 cm)'); }
    var scrFound = false, pasteScr = null, hadScr = $('rxc-scr').value !== '';
    if ((m = txt.match(/\b(?:serum\s+)?(?:creatinine|crea|s\.?\s*cr|scr)\b\.?\s*[:\-=]?\s*(\d+(?:[.,]\d+)?)\s*(mg\s*\/\s*dl|[uµμ]mol\s*\/\s*l)?/i))) {
      var c = num1(m[1]), um = /mol/i.test(m[2] || '') || (!m[2] && c > 20), cu = um ? 'umol' : 'mg', cmg = um ? c / 88.4 : c;
      if (c > 0) { scrFound = true; pasteScr = c + (um ? ' µmol/L' : ' mg/dL'); PSCR = { mg: cmg };
        fillOrAsk({ id: 'rxc-scr', v: c, label: 'creatinine ' + c + (um ? ' µmol/L' : ' mg/dL'), lab: 'Creatinine', show: c + (um ? ' µmol/L' : ' mg/dL'), filled: filled,
          showCur: function (v) { return v + ($('rxc-scru').value === 'umol' ? ' µmol/L' : ' mg/dL'); },
          same: function (v) { var x = parseFloat(v); if ($('rxc-scru').value === 'umol') x = x / 88.4; return Math.abs(x - cmg) < 0.005; },
          set: function () { $('rxc-scr').value = String(c); $('rxc-scru').value = cu; } }); }
    }
    /* eGFR / CrCl (Dr. Rivero, Dec 16 2026: with creatinine 1.0 mg/dL on screen a pasted "eGFR: 22" was skipped, the
       calculated 82 was kept and metformin showed Usual dose). A pasted value is compared with what the screen would use:
       a typed or earlier-pasted value, else the value calculated from creatinine (the pasted creatinine if the paste has one).
       Any difference is listed with both values; a typed value left from before the paste must be confirmed too. */
    var pe = null, pc = null;
    if ((m = txt.match(/\begfr\b[^0-9\n]{0,20}(\d{1,3}(?:[.,]\d)?)/i))) { pe = num1(m[1]); if (!(pe >= 0 && pe <= 200)) { skipped.push('eGFR ' + pe + ' (outside 0 to 200)'); pe = null; } }
    if ((m = txt.match(/\bcrcl\b[^0-9\n]{0,20}(\d{1,3}(?:[.,]\d)?)/i))) { pc = num1(m[1]); if (!(pc >= 0 && pc <= 250)) { skipped.push('CrCl ' + pc + ' (outside 0 to 250)'); pc = null; } }
    var est = calcNow(), scrSrc = scrFound && pasteScr != null ? 'the pasted creatinine (' + pasteScr + ')' : 'the creatinine on screen (' + scrShow() + ')';
    kfPaste({ id: 'rxc-egfr-in', lab: 'eGFR', v: pe, calc: est.egfr, how: 'CKD-EPI 2021', src: scrSrc, filled: filled, hadScr: hadScr });
    kfPaste({ id: 'rxc-crcl-in', lab: 'CrCl', v: pc, calc: est.crcl, how: 'Cockcroft–Gault', src: scrSrc, filled: filled, hadScr: hadScr });
    /* creatinine typed before this paste, and the paste has no creatinine, eGFR or CrCl: confirm it belongs to this patient */
    if (hadScr && !scrFound && pe == null && pc == null) PCONF.push({ id: 'rxc-scr', lab: 'Creatinine', kind: 'stale', c: scrShow(), what: 'creatinine, eGFR or CrCl', keepT: 'Keep ' + scrShow() + ' for this patient', clearT: 'Clear the creatinine' });
    if ((m = txt.match(/\b(?:serum\s+)?(?:potassium|k\+?)\s*[:\-=]?\s*(\d(?:[.,]\d)?)\s*(?:mmol|meq|mEq)/i) || txt.match(/\bpotassium\s*[:=]\s*(\d(?:[.,]\d)?)\b/i))) { var kp = num1(m[1]); if (kp >= 1.5 && kp <= 9) fillOrAsk({ id: 'rxc-k', v: kp, label: 'potassium ' + kp + ' mmol/L', lab: 'Potassium', show: kp + ' mmol/L', showCur: function (c) { return c + ' mmol/L'; }, filled: filled }); }
    var cur = (root.querySelector('input[name=rxc-mod]:checked') || {}).value || 'none', mod = '';
    if (/transplant/i.test(txt)) mod = 'tx';
    else if (/\b(hemodialysis|haemodialysis|on HD|post[- ]?HD|after (?:each )?HD|HD days?|maintenance HD)\b/i.test(txt)) mod = 'hd';
    else if (/peritoneal dialysis|\bCAPD\b|\bAPD\b/i.test(txt)) mod = 'pd';
    else if (/\b(CRRT|CVVHD?F?|CVVH)\b/i.test(txt)) mod = 'crrt';
    var MODL = { none: 'no dialysis', tx: 'kidney transplant', hd: 'hemodialysis', pd: 'peritoneal dialysis', crrt: 'CRRT' };
    if (mod && cur === 'none') { var r = root.querySelector('input[name=rxc-mod][value=' + mod + ']'); if (r) { r.checked = true; filled.push(MODL[mod]); } }
    else if (mod && cur !== mod) PCONF.push({ id: 'rxc-mod', lab: 'Setting', kind: 'diff', p: MODL[mod], c: MODL[cur], use: function () { var r2 = root.querySelector('input[name=rxc-mod][value=' + mod + ']'); if (r2) r2.checked = true; } });
  }
  /* "Check the patient details": one row per disagreement, each settled only by the prescriber */
  function paintPconf() {
    var box = $('rxc-pconf');
    if (!box) { box = document.createElement('div'); box.id = 'rxc-pconf'; box.className = 'rxc-pconf'; box.setAttribute('role', 'alert'); $('rxc-import-msg').insertAdjacentElement('afterend', box); box.addEventListener('click', pconfClick); }
    if (!PCONF.length) { box.hidden = true; box.innerHTML = ''; return; }
    box.hidden = false;
    box.innerHTML = '<h3>Check the patient details</h3><p>The pasted prescription and the form disagree. Dose bands and the Med Scheduler hand-off are held until you choose each value.</p><ul>' +
      PCONF.map(function (c, i) {
        var q, b;
        if (c.kind === 'multi') { q = 'The prescription shows more than one age: ' + c.opts.map(function (o) { return '“' + o.raw + '”'; }).join(', ') + '.'; b = c.opts.map(function (o, j) { return '<button type="button" class="rxc-btn" data-pc="' + i + '" data-pick="' + j + '">Use ' + esc(ageText(o.y)) + '</button>'; }).join(' '); }
        else if (c.kind === 'stale' && c.id !== 'rxc-age') { q = 'The prescription shows no ' + c.what + '. The ' + c.lab + ' on screen (<strong>' + esc(c.c) + '</strong>) was entered before this paste' + (c.calc ? ' and is used instead of the ' + c.lab + ' calculated from creatinine (<strong>' + esc(c.calc) + '</strong>, ' + esc(c.how) + ')' : '') + '.'; b = '<button type="button" class="rxc-btn" data-pc="' + i + '" data-keep="1">' + esc(c.keepT) + '</button> <button type="button" class="rxc-btn rxc-ghost" data-pc="' + i + '" data-clear="1">' + esc(c.clearT) + '</button>'; }
        else if (c.kind === 'stale') { q = 'The prescription shows no age. The age on screen (' + c.c + ' years) was entered before this paste.'; b = '<button type="button" class="rxc-btn" data-pc="' + i + '" data-keep="1">' + esc(c.c) + ' years is this patient\'s age</button> <button type="button" class="rxc-btn rxc-ghost" data-pc="' + i + '" data-clear="1">Clear the age</button>'; }
        else if (c.kind === 'calc') { q = 'The prescription says ' + esc(c.lab) + ' <strong>' + esc(c.p) + '</strong>; ' + esc(c.src) + ' gives ' + esc(c.lab) + ' <strong>' + esc(c.cv) + '</strong> (' + esc(c.how) + ').'; b = '<button type="button" class="rxc-btn" data-pc="' + i + '" data-usep="1">Use ' + esc(c.p) + ' (prescription)</button> <button type="button" class="rxc-btn rxc-ghost" data-pc="' + i + '" data-keep="1">Keep ' + esc(c.cv) + ' (calculated)</button>'; }
        else { q = 'The prescription says <strong>' + esc(c.p) + '</strong>; the form says <strong>' + esc(c.c) + '</strong>.'; b = '<button type="button" class="rxc-btn" data-pc="' + i + '" data-usep="1">Use ' + esc(c.p) + ' (prescription)</button> <button type="button" class="rxc-btn rxc-ghost" data-pc="' + i + '" data-keep="1">Keep ' + esc(c.c) + ' (form)</button>'; }
        return '<li data-f="' + esc(c.id) + '"><span class="rxc-pc-l">' + esc(c.lab) + '</span> ' + (c.kind === 'diff' || c.kind === 'calc' || (c.kind === 'stale' && c.id !== 'rxc-age') ? q : esc(q)) + '<span class="rxc-pc-b">' + b + '</span></li>';
      }).join('') + '</ul><p class="rxc-hint">Typing a value in the field yourself also settles it.</p>';
  }
  function pconfClick(e) {
    var b = e.target.closest('button[data-pc]'); if (!b) return;
    var c = PCONF[+b.getAttribute('data-pc')]; if (!c) return;
    if (b.hasAttribute('data-usep')) c.use();
    else if (b.hasAttribute('data-keep') && c.keep) c.keep();
    else if (b.hasAttribute('data-clear')) $(c.id).value = '';
    else if (b.hasAttribute('data-pick')) { var o = c.opts[+b.getAttribute('data-pick')]; $('rxc-age').value = String(Math.floor(o.y + 1e-9)); }
    PCONF.splice(PCONF.indexOf(c), 1);
    paintPconf(); update();
    var nb = $('rxc-pconf').querySelector('button'); if (nb) nb.focus({ preventScroll: true });
  }
  function settleField(id) { var n = PCONF.length; PCONF = PCONF.filter(function (c) { return c.id !== id; }); if (PCONF.length !== n) paintPconf(); }
  function nameRe(term) { return new RegExp(term.split(' ').map(function (w) { return w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }).join('[^a-z0-9]+'), 'i'); }
  function readRx() {
    var box = $('dd-ix-ta'), msg = $('rxc-import-msg'), txt = box.value;
    if (!txt.trim()) { msg.innerHTML = '<p class="rxc-warn">Paste or import a prescription first.</p>'; return; }
    if (!DATA) { msg.innerHTML = '<p class="rxc-hint">Renal Rx Check is still loading. Try again in a moment.</p>'; return; }
    msg.innerHTML = '<p class="rxc-hint">Reading…</p>';
    terms().then(function (T) {
      var filled = [], skipped = []; readPatient(txt, filled, skipped);
      var toCur = $('rxc-import-cur').checked, addedRx = [], addedCur = [], addedHerb = [], missed = [];
      var inSig = false;
      txt.split(/\n|;|(?=\s\d{1,2}[.)]\s+[A-Za-z])/).forEach(function (raw) {
        /* a new numbered item ends the previous item's Sig and its wrapped lines */
        if (/^\s*\d{1,2}[.)]?\s+[A-Z]/.test(raw)) inSig = false;
        var line = raw.replace(/^\s*(?:[-–•*#]|\d{1,2}[.)]|\d{1,2}(?=\s+[A-Za-z]))\s*/, '').trim();
        if (!line || !/[a-z]{3}/i.test(line) || NOTMED.test(line)) return;
        if (DEVICE.test(line)) return;
        /* wrapped lines of a Sig (lowercase, a number or a bracket first) belong to the item above */
        /* match only the medicine part: the Sig and what follows it can name other drugs */
        var head = line.split(/\bsig\b[.:]?/i)[0].replace(SALT, '$1'), paren = (head.match(/\(([^)]*)\)/g) || []).map(nrm).join(' | ');
        var nl0 = ' ' + nrm(head) + ' ', nl = nl0, gens = [], brands = [], sups = [];
        /* ...unless the line opens with a medicine name: a plain lowercase list ("metformin", "losartan") is a list, not a Sig */
        if (inSig && (/^[a-z0-9(\[]/.test(line) || /^sig\b/i.test(line)) && !T.some(function (it) { return !it.sp && it.s.indexOf('h:') !== 0 && nl0.indexOf(' ' + it.t + ' ') === 0; })) {
          /* one unknown word on its own line is more likely a medicine Renal Rx Check does not know than a wrapped Sig: say so */
          if (!/^sig\b/i.test(line) && unknownRx(line)) missed.push(line);
          return;
        }
        for (var i = 0; i < T.length; i++) if (nl.indexOf(' ' + T[i].t + ' ') >= 0) {
          var it = T[i];
          if (it.s.indexOf('h:') === 0) { if (HERB.indexOf(it.s) < 0) { HERB.push(it.s); addedHerb.push(it.s); } }
          else if (it.sp) sups.push(it);
          else (it.b ? brands : gens).push(it);
          nl = nl.replace(' ' + it.t + ' ', ' | ');
        }
        var hits = [], gc = gens.length ? comboOn(nl0) : null;
        var combo = brands.filter(function (b) { return / \+ /.test(name(b.s)); })[0];
        var supIn = sups.filter(function (x) { return paren.indexOf(x.t) >= 0; })[0];
        if (supIn && !brands.length && gens.length && gens.every(function (g) { return MINERAL.test(nrm(name(g.s))); })) gens = [];
        if (gc && gc.p.length > 1) hits = [{ t: gens[0].t, s: gc.s, b: 0 }];
        else if (gens.length === 1 && / \+ /.test(name(gens[0].s))) hits = gens;
        else if (combo) { hits = [combo]; gens.forEach(function (g) { if (!covers(combo.s, g.s)) hits.push(g); }); }
        else if (gens.length) hits = gens;
        else if (brands.length) {
          /* a brand alone, on a line that opens with a generic name Renal Rx Check does not know, may be another product with a similar brand: ask, do not guess */
          var pre = nrm(head.split('(')[0]).replace(/^\d+ /, ''), bn = nrm(name(brands[0].s));
          if (/\(/.test(head) && /[a-z]{5}/.test(pre) && pre.indexOf(brands[0].t) < 0 && pre.slice(0, 5) !== bn.slice(0, 5)) { missed.push(line); return; }
          hits = [brands[0]];
        } else if (sups.length) {
          var sp = sups.filter(function (x) { return paren.indexOf(x.t) >= 0; })[0] || sups[0];
          if (HERB.indexOf(sp.s) < 0) { HERB.push(sp.s); addedHerb.push(sp.s); }
          return;
        }
        if (!hits.length) {
          if (/^sig\b/i.test(head.trim()) || /^sig\b/i.test(line)) { inSig = true; return; }
          if (nl.indexOf('|') >= 0) return;
          if (inSig) { if (unknownRx(line)) missed.push(line); return; }
          /* a short word-only line outside a Sig looks like a medicine name Renal Rx Check does not know: say so */
          if (!inSig && /^[A-Za-z][A-Za-z\-]{3,}( [A-Za-z\-]+)?$/.test(line) && !/^[A-Z]\S* [A-Z]/.test(line)) { missed.push(line); return; }
          if (!/\b(y\/o|age|sex|wt|weight|crea|creatinine|egfr|crcl)\b/i.test(line) && /\d/.test(line) && /\b(mg|mcg|g|ml|units?|iu|tabs?|caps?|tablet|capsule)\b/i.test(line)) missed.push(line);
          return;
        }
        /* a combination with no reviewed kidney dosing is checked through its reviewed ingredients */
        hits = [].concat.apply([], hits.map(function (h) {
          if (BY[h.s] || !/ \+ /.test(name(h.s))) return [h];
          var ps = name(h.s).split(' + ').map(function (x) { return TMAP[nrm(x)]; });
          return ps.every(Boolean) && ps.some(function (x) { return BY[x]; }) ? ps.map(function (x) { return { t: h.t, s: x, b: h.b, via: 1 }; }) : [h];
        }));
        inSig = true;
        var rest = line;
        hits.concat(gens).forEach(function (h) { var mm = rest.match(nameRe(h.t)); if (mm) rest = rest.replace(mm[0], ' '); });
        rest = rest.replace(/^[\s,;+&\/]+/, '');
        rest = rest.replace(/\s+/g, ' ').replace(/^[\s,;:\-–+&]+|[\s,;:\-–+&]+$/g, '');
        hits.forEach(function (hit) {
          var bm = hit.b ? line.match(nameRe(hit.t)) : null;
          var dose = rest + (bm ? (rest ? ' ' : '') + '(as ' + bm[0] + ')' : '') + (hit.via && !bm ? ' (in a combination product)' : '');
          var s = hit.s;
          if (!toCur) { if (RX.indexOf(s) < 0) { RX.push(s); addedRx.push(s); } if (dose && !DOSE[s]) DOSE[s] = dose; var ci = CUR.indexOf(s); if (ci >= 0) CUR.splice(ci, 1); }
          else { if (RX.indexOf(s) < 0 && CUR.indexOf(s) < 0) { CUR.push(s); addedCur.push(s); } if (dose && !DOSE[s]) DOSE[s] = dose; }
        });
      });
      if (addedRx.length || addedCur.length || addedHerb.length) loadIX();
      update();
      var h = '';
      var n = addedRx.length + addedCur.length + addedHerb.length;
      h += '<p><strong>' + (n ? 'Found ' + n + ' medicine' + (n > 1 ? 's' : '') + '.' : 'No new medicines found.') + '</strong>' + (filled.length ? ' Filled in: ' + esc(filled.join(', ')) + '.' : '') + '</p>';
      if (skipped.length) h += '<p class="rxc-warn">Not filled in: ' + esc(skipped.join('; ')) + '.</p>';
      if (PCONF.length) h += '<p class="rxc-warn">Some patient details differ from the form. Choose the right value under <a href="#rxc-pconf">Check the patient details</a>.</p>';
      if (addedRx.length) h += '<p>Added as new: ' + addedRx.map(name).map(esc).join(', ') + '.</p>';
      if (addedCur.length) h += '<p>Added as current: ' + addedCur.map(name).map(esc).join(', ') + '.</p>';
      if (addedHerb.length) h += '<p>Added herbs and supplements: ' + addedHerb.map(hName).map(esc).join(', ') + '.</p>';
      if (n) h += '<p>See the list under <a href="#rxc-q">Medicines, herbs and supplements</a>; switch any medicine between New and Current there.</p>';
      var nr = addedRx.filter(function (x) { return !BY[x]; });
      if (nr.length) h += '<p class="rxc-hint">No reviewed kidney dosing in Renal Rx Check yet for ' + nr.map(name).map(esc).join(', ') + ': their interactions and kidney injury warnings are still checked, and each links its monograph.</p>';
      if (missed.length) h += '<p class="rxc-warn">Not recognized, add by hand if needed: ' + missed.map(esc).join('; ') + '</p>';
      h += '<p class="rxc-hint">Check every medicine, dose and value against the original prescription.</p>';
      msg.innerHTML = h; paintPconf();
      if (RX.length || CUR.length || HERB.length) msg.insertAdjacentHTML('beforeend', '<p><a class="rxc-btn rxc-see" href="#rxc-out">See the check</a></p>');
    });
  }
  $('dd-ix-parse').addEventListener('click', readRx);
  Array.prototype.forEach.call(document.querySelectorAll('.rxc-sample'), function (b) {
    b.addEventListener('click', function () {
      PCONF = []; paintPconf(); RX = []; CUR = []; DOSE = {}; DEC = {}; ADJ = {}; DECL = {}; STALE = {}; IXD = {}; HERB = []; $('rxc-form').reset(); $('dd-ix-ta').value = SAMPLES[b.getAttribute('data-sample')] || ''; $('ms-import-status').textContent = '';
      Array.prototype.forEach.call(document.querySelectorAll('.rxc-direct'), function (d) { d.open = false; });
      update(); readRx();
    });
  });


  /* Send to the Med Scheduler (Dr. Rivero, Dec 7 2026: "a button to forward meds to med scheduler", "the adjusted one").
     The prescriber confirms the dose to schedule for each medicine; an "Adjust" medicine needs the adjusted dose typed in,
     because the reviewed kidney text is often a range or depends on the indication, and Renal Rx Check never picks one.
     Handed over through this tab's sessionStorage (read once and deleted by the Med Scheduler), never in the URL. */
  function sendRows() {
    return RX.concat(CUR).filter(function (s, i, a) { return a.indexOf(s) === i; }).map(function (s) {
      var x = SENDV[s] || {}, lv = x.lv || LV2.nr, v = x.v, cls = lv[1], intended = DOSE[s] || '', pre = intended, rec = '';
      if (cls === 'l-adjust') { pre = x.sh && CLEANDOSE.test(x.sh.trim()) ? x.sh.trim() : ''; rec = 'Renal Rx Check' + (v && v.where ? ' (' + v.where + ')' : '') + ': ' + (x.sh || '') + (intended ? ' · intended: ' + intended : ''); }
      else if (cls === 'l-avoid') rec = 'Renal Rx Check: Avoid. ' + (x.sh || '');
      else if (cls === 'l-none') rec = 'Usual dose' + (x.sh ? ': ' + x.sh : '');
      else rec = x.sh || 'Not reviewed for kidney dosing; check the label text in the summary.';
      var dk = DEC[s];
      if (dk === 'adjust') { pre = ADJ[s] || pre; }
      else if (dk === 'keep') { pre = intended; }
      var need = dk === 'adjust' || (!dk && cls === 'l-adjust');
      if (dk) rec = 'Your decision: ' + DECN[dk] + '. ' + rec;
      return { s: s, cls: cls, lv: lv, pre: pre, rec: rec, need: need, on: dk ? dk !== 'stop' : cls !== 'l-avoid', cur: CUR.indexOf(s) >= 0 };
    });
  }
  function paintSend() {
    var box = $('rxc-sendbox'), R = sendRows(), m = (LAST && LAST.m) || 'none', sg = sendGate();
    if (sg && R.length) { box.innerHTML = '<h2 id="rxc-send-h">Send to the Med Scheduler</h2><p class="rxc-warn rxc-gate"><strong>Not sent.</strong> ' + esc(sg.t) + (PCONF.length ? ' <a href="#rxc-pconf">Check the patient details</a>' : '') + '</p><p class="rxc-actions"><button type="button" class="rxc-btn rxc-ghost" id="rxc-send-x">Close</button></p>'; box._rows = []; return; }
    if (!R.length) { box.innerHTML = '<h2 id="rxc-send-h">Send to the Med Scheduler</h2><p class="rxc-warn">Add at least one medicine first.</p>'; return; }
    box.innerHTML = '<h2 id="rxc-send-h">Send to the Med Scheduler</h2>' +
      '<p class="rxc-hint">Confirm each dose. For <strong>Adjust</strong>, type the dose you chose (Renal Rx Check does not pick within a range). Unticked medicines are left out; herbs and supplements are not sent.</p>' +
      '<ul class="rxc-sl">' + R.map(function (r, i) {
        return '<li class="rxc-sli ' + r.cls + '"><label class="rxc-slc"><input type="checkbox" data-si="' + i + '"' + (r.on ? ' checked' : '') + '> <span class="rxc-tl ' + r.cls + '">' + r.lv[0] + '</span> <strong>' + esc(name(r.s)) + '</strong>' + (r.cur ? ' <small>current medicine</small>' : '') + '</label>' +
          '<label class="rxc-sld"><span>' + (r.need ? 'Adjusted dose and frequency to schedule' : 'Dose and frequency to schedule') + '</span><input type="text" class="rxc-slin" data-si="' + i + '" value="' + esc(r.pre) + '" placeholder="' + (r.need ? 'Required, e.g. 250 mg q12h' : 'e.g. 50 mg 1 tab OD') + '"' + (r.need ? ' aria-required="true"' : '') + '></label>' +
          '<p class="rxc-slr">' + esc(r.rec) + '</p></li>';
      }).join('') + '</ul>' +
      '<p class="rxc-hint">' + (m === 'hd' ? 'Dialysis setting carried over: hemodialysis (set the days and session times in the Med Scheduler).' : m === 'pd' || m === 'crrt' ? 'The Med Scheduler plans around hemodialysis sessions only; set the routine there.' : 'No dialysis.') + ' The list is kept on this device for up to 2 hours, until the Med Scheduler opens it; nothing is uploaded.</p>' +
      '<p class="rxc-actions"><button type="button" class="rxc-btn" id="rxc-send-go">Open in the Med Scheduler</button> <button type="button" class="rxc-btn rxc-ghost" id="rxc-send-x">Cancel</button></p><div id="rxc-send-msg" role="alert"></div>';
    box._rows = R;
  }
  /* The adjusted prescription goes to browser storage on this device (localStorage, so any tab or the installed
     Drug Reference app can read it, plus sessionStorage); the Med Scheduler reads it once, then deletes it, and ignores
     it after 2 hours. Nothing is uploaded. */
  /* the hand-off waits for a settled adult age (and no open patient-detail differences) */
  function sendGate() { return patientGate(LAST ? LAST.k : null); }
  function putHand(out) {
    if (sendGate()) return false;
    var j = JSON.stringify({ v: 1, t: Date.now(), from: 'rx-check', dx: LAST && LAST.m === 'hd' ? 'hd' : 'none', rx: out }), ok = false;
    try { localStorage.setItem('rcm-ms-handoff', j); ok = true; } catch (er) {}
    try { sessionStorage.setItem('rcm-ms-handoff', j); ok = true; } catch (er) {}
    return ok;
  }
  function sendNow() {
    if (sendGate()) return false;
    var AP = adjRx(), out = [];
    if (!AP.length || AP.some(function (r) { return r.undec || (r.dk === 'adjust' && !r.dose); })) return false;
    var SN = sepNotes();
    AP.forEach(function (r) { if (r.dk !== 'stop') out.push({ s: r.s, l: name(r.s) + (r.dose ? ' ' + r.dose.replace(/[;\n]+/g, ', ') : ''), n: (SN[r.s] || []).join('; ') }); });
    if (!out.length) return false;
    if (!putHand(out)) return false;
    location.href = '/drugs/med-scheduler?from=rx-check'; return true;
  }
  root.addEventListener('click', function (e) { if (e.target.closest('[data-send-now]') && !sendNow()) $('rxc-send').click(); });
  $('rxc-send').addEventListener('click', function () {
    if ($('rxc-sendbox').hidden && sendNow()) return;
    var box = $('rxc-sendbox'), open = box.hidden;
    box.hidden = !open; this.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) { paintSend(); box.scrollIntoView({ behavior: 'smooth', block: 'start' }); var f = box.querySelector('.rxc-slin[aria-required]') || box.querySelector('.rxc-slin'); if (f) setTimeout(function () { f.focus({ preventScroll: true }); }, 350); }
  });
  $('rxc-sendbox').addEventListener('click', function (e) {
    var box = this, R = box._rows || [];
    if (e.target.id === 'rxc-send-x') { box.hidden = true; $('rxc-send').setAttribute('aria-expanded', 'false'); $('rxc-send').focus(); return; }
    if (e.target.id !== 'rxc-send-go') return;
    if (sendGate()) { paintSend(); return; }
    var out = [], need = [];
    R.forEach(function (r, i) {
      if (!box.querySelector('input[type=checkbox][data-si="' + i + '"]').checked) return;
      var inp = box.querySelector('.rxc-slin[data-si="' + i + '"]'), d = inp.value.replace(/[;\n]+/g, ', ').trim();
      if (r.need && !d) { need.push(inp); return; }
      out.push({ s: r.s, l: name(r.s) + (d ? ' ' + d : ''), n: (sepNotes()[r.s] || []).join('; ') });
    });
    var msg = $('rxc-send-msg');
    if (need.length) { msg.innerHTML = '<p class="rxc-warn">Type the adjusted dose for ' + need.map(function (x) { return esc(name(R[+x.getAttribute('data-si')].s)); }).join(', ') + ', or untick ' + (need.length > 1 ? 'them' : 'it') + '.</p>'; need[0].focus(); return; }
    if (!out.length) { msg.innerHTML = '<p class="rxc-warn">Tick at least one medicine to send.</p>'; return; }
    if (!putHand(out)) { msg.innerHTML = '<p class="rxc-warn">This browser blocked the hand-over. Copy the summary text and paste it into the Med Scheduler instead.</p>'; return; }
    location.href = '/drugs/med-scheduler?from=rx-check';
  });
  $('rxc-print').addEventListener('click', function () {
    var b = this, lab = b.textContent;
    if (!PDFD || !window.RCMPdf) { if (!PDFD) { b.textContent = 'Add a medicine first'; setTimeout(function () { b.textContent = lab; }, 1800); return; } window.print(); return; }
    b.disabled = true; b.textContent = 'Making the PDF…';
    RCMPdf.load(function (err) {
      try { if (err) throw err; makePdf(); } catch (er) { console.error(er); window.print(); }
      b.disabled = false; b.textContent = lab;
    });
  });
  window.addEventListener('beforeprint', function () { var l = $('rxc-limits'); if (l) l.open = true; });
  $('rxc-copy').addEventListener('click', function () {
    var b = this, t = $('rxc-out').getAttribute('data-text') || '';
    if (!t) return;
    (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy summary text'; }, 1800); }, function () { window.prompt('Copy this summary', t); });
  });
  $('rxc-clear').addEventListener('click', function () { PCONF = []; paintPconf(); RX = []; CUR = []; DOSE = {}; DEC = {}; ADJ = {}; DECL = {}; STALE = {}; IXD = {}; HERB = []; $('rxc-form').reset(); $('dd-ix-ta').value = ''; $('rxc-import-msg').innerHTML = ''; $('ms-import-status').textContent = ''; update(); $('rxc-scr').focus(); });
  /* a drug can be preloaded from a link: /drugs/rx-check?d=metformin,apixaban (drug names only, never patient data) */
  try { var q = new URLSearchParams(location.search).get('d'); if (q) { var pre = q.split(',').filter(function (s) { return /^[a-z0-9-]+$/.test(s); }); var iv = setInterval(function () { if (DATA) { clearInterval(iv); loadIdx().then(function () { pre.forEach(function (s) { if (BY[s] || idxBy[s]) addRx(s); }); }); } }, 50); setTimeout(function () { clearInterval(iv); }, 8000); } } catch (e) { }
})();
