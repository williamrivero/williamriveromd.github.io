/* /watch/ landing: the group reel and the "screening room" panel (tools/watch/landing_composition.py, Dec 7 2026).
   Everything comes from #wl-data, which the script reads from the video library on the page. Motion is CSS
   (transform/opacity); the progress bar's animationend advances the screen, so every pause rule in CSS also stops it. */
(() => {
  'use strict';
  const hero = document.querySelector('.wl-hero');
  const panel = hero && hero.querySelector('.wlsr');
  const dataEl = document.getElementById('wl-data');
  if (!hero || !panel || !dataEl) return;
  const data = JSON.parse(dataEl.textContent);
  const vids = data.videos, groups = data.groups;
  const doc = document.documentElement;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const saveData = () => !!(navigator.connection && navigator.connection.saveData);
  const low = () => reduced.matches || ['dim', 'epaper'].includes(doc.dataset.shade) || doc.dataset.motion === 'off' || saveData();
  const $ = s => hero.querySelector(s);
  const screen = panel.querySelector('.wlsr-screen');
  const frame = panel.querySelector('.wlsr-frame');
  const bar = panel.querySelector('.wlsr-bar i');
  const pauseBtns = [$('#wl-pause'), panel.querySelector('.wlsr-pause')];
  const ORIGINS = [['50%', '50%'], ['20%', '30%'], ['80%', '35%'], ['30%', '75%'], ['72%', '70%']];
  let vi = 0, gi = 0, paused = false;
  const pad = n => String(n).padStart(2, '0');
  const gIndex = id => Math.max(0, groups.findIndex(g => g.id === id));
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'})[c]);

  function run() {
    panel.classList.remove('is-run');
    if (low()) return;
    void panel.offsetWidth;              // restart the CSS animations
    panel.classList.add('is-run');
  }

  const anims = new Map();
  function count(el, total) {
    cancelAnimationFrame(anims.get(el));
    if (low()) { el.textContent = total; return; }
    const start = performance.now();
    const tick = now => {
      const t = Math.min(1, (now - start) / 700);
      el.textContent = Math.round(total * (1 - Math.pow(1 - t, 3)));
      if (t < 1 && !document.hidden) anims.set(el, requestAnimationFrame(tick)); else el.textContent = total;
    };
    anims.set(el, requestAnimationFrame(tick));
  }

  function setGroup(i) {
    if (i === gi && $('#wl-topic').textContent === groups[i].label) return;
    gi = i; const g = groups[i];
    $('#wl-position').textContent = pad(i + 1) + ' / ' + pad(groups.length);
    $('#wl-topic').textContent = g.label;
    $('#wl-topic-desc').textContent = g.desc;
    const link = $('#wl-topic-link');
    link.href = '#' + g.id;
    link.textContent = 'Browse ' + g.count + ' video' + (g.count === 1 ? '' : 's') + ' →';
    const tile = document.getElementById('wl-topic-count');
    if (tile) {
      tile.href = '#' + g.id;
      tile.querySelector('span').textContent = g.label;
      tile.setAttribute('aria-label', g.count + ' videos: ' + g.label);
      count(tile.querySelector('strong'), g.count);
    }
  }

  function queue() {
    const items = [1, 2, 3].map(k => (vi + k) % vids.length);
    panel.querySelector('#wlsr-queue').innerHTML = items.map(i =>
      `<li><a class="wlsr-q" href="${esc(vids[i].href)}" data-i="${i}"><span class="wlsr-qn" aria-hidden="true">${pad(i + 1)}</span>` +
      `<span class="wlsr-qt">${esc(vids[i].title)}</span><span class="wlsr-qd">${esc(vids[i].dur)}</span></a></li>`).join('');
  }

  function show(i, manual) {
    vi = (i + vids.length) % vids.length;
    const v = vids[vi];
    screen.href = v.href;
    screen.dataset.xplSrc = v.src;
    screen.dataset.xplTitle = v.title;
    if (v.captions) screen.dataset.xplCaptions = v.captions; else delete screen.dataset.xplCaptions;
    screen.setAttribute('aria-label', 'Play the video: ' + v.title + ', ' + v.dur);
    panel.querySelector('.wlsr-len').textContent = v.dur;
    const imgs = frame.querySelectorAll('.wlsr-img');
    const cur = frame.querySelector('.wlsr-img.is-on') || imgs[0];
    const next = cur === imgs[0] ? imgs[1] : imgs[0];
    const o = ORIGINS[vi % ORIGINS.length];
    next.style.setProperty('--ox', o[0]); next.style.setProperty('--oy', o[1]);
    next.classList.remove('is-kb');
    next.hidden = false;
    next.src = v.poster;
    void next.offsetWidth;
    next.classList.add('is-on', 'is-kb');
    cur.classList.remove('is-on');      // keeps is-kb, so it fades out without jumping back to scale 1
    frame.prepend(next);                // the lightbox takes its poster from the first image
    panel.querySelector('#wlsr-pos').textContent = pad(vi + 1) + ' / ' + pad(vids.length);
    panel.querySelector('#wlsr-group').textContent = groups[gIndex(v.group)].label;
    panel.querySelector('#wlsr-title').textContent = v.title;
    panel.querySelector('#wlsr-dur').textContent = v.dur;
    const tool = panel.querySelector('#wlsr-tool');
    tool.href = v.tool; tool.textContent = v.tool_label + ' →';
    queue();
    setGroup(gIndex(v.group));
    if (manual) $('#wl-status').textContent = 'Now showing ' + v.title + ', ' + v.dur + '.';
    if (!low()) { const pre = new Image(); pre.src = vids[(vi + 1) % vids.length].poster; }
    run();
  }

  function setPaused(p) {
    paused = p;
    panel.classList.toggle('is-paused', p);
    const [reelBtn, panelBtn] = pauseBtns;
    if (reelBtn) {
      reelBtn.setAttribute('aria-pressed', String(p));
      reelBtn.setAttribute('aria-label', p ? 'Resume the preview' : 'Pause the preview');
      reelBtn.textContent = p ? '▶' : 'Ⅱ';
    }
    if (panelBtn) {
      panelBtn.setAttribute('aria-pressed', String(p));
      panelBtn.querySelector('.wlsr-lbl').textContent = p ? 'Play' : 'Pause';
    }
  }

  bar.addEventListener('animationend', () => { if (!paused && !low()) show(vi + 1); });
  $('.wl-controls').hidden = false;
  pauseBtns.forEach(b => { if (b) { b.hidden = false; b.addEventListener('click', () => setPaused(!paused)); } });
  const jumpGroup = d => {
    const g = (gi + d + groups.length) % groups.length;
    show(vids.findIndex(v => v.group === groups[g].id), true);
  };
  $('#wl-prev').addEventListener('click', () => jumpGroup(-1));
  $('#wl-next').addEventListener('click', () => jumpGroup(1));
  panel.addEventListener('click', e => {
    const q = e.target.closest('.wlsr-q');
    if (!q || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    show(Number(q.dataset.i), true);
    screen.focus({preventScroll: true});
  });
  const restart = () => run();
  reduced.addEventListener && reduced.addEventListener('change', restart);
  new MutationObserver(restart).observe(doc, {attributes: true, attributeFilter: ['data-shade', 'data-motion']});
  document.querySelectorAll('.wl-count strong').forEach(el => count(el, Number(el.textContent)));
  run();
})();
