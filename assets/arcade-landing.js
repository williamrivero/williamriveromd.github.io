(() => {
  'use strict';
  const hero = document.querySelector('.al-hero');
  if (!hero) return;
  const panels = [...hero.querySelectorAll('.al-preview')];
  const tiles = [...document.querySelectorAll('.al-count')];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const pause = document.getElementById('al-pause');
  const bar = hero.querySelector('.al-progress i');
  let current = 0, paused = false, hovered = false, focused = false, visible = true;
  let elapsed = 0, last = 0, frame = 0;
  const lowMotion = () => reduced.matches || document.documentElement.dataset.shade === 'epaper';
  const stopped = () => paused || lowMotion() || hovered || focused || !visible || document.hidden;
  const countFrames = new Map();
  function finishCounts() {
    countFrames.forEach(id => cancelAnimationFrame(id)); countFrames.clear();
    tiles.forEach(tile => { const n = tile.querySelector('.al-number'); n.textContent = n.dataset.total; });
  }
  function count(tile) {
    finishCounts();
    const number = tile.querySelector('.al-number'), total = Number(number.dataset.total);
    if (stopped()) return;
    number.textContent = '0';
    const start = performance.now();
    function tick(now) {
      const ratio = Math.min(1, (now - start) / 650);
      number.textContent = String(Math.round(total * (1 - (1-ratio)**3)));
      if (ratio < 1) countFrames.set(number, requestAnimationFrame(tick));
      else countFrames.delete(number);
    }
    countFrames.set(number, requestAnimationFrame(tick));
  }
  function select(index, announce = false) {
    current = (index + panels.length) % panels.length;
    const panel = panels[current], tile = tiles[current];
    panels.forEach((p,i) => { p.hidden = i !== current; });
    tiles.forEach((t,i) => { if(i === current) t.setAttribute('aria-current','true'); else t.removeAttribute('aria-current'); });
    document.getElementById('al-title').textContent = panel.dataset.title;
    document.getElementById('al-description').textContent = panel.dataset.description;
    document.getElementById('al-position').textContent = `${String(current+1).padStart(2,'0')} / ${String(panels.length).padStart(2,'0')}`;
    const link = document.getElementById('al-category-link');
    link.href = tile.getAttribute('href'); link.textContent = `Explore ${panel.dataset.label.toLowerCase()} ↗`;
    if (announce) document.getElementById('al-status').textContent = `${panel.dataset.label}. ${panel.querySelector('h2').textContent}.`;
    elapsed = 0; bar.style.transform = 'scaleX(0)'; count(tile);
  }
  function loop(now) {
    if (stopped()) { frame = 0; last = 0; return; }
    if (last) elapsed += now-last;
    last = now;
    if (elapsed >= 7000) select(current+1);
    bar.style.transform = `scaleX(${elapsed/7000})`;
    frame = requestAnimationFrame(loop);
  }
  function sync() {
    pause.textContent = paused ? 'Resume motion' : 'Pause motion';
    pause.setAttribute('aria-pressed', String(paused));
    pause.disabled = lowMotion();
    if (lowMotion()) pause.textContent = 'Motion off';
    if (stopped()) { cancelAnimationFrame(frame); frame = 0; last = 0; finishCounts(); }
    else if (!frame) frame = requestAnimationFrame(loop);
  }
  hero.querySelector('.al-controls').hidden = false;
  document.getElementById('al-prev').addEventListener('click', () => select(current-1,true));
  document.getElementById('al-next').addEventListener('click', () => select(current+1,true));
  pause.addEventListener('click', () => { paused = !paused; sync(); });
  hero.addEventListener('pointerenter', e => { if(e.pointerType === 'mouse') { hovered = true; sync(); } });
  hero.addEventListener('pointerleave', () => { hovered = false; sync(); });
  hero.addEventListener('focusin', () => { focused = true; sync(); });
  hero.addEventListener('focusout', () => { queueMicrotask(() => { focused = hero.contains(document.activeElement); sync(); }); });
  document.addEventListener('visibilitychange',sync);
  reduced.addEventListener('change',sync);
  new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-shade']});
  if ('IntersectionObserver' in window) new IntersectionObserver(([entry]) => { visible=entry.isIntersecting; sync(); }).observe(hero);
  // Category links remain ordinary deep links, including without JavaScript.
  tiles.forEach((tile,i) => tile.addEventListener('click', () => {
    document.querySelector('[data-game-filter="all"]')?.click();
    select(i,true);
  }));
  document.getElementById('al-category-link').addEventListener('click', () => document.querySelector('[data-game-filter="all"]')?.click());
  select(0); sync();
})();

/* Shared RCM hero light and particle enhancement. */
(()=>{if(document.querySelector("script[data-rcm-hero-effects]"))return;const s=document.createElement("script");s.src="/assets/rcm-hero-effects.js?v=159f8daeda";s.dataset.rcmHeroEffects="";document.head.append(s);})();
