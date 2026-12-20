/* Kidney Kitchen "Learn to cook": lesson ticks (localStorage rcm-kitchen-learn) and the protein range helper.
   Reads the shared profile (rcm-ckd-nutri-profile) for weight and kidney status; writes nothing to it. */
(function () {
  'use strict';
  var KEY = 'rcm-kitchen-learn';
  function load() { try { return JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { return {}; } }
  function save(o) { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) {} }
  var done = load();

  function paint() {
    document.querySelectorAll('[data-kkl-done]').forEach(function (cb) {
      var id = cb.getAttribute('data-kkl-done');
      cb.checked = !!done[id];
      var sec = cb.closest('.kkl-lesson');
      if (sec) sec.classList.toggle('is-done', !!done[id]);
    });
    document.querySelectorAll('[data-kkl-prog]').forEach(function (el) {
      var t = el.getAttribute('data-kkl-prog'), total = +el.getAttribute('data-kkl-total'), n = 0;
      Object.keys(done).forEach(function (k) { if (done[k] && k.indexOf(t + ':') === 0) n++; });
      el.textContent = n ? (n >= total ? '✓ All ' + total + ' lessons done' : n + ' of ' + total + ' lessons done') : '';
    });
  }
  document.addEventListener('change', function (e) {
    var cb = e.target.closest && e.target.closest('[data-kkl-done]');
    if (!cb) return;
    var id = cb.getAttribute('data-kkl-done');
    if (cb.checked) done[id] = Date.now(); else delete done[id];
    save(done); paint();
  });

  // Protein range helper (Track 3). Ranges: KDOQI 2020 (lpd, dm, dialysis), KDIGO 2024 (0.8 g/kg).
  var RANGES = { lpd: [0.55, 0.6], dm: [0.6, 0.8], kdigo: [0.8, 0.8], hd: [1.0, 1.2] };
  function calc() {
    var wt = document.getElementById('kkl-wt'), plan = document.getElementById('kkl-plan'), out = document.getElementById('kkl-out');
    if (!wt || !plan || !out) return;
    function show() {
      var w = parseFloat(String(wt.value).replace(',', '.'));
      if (!(w >= 25 && w <= 250)) { out.textContent = 'Enter a weight between 25 and 250 kg.'; return; }
      var r = RANGES[plan.value], lo = Math.round(w * r[0]), hi = Math.round(w * r[1]);
      var day = lo === hi ? lo + ' g' : lo + '–' + hi + ' g';
      var meal = lo === hi ? Math.round(lo / 3) + ' g' : Math.round(lo / 3) + '–' + Math.round(hi / 3) + ' g';
      out.innerHTML = '';
      var b = document.createElement('b'); b.textContent = day + ' of protein a day';
      out.appendChild(b);
      out.appendChild(document.createTextNode(', or about ' + meal + ' at each of 3 meals. Rice, noodles and vegetables count toward it too.'));
    }
    try {
      var o = JSON.parse(localStorage.getItem('rcm-ckd-nutri-profile') || 'null');
      var p = o && o.p;
      if (p) {
        if (p.weight && !wt.value) wt.value = p.weight;
        var st = String(p.stage || '');
        if (/^(hd|pd)$/i.test(st)) plan.value = 'hd';
        else if (p.dm) plan.value = 'dm';
        else if (p.pstrat === 'kdigo') plan.value = 'kdigo';
      }
    } catch (e) {}
    wt.addEventListener('input', show); plan.addEventListener('change', show);
    if (wt.value) show();
  }
  function init() { paint(); calc(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
