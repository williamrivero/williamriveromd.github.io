/* What's new: release timeline in the hero's right panel (tools/updates/updates_landing.py, Dec 7 2026).
   The playhead walks the update days oldest -> newest; readers can scrub by click, drag or arrow keys. */
(function () {
  'use strict';
  var r = document.querySelector('.ul-visual');
  if (!r) return;
  var hero = r.closest('.ul-hero') || r, de = document.documentElement,
    days = [].slice.call(r.querySelectorAll('.ul-day')), ticks = [].slice.call(r.querySelectorAll('.ul-tick')),
    row = r.querySelector('.ul-ticks'), head = r.querySelector('.ul-head'), pos = r.querySelector('.ul-pos'),
    pb = r.querySelector('.ul-pause'), pl = pb.querySelector('.ul-plbl'), live = r.querySelector('.ul-status'),
    rm = matchMedia('(prefers-reduced-motion: reduce)'), N = days.length, cur = N - 1, timer = 0,
    paused = false, hold = false, kf = false, vis = true, wasStill = null, drag = false, started = false;
  if (!N) return;
  r.classList.add('ul-js');
  days.forEach(function (d) { d.hidden = false; });
  pb.hidden = false;
  function fx() { return !!hero.querySelector('.rcm-fx-toggle[aria-pressed="true"]'); }
  function low() { return rm.matches || de.dataset.shade === 'dim' || de.dataset.shade === 'epaper' || de.dataset.motion === 'off' || !!(navigator.connection && navigator.connection.saveData); }
  function still() { return low() || fx(); }
  function on() { return !still() && !paused && !hold && !kf && vis && !document.hidden; }
  function render() {
    days.forEach(function (d, i) { d.setAttribute('data-s', i === cur ? 'on' : 'off'); if (i === cur) d.removeAttribute('aria-hidden'); else d.setAttribute('aria-hidden', 'true'); });
    ticks.forEach(function (t, i) { t.setAttribute('aria-current', i === cur ? 'true' : 'false'); t.tabIndex = i === cur ? 0 : -1; });
    head.style.setProperty('--p', String(cur));
    pos.textContent = cur === N - 1 ? 'Newest' : (N - 1 - cur) + ' update day' + (N - 1 - cur === 1 ? '' : 's') + ' earlier';
    // A hidden day's links must not take keyboard focus.
    days.forEach(function (d, i) { [].forEach.call(d.querySelectorAll('a'), function (a) { a.tabIndex = i === cur ? 0 : -1; }); });
  }
  function say() { live.textContent = ticks[cur].getAttribute('aria-label'); }
  function schedule() { clearTimeout(timer); timer = 0; if (on()) timer = setTimeout(advance, Math.max(7000, Math.min(14000, days[cur].textContent.trim().split(/\s+/).length * 300))); }
  function advance() { timer = 0; cur = (cur + 1) % N; render(); schedule(); }
  function go(i, announce) { cur = Math.max(0, Math.min(N - 1, i)); render(); if (announce) say(); schedule(); }
  function sync() {
    var s = still();
    r.classList.toggle('ul-still', s);
    if (s !== wasStill) {
      wasStill = s;
      if (s) { clearTimeout(timer); timer = 0; cur = N - 1; render(); }
    }
    pl.textContent = paused ? 'Play' : 'Pause';
    pb.firstElementChild.textContent = paused ? '▶' : 'Ⅱ';
    pb.setAttribute('aria-pressed', String(paused));
    pb.setAttribute('aria-label', paused ? 'Play the release timeline' : 'Pause the release timeline');
    pb.hidden = s;
    if (!on()) { clearTimeout(timer); timer = 0; }
    else if (!timer) {
      if (!started) { started = true; cur = 0; render(); }   // first run: start the walk from the oldest day
      schedule();
    }
  }
  pb.addEventListener('click', function () { paused = !paused; sync(); });
  // Scrubbing: click/tap a day, drag along the axis, or use the keyboard on the focused day.
  function idxAt(x) { var b = row.getBoundingClientRect(); return Math.max(0, Math.min(N - 1, Math.floor((x - b.left) / (b.width / N)))); }
  row.addEventListener('click', function (e) { e.preventDefault(); var i = idxAt(e.clientX); if (i !== cur) go(i, true); ticks[cur].focus({ preventScroll: true }); });
  row.addEventListener('pointerdown', function (e) { if (e.pointerType === 'mouse' && e.button) return; drag = true; hold = true; sync(); });
  row.addEventListener('pointermove', function (e) { if (!drag) return; var i = idxAt(e.clientX); if (i !== cur) go(i, false); });
  window.addEventListener('pointerup', function () { if (drag) { drag = false; say(); } });
  row.addEventListener('keydown', function (e) {
    var k = e.key, i = k === 'ArrowLeft' || k === 'ArrowDown' ? cur - 1 : k === 'ArrowRight' || k === 'ArrowUp' ? cur + 1 : k === 'Home' ? 0 : k === 'End' ? N - 1 : null;
    if (k === 'Enter' || k === ' ') { e.preventDefault(); location.hash = ticks[cur].getAttribute('href').slice(1); return; }
    if (i === null) return;
    e.preventDefault(); go(i, true); ticks[cur].focus();
  });
  r.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') { hold = true; sync(); } });
  r.addEventListener('pointerleave', function () { hold = false; drag = false; sync(); });
  r.addEventListener('focusin', function () { kf = true; sync(); });
  r.addEventListener('focusout', function () { setTimeout(function () { kf = r.contains(document.activeElement); sync(); }, 0); });
  document.addEventListener('visibilitychange', sync);
  if (rm.addEventListener) rm.addEventListener('change', sync);
  new MutationObserver(sync).observe(de, { attributes: true, attributeFilter: ['data-shade', 'data-motion', 'data-theme'] });
  if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { vis = en[0].isIntersecting; sync(); }).observe(hero);
  // The shared "Pause hero effects" button is added by rcm-hero-effects.js after this script may run.
  hero.addEventListener('click', function (e) { if (e.target.closest('.rcm-fx-toggle')) setTimeout(sync, 0); });
  new MutationObserver(sync).observe(hero, { childList: true, subtree: false, attributes: true, attributeFilter: ['class'] });
  window.addEventListener('beforeprint', function () { clearTimeout(timer); timer = 0; });
  // Count tile "New features" turns on the New filter chip of the list.
  document.addEventListener('click', function (e) {
    var a = e.target.closest('[data-ul-tag]'); if (!a) return;
    var chip = document.querySelector('.up-chip[data-t="' + a.getAttribute('data-ul-tag') + '"]'); if (chip) chip.click();
  });
  render();
  sync();
})();
