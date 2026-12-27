/* /nutrition-tools hero: the reel on the left and the three-step panel on the right move together. All numbers are already in
   the page (tools/nutrition/build_hub.py). Stops for reduced motion, Twilight, data saver, hover, focus, a hidden tab,
   off screen, and either pause button; the arrows and the three tabs keep working. */
(function () {
  'use strict';
  var hero = document.querySelector('.nth-hero'), panel = hero && hero.querySelector('.nth-visual');
  if (!panel) return;
  var de = document.documentElement, $ = function (id) { return document.getElementById(id); };
  var sheets = [].slice.call(panel.querySelectorAll('.cnh-sheet')), tabs = [].slice.call(panel.querySelectorAll('[data-go]'));
  var pause = $('nth-pause'), rm = matchMedia('(prefers-reduced-motion: reduce)');
  var cur = 0, timer = 0, paused = false, holds = 0, visible = true;
  panel.querySelector('.nth-tabs').hidden = false;
  hero.querySelector('.cnh-controls').hidden = false;

  function still() {
    var fx = hero.querySelector('.rcm-fx-toggle[aria-pressed="true"]');
    return rm.matches || !!fx || de.dataset.shade === 'dim' || de.dataset.motion === 'off' || !!(navigator.connection && navigator.connection.saveData);
  }
  function show(i, say) {
    cur = (i + sheets.length) % sheets.length;
    var s = sheets[cur];
    sheets.forEach(function (x, j) {
      x.setAttribute('data-s', j === cur ? 'on' : 'off');
      x.setAttribute('aria-hidden', String(j !== cur));
      x.classList.toggle('cnh-done', still());
    });
    void s.offsetWidth;                      // the bars start from zero, then grow
    s.classList.add('cnh-done');
    tabs.forEach(function (t, j) { t.setAttribute('aria-pressed', String(j === cur)); });
    $('nth-pos').textContent = 'Step ' + (cur + 1) + ' of ' + sheets.length;
    $('cnh-topic').textContent = s.dataset.topic;
    $('nth-desc').textContent = s.dataset.desc;
    $('nth-link').textContent = s.dataset.link + ' →';
    $('nth-link').href = s.dataset.href;
    if (say) $('nth-status').textContent = s.dataset.topic;
  }
  function sync() {
    var st = still();
    panel.classList.toggle('cnh-still', st);
    pause.hidden = st;
    pause.textContent = paused ? '▶' : 'Ⅱ';
    pause.setAttribute('aria-pressed', String(paused));
    pause.setAttribute('aria-label', paused ? 'Play the preview' : 'Pause the preview');
    clearTimeout(timer);
    if (!st && !paused && !holds && visible && !document.hidden) timer = setTimeout(function () { show(cur + 1); sync(); }, 7000);
  }
  function go(i) { show(i, true); sync(); }
  $('nth-prev').addEventListener('click', function () { go(cur - 1); });
  $('nth-next').addEventListener('click', function () { go(cur + 1); });
  pause.addEventListener('click', function () { paused = !paused; sync(); });
  tabs.forEach(function (t, i) { t.addEventListener('click', function () { go(i); }); });
  [panel, hero.querySelector('.cnh-reel')].forEach(function (el) {
    var over = false, focus = false;
    function set() { el._h = over || focus; holds = (panel._h ? 1 : 0) + (el !== panel && el._h ? 1 : 0); sync(); }
    el.addEventListener('pointerenter', function (e) { if (e.pointerType !== 'touch') { over = true; set(); } });
    el.addEventListener('pointerleave', function () { over = false; set(); });
    el.addEventListener('focusin', function () { focus = true; set(); });
    el.addEventListener('focusout', function () { focus = false; set(); });
  });
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; sync(); }).observe(panel);
  document.addEventListener('visibilitychange', sync);
  if (rm.addEventListener) rm.addEventListener('change', sync);
  new MutationObserver(sync).observe(de, { attributes: true, attributeFilter: ['data-shade', 'data-motion', 'data-theme'] });
  hero.addEventListener('click', function (e) { if (e.target.closest('.rcm-fx-toggle')) setTimeout(sync, 0); });
  show(0);
  sync();
})();
