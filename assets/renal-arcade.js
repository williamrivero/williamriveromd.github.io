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

(() => {
  'use strict';
  const storageKey = 'rcm-arcade-favorites-v1';
  const cards = Array.from(document.querySelectorAll('.game-card'));
  cards.forEach(card => { if (!card.dataset.gameId) card.dataset.gameId = card.querySelector('h3').textContent.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); });
  const validIds = new Set(cards.map(card => card.dataset.gameId));
  const read = () => { try { const ids = JSON.parse(localStorage.getItem(storageKey) || '[]'); return new Set(Array.isArray(ids) ? ids.filter(id => validIds.has(id)) : []); } catch { return new Set(); } };
  let favorites = read(), filter = 'all';
  const status = document.getElementById('favorite-status');
  const refresh = () => {
    for (const card of cards) {
      const active = favorites.has(card.dataset.gameId), button = card.querySelector('.favorite-game');
      const title = card.querySelector('h3').textContent;
      button.setAttribute('aria-pressed', String(active));
      button.setAttribute('aria-label', (active ? 'Remove ' : 'Add ') + title + (active ? ' from favorites' : ' to favorites'));
      button.title = active ? 'Remove favorite' : 'Favorite this game';
      card.hidden = filter === 'favorites' && !active;
    }
    document.getElementById('favorite-count').textContent = favorites.size;
    document.getElementById('favorites-empty').hidden = filter !== 'favorites' || favorites.size > 0;
    document.querySelectorAll('[data-game-filter]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.gameFilter === filter)));
  };
  for (const card of cards) {
    const button = document.createElement('button');
    button.type = 'button'; button.className = 'favorite-game';
    button.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M20.7 4.9a5.1 5.1 0 0 0-7.2 0L12 6.4l-1.5-1.5a5.1 5.1 0 0 0-7.2 7.2L12 21l8.7-8.9a5.1 5.1 0 0 0 0-7.2Z"/></svg>';
    button.addEventListener('click', () => {
      const id = card.dataset.gameId;
      if (favorites.has(id)) favorites.delete(id); else favorites.add(id);
      let saved = true; try { localStorage.setItem(storageKey, JSON.stringify([...favorites])); } catch { saved = false; }
      refresh();
      status.textContent = saved ? 'Favorites saved on this device.' : 'Favorites are available for this visit. Browser storage is unavailable.';
      if (card.hidden) document.querySelector('[data-game-filter="favorites"]').focus();
    });
    const art = card.querySelector('.game-art');
    Array.from(art.children).forEach(child => child.setAttribute('aria-hidden', 'true'));
    art.appendChild(button);
  }
  document.querySelectorAll('[data-game-filter]').forEach(button => button.addEventListener('click', () => {
    filter = button.dataset.gameFilter; status.textContent = ''; refresh();
  }));
  window.addEventListener('storage', event => { if (event.key === storageKey || event.key === null) { favorites = read(); refresh(); } });
  document.getElementById('arcade-filters').hidden = false;
  refresh();
})();
