/* Lab Interpreter landing: panel reel + "report decoder" right panel (tools/lab_interpreter/landing_composition.py, Dec 8 2026).
   Colors and notes come from the tool's own interpKey()/calcDerived(), so the hero always agrees with the interpreter. */
(function () {
  'use strict';
  var dataEl = document.getElementById('lil-data'), r = document.querySelector('.lil-visual');
  if (!dataEl || !r) return;
  var D; try { D = JSON.parse(dataEl.textContent); } catch (e) { return; }
  var hero = r.closest('.lil-hero') || r, de = document.documentElement, $ = function (id) { return document.getElementById(id); };
  var P = D.panels, N = P.length, cur = 0, timer = 0, paused = false, hold = false, vis = true, wasStill = null, started = false;
  var paper = r.querySelector('.lil-paper'), box = r.querySelector('.lil-sheets'), pb = r.querySelector('.lil-ppause'),
    reading = $('lil-reading'), rt = $('lil-rt'), ctr = hero.querySelector('.lil-controls'), live = $('lil-status'),
    rm = matchMedia('(prefers-reduced-motion: reduce)');
  var ST = { NORMAL: 'At goal', WATCH: 'Watch', FLAG: 'Flag' }, RANK = { FLAG: 3, WATCH: 2, NORMAL: 1 };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  // Read every panel through the tool's own rules, with a fixed sample context; the tool's state is restored after.
  function decode(p) {
    var smp = D.samples[p.id] || {}, rows = [];
    if (typeof window.interpKey !== 'function' || typeof STATE === 'undefined') return null;
    var save = JSON.stringify(STATE), hd = p.id === 'hdadequacy';
    try {
      STATE.fields = {}; Object.keys(smp).forEach(function (k) { STATE.fields[k] = smp[k]; });
      STATE.unitSys = 'Conventional (US)'; STATE.sex = 'M'; STATE.age = '62'; STATE.ckdStage = hd ? 'G5' : 'G3b';
      STATE.ckdDiag = hd ? 'eskd-hd' : 'ckd-dm'; STATE.isHD = hd; STATE.ckdVeryHigh = true; STATE.hdDuration = 240;
      p.rows.forEach(function (k) {
        if (!(k in smp)) return;
        var x = interpKey(k), lab = D.labels[k] || [k, ''];
        rows.push({ k: k, n: lab[0], v: smp[k], u: lab[1], s: x.status, note: x.note || '' });
      });
      if (p.id === 'ckdmbd' && typeof window.calcDerived === 'function') {
        (calcDerived() || []).forEach(function (d) {
          if (d.label !== 'Ca × P Product') return;
          rows.push({ k: 'caxp', n: 'Ca × P (calc.)', v: d.value, u: (d.unit || '').split(' (')[0], s: d.status, note: d.note || '' });
        });
      }
      if (hd && typeof window.calcDerived === 'function') {
        (calcDerived() || []).forEach(function (d) {
          if (d.domain !== 'HD Adequacy') return;
          var n = /URR/.test(d.label) ? 'URR' : /spKt/.test(d.label) ? 'spKt/V' : /nPCR/.test(d.label) ? 'nPCR' : '';
          if (n) rows.push({ k: n, n: n + ' (calc.)', v: d.value, u: d.unit || '', s: d.status, note: d.note || '' });
        });
      }
    } catch (e) { rows = null; }
    var o = JSON.parse(save); Object.keys(o).forEach(function (k) { STATE[k] = o[k]; });
    return rows;
  }
  var sheets = P.map(function (p, i) {
    var rows = decode(p);
    if (!rows) return null;
    var el = document.createElement('div');
    el.className = 'lil-sheet'; el.dataset.p = p.id;
    el.innerHTML = '<ol class="lil-rows">' + rows.map(function (x, j) {
      return '<li style="--i:' + j + '"><span class="lil-rn">' + esc(x.n) + '</span><span class="lil-rv">' + esc(x.v) +
        ' <small>' + esc(x.u) + '</small></span><span class="lil-badge" data-s="' + esc(x.s) + '">' + esc(ST[x.s] || '—') + '</span></li>';
    }).join('') + '</ol>';
    el._rows = rows;
    return el;
  });
  if (sheets.some(function (s) { return !s; })) return;   // tool not ready: keep the plain first sheet
  box.innerHTML = ''; sheets.forEach(function (s) { box.appendChild(s); });
  r.classList.add('lil-js'); pb.hidden = false; ctr.hidden = false;

  function fx() { return !!hero.querySelector('.rcm-fx-toggle[aria-pressed="true"]'); }
  function low() { return rm.matches || de.dataset.shade === 'dim' || de.dataset.shade === 'epaper' || de.dataset.motion === 'off' || !!(navigator.connection && navigator.connection.saveData); }
  function still() { return low() || fx(); }
  function on() { return !still() && !paused && !hold && vis && !document.hidden; }
  function readingFor(rows) {
    var top = rows.slice().sort(function (a, b) { return (RANK[b.s] || 0) - (RANK[a.s] || 0); })[0];
    if (!top) return '';
    return '<b>' + esc(top.n) + ' ' + esc(top.v) + (top.u ? ' ' + esc(top.u) : '') + ' · ' + esc(ST[top.s] || '') + '.</b> ' + esc(top.note);
  }
  function render(animate) {
    var p = P[cur], s = sheets[cur], rows = s._rows;
    sheets.forEach(function (x, i) { x.setAttribute('data-s', i === cur ? 'on' : 'off'); x.setAttribute('aria-hidden', i === cur ? 'false' : 'true'); });
    $('lil-position').textContent = String(cur + 1).padStart(2, '0') + ' / ' + String(N).padStart(2, '0');
    $('lil-topic').textContent = p.label; $('lil-topic-desc').textContent = p.desc;
    $('lil-topic-link').dataset.tab = p.id; $('lil-ppos').textContent = p.label; $('lil-psec').textContent = p.label.toUpperCase();
    var c = { NORMAL: 0, WATCH: 0, FLAG: 0 }; rows.forEach(function (x) { if (x.s in c) c[x.s]++; });
    $('lil-cn').textContent = c.NORMAL; $('lil-cw').textContent = c.WATCH; $('lil-cf').textContent = c.FLAG;
    rt.innerHTML = readingFor(rows);
    if (animate && !still()) {
      sheets.forEach(function (x) { x.classList.remove('lil-done'); });
      reading.classList.add('lil-wait'); paper.classList.remove('lil-scanning'); void paper.offsetWidth; paper.classList.add('lil-scanning');
      setTimeout(function () { s.classList.add('lil-done'); }, 120);
      setTimeout(function () { reading.classList.remove('lil-wait'); }, 300 + rows.length * 260);
    } else { sheets.forEach(function (x) { x.classList.add('lil-done'); }); reading.classList.remove('lil-wait'); }
  }
  function schedule() { clearTimeout(timer); timer = 0; if (on()) timer = setTimeout(function () { timer = 0; cur = (cur + 1) % N; render(true); schedule(); }, 7000); }
  function go(i) { cur = (i + N) % N; render(true); live.textContent = P[cur].label + ' panel'; schedule(); }
  function sync() {
    var s = still();
    r.classList.toggle('lil-still', s);
    if (s !== wasStill) { wasStill = s; if (s) render(false); }
    var pl = pb.querySelector('.lil-plbl'), pp = $('lil-pause');
    pl.textContent = paused ? 'Play' : 'Pause'; pb.firstElementChild.textContent = paused ? '▶' : 'Ⅱ';
    pb.setAttribute('aria-pressed', String(paused)); pp.setAttribute('aria-pressed', String(paused));
    pp.textContent = paused ? '▶' : 'Ⅱ'; pp.setAttribute('aria-label', paused ? 'Play the preview' : 'Pause the preview');
    pb.hidden = s;
    if (!on()) { clearTimeout(timer); timer = 0; }
    else if (!timer) { if (!started) { started = true; render(true); } schedule(); }
  }
  function toggle() { paused = !paused; sync(); }
  pb.addEventListener('click', toggle); $('lil-pause').addEventListener('click', toggle);
  $('lil-prev').addEventListener('click', function () { go(cur - 1); });
  $('lil-next').addEventListener('click', function () { go(cur + 1); });
  // "Open this panel": switch the tool to the reel's panel (HD adequacy needs the HD context).
  $('lil-topic-link').addEventListener('click', function () {
    var id = this.dataset.tab, btn = null;
    [].forEach.call(document.querySelectorAll('.tab-btn'), function (b) { if ((b.getAttribute('onclick') || '').indexOf("'" + id + "'") > -1) btn = b; });
    if (id === 'hdadequacy') {
      var sel = $('ctx-diag');
      if (sel && !sel.value) { sel.value = 'eskd-hd'; if (typeof onDiagChange === 'function') onDiagChange(); }
      var t = $('tab-hd'); if (t) t.style.display = '';
    }
    if (btn && typeof switchTab === 'function') switchTab(id, btn);
  });
  [r, hero.querySelector('.lil-reel')].forEach(function (el) {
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
})();
