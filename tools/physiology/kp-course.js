/* Normal Kidney Physiology course — shared page behavior.
   Predict-and-reveal, retrieval questions, completion marks (device only), citation jumps,
   cross-layer links, course-home routes and the filtration counter. Nothing is sent anywhere. */
(function () {
  'use strict';
  var KEY = 'rcm-kp-done';
  function done() { try { return JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { return {}; } }
  function save(d) { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} }
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Course bar and module cards: mark completed modules
  function paint() {
    var d = done();
    document.querySelectorAll('[data-kp-n]').forEach(function (el) {
      var n = el.getAttribute('data-kp-n');
      el.classList.toggle('done', !!d[n]);
      var lab = el.querySelector('.kp-done-lab'); if (lab) lab.hidden = !d[n];
    });
    var c = document.querySelector('[data-kp-count]');
    if (c) { var k = Object.keys(d).filter(function (x) { return d[x]; }).length; c.textContent = k ? k + ' of 13 completed on this device' : ''; }
  }
  var mark = document.querySelector('.kp-mark');
  if (mark) {
    var n = mark.getAttribute('data-n');
    var set = function () { var on = !!done()[n]; mark.setAttribute('aria-pressed', String(on)); mark.querySelector('span').textContent = on ? 'Completed on this device' : 'Mark this module complete'; };
    mark.addEventListener('click', function () { var d = done(); d[n] = !d[n]; if (!d[n]) delete d[n]; save(d); set(); paint(); });
    set();
  }
  paint();

  // Predict and retrieval questions
  document.querySelectorAll('.kp-q').forEach(function (fs) {
    var btn = fs.querySelector('.kp-check'), why = fs.querySelector('.kp-why');
    if (!btn) return;
    btn.addEventListener('click', function () {
      var sel = fs.querySelector('input:checked');
      var ans = fs.getAttribute('data-answer');
      fs.querySelectorAll('.kp-opt').forEach(function (o) { o.classList.remove('ok', 'no'); });
      if (!sel) { why.innerHTML = '<b>Choose an answer first.</b> Then check it.'; why.classList.add('on'); return; }
      var right = sel.value === ans;
      fs.querySelectorAll('.kp-opt').forEach(function (o) {
        var v = o.querySelector('input').value;
        if (v === ans) o.classList.add('ok'); else if (o.contains(sel)) o.classList.add('no');
      });
      why.innerHTML = '<b>' + (right ? 'Yes. ' : 'Not quite. ') + '</b>' + why.getAttribute('data-why');
      why.classList.add('on');
      btn.textContent = 'Check again';
    });
  });

  // Citation links: open the References accordion and highlight item N (works on phones without the side rail)
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('.kp-cite a');
    if (!a) return;
    if (window.matchMedia && matchMedia('(min-width:1024px)').matches && document.querySelector('.rcm-rail')) return; // the side rail handles it
    var m = (a.getAttribute('href') || '').match(/#ref-(\d+)/); if (!m) return;
    var acc = document.querySelector('details.ref-acc'); if (!acc) return;
    e.preventDefault(); acc.open = true;
    var li = acc.querySelectorAll('ol > li')[+m[1] - 1];
    if (li) { li.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'center' }); li.style.transition = 'background .6s'; li.style.background = 'color-mix(in srgb,#f59e0b 22%,transparent)'; setTimeout(function () { li.style.background = ''; }, 1800); }
  });

  // Cross-layer links
  document.querySelectorAll('[data-kp-layer]').forEach(function (b) {
    b.addEventListener('click', function () { if (typeof window.setMode === 'function') window.setMode(b.getAttribute('data-kp-layer')); });
  });

  // Course home: routes
  var routeBtns = document.querySelectorAll('[data-kp-route]');
  routeBtns.forEach(function (b) {
    b.addEventListener('click', function () {
      var r = b.getAttribute('data-kp-route');
      routeBtns.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      document.querySelectorAll('[data-kp-routes]').forEach(function (c) {
        var inR = r === 'all' || c.getAttribute('data-kp-routes').indexOf(r) >= 0;
        c.classList.toggle('kp-dim', !inR);
      });
      var info = document.querySelector('[data-kp-route-info]');
      if (info) info.textContent = b.getAttribute('data-info') || '';
    });
  });

  // Course home: live filtration counter (scenario value: 125 mL/min)
  var ctr = document.querySelector('[data-kp-counter]');
  if (ctr) {
    var t0 = Date.now(), rate = 125 / 60000; // mL per ms
    var out = ctr.querySelector('.kp-ctr-v');
    var tick = function () { var ml = (Date.now() - t0) * rate; out.textContent = ml < 1000 ? ml.toFixed(0) + ' mL' : (ml / 1000).toFixed(2) + ' L'; };
    if (RM) { out.textContent = '7.5 L an hour'; }
    else { tick(); setInterval(tick, 250); }
  }
})();
