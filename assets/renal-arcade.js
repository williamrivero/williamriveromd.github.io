(() => {
  'use strict';
  const hero = document.querySelector('.arcade-hero');
  const button = document.getElementById('arcade-motion');
  if (!hero || !button) return;
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  let enabled = !preference.matches;
  let inView = true;
  const update = () => {
    // Do not create animations at all until motion is allowed.
    if (enabled) hero.setAttribute('data-animated', '');
    hero.dataset.motion = enabled && inView && !document.hidden ? 'running' : 'paused';
    button.textContent = enabled ? 'Pause animation' : 'Play animation';
    button.setAttribute('aria-pressed', String(enabled));
  };
  button.hidden = false;
  button.addEventListener('click', () => { enabled = !enabled; update(); });
  preference.addEventListener('change', () => { enabled = !preference.matches; update(); });
  document.addEventListener('visibilitychange', update);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => { inView = entry.isIntersecting; update(); }).observe(hero);
  }
  update();
})();
