/* Nephrology Visual Atlas tools (Dr. Rivero, Nov 30 2026), shared by the Atlas, 3D, radiology and biopsy pages.
 *  1. Appearance button (Auto / Light / Dim / Dark / E-paper) where a page has none.
 *  2. On-screen pointer: a laser dot that follows the mouse or finger, and press-and-drag ink that fades after a
 *     few seconds, for teaching with the image on a projector or a shared screen. Toggle with its button or "L".
 *  3. Drawers on smaller screens: the left panel (categories, cases, models) and the right panel (findings, model
 *     notes) slide out from pull tabs at the screen edges, so the image has the screen to itself.
 *  Video Lessons (Nov 30 2026): Pointer on the player and a "Lessons" drawer on smaller screens; the teaching panel stays
 *  under the video (no right drawer), because the card must stay in view while the video plays.
 * Edit this file, then run: python3 tools/atlas/build_atlas.py (fingerprints it and tags the Atlas pages).
 */
(function () {
  'use strict';
  if (window.__atlTools) return; window.__atlTools = 1;
  var D = document, H = D.documentElement;
  var path = location.pathname;
  var PAGE = /nephrology-atlas-3d/.test(path) ? '3d' : /nephrology-atlas-videos/.test(path) ? 'va' : /nephrology-atlas-(radiology|pathology)/.test(path) ? 'rx' : 'atlas';

  var CSS = ''
    + '.atl-theme{position:fixed;right:20px;bottom:24px;width:44px;height:44px;border-radius:50%;border:1px solid rgba(15,30,46,.15);background:#fff;color:#1e2a38;display:grid;place-items:center;cursor:pointer;z-index:900;box-shadow:0 4px 14px rgba(0,0,0,.15);padding:0}'
    + '.atl-theme svg{width:20px;height:20px}.atl-theme:focus-visible{outline:3px solid #b8860b;outline-offset:2px}'
    + 'html[data-theme~="dark"] .atl-theme{background:#1f2937;color:#f3f4f6;border-color:#374151}'
    /* pointer */
    + '.atl-pt-host{position:relative}'
    + '.atl-pt-btn{position:absolute;top:10px;right:10px;z-index:6;display:inline-flex;align-items:center;gap:6px;height:34px;padding:0 12px 0 10px;border-radius:999px;border:1px solid rgba(15,30,46,.18);background:rgba(255,255,255,.94);color:#1e2a38;font:700 12.5px Inter,system-ui,sans-serif;cursor:pointer;box-shadow:0 2px 10px rgba(0,0,0,.14)}'
    + '.atl-pt-btn svg{width:16px;height:16px}.atl-pt-btn[aria-pressed="true"]{background:#b91c1c;border-color:#b91c1c;color:#fff}'
    + '.atl-pt-btn:focus-visible{outline:3px solid #b8860b;outline-offset:2px}'
    // Nov 30 2026 (Dr. Rivero: "once you click it, there's no turning it off"): the 3D toolbar sat under the drawing layer.
    + '.atl-pt-on > .m3-tools{z-index:7}.atl-pt-btn{z-index:7}'
    + '.atl-pt-inbar[aria-pressed="true"]{background:#b91c1c!important;border-color:#b91c1c!important;color:#fff!important}'
    + '.atl-pt-sw{display:none;align-items:center;gap:4px;height:34px;padding:0 6px;border-radius:999px;background:rgba(255,255,255,.94);border:1px solid rgba(15,30,46,.18);box-shadow:0 2px 10px rgba(0,0,0,.14)}'
    + '.atl-pt-on .atl-pt-sw{display:inline-flex}'
    + '.atl-pt-sw.atl-fl{position:absolute;top:10px;z-index:7}.ax-v .atl-pt-sw.atl-fl{top:auto;bottom:16px}'
    + '.atl-pt-c{width:22px;height:22px;border-radius:50%;border:2px solid #fff;cursor:pointer;padding:0;box-shadow:0 0 0 1px rgba(15,30,46,.3)}'
    + '.atl-pt-c[aria-pressed="true"]{box-shadow:0 0 0 2px #1e2a38}'
    + '.atl-pt-c:focus-visible{outline:3px solid #b8860b;outline-offset:2px}'
    + 'html[data-theme~="dark"] .atl-pt-sw{background:rgba(31,41,55,.94);border-color:#4b5563}html[data-theme~="dark"] .atl-pt-c[aria-pressed="true"]{box-shadow:0 0 0 2px #f3f4f6}'
    + '.atl-pt-cv{position:absolute;inset:0;width:100%;height:100%;z-index:5;display:none;touch-action:none}'
    + '.atl-pt-on .atl-pt-cv{display:block;cursor:none}'
    + '.atl-pt-tip{position:absolute;left:50%;bottom:10px;transform:translateX(-50%);z-index:6;background:rgba(15,23,42,.82);color:#fff;font:600 12px Inter,system-ui,sans-serif;padding:5px 12px;border-radius:999px;pointer-events:none;opacity:0;transition:opacity .3s;white-space:nowrap}'
    + '.atl-pt-on .atl-pt-tip.atl-show{opacity:1}'
    + '.ax-v .atl-pt-btn{top:auto;bottom:16px;right:16px}'
    + 'html[data-theme~="dark"] .atl-pt-btn:not([aria-pressed="true"]){background:rgba(31,41,55,.94);color:#f3f4f6;border-color:#4b5563}'
    + '@media print{.atl-pt-btn,.atl-pt-sw,.atl-pt-cv,.atl-pt-tip,.atl-theme,.atl-tab,.atl-scrim,.atl-x{display:none!important}}'
    /* drawers */
    + '.atl-grid1{grid-template-columns:minmax(0,1fr)!important}'
    + '.atl-drw{position:fixed!important;top:0!important;bottom:0!important;height:100%!important;max-height:none!important;width:min(86vw,360px)!important;margin:0!important;border-radius:0!important;'
    + 'z-index:99991!important;overflow-y:auto!important;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;background:var(--surface,var(--white,#fff))!important;box-shadow:0 10px 40px rgba(0,0,0,.32);transition:transform .28s ease;visibility:hidden;padding:18px 16px 28px!important}'
    + '.atl-drw-l{left:0;right:auto;transform:translateX(-104%)}.atl-drw-r{right:0;left:auto;transform:translateX(104%)}'
    + '.atl-drw.atl-open{transform:none;visibility:visible}'
    + '.atl-x{position:fixed;top:10px;z-index:99992;width:38px;height:38px;border-radius:50%;border:1px solid rgba(15,30,46,.18);background:#fff;color:#1e2a38;font:400 24px/1 system-ui;cursor:pointer;display:none;box-shadow:0 2px 10px rgba(0,0,0,.2)}'
    + '.atl-x.atl-l{display:block;left:calc(min(86vw,360px) - 48px)}.atl-x.atl-r{display:block;right:calc(min(86vw,360px) - 48px)}'
    + 'html[data-theme~="dark"] .atl-x{background:#1f2937;color:#f3f4f6;border-color:#4b5563}'
    + '.atl-drw{padding-top:56px!important}'
    + '.atl-scrim{position:fixed;inset:0;background:rgba(10,18,32,.45);z-index:99990;opacity:0;pointer-events:none;transition:opacity .25s}.atl-scrim.atl-open{opacity:1;pointer-events:auto}'
    + '.atl-tab{position:fixed;z-index:99980;top:var(--atl-top,30%);display:none;writing-mode:vertical-rl;border:0;cursor:pointer;color:#fff;background:var(--atl-c,#1f3864);font:700 12.5px/1 Inter,system-ui,sans-serif;letter-spacing:.06em;padding:14px 9px;box-shadow:0 4px 14px rgba(0,0,0,.22)}'
    + '.atl-tab.atl-show{display:flex;align-items:center;gap:6px}.atl-tab-l{left:0;border-radius:0 10px 10px 0;transform:rotate(180deg)}.atl-tab-r{right:0;border-radius:10px 0 0 10px}'
    + '.atl-tab:focus-visible{outline:3px solid #b8860b;outline-offset:2px}.atl-tab svg{width:14px;height:14px}'
    + '@media (max-width:600px){.atl-tab{padding:10px 6px;font-size:11px}}'
    + 'html.atl-lock{overflow:hidden}'
    /* panels that change their own layout on small screens get their full layout back inside the drawer */
    + '.atlas-sidebar.atl-drw{display:flex!important;flex-direction:column!important;gap:8px!important}'
    + '.atlas-sidebar.atl-drw .atlas-sidebar-heading{display:block!important}'
    + '.atlas-sidebar.atl-drw .atlas-sidebar-cats{display:flex!important;flex-direction:column!important;overflow:visible!important;gap:2px!important}'
    + '.atlas-sidebar.atl-drw .tab-btn{width:100%!important;white-space:normal!important;border:0!important;border-radius:8px!important;padding:9px 10px!important}'
    + '.atlas-sidebar.atl-drw .tab-count{display:inline-flex!important}'
    + '.rx-list.atl-drw{display:block!important}.rx-list.atl-drw .rx-set{display:block!important}.rx-list.atl-drw .rx-pick{width:100%!important;min-width:0!important}'
    + '.va-list.atl-drw{display:flex!important;flex-direction:column!important;overflow:auto!important;max-height:none!important;gap:14px!important}.va-list.atl-drw .va-set{display:block!important}.va-list.atl-drw .va-set-h{display:block!important}.va-list.atl-drw .va-pick{width:100%!important;flex:initial!important;margin:0 0 6px!important}';

  function addCss() { var s = D.createElement('style'); s.id = 'atl-tools-css'; s.textContent = CSS; D.head.appendChild(s); }

  /* ── 1. appearance button ─────────────────────────────────────────────────────────────── */
  function themeBtn() {
    if (D.getElementById('darkToggle') || D.querySelector('[onclick*="toggleDark"]')) return;
    var b = D.createElement('button'); b.id = 'darkToggle'; b.type = 'button'; b.className = 'atl-theme';
    b.setAttribute('aria-label', 'Appearance'); b.setAttribute('onclick', 'toggleDark()');
    b.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>';
    D.body.appendChild(b);
  }

  /* ── 2. on-screen pointer ─────────────────────────────────────────────────────────────── */
  var ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3" fill="currentColor"/><circle cx="12" cy="12" r="8"/></svg>';
  var hosts = [], active = null;
  // Pointer color (Nov 30 2026, Dr. Rivero: "add green pointer as an option"); the drawn ink follows the chosen color
  // (Dr. Rivero, Nov 30 2026: it stayed amber after picking green). Each stroke keeps the color it was drawn in.
  var PCOL = { red: ['#ff2d2d', 'rgba(255,40,40,.9)', 'Red pointer'], green: ['#22c55e', 'rgba(34,197,94,.9)', 'Green pointer'] };
  var pcol = 'red'; try { if (localStorage.getItem('rcm-atlas-ptr') === 'green') pcol = 'green'; } catch (x) {}
  function setCol(c) { pcol = c; try { localStorage.setItem('rcm-atlas-ptr', c); } catch (x) {}
    D.querySelectorAll('.atl-pt-c').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-c') === c ? 'true' : 'false'); }); }
  function pointer(host) {
    if (!host || host.__atlPt) return; host.__atlPt = 1;
    host.classList.add('atl-pt-host');
    // A viewer with its own toolbar (3D models: .m3-tools) gets Pointer as one of its pills (Nov 30 2026, Dr. Rivero: the
    // floating button covered the toolbar pills); elsewhere it floats in the corner.
    var bar = host.querySelector(':scope > .m3-tools');
    var btn = D.createElement('button'); btn.type = 'button'; btn.className = bar ? 'atl-pt-inbar' : 'atl-pt-btn'; btn.setAttribute('aria-pressed', 'false');
    btn.title = 'Pointer: point and draw on the image to show others what you mean (L)';
    btn.innerHTML = ICON + '<span>Pointer</span>';
    var cv = D.createElement('canvas'); cv.className = 'atl-pt-cv'; cv.setAttribute('aria-hidden', 'true');
    var tip = D.createElement('div'); tip.className = 'atl-pt-tip'; tip.textContent = 'Move to point · press and drag to draw · tap Pointer or Esc to stop';
    var sw = D.createElement('span'); sw.className = 'atl-pt-sw' + (bar ? '' : ' atl-fl'); sw.setAttribute('role', 'group'); sw.setAttribute('aria-label', 'Pointer color');
    Object.keys(PCOL).forEach(function (c) { var b = D.createElement('button'); b.type = 'button'; b.className = 'atl-pt-c'; b.setAttribute('data-c', c);
      b.style.background = PCOL[c][0]; b.title = PCOL[c][2]; b.setAttribute('aria-label', PCOL[c][2]); b.setAttribute('aria-pressed', c === pcol ? 'true' : 'false');
      b.addEventListener('click', function (e) { e.stopPropagation(); e.preventDefault(); setCol(c); kick(); }); sw.appendChild(b); });
    host.appendChild(cv); host.appendChild(tip); (bar || host).appendChild(btn); (bar || host).appendChild(sw);
    function placeSw() { if (bar) return; sw.style.right = (host.clientWidth - btn.offsetLeft + 8) + 'px'; }
    var ctx = cv.getContext('2d'), on = false, dot = null, trail = [], strokes = [], drawing = null, raf = 0, dpr = 1;
    function size() {
      var r = host.getBoundingClientRect(); dpr = Math.min(window.devicePixelRatio || 1, 2);
      cv.width = Math.max(1, Math.round(r.width * dpr)); cv.height = Math.max(1, Math.round(r.height * dpr));
    }
    function pos(e) { var r = cv.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top, t: performance.now() }; }
    function frame() {
      raf = 0; var now = performance.now();
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, cv.width, cv.height);
      strokes = strokes.filter(function (s) { return !s.end || now - s.end < 3600; });
      strokes.forEach(function (s) {
        var a = s.end ? Math.max(0, Math.min(1, (3600 - (now - s.end)) / 600)) : 1;
        if (s.p.length < 2) return;
        ctx.save(); ctx.globalAlpha = 0.9 * a; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
        var sc = PCOL[s.c || pcol]; ctx.strokeStyle = sc[0]; ctx.lineWidth = 5; ctx.shadowColor = sc[1]; ctx.shadowBlur = 8;
        ctx.beginPath(); ctx.moveTo(s.p[0].x, s.p[0].y); for (var i = 1; i < s.p.length; i++) ctx.lineTo(s.p[i].x, s.p[i].y); ctx.stroke(); ctx.restore();
      });
      trail = trail.filter(function (p) { return now - p.t < 260; });
      for (var i = 1; i < trail.length; i++) {
        var k = 1 - (now - trail[i].t) / 260;
        ctx.save(); ctx.globalAlpha = 0.55 * k; ctx.strokeStyle = PCOL[pcol][0]; ctx.lineWidth = 6 * k + 1; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(trail[i - 1].x, trail[i - 1].y); ctx.lineTo(trail[i].x, trail[i].y); ctx.stroke(); ctx.restore();
      }
      if (dot) {
        ctx.save(); ctx.shadowColor = PCOL[pcol][1]; ctx.shadowBlur = 18; ctx.fillStyle = PCOL[pcol][0];
        ctx.beginPath(); ctx.arc(dot.x, dot.y, 7, 0, Math.PI * 2); ctx.fill();
        ctx.shadowBlur = 0; ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(dot.x, dot.y, 2.4, 0, Math.PI * 2); ctx.fill(); ctx.restore();
      }
      if (on && (dot || trail.length || strokes.length)) raf = requestAnimationFrame(frame);
    }
    function kick() { if (!raf) raf = requestAnimationFrame(frame); }
    function set(v) {
      on = v; host.classList.toggle('atl-pt-on', on); btn.setAttribute('aria-pressed', on ? 'true' : 'false');
      if (on) {
        size(); placeSw(); active = api; hosts.forEach(function (h) { if (h !== api && h.isOn()) h.set(false); });
        tip.classList.add('atl-show'); clearTimeout(tip.t); tip.t = setTimeout(function () { tip.classList.remove('atl-show'); }, 3200);
      } else { dot = null; trail = []; strokes = []; drawing = null; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, cv.width, cv.height); }
    }
    btn.addEventListener('click', function (e) { e.stopPropagation(); e.preventDefault(); set(!on); });
    ['click', 'dblclick'].forEach(function (t) { cv.addEventListener(t, function (e) { e.stopPropagation(); e.preventDefault(); }); });
    cv.addEventListener('pointerdown', function (e) {
      e.stopPropagation(); e.preventDefault(); try { cv.setPointerCapture(e.pointerId); } catch (x) {}
      var p = pos(e); dot = p; drawing = { p: [p], end: 0, c: pcol }; strokes.push(drawing); kick();
    });
    cv.addEventListener('pointermove', function (e) {
      var p = pos(e); dot = p; trail.push(p); if (trail.length > 40) trail.shift();
      if (drawing) drawing.p.push(p); kick();
    });
    function up(e) { if (drawing) { drawing.end = performance.now(); drawing = null; } if (e.pointerType !== 'mouse') { dot = null; trail = []; } kick(); }
    cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
    cv.addEventListener('pointerleave', function () { if (!drawing) { dot = null; kick(); } });
    cv.addEventListener('wheel', function (e) { e.stopPropagation(); }, { passive: true });
    if (window.ResizeObserver) new ResizeObserver(function () { if (on) size(); }).observe(host);
    var api = { host: host, set: set, isOn: function () { return on; }, visible: function () { var r = host.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight; } };
    hosts.push(api);
  }
  function scanHosts() {
    var sel = PAGE === '3d' ? ['.m3-stage'] : PAGE === 'rx' ? ['.rx-fig'] : PAGE === 'va' ? ['.va-stage'] : ['#detail-img-zone', '.ax-v-stage'];
    sel.forEach(function (s) { D.querySelectorAll(s).forEach(pointer); });
  }
  D.addEventListener('keydown', function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey || (e.target && e.target.closest && e.target.closest('input,textarea,select,[contenteditable="true"]'))) return;
    if (e.key === 'Escape' && active && active.isOn()) { active.set(false); return; }
    if (e.key === 'l' || e.key === 'L') {
      var v = hosts.filter(function (h) { return h.visible(); });
      var t = (active && active.visible()) ? active : v[v.length - 1];
      if (t) { e.preventDefault(); t.set(!t.isOn()); }
    }
  });

  /* ── 3. drawers on smaller screens ────────────────────────────────────────────────────── */
  var CONF = {
    atlas: { bp: 1024, color: '#3b1f4a', l: ['.atlas-sidebar', 'Categories', '22%'] },
    rx: { bp: 1180, color: '#3b2a6e', l: ['.rx-list', 'Cases', '52%'], r: ['.rx-info', 'Findings', '52%'],
          rOk: function () { var r = D.getElementById('rx'); return !r || r.classList.contains('rx-mode-explore'); } },
    va: { bp: 1100, color: '#3b2a6e', l: ['.va-list', 'Lessons', '40%'] },
    '3d': { bp: 1180, color: '#3b2a6e', l: ['.m3-list', 'Models', '52%'], r: ['.m3-info', 'About this model', '52%'],
          rOk: function () { var r = D.getElementById('m3'); return !r || !(r.classList.contains('m3-mode-quiz') || r.classList.contains('m3-mode-cards')); } }
  }[PAGE];
  var scrim, xbtn, sides = {};
  var ARROW = { l: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>',
                r: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>' };
  function mq() { return window.matchMedia('(max-width:' + CONF.bp + 'px)').matches; }
  function closeAll() { Object.keys(sides).forEach(function (k) { var s = sides[k]; if (s.el) s.el.classList.remove('atl-open'); s.tab.setAttribute('aria-expanded', 'false'); }); if (scrim) scrim.classList.remove('atl-open'); if (xbtn) xbtn.className = 'atl-x'; H.classList.remove('atl-lock'); }
  function open(k) {
    var s = sides[k]; if (!s || !s.on) return; closeAll();
    s.el.classList.add('atl-open'); scrim.classList.add('atl-open'); H.classList.add('atl-lock'); s.tab.setAttribute('aria-expanded', 'true');
    xbtn.className = 'atl-x atl-' + k; xbtn.setAttribute('aria-label', 'Close ' + s.name.toLowerCase()); xbtn.focus();
  }
  function side(k, conf) {
    var tab = D.createElement('button'); tab.type = 'button'; tab.className = 'atl-tab atl-tab-' + k;
    tab.style.setProperty('--atl-c', CONF.color); tab.style.setProperty('--atl-top', conf[2]);
    tab.setAttribute('aria-expanded', 'false'); tab.setAttribute('aria-label', 'Open ' + conf[1].toLowerCase());
    tab.innerHTML = '<span>' + conf[1] + '</span>' + ARROW[k];
    tab.addEventListener('click', function () { open(k); });
    D.body.appendChild(tab);
    sides[k] = { sel: conf[0], name: conf[1], tab: tab, el: null, on: false };
  }
  // Nov 30 2026 fix: the observer below watches #rx / #m3 for class changes, and classList.add/remove record a change
  // even when nothing changes. On wide screens apply() removed 'atl-grid1' from #m3 itself, which re-fired the observer
  // forever and froze the 3D and radiology pages. Now a class is touched only when its state differs, and the
  // observer re-checks at most once per frame.
  function set(el, c, on) { if (el && el.classList.contains(c) !== on) el.classList.toggle(c, on); }
  function apply() {
    var small = mq();
    Object.keys(sides).forEach(function (k) {
      var s = sides[k], el = D.querySelector(s.sel);
      var want = !!el && small && (k === 'l' || !CONF.rOk || CONF.rOk());
      if (want && !s.on) {
        s.el = el; s.on = true; set(el, 'atl-drw', true); set(el, 'atl-drw-' + k, true);
        if (el.parentElement) set(el.parentElement, 'atl-grid1', true);
      } else if (!want && s.on) {
        if (s.el.classList.contains('atl-open')) closeAll();
        ['atl-drw', 'atl-drw-l', 'atl-drw-r', 'atl-open'].forEach(function (c) { set(s.el, c, false); });
        s.on = false; if (s.tab.getAttribute('aria-expanded') !== 'false') s.tab.setAttribute('aria-expanded', 'false');
      } else if (want && el !== s.el) { s.el = el; }
      set(s.tab, 'atl-show', s.on);
    });
    var anyL = sides.l && sides.l.on, anyR = sides.r && sides.r.on;
    var grid = sides.l && D.querySelector(sides.l.sel); if (grid && grid.parentElement && !anyL) set(grid.parentElement, 'atl-grid1', false);
    if ((!anyL && !anyR) || !D.querySelector('.atl-drw.atl-open')) { set(scrim, 'atl-open', false); set(H, 'atl-lock', false); }
  }
  var queued = false;
  function later() { if (queued) return; queued = true; requestAnimationFrame(function () { queued = false; apply(); }); }
  function drawers() {
    if (!CONF) return;
    scrim = D.createElement('div'); scrim.className = 'atl-scrim'; scrim.addEventListener('click', closeAll); D.body.appendChild(scrim);
    xbtn = D.createElement('button'); xbtn.type = 'button'; xbtn.className = 'atl-x'; xbtn.innerHTML = '&times;'; xbtn.addEventListener('click', closeAll); D.body.appendChild(xbtn);
    side('l', CONF.l); if (CONF.r) side('r', CONF.r);
    D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && D.querySelector('.atl-drw.atl-open')) { e.stopPropagation(); closeAll(); } }, true);
    // picking a category, case or model closes the left drawer, so the image is in view straight away
    D.addEventListener('click', function (e) {
      var l = sides.l; if (!l || !l.on || !l.el || !l.el.classList.contains('atl-open')) return;
      var t = e.target.closest && e.target.closest('button,a'); if (!t || !l.el.contains(t)) return;
      setTimeout(closeAll, 140);
    });
    window.addEventListener('resize', later);
    var roots = ['rx', 'm3'].map(function (id) { return D.getElementById(id); }).filter(Boolean);
    if (window.MutationObserver) roots.forEach(function (r) { new MutationObserver(later).observe(r, { attributes: true, attributeFilter: ['class'] }); });
    apply();
  }

  function init() {
    addCss();
    if (PAGE === 'atlas') themeBtn();
    scanHosts(); drawers();
    if (window.MutationObserver) new MutationObserver(scanHosts).observe(D.body, { childList: true });
  }
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', init); else init();
})();
