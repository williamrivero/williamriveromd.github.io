/* theme.js — Auto / Light / Dim / Dark / E-paper appearance for renalcarematters.com
 *
 * Source file. Pages load the fingerprinted copy (theme.<hash>.js) written by
 * patch_theme_modes.py, which also inlines the pre-paint bootstrap in <head>.
 *
 *   Light → no data-theme (or data-theme="light")
 *   Dim   → html[data-theme="dark"][data-shade="dim"]   (+ theme-dim.<hash>.css)
 *   Dark  → html[data-theme="dark"]
 *   E-paper → html[data-shade="epaper"], light base (+ theme-epaper.<hash>.css); manual only, Auto never picks it
 *   Auto  → system dark setting wins; otherwise by local time of day:
 *           Light 06:00–17:59 · Dim 18:00–21:59 · Dark 22:00–05:59
 *
 * The existing dark toggle button on every page (#darkToggle and variants)
 * opens the shared Theme / View / Text size panel. The legacy 'wgmr-dark' key is kept in
 * sync so older per-page scripts agree with the resolved theme.
 * Never move the bootstrap to the bottom of the page (flash + CLS).
 */
(function () {
  'use strict';
  var KEY = 'wgmr-finder-theme-mode';
  var MODES = ['auto', 'light', 'dim', 'dark', 'epaper'];
  var NAMES = { auto: 'Auto', light: 'Light', dim: 'Dim', dark: 'Dark', epaper: 'E-paper' };
  var TOGGLES = '#darkToggle,#darkToggleF,#darkToggle2,#floatDarkBtn,#dark-toggle,[onclick*="toggleDark"]';
  var d = document.documentElement;


  var TEXT_KEY = 'rcm-text-size', TEXT_STEPS = [90, 100, 115, 130];
  function textSize() { var n = Number(ls(TEXT_KEY)); return TEXT_STEPS.indexOf(n) >= 0 ? n : 100; }
  function setTextSize(n) {
    if (TEXT_STEPS.indexOf(n) < 0) return;
    ls(TEXT_KEY, String(n));
    d.style.setProperty('--rc-text-scale', n / 100);
    d.setAttribute('data-text-size', n);
    paintTextSize();
    document.dispatchEvent(new CustomEvent('rc-textsizechange', {detail: n}));
  }
  window.rcTextSize = {get: textSize, set: setTextSize};
  function paintTextSize() {
    document.querySelectorAll('[data-rc-size]').forEach(function (b) {
      b.setAttribute('aria-pressed', Number(b.getAttribute('data-rc-size')) === textSize() ? 'true' : 'false');
    });
    var current = document.getElementById('rc-text-current');
    if (current) current.textContent = textSize() + '%';
  }
  var appearancePanel, appearanceTrigger;
  var VIEW_TOGGLES = '#desktopToggle,#desktopToggleF,[onclick="toggleDesktop()"]';
  // Keep legacy nodes for page-specific handlers; remove their separate visual control before paint.
  var menuStyle = document.createElement('style');
  menuStyle.textContent = 'html body #desktopToggle,html body #desktopToggleF,html body [onclick="toggleDesktop()"],html body .float-controls-left{display:none!important}html body>.guide-toggle-bar:has(#desktopToggle):not(:has(#tab-pt,#tab-md)){display:none!important}html body:has(#desktopToggle,#desktopToggleF,[onclick="toggleDesktop()"]) .print-btn{bottom:24px!important}html body:has(#desktopToggle,#desktopToggleF,[onclick="toggleDesktop()"]) .dl-fab{bottom:80px!important}#rc-appearance{position:fixed;z-index:2147483001;box-sizing:border-box;width:304px;max-width:calc(100vw - 24px);max-height:calc(100dvh - 24px);overflow:auto;padding:12px;border:1px solid #7a879b;border-radius:14px;background:#fff;color:#182536;box-shadow:0 8px 32px #0003;font:500 14px/1.5 Inter,system-ui,sans-serif}html[data-theme~="dark"] #rc-appearance{background:#172333;color:#f1f5f9;border-color:#8a96a8}#rc-appearance[hidden],#rc-appearance [hidden]{display:none!important}#rc-appearance button{box-sizing:border-box;min-width:44px;min-height:44px;padding:4px;border:1px solid #7a879b;border-radius:8px;background:transparent;color:inherit;font:inherit;cursor:pointer}#rc-appearance button[aria-checked="true"],#rc-appearance button[aria-pressed="true"]{background:#145c63;color:#fff;border-color:#145c63}#rc-appearance button:focus-visible{outline:3px solid #d88b19;outline-offset:2px}#rc-appearance .rc-segments{display:flex;gap:3px}#rc-appearance .rc-segments button{flex:1;font-size:11.5px;white-space:nowrap}#rc-appearance .rc-size-row{display:flex;gap:6px}#rc-appearance .rc-size-row button{flex:1}#rc-appearance small{display:block;font-size:10px}#rc-appearance p{margin:12px 0 8px;font-size:12px;font-weight:700;letter-spacing:.08em}#rc-appearance .rc-heading{display:flex;align-items:center;justify-content:space-between}html.ca-standalone #rc-appearance-view,html.dd-standalone #rc-appearance-view,html.sch-app #rc-appearance-view,html.pa-standalone #rc-appearance-view,html.at-standalone #rc-appearance-view{display:none!important}html[data-shade="epaper"] #rc-appearance{box-shadow:none;border-color:#555}@media(max-width:360px){#rc-appearance [data-rc-theme="epaper"]{font-size:11px}}@media(max-width:640px){html.rcm-fw-hide #rc-appearance,body.rcm-tts-on.rcm-tts-playing #rc-appearance{visibility:hidden;pointer-events:none}}@media print{#rc-appearance{display:none!important}}';
  document.head.appendChild(menuStyle);
  function closeAppearance(refocus) {
    if (!appearancePanel || appearancePanel.hidden) return;
    appearancePanel.hidden = true;
    if (appearanceTrigger) {
      appearanceTrigger.setAttribute('aria-expanded', 'false');
      if (refocus && appearanceTrigger.isConnected) appearanceTrigger.focus({preventScroll:true});
    }
  }
  function viewSupported() {
    return !!document.querySelector(VIEW_TOGGLES) && !((window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true);
  }
  function paintAppearance() {
    if (!appearancePanel) return;
    appearancePanel.querySelectorAll('[data-rc-theme]').forEach(function(b) {
      var on = b.getAttribute('data-rc-theme') === getMode();
      b.setAttribute('aria-checked', String(on)); b.tabIndex = on ? 0 : -1;
    });
    document.getElementById('rc-appearance-view').hidden = !viewSupported();
    appearancePanel.querySelectorAll('[data-rc-view]').forEach(function(b) {
      var on = (d.getAttribute('data-view') === 'desktop' ? 'desktop' : 'mobile') === b.getAttribute('data-rc-view');
      b.setAttribute('aria-checked', String(on)); b.tabIndex = on ? 0 : -1;
    });
    paintTextSize();
  }
  function positionAppearance() {
    if (!appearancePanel || appearancePanel.hidden) return;
    var rect = appearanceTrigger.getBoundingClientRect();
    var ceiling = innerHeight - 12;
    var player = document.querySelector('.rcm-tts-bar:not([hidden])');
    if (player) ceiling = Math.min(ceiling, player.getBoundingClientRect().top - 12);
    appearancePanel.style.maxHeight = Math.max(44, ceiling - 12) + 'px';
    appearancePanel.style.left = Math.max(12, Math.min(rect.left, innerWidth - appearancePanel.offsetWidth - 12)) + 'px';
    appearancePanel.style.top = Math.max(12, Math.min(rect.top - appearancePanel.offsetHeight - 12, ceiling - appearancePanel.offsetHeight)) + 'px';
  }
  function openAppearance(b) {
    b = b || document.querySelector(TOGGLES);
    if (!b) return;
    if (!appearancePanel) {
      appearancePanel = document.createElement('div');
      appearancePanel.id = 'rc-appearance'; appearancePanel.hidden = true;
      appearancePanel.setAttribute('role', 'dialog'); appearancePanel.setAttribute('aria-label', 'Appearance');
      appearancePanel.innerHTML = '<div class="rc-heading"><strong>Appearance</strong><button type="button" data-rc-close aria-label="Close appearance">×</button></div><p id="rc-theme-label">THEME</p><div class="rc-segments" role="radiogroup" aria-labelledby="rc-theme-label">' + MODES.map(function(m){return '<button type="button" role="radio" data-rc-theme="'+m+'">'+NAMES[m]+'</button>';}).join('') + '</div><div id="rc-appearance-view"><p id="rc-view-label">VIEW</p><div class="rc-segments" role="radiogroup" aria-labelledby="rc-view-label"><button type="button" role="radio" data-rc-view="mobile" aria-label="Phone layout" title="Phone layout">Phone layout</button><button type="button" role="radio" data-rc-view="desktop" aria-label="Full layout" title="Full layout">Full layout</button></div></div><p>TEXT SIZE · <span id="rc-text-current"></span></p><div class="rc-size-row">' + TEXT_STEPS.map(function(n,i){return '<button type="button" data-rc-size="'+n+'" aria-label="'+['Smaller text','Default text size','Larger text','Largest text'][i]+'" title="'+n+'%">'+['A−','A','A+','A+<small>130%</small>'][i]+'</button>';}).join('') + '</div>';
      document.body.appendChild(appearancePanel);
      appearancePanel.addEventListener('click', function(e) {
        var size = e.target.closest('[data-rc-size]'), theme = e.target.closest('[data-rc-theme]'), view = e.target.closest('[data-rc-view]');
        if (size) { setTextSize(Number(size.getAttribute('data-rc-size'))); positionAppearance(); }
        if (theme) { setMode(theme.getAttribute('data-rc-theme')); paintAppearance(); positionAppearance(); }
        if (view && viewSupported()) {
          var on = view.getAttribute('data-rc-view') === 'desktop';
          if (on !== (d.getAttribute('data-view') === 'desktop')) document.querySelector(VIEW_TOGGLES).click();
          closeAppearance(true);
        }
        if (e.target.closest('[data-rc-close]')) closeAppearance(true);
      });
      appearancePanel.addEventListener('keydown', function(e) {
        var group = e.target.closest('[role="radiogroup"]');
        if (group && /^(ArrowRight|ArrowDown|ArrowLeft|ArrowUp|Home|End)$/.test(e.key)) {
          e.preventDefault();
          var buttons = Array.from(group.querySelectorAll('[role="radio"]')), i = buttons.indexOf(e.target);
          i = e.key === 'Home' ? 0 : e.key === 'End' ? buttons.length - 1 : (i + (/Right|Down/.test(e.key) ? 1 : -1) + buttons.length) % buttons.length;
          buttons[i].focus(); buttons[i].click();
        }
      });
    }
    var wasOpen = !appearancePanel.hidden && appearanceTrigger === b;
    closeAppearance(); if (wasOpen) return;
    appearanceTrigger = b; b.setAttribute('aria-expanded','true'); b.setAttribute('aria-controls','rc-appearance'); b.setAttribute('aria-haspopup','dialog');
    hideThemeToast();
    paintAppearance(); appearancePanel.hidden = false; positionAppearance();
    appearancePanel.querySelector('[data-rc-theme][aria-checked="true"]').focus({preventScroll:true});
  }
  document.addEventListener('pointerdown', function(e) { if (appearancePanel && !appearancePanel.contains(e.target) && !(appearanceTrigger && appearanceTrigger.contains(e.target))) closeAppearance(true); });
  document.addEventListener('focusin', function(e) { if (appearancePanel && !appearancePanel.hidden && !appearancePanel.contains(e.target) && e.target !== appearanceTrigger) closeAppearance(); });
  document.addEventListener('keydown', function(e) { if (e.key === 'Escape' && appearancePanel && !appearancePanel.hidden) { e.preventDefault(); closeAppearance(true); } });
  window.addEventListener('resize', positionAppearance);
  window.addEventListener('storage', function(e) { if (e.key === TEXT_KEY || e.key === null) setTextSize(textSize()); paintAppearance(); });

  var ICONS = {
    light: '<circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/>',
    dim: '<circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor" stroke="none" opacity=".55"/>',
    dark: '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/>',
    epaper: '<rect x="5" y="2.5" width="14" height="19" rx="2"/><line x1="8.5" y1="7.5" x2="15.5" y2="7.5"/><line x1="8.5" y1="11" x2="15.5" y2="11"/><line x1="8.5" y1="14.5" x2="13" y2="14.5"/>',
    auto: '<circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor" stroke="none" opacity=".25"/><path d="M9 16l3-8 3 8M10.1 13.4h3.8"/>'
  };

  function ls(k, v) {
    try {
      if (v === undefined) return localStorage.getItem(k);
      localStorage.setItem(k, v);
    } catch (e) { return null; }
  }
  function getMode() {
    var m = ls(KEY);
    return MODES.indexOf(m) >= 0 ? m : 'light';
  }
  function systemDark() {
    try { return window.matchMedia('(prefers-color-scheme: dark)').matches; } catch (e) { return false; }
  }
  function byClock() {
    var h = new Date().getHours();
    return h >= 6 && h < 18 ? 'light' : (h >= 18 && h < 22 ? 'dim' : 'dark');
  }
  function resolve(m) {
    if (m !== 'auto') return m;
    return systemDark() ? 'dark' : byClock();
  }

  // Insert the Dim / E-paper stylesheet at ONE fixed spot, the same place the
  // pre-paint bootstrap writes it (right after the rc-theme-boot <script>, just
  // before the theme.<hash>.js tag), so a tap and a reload give the same cascade.
  function anchor() {
    var s = document.querySelector('script[src*="/assets/finder-theme."]');
    return s && s.parentNode ? s : null;
  }
  function ensureCss(id, href) {
    if (!href) return;
    var l = document.getElementById(id), a = anchor();
    if (l) {
      // Moved into place if an older copy of this script appended it elsewhere.
      if (a && l.nextElementSibling !== a && !(l.nextElementSibling && /^rc-(dim|epaper)-css$/.test(l.nextElementSibling.id))) a.parentNode.insertBefore(l, a);
      return;
    }
    l = document.createElement('link');
    l.id = id;
    l.rel = 'stylesheet';
    l.href = href;
    if (a) a.parentNode.insertBefore(l, a); else document.head.appendChild(l);
  }
  function ensureDimCss() { ensureCss('rc-dim-css', window.__RC_DIM_CSS); }
  function ensureEpaperCss() { ensureCss('rc-epaper-css', window.__RC_EPAPER_CSS); }
  // Fetch the Dim / E-paper files in the background so the first tap is instant.
  function prefetch() {
    var urls = [window.__RC_DIM_CSS, window.__RC_EPAPER_CSS];
    for (var i = 0; i < urls.length; i++) {
      var u = urls[i];
      if (!u || document.querySelector('link[href="' + u + '"]')) continue;
      var l = document.createElement('link');
      l.rel = 'prefetch';
      l.as = 'style';
      l.href = u;
      document.head.appendChild(l);
    }
  }
  function isDark(t) { return t === 'dim' || t === 'dark'; }

  function inSync(t) {
    var dark = d.getAttribute('data-theme') === 'dark';
    var shade = d.getAttribute('data-shade') || '';
    var b = document.body;
    if (b && (b.classList.contains('dark-mode') !== isDark(t) || b.classList.contains('dark'))) return false;
    if (t === 'light') return !dark && !shade;
    if (t === 'epaper') return !dark && shade === 'epaper';
    return dark && (shade === 'dim') === (t === 'dim');
  }

  // Pages whose own CSS keys dark mode on body.dark-mode (Dosis, older pages)
  // follow the resolved theme too; body.dark is a dead legacy class.
  function syncBody(t) {
    var b = document.body;
    if (!b) return;
    var on = isDark(t);
    if (b.classList.contains('dark-mode') !== on) b.classList.toggle('dark-mode', on);
    if (b.classList.contains('dark')) b.classList.remove('dark');
  }

  function setAttrs(t, m) {
    if (!isDark(t)) {
      if (d.getAttribute('data-theme') === 'dark') d.setAttribute('data-theme', 'light');
      if (t === 'epaper') d.setAttribute('data-shade', 'epaper'); else d.removeAttribute('data-shade');
    } else {
      d.setAttribute('data-theme', 'dark');
      if (t === 'dim') d.setAttribute('data-shade', 'dim'); else d.removeAttribute('data-shade');
    }
    if (d.getAttribute('data-theme-mode') !== m) d.setAttribute('data-theme-mode', m);
    syncBody(t);
  }

  function updateUi(m, t) {
    var label = m === 'auto' ? 'Auto · ' + NAMES[t] : NAMES[m];
    var tip = 'Appearance: ' + label + '. Open appearance and text size settings.';
    var btns = document.querySelectorAll(TOGGLES);
    for (var i = 0; i < btns.length; i++) {
      var b = btns[i];
      b.setAttribute('aria-controls', 'rc-appearance');
      b.setAttribute('aria-expanded', String(appearanceTrigger === b && appearancePanel && !appearancePanel.hidden || false));
      b.setAttribute('aria-haspopup', 'dialog');
      b.setAttribute('title', tip);
      b.setAttribute('aria-label', tip);
      b.classList.toggle('active', isDark(t));
      var svg = b.querySelector('svg');
      if (svg) svg.innerHTML = ICONS[m === 'auto' ? 'auto' : t];
      var span = b.querySelector('.float-tooltip,[id^="darkLabel"]');
      if (span) span.textContent = label;
      else if (!svg && b.textContent.trim().length < 24) b.textContent = label;
    }
    paintAppearance();
    var lbls = document.querySelectorAll('#darkLabel');
    for (var j = 0; j < lbls.length; j++) lbls[j].textContent = label;
  }

  function apply() {
    var m = getMode(), t = resolve(m);
    if (t === 'dim') ensureDimCss();
    if (t === 'epaper') ensureEpaperCss();
    // Let page-specific dark handlers run their side effects (icons, charts,
    // body classes) — then enforce the resolved attributes on top.
    if (typeof window.applyDark === 'function') {
      try { window.applyDark(isDark(t)); } catch (e) {}
    }
    setAttrs(t, m);
    ls('wgmr-finder-dark', isDark(t) ? '1' : '0');
    ls('wgmr-finder-dk', isDark(t) ? '1' : '0');
    updateUi(m, t);
    if (window.__rcLast && typeof window.rcRender === 'function') {
      try { window.rcRender(window.__rcLast); } catch (e) {}
    }
    try { document.dispatchEvent(new CustomEvent('rc-themechange', { detail: { mode: m, theme: t } })); } catch (e) {}
    return t;
  }

  var toastTimer;
  function hideThemeToast() {
    clearTimeout(toastTimer);
    var el = document.getElementById('rc-theme-toast');
    if (el) { el.hidden = true; el.style.opacity = '0'; }
  }
  function toast(m, t) {
    var el = document.getElementById('rc-theme-toast');
    if (!el) {
      el = document.createElement('div');
      el.id = 'rc-theme-toast';
      el.setAttribute('role', 'status');
      el.setAttribute('aria-live', 'polite');
      el.style.cssText = 'position:fixed;left:50%;bottom:calc(var(--rc-dock-h,76px) + var(--rc-dock-offset,0px) + 8px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:2147483000;' +
        'padding:10px 18px;border-radius:999px;font:600 14px/1.3 Inter,system-ui,sans-serif;' +
        'background:rgba(20,28,42,.94);color:#fff;box-shadow:0 6px 24px rgba(0,0,0,.25);' +
        'pointer-events:none;opacity:0;transition:opacity .2s;max-width:90vw;text-align:center';
      document.body.appendChild(el);
    }
    var why = m !== 'auto' ? '' : (systemDark() ? ' (your phone is in dark mode)' :
      t === 'light' ? ' (daytime)' : t === 'dim' ? ' (evening)' : ' (night)');
    el.textContent = 'Appearance: ' + NAMES[m] + (m === 'auto' ? ' — ' + NAMES[t] + ' now' + why : '');
    el.hidden = false;
    el.style.opacity = '1';
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.style.opacity = '0'; }, 2200);
  }

  function setMode(m) {
    if (MODES.indexOf(m) < 0) return;
    ls(KEY, m);
    var t = apply();
    if (!appearancePanel || appearancePanel.hidden) toast(m, t);
  }
  function cycle() {
    var m = getMode();
    setMode(MODES[(MODES.indexOf(m) + 1) % MODES.length]);
  }

  // Intercept the legacy dark toggles before their inline onclick runs.
  document.addEventListener('click', function (e) {
    var b = e.target && e.target.closest && e.target.closest(TOGGLES);
    if (!b) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    e.stopPropagation();
    openAppearance(b);
  }, true);

  // Legacy entry points some pages call directly.
  window.toggleDark = openAppearance;
  window.rcTheme = { get: getMode, set: setMode, cycle: cycle, open: openAppearance, resolve: function () { return resolve(getMode()); } };

  // Re-assert if an older page script flips data-theme after load.
  try {
    new MutationObserver(function () {
      var t = resolve(getMode());
      if (!inSync(t)) setAttrs(t, getMode());
    }).observe(d, { attributes: true, attributeFilter: ['data-theme', 'data-shade'] });
  } catch (e) {}

  // Catch up whenever the page may be out of date: Auto following the clock or
  // the system setting, a choice made in another tab, or a page restored from
  // the back/forward cache after the choice changed elsewhere. Every mode.
  function refresh() {
    var size = textSize();
    if (d.getAttribute('data-text-size') !== String(size)) setTextSize(size);
    else paintTextSize();
    var m = getMode();
    if (!inSync(resolve(m)) || d.getAttribute('data-theme-mode') !== m) apply();
  }
  setInterval(function () { if (getMode() === 'auto') refresh(); }, 60000);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) refresh(); });
  window.addEventListener('pageshow', function (e) { if (e.persisted) refresh(); });
  window.addEventListener('focus', refresh);
  try {
    var mq = window.matchMedia('(prefers-color-scheme: dark)');
    (mq.addEventListener ? mq.addEventListener.bind(mq, 'change') : mq.addListener.bind(mq))(refresh);
  } catch (e) {}
  window.addEventListener('storage', function (e) { if (e.key === KEY || e.key === null) refresh(); });

  apply();
  document.addEventListener('DOMContentLoaded', function () { window.toggleDark = openAppearance; apply(); });
  window.addEventListener('load', function () {
    window.toggleDark = openAppearance;
    updateUi(getMode(), resolve(getMode()));
    // No background prefetch of Dim / E-paper (Dec 8 2026): Cloudflare answers uncached prefetch requests with 503
    // (console errors in PageSpeed) and every phone downloaded the 690 KB Dim file. They load when chosen.
  });
})();
