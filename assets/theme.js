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
 * now cycles Auto → Light → Dim → Dark → E-paper. The legacy 'wgmr-dark' key is kept in
 * sync so older per-page scripts agree with the resolved theme.
 * Never move the bootstrap to the bottom of the page (flash + CLS).
 */
(function () {
  'use strict';
  var KEY = 'wgmr-theme-mode';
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
  function closeAppearance() {
    if (!appearancePanel) return;
    appearancePanel.hidden = true;
    if (appearanceTrigger) appearanceTrigger.setAttribute('aria-expanded', 'false');
  }
  function openAppearance(b) {
    if (!appearancePanel) {
      var style = document.createElement('style');
      style.textContent = '#rc-appearance{position:fixed;z-index:2147483001;box-sizing:border-box;width:282px;max-width:calc(100vw - 24px);padding:16px;border:1px solid #718096;border-radius:16px;background:#fff;color:#182536;box-shadow:0 8px 32px #0003;font:500 14px/1.5 Inter,system-ui,sans-serif}html[data-theme="dark"] #rc-appearance{background:#172333;color:#f1f5f9}#rc-appearance[hidden]{display:none}#rc-appearance button{min-width:44px;min-height:44px;border:1px solid #718096;border-radius:8px;background:transparent;color:inherit;font:inherit;cursor:pointer}#rc-appearance button[aria-pressed="true"]{background:#145c63;color:#fff;border-color:#145c63}#rc-appearance button:focus-visible{outline:3px solid #d88b19;outline-offset:2px}#rc-appearance .rc-size-row{display:flex;gap:6px}#rc-appearance .rc-size-row button{flex:1}#rc-appearance small{display:block;font-size:10px}#rc-appearance p{margin:12px 0 8px;font-size:12px;font-weight:700;letter-spacing:.08em}#rc-appearance-theme{width:100%}@media print{#rc-appearance{display:none!important}}';
      document.head.appendChild(style);
      appearancePanel = document.createElement('div');
      appearancePanel.id = 'rc-appearance'; appearancePanel.hidden = true;
      appearancePanel.setAttribute('role', 'dialog'); appearancePanel.setAttribute('aria-label', 'Appearance');
      appearancePanel.innerHTML = '<button type="button" id="rc-appearance-theme"></button><p>TEXT SIZE · <span id="rc-text-current"></span></p><div class="rc-size-row">' + TEXT_STEPS.map(function(n,i){return '<button type="button" data-rc-size="'+n+'" aria-label="'+['Smaller text','Default text size','Larger text','Larger text'][i]+'" title="'+n+'%">'+['A−','A','A+','A+<small>130%</small>'][i]+'</button>';}).join('') + '</div>';
      document.body.appendChild(appearancePanel);
      appearancePanel.addEventListener('click', function(e) {
        var size = e.target.closest('[data-rc-size]');
        if (size) setTextSize(Number(size.getAttribute('data-rc-size')));
        if (e.target.closest('#rc-appearance-theme')) { cycle(); document.getElementById('rc-appearance-theme').textContent = 'Theme: ' + NAMES[getMode()] + ' →'; }
      });
    }
    var wasOpen = !appearancePanel.hidden && appearanceTrigger === b;
    closeAppearance(); if (wasOpen) return;
    appearanceTrigger = b; b.setAttribute('aria-expanded','true'); b.setAttribute('aria-controls','rc-appearance'); b.setAttribute('aria-haspopup','dialog');
    document.getElementById('rc-appearance-theme').textContent = 'Theme: ' + NAMES[getMode()] + ' →';
    paintTextSize(); appearancePanel.hidden = false;
    var rect = b.getBoundingClientRect();
    appearancePanel.style.left = Math.max(12, Math.min(rect.left, innerWidth - 294)) + 'px';
    appearancePanel.style.top = Math.max(12, Math.min(rect.top - appearancePanel.offsetHeight - 12, innerHeight - appearancePanel.offsetHeight - 12)) + 'px';
    appearancePanel.querySelector('button').focus();
  }
  document.addEventListener('click', function(e) { if (appearancePanel && !appearancePanel.contains(e.target) && !e.target.closest(TOGGLES)) closeAppearance(); });
  document.addEventListener('keydown', function(e) { if (e.key === 'Escape' && appearancePanel && !appearancePanel.hidden) { closeAppearance(); appearanceTrigger.focus(); } });
  window.addEventListener('storage', function(e) { if (e.key === TEXT_KEY || e.key === null) setTextSize(textSize()); });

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
    return MODES.indexOf(m) >= 0 ? m : 'auto';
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
    var s = document.querySelector('script[src*="/assets/theme."]');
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
      b.setAttribute('title', tip);
      b.setAttribute('aria-label', tip);
      b.classList.toggle('active', isDark(t));
      var svg = b.querySelector('svg');
      if (svg) svg.innerHTML = ICONS[m === 'auto' ? 'auto' : t];
      var span = b.querySelector('.float-tooltip,[id^="darkLabel"]');
      if (span) span.textContent = label;
      else if (!svg && b.textContent.trim().length < 24) b.textContent = label;
    }
    var panelTheme = document.getElementById('rc-appearance-theme');
    if (panelTheme) panelTheme.textContent = 'Theme: ' + NAMES[m] + ' →';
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
    ls('wgmr-dark', isDark(t) ? '1' : '0');
    ls('wgmr-dk', isDark(t) ? '1' : '0');
    updateUi(m, t);
    if (window.__rcLast && typeof window.rcRender === 'function') {
      try { window.rcRender(window.__rcLast); } catch (e) {}
    }
    try { document.dispatchEvent(new CustomEvent('rc-themechange', { detail: { mode: m, theme: t } })); } catch (e) {}
    return t;
  }

  var toastTimer;
  function toast(m, t) {
    var el = document.getElementById('rc-theme-toast');
    if (!el) {
      el = document.createElement('div');
      el.id = 'rc-theme-toast';
      el.setAttribute('role', 'status');
      el.setAttribute('aria-live', 'polite');
      el.style.cssText = 'position:fixed;left:50%;bottom:84px;transform:translateX(-50%);z-index:2147483000;' +
        'padding:10px 18px;border-radius:999px;font:600 14px/1.3 Inter,system-ui,sans-serif;' +
        'background:rgba(20,28,42,.94);color:#fff;box-shadow:0 6px 24px rgba(0,0,0,.25);' +
        'pointer-events:none;opacity:0;transition:opacity .2s;max-width:90vw;text-align:center';
      document.body.appendChild(el);
    }
    var why = m !== 'auto' ? '' : (systemDark() ? ' (your phone is in dark mode)' :
      t === 'light' ? ' (daytime)' : t === 'dim' ? ' (evening)' : ' (night)');
    el.textContent = 'Appearance: ' + NAMES[m] + (m === 'auto' ? ' — ' + NAMES[t] + ' now' + why : '');
    el.style.opacity = '1';
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.style.opacity = '0'; }, 2200);
  }

  function setMode(m) {
    if (MODES.indexOf(m) < 0) return;
    ls(KEY, m);
    var t = apply();
    toast(m, t);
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
  window.toggleDark = cycle;
  window.rcTheme = { get: getMode, set: setMode, cycle: cycle, resolve: function () { return resolve(getMode()); } };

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
  document.addEventListener('DOMContentLoaded', function () { window.toggleDark = cycle; apply(); });
  window.addEventListener('load', function () {
    window.toggleDark = cycle;
    updateUi(getMode(), resolve(getMode()));
    (window.requestIdleCallback || function (f) { setTimeout(f, 1500); })(prefetch);
  });
})();
