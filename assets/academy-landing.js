/* Progressive enhancement: course links and counts remain available without JS. */
(() => {
  'use strict';
  const root = document.querySelector('.rca-landing');
  if (!root) return;
  const data = JSON.parse(document.getElementById('rca-data').textContent);
  const q = id => document.getElementById(id);
  const controls = root.querySelector('.rca-controls');
  const tiles = [...root.querySelectorAll('.rca-count')];
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  let current = 0, paused = false, hovered = false, focused = false, visible = true, timer;
  const frames = new Map();
  const still = () => motion.matches || document.documentElement.dataset.shade === 'epaper';
  // Card motion: transform and opacity only, off for reduced motion, E-paper and motion=off.
  const calm = () => still() || document.documentElement.dataset.motion === 'off';
  const HOLD = 7000, EASE = 'cubic-bezier(.16,1,.3,1)';
  const route = root.querySelector('.rca-route');
  let bar = null, fill = null, started = false;
  if (route && route.animate) {
    bar = document.createElement('i');
    bar.className = 'rca-progress'; bar.setAttribute('aria-hidden', 'true');
    route.append(bar);
  }
  function enter(el, delay, x) {
    if (!el || !el.animate) return;
    el.animate([
      { opacity: 0, transform: x ? 'translateX(14px)' : 'translateY(10px)' },
      { opacity: 1, transform: 'none' }
    ], { duration: 520, delay, easing: EASE, fill: 'backwards' });
  }
  function reveal() {
    if (calm()) return;
    enter(q('rca-preview-label'), 0);
    enter(q('rca-preview-title'), 60);
    enter(q('rca-preview-note'), 130);
    [...q('rca-course-list').children].forEach((link, i) => enter(link, 210 + i * 80, true));
  }
  function count(tile, animate) {
    const el = tile.querySelector('b'), total = Number(el.dataset.total);
    cancelAnimationFrame(frames.get(el));
    if (!animate || still()) { el.textContent = total; return; }
    el.textContent = '0';
    const start = performance.now();
    function tick(now) {
      const fraction = Math.min(1, (now - start) / 650);
      el.textContent = Math.round(total * (1 - Math.pow(1 - fraction, 3)));
      if (fraction < 1) frames.set(el, requestAnimationFrame(tick));
    }
    frames.set(el, requestAnimationFrame(tick));
  }
  function syncTimer() {
    clearTimeout(timer);
    q('rca-pause').textContent = paused ? 'Play' : 'Pause';
    q('rca-pause').setAttribute('aria-pressed', String(paused));
    q('rca-pause').disabled = still();
    if (still()) q('rca-pause').textContent = 'Still';
    if (fill) { fill.cancel(); fill = null; }
    if (!paused && !hovered && !focused && visible && !document.hidden && !still()) {
      timer = setTimeout(() => select(current + 1, false), HOLD);
      // The line above the three steps fills over the same seven seconds as the timer.
      if (bar && !calm()) fill = bar.animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: HOLD, easing: 'linear', fill: 'forwards' });
    }
  }
  function select(index, announce) {
    current = (index + data.length) % data.length;
    const item = data[current];
    q('rca-position').textContent = `${String(current + 1).padStart(2, '0')} / ${String(data.length).padStart(2, '0')}`;
    q('rca-role').textContent = item.label;
    q('rca-description').textContent = item.desc;
    q('rca-category-link').textContent = `Explore ${item.label.toLowerCase()} →`;
    q('rca-category-link').href = `#${item.anchor}`;
    q('rca-preview-label').textContent = item.label;
    q('rca-preview-title').textContent = item.title;
    q('rca-preview-note').textContent = item.key === 'patients' ? 'Short lessons in plain words, with questions to bring to your kidney team.' : 'Start with a course home. Each course lays out the modules for your role.';
    q('rca-course-list').replaceChildren(...item.links.slice(0, 3).map(course => {
      const link = document.createElement('a');
      link.href = course.href; link.textContent = course.name; return link;
    }));
    tiles.forEach((tile, i) => { tile.setAttribute('aria-current', String(i === current)); count(tile, i === current); });
    if (started) reveal();
    started = true;
    if (announce) q('rca-live').textContent = `${item.label}: ${item.count} ${item.count === 1 ? 'course' : 'courses'}.`;
    syncTimer();
  }
  controls.hidden = false;
  q('rca-prev').addEventListener('click', () => select(current - 1, true));
  q('rca-next').addEventListener('click', () => select(current + 1, true));
  q('rca-pause').addEventListener('click', () => { paused = !paused; syncTimer(); });
  root.addEventListener('pointerenter', event => { if (event.pointerType !== 'touch') { hovered = true; syncTimer(); } });
  root.addEventListener('pointerleave', () => { hovered = false; syncTimer(); });
  root.addEventListener('focusin', () => { focused = true; syncTimer(); });
  root.addEventListener('focusout', () => { setTimeout(() => { focused = root.contains(document.activeElement); syncTimer(); }, 0); });
  controls.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') { event.preventDefault(); select(current + (event.key === 'ArrowRight' ? 1 : -1), true); }
  });
  tiles.forEach((tile, i) => tile.addEventListener('click', () => select(i, false)));
  const preferencesChanged = () => { tiles.forEach(tile => count(tile, false)); syncTimer(); };
  motion.addEventListener('change', preferencesChanged);
  new MutationObserver(preferencesChanged).observe(document.documentElement, { attributes: true, attributeFilter: ['data-shade'] });
  document.addEventListener('visibilitychange', preferencesChanged);
  new IntersectionObserver(entries => { visible = entries[0].isIntersecting; syncTimer(); }).observe(root);
  select(0, false);
})();

/* Shared RCM hero light and particle enhancement. */
(()=>{if(document.querySelector("script[data-rcm-hero-effects]"))return;const s=document.createElement("script");s.src="/assets/rcm-hero-effects.js?v=5-scheduler";s.dataset.rcmHeroEffects="";document.head.append(s);})();
