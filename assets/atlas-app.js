/* Nephrology Visual Atlas: reading tools and the offline Atlas app (Dr. Rivero, Nov 29 2026).
   Source: assets/atlas-app.js (edit this). tools/atlas/build_atlas.py injects the per-plate data, writes the
   fingerprinted copy assets/atlas-app.<hash>.js and tags guides/nephrology-atlas.html with it.
   - Search covers the whole Atlas (every category) while you type; clearing it returns to the category you were in.
   - Each plate has its own address (#id): opening a plate updates the address bar, Back closes it, and a link to a
     plate in any category opens it.
   - Plate view: Share (the plate's own link) and Copy link; tap the picture for a full-screen viewer with pinch,
     wheel and double-tap zoom (the old double-click to a new tab is replaced; "Open original" stays in the viewer).
   - Under each plate: "In plain words" for patients and families, related guides (whose References sections are
     the sources for the topic), and the date the plate was added.
   - The Atlas app: a left drawer (plum "Imago" tab) to install it and save every plate for use without signal. */
(function () {
  'use strict';
  if (window.__rcmAtlas || typeof TABS === 'undefined') return;
  window.__rcmAtlas = true;
  var X = /*__ATLAS_DATA__*/ { plates: {}, dates: {} };
  var PLUM = '#3b1f4a';
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function unent(s) { var t = document.createElement('textarea'); t.innerHTML = s; return t.value; }
  var TAB_LABEL = { anatomy: 'Anatomy', physiology: 'Physiology', conditions: 'Pathology', body: 'Kidney & the Body',
    procedures: 'Interventions', embryology: 'Embryology', algorithms: 'Algorithms & Maps', landmarks: 'Landmark Trials',
    resuscitation: 'Resuscitation & Emergencies' };

  /* ── whole-Atlas search ───────────────────────────────────────────────── */
  var ALL = '__all', savedTab = null;
  TABS[ALL] = { sections: [] };
  Object.keys(TABS).forEach(function (k) {
    if (k === ALL) return;
    TABS[k].sections.forEach(function (s) {
      TABS[ALL].sections.push(Object.assign({}, s, { title: (TAB_LABEL[k] || k) + ' · ' + s.title }));
    });
  });
  var origRender = window.renderCards;
  var input = $('search-input');
  var n = 0; Object.keys(TABS).forEach(function (k) { if (k !== ALL) TABS[k].sections.forEach(function (s) { n += s.items.length; }); });
  if (input) input.setAttribute('placeholder', 'Search all ' + n + ' plates');
  window.renderCards = function () {
    var q = input ? input.value.trim() : '';
    if (q) {
      if (currentTab !== ALL) { savedTab = currentTab; currentTab = ALL; currentFilter = 'All'; }
    } else if (currentTab === ALL) {
      currentTab = savedTab || 'anatomy'; currentFilter = 'All';
      if (typeof buildFilters === 'function') buildFilters();
    }
    document.documentElement.classList.toggle('ax-searching', !!q);
    origRender();
    var lbl = $('count-lbl');
    if (q && lbl) lbl.textContent = lbl.textContent + ' in all categories';
  };

  /* ── plate addresses ──────────────────────────────────────────────────── */
  function cur() { return currentItems[detailIdx]; }
  function setHash(id, push) {
    var url = location.pathname + location.search + (id ? '#' + id : '');
    try { if (push) history.pushState({ atlas: id }, '', url); else history.replaceState({ atlas: id }, '', url); } catch (e) {}
  }
  var origOpen = window.openDetail, origClose = window.closeDetail, origNav = window.navDetail, origPop = window.populateDetail;
  var opening = false;
  window.openDetail = function (idx) {
    var wasOpen = $('detail-view').classList.contains('visible');
    origOpen(idx);
    var it = cur(); if (it && !opening) setHash(it.id, !wasOpen);
  };
  window.navDetail = function (dir) { origNav(dir); var it = cur(); if (it) setHash(it.id, false); };
  window.closeDetail = function () { origClose(); if (location.hash && !opening) setHash('', false); };
  function findTab(id) {
    var ks = Object.keys(TABS);
    for (var i = 0; i < ks.length; i++) {
      if (ks[i] === ALL || ks[i] === '__saved') continue;
      var secs = TABS[ks[i]].sections;
      for (var j = 0; j < secs.length; j++) for (var m = 0; m < secs[j].items.length; m++) if (secs[j].items[m].id === id) return ks[i];
    }
    return null;
  }
  function openId(id) {
    if (!id) return false;
    var k = findTab(id); if (!k) return false;
    opening = true;
    try { return openIn(k, id); } finally { opening = false; }
  }
  function openIn(k, id) {
    if (input && input.value) { input.value = ''; }
    if (currentTab !== k) {
      var btn = document.querySelector('.tab-btn[onclick*="\'' + k + '\'"]');
      if (btn && typeof switchTab === 'function') switchTab(k, btn); else { currentTab = k; renderCards(); }
    }
    var idx = currentItems.findIndex(function (it) { return it.id === id; });
    if (idx < 0) { currentFilter = 'All'; renderCards(); idx = currentItems.findIndex(function (it) { return it.id === id; }); }
    if (idx < 0) return false;
    window.openDetail(idx);
    return true;
  }
  window.addEventListener('popstate', function () {
    var id = (location.hash || '').slice(1);
    if (!id || id === 'atlas-app') { if ($('detail-view').classList.contains('visible')) { opening = true; window.closeDetail(); opening = false; } }
    else openId(id);
  });
  window.addEventListener('hashchange', function () { var id = (location.hash || '').slice(1); if (id && id !== 'atlas-app') openId(id); });
  var startId = (location.hash || '').slice(1);
  if (startId && startId !== 'atlas-app') openId(startId);

  /* ── plate extras: share, plain words, related guides, date ───────────── */
  var zone = $('detail-img-zone');
  if (zone) zone.setAttribute('title', 'Tap to view full screen and zoom');
  var bar = document.createElement('div'); bar.className = 'ax-actions';
  bar.innerHTML = '<button type="button" class="ax-btn" data-ax="zoom"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>Full screen</button>'
    + '<button type="button" class="ax-btn" data-ax="share"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>Share</button>'
    + '<button type="button" class="ax-btn" data-ax="copy"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.1 0l3-3a5 5 0 0 0-7.1-7.1l-1.2 1.2"/><path d="M14 11a5 5 0 0 0-7.1 0l-3 3a5 5 0 0 0 7.1 7.1l1.2-1.2"/></svg>Copy link</button>'
    + '<button type="button" class="ax-btn" data-ax="fav" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/></svg><span>Save</span></button>'
    + '<button type="button" class="ax-btn" data-ax="quiz"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M9.6 9.3a2.5 2.5 0 0 1 4.8.9c0 1.7-2.4 2.2-2.4 3.6M12 17h.01"/></svg>Test yourself</button>'
    + '<button type="button" class="ax-btn" data-ax="print"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9V3h12v6M6 18H4v-7h16v7h-2M7 14h10v7H7z"/></svg>Print</button>'
    + '<span class="ax-toast" aria-live="polite"></span>';
  var meta = document.querySelector('.detail-meta-row');
  if (meta) meta.parentNode.insertBefore(bar, meta);
  var extra = document.createElement('div'); extra.className = 'ax-extra';
  var tagsEl = $('detail-tags'); if (tagsEl) tagsEl.parentNode.insertBefore(extra, tagsEl.nextSibling);
  function plateUrl(it) { return 'https://renalcarematters.com/guides/nephrology-atlas-illustrations#' + it.id; }
  function toast(t) { var s = bar.querySelector('.ax-toast'); s.textContent = t; clearTimeout(toast.t); toast.t = setTimeout(function () { s.textContent = ''; }, 2400); }
  function copy(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return new Promise(function (ok, no) { var ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); ok(); } catch (e) { no(e); } ta.remove(); });
  }
  bar.addEventListener('click', function (e) {
    var b = e.target.closest('[data-ax]'); if (!b) return; var it = cur(); if (!it) return;
    var a = b.getAttribute('data-ax');
    if (a === 'zoom') return viewer();
    if (a === 'fav') return toggleFav(it);
    if (a === 'quiz') return quizPlate(it);
    if (a === 'print') return printPlate(it);
    if (a === 'share' && navigator.share) { navigator.share({ title: 'Plate ' + it.num + ': ' + it.title, url: plateUrl(it) }).catch(function () {}); return; }
    copy(plateUrl(it)).then(function () { toast('Link copied'); }, function () { toast(plateUrl(it)); });
  });
  function fmtMonth(d) { try { var p = d.split('-'); return new Date(+p[0], +p[1] - 1, 1).toLocaleDateString('en-US', { month: 'long', year: 'numeric' }); } catch (e) { return d; } }
  window.populateDetail = function () {
    origPop();
    var it = cur(); if (!it) return;
    var x = X.plates[it.id] || {}, h = '';
    if (x.plain) h += '<div class="ax-plain"><div class="ax-lab">In plain words</div><p>' + esc(x.plain) + '</p></div>';
    if ((x.rx && x.rx.length) || (x.px && x.px.length)) {
      var cs = function (arr, page, kind) {
        return (arr || []).map(function (c) {
          return '<a class="ax-case" href="' + page + '#' + esc(c[0]) + '"><img src="' + esc(c[2]) + '" alt="" loading="lazy" width="120" height="68" onerror="this.style.visibility=\'hidden\'"><span><em>' + kind + '</em>' + esc(c[1]) + '</span></a>';
        }).join('');
      };
      h += '<div class="ax-real"><div class="ax-lab">See it on real images</div><div class="ax-cases">'
        + cs(x.rx, 'nephrology-atlas-radiology.html', 'Radiology') + cs(x.px, 'nephrology-atlas-pathology.html', 'Biopsy') + '</div></div>';
    }
    if (x.guides && x.guides.length) {
      h += '<div class="ax-rel"><div class="ax-lab">Read more in the guides</div>' + x.guides.map(function (g) {
        var t = unent(g[1]).replace(/\s*[|·–-]\s*(Renal Care Matters|W\.? ?Rivero.*)$/i, '');
        return '<a class="ax-guide" href="' + esc(g[0]) + '.html">' + esc(t) + '<span aria-hidden="true">›</span></a>';
      }).join('') + (x.refs && x.refs.length ? '' : '<p class="ax-src">Sources: the References section of the linked guide' + (x.guides.length > 1 ? 's' : '') + '. Atlas standard: KDIGO 2024, Brenner &amp; Rector, Netter.</p>') + '</div>';
    }
    if (x.refs && x.refs.length) {
      /* trial citations come from our own build data (tools/atlas/atlas_trial_refs.json), APA 7 with <em> and DOI links */
      h += '<details class="ax-refs" open><summary class="ax-lab">Trial references (' + x.refs.length + ')</summary><ol>'
        + x.refs.map(function (r) { return '<li>' + r.replace(/<a /g, '<a target="_blank" rel="noopener" ') + '</li>'; }).join('') + '</ol></details>';
    }
    var d = X.dates[it.id]; if (d) h += '<p class="ax-date">Plate ' + esc(it.num) + ' · added to the Atlas ' + esc(fmtMonth(d)) + '</p>';
    extra.innerHTML = h;
    if (keyBtn) { favState(it); keyPrep(it); }
  };
  if ($('detail-view').classList.contains('visible')) window.populateDetail();

  /* ── full-screen viewer ───────────────────────────────────────────────── */
  // the page's own double-click / double-tap opened the raw file in a new tab; the viewer replaces it
  ['dblclick', 'touchend'].forEach(function (ev) {
    document.addEventListener(ev, function (e) { if (zone && zone.contains(e.target) && !e.target.closest('.ax-v')) e.stopPropagation(); }, true);
  });
  if (zone) zone.addEventListener('click', function () { viewer(); });
  var V = null;
  function viewer() {
    var it = cur(); if (!it) return;
    if (!V) {
      V = document.createElement('div'); V.className = 'ax-v'; V.setAttribute('role', 'dialog'); V.setAttribute('aria-modal', 'true');
      V.innerHTML = '<div class="ax-v-stage"><img class="ax-v-img" alt=""></div>'
        + '<div class="ax-v-top"><span class="ax-v-t"></span><a class="ax-v-orig" target="_blank" rel="noopener">Open original</a><button type="button" class="ax-v-x" aria-label="Close">&times;</button></div>'
        + '<div class="ax-v-hint">Pinch, scroll or double-tap to zoom · drag to move</div>';
      document.body.appendChild(V);
      var img = V.querySelector('.ax-v-img'), stage = V.querySelector('.ax-v-stage'), s = 1, tx = 0, ty = 0, pts = {}, start = null, lastTap = 0;
      function apply() { img.style.transform = 'translate(' + tx + 'px,' + ty + 'px) scale(' + s + ')'; }
      function zoomAt(ns, cx, cy) { ns = Math.max(1, Math.min(6, ns)); var r = stage.getBoundingClientRect(), ox = cx - r.left - r.width / 2, oy = cy - r.top - r.height / 2;
        tx = ox - (ox - tx) * ns / s; ty = oy - (oy - ty) * ns / s; s = ns; if (s === 1) { tx = 0; ty = 0; } apply(); }
      V.reset = function () { s = 1; tx = 0; ty = 0; apply(); };
      stage.addEventListener('wheel', function (e) { e.preventDefault(); zoomAt(s * (e.deltaY < 0 ? 1.15 : 1 / 1.15), e.clientX, e.clientY); }, { passive: false });
      stage.addEventListener('pointerdown', function (e) { stage.setPointerCapture(e.pointerId); pts[e.pointerId] = { x: e.clientX, y: e.clientY };
        var ids = Object.keys(pts); if (ids.length === 2) { var a = pts[ids[0]], b = pts[ids[1]]; start = { d: Math.hypot(a.x - b.x, a.y - b.y), s: s }; }
        var now = Date.now(); if (ids.length === 1 && now - lastTap < 300) { zoomAt(s > 1.05 ? 1 : 2.5, e.clientX, e.clientY); lastTap = 0; } else lastTap = now; });
      stage.addEventListener('pointermove', function (e) { if (!pts[e.pointerId]) return; var p = pts[e.pointerId], ids = Object.keys(pts);
        if (ids.length === 2 && start) { pts[e.pointerId] = { x: e.clientX, y: e.clientY }; var a = pts[ids[0]], b = pts[ids[1]]; zoomAt(start.s * Math.hypot(a.x - b.x, a.y - b.y) / start.d, (a.x + b.x) / 2, (a.y + b.y) / 2); }
        else if (s > 1) { tx += e.clientX - p.x; ty += e.clientY - p.y; pts[e.pointerId] = { x: e.clientX, y: e.clientY }; apply(); } });
      function up(e) { delete pts[e.pointerId]; if (Object.keys(pts).length < 2) start = null; }
      stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up);
      V.querySelector('.ax-v-x').addEventListener('click', closeV);
      stage.addEventListener('click', function (e) { if (e.target === stage && s === 1) closeV(); });
    }
    var src = ($('detail-source-webp') && $('detail-source-webp').srcset) || $('detail-img').src;
    var im = V.querySelector('.ax-v-img'); im.src = src; im.alt = it.alt || it.title; V.reset();
    V.querySelector('.ax-v-t').textContent = 'Plate ' + it.num + ' · ' + it.title;
    V.querySelector('.ax-v-orig').href = src;
    V.classList.add('ax-v-on'); document.documentElement.classList.add('ax-v-lock');
    V.querySelector('.ax-v-x').focus();
  }
  function closeV() { if (!V) return; V.classList.remove('ax-v-on'); document.documentElement.classList.remove('ax-v-lock'); if (zone) zone.focus && zone.focus(); }
  window.addEventListener('keydown', function (e) {
    if (!V || !V.classList.contains('ax-v-on')) return;
    if (e.key === 'Escape') { e.stopPropagation(); e.preventDefault(); closeV(); }
    else if (/^Arrow/.test(e.key)) e.stopPropagation();
  }, true);

  /* ── saved plates (this device only: localStorage rcm-atlas-fav) ───────── */
  var FAV = 'rcm-atlas-fav', SAV = '__saved', BYID = {};
  Object.keys(TABS).forEach(function (k) {
    if (k === ALL) return;
    TABS[k].sections.forEach(function (sec) { sec.items.forEach(function (it) { BYID[it.id] = it; it.__tab = k; }); });
  });
  function favs() { try { var a = JSON.parse(localStorage.getItem(FAV) || '[]'); return Array.isArray(a) ? a.filter(function (id) { return BYID[id]; }) : []; } catch (e) { return []; } }
  function setFavs(a) { try { localStorage.setItem(FAV, JSON.stringify(a)); } catch (e) {} }
  function isFav(id) { return favs().indexOf(id) >= 0; }
  TABS[SAV] = { sections: [] };
  function rebuildSaved() {
    var items = favs().map(function (id) { return BYID[id]; });
    TABS[SAV].sections = items.length ? [{ title: 'Saved plates', badge: items.length + ' saved', badgeClass: 'sb-teal', items: items }] : [];
  }
  var cats = document.querySelector('.atlas-sidebar-cats'), savBtn = null;
  if (cats) {
    savBtn = document.createElement('button'); savBtn.type = 'button'; savBtn.className = 'tab-btn ax-savtab'; savBtn.setAttribute('aria-selected', 'false');
    savBtn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/></svg>Saved plates<span class="tab-count" id="ax-savcount">0</span>';
    savBtn.addEventListener('click', function () { rebuildSaved(); switchTab(SAV, savBtn); });
    cats.appendChild(savBtn);
  }
  // Use the same thumbnail / title / summary rows as the other Atlas indexes.
  // Reuse the generated category tiles so counts, images and descriptions stay current.
  if (cats) cats.querySelectorAll('.tab-btn').forEach(function (btn) {
    var match = (btn.getAttribute('onclick') || '').match(/switchTab\('([^']+)'/);
    var tile = match && document.querySelector('.al-cat[data-tab="' + match[1] + '"]');
    var count = btn.querySelector('.tab-count'), icon = btn.querySelector('svg');
    var title = Array.from(btn.childNodes).filter(function (node) { return node.nodeType === 3; }).map(function (node) { return node.textContent; }).join('').trim();
    var copy = document.createElement('span'); copy.className = 'atlas-index-copy';
    var name = document.createElement('b'); name.textContent = title; copy.appendChild(name);
    var summary = document.createElement('small');
    summary.textContent = tile ? tile.querySelector('.al-cat-d').textContent : 'Your bookmarks on this device';
    copy.appendChild(summary);
    if (tile) {
      var thumb = tile.querySelector('img').cloneNode(); thumb.className = 'atlas-index-thumb';
      thumb.width = 52; thumb.height = 40; thumb.alt = ''; btn.appendChild(thumb);
      if (icon) icon.remove();
    } else if (icon) btn.appendChild(icon);
    Array.from(btn.childNodes).forEach(function (node) { if (node.nodeType === 3) node.remove(); });
    btn.appendChild(copy); if (count) btn.appendChild(count);
  });
  var clearSearch = document.querySelector('.atlas-search-clear');
  if (input && clearSearch) {
    function syncClear() { clearSearch.hidden = !input.value; }
    input.addEventListener('input', syncClear);
    var panelRender = window.renderCards;
    window.renderCards = function () { panelRender(); syncClear(); };
    clearSearch.addEventListener('click', function (e) { e.stopPropagation(); input.value = ''; renderCards(); input.focus(); });
    syncClear();
  }
  function favCount() { var c = $('ax-savcount'); if (c) c.textContent = favs().length; }
  favCount();
  function favState(it) {
    var b = bar.querySelector('[data-ax="fav"]'); if (!b || !it) return;
    var on = isFav(it.id); b.setAttribute('aria-pressed', on ? 'true' : 'false'); b.classList.toggle('ax-on', on);
    b.querySelector('span').textContent = on ? 'Saved' : 'Save';
  }
  function toggleFav(it) {
    var a = favs(), i = a.indexOf(it.id);
    if (i >= 0) a.splice(i, 1); else a.unshift(it.id);
    setFavs(a); favState(it); favCount(); toast(i >= 0 ? 'Removed from saved plates' : 'Saved on this device');
  }
  var r2 = window.renderCards;
  window.renderCards = function () {
    if (currentTab === SAV) rebuildSaved();
    r2();
    var box = $('cards-container'); if (!box) return;
    if (currentTab === SAV && !currentItems.length && !(input && input.value.trim())) {
      box.innerHTML = '<div class="empty-state ax-empty"><p><b>No saved plates yet.</b> Open any plate and tap <b>Save</b>; saved plates stay on this device and appear here.</p></div>';
    }
    var f = favs();
    box.querySelectorAll('[data-idx]').forEach(function (el) { var it = currentItems[+el.getAttribute('data-idx')]; if (it && f.indexOf(it.id) >= 0) el.classList.add('ax-is-fav'); });
  };
  var c2 = window.closeDetail;
  window.closeDetail = function () { c2(); if (currentTab === SAV) window.renderCards(); };
  if (location.hash === '#saved' && savBtn) savBtn.click();

  /* ── "Key to the figure": cover the key and test yourself ─────────────── */
  var keyHidden = false, keyBtn = document.createElement('button');
  keyBtn.type = 'button'; keyBtn.className = 'ax-keybtn'; keyBtn.hidden = true;
  var keyH = $('detail-key-h');
  if (keyH) keyH.parentNode.insertBefore(keyBtn, keyH.nextSibling);
  function keyLabel() { keyBtn.textContent = keyHidden ? 'Show the key' + (quizImg(cur()) ? ' and the labels' : '') : 'Hide the key' + (quizImg(cur()) ? ' and the labels' : '') + ' and test yourself'; keyBtn.setAttribute('aria-pressed', keyHidden ? 'true' : 'false'); }
  function splitKey(t) { var m = /^([0-9][0-9–\-, ]*)\s+(.*)$/.exec(t); return m ? [m[1].trim(), m[2]] : ['', t]; }
  function quizImg(it) { var x = it && X.plates[it.id]; return x && x.quiz; }
  function keyImage(it) {
    var q = quizImg(it), sw = $('detail-source-webp'), im = $('detail-img');
    if (!it || !sw || !im) return;
    var on = !!(q && keyHidden && it.key && it.key.length);
    var want = on ? q[0] : it.webp;
    if (sw.srcset !== want && sw.getAttribute('srcset') !== want) { sw.srcset = want; im.src = on ? q[1] : it.png; }
    im.alt = on ? 'Plate ' + it.num + ' with its labels removed: name each numbered marker' : (it.alt || it.title);
  }
  function keyPrep(it) {
    var ul = $('detail-steps'), has = !!(it && it.key && it.key.length);
    keyBtn.hidden = !has; keyImage(it); if (!ul) return;
    ul.classList.toggle('ax-hidekey', has && keyHidden);
    if (!has) return;
    keyLabel();
    ul.querySelectorAll('li').forEach(function (li, i) {
      var p = splitKey(it.key[i] || ''), num = li.querySelector('.step-num');
      li.innerHTML = ''; if (num) li.appendChild(num);
      li.insertAdjacentHTML('beforeend', (p[0] ? '<b class="ax-kn">' + esc(p[0]) + '</b> ' : '') + '<span class="ax-kt">' + esc(p[1]) + '</span>');
      li.tabIndex = 0;
    });
  }
  keyBtn.addEventListener('click', function () { keyHidden = !keyHidden; keyPrep(cur()); });
  var stepsUl = $('detail-steps');
  if (stepsUl) {
    stepsUl.addEventListener('click', function (e) { var li = e.target.closest('li'); if (li && stepsUl.classList.contains('ax-hidekey')) li.classList.toggle('ax-rev'); });
    stepsUl.addEventListener('keydown', function (e) { var li = e.target.closest('li'); if (li && (e.key === 'Enter' || e.key === ' ') && stepsUl.classList.contains('ax-hidekey')) { e.preventDefault(); li.classList.toggle('ax-rev'); } });
  }

  /* ── quizzes: questions are drawn only from the plates' own key and signed teaching points ── */
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function itemsOf(k) { var out = []; (TABS[k] ? TABS[k].sections : []).forEach(function (s) { out = out.concat(s.items); }); return out; }
  function allItems() { return Object.keys(BYID).map(function (id) { return BYID[id]; }); }
  function tp(it, k) { var f = (it.teach || []).filter(function (x) { return x.k === k; })[0]; return f ? f.t : ''; }
  var TPQ = { 'Big idea': 'the big idea', 'Pitfall': 'the pitfall', 'At the bedside': 'the bedside point' };
  function plateQuestions(it) {
    var qs = [];
    if (it.key && it.key.length >= 4) {
      var ks = it.key.map(splitKey).filter(function (p) { return p[0]; });
      shuffle(ks).slice(0, 4).forEach(function (p) {
        var d = shuffle(ks.filter(function (o) { return o !== p; })).slice(0, 3).map(function (o) { return o[1]; });
        if (d.length === 3) qs.push({ img: it, bare: true, prompt: 'On this plate, what does marker ' + p[0] + ' show?', options: shuffle([p[1]].concat(d)), answer: p[1] });
      });
    }
    var pool = itemsOf(it.__tab).filter(function (o) { return o !== it && o.teach && o.teach.length; });
    if (pool.length < 3) pool = allItems().filter(function (o) { return o !== it && o.teach && o.teach.length; });
    Object.keys(TPQ).forEach(function (k) {
      var mine = tp(it, k); if (!mine) return;
      var d = shuffle(pool).map(function (o) { return tp(o, k); }).filter(function (t) { return t && t !== mine; }).slice(0, 3);
      if (d.length === 3) qs.push({ prompt: 'Which statement is ' + TPQ[k] + ' on this plate?', sub: 'Plate ' + it.num + ' · ' + it.title, options: shuffle([mine].concat(d)), answer: mine, long: true });
    });
    return qs;
  }
  function scopeQuestions(k) {
    var items = itemsOf(k).filter(function (o) { return o.teach && o.teach.length; });
    if (items.length < 4) items = allItems().filter(function (o) { return o.teach && o.teach.length; });
    var qs = [];
    shuffle(items).slice(0, 10).forEach(function (it, i) {
      var others = items.filter(function (o) { return o !== it; });
      var near = others.filter(function (o) { return o.__tab === it.__tab; });
      var d = shuffle(near.length >= 3 ? near : others).slice(0, 3).map(function (o) { return o.title; });
      var opts = shuffle([it.title].concat(d));
      if (i % 2 === 0) qs.push({ img: it, cover: true, prompt: 'Which plate is this?', options: opts, answer: it.title, open: it });
      else {
        var k2 = shuffle(Object.keys(TPQ)).filter(function (kk) { return tp(it, kk); })[0];
        qs.push({ quote: tp(it, k2), prompt: 'Which plate teaches this?', options: opts, answer: it.title, open: it });
      }
    });
    return qs;
  }
  var QZ = null, qs = [], qi = 0, score = 0, qscope = '', qtitle = '';
  var BEST = 'rcm-atlas-quiz';
  function best(sc, v) { var b = {}; try { b = JSON.parse(localStorage.getItem(BEST) || '{}') || {}; } catch (e) {} if (v != null) { if (!(b[sc] >= v)) b[sc] = v; try { localStorage.setItem(BEST, JSON.stringify(b)); } catch (e) {} } return b[sc]; }
  function quizUI() {
    if (QZ) return QZ;
    QZ = document.createElement('div'); QZ.className = 'axq'; QZ.setAttribute('role', 'dialog'); QZ.setAttribute('aria-modal', 'true'); QZ.setAttribute('aria-labelledby', 'axq-t');
    QZ.innerHTML = '<div class="axq-box"><div class="axq-top"><div><div class="axq-k" id="axq-t"></div><div class="axq-p" aria-live="polite"></div></div><button type="button" class="axq-x" aria-label="Close">&times;</button></div><div class="axq-body"></div></div>';
    document.body.appendChild(QZ);
    QZ.querySelector('.axq-x').addEventListener('click', quizClose);
    QZ.addEventListener('click', function (e) {
      if (e.target === QZ) return quizClose();
      var f = e.target.closest('[data-f]'); if (f) return fcAct(f.getAttribute('data-f'), f);
      var o = e.target.closest('[data-o]'); if (o && !o.disabled) return answer(+o.getAttribute('data-o'));
      var a = e.target.closest('[data-q]'); if (!a) return;
      var w = a.getAttribute('data-q');
      if (w === 'next') { qi++; draw(); }
      else if (w === 'again') { qs = qscope === 'plate' ? shuffle(plateQuestions(cur())) : scopeQuestions(qscope); qi = 0; score = 0; draw(); }
      else if (w === 'close') quizClose();
      else if (w === 'open') { var id = a.getAttribute('data-id'); quizClose(); openId(id); }
    });
    window.addEventListener('keydown', function (e) { if (QZ.classList.contains('axq-on') && e.key === 'Escape') { e.stopPropagation(); e.preventDefault(); quizClose(); } }, true);
    window.addEventListener('keydown', function (e) {
      if (!QZ.classList.contains('axq-on') || !FC.on || e.target.closest('input,textarea,select')) return;
      if (e.key === ' ' || e.key === 'Enter') { if (!FC.flip && FC.i < FC.deck.length) { e.preventDefault(); fcAct('flip'); } }
      else if (e.key === 'ArrowRight' && FC.flip) { e.preventDefault(); fcAct('know'); }
      else if (e.key === 'ArrowLeft' && FC.flip) { e.preventDefault(); fcAct('again'); }
    });
    return QZ;
  }
  function quizOpen(title, sc, list) {
    if (!list.length) { toast('Not enough material for a quiz here yet'); return; }
    quizUI(); FC.on = false; QZ.classList.remove('axq-fc'); qtitle = title; qscope = sc; qs = list; qi = 0; score = 0;
    QZ.querySelector('.axq-k').textContent = title;
    QZ.classList.add('axq-on'); document.documentElement.classList.add('ax-v-lock'); draw();
  }
  function quizClose() { if (!QZ) return; QZ.classList.remove('axq-on'); document.documentElement.classList.remove('ax-v-lock'); }
  function pic(it, cover, bare) {
    var q = bare && quizImg(it), w = q ? q[0] : it.webp, p = q ? q[1] : it.png;
    return '<div class="axq-img' + (cover ? ' axq-cover' : '') + '"><picture><source srcset="' + esc(w) + '" type="image/webp"><img src="' + esc(p) + '" alt="' + (q ? 'Plate image with its labels removed' : 'Plate image for this question') + '"></picture>' + (cover ? '<span>Title hidden</span>' : '') + '</div>';
  }
  function draw() {
    var body = QZ.querySelector('.axq-body'), pr = QZ.querySelector('.axq-p');
    if (qi >= qs.length) {
      var b = best(qscope, score);
      pr.textContent = 'Finished';
      body.innerHTML = '<div class="axq-end"><div class="axq-score">' + score + '<small> of ' + qs.length + '</small></div><p>' + (score === qs.length ? 'Every answer right.' : score >= qs.length * 0.7 ? 'Good work.' : 'Review the plates and try another round.') + '</p>'
        + (b != null ? '<p class="axq-best">Your best on this quiz: ' + b + ' of ' + qs.length + ' (this device)</p>' : '')
        + '<div class="axq-acts"><button type="button" class="at-btn" data-q="again">New round</button><button type="button" class="at-btn at-ghost" data-q="close">Close</button></div></div>';
      body.querySelector('[data-q="again"]').focus(); return;
    }
    var q = qs[qi];
    pr.textContent = 'Question ' + (qi + 1) + ' of ' + qs.length + ' · ' + score + ' right';
    body.innerHTML = (q.img ? pic(q.img, q.cover, q.bare) : '') + (q.quote ? '<blockquote class="axq-quote">' + esc(q.quote) + '</blockquote>' : '')
      + '<h3 class="axq-q">' + esc(q.prompt) + '</h3>' + (q.sub ? '<p class="axq-sub">' + esc(q.sub) + '</p>' : '')
      + '<div class="axq-opts' + (q.long ? ' axq-long' : '') + '">' + q.options.map(function (o, i) { return '<button type="button" data-o="' + i + '">' + esc(o) + '</button>'; }).join('') + '</div>'
      + '<div class="axq-fb" aria-live="polite"></div>';
    var first = body.querySelector('[data-o]'); if (first) first.focus();
    body.scrollTop = 0;
  }
  function answer(i) {
    var q = qs[qi], body = QZ.querySelector('.axq-body'), ok = q.options[i] === q.answer;
    if (ok) score++;
    body.querySelectorAll('[data-o]').forEach(function (b, j) { b.disabled = true; if (q.options[j] === q.answer) b.classList.add('axq-right'); else if (j === i) b.classList.add('axq-wrong'); });
    var fb = body.querySelector('.axq-fb');
    fb.innerHTML = '<p class="' + (ok ? 'axq-okt' : 'axq-not') + '">' + (ok ? 'Correct.' : 'Not quite. The right answer is highlighted.') + '</p>'
      + (q.open ? '<button type="button" class="at-btn at-ghost" data-q="open" data-id="' + esc(q.open.id) + '">Open Plate ' + esc(q.open.num) + '</button>' : '')
      + '<button type="button" class="at-btn" data-q="next">' + (qi + 1 < qs.length ? 'Next question' : 'See my score') + '</button>';
    QZ.querySelector('.axq-p').textContent = 'Question ' + (qi + 1) + ' of ' + qs.length + ' · ' + score + ' right';
    fb.querySelector('[data-q="next"]').focus();
  }
  function quizPlate(it) { quizOpen('Test yourself · Plate ' + it.num, 'plate', shuffle(plateQuestions(it))); }
  function quizScope() {
    var k = currentTab, name = k === SAV ? 'Saved plates' : k === ALL ? 'All plates' : (TAB_LABEL[k] || k);
    quizOpen('Quiz · ' + name, k, scopeQuestions(k));
  }
  /* ── flashcards (Dr. Rivero, Nov 30 2026): the plate with its title band covered on the front; the back holds only the
        plate's own title, steps or key and signed teaching points, so nothing new is invented ─────────────────────── */
  var FC = { on: false, deck: [], i: 0, flip: false, known: 0, again: 0, scope: '' };
  function fcItems(k) {
    var items = (k === SAV ? favs().map(function (id) { return BYID[id]; }) : k === ALL ? allItems() : itemsOf(k)).filter(function (o) { return o && o.teach && o.teach.length; });
    return items;
  }
  function flashOpen() {
    var k = currentTab, items = fcItems(k);
    if (!items.length) { toast('No flashcards here yet'); return; }
    var name = k === SAV ? 'Saved plates' : k === ALL ? 'All plates' : (TAB_LABEL[k] || k);
    quizUI(); FC = { on: true, deck: shuffle(items), i: 0, flip: false, known: 0, again: 0, scope: k };
    QZ.classList.add('axq-fc'); QZ.querySelector('.axq-k').textContent = 'Flashcards · ' + name;
    QZ.classList.add('axq-on'); document.documentElement.classList.add('ax-v-lock'); fcDraw();
  }
  function fcBack(it) {
    var pts = ['Big idea', 'Mechanism', 'Structure', 'At the bedside', 'Pitfall'].map(function (k) { var t = tp(it, k); return t ? '<li><b>' + esc(k) + '.</b> ' + esc(t) + '</li>' : ''; }).join('');
    var steps = (it.key && it.key.length ? it.key : (it.steps || [])).slice(0, 6);
    return '<div class="axf-back"><div class="axf-num">Plate ' + esc(it.num) + '</div><h3 class="axf-title">' + esc(unent(it.title)) + '</h3>'
      + (steps.length ? '<div class="axf-h">' + (it.key && it.key.length ? 'Key to the figure' : 'Key steps') + '</div><ol class="axf-steps">' + steps.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ol>' : '')
      + (pts ? '<div class="axf-h">Teaching points</div><ul class="axf-pts">' + pts + '</ul>' : '') + '</div>';
  }
  function fcDraw() {
    var body = QZ.querySelector('.axq-body'), pr = QZ.querySelector('.axq-p'), left = FC.deck.length - FC.i;
    if (FC.i >= FC.deck.length) {
      pr.textContent = 'Deck finished';
      body.innerHTML = '<div class="axq-end"><div class="axq-score">' + FC.known + '<small> known</small></div><p>' + (FC.again ? FC.again + ' card' + (FC.again === 1 ? '' : 's') + ' came back for another look.' : 'Every card known on the first pass.') + '</p>'
        + '<div class="axq-acts"><button type="button" class="at-btn" data-f="restart">Shuffle and start again</button><button type="button" class="at-btn at-ghost" data-q="close">Close</button></div></div>';
      body.querySelector('[data-f="restart"]').focus(); return;
    }
    var it = FC.deck[FC.i];
    pr.textContent = 'Card ' + (FC.i + 1) + ' of ' + FC.deck.length + ' · ' + FC.known + ' known' + (left > 1 ? ' · ' + (left - 1) + ' to go' : '');
    body.innerHTML = pic(it, !FC.flip)
      + (FC.flip ? fcBack(it) + '<div class="axf-acts"><button type="button" class="at-btn at-ghost" data-f="again" title="Left arrow">Again later</button><button type="button" class="at-btn" data-f="know" title="Right arrow">I knew it</button><button type="button" class="axf-open" data-q="open" data-id="' + esc(it.id) + '">Open the plate</button></div>'
        : '<h3 class="axq-q">Name this plate, then say its big idea and one bedside point.</h3><p class="axq-sub">Answer out loud or in your head, then flip the card.</p><div class="axf-acts"><button type="button" class="at-btn" data-f="flip" title="Space">Flip the card</button></div>');
    var b = body.querySelector(FC.flip ? '[data-f="know"]' : '[data-f="flip"]'); if (b) b.focus();
    body.scrollTop = 0;
  }
  function fcAct(w) {
    if (w === 'flip') { FC.flip = true; }
    else if (w === 'know') { FC.known++; FC.i++; FC.flip = false; }
    else if (w === 'again') { FC.again++; var it = FC.deck[FC.i]; FC.deck.splice(FC.i, 1); var pos = Math.min(FC.deck.length, FC.i + 3 + Math.floor(Math.random() * 3)); FC.deck.splice(pos, 0, it); FC.flip = false; }
    else if (w === 'restart') { FC = { on: true, deck: shuffle(fcItems(FC.scope)), i: 0, flip: false, known: 0, again: 0, scope: FC.scope }; }
    fcDraw();
  }
  var tb = document.querySelector('.toolbar'), cl = $('count-lbl');
  if (tb && cl) {
    var qb = document.createElement('button'); qb.type = 'button'; qb.className = 'ax-btn ax-quizbtn';
    qb.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M9.6 9.3a2.5 2.5 0 0 1 4.8.9c0 1.7-2.4 2.2-2.4 3.6M12 17h.01"/></svg>Quiz me';
    qb.title = 'Ten questions from this category: name the plate, match the teaching point';
    qb.addEventListener('click', quizScope);
    tb.insertBefore(qb, cl);
    var fb = document.createElement('button'); fb.type = 'button'; fb.className = 'ax-btn ax-quizbtn';
    fb.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="14" height="12" rx="2"/><path d="M7 3h12a2 2 0 0 1 2 2v10"/></svg>Flashcards';
    fb.title = 'Flip through this category: the plate first, then its title, steps and teaching points';
    fb.addEventListener('click', flashOpen);
    tb.insertBefore(fb, qb);
  }

  /* ── one-page print of a single plate ─────────────────────────────────── */
  var PRINT = null;
  function printPlate(it) {
    var x = X.plates[it.id] || {};
    if (!PRINT) { PRINT = document.createElement('div'); PRINT.id = 'ax-print'; document.body.appendChild(PRINT); }
    var key = (it.key && it.key.length) ? '<h2>Key to the figure</h2><ul class="axp-key">' + it.key.map(function (k) { var p = splitKey(k); return '<li>' + (p[0] ? '<b>' + esc(p[0]) + '</b> ' : '') + esc(p[1]) + '</li>'; }).join('') + '</ul>' : '';
    var teach = (it.teach && it.teach.length) ? '<h2>Teaching points</h2><dl class="axp-teach">' + it.teach.map(function (t) { return '<dt>' + esc(t.k) + '</dt><dd>' + esc(t.t) + '</dd>'; }).join('') + '</dl>' : '';
    var refs = (x.refs && x.refs.length) ? '<div class="axp-refsec"><h2>Trial references</h2><ol class="axp-refs">' + x.refs.map(function (r) { return '<li>' + r.replace(/<a [^>]*>([^<]*)<\/a>/g, '$1') + '</li>'; }).join('') + '</ol></div>' : '';
    PRINT.innerHTML = '<div class="axp-top"><span>Nephrology Visual Atlas · ' + esc(TAB_LABEL[it.__tab] || '') + '</span><span>Plate ' + esc(it.num) + '</span></div>'
      + '<h1>' + esc(it.title) + '</h1>'
      + '<div class="axp-fig"><img src="' + esc(it.webp) + '" alt="' + esc(it.alt || it.title) + '"></div>'
      + (it.desc ? '<p class="axp-desc">' + esc(it.desc) + '</p>' : '') + key + teach
      + (x.plain ? '<p class="axp-plain"><b>In plain words.</b> ' + esc(x.plain) + '</p>' : '') + refs
      + '<div class="axp-foot"><span>renalcarematters.com/guides/nephrology-atlas-illustrations#' + esc(it.id) + '</span><span>© 2026 renalcarematters.com · For education; not a substitute for clinical judgment</span></div>';
    fitPrint();
    var img = PRINT.querySelector('img');
    var go = function () { fitPrint(); lightForPrint(true); document.documentElement.classList.add('ax-printing'); setTimeout(function () { window.print(); }, 60); };
    if (img.complete && img.naturalWidth) go(); else { img.onload = go; img.onerror = go; }
  }
  // fit on one page: measure at the printable width of A4 / Letter (about 186 mm x 250 mm). The plate, its text and
  // teaching points always share page 1 (text no smaller than 9 pt); trial references follow on page 2 only if they
  // would push the text below that.
  function fitPrint() {
    var steps = [[100, 10.5], [88, 10.5], [76, 10], [66, 10], [58, 9.5], [50, 9]], refs = PRINT.querySelector('.axp-refsec');
    PRINT.classList.add('axp-measure');
    if (refs) refs.classList.remove('axp-p2');
    var fit = function (withRefs) {
      if (refs) refs.style.display = withRefs ? '' : 'none';
      for (var i = 0; i < steps.length; i++) {
        PRINT.style.setProperty('--axp-img', steps[i][0] + 'mm'); PRINT.style.setProperty('--axp-fs', steps[i][1] + 'pt');
        if (PRINT.scrollHeight <= 940) return true;
      }
      return false;
    };
    if (refs && !fit(true)) { fit(false); refs.classList.add('axp-p2'); }
    if (refs) refs.style.display = '';
    if (!refs) fit(false);
    PRINT.classList.remove('axp-measure');
  }
  var themeSaved = null;
  function lightForPrint(on) {
    var d = document.documentElement;
    if (on) { themeSaved = [d.getAttribute('data-theme'), d.getAttribute('data-shade')]; d.removeAttribute('data-theme'); d.removeAttribute('data-shade'); }
    else if (themeSaved) { if (themeSaved[0]) d.setAttribute('data-theme', themeSaved[0]); if (themeSaved[1]) d.setAttribute('data-shade', themeSaved[1]); themeSaved = null; }
  }
  window.addEventListener('afterprint', function () { document.documentElement.classList.remove('ax-printing'); lightForPrint(false); });
  if ($('detail-view').classList.contains('visible')) window.populateDetail();

  /* ── styles ───────────────────────────────────────────────────────────── */
  var css = ''
    + 'html.ax-searching #filter-group{display:none}'
    // the footer sits on the page background (site-nav.js frame), so its text follows the theme (Dec 1 2026 audit)
    + '.atlas-footer,.atlas-footer .footer-name,.atlas-footer .footer-right,.atlas-footer .footer-right a,.atlas-footer>div:first-child{color:#4a5568!important}'
    + 'html[data-theme~="dark"] .atlas-footer,html[data-theme~="dark"] .atlas-footer .footer-name,html[data-theme~="dark"] .atlas-footer .footer-right,html[data-theme~="dark"] .atlas-footer .footer-right a,html[data-theme~="dark"] .atlas-footer>div:first-child{color:#c3c9d8!important}'
    + 'html[data-theme~="dark"] .atlas-sidebar .tab-btn.active .tab-count{color:#e6f6f7}'
    + 'html[data-theme~="dark"] .rb-2d{color:#9fe0e4}html[data-theme~="dark"] .rb-hybrid{color:#9be8b5}html[data-theme~="dark"] .rb-3d{color:#f5cf86}html[data-theme~="dark"] .rb-mech{color:#d7c6f7}'
    + '.ax-actions{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:12px 0 4px}'
    + '.ax-btn{display:inline-flex;align-items:center;gap:7px;min-height:36px;padding:0 14px;border:1px solid var(--border,#d8dee8);border-radius:999px;background:var(--surface,#fff);color:var(--navy,#1f3864);font:700 13px/1 Inter,system-ui,sans-serif;cursor:pointer}'
    + '.ax-btn:hover{border-color:' + PLUM + ';color:' + PLUM + '}.ax-btn svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}'
    + '.ax-btn:focus-visible{outline:3px solid #b8860b;outline-offset:2px}'
    + '.ax-toast{font:600 13px Inter,system-ui,sans-serif;color:#2e6b3e}'
    + '.detail-img-zone{cursor:zoom-in}'
    + '.ax-extra{margin-top:18px}'
    + '.ax-lab{font:800 11px/1 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#2e6b3e;margin:0 0 8px}'
    + '.ax-plain{background:#eef7f1;border:1px solid #cfe5d7;border-left:4px solid #2e6b3e;border-radius:10px;padding:12px 14px;margin:0 0 14px}'
    + '.ax-plain p{margin:0;font:500 15.5px/1.6 Manrope,system-ui,sans-serif;color:#1e2a38}'
    + '.ax-rel .ax-lab{color:#1a6b72}'
    + '.ax-guide{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:10px 12px;margin:0 0 8px;border:1px solid var(--border,#d8dee8);border-radius:10px;background:var(--surface,#fff);color:var(--navy,#1f3864)!important;text-decoration:none!important;font:700 14px/1.35 Inter,system-ui,sans-serif}'
    + '.ax-guide:hover{border-color:#1a6b72}.ax-guide span{font-size:20px;color:#1a6b72}'
    + '.ax-refs{margin:14px 0 0}.ax-refs summary{cursor:pointer;list-style:revert}.ax-refs ol{margin:8px 0 0;padding-left:22px}'
    + '.ax-refs li{font:400 13px/1.55 Manrope,system-ui,sans-serif;color:#3b4658;margin:0 0 7px;overflow-wrap:anywhere}'
    + '.ax-refs a{color:#0f6f77}'
    + 'html[data-theme~="dark"] .ax-refs li{color:#c9d2df}html[data-theme~="dark"] .ax-refs a{color:#6fd0d6}'
    + '.ax-src,.ax-date{font:500 12.5px/1.5 Manrope,system-ui,sans-serif;color:#5b6678;margin:6px 0 0}'
    + 'html[data-theme="dark"] .ax-plain{background:#132a1f;border-color:#2f5b43;border-left-color:#5fbf86}html[data-theme="dark"] .ax-plain p{color:#e6edf6}'
    + 'html[data-theme="dark"] .ax-lab{color:#7fd3a0}html[data-theme="dark"] .ax-rel .ax-lab{color:#7fd1d6}'
    + 'html[data-theme="dark"] .ax-guide{background:#1a2535;border-color:#334155;color:#e6edf6!important}html[data-theme="dark"] .ax-guide span{color:#7fd1d6}'
    + 'html[data-theme="dark"] .ax-src,html[data-theme="dark"] .ax-date{color:#9ba6b8}'
    + 'html[data-theme="dark"] .ax-btn{background:#1a2535;border-color:#334155;color:#e6edf6}html[data-theme="dark"] .ax-toast{color:#7fd3a0}'
    + '.ax-v{position:fixed;inset:0;z-index:100005;background:rgba(0,0,0,.94);display:none;touch-action:none}.ax-v.ax-v-on{display:block}'
    + 'html.ax-v-lock,html.ax-v-lock body{overflow:hidden}'
    + '.ax-v-stage{position:absolute;inset:56px 0 40px;display:flex;align-items:center;justify-content:center;overflow:hidden;touch-action:none;cursor:grab}'
    + '.ax-v-img{max-width:100%;max-height:100%;object-fit:contain;transform-origin:center center;user-select:none;-webkit-user-drag:none;transition:transform .05s linear}'
    + '.ax-v-top{position:absolute;left:0;right:0;top:0;height:56px;display:flex;align-items:center;gap:12px;padding:0 14px;color:#fff;font:600 14px/1.3 Inter,system-ui,sans-serif}'
    + '.ax-v-t{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
    + '.ax-v-orig{color:#fde68a!important;font-weight:700;white-space:nowrap}'
    + '.ax-v-x{width:44px;height:44px;border-radius:50%;border:0;background:rgba(255,255,255,.14);color:#fff;font-size:28px;line-height:1;cursor:pointer}'
    + '.ax-v-hint{position:absolute;left:0;right:0;bottom:10px;text-align:center;color:rgba(255,255,255,.7);font:500 12.5px Inter,system-ui,sans-serif;pointer-events:none}'
    + '.ax-btn.ax-on{background:#fff7e0;border-color:#b8860b;color:#7a5a00}.ax-btn.ax-on svg{fill:#e0a800;stroke:#b8860b}'
    + 'html[data-theme~="dark"] .ax-btn.ax-on{background:#3a2f12;border-color:#d4a72c;color:#ffe08a}'
    + '.ax-quizbtn{margin-left:auto;min-height:34px}'
    + '.ax-is-fav .thumb-img-wrap::after,.ax-is-fav .list-thumb::after{content:"\\2605";position:absolute;top:6px;right:6px;width:24px;height:24px;border-radius:50%;background:#fff7e0;color:#b8860b;font:700 14px/24px Inter,system-ui,sans-serif;text-align:center;box-shadow:0 1px 4px rgba(0,0,0,.25)}'
    + '.ax-is-fav .thumb-img-wrap,.ax-is-fav .list-thumb{position:relative}'
    + '.ax-empty p{max-width:460px;margin:0 auto;line-height:1.6}'
    + '.ax-keybtn{display:inline-flex;margin:0 0 10px;min-height:34px;padding:0 14px;border:1px dashed #1a6b72;border-radius:999px;background:transparent;color:#1a6b72;font:700 13px Inter,system-ui,sans-serif;cursor:pointer}.ax-keybtn[hidden]{display:none}'
    + 'html[data-theme~="dark"] .ax-keybtn{color:#7fd1d6;border-color:#7fd1d6}'
    + '.ax-kn{font-family:Inter,system-ui,sans-serif;margin-right:4px}'
    + '#detail-steps.ax-hidekey li{cursor:pointer}#detail-steps.ax-hidekey .ax-kt{filter:blur(6px);user-select:none;transition:filter .15s}#detail-steps.ax-hidekey li.ax-rev .ax-kt{filter:none}'
    + '.ax-real{margin:0 0 14px}.ax-real .ax-lab{color:#3b1f4a}.ax-cases{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px}'
    + '.ax-case{display:flex;align-items:center;gap:10px;padding:6px;border:1px solid var(--border,#d8dee8);border-radius:10px;background:var(--surface,#fff);text-decoration:none!important;color:var(--navy,#1f3864)!important;font:700 13px/1.3 Inter,system-ui,sans-serif}'
    + '.ax-case:hover{border-color:#3b1f4a}.ax-case img{width:84px;height:48px;object-fit:cover;border-radius:6px;background:#111;flex:0 0 auto}.ax-case em{display:block;font:800 10px/1.2 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;font-style:normal;color:#7a4b93;margin-bottom:2px}'
    + 'html[data-theme~="dark"] .ax-real .ax-lab{color:#d9b8ec}html[data-theme~="dark"] .ax-case{background:#1a2535;border-color:#334155;color:#e6edf6!important}html[data-theme~="dark"] .ax-case em{color:#d9b8ec}'
    + '.axq{position:fixed;inset:0;z-index:100006;background:rgba(10,18,32,.62);display:none;align-items:center;justify-content:center;padding:16px}.axq.axq-on{display:flex}'
    + '.axq-box{width:min(760px,100%);max-height:calc(100vh - 32px);display:flex;flex-direction:column;background:var(--surface,#fff);color:var(--text,#1e2a38);border-radius:16px;box-shadow:0 20px 60px rgba(0,0,0,.35);overflow:hidden}'
    + '.axq-top{display:flex;align-items:flex-start;gap:12px;padding:14px 18px;border-bottom:1px solid var(--border,#d8dee8);background:linear-gradient(180deg,#f8f3fb,#fff)}.axq-top>div{flex:1}'
    + '.axq-k{font:800 15px/1.3 Inter,system-ui,sans-serif;color:#3b1f4a}.axq-p{font:600 12.5px Manrope,system-ui,sans-serif;color:#5b6678;margin-top:3px}'
    + '.axq-x{width:40px;height:40px;border-radius:50%;border:0;background:rgba(59,31,74,.08);color:#3b1f4a;font-size:26px;line-height:1;cursor:pointer}'
    + '.axq-body{padding:16px 18px 20px;overflow-y:auto}'
    + '.axq-img{position:relative;margin:0 0 12px;background:#fff;border:1px solid var(--border,#d8dee8);border-radius:10px;overflow:hidden}.axq-img img{display:block;width:100%;max-height:42vh;object-fit:contain}'
    + '.axq-cover::before{content:"";position:absolute;left:0;right:0;top:0;height:15%;background:#3b1f4a;z-index:1}.axq-cover span{position:absolute;z-index:2;left:0;right:0;top:0;height:15%;display:flex;align-items:center;justify-content:center;color:#f1c780;font:700 12px Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase}'
    + '.axq-quote{margin:0 0 12px;padding:12px 14px;border-left:4px solid #3b1f4a;background:#f8f3fb;border-radius:8px;font:500 15px/1.6 Manrope,system-ui,sans-serif;color:#1e2a38}'
    + '.axq-q{font:800 17px/1.35 Inter,system-ui,sans-serif;margin:0 0 4px}.axq-sub{font:500 13px Manrope,system-ui,sans-serif;color:#5b6678;margin:0 0 10px}'
    + '.axq-opts{display:grid;gap:8px;margin:10px 0 0}.axq-opts button{text-align:left;min-height:44px;padding:10px 14px;border:1px solid var(--border,#d8dee8);border-radius:10px;background:var(--surface,#fff);color:var(--text,#1e2a38);font:600 14.5px/1.4 Manrope,system-ui,sans-serif;cursor:pointer}'
    + '.axq-long button{font-weight:500;font-size:14px;line-height:1.5}.axq-opts button:hover:not(:disabled){border-color:#3b1f4a}.axq-opts button:focus-visible{outline:3px solid #b8860b;outline-offset:2px}'
    + '.axq-opts .axq-right{border-color:#2e6b3e;background:#e8f5ec;box-shadow:inset 4px 0 0 #2e6b3e}.axq-opts .axq-wrong{border-color:#b91c1c;background:#fdecec;box-shadow:inset 4px 0 0 #b91c1c}'
    + '.axq-fb{margin-top:12px}.axq-fb p{font:700 14px Inter,system-ui,sans-serif;margin:0 0 10px}.axq-okt{color:#2e6b3e}.axq-not{color:#b91c1c}'
    + '.axf-back{margin-top:4px}.axf-num{font:700 11px Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#7b5a91}.axf-title{font:800 19px/1.3 Inter,system-ui,sans-serif;margin:2px 0 8px;color:inherit}'
    + '.axf-h{font:700 11px Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#5b6678;margin:12px 0 4px}.axf-steps,.axf-pts{margin:0;padding-left:20px;font:500 14.5px/1.55 Manrope,system-ui,sans-serif}.axf-steps li,.axf-pts li{margin:3px 0}'
    + '.axf-acts{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:14px}.axf-open{border:0;background:none;color:#5b3a70;font:700 13.5px Inter,system-ui,sans-serif;text-decoration:underline;cursor:pointer;padding:8px 4px}'
    + 'html[data-theme~="dark"] .axf-num{color:#d8b4f0}html[data-theme~="dark"] .axf-h{color:#a9b4c6}html[data-theme~="dark"] .axf-open{color:#e2c6f3}'
    + '.axq-end{text-align:center;padding:8px 0}.axq-score{font:800 52px/1 Inter,system-ui,sans-serif;color:#3b1f4a}.axq-score small{font-size:20px;color:#5b6678}.axq-end p{font:500 15px Manrope,system-ui,sans-serif;margin:10px 0}.axq-best{color:#5b6678;font-size:13px!important}.axq-acts{margin-top:12px}'
    + 'html[data-theme~="dark"] .axq-box{background:#141c2a;color:#e6edf6}html[data-theme~="dark"] .axq-top{background:#1d1630;border-color:#334155}html[data-theme~="dark"] .axq-k,html[data-theme~="dark"] .axq-score{color:#e2c6f3}'
    + 'html[data-theme~="dark"] .axq-p,html[data-theme~="dark"] .axq-sub,html[data-theme~="dark"] .axq-best,html[data-theme~="dark"] .axq-score small{color:#a9b4c6}html[data-theme~="dark"] .axq-x{background:rgba(255,255,255,.1);color:#fff}'
    + 'html[data-theme~="dark"] .axq-opts button{background:#1a2535;border-color:#334155;color:#e6edf6}html[data-theme~="dark"] .axq-quote{background:#1d1630;color:#e6edf6}'
    + 'html[data-theme~="dark"] .axq-opts .axq-right{background:#163322;border-color:#5fbf86}html[data-theme~="dark"] .axq-opts .axq-wrong{background:#3a1616;border-color:#f87171}html[data-theme~="dark"] .axq-okt{color:#7fd3a0}html[data-theme~="dark"] .axq-not{color:#fca5a5}'
    + '@media (max-width:640px){.axq{padding:0;align-items:stretch}.axq-box{max-height:none;height:100%;border-radius:0}.ax-quizbtn{margin-left:0}}'
    + '#ax-print{display:none}'
    + '#ax-print.axp-measure{display:block;position:absolute;left:-10000px;top:0;width:703px;visibility:hidden}'
    + '#ax-print{--axp-img:100mm;--axp-fs:10.5pt;font:400 var(--axp-fs)/1.42 Manrope,Arial,sans-serif;color:#111}'
    + '#ax-print .axp-top{display:flex;justify-content:space-between;font:700 8.5pt Inter,Arial,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#3b1f4a;border-bottom:1.5pt solid #3b1f4a;padding-bottom:3pt;margin-bottom:6pt}'
    + '#ax-print h1{font:800 calc(var(--axp-fs) * 1.55)/1.2 Inter,Arial,sans-serif;margin:0 0 6pt;color:#111}'
    + '#ax-print h2{font:800 calc(var(--axp-fs) * .95)/1.2 Inter,Arial,sans-serif;text-transform:uppercase;letter-spacing:.05em;color:#3b1f4a;margin:7pt 0 3pt}'
    + '#ax-print .axp-fig{text-align:center;margin:0 0 6pt}#ax-print .axp-fig img{max-width:100%;max-height:var(--axp-img);object-fit:contain}'
    + '#ax-print p{margin:0 0 4pt}#ax-print .axp-key{margin:0;padding-left:0;list-style:none;columns:2;column-gap:14pt}#ax-print .axp-key li{break-inside:avoid;margin:0 0 2pt}'
    + '#ax-print .axp-teach{display:grid;grid-template-columns:auto 1fr;gap:2pt 8pt;margin:0}#ax-print .axp-teach dt{font-weight:800;font-family:Inter,Arial,sans-serif;color:#3b1f4a}#ax-print .axp-teach dd{margin:0}'
    + '#ax-print .axp-plain{margin-top:5pt;padding:4pt 6pt;border-left:2.5pt solid #2e6b3e;background:#f2f8f4}'
    + '#ax-print .axp-refsec.axp-p2{break-before:page}#ax-print .axp-p2 .axp-refs{font-size:9pt}'
    + '#ax-print .axp-refs{margin:0;padding-left:14pt;font-size:calc(var(--axp-fs) * .82);line-height:1.3}#ax-print .axp-refs li{margin:0 0 1.5pt}'
    + '#ax-print .axp-foot{display:flex;justify-content:space-between;gap:10pt;margin-top:7pt;padding-top:3pt;border-top:.75pt solid #999;font:500 7.5pt Inter,Arial,sans-serif;color:#444}'
    + '@media print{html.ax-printing body>*:not(#ax-print){display:none!important}html.ax-printing #ax-print{display:block!important}html.ax-printing,html.ax-printing body{background:#fff!important;filter:none!important}@page{margin:12mm}}'
    + '@media print{.ax-actions,.ax-v,.axq,.ax-keybtn,.ax-quizbtn{display:none!important}}';
  var st = document.createElement('style'); st.id = 'atlas-app-css'; st.textContent = css; document.head.appendChild(st);

  /* ── the Atlas app: install + one complete offline download ───────────── */
  var SAVED = 'atlas-saved', KEY = 'rcm-atlas-offline', OPT3D = 'rcm-atlas-3d', OPTRX = 'rcm-atlas-rx', MAN = '/guides/atlas-offline.json', SCOPE = '/guides/nephrology-atlas';
  if ('serviceWorker' in navigator) window.addEventListener('load', function () { navigator.serviceWorker.register('/guides/atlas-sw.js', { scope: SCOPE }).catch(function () {}); });
  function standalone() { return (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true; }
  function ios() { return /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1); }
  function rec() { try { var r = JSON.parse(localStorage.getItem(KEY) || 'null'); return r && r.v === 1 ? r : null; } catch (e) { return null; } }
  function setRec(r) { try { localStorage.setItem(KEY, JSON.stringify(r)); } catch (e) {} }
  function num(n) { return Number(n).toLocaleString('en-US'); }
  function fmtDate(ms) { try { return new Date(ms).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }); } catch (e) { return ''; } }
  var acss = ''
    + '.at-panel{position:fixed;z-index:100001;top:0;left:0;bottom:0;margin:0;width:min(440px,94vw);box-sizing:border-box;overflow-y:auto;overscroll-behavior:contain;padding:20px 22px calc(24px + env(safe-area-inset-bottom,0px));border-right:1px solid #dccbe6;border-radius:0 16px 16px 0;background:linear-gradient(180deg,#f8f3fb,#fff);color:#1e2a38;box-shadow:6px 0 28px rgba(15,30,46,.18);transform:translateX(-105%);visibility:hidden;transition:transform .22s ease,visibility 0s linear .22s}'
    + '.at-panel.at-open{transform:none;visibility:visible;transition:transform .22s ease}'
    + '.at-scrim{position:fixed;inset:0;z-index:100000;background:rgba(10,18,32,.45);opacity:0;pointer-events:none;transition:opacity .2s}.at-scrim.at-open{opacity:1;pointer-events:auto}'
    + '.at-tab{position:fixed;z-index:9996;left:0;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;align-items:center;gap:8px;padding:12px 7px;border:0;border-radius:0 12px 12px 0;background:' + PLUM + ';color:#fff;cursor:pointer;box-shadow:4px 6px 20px rgba(15,30,46,.25)}'
    + '.at-tab img{border-radius:6px}.at-tab span{writing-mode:vertical-rl;transform:rotate(180deg);font:700 13px Inter,system-ui,sans-serif;letter-spacing:.04em}.at-tab:hover{background:#52306a}'
    + '@media (max-width:640px){.at-tab{top:auto;left:24px;bottom:calc(24px + env(safe-area-inset-bottom,0px));transform:none;width:44px;height:44px;padding:0;border-radius:50%;justify-content:center}.at-tab span{display:none}.at-tab img{width:30px;height:30px;border-radius:8px}}'
    + '.at-panel h2{display:flex;align-items:center;gap:10px;font:800 21px/1.25 Inter,system-ui,sans-serif;margin:0 0 6px;color:' + PLUM + '}.at-panel h2 img{width:34px;height:34px;border-radius:9px}'
    + '.at-x{margin-left:auto;align-self:flex-start;border:0;background:none;font-size:28px;line-height:1;color:' + PLUM + ';cursor:pointer;padding:0 4px}'
    + '.at-lead{font-size:15px;line-height:1.6;margin:0 0 14px;color:#34455f}'
    + '.at-card{border:1px solid #e2d6ea;border-radius:12px;padding:14px 16px;background:#fff;margin:0 0 14px}.at-card h3{font:700 15.5px/1.3 Inter,system-ui,sans-serif;margin:0 0 8px;color:#1e2a38}'
    + '.at-card p,.at-card li{font-size:14px;line-height:1.6;color:#34455f;margin:0 0 8px}.at-card ol{margin:4px 0 6px 20px;padding:0}'
    + '.at-btn{display:inline-flex;align-items:center;font:700 14px/1 Inter,system-ui,sans-serif;color:#fff;background:' + PLUM + ';border:1px solid ' + PLUM + ';border-radius:9px;padding:11px 15px;margin:2px 8px 8px 0;cursor:pointer}'
    + '.at-btn:hover{background:#52306a}.at-btn[disabled]{opacity:.6;cursor:progress}.at-btn.at-ghost{color:' + PLUM + ';background:transparent;border-color:rgba(59,31,74,.45)}'
    + '.at-card progress{width:100%;height:8px;margin:2px 0 10px;accent-color:' + PLUM + '}.at-note{font-size:13px!important;color:#5b6b82!important}.at-wifi{font-size:13.5px!important;margin:4px 0 10px!important;padding:8px 10px;border-radius:9px;background:#fff6dd;border:1px solid #ecd38c;color:#4a3a08!important}.at-wifi b{color:#4a3a08}.at-wifi.at-cell{background:#fde8e8;border-color:#e8a3a3;color:#6b1414!important}.at-wifi.at-cell b{color:#6b1414}'
    + '[hidden].at-h,.at-h[hidden]{display:none!important}'
    + '.at-opt{display:flex;gap:10px;align-items:flex-start;margin:2px 0 12px;padding:10px 12px;border:1px solid #e2d6ea;border-radius:10px;background:#faf6fc;cursor:pointer}'
    + '.at-opt input{width:18px;height:18px;margin:2px 0 0;accent-color:' + PLUM + ';flex:none}.at-opt span{font-size:14px;line-height:1.45;color:#1e2a38}'
    + '.at-opt small{display:block;font-size:12.5px;color:#5b6b82;margin-top:2px}'
    + 'html[data-theme="dark"] .at-opt{background:#221a2a;border-color:#3d2e48}html[data-theme="dark"] .at-opt span{color:#eef2fb}html[data-theme="dark"] .at-opt small{color:#b4bfcf}'
    + 'html[data-theme="dark"] .at-panel{background:#1c1622;border-color:#3d2e48;color:#eef2fb}html[data-theme="dark"] .at-panel h2,html[data-theme="dark"] .at-x{color:#d9c2e8}'
    + 'html[data-theme="dark"] .at-lead{color:#c9d2e0}html[data-theme="dark"] .at-card{background:#1a2535;border-color:#3a2d46}html[data-theme="dark"] .at-card h3{color:#eef2fb}'
    + 'html[data-theme="dark"] .at-card p,html[data-theme="dark"] .at-card li{color:#c9d2e0}html[data-theme="dark"] .at-note{color:#b4bfcf!important}html[data-theme="dark"] .at-wifi{background:#3a3014;border-color:#7a6524;color:#f3e3b0!important}html[data-theme="dark"] .at-wifi b{color:#ffd780}html[data-theme="dark"] .at-wifi.at-cell{background:#3d1a1a;border-color:#8a3a3a;color:#f5c9c9!important}html[data-theme="dark"] .at-wifi.at-cell b{color:#ffb4b4}html[data-theme="dark"] .at-btn.at-ghost{color:#d9c2e8;border-color:#8a6aa0}'
    + 'html.at-offline body::after{content:"Offline · Imago is showing saved plates";position:fixed;left:50%;top:10px;transform:translateX(-50%);z-index:9999;font:600 12.5px/1 Inter,system-ui,sans-serif;color:#fff;background:#7a4b00;padding:8px 14px;border-radius:20px;pointer-events:none}'
    + '@media print{.at-tab,.at-scrim,.at-panel{display:none!important}html.at-offline body::after{display:none}}';
  var ast = document.createElement('style'); ast.id = 'atlas-app-drawer-css'; ast.textContent = acss; document.head.appendChild(ast);
  function net() { document.documentElement.classList.toggle('at-offline', navigator.onLine === false); }
  window.addEventListener('online', net); window.addEventListener('offline', net); net();
  var box = document.createElement('aside'); box.className = 'at-panel no-print'; box.id = 'atlas-app'; box.setAttribute('aria-label', 'Imago, the Atlas app: install and download'); box.setAttribute('aria-hidden', 'true');
  box.innerHTML = '<h2><img src="/images/app/atlas-192.png" alt="">Imago: every plate, with no signal<button type="button" class="at-x" aria-label="Close">&times;</button></h2>'
    + '<p class="at-lead">Imago (Latin for &ldquo;image&rdquo;) is the Nephrology Visual Atlas as an app. Install it and save every plate on this device, for the ward, the clinic or the dialysis unit when there is no signal.</p>'
    + '<div class="at-card"><h3>1. Install</h3><p data-at="hint"></p><button type="button" class="at-btn at-h" data-at="install" hidden>Install Imago</button>'
    + '<ol class="at-h" data-at="ios" hidden><li>Tap the <b>Share</b> button in Safari.</li><li>Choose <b>Add to Home Screen</b>, then <b>Add</b>.</li><li>Open Imago from the Home Screen and download it there (the Home Screen app and Safari keep separate storage).</li></ol></div>'
    + '<div class="at-card" data-at="off"><h3>2. Download for use without signal</h3><p>Every plate in one download, so nothing is missing when you need it.</p>'
    + '<label class="at-opt at-h" data-at="opt3" hidden><input type="checkbox" data-at="cb3"><span><b>Include the 3D models</b><small data-at="sz3">Turnable kidney, nephron, glomerulus and dialysis models, for use offline too.</small></span></label>'
    + '<label class="at-opt at-h" data-at="optr" hidden><input type="checkbox" data-at="cbr"><span><b>Include the radiology and biopsy cases</b><small data-at="szr">Real ultrasound, CT, X-ray and kidney biopsy cases with markers and the quiz, for use offline too.</small></span></label>'
    + '<p class="at-note">Video lessons stream from Wikimedia Commons and are not saved offline.</p>'
    + '<p class="at-wifi" data-at="wifi"><b>Download on Wi-Fi.</b> It is a large download, and the 3D models add more. Wi-Fi is faster and does not use up your mobile data.</p>'
    + '<button type="button" class="at-btn" data-at="dl">Download Imago</button><button type="button" class="at-btn at-ghost at-h" data-at="rm" hidden>Remove download</button>'
    + '<progress class="at-h" data-at="bar" hidden></progress><p class="at-note" data-at="status" aria-live="polite"></p></div>';
  var scrim = document.createElement('div'); scrim.className = 'at-scrim no-print';
  var tab = document.createElement('button'); tab.type = 'button'; tab.className = 'at-tab no-print';
  tab.setAttribute('aria-label', 'Open Imago, the Atlas app: install it and save every plate for use without signal'); tab.setAttribute('aria-controls', 'atlas-app'); tab.setAttribute('aria-expanded', 'false');
  tab.innerHTML = '<img src="/images/app/atlas-192.png" alt="" width="26" height="26"><span>Imago</span>';
  document.body.appendChild(scrim); document.body.appendChild(box); document.body.appendChild(tab);
  function openP() { box.classList.add('at-open'); scrim.classList.add('at-open'); box.setAttribute('aria-hidden', 'false'); tab.setAttribute('aria-expanded', 'true'); box.querySelector('.at-x').focus(); }
  function closeP() { box.classList.remove('at-open'); scrim.classList.remove('at-open'); box.setAttribute('aria-hidden', 'true'); tab.setAttribute('aria-expanded', 'false');
    if (location.hash === '#atlas-app') try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {} }
  tab.addEventListener('click', function () { box.classList.contains('at-open') ? closeP() : openP(); });
  box.querySelector('.at-x').addEventListener('click', function () { closeP(); tab.focus(); });
  scrim.addEventListener('click', closeP);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && box.classList.contains('at-open')) { closeP(); tab.focus(); } });
  if (location.hash === '#atlas-app') setTimeout(openP, 300);
  function q(n) { return box.querySelector('[data-at="' + n + '"]'); }
  var deferred = null;
  function showInstall() {
    var hint = q('hint'), btn = q('install'), steps = q('ios');
    if (standalone()) { btn.hidden = true; steps.hidden = true; hint.textContent = 'You are using the installed Imago app.'; return; }
    if (ios()) { btn.hidden = true; steps.hidden = false; hint.textContent = 'On iPhone or iPad, add Imago to your Home Screen:'; return; }
    if (deferred) { btn.hidden = false; hint.textContent = 'Adds an Imago icon to your home screen or desktop. It opens full screen and works offline.'; }
    else hint.textContent = 'Use your browser menu: Install app, or Add to Home screen. On a computer, look for the install icon in the address bar.';
  }
  window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); deferred = e; showInstall(); });
  window.addEventListener('appinstalled', function () { deferred = null; showInstall(); });
  showInstall();
  q('install').addEventListener('click', function () { if (!deferred) return; deferred.prompt(); (deferred.userChoice || Promise.resolve()).then(function () { deferred = null; showInstall(); }); });
  var dl = q('dl'), rm = q('rm'), stx = q('status'), pbar = q('bar');
  if (!('caches' in window) || !('serviceWorker' in navigator)) { q('off').hidden = true; return; }
  /* Gentle downloads (Dec 2 2026): at most 3 files at a time; a file that makes no progress for 30 s is
     stopped and tried once more, then counted as failed (the button resumes, fetching only what is missing). */
  var DL_N = 3, DL_STALL = 30000;
  function dlOnce(u) {
    var ac = window.AbortController ? new AbortController() : null, t = 0, fail;
    var stall = new Promise(function (_, rej) { fail = rej; });
    function arm() { clearTimeout(t); t = setTimeout(function () { if (ac) ac.abort(); fail(new Error('stalled')); }, DL_STALL); }
    arm();
    var work = fetch(u, { credentials: 'same-origin', cache: 'no-cache', signal: ac ? ac.signal : undefined }).then(function (res) {
      if (!res.ok) { var e = new Error(res.status); e.http = res.status; throw e; }
      arm();
      var ct = res.headers.get('content-type') || '';
      if (!res.body || !res.body.getReader) return res.blob().then(function (bl) { return [bl, ct]; });
      var rd = res.body.getReader(), parts = [];
      return (function pump() {
        return rd.read().then(function (x) { if (x.done) return [new Blob(parts, { type: ct }), ct]; parts.push(x.value); arm(); return pump(); });
      })();
    });
    return Promise.race([work, stall]).then(function (v) { clearTimeout(t); return v; }, function (e) { clearTimeout(t); if (ac) ac.abort(); throw e; });
  }
  function dlGet(u) { return dlOnce(u).catch(function (e) { if (e && e.http >= 400 && e.http < 500) throw e; return dlOnce(u); }); }
  function dlPool(next) { var p = []; for (var k = 0; k < DL_N; k++) p.push(next()); return Promise.all(p); }
  var busy = false, curM = null, LABEL = 'Download Imago';
  (function () {
    var w = box.querySelector('[data-at="wifi"]'), c = navigator.connection || navigator.mozConnection || navigator.webkitConnection;
    function upd() {
      if (!w || !c) return;
      var cell = c.type === 'cellular' || !!c.saveData;
      w.classList.toggle('at-cell', cell);
      w.innerHTML = cell ? '<b>You seem to be on mobile data.</b> This is a large download, and the 3D models add more. Wait for Wi-Fi if you can.'
                         : '<b>Download on Wi-Fi.</b> It is a large download, and the 3D models add more. Wi-Fi is faster and does not use up your mobile data.';
    }
    upd(); if (c && c.addEventListener) c.addEventListener('change', upd);
  })();
  var opt3 = q('opt3'), cb3 = q('cb3'), sz3 = q('sz3'), optr = q('optr'), cbr = q('cbr'), szr = q('szr');
  function wantOpt(k) { try { return localStorage.getItem(k) === '1'; } catch (e) { return false; } }
  cb3.checked = wantOpt(OPT3D); cbr.checked = wantOpt(OPTRX);
  // the files and version this device should hold: the plates, plus the 3D models when ticked
  function pick(m) {
    var f = m.files.slice(), b = m.all_bytes, h = m.h, x = m.models3d;
    if (x && cb3.checked) { f = f.concat(x.files); b += x.bytes; h += '+' + x.h; }
    var r = m.radiology;
    if (r && cbr.checked) { f = f.concat(r.files); b += r.bytes; h += '+r' + r.h; }
    return { files: f, bytes: b, h: h };
  }
  function show3(m) {
    var x = m && m.models3d; opt3.hidden = !x;
    if (x) sz3.textContent = 'Turnable kidney, nephron, glomerulus and dialysis models, for use offline too. Adds about ' + num(Math.max(1, Math.round(x.bytes / 1e6))) + ' MB.';
    var r = m && m.radiology; optr.hidden = !r;
    if (r) szr.textContent = 'Real ultrasound, CT, X-ray and kidney biopsy cases with markers and the quiz, for use offline too. Adds about ' + num(Math.max(1, Math.round(r.bytes / 1e6))) + ' MB.';
  }
  function onOpt(cb, k) { cb.addEventListener('change', function () {
    try { localStorage.setItem(k, cb.checked ? '1' : '0'); } catch (e) {}
    var r = rec(); if (r && r.done && !busy) run(); else status();  // an existing download is topped up or trimmed at once
  }); }
  onOpt(cb3, OPT3D); onOpt(cbr, OPTRX);
  function manifest() { return fetch(MAN, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); }
  function status() {
    var r = rec(); dl.disabled = busy; rm.disabled = busy; dl.textContent = LABEL;
    cb3.disabled = busy; cbr.disabled = busy;
    if (!r) { stx.textContent = 'Not downloaded on this device yet' + (curM ? ' (about ' + num(Math.max(1, Math.round(pick(curM).bytes / 1e6))) + ' MB).' : '.'); rm.hidden = true; return; }
    rm.hidden = false;
    var msg = r.done ? 'Imago is saved on this device (' + num(r.n) + ' files' + (r.m3 && r.mr ? ', with the 3D models and the radiology and biopsy cases' : r.m3 ? ', with the 3D models' : r.mr ? ', with the radiology and biopsy cases' : '') + ', ' + fmtDate(r.at) + ').' : 'Download interrupted at ' + num(r.n) + ' of ' + num(r.total) + ' files. Tap the button again to resume.';
    if (!r.done) dl.textContent = 'Resume download';
    else if (curM && pick(curM).h !== r.h) { msg += (!!r.m3 !== cb3.checked || !!r.mr !== cbr.checked) ? ' Tap the button to apply your choices.' : ' Updates are available.'; dl.textContent = 'Update Imago'; }
    else if (curM) dl.textContent = 'Up to date · check again';
    stx.textContent = msg;
  }
  status();
  if (navigator.onLine !== false) manifest().then(function (m) { curM = m; show3(m); if (!busy) status(); var r0 = rec(); if (r0 && r0.done && r0.h && pick(m).h !== r0.h && !busy) run(); }, function () {});
  function run() {
    if (busy) return;
    if (navigator.onLine === false) { stx.textContent = 'You are offline. Connect to the internet to download.'; return; }
    busy = true; status(); pbar.hidden = false; pbar.value = 0; stx.textContent = 'Checking what needs downloading…';
    var lock = null; try { if (navigator.wakeLock) navigator.wakeLock.request('screen').then(function (l) { lock = l; }, function () {}); } catch (e) {}
    if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(function () {});
    var m, c, want = {}, have = {}, todo = [], ok = 0, failed = 0, total = 0;
    var sel, m3 = cb3.checked, mr = cbr.checked;
    manifest().then(function (x) { m = x; curM = x; show3(x); sel = pick(x); m3 = !!(x.models3d && cb3.checked); mr = !!(x.radiology && cbr.checked); sel.files.forEach(function (p) { want[location.origin + p[0]] = p; }); return caches.open(SAVED); })
    .then(function (cache) { c = cache; return c.keys(); }).then(function (keys) {
      return Promise.all(keys.map(function (k) { if (!want[k.url]) return c.delete(k); return c.match(k).then(function (res) { have[k.url] = res && res.headers.get('X-RCM-Hash'); }); }));
    }).then(function () {
      Object.keys(want).forEach(function (u) { if (have[u] !== want[u][1]) todo.push(u); });
      total = Object.keys(want).length; ok = total - todo.length; pbar.max = total; pbar.value = ok;
      var i = 0;
      function save() { setRec({ v: 1, n: ok, total: total, at: Date.now(), h: sel.h, m3: m3, mr: mr, done: false }); }
      function next() {
        if (i >= todo.length) return Promise.resolve();
        var u = todo[i++], p = want[u];
        return dlGet(u).then(function (v) {
          var ct = v[1] || 'application/octet-stream';
          return c.put(u, new Response(v[0], { headers: { 'Content-Type': ct, 'X-RCM-Hash': p[1] } }));
        }).then(function () { ok++; if (ok % 20 === 0) save(); }, function () { failed++; })
          .then(function () { pbar.value = ok; stx.textContent = 'Saving ' + num(ok) + ' of ' + num(total) + ' files… keep this page open.'; tab.querySelector('span').textContent = 'Saving ' + Math.floor(ok * 100 / total) + '%'; return next(); });
      }
      save();
      return dlPool(next);
    }).then(function () {
      setRec({ v: 1, n: ok, total: total, at: Date.now(), h: failed ? '' : sel.h, m3: m3, mr: mr, done: !failed });
      busy = false; pbar.hidden = true; status(); tab.querySelector('span').textContent = 'Imago';
      if (failed) stx.textContent = num(failed) + (failed === 1 ? ' file' : ' files') + ' could not be saved, even after a retry. Tap Resume download to try just those again; files already saved are kept.';
    }).catch(function () {
      busy = false; pbar.hidden = true; status(); tab.querySelector('span').textContent = 'Imago';
      stx.textContent = 'The download stopped. Check your connection and tap the button again; files already saved are kept.';
    }).then(function () { try { if (lock) lock.release(); } catch (e) {} });
  }
  dl.addEventListener('click', run);
  rm.addEventListener('click', function () { if (busy) return; caches.delete(SAVED).then(function () { try { localStorage.removeItem(KEY); } catch (e) {} status(); }); });
})();

/* ── Landing (Nov 29 2026): hero search and topic chips, "Explore by category" tiles. The tiles and the
   "Recently added" strip are written into the page by tools/atlas/build_atlas.py; plate links are #id. ── */
(function () {
  var hero = document.getElementById('al-hero-search'), side = document.getElementById('search-input');
  var body = document.querySelector('.atlas-body');
  function toGrid() {
    if (!body) return;
    var top = body.getBoundingClientRect().top + window.pageYOffset - 64;
    window.scrollTo({ top: top, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  }
  function search(q) {
    if (!side) return;
    side.value = q;
    side.dispatchEvent(new Event('input', { bubbles: true }));
  }
  if (hero) {
    var tot = 0; Object.keys(TABS).forEach(function (k) { if (k !== '__all') TABS[k].sections.forEach(function (s) { tot += s.items.length; }); });
    var narrowSearch = matchMedia('(max-width: 600px)');
    function searchPlaceholder() { hero.setAttribute('placeholder', narrowSearch.matches ? 'Search ' + tot + ' illustrations' : 'Search all ' + tot + ' illustrations: a structure, disease, drug or trial'); }
    searchPlaceholder();
    narrowSearch.addEventListener('change', searchPlaceholder);
    hero.addEventListener('input', function () { search(hero.value); });
    hero.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); search(hero.value); toGrid(); } });
  }
  if (side && hero) side.addEventListener('input', function () { if (document.activeElement === side) hero.value = side.value; });

  /* While a plate is open, the landing blocks step aside and the plate starts at the top of the screen. */
  var oOpen = window.openDetail, oClose = window.closeDetail, de = document.documentElement;
  function toPlate() {
    requestAnimationFrame(function () {
      var d = document.getElementById('detail-view');
      var sb = document.querySelector('.atlas-sidebar'), off = 64;
      if (sb && window.innerWidth <= 900) off = 56 + sb.offsetHeight + 8;
      if (d && d.classList.contains('visible')) window.scrollTo({ top: Math.max(0, d.getBoundingClientRect().top + window.pageYOffset - off), behavior: 'auto' });
    });
  }
  if (typeof oOpen === 'function') window.openDetail = function (i) { de.classList.add('al-detail'); oOpen(i); toPlate(); };
  /* a plate opened from the address (#id) before this wrapper existed: hide the landing and bring the plate up */
  var dv0 = document.getElementById('detail-view');
  if (dv0 && dv0.classList.contains('visible')) { de.classList.add('al-detail'); toPlate(); }
  if (typeof oClose === 'function') window.closeDetail = function () { de.classList.remove('al-detail'); oClose(); };
  document.querySelectorAll('.al-chips button[data-q]').forEach(function (b) {
    b.addEventListener('click', function () { var q = b.getAttribute('data-q'); if (hero) hero.value = q; search(q); toGrid(); });
  });
  document.querySelectorAll('.al-cat[data-tab]').forEach(function (t) {
    t.addEventListener('click', function () {
      var key = t.getAttribute('data-tab');
      if (side && side.value) { side.value = ''; if (hero) hero.value = ''; side.dispatchEvent(new Event('input', { bubbles: true })); }
      var btn = document.querySelector('.atlas-sidebar .tab-btn[onclick*="\'' + key + '\'"]');
      if (btn && typeof window.switchTab === 'function') window.switchTab(key, btn);
      toGrid();
    });
  });
})();
