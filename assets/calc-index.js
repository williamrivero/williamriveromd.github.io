/* Calculator library (Dec 1 2026): guides/calculators.html (laid out by tools/calculators/build_calc_index.py). Reads the index's own cards (the .calc-results sections stay in the
   page as the no-JavaScript fallback) and renders one results pane: category, Favorites, Recently used, or ranked
   search across every category (guides/calc-search-index.json, fetched on first focus). Phones open a calculator
   in a full-height flyout (?panel=1); larger screens open the full page and Back restores the index. */
(function () {
  'use strict';
  // Missing hrefs must not become literal /null links in the rendered library.
  function validLink(value) {
    return typeof value === 'string' && value.trim() !== '' &&
      !/(^|[/?#=&])(?:null|undefined|none)(?=$|[/?#=&.]|%23)/i.test(value);
  }

  var d = document, H = d.documentElement;
  var FAV = 'wgmr-calc-favs', REC = 'rcm-calc-recent', VIEW = 'rcm-calc-view', STATE = 'rcm-calc-prev-state';
  var phone = window.matchMedia('(max-width: 640px)');
  // tablet: 641-1099 px, or any touch screen up to 1366 px (iPad Pro); it opens the flyout as a right-side panel
  var tablet = window.matchMedia('(min-width: 641px) and (max-width: 1099px), (pointer: coarse) and (min-width: 641px) and (max-width: 1366px)');
  var narrow = window.matchMedia('(max-width: 760px)');   // categories in a bottom sheet
  function mode() { return phone.matches ? 'phone' : tablet.matches ? 'tablet' : 'desktop'; }
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function get(k, def) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? def : v; } catch (e) { return def; } }
  function put(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }

  var res = $('.calc-results'), grid = $('#cv-grid'), search = $('#cf-search');
  if (!res || !grid) return;
  H.classList.add('cv-js');

  /* ── data from the page's own cards ── */
  var SECS = [], CARDS = [], byHref = {};
  function typeOf(tag, title, desc) {
    var s = (tag + ' ' + title).toLowerCase(), all = s + ' ' + desc.toLowerCase();
    if (/decision|which .*(do i|should)|helper|pathway|algorithm|work-?up|triage|sorter/.test(s)) return 'Decision helper';
    if (/interpret|interpreter|reading|decoder|analy[sz]er/.test(s)) return 'Interpreter';
    if (/tracker|track|log\b|diary|planner|timeline|trend|schedule|checklist/.test(s)) return 'Tracker';
    if (/teaching|physiology|explorer|simulat|learn|tutorial|visuali/.test(all) && !/score|calculator/.test(s)) return 'Teaching tool';
    if (/score|scale|index\b|criteria|questionnaire|prom|grade|staging|class|risk|frail|screen/.test(s)) return 'Score';
    return 'Calculator';
  }
  $$(':scope > section.section', res).forEach(function (sec) {
    var name = ($(':scope > h2', sec) || {}).textContent || sec.id;
    var color = (sec.getAttribute('style') || '').match(/--sec-color:\s*([^;]+)/);
    var S = { id: sec.id, name: name.trim(), grp: sec.getAttribute('data-grp'), color: color ? color[1].trim() : '#1a6b72', aud: sec.getAttribute('data-audience') || '', cards: [] };
    SECS.push(S);
    $$('.related-card', sec).forEach(function (a, i) {
      var href = a.getAttribute('href');
      if (!validLink(href)) return;
      var tag = (($('.related-card-tag', a) || {}).textContent || '').trim();
      var title = (($('.related-card-title', a) || {}).textContent || '').trim();
      var desc = (($('.related-card-desc', a) || {}).textContent || '').trim();
      var c = byHref[href];
      if (c) { c.secs.push(S); S.cards.push(c); return; }   // listed in two categories: one card
      c = { href: href, tag: tag, title: title, desc: desc, sec: S, secs: [S], type: typeOf(tag, title, desc), ord: CARDS.length, extra: '', heads: '' };
      byHref[href] = c; CARDS.push(c); S.cards.push(c);
    });
  });
  var total = CARDS.length;
  // one small colored dot per group (approved palette, Dec 1 2026)
  var GRP = { kidney: 'g1', labs: 'g2', specialties: 'g3', ages: 'g4' };
  SECS.forEach(function (S) { var b = $('.cf-btn[data-filter="' + S.id + '"]'); if (b) b.setAttribute('data-g', GRP[S.grp] || 'g1'); });
  $$('.cf-subhead').forEach(function (h, i) { h.setAttribute('data-g', 'g' + Math.min(i + 1, 4)); });
  $('#cv-total') && ($('#cv-total').textContent = total);
  var allBtn = $('.cf-btn[data-filter="all"] .cf-count'); if (allBtn) allBtn.textContent = total;
  SECS.forEach(function (S) { var b = $('.cf-btn[data-filter="' + S.id + '"] .cf-count'); if (b) b.textContent = S.cards.length; });
  if (search) search.placeholder = 'Search ' + total + ' calculators, e.g. eGFR, Kt/V, phosphate, ACR';

  /* ── state ── */
  var st = { cat: 'all', q: '', sort: false, view: get(VIEW, 'grid') === 'list' ? 'list' : 'grid' };
  var favs = new Set(get(FAV, []));
  function recent() { return get(REC, []).filter(function (r) { return r && byHref[r.h]; }); }

  /* ── search ── */
  var idxLoaded = false, idxLoading = false;
  function loadIndex() {
    if (idxLoaded || idxLoading) return; idxLoading = true;
    fetch('calc-search-index.json').then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j || !j.tools) return;
      j.tools.forEach(function (x) { var c = byHref[x.h]; if (c) { c.heads = (x.k || '').toLowerCase(); c.extra = (x.b || '').toLowerCase(); c.abbr = x.a || ''; } });
      idxLoaded = true; if (st.q) render();
    }).catch(function () {}).then(function () { idxLoading = false; });
  }
  function norm(s) { return s.toLowerCase().replace(/[‐-―]/g, '-').replace(/\s+/g, ' '); }
  function tokens(q) { return norm(q).split(/[\s,]+/).map(function (w) { return w.replace(/^[^\w/]+|[^\w/]+$/g, ''); }).filter(function (w) { return w.length > 0; }); }
  function wordStart(hay, w) { var i = hay.indexOf(w); while (i >= 0) { if (i === 0 || /[^a-z0-9]/.test(hay[i - 1])) return true; i = hay.indexOf(w, i + 1); } return false; }
  function score(c, toks, phrase) {
    var T = norm(c.title), G = norm(c.tag), D = norm(c.desc), S = norm(c.secs.map(function (s) { return s.name; }).join(' ')), total = 0;
    for (var i = 0; i < toks.length; i++) {
      var w = toks[i], s = 0;
      if (wordStart(T, w)) s = 12; else if (T.indexOf(w) >= 0) s = 7;
      if (wordStart(G, w)) s = Math.max(s, 7); else if (G.indexOf(w) >= 0) s = Math.max(s, 5);
      if (!s && wordStart(D, w)) s = 5; else if (!s && D.indexOf(w) >= 0) s = 3;
      if (!s && c.heads && wordStart(c.heads, w)) s = 3;
      if (!s && S.indexOf(w) >= 0) s = 2;
      if (!s && c.extra && wordStart(c.extra, w)) s = 1;
      if (!s) return 0;
      total += s;
    }
    if (phrase.length > 2 && T.indexOf(phrase) >= 0) total += 10;
    if (T.indexOf(phrase) === 0) total += 4;
    return total;
  }
  function mark(text, toks) {
    var out = esc(text); if (!toks.length) return out;
    var re = new RegExp('(' + toks.map(function (w) { return w.replace(/[.*+?^${}()|[\]\\/]/g, '\\$&'); }).sort(function (a, b) { return b.length - a.length; }).join('|') + ')', 'gi');
    return out.replace(/(<[^>]*>)|([^<]+)/g, function (m, tag, txt) { return tag || txt.replace(re, '<mark>$1</mark>'); });
  }

  /* ── render ── */
  function cardHTML(c, toks) {
    var fav = favs.has(c.href);
    return '<a class="cv-card" href="' + esc(c.href) + '" data-h="' + esc(c.href) + '" data-aud="' + esc(c.secs.map(function (s) { return s.aud; }).join(' ')) +
      '" data-g="' + (GRP[c.sec.grp] || 'g1') + '">' +
      '<span class="cv-c-top"><span class="cv-gdot" aria-hidden="true"></span><span class="cv-type">' + esc(c.type) + '</span>' + (c.tag && c.tag.toLowerCase() !== c.type.toLowerCase() ? '<span class="cv-tag">' + mark(c.tag, toks) + '</span>' : '') + '</span>' +
      '<span class="cv-title">' + mark(c.title, toks) + '</span><span class="cv-desc">' + mark(c.desc, toks) + '</span>' +
      (st.q || st.cat === 'favorites' || st.cat === 'recent' ? '<span class="cv-sec">' + esc(c.sec.name) + '</span>' : '') +
      '<button type="button" class="cv-fav' + (fav ? ' on' : '') + '" aria-pressed="' + fav + '" aria-label="' + (fav ? 'Remove from favorites' : 'Save to favorites') + '">' + (fav ? '★' : '☆') + '</button></a>';
  }
  function az(list) { return list.slice().sort(function (a, b) { return a.title.localeCompare(b.title); }); }
  function render() {
    var toks = tokens(st.q), list, html = '', name, count;
    $('#cv-rec-clear').hidden = !(st.cat === 'recent' && !st.q && recent().length);
    if (toks.length) {
      var phrase = norm(st.q.trim());
      list = CARDS.map(function (c) { return { c: c, s: score(c, toks, phrase) }; }).filter(function (x) { return x.s > 0; });
      // when enough tools match by title, tag or purpose, drop the ones that only mention the word deep inside the page
      var strong = toks.length * 5, nStrong = list.filter(function (x) { return x.s >= strong; }).length;
      if (nStrong >= 3) list = list.filter(function (x) { return x.s >= strong; });
      list = list.sort(function (a, b) { return b.s - a.s || a.c.ord - b.c.ord; }).map(function (x) { return x.c; });
      if (st.sort) list = az(list);
      name = 'Results for “' + st.q.trim() + '”'; count = list.length;
      html = list.map(function (c) { return cardHTML(c, toks); }).join('');
      if (!list.length) html = '<p class="cv-none">No calculators match “' + esc(st.q.trim()) + '”. Try a shorter word, a lab name (creatinine, sodium) or an abbreviation (ACR, Kt/V). <button type="button" class="cv-none-clear">Clear search</button></p>';
    } else if (st.cat === 'favorites') {
      list = CARDS.filter(function (c) { return favs.has(c.href); }); if (st.sort) list = az(list);
      name = 'Favorites'; count = list.length;
      html = list.length ? list.map(function (c) { return cardHTML(c, []); }).join('') : '<p class="cv-none">No favorites yet. Tap the ☆ on any calculator to keep it here (saved on this device only).</p>';
    } else if (st.cat === 'recent') {
      list = recent().map(function (r) { return byHref[r.h]; }); if (st.sort) list = az(list);
      name = 'Recently used'; count = list.length;
      html = list.length ? list.map(function (c) { return cardHTML(c, []); }).join('') : '<p class="cv-none">Calculators you open appear here (titles only, never the values you enter; saved on this device).</p>';
    } else if (st.cat === 'all') {
      name = 'All tools'; count = total;
      if (st.sort) html = az(CARDS).map(function (c) { return cardHTML(c, []); }).join('');
      else {
        var grp = null;
        SECS.forEach(function (S) {
          if (!S.cards.length) return;
          if (S.grp !== grp) { grp = S.grp; var gh = $('.calc-group-h[data-grp="' + grp + '"]', res); if (gh) html += '<div class="cv-grp" data-g="' + (GRP[grp] || 'g1') + '">' + esc(gh.textContent) + '</div>'; }
          html += '<div class="cv-sh" data-g="' + (GRP[S.grp] || 'g1') + '"><button type="button" data-cat="' + esc(S.id) + '">' + esc(S.name) + ' <span>' + S.cards.length + '</span></button></div>';
          html += S.cards.map(function (c) { return cardHTML(c, []); }).join('');
        });
      }
    } else {
      var S = SECS.filter(function (x) { return x.id === st.cat; })[0];
      if (!S) { st.cat = 'all'; return render(); }
      list = st.sort ? az(S.cards) : S.cards; name = S.name; count = list.length;
      html = list.map(function (c) { return cardHTML(c, []); }).join('');
    }
    grid.innerHTML = html;
    grid.classList.toggle('cv-list', st.view === 'list');
    $('#cv-cat-name').textContent = name;
    $('#cv-count').textContent = count + (count === 1 ? ' tool' : ' tools');
    $$('.cf-btn').forEach(function (b) { var f = b.getAttribute('data-filter'); b.classList.toggle('active', !st.q && f === st.cat); });
    $$('.cv-q').forEach(function (b) { var on = !st.q && b.getAttribute('data-q') === st.cat; b.classList.toggle('active', on); b.setAttribute('aria-selected', on); });
    $('#cv-fav-n').textContent = favs.size; $('#cv-rec-n').textContent = recent().length;
    $('#cv-sort').setAttribute('aria-pressed', st.sort);
    $$('.cv-view button').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-v') === st.view); });
    var cl = $('.cv-clear'); if (cl) cl.hidden = !st.q;
  }
  function select(cat, scroll) {
    st.cat = cat; st.q = ''; if (search) search.value = '';
    render();
    if (scroll) { var tb = $('.cv-tb'); if (tb) { var y = tb.getBoundingClientRect().top; if (y < 60 || y > innerHeight * .6) tb.scrollIntoView({ block: 'start' }); } }
  }

  /* ── events ── */
  $$('.cf-btn').forEach(function (b) { b.addEventListener('click', function () {
    select(b.getAttribute('data-filter'), true);
    sheet(false);
    if (b.getAttribute('data-filter') !== 'all') history.replaceState(history.state, '', '#' + b.getAttribute('data-filter'));
    else history.replaceState(history.state, '', location.pathname + location.search);
  }); });
  $$('.cv-q').forEach(function (b) { b.addEventListener('click', function () { select(b.getAttribute('data-q'), false); }); });
  $('#cv-rec-clear').addEventListener('click', function () { put(REC, []); render(); });
  $('#cv-sort').addEventListener('click', function () { st.sort = !st.sort; render(); });
  $$('.cv-view button').forEach(function (b) { b.addEventListener('click', function () { st.view = b.getAttribute('data-v'); put(VIEW, st.view); render(); }); });
  var tmr;
  if (search) {
    search.addEventListener('focus', loadIndex);
    search.addEventListener('input', function () { clearTimeout(tmr); tmr = setTimeout(function () { st.q = search.value; render(); }, 90); });
    search.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { search.value = ''; st.q = ''; render(); }
      if (e.key === 'Enter') { e.preventDefault(); var first = $('.cv-card', grid); if (first) { search.blur(); var tb = $('.cv-tb'); tb && tb.scrollIntoView({ block: 'start', behavior: 'smooth' }); } }
    });
  }
  var clr = $('.cv-clear'); if (clr) clr.addEventListener('click', function () { search.value = ''; st.q = ''; render(); search.focus(); });
  d.addEventListener('keydown', function (e) {
    if (e.key === '/' && !e.ctrlKey && !e.metaKey && !/^(INPUT|TEXTAREA|SELECT)$/.test((d.activeElement || {}).tagName || '') && !$('#cv-panel').classList.contains('open')) { e.preventDefault(); search && search.focus(); }
  });
  grid.addEventListener('click', function (e) {
    var f = e.target.closest('.cv-fav');
    if (f) {
      e.preventDefault(); e.stopPropagation();
      var h = f.closest('.cv-card').getAttribute('data-h');
      if (favs.has(h)) favs.delete(h); else favs.add(h);
      put(FAV, Array.from(favs));
      var on = favs.has(h); f.classList.toggle('on', on); f.textContent = on ? '★' : '☆'; f.setAttribute('aria-pressed', on);
      $('#cv-fav-n').textContent = favs.size;
      if (st.cat === 'favorites' && !st.q) render();
      return;
    }
    var sh = e.target.closest('.cv-sh button'); if (sh) { select(sh.getAttribute('data-cat'), true); history.replaceState(history.state, '', '#' + sh.getAttribute('data-cat')); return; }
    if (e.target.closest('.cv-none-clear')) { search.value = ''; st.q = ''; render(); return; }
    var a = e.target.closest('a.cv-card'); if (a) openTool(e, a.getAttribute('data-h'), a.querySelector('.cv-title').textContent);
  });
  d.addEventListener('click', function (e) {   // the Latest strip and the role rail open the same way
    var a = e.target.closest('a.lc-card, a.cap-card');
    if (a && /^calc-[\w-]+\.html$/.test(a.getAttribute('href') || '')) {
      var c = byHref[a.getAttribute('href')];
      openTool(e, a.getAttribute('href'), c ? c.title : a.textContent.trim());
    }
  });

  /* ── open a tool: flyout on phones, full page elsewhere ── */
  function remember() {
    try { sessionStorage.setItem(STATE, JSON.stringify({ cat: st.cat, q: st.q, sort: st.sort, y: scrollY, at: Date.now() })); } catch (x) {}
  }
  function addRecent(h, t) {
    var R = get(REC, []).filter(function (r) { return r && r.h !== h; }); R.unshift({ h: h, t: t, at: Date.now() }); put(REC, R.slice(0, 12));
  }
  var scrim = $('#cv-scrim');
  var P = $('#cv-panel'), frame = $('.cv-p-frame', P), lastFocus = null, closeT = null;
  function openTool(e, href, title) {
    if (!validLink(href)) { e.preventDefault(); return; }
    if (e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    var m = mode();
    // normal navigation to the calculator page; a tool outside /guides/ (the SC/PWD calculator in the Drug Index)
    // always opens as its own page, since it has no flyout view
    if (m === 'desktop' || href.charAt(0) === '/') { remember(); return; }
    e.preventDefault();
    P.classList.toggle('cv-side', m === 'tablet');
    if (m === 'tablet') { scrim.hidden = false; void scrim.offsetWidth; scrim.classList.add('on'); }
    addRecent(href, title);
    lastFocus = d.activeElement;
    clearTimeout(closeT);
    $('#cv-p-title').textContent = title;
    $('.cv-p-open', P).href = href;
    P.classList.add('loading');
    // a fresh iframe each time: a new frame's first load adds no history entry, so Back still closes the panel
    var nf = frame.cloneNode(false); nf.removeAttribute('src'); nf.src = href + '?panel=1';
    nf.addEventListener('load', function () { P.classList.remove('loading'); });
    frame.parentNode.replaceChild(nf, frame); frame = nf;
    P.hidden = false; void P.offsetWidth;
    P.classList.add('open'); H.classList.add('cv-panel-open');
    history.pushState({ cvPanel: 1 }, '', location.href);
    setTimeout(function () { $('.cv-p-x', P).focus({ preventScroll: true }); }, 300);
  }
  function shut() {
    if (!P.classList.contains('open')) return;
    P.classList.remove('open', 'loading'); H.classList.remove('cv-panel-open');
    scrim.classList.remove('on'); setTimeout(function () { if (!P.classList.contains('open')) scrim.hidden = true; }, 300);
    closeT = setTimeout(function () { P.hidden = true; var bl = frame.cloneNode(false); bl.removeAttribute('src'); frame.parentNode.replaceChild(bl, frame); frame = bl; }, 320);
    $('#cv-rec-n').textContent = recent().length; if (st.cat === 'recent' && !st.q) render();
    if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true });
  }
  function closeReq() { if (history.state && history.state.cvPanel) history.back(); else shut(); }
  $('.cv-p-x', P).addEventListener('click', closeReq);
  scrim.addEventListener('click', closeReq);
  window.addEventListener('popstate', function () { if (P.classList.contains('open')) shut(); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && P.classList.contains('open')) closeReq(); });
  window.addEventListener('message', function (e) {
    if (e.origin !== location.origin || !e.data || !e.data.rcmPanel) return;
    if (e.data.rcmPanel === 'close') closeReq();
    if (e.data.rcmPanel === 'ready') P.classList.remove('loading');
  });
  // swipe right on the panel bar closes (inside the calculator, the page itself reports the swipe)
  var sx = 0, sy = 0, bar = $('.cv-p-bar', P);
  bar.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
  bar.addEventListener('touchend', function (e) { var t = e.changedTouches[0]; if (t.clientX - sx > 70 && Math.abs(t.clientY - sy) < 50) closeReq(); }, { passive: true });
  var lastMode = mode();
  window.addEventListener('resize', function () { var m = mode(); if (m !== lastMode) { lastMode = m; if (m === 'desktop' && P.classList.contains('open')) closeReq(); else P.classList.toggle('cv-side', m === 'tablet'); } if (!narrow.matches) sheet(false); });

  /* ── categories: bottom sheet on narrow screens, collapsible sidebar on tablets ── */
  var cBtn = $('#cv-cats-btn'), sScrim = $('#cv-sheet-scrim'), nav = $('#cv-sheet-nav'), sideT = $('#cv-side-toggle');
  function sheet(on) {
    if (!cBtn) return;
    if (on === H.classList.contains('cv-sheet-open')) return;
    H.classList.toggle('cv-sheet-open', on); cBtn.setAttribute('aria-expanded', on);
    if (on) { sScrim.hidden = false; void sScrim.offsetWidth; sScrim.classList.add('on'); var a = $('.cf-btn.active', nav); setTimeout(function () { (a || $('.cv-sheet-x', nav)).focus({ preventScroll: true }); a && a.scrollIntoView({ block: 'nearest' }); }, 60); }
    else { sScrim.classList.remove('on'); setTimeout(function () { if (!H.classList.contains('cv-sheet-open')) sScrim.hidden = true; }, 260); }
  }
  if (cBtn) cBtn.addEventListener('click', function () { sheet(!H.classList.contains('cv-sheet-open')); });
  sScrim.addEventListener('click', function () { sheet(false); cBtn.focus(); });
  $('.cv-sheet-x', nav).addEventListener('click', function () { sheet(false); cBtn.focus(); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && H.classList.contains('cv-sheet-open')) { sheet(false); cBtn.focus(); } });
  function sideSet(collapsed) { H.classList.toggle('cv-nav-collapsed', collapsed); sideT.setAttribute('aria-expanded', !collapsed); }
  if (sideT) {
    sideSet(get('rcm-calc-nav', 'open') === 'closed');
    sideT.addEventListener('click', function () { var c = !H.classList.contains('cv-nav-collapsed'); sideSet(c); put('rcm-calc-nav', c ? 'closed' : 'open'); });
  }

  /* ── start: a #category link selects it; returning from a tool restores the index ── */
  function fromHash() {
    var id = decodeURIComponent((location.hash || '').slice(1));
    if (id && SECS.some(function (S) { return S.id === id; })) { select(id, false); setTimeout(function () { var tb = $('.cv-tb'); tb && tb.scrollIntoView({ block: 'start' }); }, 50); return true; }
    if (id === 'favorites' || id === 'recent') { select(id, false); return true; }
    return false;
  }
  var saved = null; try { saved = JSON.parse(sessionStorage.getItem(STATE)); } catch (x) {}
  if (saved && Date.now() - saved.at < 6 * 3600e3 && !location.hash) {
    st.cat = saved.cat || 'all'; st.q = saved.q || ''; st.sort = !!saved.sort;
    if (search) search.value = st.q;
    if (st.q) loadIndex();
    render();
    if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
    requestAnimationFrame(function () { scrollTo(0, saved.y || 0); setTimeout(function () { scrollTo(0, saved.y || 0); }, 120); });
  } else if (!fromHash()) render();
  window.addEventListener('hashchange', fromHash);
  window.addEventListener('pageshow', function (e) { if (e.persisted) { favs = new Set(get(FAV, [])); render(); } });
  /* ── Sticky search (Dec 8 2026, William: "sticky search bar like the Handouts"). The hero search cannot stick (the hero
     clips its overflow), so once it scrolls away a fixed bar slides in under the top bar with a field mirroring it.
     Fixed position: nothing in the page moves. Wider than 640 px only, like the Handouts page. */
  (function () {
    if (!search) return;
    var bar = d.createElement('div');
    bar.className = 'cv-fbar'; bar.setAttribute('role', 'search'); bar.inert = true; bar.setAttribute('aria-hidden', 'true');
    bar.innerHTML = '<div class="cv-fbar-in"><label class="cv-fbar-l" for="cv-fq">Search calculators</label>' +
      '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-4.2-4.2"/></svg>' +
      '<input id="cv-fq" type="search" autocomplete="off" spellcheck="false" placeholder="' + esc(search.getAttribute('placeholder') || 'Search calculators') + '"></div>';
    d.body.appendChild(bar);
    var fq = $('#cv-fq', bar), ftmr;
    fq.addEventListener('focus', loadIndex);
    fq.addEventListener('input', function () {
      search.value = fq.value; var c = $('.cv-clear'); if (c) c.hidden = !fq.value;
      clearTimeout(ftmr); ftmr = setTimeout(function () { st.q = fq.value; render(); }, 90);
    });
    fq.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { fq.value = search.value = ''; st.q = ''; render(); }
      if (e.key === 'Enter') { e.preventDefault(); fq.blur(); var tb = $('.cv-tb'); tb && tb.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
    });
    search.addEventListener('input', function () { fq.value = search.value; });
    var clr2 = $('.cv-clear'); if (clr2) clr2.addEventListener('click', function () { fq.value = ''; });
    var above = false;
    function sync() {
      var on = above && !phone.matches;
      if (H.classList.contains('cv-fbar-on') === on) return;
      H.classList.toggle('cv-fbar-on', on);
      bar.inert = !on; bar.setAttribute('aria-hidden', on ? 'false' : 'true');
      if (!on && d.activeElement === fq) search.focus({ preventScroll: true });
    }
    // A jump (Back, a #link, a long fling) can carry the field from below the screen to above it without ever crossing
    // the viewport, so check its position once per frame while scrolling instead of waiting for an intersection change.
    var raf = 0;
    function check() { raf = 0; var was = above; above = search.getBoundingClientRect().bottom < 56; if (above !== was) fq.value = search.value; sync(); }
    window.addEventListener('scroll', function () { if (!raf) raf = requestAnimationFrame(check); }, { passive: true });
    window.addEventListener('resize', function () { if (!raf) raf = requestAnimationFrame(check); });
    check();
    if (phone.addEventListener) phone.addEventListener('change', sync);
  })();
})();
