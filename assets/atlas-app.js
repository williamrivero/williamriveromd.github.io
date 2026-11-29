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
      if (ks[i] === ALL) continue;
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
    + '<span class="ax-toast" aria-live="polite"></span>';
  var meta = document.querySelector('.detail-meta-row');
  if (meta) meta.parentNode.insertBefore(bar, meta);
  var extra = document.createElement('div'); extra.className = 'ax-extra';
  var tagsEl = $('detail-tags'); if (tagsEl) tagsEl.parentNode.insertBefore(extra, tagsEl.nextSibling);
  function plateUrl(it) { return 'https://renalcarematters.com/guides/nephrology-atlas#' + it.id; }
  function toast(t) { var s = bar.querySelector('.ax-toast'); s.textContent = t; clearTimeout(toast.t); toast.t = setTimeout(function () { s.textContent = ''; }, 2400); }
  function copy(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return new Promise(function (ok, no) { var ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); ok(); } catch (e) { no(e); } ta.remove(); });
  }
  bar.addEventListener('click', function (e) {
    var b = e.target.closest('[data-ax]'); if (!b) return; var it = cur(); if (!it) return;
    var a = b.getAttribute('data-ax');
    if (a === 'zoom') return viewer();
    if (a === 'share' && navigator.share) { navigator.share({ title: 'Plate ' + it.num + ': ' + it.title, url: plateUrl(it) }).catch(function () {}); return; }
    copy(plateUrl(it)).then(function () { toast('Link copied'); }, function () { toast(plateUrl(it)); });
  });
  function fmtMonth(d) { try { var p = d.split('-'); return new Date(+p[0], +p[1] - 1, 1).toLocaleDateString('en-US', { month: 'long', year: 'numeric' }); } catch (e) { return d; } }
  window.populateDetail = function () {
    origPop();
    var it = cur(); if (!it) return;
    var x = X.plates[it.id] || {}, h = '';
    if (x.plain) h += '<div class="ax-plain"><div class="ax-lab">In plain words</div><p>' + esc(x.plain) + '</p></div>';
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

  /* ── styles ───────────────────────────────────────────────────────────── */
  var css = ''
    + 'html.ax-searching #filter-group{display:none}'
    + '.atlas-footer .footer-right,.atlas-footer .footer-right a{color:#d6dbe8!important}.atlas-footer>div:first-child{color:#c3c9d8!important}'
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
    + '@media print{.ax-actions,.ax-v{display:none!important}}';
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
    + '.at-card progress{width:100%;height:8px;margin:2px 0 10px;accent-color:' + PLUM + '}.at-note{font-size:13px!important;color:#5b6b82!important}'
    + '[hidden].at-h,.at-h[hidden]{display:none!important}'
    + '.at-opt{display:flex;gap:10px;align-items:flex-start;margin:2px 0 12px;padding:10px 12px;border:1px solid #e2d6ea;border-radius:10px;background:#faf6fc;cursor:pointer}'
    + '.at-opt input{width:18px;height:18px;margin:2px 0 0;accent-color:' + PLUM + ';flex:none}.at-opt span{font-size:14px;line-height:1.45;color:#1e2a38}'
    + '.at-opt small{display:block;font-size:12.5px;color:#5b6b82;margin-top:2px}'
    + 'html[data-theme="dark"] .at-opt{background:#221a2a;border-color:#3d2e48}html[data-theme="dark"] .at-opt span{color:#eef2fb}html[data-theme="dark"] .at-opt small{color:#b4bfcf}'
    + 'html[data-theme="dark"] .at-panel{background:#1c1622;border-color:#3d2e48;color:#eef2fb}html[data-theme="dark"] .at-panel h2,html[data-theme="dark"] .at-x{color:#d9c2e8}'
    + 'html[data-theme="dark"] .at-lead{color:#c9d2e0}html[data-theme="dark"] .at-card{background:#1a2535;border-color:#3a2d46}html[data-theme="dark"] .at-card h3{color:#eef2fb}'
    + 'html[data-theme="dark"] .at-card p,html[data-theme="dark"] .at-card li{color:#c9d2e0}html[data-theme="dark"] .at-note{color:#b4bfcf!important}html[data-theme="dark"] .at-btn.at-ghost{color:#d9c2e8;border-color:#8a6aa0}'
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
  var busy = false, curM = null, LABEL = 'Download Imago';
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
        return fetch(u, { credentials: 'same-origin', cache: 'no-cache' }).then(function (res) {
          if (!res.ok) throw new Error(res.status);
          var ct = res.headers.get('content-type') || 'application/octet-stream';
          return res.blob().then(function (bl) { return c.put(u, new Response(bl, { headers: { 'Content-Type': ct, 'X-RCM-Hash': p[1] } })); });
        }).then(function () { ok++; if (ok % 20 === 0) save(); }, function () { failed++; })
          .then(function () { pbar.value = ok; stx.textContent = 'Saving ' + num(ok) + ' of ' + num(total) + ' files… keep this page open.'; tab.querySelector('span').textContent = 'Saving ' + Math.floor(ok * 100 / total) + '%'; return next(); });
      }
      save();
      return Promise.all([next(), next(), next(), next(), next(), next()]);
    }).then(function () {
      setRec({ v: 1, n: ok, total: total, at: Date.now(), h: failed ? '' : sel.h, m3: m3, mr: mr, done: !failed });
      busy = false; pbar.hidden = true; status(); tab.querySelector('span').textContent = 'Imago';
      if (failed) stx.textContent = num(failed) + ' files could not be saved. Tap the button again on a better connection to finish.';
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
    hero.setAttribute('placeholder', 'Search all ' + tot + ' illustrations' + (window.innerWidth > 600 ? ': a structure, disease, drug or trial' : ''));
    hero.addEventListener('input', function () { search(hero.value); });
    hero.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); search(hero.value); toGrid(); } });
  }
  if (side && hero) side.addEventListener('input', function () { if (document.activeElement === side) hero.value = side.value; });

  /* While a plate is open, the landing blocks step aside and the plate starts at the top of the screen. */
  var oOpen = window.openDetail, oClose = window.closeDetail, de = document.documentElement;
  if (typeof oOpen === 'function') window.openDetail = function (i) {
    de.classList.add('al-detail'); oOpen(i);
    requestAnimationFrame(function () {
      var d = document.getElementById('detail-view');
      var sb = document.querySelector('.atlas-sidebar'), off = 64;
      if (sb && window.innerWidth <= 900) off = 56 + sb.offsetHeight + 8;
      if (d && d.classList.contains('visible')) window.scrollTo({ top: Math.max(0, d.getBoundingClientRect().top + window.pageYOffset - off), behavior: 'auto' });
    });
  };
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
