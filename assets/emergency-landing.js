(() => {
  'use strict';
  const hero = document.querySelector('.er-hero');
  if (!hero) return;
  const data = JSON.parse(document.querySelector('#er-categories').textContent);
  const controls = hero.querySelector('.er-controls');
  const pause = hero.querySelector('[data-er-pause]');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const root = document.documentElement;
  let index = 0, paused = false, hovered = false, focused = false, visible = true, timer;
  const counts = [...document.querySelectorAll('.er-count')];
  const panels = [...hero.querySelectorAll('[data-preview]')];
  const frames = new Map();
  controls.hidden = false;
  function still() {
    return reduced.matches || ['dim', 'epaper'].includes(root.dataset.shade) || root.dataset.motion === 'off' || navigator.connection?.saveData;
  }
  function countUp(tile) {
    const number = tile.querySelector('.er-number'), total = Number(number.dataset.total);
    cancelAnimationFrame(frames.get(number));
    if (still() || paused || document.hidden || !visible) { number.textContent = total; return; }
    number.textContent = '0';
    const start = performance.now();
    function tick(now) {
      const p = Math.min(1, (now - start) / 650);
      number.textContent = Math.round(total * (1 - Math.pow(1 - p, 3)));
      if (p < 1) frames.set(number, requestAnimationFrame(tick));
    }
    frames.set(number, requestAnimationFrame(tick));
  }
  function finishCounts() {
    counts.forEach(tile => { const n = tile.querySelector('.er-number'); cancelAnimationFrame(frames.get(n)); n.textContent = n.dataset.total; });
  }
  function sync() {
    clearTimeout(timer);
    pause.textContent = paused ? 'Resume categories' : 'Pause categories';
    pause.setAttribute('aria-pressed', String(paused));
    if (still() || paused || document.hidden || !visible) finishCounts();
    if (!still() && !paused && !hovered && !focused && !document.hidden && visible) timer = setTimeout(() => select(index + 1), 6500);
  }
  function select(next, manual = false) {
    index = (next + data.length) % data.length;
    const item = data[index];
    hero.querySelector('#er-verb').textContent = item.verb;
    hero.querySelector('#er-current').textContent = item.title;
    hero.querySelector('#er-desc').textContent = item.desc;
    hero.querySelector('#er-position').textContent = `${String(index + 1).padStart(2, '0')} / 05`;
    const link = hero.querySelector('#er-selected-link');
    link.href = item.href; link.textContent = `Open ${item.title} ↗`;
    panels.forEach((p, i) => { p.hidden = i !== index; });
    finishCounts();
    counts.forEach((tile, i) => tile.classList.toggle('is-active', i === index));
    countUp(counts[index]);
    if (manual) hero.querySelector('#er-status').textContent = `${item.title}. ${item.desc}`;
    sync();
  }
  hero.querySelector('[data-er-prev]').addEventListener('click', () => select(index - 1, true));
  hero.querySelector('[data-er-next]').addEventListener('click', () => select(index + 1, true));
  pause.addEventListener('click', () => { paused = !paused; sync(); });
  hero.addEventListener('pointerenter', e => { if (e.pointerType !== 'touch') { hovered = true; sync(); } });
  hero.addEventListener('pointerleave', () => { hovered = false; sync(); });
  hero.addEventListener('focusin', () => { focused = true; sync(); });
  hero.addEventListener('focusout', () => setTimeout(() => { focused = hero.contains(document.activeElement); sync(); }, 0));
  document.addEventListener('visibilitychange', sync);
  reduced.addEventListener('change', sync);
  new MutationObserver(sync).observe(root, { attributes: true, attributeFilter: ['data-shade', 'data-motion'] });
  new IntersectionObserver(entries => { visible = entries[0].isIntersecting; sync(); }).observe(hero);
  window.addEventListener('beforeprint', () => { clearTimeout(timer); finishCounts(); });
  window.addEventListener('afterprint', sync);
  countUp(counts[0]); sync();
  if (!document.querySelector('script[data-rcm-hero-effects]')) {
    const script = document.createElement('script');
    script.src = '/assets/rcm-hero-effects.js?v=6-emergency'; script.dataset.rcmHeroEffects = '1';
    document.head.append(script);
  }
})();
