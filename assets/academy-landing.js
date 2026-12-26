/* Progressive enhancement: course links and counts remain available without JS. */
(() => {
  'use strict';
  const root = document.querySelector('.rca-landing');
  if (!root) return;
  const data = JSON.parse(document.getElementById('rca-data').textContent);
  const q = id => document.getElementById(id);
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  let current = 0, paused = false, hovered = false, focused = false, visible = true, timer;
  const de = document.documentElement;
  const saver = () => !!(navigator.connection && navigator.connection.saveData);
  // Still: no auto-advance. Reduced motion, E-paper, Dim, motion off, data saver, and the hero's "Pause hero effects".
  const fxStill = () => root.querySelector('.rcm-fx-toggle[aria-pressed="true"]') !== null;
  const still = () => motion.matches || de.dataset.shade === 'epaper' || de.dataset.shade === 'dim' || de.dataset.motion === 'off' || saver() || fxStill();
  // Card motion: transform and opacity only, off for reduced motion, E-paper and motion=off.
  const calm = () => still();
  const HOLD = 7000;
  let fill = null;
  // Book flip (tools/academy/book_flip.py): leaf j = right page of track j (front) + left page of track j+1 (back).
  const book = root.querySelector('.bkf');
  const leaves = book ? [...book.querySelectorAll('.bkf-leaf')] : [];
  const bar = book && book.querySelector('.bkf-timer').animate ? book.querySelector('.bkf-timer') : null;
  const bookPause = book && book.querySelector('.bkf-pause');
  let shown = 0;
  function turn(index) {
    if (!book) return;
    const n = leaves.length;
    // Pages in view: the left page (back of leaf index-1, or the inside cover) and the right page (front of leaf index, or the last page).
    book.classList.toggle('is-calm', calm());
    leaves.forEach((leaf, j) => {
      const flip = j < index, was = leaf.classList.contains('is-flipped');
      if (flip !== was && !calm()) {
        // Turning leaves ride on top; a riffle back to the first track staggers them.
        leaf.classList.add('is-turning');
        leaf.style.zIndex = 80 + (flip ? j : n - j);
        const delay = Math.min(4, flip ? j - shown : shown - 1 - j) * 110;
        leaf.style.transitionDelay = `${Math.max(0, delay)}ms`;
        clearTimeout(leaf._t);
        leaf._t = setTimeout(() => { leaf.classList.remove('is-turning'); leaf.style.zIndex = flip ? 10 + j : 40 - j; leaf.style.transitionDelay = ''; }, 1000 + Math.max(0, delay));
      } else if (!leaf.classList.contains('is-turning')) {
        leaf.style.zIndex = flip ? 10 + j : 40 - j;
      }
      leaf.classList.toggle('is-flipped', flip);
      leaf.querySelector('.bkf-front').inert = j !== index;
      leaf.querySelector('.bkf-back').inert = j !== index - 1;
    });
    book.querySelector('.bkf-base-l').inert = index !== 0;
    book.querySelector('.bkf-base-r').inert = index !== n;
    book.querySelectorAll('.bkf-page').forEach(page => {
      const live = !page.closest('[inert]');
      page.tabIndex = live ? 0 : -1;
      page.setAttribute('aria-hidden', String(!live || page.classList.contains('bkf-l')));
      if (page.classList.contains('bkf-l')) page.tabIndex = -1; // the right page is the one link per spread
    });
    book.querySelector('.bkf-at').textContent = String(index + 1).padStart(2, '0');
    shown = index;
  }
  function syncTimer() {
    clearTimeout(timer);
    if (book) {
      book.classList.toggle('is-paused', paused);
      book.classList.toggle('is-calm', calm());
      bookPause.hidden = still();
      bookPause.setAttribute('aria-pressed', String(paused));
      bookPause.querySelector('.bkf-lbl').textContent = paused ? 'Play' : 'Pause';
    }
    if (fill) { fill.cancel(); fill = null; }
    if (!paused && !hovered && !focused && visible && !document.hidden && !still()) {
      timer = setTimeout(() => select(current + 1, false), HOLD);
      // The line under the book fills over the same seven seconds as the timer.
      if (bar) fill = bar.animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: HOLD, easing: 'linear', fill: 'forwards' });
    }
  }
  function select(index, announce) {
    current = (index + data.length) % data.length;
    const item = data[current];
    turn(current);
    if (announce) q('rca-live').textContent = `${item.label}: ${item.count} ${item.count === 1 ? 'track' : 'tracks'}.`;
    syncTimer();
  }
  root.addEventListener('pointerenter', event => { if (event.pointerType !== 'touch') { hovered = true; syncTimer(); } });
  root.addEventListener('pointerleave', () => { hovered = false; syncTimer(); });
  root.addEventListener('focusin', () => { focused = true; syncTimer(); });
  root.addEventListener('focusout', () => { setTimeout(() => { focused = root.contains(document.activeElement); syncTimer(); }, 0); });
  if (book) {
    book.querySelector('.bkf-prev').addEventListener('click', () => select(current - 1, true));
    book.querySelector('.bkf-next').addEventListener('click', () => select(current + 1, true));
    bookPause.addEventListener('click', () => { paused = !paused; syncTimer(); });
    book.addEventListener('keydown', event => {
      if ((event.key === 'ArrowLeft' || event.key === 'ArrowRight') && !event.altKey && !event.metaKey) {
        event.preventDefault(); select(current + (event.key === 'ArrowRight' ? 1 : -1), true);
      }
    });
    // Swipe on touch screens: left = next page, right = previous; vertical scrolling stays with the page.
    const stage = book.querySelector('.bkf-stage');
    let sx = 0, sy = 0, swiping = false, swiped = false;
    stage.addEventListener('pointerdown', e => { if (e.pointerType === 'mouse') return; sx = e.clientX; sy = e.clientY; swiping = true; swiped = false; });
    stage.addEventListener('pointerup', e => {
      if (!swiping) return; swiping = false;
      const dx = e.clientX - sx, dy = e.clientY - sy;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.3) { swiped = true; select(current + (dx < 0 ? 1 : -1), true); }
    });
    stage.addEventListener('pointercancel', () => { swiping = false; });
    stage.addEventListener('click', e => { if (swiped) { e.preventDefault(); swiped = false; } }, true);
    // "Pause hero effects" (rcm-hero-effects.js) is added after load: watch for it.
    // Observe only that button (never our own controls, whose aria-pressed syncTimer writes).
    let fxWatched = false;
    const watchFx = () => {
      const fx = root.querySelector('.rcm-fx-toggle');
      if (!fx || fxWatched) return;
      fxWatched = true;
      new MutationObserver(() => syncTimer()).observe(fx, { attributes: true, attributeFilter: ['aria-pressed'] });
      syncTimer();
    };
    new MutationObserver(watchFx).observe(root, { childList: true, subtree: true });
    watchFx();
    addEventListener('beforeprint', () => { book.classList.add('is-calm'); });
  }
  const preferencesChanged = () => syncTimer();
  motion.addEventListener('change', preferencesChanged);
  new MutationObserver(preferencesChanged).observe(document.documentElement, { attributes: true, attributeFilter: ['data-shade', 'data-motion'] });
  document.addEventListener('visibilitychange', preferencesChanged);
  new IntersectionObserver(entries => { visible = entries[0].isIntersecting; syncTimer(); }).observe(root);
  select(0, false);
  // Sections folded under "More about the Academy" open when a link points into them.
  const reveal = () => { const el = location.hash.length > 1 && document.getElementById(location.hash.slice(1)), fold = el && el.closest('details'); if (fold && !fold.open) { fold.open = true; el.scrollIntoView(); } };
  addEventListener('hashchange', reveal); reveal();
})();

/* Shared RCM hero light and particle enhancement. */
(()=>{if(document.querySelector("script[data-rcm-hero-effects]"))return;const s=document.createElement("script");s.src="/assets/rcm-hero-effects.js?v=159f8daeda";s.dataset.rcmHeroEffects="";document.head.append(s);})();
