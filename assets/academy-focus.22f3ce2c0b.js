/* Renal Care Academy: Focus Mode (Dr. Rivero, Nov 29 2026).
   A distraction-free reading view for module pages. Off by default; the learner turns it on with the
   "Focus" pill in the section bar (or the F key) and leaves with the X (or Esc).

   In Focus Mode the site header, section pills, hero picture, share row, side rail and floating buttons
   are hidden, and the module text sits in one narrow column under a slim bar that shows the module,
   the current section, a progress line and the minutes left. Highlights & Notes stays reachable
   through its floating button. Reading settings: text size (3 steps), serif or sans text, paragraph
   focus (dims everything except the block at reading height), and the site theme.

   Nothing leaves the device: the on/off state lives in sessionStorage (so it carries to the next module
   in the same tab and resets in a new session), the reading settings in localStorage.

   Also used on content guides (Nov 29 2026): there the Aa panel adds the guide's four-language switch (the header
   that holds it is hidden), the Patients / Clinicians tabs stay on the page, and the Symptom Checker button and the
   clinician Evidence Scorecard card are hidden with the rest. Guide pages are tagged by the same patcher (GUIDE_PILOT).

   Source file: edit assets/academy-focus.js, then run tools/academy/apply_focus.py, which writes the
   fingerprinted copy (assets/academy-focus.<hash>.js) and points the module pages at it.
   Never link the unhashed file. */
(function () {
  'use strict';
  if (window.__rcmFocus) return;
  window.__rcmFocus = true;

  /* The reading area: <main class="container"> on template pages; on older guides the patcher marks the reading
     element(s) with data-rc-main (one per audience view, or one per section when sections sit directly in <body>). */
  var MARKED = [].slice.call(document.querySelectorAll('[data-rc-main]'));
  var MAIN = document.querySelector('body > main.container') || MARKED[0] || document.querySelector('main');
  if (!MAIN) return;
  function shown(e) { return !!(e.offsetWidth || e.offsetHeight || e.getClientRects().length); }
  function roots() {
    var list = MARKED.length ? MARKED.filter(shown) : [MAIN];
    return list.length ? list : [MAIN];
  }
  function inRoots(t) { return roots().some(function (r) { return r.contains(t); }); }
  var d = document.documentElement;
  var ON_KEY = 'rcf-on', PREF_KEY = 'rcf-prefs';
  var SIZES = [{ id: 's', name: 'Smaller' }, { id: 'm', name: 'Medium' }, { id: 'l', name: 'Larger' }];
  var WPM = 180;

  function getPrefs() {
    var p = {};
    try { p = JSON.parse(localStorage.getItem(PREF_KEY) || '{}') || {}; } catch (e) {}
    return { size: /^[sml]$/.test(p.size) ? p.size : 'm', serif: !!p.serif, ruler: p.ruler !== false };
  }
  var prefs = getPrefs();
  function savePrefs() { try { localStorage.setItem(PREF_KEY, JSON.stringify(prefs)); } catch (e) {} }
  function ss(v) {
    try { if (v === undefined) return sessionStorage.getItem(ON_KEY); if (v) sessionStorage.setItem(ON_KEY, '1'); else sessionStorage.removeItem(ON_KEY); } catch (e) { return null; }
  }

  var ICON = {
    focus: '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
    close: '<path d="M6 6l12 12M18 6L6 18"/>'
  };
  function svg(p) { return '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>'; }
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function txt(n) { return n ? (n.innerText || n.textContent).replace(/\s+/g, ' ').trim() : ''; }   // innerText: only the language on screen (guides carry EN/TL/CEB/KAP)

  /* ── Styles ──────────────────────────────────────────────────────────── */
  var HIDE = [
    '.site-header', '.rcm-nav', '.nav-strip', '.hero-figure', '.hero-meta', '.rcm-share-slot', '.rcm-share',
    '.nc-bar', '.float-controls', '.float-controls-left', '.print-btn', '.scroll-top-btn', '.dl-fab',
    '.rcm-rail', '.rcm-srch-fab', '.sch-tab', '.sch-appbar', '.sc-fab', '.hero-cards', '.algo-nav', 'nav.toc', '.md-toc', '.toc-sidebar', '.guide-lang-bar', '.dl-fab', '.print-fab', '.rcf-enter'
  ].map(function (s) { return 'html.rcf-on ' + s; }).join(',');
  var CSS =
    HIDE + '{display:none!important}' +
    '.rcf-enter{display:inline-flex;align-items:center;gap:7px;min-height:36px;padding:0 14px;margin-left:8px;border-radius:18px;border:1px solid #1A6B72;background:transparent;color:#1A6B72;font:600 13px/1 Inter,system-ui,sans-serif;cursor:pointer;white-space:nowrap}' +
    '.rcf-enter:hover{background:#1A6B72;color:#fff}.rcf-enter:focus-visible,.rcf-btn:focus-visible{outline:2px solid #C55A11;outline-offset:2px}' +
    'html[data-theme="dark"] .rcf-enter{border-color:#7FC4CA;color:#7FC4CA}html[data-theme="dark"] .rcf-enter:hover{background:#7FC4CA;color:#10292B}' +
    '.rcf-enter.rcf-pill{margin-left:0;min-height:0;border-radius:999px;font-size:13px;font-weight:700;flex-shrink:0}' +
    /* layout */
    'html.rcf-on body{padding-top:64px}' +
    'html.rcf-on .hero{padding:28px 0 8px!important;background:none!important}' +
    'html.rcf-on .hero-grid{display:block!important;min-height:0!important}' +
    'html.rcf-on .hero .hero-sub,html.rcf-on .hero .hero-copy{max-width:none!important;width:auto!important}' +
    'html.rcf-on .hero::before,html.rcf-on .hero::after{display:none!important}' +
    'html.rcf-on body .hero.hero h1{font-size:34px;line-height:1.18}' +
    '@media (max-width:640px){html.rcf-on body .hero.hero h1{font-size:27px}}' +
    'html.rcf-on body > main.container,html.rcf-on body > div.container,html.rcf-on [data-rc-main]{max-width:600px;padding-left:22px;padding-right:22px;margin-left:auto;margin-right:auto}' +
    'html.rcf-on .hero .container{max-width:750px;padding-left:22px;padding-right:22px}' +
    'html.rcf-on.rcf-s body > main,html.rcf-on.rcf-s body > div.container,html.rcf-on.rcf-s [data-rc-main]{zoom:1.125;max-width:640px}' +
    'html.rcf-on.rcf-m body > main,html.rcf-on.rcf-m body > div.container,html.rcf-on.rcf-m [data-rc-main]{zoom:1.25;max-width:600px}' +
    'html.rcf-on.rcf-l body > main,html.rcf-on.rcf-l body > div.container,html.rcf-on.rcf-l [data-rc-main]{zoom:1.4;max-width:560px}' +
    '@media (max-width:640px){html.rcf-on body > main.container,html.rcf-on body > div.container{padding-left:16px;padding-right:16px}' +
    'html.rcf-on.rcf-s body > main,html.rcf-on.rcf-s body > div.container,html.rcf-on.rcf-s [data-rc-main]{zoom:1.05}' +
    'html.rcf-on.rcf-m body > main,html.rcf-on.rcf-m body > div.container,html.rcf-on.rcf-m [data-rc-main]{zoom:1.15}' +
    'html.rcf-on.rcf-l body > main,html.rcf-on.rcf-l body > div.container,html.rcf-on.rcf-l [data-rc-main]{zoom:1.28}}' +
    'html.rcf-on main p,html.rcf-on main li{line-height:1.75}' +
    'html.rcf-on.rcf-serif main p,html.rcf-on.rcf-serif main li,html.rcf-on.rcf-serif .hero-sub{font-family:"Iowan Old Style","Source Serif 4",Georgia,"Noto Serif",serif}' +
    /* paragraph focus */
    'html.rcf-on.rcf-ruler .rcf-dim{opacity:.32;transition:opacity .25s ease}' +
    'html.rcf-on.rcf-ruler .rcf-dim:hover{opacity:.7}' +
    /* bar */
    '.rcf-bar{display:none;position:fixed;z-index:9995;top:0;left:0;right:0;background:var(--white,#fff);color:var(--text,#1e2a38);border-bottom:1px solid var(--border,#d8dee8);font-family:Inter,system-ui,sans-serif}' +
    'html.rcf-on .rcf-bar{display:block}' +
    '.rcf-row{display:flex;align-items:center;gap:12px;height:60px;padding:0 16px;max-width:1100px;margin:0 auto;box-sizing:border-box}' +
    '.rcf-btn{flex-shrink:0;min-width:44px;height:44px;border-radius:22px;border:1px solid var(--border,#d8dee8);background:transparent;color:inherit;display:inline-flex;align-items:center;justify-content:center;gap:6px;font:600 15px/1 Inter,system-ui,sans-serif;cursor:pointer;padding:0 12px}' +
    '.rcf-btn[aria-expanded="true"]{border-color:#1A6B72;background:rgba(26,107,114,.1)}' +
    '.rcf-where{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}' +
    '.rcf-mod{font-size:11.5px;letter-spacing:.05em;text-transform:uppercase;opacity:.72;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
    '.rcf-sec{font-size:15px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
    '.rcf-left{font-size:13px;opacity:.75;white-space:nowrap}' +
    '@media (max-width:560px){.rcf-left{display:none}.rcf-row{gap:8px;padding:0 10px}}' +
    '.rcf-prog{height:3px;background:var(--border,#d8dee8)}.rcf-prog > i{display:block;height:3px;width:0;background:#1A6B72;transition:width .15s linear}' +
    'html[data-theme="dark"] .rcf-prog > i{background:#7FC4CA}' +
    /* settings panel */
    '.rcf-panel{display:none;position:absolute;right:12px;top:66px;width:min(320px,calc(100vw - 24px));box-sizing:border-box;padding:16px;border-radius:14px;background:var(--white,#fff);color:var(--text,#1e2a38);border:1px solid var(--border,#d8dee8);box-shadow:0 14px 36px rgba(15,30,46,.22)}' +
    '.rcf-panel.rcf-open{display:block}' +
    '.rcf-lab{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;opacity:.7;margin:0 0 8px}' +
    '.rcf-grp{display:flex;gap:8px;margin:0 0 16px}.rcf-grp:last-child{margin-bottom:0}' +
    '.rcf-opt{flex:1;min-height:44px;border-radius:10px;border:1px solid var(--border,#d8dee8);background:transparent;color:inherit;font:600 14px/1.2 Inter,system-ui,sans-serif;cursor:pointer;padding:6px 8px}' +
    '.rcf-opt[aria-pressed="true"]{border-color:#1A6B72;background:rgba(26,107,114,.12)}' +
    'html[data-theme="dark"] .rcf-opt[aria-pressed="true"],html[data-theme="dark"] .rcf-btn[aria-expanded="true"]{border-color:#7FC4CA;background:rgba(127,196,202,.14)}' +
    '.rcf-hint{font-size:12.5px;line-height:1.45;opacity:.72;margin:-8px 0 16px}' +
    /* keep Highlights & Notes reachable, lower down once the other floating buttons are gone */
    'html.rcf-on .rcn-fab{bottom:24px!important;z-index:9996!important}' +
    '.rcf-fab{display:none;position:fixed;left:24px;bottom:136px;z-index:9997;width:44px;height:44px;border-radius:50%;border:0;background:#1A6B72;color:#fff;align-items:center;justify-content:center;box-shadow:0 4px 16px rgba(0,0,0,.25);cursor:pointer}' +
    '@media (max-width:1023px){.rcf-fab{display:flex}}html.rcf-on .rcf-fab{display:none!important}' +
    '.rcf-fab:focus-visible{outline:2px solid #C55A11;outline-offset:2px}' +
    '@media print{.rcf-bar,.rcf-enter,.rcf-fab{display:none!important}}';

  var st = el('style'); st.id = 'rcf-css'; st.textContent = CSS; document.head.appendChild(st);

  /* ── Entry button: a "Focus" pill in the sticky section bar (beside Search), so a reader can switch from
     anywhere in the module; the breadcrumb bar when a page has no section bar ───────────────────────── */
  var enter = el('button', 'rcf-enter', svg(ICON.focus) + '<span>Focus</span>');
  enter.type = 'button';
  enter.title = 'Focus mode (F)';
  enter.setAttribute('aria-label', 'Focus mode: hide everything but the text');
  enter.addEventListener('click', function () { setOn(true); });
  var pillBars = [].slice.call(document.querySelectorAll('.nav-strip .nav-pills')), bar0 = document.querySelector('.nc-bar');
  var ownNav = document.querySelector('nav.algo-nav, nav.toc, nav.md-toc');   // older guides: their own section bar
  if (pillBars.length) {
    pillBars.forEach(function (pills, i) {   // guides with separate Patient / Clinician pages have one section bar each
      var b = i ? enter.cloneNode(true) : enter;
      if (i) b.addEventListener('click', function () { setOn(true); });
      b.className = 'nav-pill rcf-enter rcf-pill';
      var srch = pills.querySelector('.rcm-srch-pill');
      pills.insertBefore(b, srch ? srch.nextSibling : pills.firstChild);
    });
  } else if (ownNav) {
    enter.classList.add('rcf-pill');
    ownNav.appendChild(enter);
  } else if (bar0) {
    var spacer = bar0.querySelector('.nc-spacer');
    if (spacer && spacer.nextSibling) bar0.insertBefore(enter, spacer.nextSibling); else bar0.appendChild(enter);
  } else {
    MAIN.insertBefore(enter, MAIN.firstChild);
  }

  /* Guides: the section bar sits under the Patients / Clinicians tabs once you scroll, so the pill is only reachable at
     the top. Give guides two more ways in: a Focus button on the side rail (wide screens) and a small round button in
     the left floating stack on phones and tablets. */
  var IS_GUIDE = /\/guides\//.test(location.pathname);
  function addRailButton() {
    var rail = document.querySelector('.rcm-rail');
    if (!rail || rail.querySelector('.rcf-rail')) return !!rail;
    var b = el('button', 'rcm-rail-btn rcf-rail', svg(ICON.focus) + '<span class="rcm-rail-tip">Focus mode</span>');
    b.type = 'button';
    b.setAttribute('aria-label', 'Focus mode');
    b.addEventListener('click', function (e) { e.stopPropagation(); setOn(true); });   // not a rail tab: keep guide-rail.js out of it
    rail.appendChild(b);
    return true;
  }
  if (IS_GUIDE) {
    if (!addRailButton()) window.addEventListener('load', addRailButton);
    var fab = el('button', 'rcf-fab no-print', svg(ICON.focus));
    fab.type = 'button'; fab.title = 'Focus mode'; fab.setAttribute('aria-label', 'Focus mode');
    fab.addEventListener('click', function () { setOn(true); });
    if (document.querySelector('.dl-fab')) fab.style.bottom = '192px';
    document.body.appendChild(fab);
  }

  /* ── Focus bar ───────────────────────────────────────────────────────── */
  var heroTag = txt(document.querySelector('.hero-tag'));
  var title = txt(document.querySelector('.hero h1')) || document.title;
  var bar = el('div', 'rcf-bar');
  bar.setAttribute('role', 'region');
  bar.setAttribute('aria-label', 'Focus mode');
  bar.innerHTML =
    '<div class="rcf-row">' +
      '<button type="button" class="rcf-btn rcf-x" aria-label="Exit focus mode (Esc)" title="Exit focus mode (Esc)">' + svg(ICON.close) + '</button>' +
      '<div class="rcf-where"><div class="rcf-mod"></div><div class="rcf-sec" aria-live="polite"></div></div>' +
      '<span class="rcf-left"></span>' +
      '<button type="button" class="rcf-btn rcf-aa" aria-expanded="false" aria-controls="rcf-panel" aria-label="Reading settings">Aa</button>' +
    '</div>' +
    '<div class="rcf-prog" aria-hidden="true"><i></i></div>' +
    '<div class="rcf-panel" id="rcf-panel" role="dialog" aria-label="Reading settings">' +
      '<p class="rcf-lab">Text size</p><div class="rcf-grp" data-k="size"></div>' +
      '<p class="rcf-lab">Font</p><div class="rcf-grp" data-k="serif">' +
        '<button type="button" class="rcf-opt" data-v="0">Sans</button>' +
        '<button type="button" class="rcf-opt" data-v="1" style="font-family:Georgia,serif">Serif</button></div>' +
      '<p class="rcf-lab">Paragraph focus</p><div class="rcf-grp" data-k="ruler">' +
        '<button type="button" class="rcf-opt" data-v="1">On</button>' +
        '<button type="button" class="rcf-opt" data-v="0">Off</button></div>' +
      '<p class="rcf-hint">Dims everything except the block you are reading, at the upper third of the screen.</p>' +
      '<div class="rcf-langwrap"><p class="rcf-lab">Language</p><div class="rcf-grp rcf-langs"></div></div>' +
      '<div class="rcf-themewrap"><p class="rcf-lab">Appearance</p><div class="rcf-grp"><button type="button" class="rcf-opt rcf-theme"></button></div></div>' +
    '</div>';
  bar.querySelector('.rcf-mod').textContent = (heroTag ? heroTag + ' · ' : '') + title;
  var sizeGrp = bar.querySelector('[data-k="size"]');
  SIZES.forEach(function (s, i) {
    var b = el('button', 'rcf-opt', 'A');
    b.type = 'button'; b.setAttribute('data-v', s.id); b.setAttribute('aria-label', s.name + ' text');
    b.style.fontSize = (13 + i * 3) + 'px';
    sizeGrp.appendChild(b);
  });
  document.body.appendChild(bar);

  var panel = bar.querySelector('.rcf-panel'), aa = bar.querySelector('.rcf-aa');
  var LANGS = [['en', 'English'], ['tl', 'Tagalog'], ['ceb', 'Cebuano'], ['kap', 'Kapampangan']].filter(function (l) { return document.getElementById('glb-' + l[0]); });
  var langGrp = bar.querySelector('.rcf-langs');
  if (LANGS.length > 1) {
    LANGS.forEach(function (l) {
      var b = el('button', 'rcf-opt rcf-lang', l[0].toUpperCase());
      b.type = 'button'; b.setAttribute('data-lang-to', l[0]); b.setAttribute('aria-label', l[1]); b.title = l[1];
      langGrp.appendChild(b);
    });
  } else bar.querySelector('.rcf-langwrap').style.display = 'none';
  function refreshTitles() {
    title = txt(document.querySelector('.hero h1')) || document.title;
    heroTag = txt(document.querySelector('.hero-tag'));
    bar.querySelector('.rcf-mod').textContent = (heroTag ? heroTag + ' · ' : '') + title;
    secEl.textContent = '';
  }
  var secEl = bar.querySelector('.rcf-sec'), leftEl = bar.querySelector('.rcf-left'), progEl = bar.querySelector('.rcf-prog > i');
  var themeBtn = bar.querySelector('.rcf-theme');
  if (!window.rcTheme) bar.querySelector('.rcf-themewrap').style.display = 'none';

  function openPanel(open) {
    panel.classList.toggle('rcf-open', open);
    aa.setAttribute('aria-expanded', open ? 'true' : 'false');
  }
  aa.addEventListener('click', function () { openPanel(!panel.classList.contains('rcf-open')); });
  bar.querySelector('.rcf-x').addEventListener('click', function () { setOn(false); });
  document.addEventListener('click', function (e) {
    if (panel.classList.contains('rcf-open') && !bar.contains(e.target)) openPanel(false);
  });
  panel.addEventListener('click', function (e) {
    var b = e.target.closest('.rcf-opt');
    if (!b) return;
    if (b === themeBtn) { try { window.rcTheme.cycle(); } catch (x) {} paintPanel(); return; }
    if (b.hasAttribute('data-lang-to')) {   // the guide's own language buttons do the switching (and remember it)
      var g = document.getElementById('glb-' + b.getAttribute('data-lang-to'));
      if (g) g.click();
      setTimeout(function () { refreshTitles(); paintPanel(); onScroll(); }, 30);
      return;
    }
    var k = b.parentNode.getAttribute('data-k'), v = b.getAttribute('data-v');
    if (k === 'size') prefs.size = v;
    else if (k === 'serif') prefs.serif = v === '1';
    else if (k === 'ruler') prefs.ruler = v === '1';
    savePrefs(); applyPrefs(); paintPanel(); onScroll();
  });

  var THEME_NAMES = { auto: 'Auto', light: 'Light', dim: 'Dim', dark: 'Dark', epaper: 'E-paper' };
  function paintPanel() {
    [].forEach.call(panel.querySelectorAll('.rcf-grp[data-k]'), function (g) {
      var k = g.getAttribute('data-k');
      var cur = k === 'size' ? prefs.size : (prefs[k] ? '1' : '0');
      [].forEach.call(g.children, function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-v') === cur ? 'true' : 'false'); });
    });
    [].forEach.call(panel.querySelectorAll('.rcf-lang'), function (b) {
      var g = document.getElementById('glb-' + b.getAttribute('data-lang-to'));
      b.setAttribute('aria-pressed', g && g.classList.contains('active') ? 'true' : 'false');
    });
    if (window.rcTheme) {
      var m = window.rcTheme.get();
      themeBtn.textContent = 'Theme: ' + (THEME_NAMES[m] || m) + ' (tap to change)';
    }
  }
  function applyPrefs() {
    d.classList.remove('rcf-s', 'rcf-m', 'rcf-l');
    d.classList.add('rcf-' + prefs.size);
    d.classList.toggle('rcf-serif', prefs.serif);
    d.classList.toggle('rcf-ruler', prefs.ruler);
    if (!prefs.ruler) clearDim();
  }

  /* ── Section, progress, minutes left, paragraph focus ────────────────── */
  var sections = [], blocks = [], totalWords = 0;
  function collect() {   // re-read on entry and after a Patients / Clinicians switch (older guides show one view at a time)
    var rs = roots();
    sections = []; blocks.forEach(function (b) { b.classList.remove('rcf-dim'); }); blocks = [];
    rs.forEach(function (r) {
      var n = sections.length;
      if (r.tagName === 'SECTION') sections.push(r);
      [].forEach.call(r.querySelectorAll('section'), function (s) { sections.push(s); });
      if (sections.length === n) {   // older guides that use <div id="..."> blocks instead of <section>
        [].forEach.call(r.querySelectorAll(':scope > [id]'), function (s) { if (s.tagName !== 'SCRIPT') sections.push(s); });
      }
    });
    sections.forEach(function (s) { [].forEach.call(s.children, function (c) { if (c.tagName !== 'SCRIPT' && c.tagName !== 'STYLE') blocks.push(c); }); });
    totalWords = rs.reduce(function (n, r) { return n + (r.innerText || r.textContent).split(/\s+/).length; }, 0);
  }
  collect();
  function countWords() { collect(); return totalWords; }
  var active = null;

  function clearDim() { blocks.forEach(function (b) { b.classList.remove('rcf-dim'); }); active = null; }
  function secName(s) {
    var tag = s.querySelector('.section-tag'), h = s.querySelector('h2');
    return txt(h) || txt(tag);
  }
  var ticking = false;
  function onScroll() {
    if (ticking || !d.classList.contains('rcf-on')) return;
    ticking = true;
    requestAnimationFrame(function () {
      ticking = false;
      var vh = window.innerHeight, line = vh * 0.36;
      var rs = roots(), a = rs[0].getBoundingClientRect(), z = rs[rs.length - 1].getBoundingClientRect();
      var r = { top: a.top, height: z.bottom - a.top };
      var span = r.height - vh * 0.5;
      var p = span > 0 ? Math.min(1, Math.max(0, (line - r.top) / span)) : 1;
      progEl.style.width = (p * 100).toFixed(1) + '%';
      var mins = Math.ceil(totalWords * (1 - p) / WPM);
      leftEl.textContent = p >= 0.995 ? 'Done' : (mins <= 1 ? 'About 1 min left' : 'About ' + mins + ' min left');
      var cur = null;
      for (var i = 0; i < sections.length; i++) {
        var sr = sections[i].getBoundingClientRect();
        if (!sr.height) continue;                     // a section of the other audience view (guides) is not on screen
        if (sr.top <= line) cur = sections[i]; else break;
      }
      var name = cur ? secName(cur) : title;
      if (secEl.textContent !== name) secEl.textContent = name;
      if (!prefs.ruler) return;
      var pick = null;
      for (var j = 0; j < blocks.length; j++) {
        var br = blocks[j].getBoundingClientRect();
        if (!br.height) continue;
        if (br.top <= line && br.bottom > line) { pick = blocks[j]; break; }
        if (br.top > line) { pick = pick || blocks[j]; break; }
        pick = blocks[j];
      }
      if (pick === active) return;
      active = pick;
      blocks.forEach(function (b) { b.classList.toggle('rcf-dim', b !== pick); });
    });
  }
  document.addEventListener('click', function (e) {   // Patients / Clinicians switch: the reading area changes
    if (e.target.closest && e.target.closest('.audience-tabs, .guide-toggle-bar, .mode-toggle')) {
      setTimeout(function () { if (d.classList.contains('rcf-on')) { collect(); active = null; onScroll(); } }, 60);
    }
  });
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);

  /* ── On / off ────────────────────────────────────────────────────────── */
  function setOn(on, quiet) {
    var anchor = null, offset = 0;
    if (!quiet) {   // keep the reader at the same place in the text across the layout change
      var line = window.innerHeight * 0.36;
      for (var i = 0; i < blocks.length; i++) {
        var br = blocks[i].getBoundingClientRect();
        if (br.bottom > line) { anchor = blocks[i]; offset = br.top; break; }
      }
    }
    d.classList.toggle('rcf-on', on);
    ss(on);
    openPanel(false);
    if (on) { totalWords = countWords(); applyPrefs(); paintPanel(); }
    else clearDim();
    if (anchor) window.scrollTo(0, window.scrollY + anchor.getBoundingClientRect().top - offset);
    if (on) { onScroll(); if (!quiet) bar.querySelector('.rcf-x').focus({ preventScroll: true }); }
    else if (!quiet) enter.focus({ preventScroll: true });
  }

  document.addEventListener('keydown', function (e) {
    if (e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target, tag = t && t.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (t && t.isContentEditable)) return;
    // only when the reader is in the page itself or our bar, never while a drawer, dialog or player has focus
    var inPage = !t || t === document.body || t === d || bar.contains(t) || (inRoots(t) && !t.closest('button,a,[role="dialog"]'));
    if (!inPage) return;
    var on = d.classList.contains('rcf-on');
    if (e.key === 'Escape' && on) {
      if (panel.classList.contains('rcf-open')) openPanel(false); else setOn(false);
    } else if ((e.key === 'f' || e.key === 'F') && !e.shiftKey) {
      setOn(!on);
    }
  });

  if (ss() === '1') setOn(true, true);
})();
