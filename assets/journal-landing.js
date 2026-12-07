/* Topic previews are generated from the existing appraisal library. */
(() => {
  'use strict';
  const hero = document.querySelector('.jl-hero');
  if (!hero) return;
  const topics = JSON.parse(document.getElementById('jl-data').textContent);
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let index = 0, paused = false, hovered = false, focused = false, visible = true, timer;
  const q = s => hero.querySelector(s);
  const low = () => reduced.matches || ['dim', 'epaper'].includes(document.documentElement.dataset.shade) || document.documentElement.dataset.motion === 'off' || navigator.connection?.saveData;
  function schedule() {
    clearTimeout(timer);
    if (!paused && !hovered && !focused && visible && !document.hidden && !low()) timer = setTimeout(() => { render(index + 1); }, 7000);
  }
  const animations = new Map();
  function count(el, total) {
    cancelAnimationFrame(animations.get(el));
    if (low()) { el.textContent = total; return; }
    el.textContent = '0';
    const start = performance.now();
    function tick(now) {
      const t = Math.min(1, (now - start) / 750);
      el.textContent = Math.round(total * (1 - Math.pow(1 - t, 3)));
      if (t < 1 && !low() && !document.hidden) animations.set(el, requestAnimationFrame(tick));
      else el.textContent = total;
    }
    animations.set(el, requestAnimationFrame(tick));
  }
  function render(next, manual = false) {
    index = (next + topics.length) % topics.length;
    const t = topics[index];
    q('#jl-topic').textContent = t.label;
    q('#jl-position').textContent = String(index + 1).padStart(2, '0') + ' / ' + String(topics.length).padStart(2, '0');
    q('#jl-topic-link').textContent = 'Browse ' + t.label + ' →';
    q('#jl-topic-link').dataset.jlTopic = t.key;
    q('#jl-topic-link').href = '#latest';
    // The right panel is the clue stack (tools/journal_club/clue_stack.py); an older topic preview may still exist.
    if (q('#jl-paper-title')) {
      q('#jl-paper-topic').textContent = t.label;
      q('#jl-paper-title').textContent = t.title;
      q('#jl-paper-meta').textContent = t.meta;
      q('#jl-paper-link').href = t.href;
    }
    const tile = document.querySelector('#jl-topic-count');
    tile.dataset.jlTopic = t.key;
    tile.querySelector('span').textContent = t.label;
    tile.setAttribute('aria-label', `${t.count} appraisals: ${t.label}`);
    count(tile.querySelector('strong'), t.count);
    if (manual) q('#jl-status').textContent = `${t.label}. ${t.count} appraisals.`;
    schedule();
  }
  q('.jl-controls').hidden = false;
  q('#jl-prev').addEventListener('click', () => render(index - 1, true));
  q('#jl-next').addEventListener('click', () => render(index + 1, true));
  q('#jl-pause').addEventListener('click', e => {
    paused = !paused; e.currentTarget.setAttribute('aria-pressed', String(paused));
    e.currentTarget.setAttribute('aria-label', paused ? 'Resume topic rotation' : 'Pause topic rotation');
    e.currentTarget.textContent = paused ? '▶' : 'Ⅱ'; schedule();
  });
  hero.addEventListener('mouseenter', () => { hovered = true; schedule(); });
  hero.addEventListener('mouseleave', () => { hovered = false; schedule(); });
  hero.addEventListener('focusin', () => { focused = true; schedule(); });
  hero.addEventListener('focusout', () => setTimeout(() => { focused = hero.contains(document.activeElement); schedule(); }, 0));
  document.addEventListener('visibilitychange', schedule);
  reduced.addEventListener('change', schedule);
  new MutationObserver(schedule).observe(document.documentElement, {attributes:true, attributeFilter:['data-shade','data-motion','data-theme']});
  new IntersectionObserver(entries => { visible = entries[0].isIntersecting; schedule(); }).observe(hero);
  document.addEventListener('click', e => {
    const link = e.target.closest('[data-jl-topic]');
    if (!link) return;
    const button = [...document.querySelectorAll('.jcl-tbtn')].find(b => b.dataset.topic === link.dataset.jlTopic);
    if (!button) return;
    document.querySelector('.jcl-clear').click();
    button.click();
    document.querySelector('#jcl-q').focus({preventScroll:true});
  });
  document.querySelectorAll('.jl-count strong').forEach(el => count(el, Number(el.textContent)));
  render(0);
})();
