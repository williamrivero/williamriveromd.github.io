/* ──────────────────────────────────────────────────────────────────
   Symptom Checker floating widget
   ──────────────────────────────────────────────────────────────────
   - Injects the floating Symptom Checker button on every content guide: a
     44 px navy circle with a stethoscope and a gold beacon dot (Dec 1 2026,
     Dr. Rivero: "the circular one with the beacon is the updated one").
     The label is the button's aria-label and a hover tooltip; there is no
     text pill any more, on any page or screen size.
   - Sits in the right-hand floating column, directly above the appearance
     (and language) buttons, whatever the page's own CSS or site-nav.js do.
   - Click → opens a fullscreen modal with /guides/symptom-checker.html
     embedded in an iframe (no navigation away).
   - Bails out automatically when loaded on symptom-checker.html itself
     (prevents iframe-of-self loops).
   - Reads the current language from localStorage ('wgmr-lang') so the
     label matches the site's language toggle.
   - Edit THIS file, then run patch_symptom_widget.py: it writes the
     fingerprinted copy assets/symptom-widget.<hash>.js (cached immutable,
     see _headers) and points every guide at it.
   - No external dependencies. Vanilla JS.
   ────────────────────────────────────────────────────────────────── */
(function () {
  if (/symptom-checker(\.html)?$/i.test(location.pathname)) return;
  if (document.querySelector('.sc-fab')) return;

  // the checker page sits in guides/, beside this script's assets/ folder
  var SC_URL = 'symptom-checker.html?embed=1';
  var ME = (document.currentScript && document.currentScript.src) || location.href;
  try { SC_URL = new URL('../guides/symptom-checker.html?embed=1', ME).href; } catch (e) {}

  // ── Flyout pilot (Dec 2026, Dr. Rivero) ─────────────────────────
  // On these guides the button opens the flyout (right-side panel, bottom sheet on phones) instead of the
  // full page in a modal. `?scflyout=1` turns it on anywhere, for testing. Empty the list to switch the pilot off;
  // set PILOT = null to give every guide the flyout.
  var PILOT = ['hemodialysis-complications', 'understanding-ckd', 'hypophosphatemia-phosphate-wasting'];
  var STEM = (location.pathname.split('/').pop() || '').replace(/\.html$/i, '');
  var FLYOUT = PILOT === null || PILOT.indexOf(STEM) >= 0 || /[?&]scflyout=1\b/.test(location.search);
  // patch_symptom_widget.py replaces the placeholder with the fingerprinted data file (assets/symptom-widget.<hash>.json);
  // the unhashed source (local testing only) falls back to the build output.
  var DATA_FILE = 'symptom-widget.8e11d0137b.json';
  var DATA_URL = DATA_FILE.indexOf('__') === 0 ? '../data/symptom-checker.json' : DATA_FILE;
  try { DATA_URL = new URL(DATA_URL, ME).href; } catch (e) {}

  var LABELS = {
    en:  { btn: 'Symptom Check', title: 'Symptom Checker', close: 'Close' },
    tl:  { btn: 'Pagsusuri ng Sintomas', title: 'Pagsusuri ng Sintomas', close: 'Isara' },
    ceb: { btn: 'Pagsusi sa Sintomas',   title: 'Pagsusi sa Sintomas',    close: 'Sirado' },
    kap: { btn: 'Symptom Checker', title: 'Symptom Checker', close: 'Close' }
  };

  // The page's own language: the active header chip (#glb-xx, also driven by the floating switch), else the saved choice
  function currentLang() {
    var l = 'en';
    var chip = document.querySelector('[id^="glb-"].active');
    if (chip) l = chip.id.slice(4).toLowerCase();
    else { try { l = (localStorage.getItem('wgmr-lang') || 'en').toLowerCase(); } catch (e) {} }
    return LABELS[l] ? l : 'en';
  }

  // ── Inject styles ───────────────────────────────────────────────
  // "html body button.sc-fab" + !important outranks the old per-guide master-CSS rules
  // (.sc-fab{right:88px} / {right:72px;bottom:16px}) that placed the pill beside the theme button.
  var B = 'html body button.sc-fab';
  var style = document.createElement('style');
  style.id = 'sc-fab-css';
  style.textContent = [
    B + '{position:fixed!important;right:24px!important;bottom:80px!important;z-index:9998;',
      'box-sizing:border-box!important;width:44px!important;height:44px!important;min-width:0!important;',
      'padding:0!important;margin:0!important;border-radius:50%!important;',
      'display:flex!important;align-items:center!important;justify-content:center!important;gap:0!important;',
      'background:#0f1e2e;color:#fff;border:1px solid rgba(255,255,255,.14);cursor:pointer;',
      'font:600 13px/1 Inter,system-ui,sans-serif;-webkit-tap-highlight-color:transparent;',
      'box-shadow:0 6px 20px rgba(15,30,46,.3),0 2px 6px rgba(15,30,46,.18);',
      'transition:transform .15s,box-shadow .15s,background .15s,opacity .25s;}',
    B + ':hover{background:#1a2e4a;transform:translateY(-2px);',
      'box-shadow:0 10px 28px rgba(15,30,46,.35),0 3px 8px rgba(15,30,46,.22);}',
    B + ':active{transform:translateY(0);}',
    B + ':focus-visible{outline:2px solid #d4af4f;outline-offset:3px;}',
    '.sc-fab .sc-fab-icon{display:flex;align-items:center;justify-content:center;}',
    '.sc-fab .sc-fab-icon svg{width:21px;height:21px;display:block;}',
    // the old visible text: screen-reader only (the aria-label carries the name)
    'html body .sc-fab .sc-fab-text{position:absolute!important;width:1px!important;height:1px!important;padding:0!important;',
      'margin:-1px!important;overflow:hidden!important;clip:rect(0 0 0 0)!important;white-space:nowrap!important;border:0!important;display:block!important;}',
    // beacon: a gold dot at the upper right with two slow rings pulsing out (like the site menu's beacon)
    '.sc-fab .sc-fab-pulse{position:absolute;top:2px;right:2px;width:10px;height:10px;border-radius:50%;',
      'background:#d4af4f;box-shadow:0 0 0 2px #0f1e2e;pointer-events:none;}',
    '.sc-fab .sc-fab-pulse:before,.sc-fab .sc-fab-pulse:after{content:"";position:absolute;inset:0;border-radius:50%;',
      'border:2px solid #d4af4f;opacity:0;animation:scBeacon 2.6s ease-out infinite;}',
    '.sc-fab .sc-fab-pulse:after{animation-delay:1.3s;}',
    '@keyframes scBeacon{0%{transform:scale(1);opacity:.75}100%{transform:scale(2.6);opacity:0}}',
    // tooltip (mouse / trackpad only): the label to the left of the button
    '.sc-fab .sc-fab-tip{position:absolute;right:calc(100% + 10px);top:50%;transform:translateY(-50%);',
      'background:rgba(15,30,46,.92);color:#fff;padding:6px 10px;border-radius:6px;white-space:nowrap;',
      'font:500 12px/1.2 Manrope,Inter,system-ui,sans-serif;letter-spacing:normal;text-transform:none;',
      'opacity:0;visibility:hidden;pointer-events:none;transition:opacity .15s;}',
    '@media (hover:hover){.sc-fab:hover .sc-fab-tip,.sc-fab:focus-visible .sc-fab-tip{opacity:1;visibility:visible;}}',
    // Dark and Dim: a lifted navy with a light outline so the circle stands off the dark page
    'html[data-theme~="dark"] body button.sc-fab{background:#22375a;border-color:rgba(255,255,255,.28);',
      'box-shadow:0 6px 20px rgba(0,0,0,.5);}',
    'html[data-theme~="dark"] body button.sc-fab:hover{background:#2b4570;}',
    'html[data-theme~="dark"] .sc-fab .sc-fab-pulse{background:#e2c06a;box-shadow:0 0 0 2px #22375a;}',
    'html[data-theme~="dark"] .sc-fab .sc-fab-pulse:before,html[data-theme~="dark"] .sc-fab .sc-fab-pulse:after{border-color:#e2c06a;}',
    'html[data-theme~="dark"] .sc-fab .sc-fab-tip{background:rgba(255,255,255,.94);color:#1f3864;}',
    // reduced motion and E-paper: the beacon stays still (dot + one faint ring)
    '@media (prefers-reduced-motion:reduce){.sc-fab .sc-fab-pulse:before{animation:none!important;opacity:.4;transform:scale(1.9);}',
      '.sc-fab .sc-fab-pulse:after{display:none;}' + B + '{transition:none;}' + B + ':hover{transform:none;}}',
    'html[data-shade="epaper"] .sc-fab .sc-fab-pulse:before{animation:none!important;opacity:.4;transform:scale(1.9);}',
    'html[data-shade="epaper"] .sc-fab .sc-fab-pulse:after{display:none;}',
    'html[data-shade="epaper"] body button.sc-fab{box-shadow:none;border-color:#0f1e2e;}',
    '@media (max-width:640px){' + B + '{right:16px!important;bottom:72px!important;}}',
    '.sc-modal{position:fixed;inset:0;z-index:100020;background:rgba(8,13,22,.7);',
      'display:none;align-items:center;justify-content:center;padding:24px;',
      'backdrop-filter:blur(2px);}',
    '.sc-modal.open{display:flex;}',
    '.sc-modal-frame{position:relative;width:min(980px,100%);',
      'height:min(92vh,1000px);background:#fff;border-radius:14px;',
      'overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.4);}',
    '.sc-modal-close{position:absolute;top:10px;right:14px;z-index:2;',
      'width:34px;height:34px;border-radius:50%;border:none;',
      'background:rgba(15,30,46,.85);color:#fff;font-size:20px;line-height:1;',
      'cursor:pointer;display:flex;align-items:center;justify-content:center;',
      'transition:background .15s;}',
    '.sc-modal-close:hover{background:#0f1e2e;}',
    '.sc-iframe{width:100%;height:100%;border:0;}',
    '@media (max-width:600px){',
      '.sc-modal{padding:0;}',
      '.sc-modal-frame{width:100%;height:100%;border-radius:0;}',
    '}',
    '@media print{html body .sc-fab,html body button.sc-fab,.sc-modal{display:none!important;}}',
    'html[data-theme~="dark"] .sc-modal-frame{background:#0f1520;}'
  ].join('');
  document.head.appendChild(style);

  // ── Place the button in the right-hand floating column ──────────
  // Same column and order as site-nav.js stack(): the appearance/language stack (.float-controls, or the lone language
  // button .rcm-lf-solo on pages without one), then the search and back-to-top buttons when a page has them, then this
  // button, 12 px apart, at the column's right edge. Works without site-nav.js too.
  function setImp(el, prop, val) {
    if (el.style.getPropertyValue(prop) !== val || el.style.getPropertyPriority(prop) !== 'important') el.style.setProperty(prop, val, 'important');
  }
  function place() {
    var fab = document.querySelector('.sc-fab');
    if (!fab || fab.dataset.rcmPositioned || getComputedStyle(fab).display === 'none') return;
    var base = document.querySelector('.float-controls') ? '.float-controls' : '.rcm-lf-solo';
    var order = [base, '.rcm-srch-fab', '.scroll-top-btn'], y = null, right = null;
    for (var i = 0; i < order.length; i++) {
      var e = document.querySelector(order[i]); if (!e) continue;
      var c = getComputedStyle(e); if (c.display === 'none' || c.position !== 'fixed') continue;
      if (y === null) {
        y = (parseFloat(c.bottom) || 24) + e.offsetHeight + 12;
        var r = e.getBoundingClientRect();
        if (r.width) right = Math.max(0, Math.round(document.documentElement.clientWidth - r.right));
        continue;
      }
      y = (parseFloat(e.style.bottom) || parseFloat(c.bottom) || y) + (e.offsetHeight || 44) + 12;
    }
    if (y === null) return;                      // no floating column: the CSS defaults stand
    setImp(fab, 'bottom', Math.round(y) + 'px');
    if (right !== null) setImp(fab, 'right', right + 'px');
  }

  // ── Floating button ─────────────────────────────────────────────
  function build() {
    if (document.querySelector('.sc-fab')) return;
    var lang = currentLang();
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'sc-fab';
    btn.setAttribute('aria-label', LABELS[lang].title);
    btn.innerHTML =
      '<span class="sc-fab-icon" aria-hidden="true"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4.8 2.3A.3.3 0 1 0 5 2H4a2 2 0 0 0-2 2v5a6 6 0 0 0 6 6v0a6 6 0 0 0 6-6V4a2 2 0 0 0-2-2h-1a.2.2 0 1 0 .3.3"/><path d="M8 15v1a6 6 0 0 0 6 6v0a6 6 0 0 0 6-6v-4"/><circle cx="20" cy="10" r="2"/></svg></span>' +
      '<span class="sc-fab-text">' + LABELS[lang].btn + '</span>' +
      '<span class="sc-fab-tip" aria-hidden="true">' + LABELS[lang].btn + '</span>' +
      '<span class="sc-fab-pulse" aria-hidden="true"></span>';
    if (FLYOUT) {
      btn.setAttribute('aria-haspopup', 'dialog');
      btn.setAttribute('aria-expanded', 'false');
      btn.setAttribute('aria-controls', 'scf-panel');
      btn.addEventListener('click', function () { scf.toggle(btn); });
    } else {
      btn.addEventListener('click', openModal);
    }
    document.body.appendChild(btn);

    // Keep the label in sync with the page's language toggle (header chips or the floating switch).
    document.addEventListener('click', function (e) {
      var t = e.target && e.target.closest ? e.target.closest('.lang-btn,.lang-btn-g,[id^="glb-"],.rcm-lf-menu button') : null;
      if (t) setTimeout(function () { updateLabel(); if (FLYOUT) scf.relang(); }, 60);
    });
    window.addEventListener('storage', updateLabel);

    place();
    window.addEventListener('resize', place, { passive: true });
    window.addEventListener('load', function () { place(); setTimeout(place, 1600); setTimeout(place, 4200); });
  }

  function updateLabel() {
    var lang = currentLang();
    var fab = document.querySelector('.sc-fab');
    if (!fab) return;
    fab.setAttribute('aria-label', LABELS[lang].title);
    var txt = fab.querySelector('.sc-fab-text');
    if (txt) txt.textContent = LABELS[lang].btn;
    var tip = fab.querySelector('.sc-fab-tip');
    if (tip) tip.textContent = LABELS[lang].btn;
    fab.setAttribute('aria-label', LABELS[lang].title);
    var modal = document.querySelector('.sc-modal');
    if (modal) {
      var c = modal.querySelector('.sc-modal-close');
      if (c) c.setAttribute('aria-label', LABELS[lang].close);
    }
  }

  // ── Modal (lazy-created on first open) ─────────────────────────
  var modalEl = null;
  function openModal() {
    var lang = currentLang();
    if (!modalEl) {
      modalEl = document.createElement('div');
      modalEl.className = 'sc-modal';
      modalEl.innerHTML =
        '<div class="sc-modal-frame">' +
          '<button class="sc-modal-close" aria-label="' + LABELS[lang].close + '">×</button>' +
          '<iframe class="sc-iframe" src="' + SC_URL + '" title="' + LABELS[lang].title + '" loading="lazy"></iframe>' +
        '</div>';
      document.body.appendChild(modalEl);
      modalEl.querySelector('.sc-modal-close').addEventListener('click', closeModal);
      modalEl.addEventListener('click', function (e) {
        if (e.target === modalEl) closeModal();
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && modalEl.classList.contains('open')) closeModal();
      });
    }
    modalEl.classList.add('open');
    document.body.style.overflow = 'hidden';
  }
  function closeModal() {
    if (!modalEl) return;
    modalEl.classList.remove('open');
    document.body.style.overflow = '';
  }

  // ══ Flyout (pilot) ══════════════════════════════════════════════
  // Reads ONE data file, built from guides/symptom-checker.html by tools/symptom_checker/build_data.py
  // (contexts, groups, symptoms, modifier questions, rules, bands, advice, what to bring, limits, related
  // guides, in EN/TL/CEB/KAP). All wording on the panel is the page's own, except the few controls in W.
  // tests/symptom-checker-parity.cjs checks the engine below against the page's own code.

  /*SC-ENGINE-START*/
  // st = {ctx: {hd: true, ...}, syms: {key: {mods: {modName: [values]}}}, n: number of ticked symptoms, cur: the symptom being ruled}
  function scTest(c, st) {
    if (!c) return true;
    var i;
    if (c.any) { for (i = 0; i < c.any.length; i++) if (scTest(c.any[i], st)) return true; return false; }
    if (c.all) { for (i = 0; i < c.all.length; i++) if (!scTest(c.all[i], st)) return false; return true; }
    if (c.mod) {
      var v = (st.cur && st.cur.mods[c.mod]) || [];
      for (i = 0; i < v.length; i++) if (c['in'].indexOf(v[i]) >= 0) return true;
      return false;
    }
    if (c.ctx) { for (i = 0; i < c.ctx.length; i++) if (st.ctx[c.ctx[i]]) return true; return false; }
    if (c.sym) return !!st.syms[c.sym];
    if (c.count_gte) return st.n >= c.count_gte;
    return false;
  }
  // Same answer as the page's recompute(): {tier: 0..4, results: [{key, tier, reason}]} (0 = nothing ticked)
  function scTriage(D, ctx, picked) {
    var syms = {}, order = [], results = [], g, j, k;
    for (g = 0; g < D.groups.length; g++) {
      for (j = 0; j < D.groups[g].symptoms.length; j++) {
        k = D.groups[g].symptoms[j];
        if (!picked[k]) continue;
        var show = D.symptoms[k].showIf;
        if (show && !show.some(function (c) { return ctx[c]; })) continue;   // hidden cards are unticked on the page
        syms[k] = picked[k]; order.push(k);
      }
    }
    var st = { ctx: ctx, syms: syms, n: 0, cur: null };
    order.forEach(function (key) {
      var rules = D.rules[key];
      if (!rules) return;
      st.cur = syms[key];
      for (var i = 0; i < rules.length; i++) {
        if (scTest(rules[i]['if'], st)) { results.push({ key: key, tier: rules[i].tier, reason: rules[i].reason }); break; }
      }
    });
    st.cur = null; st.n = results.length;
    D.combos.forEach(function (c) { if (scTest(c['if'], st)) results.push({ key: c.key, tier: c.tier, reason: c.reason }); });
    var tier = 0;
    results.forEach(function (r) { if (r.tier > tier) tier = r.tier; });
    return { tier: tier, results: results };
  }
  /*SC-ENGINE-END*/

  // Controls the page has no wording for (translations need a native-speaker check)
  var W = {
    en:  { search: 'Search symptoms', nomatch: 'No symptom matches your search.', remember: 'Remember my context on this device',
           rememberNote: 'Only your context choices are saved, and only on this device.', full: 'Open the full Symptom Checker',
           show: 'Show next steps', hide: 'Hide next steps', loading: 'Loading…', error: 'The checker could not load.',
           readmore: 'Read more', handle: 'Close (or swipe down)' },
    tl:  { search: 'Hanapin ang sintomas', nomatch: 'Walang tugmang sintomas.', remember: 'Tandaan ang aking konteksto sa device na ito',
           rememberNote: 'Ang piniling konteksto lang ang itatago, at sa device na ito lang.', full: 'Buksan ang buong Symptom Checker',
           show: 'Ipakita ang susunod na hakbang', hide: 'Itago ang susunod na hakbang', loading: 'Naglo-load…', error: 'Hindi ma-load ang checker.',
           readmore: 'Basahin pa', handle: 'Isara (o i-swipe pababa)' },
    ceb: { search: 'Pangitaa ang sintomas', nomatch: 'Walay katugbang nga sintomas.', remember: 'Hinumdumi ang akong konteksto niining device',
           rememberNote: 'Ang gipili nga konteksto ra ang i-save, ug niining device ra.', full: 'Ablihi ang tibuok Symptom Checker',
           show: 'Ipakita ang sunod nga lakang', hide: 'Itago ang sunod nga lakang', loading: 'Nag-load…', error: 'Dili ma-load ang checker.',
           readmore: 'Basaha pa', handle: 'Sirado (o i-swipe paubos)' },
    kap: { search: 'Panintunan ing symptom', nomatch: 'Ala yang tugmang symptom.', remember: 'I-remember ing context ku king device a iti',
           rememberNote: 'Ing context a pinili mu mu ing i-save, king device a iti mu.', full: 'Buksan ing full Symptom Checker',
           show: 'Ipakit ing next steps', hide: 'Itagu ing next steps', loading: 'Loading…', error: 'E ma-load ing checker.',
           readmore: 'Read more', handle: 'Close (o i-swipe pababa)' }
  };
  var TIER_NAME = { 1: 'ROUTINE', 2: 'URGENT', 3: 'SAMEDAY', 4: 'ER' };   // the page's own trigger labels
  var MEM_KEY = 'rcm-sc-context';                                          // only the context toggles, only when asked

  var FCSS = [
    '.scf-root{position:fixed;inset:0;z-index:100020;visibility:hidden;pointer-events:none;font-family:Manrope,Inter,system-ui,sans-serif;}',
    '.scf-root.open{visibility:visible;pointer-events:auto;}',
    '.scf-scrim{position:absolute;inset:0;background:rgba(8,13,22,.28);opacity:0;transition:opacity .22s;}',
    '.scf-root.open .scf-scrim{opacity:1;}',
    '.scf-panel{--scf-bg:#fff;--scf-tx:#1e2a38;--scf-mu:#4a5568;--scf-bd:#d5dce6;--scf-ui:#7a879b;--scf-soft:#f3f6f9;--scf-ln:#16585f;',
      '--scf-on:#1f3864;--scf-ontx:#fff;--scf-op:#0e4a50;--scf-optx:#fff;',
      'position:absolute;top:0;right:0;bottom:0;width:min(400px,100vw);display:flex;flex-direction:column;',
      'background:var(--scf-bg);color:var(--scf-tx);box-shadow:-12px 0 40px rgba(8,13,22,.22);',
      'transform:translateX(102%);transition:transform .24s cubic-bezier(.2,.8,.2,1);outline:none;font-size:15px;line-height:1.45;}',
    '.scf-root.open .scf-panel{transform:none;}',
    'html[data-theme~="dark"] .scf-panel{--scf-bg:#141c28;--scf-tx:#e6ebf2;--scf-mu:#aab5c5;--scf-bd:#2e3c50;--scf-ui:#8a96a8;',
      '--scf-soft:#1b2534;--scf-ln:#86d3d9;--scf-on:#c9d9f5;--scf-ontx:#0b1422;--scf-op:#6cc3c9;--scf-optx:#06191b;box-shadow:-12px 0 40px rgba(0,0,0,.55);}',
    '.scf-grab{display:none;}',
    '.scf-head{display:flex;align-items:center;gap:10px;padding:14px 14px 10px 18px;border-bottom:1px solid var(--scf-bd);}',
    '.scf-head h2{margin:0;flex:1;font:800 18px/1.2 Inter,system-ui,sans-serif;color:var(--scf-tx);letter-spacing:0;}',
    '.scf-x{width:44px;height:44px;border-radius:50%;border:1px solid var(--scf-ui);background:transparent;color:var(--scf-tx);',
      'font-size:22px;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center;flex:none;}',
    '.scf-x:hover{background:var(--scf-soft);}',
    '.scf-panel :focus-visible{outline:3px solid #d4af4f;outline-offset:2px;}',
    '.scf-body{flex:1;overflow-y:auto;overscroll-behavior:contain;padding:12px 18px 18px;-webkit-overflow-scrolling:touch;}',
    '.scf-note{margin:0 0 12px;font-size:13px;color:var(--scf-mu);}',
    '.scf-h3{margin:14px 0 8px;font:700 13px/1.3 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--scf-mu);}',
    '.scf-chips{display:flex;flex-wrap:wrap;gap:6px;}',
    '.scf-chip{min-height:36px;padding:6px 12px;border-radius:18px;border:1px solid var(--scf-ui);background:var(--scf-bg);',
      'color:var(--scf-tx);font:600 13.5px/1.25 Manrope,Inter,system-ui,sans-serif;text-align:left;cursor:pointer;}',
    '.scf-chip:hover{background:var(--scf-soft);}',
    '.scf-chip .scf-cs{display:block;font-weight:500;font-size:11.5px;opacity:.85;margin-top:1px;}',
    '.scf-chip[aria-pressed="true"]{background:var(--scf-on);border-color:var(--scf-on);color:var(--scf-ontx);}',
    '.scf-chip[data-t="4"][aria-pressed="true"]{box-shadow:0 0 0 2px var(--scf-bg),0 0 0 4px #c81e1e;}',
    '.scf-chip[data-t="3"][aria-pressed="true"]{box-shadow:0 0 0 2px var(--scf-bg),0 0 0 4px #c2410c;}',
    '.scf-chip[data-t="2"][aria-pressed="true"]{box-shadow:0 0 0 2px var(--scf-bg),0 0 0 4px #d99a06;}',
    '.scf-mem{display:flex;align-items:flex-start;gap:10px;margin:10px 0 0;font-size:13.5px;cursor:pointer;}',
    '.scf-mem input{width:20px;height:20px;margin:1px 0 0;flex:none;accent-color:#1f3864;}',
    '.scf-mem small{display:block;color:var(--scf-mu);font-size:12.5px;}',
    '.scf-search{width:100%;box-sizing:border-box;min-height:42px;padding:8px 12px;border-radius:10px;border:1px solid var(--scf-ui);',
      'background:var(--scf-bg);color:var(--scf-tx);font:16px/1.3 Manrope,Inter,system-ui,sans-serif;margin:0 0 6px;}',
    '.scf-search::placeholder{color:var(--scf-mu);opacity:1;}',
    '.scf-group{border-top:1px solid var(--scf-bd);}',
    '.scf-gh{display:flex;align-items:center;gap:8px;width:100%;min-height:44px;padding:8px 2px;border:0;background:none;',
      'color:var(--scf-tx);font:700 14.5px/1.3 Inter,system-ui,sans-serif;text-align:left;cursor:pointer;}',
    '.scf-gh .scf-n{min-width:20px;height:20px;padding:0 6px;border-radius:10px;background:var(--scf-on);color:var(--scf-ontx);',
      'font-size:12px;line-height:20px;text-align:center;box-sizing:border-box;}',
    '.scf-gh .scf-n:empty{display:none;}',
    '.scf-gh .scf-cv{margin-left:auto;transition:transform .2s;}',
    '.scf-gh[aria-expanded="false"] .scf-cv{transform:rotate(-90deg);}',
    '.scf-gb{padding:0 0 12px;}',
    '.scf-q{margin:10px 0 2px;padding:10px 12px;border-radius:12px;background:var(--scf-soft);border:1px solid var(--scf-bd);}',
    '.scf-q-t{font-weight:700;font-size:14px;}',
    '.scf-q-s,.scf-q-d{font-size:13px;color:var(--scf-mu);margin:2px 0 0;}',
    '.scf-q-l{font-size:13px;font-weight:600;margin:10px 0 6px;}',
    '.scf-opt{min-height:34px;padding:5px 11px;border-radius:17px;border:1px solid var(--scf-ui);background:var(--scf-bg);',
      'color:var(--scf-tx);font:600 13px/1.25 Manrope,Inter,system-ui,sans-serif;cursor:pointer;}',
    '.scf-opt[aria-pressed="true"],.scf-opt[aria-checked="true"]{background:var(--scf-op);border-color:var(--scf-op);color:var(--scf-optx);}',
    '.scf-empty{font-size:13.5px;color:var(--scf-mu);margin:10px 0;}',
    '.scf-lim{margin:18px 0 0;border-top:1px solid var(--scf-bd);padding-top:10px;font-size:13px;color:var(--scf-mu);}',
    '.scf-lim summary{cursor:pointer;font-weight:700;color:var(--scf-tx);min-height:32px;}',
    '.scf-lim p{margin:8px 0 0;}',
    '.scf-lim strong{color:var(--scf-tx);}',
    // result area
    '.scf-res{flex:none;border-top:1px solid var(--scf-bd);background:var(--scf-bg);}',
    '.scf-det{max-height:min(52vh,460px);overflow-y:auto;overscroll-behavior:contain;padding:12px 18px 4px;font-size:14px;}',
    '.scf-det[hidden]{display:none;}',
    '.scf-det h3{margin:12px 0 6px;font:700 13px/1.3 Inter,system-ui,sans-serif;letter-spacing:.05em;text-transform:uppercase;color:var(--scf-mu);}',
    '.scf-det h3:first-child{margin-top:0;}',
    '.scf-det ul{margin:0;padding-left:20px;}',
    '.scf-det li{margin:0 0 6px;}',
    '.scf-det p{margin:0 0 8px;}',
    '.scf-det .scf-why{margin:0 0 6px;font-size:13.5px;}',
    '.scf-det .scf-drive{padding:8px 10px;border-radius:10px;background:var(--scf-soft);border:1px solid var(--scf-bd);font-size:13.5px;}',
    '.scf-det a,.scf-foot a,.scf-lim a{color:var(--scf-ln);font-weight:700;}',
    '.scf-bar{display:flex;align-items:center;gap:10px;width:100%;min-height:64px;padding:10px 16px 10px 18px;border:0;',
      'background:#e8edf3;color:#1e2a38;text-align:left;cursor:pointer;font:inherit;}',
    '.scf-bar[disabled]{cursor:default;}',
    '.scf-bar .scf-bt{flex:1;min-width:0;}',
    '.scf-bar .scf-bh{display:block;font:800 16px/1.25 Inter,system-ui,sans-serif;}',
    '.scf-bar .scf-bs{display:block;font-size:13px;line-height:1.35;margin-top:2px;}',
    '.scf-bar .scf-cv{flex:none;font-size:18px;transition:transform .2s;}',
    '.scf-bar[aria-expanded="true"] .scf-cv{transform:rotate(180deg);}',
    '.scf-bar[disabled] .scf-cv{display:none;}',
    'html[data-theme~="dark"] .scf-bar{background:#243245;color:#e6ebf2;}',
    '.scf-res[data-t="4"] .scf-bar{background:#b91c1c;color:#fff;}',
    '.scf-res[data-t="3"] .scf-bar{background:#c2410c;color:#fff;}',
    '.scf-res[data-t="2"] .scf-bar{background:#f5b82e;color:#2b1d00;}',
    '.scf-res[data-t="1"] .scf-bar{background:#166534;color:#fff;}',
    '.scf-foot{display:flex;flex-wrap:wrap;align-items:center;gap:4px 12px;padding:8px 18px calc(10px + env(safe-area-inset-bottom));',
      'font-size:12.5px;color:var(--scf-mu);border-top:1px solid var(--scf-bd);}',
    '.scf-foot b{color:var(--scf-tx);}',
    '.scf-clear{margin-left:auto;min-height:32px;padding:4px 12px;border-radius:16px;border:1px solid var(--scf-ui);background:transparent;',
      'color:var(--scf-tx);font:600 12.5px/1 Manrope,Inter,system-ui,sans-serif;cursor:pointer;}',
    '.scf-sr{position:absolute!important;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0;padding:0;}',
    '.scf-load{padding:24px 0;color:var(--scf-mu);}',
    // phones: bottom sheet
    '@media (max-width:640px){',
      '.scf-panel{top:auto;left:0;right:0;width:auto;height:min(68vh,640px);height:min(68dvh,640px);border-radius:18px 18px 0 0;',
        'transform:translateY(102%);box-shadow:0 -10px 36px rgba(8,13,22,.28);}',
      '.scf-grab{display:flex;justify-content:center;padding:6px 0 0;touch-action:none;}',
      '.scf-handle{width:64px;height:24px;border:0;background:none;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;}',
      '.scf-handle:before{content:"";width:44px;height:5px;border-radius:3px;background:var(--scf-ui);}',
      '.scf-head{padding-top:4px;touch-action:none;}',
      '.scf-det{max-height:34vh;}',
    '}',
    '@media (prefers-reduced-motion:reduce){.scf-panel,.scf-scrim,.scf-cv{transition:none!important;}}',
    'html[data-shade="epaper"] .scf-panel,html[data-shade="epaper"] .scf-scrim,html[data-shade="epaper"] .scf-cv{transition:none!important;}',
    'html[data-shade="epaper"] .scf-panel{box-shadow:none;border-left:2px solid #1e2a38;}',
    '@media print{.scf-root{display:none!important;}}'
  ].join('');

  var scf = (function () {
    var D = null, loading = null, root, panel, body, res, bar, det, live, opener = null;
    var ctx = {}, picked = {}, query = '', openGroups = {}, expanded = false, lastTier = -1, built = false;
    var lang = 'en';

    function tx(o) { return o ? (o[lang] != null ? o[lang] : o.en) : ''; }
    function tn(o) { return o ? o[lang] : null; }                 // no fallback: show nothing where the page shows nothing
    function w(k) { return (W[lang] || W.en)[k]; }
    function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
    function plain(s) { var d = document.createElement('div'); d.innerHTML = s || ''; return (d.textContent || '').toLowerCase(); }

    function load() {
      if (D) return Promise.resolve(D);
      if (!loading) {
        loading = fetch(DATA_URL, { credentials: 'same-origin' }).then(function (r) {
          if (!r.ok) throw new Error(r.status); return r.json();
        }).then(function (d) { D = d; return d; }, function (e) { loading = null; throw e; });
      }
      return loading;
    }

    function shell() {
      if (built) return;
      built = true;
      var st = document.createElement('style'); st.id = 'scf-css'; st.textContent = FCSS; document.head.appendChild(st);
      root = document.createElement('div');
      root.className = 'scf-root';
      root.innerHTML =
        '<div class="scf-scrim"></div>' +
        '<div class="scf-panel" id="scf-panel" role="dialog" aria-modal="true" aria-labelledby="scf-title" tabindex="-1">' +
          '<div class="scf-grab"><button type="button" class="scf-handle"></button></div>' +
          '<div class="scf-head"><h2 id="scf-title" tabindex="-1"></h2><button type="button" class="scf-x">×</button></div>' +
          '<div class="scf-body"></div>' +
          '<div class="scf-res"><div class="scf-det" id="scf-det" hidden></div>' +
            '<button type="button" class="scf-bar" aria-controls="scf-det" aria-expanded="false"></button>' +
            '<div class="scf-sr" role="status" aria-live="polite"></div>' +
            '<div class="scf-foot"></div></div>' +
        '</div>';
      document.body.appendChild(root);
      panel = root.querySelector('.scf-panel'); body = root.querySelector('.scf-body');
      res = root.querySelector('.scf-res'); bar = root.querySelector('.scf-bar');
      det = root.querySelector('.scf-det'); live = root.querySelector('.scf-sr');
      root.querySelector('.scf-scrim').addEventListener('click', close);
      root.querySelector('.scf-x').addEventListener('click', close);
      bar.addEventListener('click', function () { if (!bar.disabled) { expanded = !expanded; paintResult(); } });
      panel.addEventListener('keydown', onKey);
      body.addEventListener('click', onBodyClick);
      body.addEventListener('input', function (e) {
        if (e.target.classList.contains('scf-search')) { query = e.target.value; filter(); }
      });
      body.addEventListener('change', function (e) {
        if (e.target.classList.contains('scf-mem-cb')) setRemember(e.target.checked);
      });
      res.addEventListener('click', function (e) {
        if (e.target.closest('.scf-clear')) clearAll();
      });
      drag();
    }

    // ── open / close ──
    function toggle(btn) { if (root && root.classList.contains('open')) close(); else open(btn); }
    function open(btn) {
      opener = btn || document.activeElement;
      lang = currentLang();
      shell();
      restore();
      root.classList.add('open');
      if (opener && opener.setAttribute) opener.setAttribute('aria-expanded', 'true');
      chrome();
      if (!D) body.innerHTML = '<p class="scf-load">' + esc(w('loading')) + '</p>';
      load().then(function () { render(); }, function () {
        body.innerHTML = '<p class="scf-load">' + esc(w('error')) + ' <a href="' + esc(SC_URL.replace(/\?embed=1$/, '')) + '">' + esc(w('full')) + '</a></p>';
      });
      setTimeout(function () { var t = root.querySelector('#scf-title'); if (t) t.focus({ preventScroll: true }); }, 30);
    }
    function close() {
      if (!root || !root.classList.contains('open')) return;
      root.classList.remove('open');
      panel.style.transform = '';
      if (opener && opener.setAttribute) opener.setAttribute('aria-expanded', 'false');
      if (opener && opener.focus) opener.focus({ preventScroll: true });
    }
    function onKey(e) {
      if (e.key === 'Escape') { e.stopPropagation(); close(); return; }
      if (e.key !== 'Tab') return;
      var f = [].filter.call(panel.querySelectorAll('button,input,a[href],summary,[tabindex="0"]'), function (el) {
        return !el.disabled && el.offsetParent !== null;
      });
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && (document.activeElement === first || document.activeElement === panel || document.activeElement.id === 'scf-title')) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && root && root.classList.contains('open')) close(); });

    // bottom sheet: drag the handle or header down to close; a tap on the handle closes too
    function drag() {
      var y0 = null, t0 = 0, dy = 0, moved = false;
      function down(e) {
        if (window.innerWidth > 640 || e.target.closest('.scf-x')) return;
        y0 = e.clientY; t0 = Date.now(); dy = 0; moved = false;
        panel.style.transition = 'none';
        try { e.currentTarget.setPointerCapture(e.pointerId); } catch (x) {}
      }
      function move(e) {
        if (y0 === null) return;
        dy = Math.max(0, e.clientY - y0);
        if (dy > 4) moved = true;
        panel.style.transform = 'translateY(' + dy + 'px)';
      }
      function up(e) {
        if (y0 === null) return;
        var v = dy / Math.max(1, Date.now() - t0);
        y0 = null; panel.style.transition = '';
        var tapHandle = !moved && e.target.closest && e.target.closest('.scf-grab');
        if (dy > 90 || v > 0.6 || tapHandle) close(); else panel.style.transform = '';
      }
      [root.querySelector('.scf-grab'), root.querySelector('.scf-head')].forEach(function (el) {
        el.addEventListener('pointerdown', down);
        el.addEventListener('pointermove', move);
        el.addEventListener('pointerup', up);
        el.addEventListener('pointercancel', function () { y0 = null; panel.style.transition = ''; panel.style.transform = ''; });
      });
      root.querySelector('.scf-handle').addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); close(); } });
    }

    // ── remember (context toggles only, off by default) ──
    function remembered() { try { var v = localStorage.getItem(MEM_KEY); return v ? JSON.parse(v) : null; } catch (e) { return null; } }
    function restore() {
      var m = remembered();
      if (m && !Object.keys(ctx).length && !restore.done) m.forEach(function (k) { ctx[k] = true; });
      restore.done = true;
    }
    function setRemember(on) {
      try { if (on) localStorage.setItem(MEM_KEY, JSON.stringify(Object.keys(ctx))); else localStorage.removeItem(MEM_KEY); } catch (e) {}
    }
    function saveCtx() { if (remembered()) setRemember(true); }

    // ── render ──
    function chrome() {
      root.querySelector('#scf-title').textContent = LABELS[lang].title;
      root.querySelector('.scf-x').setAttribute('aria-label', LABELS[lang].close);
      root.querySelector('.scf-handle').setAttribute('aria-label', w('handle'));
    }
    function visible(key) {
      var s = D.symptoms[key];
      return !s.showIf || s.showIf.some(function (c) { return ctx[c]; });
    }
    function render() {
      if (!D) return;
      chrome();
      var h = '<p class="scf-note">' + tx(D.ui.privacy) + '</p>';
      h += '<h3 class="scf-h3" id="scf-ctx-h">' + tx(D.ui.context_title) + '</h3><div class="scf-chips" role="group" aria-labelledby="scf-ctx-h">';
      D.contexts.forEach(function (c) {
        var sub = tn(c.sub);
        h += '<button type="button" class="scf-chip" data-ctx="' + c.id + '" aria-pressed="' + (!!ctx[c.id]) + '">' + tx(c.label) +
          (sub ? '<span class="scf-cs">' + sub + '</span>' : '') + '</button>';
      });
      h += '</div><label class="scf-mem"><input type="checkbox" class="scf-mem-cb"' + (remembered() ? ' checked' : '') + '><span>' +
        esc(w('remember')) + '<small>' + esc(w('rememberNote')) + '</small></span></label>';
      h += '<h3 class="scf-h3" id="scf-sym-h">' + tx(D.ui.symptoms_title) + '</h3>';
      h += '<input type="search" class="scf-search" aria-label="' + esc(w('search')) + '" placeholder="' + esc(w('search')) + '" value="' + esc(query) + '" autocomplete="off">';
      D.groups.forEach(function (g, gi) {
        var openG = openGroups[g.id] !== false;
        h += '<div class="scf-group" data-g="' + g.id + '"><button type="button" class="scf-gh" aria-expanded="' + openG + '" aria-controls="scf-gb-' + gi + '">' +
          '<span aria-hidden="true">' + g.icon + '</span><span>' + tx(g.label) + '</span><span class="scf-n"></span><span class="scf-cv" aria-hidden="true">▾</span></button>' +
          '<div class="scf-gb" id="scf-gb-' + gi + '"' + (openG ? '' : ' hidden') + '><div class="scf-chips" role="group" aria-label="' + esc(plain(tx(g.label))) + '">';
        g.symptoms.forEach(function (k) {
          h += '<button type="button" class="scf-chip" data-sym="' + k + '" aria-pressed="' + (!!picked[k]) + '" aria-controls="scf-q-' + k + '">' + tx(D.symptoms[k].label) + '</button>';
        });
        h += '</div>';
        g.symptoms.forEach(function (k) { h += '<div class="scf-q" id="scf-q-' + k + '" hidden></div>'; });
        h += '</div></div>';
      });
      h += '<p class="scf-empty" hidden>' + esc(w('nomatch')) + '</p>';
      h += '<details class="scf-lim"><summary>' + tx(D.limits.title) + '</summary>';
      D.limits.items.forEach(function (it) { h += '<p><strong>' + tx(it.lead) + '</strong> ' + (tn(it.text) || '') + '</p>'; });
      h += '</details>';
      body.innerHTML = h;
      D.groups.forEach(function (g) { g.symptoms.forEach(questions); });
      root.querySelector('.scf-foot').innerHTML = '<b>' + tx(D.limits.items[0].lead) + '</b>' +
        '<a href="' + esc(SC_URL.replace(/\?embed=1$/, '')) + '">' + esc(w('full')) + '</a>' +
        '<button type="button" class="scf-clear">' + tx(D.ui.clear_all) + '</button>';
      filter(); update(true);
    }
    // the modifier questions under a ticked symptom, as on the page
    function questions(k) {
      var box = document.getElementById('scf-q-' + k);
      if (!box) return;
      if (!picked[k]) { box.hidden = true; box.innerHTML = ''; return; }
      var s = D.symptoms[k], mods = picked[k].mods, h = '<div class="scf-q-t">' + tx(s.label) + '</div>';
      if (tn(s.sub)) h += '<p class="scf-q-s">' + tn(s.sub) + '</p>';
      if (tn(s.desc)) h += '<p class="scf-q-d">' + tn(s.desc) + '</p>';
      s.mods.forEach(function (m) {
        var lid = 'scf-ql-' + m.name, radio = m.type === 'radio';
        if (m.label) h += '<div class="scf-q-l" id="' + lid + '">' + tx(m.label) + '</div>';
        h += '<div class="scf-chips" role="' + (radio ? 'radiogroup' : 'group') + '" ' +
          (m.label ? 'aria-labelledby="' + lid + '"' : 'aria-label="' + esc(plain(tx(s.label))) + '"') + (m.label ? '' : ' style="margin-top:10px"') + '>';
        m.options.forEach(function (o) {
          var on = (mods[m.name] || []).indexOf(o.value) >= 0;
          h += '<button type="button" class="scf-opt" data-k="' + k + '" data-m="' + m.name + '" data-v="' + o.value + '" ' +
            (radio ? 'role="radio" aria-checked="' + on + '"' : 'aria-pressed="' + on + '"') + '>' + tx(o.label) + '</button>';
        });
        h += '</div>';
      });
      box.innerHTML = h; box.hidden = false;
    }
    function onBodyClick(e) {
      var b = e.target.closest('button');
      if (!b || !D) return;
      if (b.dataset.ctx) {
        var c = b.dataset.ctx;
        if (ctx[c]) delete ctx[c]; else ctx[c] = true;
        b.setAttribute('aria-pressed', !!ctx[c]);
        Object.keys(picked).forEach(function (k) { if (!visible(k)) { delete picked[k]; questions(k); } });   // page unticks hidden cards
        saveCtx(); filter(); update();
      } else if (b.dataset.sym) {
        var k = b.dataset.sym;
        if (picked[k]) delete picked[k]; else picked[k] = { mods: {} };
        b.setAttribute('aria-pressed', !!picked[k]);
        questions(k); update();
      } else if (b.classList.contains('scf-opt')) {
        var p = picked[b.dataset.k]; if (!p) return;
        var m = b.dataset.m, v = b.dataset.v, radio = b.getAttribute('role') === 'radio', cur = p.mods[m] || [];
        if (radio) cur = cur[0] === v ? [] : [v];
        else cur = cur.indexOf(v) >= 0 ? cur.filter(function (x) { return x !== v; }) : cur.concat([v]);
        // keep the page's DOM order of values
        var order = []; D.symptoms[b.dataset.k].mods.forEach(function (mm) { if (mm.name === m) mm.options.forEach(function (o) { order.push(o.value); }); });
        cur.sort(function (a, c2) { return order.indexOf(a) - order.indexOf(c2); });
        if (cur.length) p.mods[m] = cur; else delete p.mods[m];
        [].forEach.call(b.parentNode.querySelectorAll('.scf-opt'), function (o) {
          o.setAttribute(radio ? 'aria-checked' : 'aria-pressed', cur.indexOf(o.dataset.v) >= 0);
        });
        update();
      } else if (b.classList.contains('scf-gh')) {
        var g = b.parentNode.dataset.g, nowOpen = b.getAttribute('aria-expanded') !== 'true';
        openGroups[g] = nowOpen; b.setAttribute('aria-expanded', nowOpen);
        b.nextElementSibling.hidden = !nowOpen;
      }
    }
    // search + context-dependent symptoms
    function filter() {
      var q = query.trim().toLowerCase(), any = false;
      D.groups.forEach(function (g) {
        var el = body.querySelector('.scf-group[data-g="' + g.id + '"]'), shown = 0;
        g.symptoms.forEach(function (k) {
          var s = D.symptoms[k], chip = el.querySelector('.scf-chip[data-sym="' + k + '"]');
          var hay = q ? plain(tx(s.label) + ' ' + (tn(s.sub) || '') + ' ' + s.label.en + ' ' + (s.sub ? s.sub.en : '')) : '';
          var ok = visible(k) && (!q || hay.indexOf(q) >= 0);
          chip.hidden = !ok;
          if (ok) shown++;
        });
        el.hidden = !shown;
        if (shown) any = true;
        var gh = el.querySelector('.scf-gh'), gb = el.querySelector('.scf-gb');
        var openG = q ? true : openGroups[g.id] !== false;
        gh.setAttribute('aria-expanded', openG); gb.hidden = !openG;
      });
      body.querySelector('.scf-empty').hidden = any;
    }
    function update(silent) {
      var out = scTriage(D, ctx, picked), per = {};
      out.results.forEach(function (r) { per[r.key] = r.tier; });
      [].forEach.call(body.querySelectorAll('.scf-chip[data-sym]'), function (c) { c.dataset.t = per[c.dataset.sym] || ''; });
      D.groups.forEach(function (g) {
        var n = g.symptoms.filter(function (k) { return picked[k]; }).length;
        var el = body.querySelector('.scf-group[data-g="' + g.id + '"] .scf-n');
        if (el) el.textContent = n ? n : '';
      });
      if (out.tier !== lastTier && out.tier === 0) expanded = false;
      lastTier = out.tier;
      paintResult(out, silent);
    }
    function relevant() {
      var st = { ctx: ctx, syms: picked, n: 0, cur: null };
      for (var i = 0; i < D.related.length; i++) if (!D.related[i].when || scTest(D.related[i].when, st)) return D.related[i];
      return null;
    }
    function paintResult(out, silent) {
      if (!D) return;
      out = out || scTriage(D, ctx, picked);
      var t = out.tier, T = D.tiers[t];
      res.dataset.t = t;
      var head = t ? tx(T.head) : tx(D.ui.none_head), sub = t ? tx(T.sub) : tx(D.ui.none_msg);
      bar.innerHTML = '<span aria-hidden="true">' + (t ? T.emoji : '•') + '</span><span class="scf-bt"><span class="scf-bh">' + head +
        '</span><span class="scf-bs">' + sub + '</span></span><span class="scf-cv" aria-hidden="true">▴</span>';
      bar.disabled = !t;
      if (!t) expanded = false;
      bar.setAttribute('aria-expanded', expanded);
      bar.setAttribute('aria-label', plain(head) + '. ' + plain(sub) + (t ? '. ' + w(expanded ? 'hide' : 'show') : ''));
      bar.title = t ? w(expanded ? 'hide' : 'show') : '';
      if (!silent) {
        live.setAttribute('aria-live', t === 4 ? 'assertive' : 'polite');
        live.textContent = plain(head);
      }
      if (!t || !expanded) { det.hidden = true; det.innerHTML = ''; return; }
      var h = '<h3>' + tx(D.ui.what_to_do) + '</h3><ul>';
      (T.actions[lang] || T.actions.en).forEach(function (a) { h += '<li>' + a + '</li>'; });
      h += '</ul>';
      var rs = out.results.slice().sort(function (a, b) { return b.tier - a.tier; });   // stable: same order as the page
      if (rs.length) {
        h += '<h3>' + tx(D.ui.what_triggered) + '</h3>';
        rs.forEach(function (r) { h += '<p class="scf-why"><strong>' + TIER_NAME[r.tier] + '</strong> — ' + esc(r.reason) + '</p>'; });
      }
      var B = D.bring;
      h += '<h3>' + tx(B.title) + '</h3><p>' + tx(B.intro) + '</p><ul>';
      B.items.forEach(function (i) { h += '<li>' + tx(i) + '</li>'; });
      h += '</ul><p class="scf-drive"><strong>' + tx(B.drive_title) + '</strong><br>' + tx(B.drive_text) + '</p>';
      var rel = relevant();
      if (rel) h += '<p>' + esc(w('readmore')) + ': <a href="' + esc(new URL('../guides/' + rel.href, ME).href) + '">' + esc(rel.title) + '</a></p>';
      det.innerHTML = h; det.hidden = false;
    }
    function clearAll() {
      ctx = {}; picked = {}; query = ''; expanded = false;
      saveCtx(); render();
    }
    function relang() {
      if (!built) return;
      var l = currentLang();
      if (l === lang) return;
      lang = l; chrome();
      if (D) render();
    }
    return { toggle: toggle, open: open, close: close, relang: relang };
  })();

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', build);
  } else {
    build();
  }
})();
