/*!
 * guide-rail.js — renalcarematters.com
 * Slim side rail for content guides (desktop + tablet, ≥ 1024px wide).
 *
 * A thin sticky icon rail on the right edge opens a slide-out drawer with tabs
 * built from what the guide already has:
 *   Abstract    ← the guide's full structured clinical abstract (<template class="clinical-abstract">),
 *                 falling back to the short hero Summary (.hero-abstract); Clinicians mode only
 *   Scorecard   ← cloned from the clinician Evidence Scorecard (.hero-cards .ov-card)
 *   Graphics    ← gallery of the guide's figures visible in the current mode;
 *                 a tap opens that figure in the image lightbox
 *   References  ← cloned from the References accordion (.ref-section .ref-acc)
 *   Glossary    ← cloned from the Glossary accordion (.glossary-section)
 *   Share       ← rendered by share-buttons.js (window.rcmShare.renderGrid)
 *   On this page ← Drug Index pages only (Dec 2 2026): the page's own section list (nav.dd-toc),
 *                 rebuilt on open; the current section is highlighted, a tap closes the drawer and jumps.
 *                 While the rail is on, the left .dd-toc column is hidden (drugdb.css does it pre-paint).
 *
 * While the rail is active (≥ 1024px), the end-of-guide References, Glossary and
 * "Share this guide" blocks are hidden; they stay in the page (search engines,
 * print, and phones < 1024px keep using them). In-page links that point into
 * the references or glossary (e.g. citation links to #ref-3) open the drawer
 * on the matching item instead.
 *
 * Language: cloned content keeps its data-lang spans, so the guide's setLang()
 * keeps translating it. Styles are injected here (scoped .rcm-rail / .rcm-drawer)
 * so patch_master_css.py never touches them. Hidden in print.
 * Installed on guides by patch_guide_rail.py (load after share-buttons.js).
 */
(function () {
  'use strict';
  if (window.__rcmRail) return;
  window.__rcmRail = true;

  var MQ = window.matchMedia ? window.matchMedia('(min-width: 1024px)') : { matches: true, addListener: function () {} };

  var I = {
    refs: '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/><path d="M9 7h7M9 11h5"/>',
    numbers: '<path d="M5 4v16M19 4v16M2 9h20M2 15h20"/>',
    gloss: '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    summ: '<rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M8 11h8M8 15h6"/>',
    gfx: '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.1-3.1a2 2 0 0 0-2.8 0L6 21"/>',
    score: '<path d="M3 3v18h18"/><path d="M8 17v-5M13 17V8M18 17v-9"/>',
    evid: '<path d="M18 4H6l6 8-6 8h12"/>',
    toc: '<path d="M9 6h12M9 12h12M9 18h12"/><path d="M4 6h.01M4 12h.01M4 18h.01"/>',
    share: '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/>',
    close: '<path d="M18 6 6 18M6 6l12 12"/>'
  };
  function svg(d) {
    return '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' + d + '</svg>';
  }

  function activeLang() {
    var vis = document.querySelector('[data-lang]:not(.lang-hidden)');
    return (vis && vis.getAttribute('data-lang')) || 'en';
  }
  function langSpans(map) {
    if (!document.querySelector('[data-lang="tl"]')) return map.en;
    var a = activeLang();
    return ['en', 'tl', 'ceb', 'kap'].map(function (l) {
      return '<span data-lang="' + l + '"' + (l === a ? '' : ' class="lang-hidden"') + '>' + map[l] + '</span>';
    }).join('');
  }

  var CSS = [
    '.rcm-rail{position:fixed;right:0;top:50%;transform:translateY(-50%);z-index:900;display:flex;flex-direction:column;gap:2px;padding:6px 0;background:var(--white,#fff);border:1px solid var(--border,#d8dee8);border-right:0;border-radius:12px 0 0 12px;box-shadow:-4px 4px 18px rgba(15,23,42,.10);}',
    '.rcm-rail-btn{position:relative;display:flex;align-items:center;justify-content:center;width:46px;height:46px;border:0;background:transparent;color:#1F3864;cursor:pointer;padding:0;}',
    '.rcm-rail-btn svg{width:20px;height:20px;}',
    '.rcm-rail-btn:hover,.rcm-rail-btn:focus-visible,.rcm-rail-btn.is-on{color:#1A6B72;background:rgba(26,107,114,.09);outline:none;}',
    '.rcm-rail-btn:focus-visible{box-shadow:inset 0 0 0 2px #1A6B72;}',
    '.rcm-rail-btn .rcm-rail-n{position:absolute;top:5px;right:4px;min-width:16px;height:16px;padding:0 4px;border-radius:8px;background:#1A6B72;color:#fff;font:700 9.5px/16px Inter,system-ui,sans-serif;text-align:center;}',
    '.rcm-rail-tip{position:absolute;right:calc(100% + 10px);top:50%;transform:translateY(-50%);background:#1e2a38;color:#fff;font:600 12px/1 Manrope,Inter,system-ui,sans-serif;padding:7px 10px;border-radius:6px;white-space:nowrap;pointer-events:none;opacity:0;transition:opacity .12s;}',
    '.rcm-rail-btn:hover .rcm-rail-tip,.rcm-rail-btn:focus-visible .rcm-rail-tip{opacity:1;}',
    '.rcm-scrim{position:fixed;inset:0;background:rgba(15,23,42,.28);z-index:950;opacity:0;pointer-events:none;transition:opacity .2s;}',
    '.rcm-scrim.is-open{opacity:1;pointer-events:auto;}',
    '.rcm-drawer{position:fixed;top:0;right:0;bottom:0;width:min(540px,94vw);z-index:960;display:flex;flex-direction:column;background:var(--white,#fff);color:var(--text,#1e2a38);box-shadow:-12px 0 36px rgba(15,23,42,.22);transform:translateX(102%);transition:transform .24s ease;visibility:hidden;}',
    '.rcm-drawer.is-open{transform:none;visibility:visible;}',
    '.rcm-drawer-head{display:flex;align-items:center;gap:2px;padding:10px 0 0 10px;border-bottom:1px solid var(--border,#d8dee8);overflow-x:auto;scrollbar-width:none;white-space:nowrap;}',
    '.rcm-drawer-head::-webkit-scrollbar{display:none;}',
    '.rcm-tab{flex:0 0 auto;border:0;background:transparent;padding:12px 7px 11px;font:700 11.5px/1 Inter,Manrope,system-ui,sans-serif;letter-spacing:.05em;text-transform:uppercase;color:var(--text-muted,#5b6678);cursor:pointer;border-bottom:3px solid transparent;margin-bottom:-1px;}',
    '.rcm-tab[aria-selected="true"]{color:#1A6B72;border-bottom-color:#1A6B72;}',
    '.rcm-tab:focus-visible{outline:2px solid #1A6B72;outline-offset:-2px;}',
    '.rcm-close{position:sticky;right:0;flex:0 0 auto;margin-left:auto;box-shadow:-8px 0 8px var(--white,#fff);background:var(--white,#fff)!important;display:flex;align-items:center;justify-content:center;width:36px;height:36px;border:0;border-radius:50%;background:transparent;color:var(--text-mid,#3d4a5c);cursor:pointer;}',
    '.rcm-close svg{width:18px;height:18px;}',
    '.rcm-close:hover,.rcm-close:focus-visible{background:rgba(15,23,42,.07);outline:none;}',
    '.rcm-pane{flex:1;overflow-y:auto;overscroll-behavior:contain;padding:16px 22px 28px;font-size:13.5px;line-height:1.7;color:var(--text-mid,#3d4a5c);}',
    '.rcm-pane[hidden]{display:none;}',
    '@media screen and (min-width:1024px){body:has(.jc-numbers):has(.rcm-drawer.is-open) .rcm-fw{visibility:hidden!important;}}',
    '.rcm-pane-title{font:700 15px/1.3 Inter,system-ui,sans-serif;color:var(--text,#1e2a38);margin:0 0 4px;}',
    '.rcm-pane-sub{font-size:12px;color:var(--text-muted,#5b6678);margin:0 0 12px;}',
    '.rcm-pane ol{margin:0!important;padding:0 0 0 22px!important;font-size:13px!important;line-height:1.65!important;}',
    '.rcm-pane ol li{margin:0 0 9px;padding:4px 6px;border-radius:6px;transition:background .3s;}',
    '.rcm-pane li.rcm-hit,.rcm-pane dt.rcm-hit,.rcm-pane dt.rcm-hit+dd{background:rgba(197,90,17,.14);}',
    '.rcm-pane a{color:var(--teal,#1A6B72);word-break:break-word;}',
    '.rcm-pane > div{padding:0!important;}',
    '.rcm-pane .rcm-share-grid{grid-template-columns:1fr 1fr;}',
    '.rcm-pane ol.rcm-toc{list-style:none;padding:0!important;}',
    '.rcm-pane ol.rcm-toc li{margin:0 0 3px;padding:0;}',
    '.rcm-pane ol.rcm-toc a{display:block;padding:4px 6px;border-radius:6px;color:var(--text-mid,#3d4a5c);text-decoration:none;}',
    '.rcm-pane ol.rcm-toc a:hover,.rcm-pane ol.rcm-toc a:focus-visible,.rcm-pane ol.rcm-toc a[aria-current]{color:#1A6B72;background:rgba(26,107,114,.09);outline:none;}',
    '.rcm-pane ol.rcm-toc a:focus-visible{box-shadow:inset 0 0 0 2px #1A6B72;}',
    'html[data-theme="dark"] .rcm-pane ol.rcm-toc a,body.dark-mode .rcm-pane ol.rcm-toc a{color:#c9d3e1;}',
    'html[data-theme="dark"] .rcm-pane ol.rcm-toc a:hover,html[data-theme="dark"] .rcm-pane ol.rcm-toc a[aria-current],body.dark-mode .rcm-pane ol.rcm-toc a:hover,body.dark-mode .rcm-pane ol.rcm-toc a[aria-current]{color:#7fd3da;background:rgba(127,211,218,.10);}',
    'html.rcm-rail-on .dd-layout:has(> .dd-toc){grid-template-columns:minmax(0,1fr);}html.rcm-rail-on .dd-toc{display:none!important;}',
    '.rcm-pane > .rcm-score-card{margin:0;box-shadow:none;max-width:none;padding:16px 18px!important;}',
    '.rcm-pane .rcm-score-card .ov-list{display:block!important;}',
    '.rcm-pane > .rcm-summ{margin:0;max-width:none;padding:14px 16px 6px 18px!important;}',
    '.rcm-pane > .rcm-summ p{font-size:13.5px!important;line-height:1.65!important;margin:0 0 10px!important;}',
    '.rcm-ca{border:1px solid var(--border,#d8dee8);border-left:4px solid #1A6B72;border-radius:10px;background:#f7fafc;}',
    '.rcm-ca h4{font:700 11px/1.3 Inter,system-ui,sans-serif!important;letter-spacing:.08em;text-transform:uppercase;color:#14575d!important;margin:14px 0 4px!important;}',
    '.rcm-ca h4:first-child{margin-top:2px!important;}',
    '.rcm-ca ul{margin:0 0 10px!important;padding-left:18px!important;}',
    '.rcm-ca li{margin:0 0 5px;font-size:13.5px;line-height:1.6;}',
    '.rcm-ca .ca-bottom{background:rgba(26,107,114,.08);border-radius:8px;padding:10px 12px!important;}',
    'html[data-theme="dark"] .rcm-ca h4,body.dark-mode .rcm-ca h4{color:#7fd3da!important;}',
    'html[data-theme="dark"] .rcm-pane > .rcm-ca,body.dark-mode .rcm-pane > .rcm-ca{border-left-color:#7fd3da!important;}',
    'html[data-theme="dark"] .rcm-ca .ca-bottom,body.dark-mode .rcm-ca .ca-bottom{background:rgba(127,211,218,.08);}',
    '.rcm-gfx{display:grid;grid-template-columns:1fr 1fr;gap:12px;}',
    '.rcm-gfx-item{display:flex;flex-direction:column;gap:6px;padding:0;border:1px solid var(--border,#d8dee8);border-radius:10px;overflow:hidden;background:var(--white,#fff);color:inherit;text-align:left;cursor:zoom-in;font:inherit;}',
    '.rcm-gfx-item:hover,.rcm-gfx-item:focus-visible{border-color:#1A6B72;box-shadow:0 4px 14px rgba(26,107,114,.16);outline:none;}',
    '.rcm-gfx-item img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;background:#eef2f6;}',
    '.rcm-gfx-cap{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;padding:0;margin:0 9px 10px;font-size:11.5px;line-height:1.45;color:var(--text-mid,#3d4a5c);}',
    '.rcm-gfx-n{font:700 10px/1 Inter,system-ui,sans-serif;letter-spacing:.06em;color:#1A6B72;padding:0 9px;}',
    'html[data-theme="dark"] .rcm-gfx-item,body.dark-mode .rcm-gfx-item{background:#1a2535;border-color:#2c3a52;}',
    'html[data-theme="dark"] .rcm-gfx-cap,body.dark-mode .rcm-gfx-cap{color:#c9d3e1;}',
    'html[data-theme="dark"] .rcm-gfx-n,body.dark-mode .rcm-gfx-n{color:#7fd3da;}',
    'html[data-theme="dark"] .rcm-close,body.dark-mode .rcm-close{background:#141d2b!important;box-shadow:-8px 0 8px #141d2b;}',
    'html[data-theme="dark"] .rcm-pane > .rcm-summ,body.dark-mode .rcm-pane > .rcm-summ{background:#1a2535!important;border-color:#2c3a52!important;color:#c9d3e1!important;}',
    'html[data-theme="dark"] .rcm-pane > .rcm-summ strong,body.dark-mode .rcm-pane > .rcm-summ strong{color:#e6ecf5!important;}',
    'html.rcm-rail-on .ref-section,html.rcm-rail-on .glossary-section,html.rcm-rail-on .jc-numbers,html.rcm-rail-on .rcm-share-panel{display:none!important;}',
    'html.rcm-rail-on .rcm-moved{display:none!important;}',
    '.rcm-evid h3,.rcm-evid h4{font:700 12px/1.3 Inter,system-ui,sans-serif!important;letter-spacing:.06em;text-transform:uppercase;color:#14575d!important;margin:18px 0 8px!important;}',
    '.rcm-evid > :first-child{margin-top:0!important;}',
    '.rcm-evid .rcm-note{margin:0 0 10px!important;padding:10px 12px!important;border:1px solid var(--border,#d8dee8)!important;border-left:3px solid #1A6B72!important;border-radius:8px;background:#f7fafc;font-size:12.5px!important;line-height:1.6!important;color:var(--text-mid,#3d4a5c)!important;}',
    'html[data-theme="dark"] .rcm-evid .rcm-note,body.dark-mode .rcm-evid .rcm-note{background:#1a2535;border-color:#2c3a52!important;border-left-color:#7fd3da!important;color:#c9d3e1!important;}',
    '.rcm-evid p,.rcm-evid li{font-size:13.5px!important;line-height:1.65!important;}',
    '.rcm-evid table{width:100%;border-collapse:collapse;font-size:12.5px;line-height:1.5;margin:0 0 10px;}',
    '.rcm-evid th,.rcm-evid td{text-align:left;vertical-align:top;padding:7px 8px;border-bottom:1px solid var(--border,#d8dee8);}',
    '.rcm-evid th{font:700 11px/1.3 Inter,system-ui,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--text-muted,#5b6678);background:#f3f6f9;}',
    '.rcm-evid td:last-child{font-variant-numeric:tabular-nums;}',
    'html[data-theme="dark"] .rcm-evid h3,html[data-theme="dark"] .rcm-evid h4,body.dark-mode .rcm-evid h3,body.dark-mode .rcm-evid h4{color:#7fd3da!important;}',
    'html[data-theme="dark"] .rcm-evid th,body.dark-mode .rcm-evid th{background:#1a2535;color:#9ba6b8;}',
    'html[data-theme="dark"] .rcm-evid th,html[data-theme="dark"] .rcm-evid td,body.dark-mode .rcm-evid th,body.dark-mode .rcm-evid td{border-color:#2c3a52;}',
    'html[data-theme="dark"] .rcm-rail,body.dark-mode .rcm-rail{background:#1a2535;border-color:#2c3a52;}',
    'html[data-theme="dark"] .rcm-rail-btn,body.dark-mode .rcm-rail-btn{color:#d6deea;}',
    'html[data-theme="dark"] .rcm-rail-btn:hover,html[data-theme="dark"] .rcm-rail-btn.is-on,body.dark-mode .rcm-rail-btn:hover,body.dark-mode .rcm-rail-btn.is-on{color:#7fd3da;background:rgba(127,211,218,.10);}',
    'html[data-theme="dark"] .rcm-drawer,body.dark-mode .rcm-drawer{background:#141d2b;color:#e6ecf5;}',
    'html[data-theme="dark"] .rcm-drawer-head,body.dark-mode .rcm-drawer-head{border-bottom-color:#2c3a52;}',
    'html[data-theme="dark"] .rcm-tab,body.dark-mode .rcm-tab{color:#9ba6b8;}',
    'html[data-theme="dark"] .rcm-tab[aria-selected="true"],body.dark-mode .rcm-tab[aria-selected="true"]{color:#7fd3da;border-bottom-color:#7fd3da;}',
    'html[data-theme="dark"] .rcm-pane,body.dark-mode .rcm-pane{color:#c9d3e1;}',
    'html[data-theme="dark"] .rcm-pane-title,body.dark-mode .rcm-pane-title{color:#e6ecf5;}',
    'html[data-theme="dark"] .rcm-pane-sub,body.dark-mode .rcm-pane-sub{color:#9ba6b8;}',
    'html[data-theme="dark"] .rcm-pane a,body.dark-mode .rcm-pane a{color:#7fd3da;}',
    'html[data-theme="dark"] .rcm-pane dt,body.dark-mode .rcm-pane dt,html[data-theme="dark"] .rcm-pane h4,body.dark-mode .rcm-pane h4{color:#e6ecf5!important;}',
    'html[data-theme="dark"] .rcm-close,body.dark-mode .rcm-close{color:#c9d3e1;}',
    'html[data-theme="dark"] .rcm-pane .rcm-score-card,body.dark-mode .rcm-pane .rcm-score-card{background:#1a2535!important;border-color:#2c3a52!important;}',
    'html[data-theme="dark"] .rcm-pane .rcm-score-card .ov-stat,body.dark-mode .rcm-pane .rcm-score-card .ov-stat{border-color:#2c3a52!important;}',
    'html[data-theme="dark"] .rcm-pane .rcm-score-card .v,body.dark-mode .rcm-pane .rcm-score-card .v{color:#e6ecf5!important;}',
    'html[data-theme="dark"] .rcm-pane .rcm-score-card .v .u,body.dark-mode .rcm-pane .rcm-score-card .v .u{color:#9ba6b8!important;}',
    'html[data-theme="dark"] .rcm-pane .rcm-score-card .l,body.dark-mode .rcm-pane .rcm-score-card .l{color:#c9d3e1!important;}',
    'html[data-theme="dark"] .rcm-pane .rcm-score-card .ov-src,body.dark-mode .rcm-pane .rcm-score-card .ov-src{color:#9ba6b8!important;border-color:#2c3a52!important;}',
    'html[data-theme="dark"] .rcm-pane .rcm-score-card .ov-foot,body.dark-mode .rcm-pane .rcm-score-card .ov-foot{color:#7fd3da!important;}',
    '@media (max-width:1023.98px){.rcm-rail,.rcm-drawer,.rcm-scrim{display:none!important;}}',
    '@media print{.rcm-rail,.rcm-drawer,.rcm-scrim{display:none!important;}html.rcm-rail-on .ref-section,html.rcm-rail-on .glossary-section,html.rcm-rail-on .jc-numbers,html.rcm-rail-on .rcm-moved{display:block!important;}}'
  ].join('\n');

  function init() {
    if (document.querySelector('.rcm-rail')) return;
    if (document.documentElement.classList.contains('drug-v2')) return; // Drug Index redesign preview builds its own section rail

    // Drug Index pages: their own "On this page" section list.
    var tocNav = document.querySelector('nav.dd-toc');
    if (tocNav && !tocNav.querySelector('a[href^="#"]')) tocNav = null;

    var refSec = null;
    Array.prototype.some.call(document.querySelectorAll('.ref-section'), function (s) {
      if (s.querySelector('.ref-acc ol, ol')) { refSec = s; return true; } return false;
    });
    var glossSec = document.querySelector('.glossary-section');
    if (glossSec && !glossSec.querySelector('.glossary-acc')) glossSec = null;
    var numbersSec = document.querySelector('.jc-numbers');
    var canShare = !!window.rcmShare;
    // Clinician Evidence Scorecard (the stat card in the clinician hero), if any.
    var scoreCard = null;
    Array.prototype.some.call(document.querySelectorAll('.hero-cards .ov-card'), function (c) {
      if (c.querySelector('.ov-stat') || /evidence/i.test((c.querySelector('.ov-title') || {}).textContent || '')) { scoreCard = c; return true; }
      return false;
    });
    // Clinician hero Summary abstract, if any.
    var summ = document.querySelector('.hero-abstract');
    // Figures for the Graphics gallery (content figures only; skip hero, signature, related guides).
    var SKIP = '.hero-figure,.hero-vignette,.hero,.dr-card-wrap,.related-guides,.site-header,.guide-footer,.rcm-drawer,.latest-guides';
    var figImgs = Array.prototype.filter.call(document.querySelectorAll('figure img, .illus-wrap img'), function (im) {
      return !im.closest(SKIP) && (im.getAttribute('src') || im.getAttribute('data-src'));
    });
    if (!refSec && !glossSec && !numbersSec && !canShare && !scoreCard && !summ && !figImgs.length && !tocNav) return;

    var st = document.createElement('style'); st.id = 'rcm-rail-css'; st.textContent = CSS;
    document.head.appendChild(st);

    var tabs = [];
    if (tocNav) tabs.push({ k: 'toc', en: 'On this page', tl: 'On this page', ceb: 'On this page', kap: 'On this page', icon: I.toc });
    // Calculators (Nov 18 2026): the Formula & evidence block moves to the rail too, so the page is the calculator.
    var isCalc = document.body.classList.contains('calc-page') || /\/(calc-[^\/]+|ckd-dri-calculator)(\.html)?$/.test(location.pathname);
    var evid = isCalc ? document.querySelector('main details#evidence, main section#evidence, main details#methods, main details#formula') : null;
    // ...and each calculator's own formula/source/limitations note (folded by calc-ui.js as details.cu-fine)
    var notes = isCalc ? Array.prototype.filter.call(document.querySelectorAll('main p.calc-disclaimer'), function (n) {
      return !(evid && evid.contains(n));
    }) : [];
    if (evid || notes.length) tabs.push({ k: 'evid', en: 'Formula & evidence', tl: 'Formula & evidence', ceb: 'Formula & evidence', kap: 'Formula & evidence', icon: I.evid });
    var fullAbs = document.querySelector('template.clinical-abstract');
    if (summ) tabs.push({ k: 'summ', en: 'Abstract', tl: 'Abstract', ceb: 'Abstract', kap: 'Abstract', tip: 'Clinical abstract', icon: I.summ, clinician: true });
    if (scoreCard) tabs.push({ k: 'score', en: 'Scorecard', tl: 'Scorecard', ceb: 'Scorecard', kap: 'Scorecard', icon: I.score, clinician: true });
    if (figImgs.length) tabs.push({ k: 'gfx', en: 'Graphics', tl: 'Mga Larawan', ceb: 'Mga Hulagway', kap: 'Deng Larawan', icon: I.gfx, n: figImgs.length });
    if (refSec) tabs.push({ k: 'refs', en: 'References', tl: 'Mga Sanggunian', ceb: 'Mga Tinubdan', kap: 'Deng Pikuanan', icon: I.refs,
      n: refSec.querySelectorAll('ol > li').length });
    if (glossSec) tabs.push({ k: 'gloss', en: 'Glossary', tl: 'Glosaryo', ceb: 'Glosaryo', kap: 'Glosaryo', icon: I.gloss });
    if (numbersSec) tabs.push({ k: 'numbers', en: 'Numbers', tl: 'Numbers', ceb: 'Numbers', kap: 'Numbers', icon: I.numbers });
    if (canShare) tabs.push({ k: 'share', en: 'Share', tl: 'Ibahagi', ceb: 'Ipaambit', kap: 'Ibahagi', icon: I.share });

    // Rail
    var rail = document.createElement('nav');
    rail.className = 'rcm-rail'; rail.setAttribute('aria-label', 'Guide tools');
    rail.innerHTML = tabs.map(function (t) {
      return '<button type="button" class="rcm-rail-btn" data-tab="' + t.k + '" aria-label="' + t.en + '" aria-controls="rcm-pane-' + t.k + '">' +
        svg(t.icon) + (t.n ? '<span class="rcm-rail-n" aria-hidden="true">' + t.n + '</span>' : '') +
        '<span class="rcm-rail-tip">' + (t.tip || langSpans(t)) + '</span></button>';
    }).join('');

    // Drawer
    var scrim = document.createElement('div'); scrim.className = 'rcm-scrim';
    var dr = document.createElement('aside');
    dr.className = 'rcm-drawer'; dr.setAttribute('role', 'dialog'); dr.setAttribute('aria-label', 'Guide tools: summary, graphics, references, glossary and sharing'); dr.setAttribute('aria-hidden', 'true');
    dr.innerHTML = '<div class="rcm-drawer-head" role="tablist">' + tabs.map(function (t) {
      return '<button type="button" class="rcm-tab" role="tab" id="rcm-tab-' + t.k + '" data-tab="' + t.k + '" aria-selected="false" aria-controls="rcm-pane-' + t.k + '">' + langSpans(t) + '</button>';
    }).join('') + '<button type="button" class="rcm-close" aria-label="Close">' + svg(I.close) + '</button></div>' +
      tabs.map(function (t) { return '<div class="rcm-pane" role="tabpanel" id="rcm-pane-' + t.k + '" aria-labelledby="rcm-tab-' + t.k + '" hidden></div>'; }).join('');

    function strip(node) { // cloned content must not duplicate ids or keep inline color overrides that fight dark mode
      if (node.removeAttribute) node.removeAttribute('id');
      Array.prototype.forEach.call(node.querySelectorAll ? node.querySelectorAll('[id]') : [], function (e) { e.removeAttribute('id'); });
      return node;
    }

    if (evid || notes.length) {
      var ep = dr.querySelector('#rcm-pane-evid');
      ep.innerHTML = '<p class="rcm-pane-title">Formula &amp; evidence</p><p class="rcm-pane-sub">Equations, thresholds and the studies behind this calculator</p>';
      var eb = document.createElement('div'); eb.className = 'rcm-evid';
      if (notes.length) {
        var nh = document.createElement('h3'); nh.textContent = 'Formula, sources & limitations'; eb.appendChild(nh);
        notes.forEach(function (n) {
          var q = strip(n.cloneNode(true)); q.className = 'rcm-note'; eb.appendChild(q);
          var holder = n.closest('details.cu-fine') || n; holder.classList.add('rcm-moved');
        });
      }
    }
    if (evid) {
      var src = evid.tagName === 'DETAILS' ? (evid.querySelector(':scope > .mdc-acc-body') || evid) : evid;
      Array.prototype.forEach.call(src.children, function (c) {
        if (c.tagName === 'SUMMARY' || c.classList.contains('section-tag') || (evid.tagName === 'SECTION' && c.tagName === 'H2')) return;
        eb.appendChild(strip(c.cloneNode(true)));
      });
      evid.classList.add('rcm-moved');
    }
    if (evid || notes.length) ep.appendChild(eb);
    if (scoreCard) {
      var sc = dr.querySelector('#rcm-pane-score');
      sc.innerHTML = '<p class="rcm-pane-title">Evidence Scorecard</p><p class="rcm-pane-sub">Key numbers for clinicians, from this guide</p>';
      var cc = strip(scoreCard.cloneNode(true)); cc.classList.add('rcm-score-card');
      var t0 = cc.querySelector('.ov-head'); if (t0) t0.remove();
      sc.appendChild(cc);
    }
    if (summ) {
      var sm = dr.querySelector('#rcm-pane-summ');
      if (fullAbs) {
        sm.innerHTML = '<p class="rcm-pane-title">Clinical abstract</p><p class="rcm-pane-sub">Structured summary for clinicians, drawn from this guide</p>';
        var fa = document.createElement('div'); fa.className = 'rcm-summ rcm-ca';
        fa.appendChild(document.importNode(fullAbs.content, true)); sm.appendChild(strip(fa));
      } else {
        sm.innerHTML = '<p class="rcm-pane-title">Clinical summary</p><p class="rcm-pane-sub">The bottom line for clinicians, from this guide</p>';
        var smc = strip(summ.cloneNode(true)); smc.classList.add('rcm-summ'); smc.classList.remove('mode-physician');
        var lab = smc.querySelector('.ha-label'); if (lab) lab.remove();
        sm.appendChild(smc);
      }
    }
    function tocTargets() { // [link, section] pairs for the visible entries of the page's section list
      return Array.prototype.map.call(tocNav.querySelectorAll('li > a[href^="#"]'), function (a) {
        var li = a.parentNode, t = document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)));
        return (!li.hidden && t && !t.closest('[hidden]')) ? [a, t] : null;
      }).filter(Boolean);
    }
    function buildToc() { // rebuilt on open: follows sections a page reveals later, marks the one being read
      var tp = dr.querySelector('#rcm-pane-toc'); if (!tp) return;
      var list = tocTargets(), cur = list.length ? list[0][1] : null, line = window.innerHeight * 0.25;
      list.forEach(function (p) { if (p[1].getBoundingClientRect().top <= line) cur = p[1]; });
      tp.innerHTML = '<p class="rcm-pane-title">On this page</p><p class="rcm-pane-sub">' + list.length + ' sections · tap to jump</p><ol class="rcm-toc"></ol>';
      var ol = tp.querySelector('ol');
      list.forEach(function (p) {
        var li = document.createElement('li'), a = document.createElement('a');
        a.href = '#' + p[1].id; a.textContent = p[0].textContent.replace(/\s+/g, ' ').trim();
        if (p[1] === cur) a.setAttribute('aria-current', 'location');
        li.appendChild(a); ol.appendChild(li);
      });
      return ol.querySelector('[aria-current]');
    }
    function figVisible(im) { return im.getClientRects().length > 0; }
    function buildGfx() { // rebuilt on open so the gallery follows the active audience tab
      var gp2 = dr.querySelector('#rcm-pane-gfx'); if (!gp2) return;
      var vis = figImgs.filter(figVisible);
      var head = '<p class="rcm-pane-title">' + langSpans({ en: 'Graphics', tl: 'Mga Larawan', ceb: 'Mga Hulagway', kap: 'Deng Larawan' }) + '</p>' +
        '<p class="rcm-pane-sub">' + langSpans({ en: vis.length + ' figures in this view · tap to enlarge', tl: vis.length + ' larawan · i-tap para palakihin', ceb: vis.length + ' ka hulagway · i-tap aron padakoon', kap: vis.length + ' larawan · i-tap ban palakwan' }) + '</p>';
      gp2.innerHTML = head + '<div class="rcm-gfx"></div>';
      var grid = gp2.querySelector('.rcm-gfx');
      vis.forEach(function (im, i) {
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'rcm-gfx-item'; b.setAttribute('data-i', figImgs.indexOf(im));
        b.setAttribute('aria-label', 'Open figure ' + (i + 1) + (im.alt ? ': ' + im.alt : ''));
        var th = document.createElement('img');
        th.src = im.currentSrc || im.getAttribute('src') || im.getAttribute('data-src'); th.alt = ''; th.loading = 'lazy'; th.decoding = 'async';
        b.appendChild(th);
        var n = document.createElement('span'); n.className = 'rcm-gfx-n'; n.textContent = 'FIG ' + (i + 1); b.appendChild(n);
        var cap = document.createElement('span'); cap.className = 'rcm-gfx-cap';
        var fig = im.closest('figure'), desc = fig && (fig.querySelector('.fig-desc') || fig.querySelector('figcaption'));
        if (desc && desc.textContent.trim()) cap.innerHTML = strip(desc.cloneNode(true)).innerHTML; else cap.textContent = im.alt || '';
        Array.prototype.forEach.call(cap.querySelectorAll('dl, .fig-abbrevs'), function (x) { x.remove(); });
        b.appendChild(cap);
        grid.appendChild(b);
      });
    }

    var refTab = tabs.filter(function (t) { return t.k === 'refs'; })[0];
    if (refSec) {
      var pane = dr.querySelector('#rcm-pane-refs');
      pane.innerHTML = '<p class="rcm-pane-title">' + langSpans(refTab) + '</p><p class="rcm-pane-sub">' + refTab.n + ' sources · APA 7</p>';
      pane.appendChild(strip(refSec.querySelector('ol').cloneNode(true)));
    }
    if (glossSec) {
      var gp = dr.querySelector('#rcm-pane-gloss');
      var gt = tabs.filter(function (t) { return t.k === 'gloss'; })[0];
      gp.innerHTML = '<p class="rcm-pane-title">' + langSpans({ en: 'Glossary &amp; abbreviations', tl: 'Glosaryo at mga daglat', ceb: 'Glosaryo ug mga minubo', kap: 'Glosaryo at deng abbreviation' }) + '</p>';
      var body = glossSec.querySelector('.glossary-acc > div') || glossSec.querySelector('.glossary-acc');
      Array.prototype.forEach.call(body.children, function (c) { if (c.tagName !== 'SUMMARY') gp.appendChild(strip(c.cloneNode(true))); });
    }
    if (numbersSec) {
      var np = dr.querySelector('#rcm-pane-numbers');
      np.innerHTML = '<p class="rcm-pane-title">Reading the Numbers</p><p class="rcm-pane-sub">Statistical terms used on this page · <a href="/journal-club/reading-the-numbers">Show all →</a></p>';
      var nb = numbersSec.querySelector('.jc-numbers-body');
      if (nb) {
        var nc = strip(nb.cloneNode(true));
        var intro = nc.querySelector(':scope > p'); if (intro) intro.remove();
        np.appendChild(nc);
      }
    }
    if (canShare) {
      var sp = dr.querySelector('#rcm-pane-share');
      sp.innerHTML = '<p class="rcm-pane-title">' + langSpans({ en: 'Share this guide', tl: 'Ibahagi ang gabay na ito', ceb: 'Ipaambit kini nga giya', kap: 'Ibahagi me ing gabay a iti' }) + '</p>';
      window.rcmShare.renderGrid(sp);
    }

    document.body.appendChild(rail); document.body.appendChild(scrim); document.body.appendChild(dr);

    var lastFocus = null, current = null;
    function select(k) {
      current = k;
      Array.prototype.forEach.call(dr.querySelectorAll('.rcm-tab'), function (b) { b.setAttribute('aria-selected', b.getAttribute('data-tab') === k ? 'true' : 'false'); });
      Array.prototype.forEach.call(dr.querySelectorAll('.rcm-pane'), function (p) { p.hidden = p.id !== 'rcm-pane-' + k; });
      Array.prototype.forEach.call(rail.querySelectorAll('.rcm-rail-btn'), function (b) { b.classList.toggle('is-on', isOpen() && b.getAttribute('data-tab') === k); });
    }
    function isOpen() { return dr.classList.contains('is-open'); }
    function open(k, hit) {
      if (!isOpen()) lastFocus = document.activeElement;
      dr.classList.add('is-open'); scrim.classList.add('is-open'); dr.setAttribute('aria-hidden', 'false');
      if (k === 'gfx') buildGfx();
      if (k === 'toc') { var on = buildToc(); if (on && !hit) hit = { toc: on }; }
      select(k);
      var pane = dr.querySelector('#rcm-pane-' + k);
      Array.prototype.forEach.call(pane.querySelectorAll('.rcm-hit'), function (e) { e.classList.remove('rcm-hit'); });
      if (hit && hit.toc) { pane.scrollTop = 0; setTimeout(function () { hit.toc.scrollIntoView({ block: 'nearest' }); }, 0); }
      else if (hit) {
        hit.classList.add('rcm-hit');
        setTimeout(function () { hit.scrollIntoView({ block: 'center', behavior: 'smooth' }); }, 60);
      } else pane.scrollTop = 0;
      var tab = dr.querySelector('#rcm-tab-' + k); if (tab) tab.focus({ preventScroll: true });
    }
    function close() {
      dr.classList.remove('is-open'); scrim.classList.remove('is-open'); dr.setAttribute('aria-hidden', 'true');
      Array.prototype.forEach.call(rail.querySelectorAll('.rcm-rail-btn'), function (b) { b.classList.remove('is-on'); });
      if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true });
    }

    rail.addEventListener('click', function (e) {
      var b = e.target.closest('.rcm-rail-btn'); if (!b) return;
      var k = b.getAttribute('data-tab');
      if (isOpen() && current === k) close(); else open(k);
    });
    dr.addEventListener('click', function (e) {
      var t = e.target.closest('.rcm-tab'); if (t) { if (t.getAttribute('data-tab') === 'gfx') buildGfx(); if (t.getAttribute('data-tab') === 'toc') buildToc(); select(t.getAttribute('data-tab')); return; }
      var g = e.target.closest('.rcm-gfx-item');
      if (g) { // jump to the figure in the page, then open it in the image lightbox
        var orig = figImgs[+g.getAttribute('data-i')]; close();
        if (orig) { orig.scrollIntoView({ block: 'center' }); setTimeout(function () { orig.click(); }, 30); }
        return;
      }
      if (e.target.closest('.rcm-close')) { close(); return; }
      if (e.target.closest('#rcm-pane-toc a[href^="#"]')) { close(); return; } // the browser then follows the #link to the section
      var jump = e.target.closest('#rcm-pane-score a[href^="#"]');
      if (jump) close(); // e.g. "View evidence" -> let the page scroll to that section
    });
    dr.addEventListener('keydown', function (e) {
      var t = e.target.closest('.rcm-tab'); if (!t || (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft')) return;
      var all = Array.prototype.slice.call(dr.querySelectorAll('.rcm-tab'));
      var i = all.indexOf(t) + (e.key === 'ArrowRight' ? 1 : -1);
      var nx = all[(i + all.length) % all.length]; select(nx.getAttribute('data-tab')); nx.focus();
    });
    scrim.addEventListener('click', close);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && isOpen()) close(); });

    // Links into the (hidden) references / glossary open the drawer on that item.
    document.addEventListener('click', function (e) {
      if (!MQ.matches) return;
      var a = e.target.closest('a[href^="#"]'); if (!a || a.closest('.rcm-drawer')) return;
      var id = decodeURIComponent(a.getAttribute('href').slice(1)); if (!id) return;
      var target = document.getElementById(id);
      var m = /^ref-?(\d+)$/i.exec(id);
      if (!target && m && refSec) { // citation link with no matching anchor: open reference N
        e.preventDefault();
        open('refs', dr.querySelectorAll('#rcm-pane-refs ol > li')[+m[1] - 1] || null);
        return;
      }
      if (!target) return;
      if (evid && (target === evid || evid.contains(target))) { e.preventDefault(); open('evid'); return; }
      var sec = target.closest('.ref-section, .glossary-section, .jc-numbers');
      if (!sec) return;
      e.preventDefault();
      if (sec === refSec) {
        var li = target.closest('li'), hit = null;
        if (li) {
          var idx = Array.prototype.indexOf.call(refSec.querySelectorAll('ol > li'), li);
          hit = dr.querySelectorAll('#rcm-pane-refs ol > li')[idx] || null;
        }
        open('refs', hit);
      } else if (numbersSec && sec === numbersSec) {
        open('numbers');
      } else if (glossSec && sec === glossSec) {
        open('gloss');
      }
    });

    // The Scorecard tab follows the guide's audience tab: shown only while the
    // clinician card itself is visible (Clinicians mode / clinician-only guides).
    function syncTab(k, el) {
      if (!el) return;
      var on = el.getClientRects().length > 0;
      var rb = rail.querySelector('[data-tab="' + k + '"]'), tb = dr.querySelector('#rcm-tab-' + k);
      if (rb) rb.style.display = on ? '' : 'none';
      if (tb) tb.style.display = on ? '' : 'none';
      if (!on && current === k) { var first = tabs.filter(function (t) { return !t.clinician; })[0]; if (first) select(first.k); else close(); }
    }
    function syncScore() {
      syncTab('score', scoreCard); syncTab('summ', summ);
      if (figImgs.length) { // Graphics badge = figures visible in the current audience view
        var nv = figImgs.filter(figVisible).length;
        var gb = rail.querySelector('[data-tab="gfx"]'), badge = gb && gb.querySelector('.rcm-rail-n');
        if (badge) badge.textContent = nv;
        if (gb) gb.style.display = nv ? '' : 'none';
        var gt2 = dr.querySelector('#rcm-tab-gfx'); if (gt2) gt2.style.display = nv ? '' : 'none';
        if (current === 'gfx' && isOpen()) buildGfx();
      }
    }
    if ((scoreCard || summ || figImgs.length) && window.MutationObserver) {
      new MutationObserver(function () { syncScore(); }).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    }
    function apply() {
      document.documentElement.classList.toggle('rcm-rail-on', MQ.matches);
      if (!MQ.matches && isOpen()) close();
      syncScore();
    }
    apply();
    if (MQ.addEventListener) MQ.addEventListener('change', apply); else MQ.addListener(apply);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
