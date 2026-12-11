/* Calculator UI layer (Nov 18 2026), paired with assets/calc-ui.css. Loaded on every calculator page by
   build_calc_app.py as a fingerprinted copy (assets/calc-ui.<hash>.js). Adds, without touching any
   calculator's own logic:
   1. a single Units row (consecutive .unit-toggle-wrap blocks grouped into .cu-units);
   2. a folded "Formula, sources & limitations" note for long .calc-disclaimer paragraphs;
   3. collapsible calculators on pages with two or more: each shows only its numbered title until tapped
      (a #hash link, or "Expand all", opens them);
   4. a "Sample data" button per calculator that fills the empty-looking fields with the page's own
      example values (the "e.g." placeholders), marks them amber, and a "Clear" button that restores
      the previous values. Sample values are never saved to the shared patient store
      (wgmr-rx-patient, assets/calc-handoff.js). Vanilla JS, no dependencies. */
(function () {
  'use strict';
  // Reject missing values before URL construction; String(null) becomes a real /null request.
  function validLink(value) {
    return typeof value === 'string' && value.trim() !== '' &&
      !/(^|[/?#=&])(?:null|undefined|none)(?=$|[/?#=&.]|%23)/i.test(value);
  }
  var d = document, KEY = 'wgmr-rx-patient';
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function vis(e) { return !!(e && e.getClientRects().length); }
  // Calculator units: the standard cards, plus pages built with their own tool boxes (ketoanalogue plan
  // check, magnesium replacement) and any box marked data-calc-unit (dialysis prescription).
  var UNIT = '.calc-wrap, .calc-card, .kapc-tool, .mgc-panel, [data-calc-unit], section.calc';
  var SAMPLES = /*__CALC_SAMPLES__*/ {};
  function pageSamples() { return SAMPLES[location.pathname.replace(/^\//, '').replace(/\.html$/, '')] || []; }
  var CHEV = '<svg class="cx-chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
  var ICON_SAMPLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h6M10 3v6L4.5 18.5A2 2 0 0 0 6.2 21h11.6a2 2 0 0 0 1.7-2.5L14 9V3"/><path d="M7 15h10"/></svg>';
  var ICON_CLEAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/></svg>';

  function init() {
    var main = d.querySelector('main') || d.body;
    var units = $$(UNIT, main).filter(function (u) {
      return !u.parentElement.closest(UNIT);
    });

    // 1. Units row
    units.forEach(function (u) {
      var run = [];
      Array.prototype.slice.call(u.children).concat([null]).forEach(function (c) {
        if (c && c.classList.contains('unit-toggle-wrap')) { run.push(c); return; }
        if (run.length > 1) {
          var row = d.createElement('div'); row.className = 'cu-units';
          run[0].parentNode.insertBefore(row, run[0]);
          run.forEach(function (x) { row.appendChild(x); });
        }
        run = [];
      });
    });

    // 2. Folded formula / sources note
    $$('p.calc-disclaimer', main).forEach(function (p) {
      if (p.closest('details') || (p.textContent || '').length < 140) return;
      var det = d.createElement('details'); det.className = 'cu-fine';
      det.innerHTML = '<summary>Formula, sources &amp; limitations</summary>';
      p.parentNode.insertBefore(det, p); det.appendChild(p);
    });
    window.addEventListener('beforeprint', function () {
      $$('details.cu-fine').forEach(function (x) { x.setAttribute('open', ''); });
    });

    // 4. Sample data (before collapsing, so the bar sits inside each card)
    var roots = units.length ? units : $$('#calculator, #toolkit', main).slice(0, 1);
    if (!roots.length) roots = $$('main section, main > div', d).filter(function (s) { return s.querySelector('input, select, textarea'); }).slice(0, 1);
    roots.forEach(function (root, i) {
      var samples = pageSamples(), sample = root.id && samples.filter(function (s) { return s.unit === root.id; })[0];
      addSample(root, sample || (samples[i] && !samples[i].unit ? samples[i] : null));
    });

    // 3. Collapse
    if (units.length > 1) collapse(main, units);
  }

  /* ── Collapsible calculators ─────────────────────────────────────────── */
  function collapse(main, units) {
    var heads = $$('h2, h3', main).filter(function (h) { return !h.closest(UNIT + ', .cx-unit'); });
    var made = [];
    units.forEach(function (u, i) {
      var prev = units[i - 1], h = null;
      // A non-standard box that opens with its own heading (h2/h3) is titled by it, not by a heading above it.
      var own = !u.matches('.calc-wrap, .calc-card') && u.firstElementChild && /^H[23]$/.test(u.firstElementChild.tagName) ? u.firstElementChild : null;
      if (!own) heads.forEach(function (x) {
        var before = x.compareDocumentPosition(u) & Node.DOCUMENT_POSITION_FOLLOWING;
        var afterPrev = !prev || (prev.compareDocumentPosition(x) & Node.DOCUMENT_POSITION_FOLLOWING);
        if (before && afterPrev) h = x;
      });
      var top = u;
      if (h) { while (top.parentNode && top.parentNode !== h.parentNode) top = top.parentNode; }
      if (!h || top.parentNode !== h.parentNode) { h = null; top = u; }
      var box = d.createElement('div'); box.className = 'cx-unit';
      var head;
      if (h) {
        head = h;
        h.parentNode.insertBefore(box, h);
        var body = d.createElement('div'); body.className = 'cx-body';
        var n = h.nextSibling;
        box.appendChild(h); box.appendChild(body);
        while (n) { var nx = n.nextSibling; body.appendChild(n); if (n === top) break; n = nx; }
      } else if (own) {
        head = own;
        $$('.mgc-step', own).forEach(function (x) { x.remove(); });
        // drop a hand-typed number ("1 — spKt/V") since the index adds its own
        if (own.firstChild && own.firstChild.nodeType === 3) own.firstChild.nodeValue = own.firstChild.nodeValue.replace(/^\s*\d+\s*[—–·.-]\s*/, '');
        own.style.color = ''; own.style.margin = '';
        u.parentNode.insertBefore(box, u);
        var b3 = d.createElement('div'); b3.className = 'cx-body';
        box.appendChild(own); box.appendChild(b3); b3.appendChild(u);
      } else {
        head = d.createElement('h3');
        var lead = u.querySelector('h3, h4, .calc-title');
        head.textContent = lead ? lead.textContent : 'Calculator ' + (i + 1);
        u.parentNode.insertBefore(box, u);
        var b2 = d.createElement('div'); b2.className = 'cx-body';
        box.appendChild(head); box.appendChild(b2); b2.appendChild(u);
      }
      var title = d.createElement('span'); title.className = 'cx-title';
      while (head.firstChild) title.appendChild(head.firstChild);
      head.classList.add('cx-head');
      head.setAttribute('role', 'button'); head.setAttribute('tabindex', '0'); head.setAttribute('aria-expanded', 'false');
      head.innerHTML = '<span class="cx-num">' + (i + 1) + '</span>';
      head.appendChild(title); head.insertAdjacentHTML('beforeend', CHEV);
      if (head.id && !box.id) { box.id = head.id; head.removeAttribute('id'); }
      head.addEventListener('click', function () { toggle(box); });
      head.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(box); }
      });
      made.push(box);
    });

    var bar = d.createElement('div'); bar.className = 'cx-bar';
    bar.innerHTML = '<span>' + made.length + ' calculators · tap one to open</span><button type="button">Expand all</button>';
    made[0].parentNode.insertBefore(bar, made[0]);
    var btn = bar.querySelector('button');
    btn.addEventListener('click', function () {
      var open = !made.every(function (b) { return b.classList.contains('cx-open'); });
      made.forEach(function (b) { set(b, open); });
    });
    function sync() {
      btn.textContent = made.every(function (b) { return b.classList.contains('cx-open'); }) ? 'Collapse all' : 'Expand all';
    }
    function set(b, open) {
      b.classList.toggle('cx-open', open);
      b.querySelector('.cx-head').setAttribute('aria-expanded', open ? 'true' : 'false');
      sync();
    }
    function toggle(b) { set(b, !b.classList.contains('cx-open')); }
    function openFor(hash) {
      if (!hash || hash.length < 2) return;
      var t; try { t = d.getElementById(decodeURIComponent(hash.slice(1))); } catch (e) { return; }
      if (!t) return;
      var hit = made.filter(function (b) { return b === t || b.contains(t) || t.contains(b); });
      if (!hit.length) return;
      hit.forEach(function (b) { set(b, true); });
      setTimeout(function () { (t.contains(hit[0]) ? hit[0] : t).scrollIntoView({ block: 'start' }); }, 30);
    }
    openFor(location.hash);
    window.addEventListener('hashchange', function () { openFor(location.hash); });
    d.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"]');
      if (a) openFor(a.getAttribute('href'));
    });
    window.addEventListener('beforeprint', function () { made.forEach(function (b) { set(b, true); }); });
  }

  /* ── Sample data ─────────────────────────────────────────────────────── */
  function exampleOf(inp) {
    var p = (inp.getAttribute('placeholder') || '').trim().replace(/\u2212/g, '-').replace(/^e\.g\.\s*\+/i, 'e.g. '), m;
    if ((m = p.match(/^(?:e\.?\s?g\.?|eg|ex\.?)[:\s]*(-?[\d,]*\.?\d+)/i))) return m[1].replace(/,/g, '');
    if (/^-?\d+(\.\d+)?$/.test(p) && Number(p) !== 0) return p;   // a bare 0 is a default, not an example
    return null;
  }
  function fields(root) {
    var out = [], dates = [], defSel = [];
    $$('input, select', root).forEach(function (e) {
      if (e.disabled || e.readOnly || !vis(e)) return;
      if (e.closest('.cs-bar')) return;
      var t = (e.type || '').toLowerCase();
      if (e.tagName === 'SELECT') {
        var opts = Array.prototype.slice.call(e.options).filter(function (o) { return o.value !== '' && !o.disabled; });
        var mid = opts.length ? opts[opts.length > 2 ? Math.floor((opts.length - 1) / 2) : 0].value : null;
        if (e.value === '' && mid != null) out.push({ el: e, v: mid });
        else if (mid != null && opts.length > 2 && e.selectedIndex <= 0 && e.value !== mid) defSel.push({ el: e, v: mid });
      } else if (t === 'number' || t === 'text' || t === 'tel' || t === '') {
        var v = exampleOf(e); if (v != null) out.push({ el: e, v: v });
      } else if (t === 'date' && !e.value) {
        dates.push(e);
      } else if (t === 'radio') {
        var g = e.name && root.querySelectorAll('input[type=radio][name="' + e.name + '"]');
        if (g && !Array.prototype.some.call(g, function (r) { return r.checked; }) && g[0] === e) out.push({ el: e, radio: true });
      }
    });
    // dates: today, except a baseline / earlier / start date, which gets one year ago
    dates.forEach(function (e) {
      var lab = ((e.closest('.calc-field') || e.parentNode).textContent || '') + ' ' + e.id;
      var dt = new Date();
      if (/baseline|previous|prior|earlier|first|start|initial|creat|old/i.test(lab)) dt.setFullYear(dt.getFullYear() - 1);
      var pad = function (n) { return (n < 10 ? '0' : '') + n; };
      out.push({ el: e, v: dt.getFullYear() + '-' + pad(dt.getMonth() + 1) + '-' + pad(dt.getDate()) });
    });
    // score-type calculators (no numbers to fill): move pre-set selects to a middle answer
    if (!out.some(function (f) { return f.el.tagName === 'INPUT'; })) out = out.concat(defSel);
    if (!out.length) {
      $$('input[type=checkbox]', root).filter(vis).slice(0, 2).forEach(function (c) { if (!c.checked) out.push({ el: c, check: true }); });
    }
    return out;
  }
  function fire(e) {
    e.dispatchEvent(new Event('input', { bubbles: true }));
    e.dispatchEvent(new Event('change', { bubbles: true }));
  }
  function runButton(root) {
    var b = $$('button, input[type=button], input[type=submit]', root).filter(function (x) {
      return vis(x) && (x.hasAttribute('data-run') || /\b(calculate|compute|run|estimate|assess|score|check|interpret|analy[sz]e|evaluate|predict|classify|plot|generate|get|recommend|recommendation|decide|count|sort|project|convert|compare|build|plan|summari[sz]e|balance|schedule|simulate|review|screen)\b/i.test(x.textContent || x.value || '')) &&
        !/\b(reset|clear|print|pdf|copy|share)\b/i.test(x.textContent || x.value || '') && !x.closest('.cs-bar');
    })[0];
    if (b) b.click();
  }
  function addSample(root, defined) {
    var node = root.querySelector('script.calc-sample[type="application/json"]'), sample = defined || null;
    if (node) { try { sample = JSON.parse(node.textContent); } catch (e) { console.error('Invalid calculator sample', e); } }
    if (!sample && !fields(root).length) return;
    // planners built around many dates (catheter timelines, intervention logs) have no meaningful sample
    if (!sample && $$('input[type=date]', root).length > 3) return;
    // the page already offers its own worked examples
    if (!sample && $$('button', root).some(function (b) { return /^\s*(example|sample|try an example|load example)/i.test(b.textContent || ''); })) return;
    var bar = d.createElement('div'); bar.className = 'cs-bar';
    // A curated sample may offer more scenarios in "alt" (each with a short "button" label): one button each.
    var variants = sample ? [sample].concat(sample.alt || []) : [null];
    bar.innerHTML = '<span class="cs-note" hidden>Sample values, not a real patient</span>' +
      variants.map(function (v, k) { return '<button type="button" class="cs-btn cs-fill" data-cs-v="' + k + '" title="Fill this calculator with example values">' + ICON_SAMPLE + (v && v.button ? v.button.replace(/[<&]/g, '') : 'Sample data') + '</button>'; }).join('') +
      '<button type="button" class="cs-btn cs-clear" hidden>' + ICON_CLEAR + 'Clear sample</button>';
    // in a card: at the top; in a plain section: just above the first block that holds a field
    var at = root.firstChild;
    if (!root.matches('.calc-wrap, .calc-card')) {
      at = Array.prototype.slice.call(root.children).filter(function (c) { return c.querySelector('input, select, textarea'); })[0] || root.firstChild;
    }
    root.insertBefore(bar, at);
    var fillBtns = $$('.cs-fill', bar), fillBtn = fillBtns[0], clr = bar.querySelector('.cs-clear'), note = bar.querySelector('.cs-note');
    var marked = [], added = [], toggles = [], preserved = [], hookState, resultState = [];
    function remember(e) {
      if (marked.some(function (m) { return m.el === e; })) return;
      marked.push({ el: e, prev: e.value, prevChecked: e.checked, sampleAttr: e.hasAttribute('data-rcm-sample') });
      e.setAttribute('data-rcm-sample', '');
    }
    function sampleDate(v) {
      var m = typeof v === 'string' && v.match(/^today(?:([+-]\d+)d)?(T\d{2}:\d{2})?$/);
      if (!m) return v;
      var now = new Date(), dt = new Date(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()));
      dt.setUTCDate(dt.getUTCDate() + (m[1] ? Number(m[1]) : 0));
      return dt.toISOString().slice(0, 10) + (m[2] || '');
    }
    function captureSample() {
      var results = $$('.calc-result-box, [id$="result"], [id$="results"], [id$="out"], [id$="output"], .out, .mgc-out, [aria-live]', root).filter(function (e) { return !e.querySelector('input, select, textarea') && !e.closest('.cs-bar, .cv-acts'); });
      resultState = results.filter(function (e) { return !results.some(function (p) { return p !== e && p.contains(e); }); }).map(function (e) { return { el: e, html: e.innerHTML, cls: e.className, style: e.getAttribute('style'), hidden: e.hidden }; });
      if (root.rcmSample && root.rcmSample.capture) hookState = root.rcmSample.capture();
      $$('input, select, textarea', root).forEach(remember);
      toggles = $$('.unit-btn.active', root);
      preserved = (sample.preserve || []).map(function (sel) { var host = root.querySelector(sel); return { host: host, children: host ? Array.prototype.slice.call(host.childNodes) : [] }; });
    }
    function curated() {
      captureSample();
      (sample.click || []).forEach(function (sel) { var e = root.querySelector(sel); if (e) e.click(); });
      (sample.rows || []).forEach(function (row) {
        var host = root.querySelector(row.container), button = root.querySelector(row.add);
        if (!host || !button) throw new Error('Sample row controls missing');
        if (row.reset) while (host.firstChild) host.removeChild(host.firstChild);
        var attempts = 0;
        while (host.children.length < row.count && attempts++ < row.count) {
          var before = Array.prototype.slice.call(host.children); button.click();
          Array.prototype.slice.call(host.children).filter(function (e) { return before.indexOf(e) < 0; }).forEach(function (e) { added.push(e); });
        }
      });
      // Mark ALL fields before the first event: handoff handlers scan sibling fields too.
      $$('input, select, textarea', root).forEach(remember);
      (sample.values || []).forEach(function (item) {
        var e = item.id ? d.getElementById(item.id) : (item.selector ? root.querySelector(item.selector) : $$('input, select, textarea', root)[item.field]);
        if (!e || !root.contains(e)) throw new Error('Sample field missing: ' + (item.id || item.selector));
        remember(e);
        if (e.type === 'checkbox' || e.type === 'radio') e.checked = !!item.value;
        else e.value = sampleDate(item.value);
        fire(e);
      });
      if (root.rcmSample && root.rcmSample.fill) root.rcmSample.fill();
      $$('input, select, textarea', root).forEach(remember);
      (sample.actions || []).forEach(function (sel) { var e = root.querySelector(sel); if (e) e.click(); });
      (sample.run || []).forEach(function (sel) { var e = root.querySelector(sel); if (e) e.click(); });
      if (!sample.run) runButton(root);
      note.textContent = sample.label || 'Sample values, not a real patient';
    }
    function sampleTransaction(fn) {
      var active = window.__rcmSampleActive;
      window.__rcmSampleActive = true;
      try { fn(); } finally { window.__rcmSampleActive = active; }
    }
    function showFill(on) { fillBtns.forEach(function (b) { b.hidden = !on; }); }
    fillBtns.forEach(function (btn) { btn.addEventListener('click', function () { sampleTransaction(function () {
      if (variants[0]) sample = variants[+btn.getAttribute('data-cs-v')] || variants[0];
      var keep = null; try { keep = localStorage.getItem(KEY); } catch (e) {}
      if (sample) {
        try { curated(); } finally {
          try { if (keep == null) localStorage.removeItem(KEY); else localStorage.setItem(KEY, keep); } catch (e) {}
        }
        clr.hidden = false; note.hidden = false; showFill(false); return;
      }
      var list = fields(root), round = 0;
      // fill in two passes: a select can reveal more fields
      while (list.length && round < 3) {
        list.forEach(function (f) {
          var e = f.el;
          if (f.radio || f.check) { marked.push({ el: e, prevChecked: e.checked }); e.checked = true; }
          else { marked.push({ el: e, prev: e.value }); e.value = f.v; }
          e.setAttribute('data-rcm-sample', '');
          fire(e);
        });
        round++; list = fields(root).filter(function (f) { return !f.el.hasAttribute('data-rcm-sample'); });
      }
      runButton(root);
      try { if (keep == null) localStorage.removeItem(KEY); else localStorage.setItem(KEY, keep); } catch (e) {}
      clr.hidden = false; note.hidden = false; showFill(false);
    }); }); });
    clr.addEventListener('click', function () { sampleTransaction(function () {
      var keep = null; try { keep = localStorage.getItem(KEY); } catch (e) {}
      if (sample) {
        (sample.clear || []).forEach(function (sel) { var e = root.querySelector(sel); if (e) e.click(); });
        preserved.forEach(function (p) { if (p.host) { while (p.host.firstChild) p.host.removeChild(p.host.firstChild); p.children.forEach(function (c) { p.host.appendChild(c); }); } }); preserved = [];
        toggles.forEach(function (e) { if (!e.classList.contains('active')) e.click(); });
        added.forEach(function (e) { e.remove(); }); added = [];
        marked.forEach(function (m) {
          if (!m.el.isConnected || !m.el.hasAttribute('data-rcm-sample')) return;
          m.el.value = m.prev; m.el.checked = m.prevChecked; fire(m.el);
        });
        // Some handlers derive sibling fields. Restore the original field state after recomputing.
        marked.forEach(function (m) { if (m.el.isConnected && m.el.hasAttribute('data-rcm-sample')) { m.el.value = m.prev; m.el.checked = m.prevChecked; } });
        marked.forEach(function (m) { if (!m.sampleAttr) m.el.removeAttribute('data-rcm-sample'); });
        marked = [];
      }
      marked.reverse().forEach(function (m) {
        if (!m.el.hasAttribute('data-rcm-sample')) return;
        if ('prevChecked' in m) m.el.checked = m.prevChecked; else m.el.value = m.prev;
        m.el.removeAttribute('data-rcm-sample'); fire(m.el);
      });
      marked = [];
      if (!sample) runButton(root);
      else {
        if (root.rcmSample && root.rcmSample.restore) root.rcmSample.restore(hookState);
        resultState.forEach(function (s) { s.el.innerHTML = s.html; s.el.className = s.cls; s.el.hidden = s.hidden; if (s.style == null) s.el.removeAttribute('style'); else s.el.setAttribute('style', s.style); });
        resultState = [];
      }
      try { if (keep == null) localStorage.removeItem(KEY); else localStorage.setItem(KEY, keep); } catch (e) {}
      clr.hidden = true; note.hidden = true; showFill(true);
    }); });
    // Native Example/Fixture controls share the same isolation and restore lifecycle.
    // Capture before the page's handler; leave its selected scenario and arithmetic intact.
    root.addEventListener('click', function (event) {
      var button = event.target.closest && event.target.closest('button');
      if (!sample || !button || button.closest('.cs-bar') || window.__rcmSampleActive || !/\b(example|fixture|sample)\b/i.test(button.textContent || '')) return;
      if (!fillBtn.hidden) captureSample();
      var active = window.__rcmSampleActive, keep = null;
      try { keep = localStorage.getItem(KEY); } catch (e) {}
      window.__rcmSampleActive = true;
      Promise.resolve().then(function () {
        $$('input, select, textarea', root).forEach(remember);
        window.__rcmSampleActive = active;
        try { if (keep == null) localStorage.removeItem(KEY); else localStorage.setItem(KEY, keep); } catch (e) {}
        note.textContent = 'Sample: ' + (button.textContent || 'worked example').trim();
        clr.hidden = false; note.hidden = false; showFill(false);
      });
    }, true);
    // a field the user edits is theirs again
    root.addEventListener('input', function (e) { if (e.isTrusted && e.target.removeAttribute) e.target.removeAttribute('data-rcm-sample'); }, true);
    root.addEventListener('change', function (e) { if (e.isTrusted && e.target.removeAttribute) e.target.removeAttribute('data-rcm-sample'); }, true);
  }

  /* ── Calculator redesign (Dec 1 2026, the default since Dr. Rivero approved it). The pre-paint snippet in the
     CALC-UI head block (build_calc_app.py V2_FLAG) puts .calc-v2 on <html> for every visitor; ?panel=1 adds
     .calc-panel (the phone/tablet flyout from guides/calculators.html). Hidden escape hatch for debugging only:
     ?v2=0 or localStorage rcm-calc-v2 = "0" shows the old layout. Never changes a calculation: it moves the
     page's own result box into a side column or bottom bar, and adds a placeholder, a "recalculate" marker,
     Copy result and Print summary, a tool-first header, How to use, and the learn rail + drawers. */
  var H = d.documentElement;
  // calc-v2 builds its own rail + drawers, so the site rail (assets/guide-rail.js, loaded after this file) stands down
  if (H.classList.contains('calc-v2')) window.__rcmRail = true;
  function v2() {
    if (!H.classList.contains('calc-v2') || H.hasAttribute('data-cv-done')) return;
    H.setAttribute('data-cv-done', '');
    var panel = H.classList.contains('calc-panel');
    var main = d.querySelector('main') || d.body;
    var file = (location.pathname.split('/').pop() || '').replace(/\.html$/, '') + '.html';
    if (!/^\/guides\//.test(location.pathname)) file = location.pathname.replace(/\.html$/, '') + '.html';
    var h1 = d.querySelector('.hero h1, h1');
    var title = h1 ? h1.textContent.replace(/\s+/g, ' ').trim() : d.title;
    var shortTitle = h1 ? (h1.firstChild && h1.firstChild.nodeType === 3 ? h1.firstChild.nodeValue : h1.textContent).replace(/\s+/g, ' ').trim() : d.title;

    // Recently used (hrefs and titles only, never inputs)
    try {
      var R = JSON.parse(localStorage.getItem('rcm-calc-recent') || '[]').filter(function (x) { return x && x.h !== file; });
      R.unshift({ h: file, t: shortTitle, at: Date.now() });
      localStorage.setItem('rcm-calc-recent', JSON.stringify(R.slice(0, 12)));
    } catch (e) {}

    var units = $$(UNIT, main).filter(function (u) { return !u.parentElement.closest(UNIT); });
    var roots = units.length ? units : $$('#calculator, #toolkit', main).slice(0, 1);
    if (!roots.length) {   // a page built differently: the first section holding a field
      roots = $$('main section, main > div', d).filter(function (s) { return s.querySelector('input, select, textarea'); }).slice(0, 1);
    }

    // Calculator first: a single calculator section moves to the top of <main>
    var sec = roots.length === 1 ? roots[0].closest('main > section, main > div') : null;
    if (sec && sec.parentNode === main && sec !== main.firstElementChild && !sec.querySelector('.cx-unit')) {
      var first = Array.prototype.slice.call(main.children).filter(function (c) { return !/^(SCRIPT|STYLE)$/.test(c.tagName); })[0];
      if (first && first !== sec) main.insertBefore(sec, first);
    }

    // a site-wide eyebrow rule outranks any stylesheet selector; the compact title hides it inline
    $$('.hero .hero-tag').forEach(function (t) { t.style.setProperty('display', 'none', 'important'); });
    var single = roots.length === 1;
    var outs = [];
    // <meta name="rcm-calc-result" content="wide">: the page renders a long report of its own (prescription,
    // meal plan) in place, full width under the form; no side result column or result bar
    var wideRes = !!d.querySelector('meta[name="rcm-calc-result"][content="wide"]');
    if (wideRes) H.classList.add('cv-wide-res');
    else roots.forEach(function (root) { var o = enhance(root, single && !panel); if (o) outs.push(o); });

    // shared patient values line (calc-handoff.js prefilled something)
    var note = d.getElementById('rx-carry-note');
    if (note) {
      var st = {}; try { st = JSON.parse(localStorage.getItem('wgmr-rx-patient')) || {}; } catch (e) {}
      var parts = [], firstField = null;
      [['age', 'input[id$="-age"]', 'age'], ['sex', '[id$="-sex"]', 'sex'], ['egfr', 'input[id$="-egfr"]', 'eGFR'],
       ['heightCm', 'input[id$="-height"], input[id$="-ht"]', 'height', ' cm'], ['weightKg', 'input[id$="-weight"]', 'weight', ' kg'],
       ['scrMgdl', 'input[id$="-scr"], input[id$="-creat"]', 'creatinine', ' mg/dL']].forEach(function (f) {
        var e = d.querySelector(f[1]);
        if (e && st[f[0]] != null && String(e.value).trim() === String(st[f[0]])) {
          parts.push(f[2] + ' ' + st[f[0]] + (f[3] || '')); if (!firstField) firstField = e;
        }
      });
      if (parts.length) {
        note.className = 'cv-carry'; note.removeAttribute('style');
        note.innerHTML = '<span>Using ' + parts.join(', ') + ' from your last calculator</span> · <button type="button">change</button>';
        note.querySelector('button').addEventListener('click', function () { if (firstField) { firstField.focus(); firstField.select && firstField.select(); } });
      }
    }

    if (panel) panelMode(main, roots, file);
    else toolFirst(main, roots, outs.length === 1 && single ? outs[0] : null, file);
  }

  function resultOf(root) {
    var cand = $$('.calc-result-box, [id$="result"], [id*="-result"], [id$="Result"], .wkt-result, .calc-result, .result-box, [class*="result"]', root)
      .filter(function (e) { return !e.querySelector('input, select, textarea') && !e.closest('.cs-bar, .cv-out') && !e.matches('button, label, span, b, strong, em'); });
    cand = cand.filter(function (e) { return !cand.some(function (o) { return o !== e && o.contains(e); }); });
    return cand.length === 1 ? cand[0] : null;
  }
  function lca(a, list) {
    var n = a;
    while (n && !list.every(function (x) { return n.contains(x); })) n = n.parentElement;
    return n;
  }
  function textOf(res) { return (res.innerText || res.textContent || '').replace(/\n{3,}/g, '\n\n').trim(); }
  function fieldLabel(e) {
    var l = e.id && d.querySelector('label[for="' + e.id + '"]');
    if (!l) l = e.closest('label');
    if (!l) { var f = e.closest('.calc-field, .field, .form-group'); l = f && f.querySelector('label'); }
    if (!l) { var p = e.parentElement; l = p && p.querySelector('label'); }
    var t = l ? l.textContent : (e.getAttribute('aria-label') || e.name || e.id || '');
    return t.replace(/\s+/g, ' ').trim();
  }

  function enhance(root, columns) {
    var res = resultOf(root);
    if (!res) return;
    var inputs = $$('input, select, textarea', root).filter(function (e) { return !e.closest('.cs-bar') && e.type !== 'hidden'; });
    if (!inputs.length) return;
    var box = lca(res, inputs);
    if (!box || /^(TABLE|TBODY|TR|TD|UL|OL|DL|P)$/.test(box.tagName)) return;
    var anc = res; while (anc.parentElement !== box) anc = anc.parentElement;
    var out = d.createElement('div'); out.className = 'cv-out';
    out.innerHTML = '<button type="button" class="cv-sum" aria-expanded="false"><span class="cv-sum-v">No assessment yet</span><span class="cv-sum-l"></span>' +
      '<span class="cv-sum-d">Details</span></button><div class="cv-body"><div class="cv-out-h">Result</div><div class="cv-empty">No assessment yet. Enter the values to see a result.</div>' +
      '<div class="cv-stale" hidden>Inputs changed: recalculate</div></div>';
    box.insertBefore(out, anc.nextSibling);
    var body = out.querySelector('.cv-body'); body.appendChild(res);
    var acts = d.createElement('div'); acts.className = 'cv-acts';
    acts.innerHTML = '<button type="button" class="cv-copy" disabled>Copy result</button><button type="button" class="cv-print" disabled>Print summary</button>';
    body.appendChild(acts);
    if (columns) box.classList.add('cv-cols');
    var empty = out.querySelector('.cv-empty'), stale = out.querySelector('.cv-stale');
    var cBtn = acts.querySelector('.cv-copy'), pBtn = acts.querySelector('.cv-print');
    var lastMut = 0, has = null;
    function own(e) { var c = getComputedStyle(e); return c.display !== 'none' && c.visibility !== 'hidden'; }
    function shown() {
      var t = (res.textContent || '').replace(/\s+/g, ' ').trim();
      if (!t || (t.length < 160 && /^(enter|fill in|select|choose|tick|answer|add|type|please|awaiting|no result)/i.test(t))) return false;   // the page's own prompt, not a result
      return own(res) && (vis(res) || !vis(body));
    }
    function check() {
      var s = shown();
      if (s === has) return;
      has = s;
      out.classList.toggle('cv-has', s);
      empty.hidden = s; cBtn.disabled = !s; pBtn.disabled = !s;
      if (!s) stale.hidden = true;
      summarize();
    }
    var sv = out.querySelector('.cv-sum-v'), sl = out.querySelector('.cv-sum-l'), sumT = 0;
    function summarize() {
      if (!has) { sv.textContent = 'No assessment yet'; sl.textContent = 'Enter the values'; return; }
      var best = null, bs = 0, leaves = [];
      $$('*', res).forEach(function (e) {
        if (!own(e)) return;
        var t = (e.textContent || '').replace(/\s+/g, ' ').trim();
        if (!e.children.length && t) leaves.push(e);
        if (e.children.length > 2 || !t || t.length > 28 || /^[\W_]+$/.test(t)) return;
        var fs = parseFloat(getComputedStyle(e).fontSize) || 0;
        if (fs > bs + .5) { bs = fs; best = e; }
      });
      var v = best ? best.textContent.replace(/\s+/g, ' ').trim() : (res.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 40), l = '';
      // label: a short text beside the value in the same box (a unit, or "Serum phosphate"), else the next text
      if (best && best.parentElement) {
        var sib = leaves.filter(function (x) { return x !== best && !best.contains(x) && best.parentElement.contains(x) && x.textContent.trim().length < 60; });
        if (sib.length) l = sib[0].textContent.replace(/\s+/g, ' ').trim();
      }
      var st0 = l ? leaves.length : (best ? leaves.indexOf(best.children.length ? best.querySelector('*') : best) : -1);
      for (var i = Math.max(0, st0 + 1); i < leaves.length; i++) {
        var lt = leaves[i].textContent.replace(/\s+/g, ' ').trim();
        if (lt.length > 1 && v.indexOf(lt) < 0 && !(best && best.contains(leaves[i]))) { l = lt; break; }
      }
      sv.textContent = v; sl.textContent = l.length > 90 ? l.slice(0, 88) + '…' : l;
    }
    var pend = false;
    new MutationObserver(function () {
      lastMut = Date.now();
      if (!stale.hidden) stale.hidden = true;
      if (!pend) { pend = true; requestAnimationFrame(function () { pend = false; check(); clearTimeout(sumT); sumT = setTimeout(summarize, 60); }); }
    }).observe(res, { attributes: true, childList: true, subtree: true, characterData: true });
    check();
    function changed(e) {
      var el = e.target; if (!el || !('value' in el)) return;
      var now = el.type === 'checkbox' || el.type === 'radio' ? String(el.checked) : String(el.value);
      if (el.__cvv === now) return;   // a change event after the input event that already counted
      el.__cvv = now;
      if (!has || (el.closest && el.closest('.cv-out, .cs-bar'))) return;
      var t = Date.now();
      setTimeout(function () { if (has && lastMut < t && shown()) stale.hidden = false; }, 380);
    }
    root.addEventListener('input', changed, true); root.addEventListener('change', changed, true);
    var name = function () {
      var cx = root.closest('.cx-unit'); var ct = cx && cx.querySelector('.cx-title');
      return (ct ? ct.textContent.trim() + ' · ' : '') + (d.querySelector('.hero h1, h1') || { textContent: d.title }).textContent.replace(/\s+/g, ' ').trim();
    };
    var dateStr = function () { return new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }); };
    cBtn.addEventListener('click', function () {
      var txt = name() + '\n' + dateStr() + '\n\n' + textOf(res) + '\n\nrenalcarematters.com · ' + location.origin + location.pathname.replace(/\.html$/, '');
      var done = function () { cBtn.textContent = 'Copied'; setTimeout(function () { cBtn.textContent = 'Copy result'; }, 1600); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, function () { fallback(txt); done(); });
      else { fallback(txt); done(); }
    });
    pBtn.addEventListener('click', function () {
      var old = d.getElementById('cv-print'); if (old) old.remove();
      var pr = d.createElement('div'); pr.id = 'cv-print';
      var rows = [], seen = {};
      inputs.forEach(function (e) {
        if (!vis(e)) return;
        var t = (e.type || '').toLowerCase(), v;
        if (t === 'radio' || t === 'checkbox') { if (!e.checked) return; v = fieldLabel(e) || 'Yes'; var g = e.name && e.closest('fieldset'); rows.push([g && g.querySelector('legend') ? g.querySelector('legend').textContent.trim() : (t === 'checkbox' ? 'Selected' : (e.name || 'Choice')), v]); return; }
        if (e.tagName === 'SELECT') v = e.selectedIndex >= 0 && e.value !== '' ? e.options[e.selectedIndex].text : '';
        else v = String(e.value).trim();
        if (!v) return;
        var k = fieldLabel(e) || e.id; if (seen[k + v]) return; seen[k + v] = 1;
        rows.push([k, v]);
      });
      var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
      pr.innerHTML = '<h1>' + esc(name()) + '</h1><p class="cv-pd">' + esc(dateStr()) + '</p><h2>Inputs</h2><table>' +
        rows.map(function (r) { return '<tr><th>' + esc(r[0]) + '</th><td>' + esc(r[1]) + '</td></tr>'; }).join('') +
        '</table><h2>Result</h2><div class="cv-pr"></div><p class="cv-pf">renalcarematters.com · ' + esc(location.origin + location.pathname.replace(/\.html$/, '')) +
        ' · Educational aid; it does not replace clinical judgment.</p>';
      pr.querySelector('.cv-pr').textContent = textOf(res);
      d.body.appendChild(pr);
      H.classList.add('cv-printing');
      var off = function () { H.classList.remove('cv-printing'); window.removeEventListener('afterprint', off); };
      window.addEventListener('afterprint', off);
      window.print();
      setTimeout(off, 1500);
    });
    var sumB = out.querySelector('.cv-sum');
    function toggleResult() {
      var o = out.classList.toggle('cv-open');
      sumB.setAttribute('aria-expanded', o);
      out.querySelector('.cv-sum-d').textContent = o ? 'Close' : 'Details';
    }
    // Touch can end without a synthesized click in a fixed, scrolling result bar.
    // Activate a stationary touch on pointerup and ignore its compatibility click.
    var resultTouch = null, ignoreTouchClickUntil = 0;
    sumB.addEventListener('pointerdown', function (e) {
      ignoreTouchClickUntil = 0;
      resultTouch = e.pointerType === 'touch' ? { id: e.pointerId, x: e.clientX, y: e.clientY } : null;
    });
    sumB.addEventListener('pointercancel', function () { resultTouch = null; });
    sumB.addEventListener('pointerup', function (e) {
      var t = resultTouch; resultTouch = null;
      if (!t || e.pointerId !== t.id || Math.abs(e.clientX - t.x) > 10 || Math.abs(e.clientY - t.y) > 10) return;
      ignoreTouchClickUntil = Date.now() + 700;
      toggleResult();
    });
    sumB.addEventListener('click', function (e) {
      if (e.detail && Date.now() < ignoreTouchClickUntil) return;
      toggleResult();
    });
    return out;
  }
  function fallback(txt) {
    var t = d.createElement('textarea'); t.value = txt; t.style.cssText = 'position:fixed;opacity:0;top:0;left:0';
    d.body.appendChild(t); t.select(); try { d.execCommand('copy'); } catch (e) {} t.remove();
  }

  /* ── Tool-first layout (calc-v2, not the panel): compact header, How to use, docked result,
     learn sections in a rail + drawer, one toolbar for the floating buttons ── */
  var IC = {
    about: '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
    when: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r=".6"/>',
    pearls: '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    next: '<path d="M5 12h14M13 6l6 6-6 6"/>',
    evid: '<path d="M18 4H6l6 8-6 8h12"/>',
    refs: '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
    gloss: '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    related: '<path d="M10 13a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/><path d="M14 11a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/>',
    work: '<path d="M9 3h6M10 3v6L4.5 18.5A2 2 0 0 0 6.2 21h11.6a2 2 0 0 0 1.7-2.5L14 9V3"/>',
    share: '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/>',
    list: '<path d="M8 6h13M8 12h13M8 18h13M3.5 6h.01M3.5 12h.01M3.5 18h.01"/>',
    calculo: '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M12 7v7"/><path d="m9 11 3 3 3-3"/>',
    print: '<path d="M6 9V2h12v7"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/>',
    view: '<rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
    top: '<path d="M18 15l-6-6-6 6"/>',
    more: '<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>',
    close: '<path d="M18 6 6 18M6 6l12 12"/>'
  };
  function ico(k) { return '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">' + (IC[k] || IC.list) + '</svg>'; }
  function iconFor(id, label) {
    var s = (id + ' ' + label).toLowerCase();
    if (/about|why/.test(s)) return 'about';
    if (/when|indicat|use it/.test(s)) return 'when';
    if (/pearl|pitfall|tip/.test(s)) return 'pearls';
    if (/next|after|follow/.test(s)) return 'next';
    if (/evidence|formula|method|equation/.test(s)) return 'evid';
    if (/refer/.test(s)) return 'refs';
    if (/gloss|abbrev|term/.test(s)) return 'gloss';
    if (/related/.test(s)) return 'related';
    if (/work|step|interpret|manag|table|cut|threshold|class/.test(s)) return 'work';
    return 'list';
  }
  function hideI(e) { if (e) e.style.setProperty('display', 'none', 'important'); }
  var wide = window.matchMedia('(min-width: 1100px)'), small = window.matchMedia('(max-width: 640px)');

  function toolFirst(main, roots, out, file) {
    H.classList.add('cv-tf');
    var calcSec = roots[0] && roots[0].closest('main > section, main > div');

    /* 1. compact header */
    var hero = d.querySelector('section.hero, .hero'), sub = hero && hero.querySelector('.hero-sub, .md-hero-sub');
    var h1 = hero && hero.querySelector('h1');
    if (hero && h1) {
      var box = h1.parentElement;
      var tag = hero.querySelector('.hero-tag');
      var kick = d.createElement('div'); kick.className = 'cv-kicker';
      kick.textContent = tag ? tag.textContent.replace(/\s+/g, ' ').trim() : 'Clinical calculator';
      box.insertBefore(kick, h1);
      var head = d.createElement('div'); head.className = 'cv-head';
      var txt = sub ? sub.textContent.replace(/\s+/g, ' ').trim() : '';
      var first = (txt.match(/^.{20,}?[.!?](?=\s|$)/) || [txt])[0];
      if (first.length > 220) first = first.slice(0, 210).replace(/\s+\S*$/, '') + '…';
      var meta = [];
      var pub = hero.querySelector('.hero-published time'); if (pub) { var dt = new Date(pub.getAttribute('datetime')); meta.push('Published ' + (isNaN(dt) ? pub.textContent.trim() : dt.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' }))); }
      var rc = hero.querySelector('.hero-refcount span'); if (rc && /\d/.test(rc.textContent)) meta.push(rc.textContent.trim().replace(/^(\d+)$/, '$1 references'));
      var rt = hero.querySelector('.hero-readtime time'); if (rt) meta.push(rt.textContent.trim().replace(/^(\d+)\s*min.*$/i, '$1 min read'));
      var chips = $$('a.hero-xlink', hero).map(function (a) {
        if (!validLink(a.getAttribute('href'))) return '';
        var t = a.textContent.replace(/[←→]/g, '').replace(/\s+/g, ' ').trim();
        return '<a class="cv-chip" href="' + a.getAttribute('href') + '">' + (/all calculators/i.test(t) ? '‹ ' : '') + t.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</a>';
      }).join('');
      head.innerHTML = (first ? '<p class="cv-purpose1"></p>' : '') + (meta.length ? '<p class="cv-meta">' + meta.join(' · ') + '</p>' : '') +
        '<div class="cv-chips">' + chips + '<button type="button" class="cv-chip cv-chip-b" data-cv-open="about">About this calculator</button>' +
        '<button type="button" class="cv-chip cv-chip-b" data-cv-open="share">' + ico('share') + 'Share</button></div>';
      if (first) head.querySelector('.cv-purpose1').textContent = first;
      h1.parentNode.insertBefore(head, h1.nextSibling);
      Array.prototype.slice.call(box.children).forEach(function (c) { if (c !== h1 && c !== kick && c !== head && !/^(SCRIPT|STYLE)$/.test(c.tagName)) hideI(c); });
      $$('.hero-figure, .hero-cards, .hero-toc, .hero-vignette, .rcm-share, .rcm-share-slot', hero).forEach(hideI);
      hero.classList.add('cv-hero');
    }
    $$('.nav-strip').forEach(hideI);

    /* 2. How to use: the Instructions box folds into the top of the calculator */
    var ins = d.getElementById('instructions'); if (!ins || ins.querySelector('input, select, textarea')) ins = main.querySelector('.mdc-instructions');
    if (ins && calcSec && !ins.contains(calcSec)) {
      var det = d.createElement('details'); det.className = 'cv-howto'; det.id = 'instructions';
      if (ins.id === 'instructions') ins.removeAttribute('id');
      det.innerHTML = '<summary>How to use</summary>';
      var seen = {}; try { seen = JSON.parse(localStorage.getItem('rcm-calc-howto') || '{}'); } catch (e) {}
      if (!seen[file] && !small.matches) det.open = true;   // first visit opens it, except on phones (inputs stay on the first screen)
      seen[file] = 1; try { localStorage.setItem('rcm-calc-howto', JSON.stringify(seen)); } catch (e) {}
      var lab = ins.querySelector('.mdc-instr-label'); if (lab) lab.remove();
      ins.classList.add('cv-howto-body'); det.appendChild(ins);
      var at = Array.prototype.slice.call(calcSec.children).filter(function (c) { return c.querySelector('input, select, textarea') || c.matches(UNIT); })[0];
      calcSec.insertBefore(det, at || calcSec.firstChild);
    }

    /* 3. learn sections: rail tabs + drawer */
    var tabs = [], taken = [];
    function add(key, label, nodes) {
      nodes = nodes.filter(function (n) { return n && taken.indexOf(n) < 0 && !n.querySelector('input:not([type=checkbox]), select, textarea') && !roots.some(function (r) { return n === r || n.contains(r) || r.contains(n); }) && !(calcSec && (n === calcSec || n.contains(calcSec) || calcSec.contains(n))); });
      if (!nodes.length) return;
      nodes.forEach(function (n) { taken.push(n); });
      tabs.push({ k: key, label: label, nodes: nodes });
    }
    var about = [];
    if (sub) about.push(sub);
    var why = d.getElementById('why'); if (why && main.contains(why)) about.push(why);
    tabs.push(null);   // About goes first once we know it has content
    $$('.nav-strip a[href^="#"]').forEach(function (a) {
      var id = a.getAttribute('href').slice(1), t = id && d.getElementById(id);
      if (!t || id === 'instructions' || id === 'calculator' || !main.contains(t)) return;
      add(id, a.textContent.replace(/\s+/g, ' ').trim(), [t]);
    });
    $$('main > details.mdc-acc, main > details[id]').forEach(function (x) {
      if (x === why) return;
      var sm = x.querySelector('summary'); add(x.id || 'more' + tabs.length, sm ? sm.textContent.trim() : 'More', [x]);
    });
    var evid = main.querySelector('details#evidence, section#evidence, details#methods, details#formula'); if (evid) add(evid.id, 'Formula & evidence', [evid]);
    add('related', 'Related', [main.querySelector('section[aria-label="Related calculators"]'), d.querySelector('.related-guides')]);
    add('references', 'References', [d.querySelector('.ref-section')]);
    add('glossary', 'Glossary', [d.querySelector('.glossary-section')]);
    tabs.shift();
    var aboutNodes = about.filter(function (n) { return taken.indexOf(n) < 0; });
    tabs.unshift({ k: 'about', label: 'About', nodes: aboutNodes });
    tabs.push({ k: 'share', label: 'Share', nodes: [] });

    var dr = d.createElement('aside'); dr.className = 'cv-drawer'; dr.id = 'cv-drawer'; dr.setAttribute('aria-label', 'About this calculator');
    dr.innerHTML = '<div class="cv-dh"><div class="cv-tabs" role="tablist"></div><button type="button" class="cv-dx" aria-label="Close">' + ico('close') + '</button></div><div class="cv-panes"></div>';
    var tl = dr.querySelector('.cv-tabs'), panes = dr.querySelector('.cv-panes');
    var rail = d.createElement('nav'); rail.className = 'cv-rail'; rail.setAttribute('aria-label', 'Calculator sections and tools');
    tabs.forEach(function (T, i) {
      var pid = 'cv-pane-' + i;
      var b = d.createElement('button'); b.type = 'button'; b.className = 'cv-tab'; b.setAttribute('role', 'tab'); b.id = 'cv-tab-' + i;
      b.setAttribute('aria-controls', pid); b.setAttribute('aria-selected', 'false'); b.textContent = T.label; b.dataset.k = T.k;
      tl.appendChild(b);
      var p = d.createElement('div'); p.className = 'cv-pane'; p.id = pid; p.setAttribute('role', 'tabpanel'); p.setAttribute('aria-labelledby', b.id); p.hidden = true; p.tabIndex = -1;
      p.innerHTML = '<h2 class="cv-pane-t">' + T.label.replace(/&/g, '&amp;') + '</h2>';
      if (T.k === 'about') {
        p.insertAdjacentHTML('beforeend', '<p class="cv-pane-lead"></p>');
        p.querySelector('.cv-pane-lead').textContent = h1 ? h1.textContent.replace(/\s+/g, ' ').trim() : d.title;
      }
      T.nodes.forEach(function (n) {
        if (n.tagName === 'DETAILS') { n.open = true; n.classList.add('cv-moved-det'); }
        if (n.classList.contains('hero-sub')) n.classList.add('cv-moved-sub');
        n.removeAttribute('style'); p.appendChild(n);
      });
      if (T.k === 'about' && !T.nodes.length) p.insertAdjacentHTML('beforeend', '<p>Use the sections on the right for when to use it, pearls, evidence and references.</p>');
      panes.appendChild(p);
      T.btn = b; T.pane = p;
      var rb = d.createElement('button'); rb.type = 'button'; rb.className = 'cv-rb'; rb.dataset.k = T.k;
      rb.setAttribute('aria-label', T.label); rb.innerHTML = ico(T.k === 'share' ? 'share' : iconFor(T.k, T.label)) + '<span class="cv-tip">' + T.label.replace(/&/g, '&amp;') + '</span>';
      rail.appendChild(rb); T.rb = rb;
    });
    var tools = '<a class="cv-rb cv-tool" href="' + (d.body.getAttribute('data-calc-app-link') || '#calc-app') + '" aria-label="Calculo app">' + ico('calculo') + '<span class="cv-tip">Calculo: use offline</span></a>' +
      '<button type="button" class="cv-rb cv-tool" data-tool="print" aria-label="Print">' + ico('print') + '<span class="cv-tip">Print</span></button>' +
      (typeof window.toggleDesktop === 'function' ? '<button type="button" class="cv-rb cv-tool" data-tool="view" aria-label="Desktop or mobile view">' + ico('view') + '<span class="cv-tip">Desktop / mobile view</span></button>' : '') +
      '<button type="button" class="cv-rb cv-tool" data-tool="top" aria-label="Back to top">' + ico('top') + '<span class="cv-tip">Back to top</span></button>';
    rail.insertAdjacentHTML('beforeend', '<span class="cv-rsep" aria-hidden="true"></span>' + tools);
    var scrim = d.createElement('div'); scrim.className = 'cv-dscrim'; scrim.hidden = true;
    d.body.appendChild(scrim); d.body.appendChild(dr); d.body.appendChild(rail);

    // phone bottom bar: Learn + overflow menu (the result bar sits beside it)
    var bb = d.createElement('div'); bb.className = 'cv-bbar';
    bb.innerHTML = '<button type="button" class="cv-learn" aria-controls="cv-drawer" aria-expanded="false">' + ico('gloss') + '<span>Learn</span></button>' +
      '<button type="button" class="cv-more" aria-haspopup="true" aria-expanded="false" aria-label="More">' + ico('more') + '</button>' +
      '<div class="cv-menu" hidden role="menu">' + tools.replace(/class="cv-rb cv-tool"/g, 'class="cv-mi" role="menuitem"').replace(/<span class="cv-tip">/g, '<span>') + '</div>';
    d.body.appendChild(bb);
    if (out) { out.classList.add('cv-barred'); H.classList.add('cv-has-bar'); }

    var cur = null, opener = null;
    function mode() { return wide.matches ? 'dock' : small.matches ? 'sheet' : 'fly'; }
    function show(k, from, focusPane) {
      var T = tabs.filter(function (x) { return x.k === k; })[0] || tabs[0];
      if (T.k === 'share' && !T.pane.querySelector('.rcm-share-grid, .cv-share-fb')) {
        var g = d.createElement('div');
        if (window.rcmShare && window.rcmShare.renderGrid) window.rcmShare.renderGrid(g);
        else { g.className = 'cv-share-fb'; g.innerHTML = '<button type="button" class="cv-chip cv-chip-b">Copy link</button>'; g.firstChild.onclick = function () { fallback(location.href.split('?')[0]); this.textContent = 'Link copied'; }; }
        T.pane.appendChild(g);
      }
      tabs.forEach(function (x) { var on = x === T; x.btn.setAttribute('aria-selected', on); x.btn.tabIndex = on ? 0 : -1; x.pane.hidden = !on; x.rb.classList.toggle('on', on); });
      cur = T;
      if (!dr.classList.contains('open')) {
        opener = from || d.activeElement;
        var m = mode();
        dr.classList.add('open'); dr.setAttribute('data-mode', m);
        dr.setAttribute('role', m === 'dock' ? 'complementary' : 'dialog'); if (m !== 'dock') dr.setAttribute('aria-modal', 'true'); else dr.removeAttribute('aria-modal');
        if (m === 'dock') H.classList.add('cv-docked');
        else { scrim.hidden = false; void scrim.offsetWidth; scrim.classList.add('on'); H.classList.add('cv-drawer-modal'); }
        bb.querySelector('.cv-learn').setAttribute('aria-expanded', 'true');
      }
      T.btn.scrollIntoView({ block: 'nearest', inline: 'nearest' });
      T.pane.scrollTop = 0;
      if (focusPane !== false) setTimeout(function () { T.btn.focus({ preventScroll: true }); }, 30);
      return T;
    }
    function hide() {
      if (!dr.classList.contains('open')) return;
      dr.classList.remove('open'); H.classList.remove('cv-docked', 'cv-drawer-modal');
      scrim.classList.remove('on'); setTimeout(function () { if (!dr.classList.contains('open')) scrim.hidden = true; }, 250);
      tabs.forEach(function (x) { x.rb.classList.remove('on'); });
      bb.querySelector('.cv-learn').setAttribute('aria-expanded', 'false');
      if (opener && opener.focus && d.contains(opener)) opener.focus({ preventScroll: true });
      cur = null;
    }
    rail.addEventListener('click', function (e) {
      var b = e.target.closest('.cv-rb'); if (!b) return;
      if (b.dataset.tool) return tool(b.dataset.tool);
      if (b.dataset.k) { if (cur && cur.k === b.dataset.k) hide(); else show(b.dataset.k, b); }
    });
    tl.addEventListener('click', function (e) { var b = e.target.closest('.cv-tab'); if (b) show(b.dataset.k, null); });
    tl.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      var i = tabs.indexOf(cur), n = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length]; show(n.k, null); e.preventDefault();
    });
    dr.querySelector('.cv-dx').addEventListener('click', hide);
    scrim.addEventListener('click', hide);
    d.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      var menu = bb.querySelector('.cv-menu');
      if (!menu.hidden) { menu.hidden = true; bb.querySelector('.cv-more').setAttribute('aria-expanded', 'false'); bb.querySelector('.cv-more').focus(); return; }
      if (out && out.classList.contains('cv-open') && !wide.matches) { out.querySelector('.cv-sum').click(); return; }
      if (dr.classList.contains('open')) hide();
    });
    $$('[data-cv-open]').forEach(function (b) { b.addEventListener('click', function () { show(b.getAttribute('data-cv-open'), b); }); });
    bb.querySelector('.cv-learn').addEventListener('click', function () { if (dr.classList.contains('open')) hide(); else show(tabs.length > 1 && tabs[0].k === 'about' && !tabs[0].nodes.length ? tabs[1].k : tabs[0].k, this); });
    var more = bb.querySelector('.cv-more'), menu = bb.querySelector('.cv-menu');
    more.addEventListener('click', function () { menu.hidden = !menu.hidden; more.setAttribute('aria-expanded', !menu.hidden); if (!menu.hidden) { var f = menu.querySelector('.cv-mi'); f && f.focus(); } });
    menu.addEventListener('click', function (e) { var b = e.target.closest('[data-tool]'); menu.hidden = true; more.setAttribute('aria-expanded', 'false'); if (b) tool(b.dataset.tool); });
    d.addEventListener('click', function (e) { if (!menu.hidden && !e.target.closest('.cv-bbar')) { menu.hidden = true; more.setAttribute('aria-expanded', 'false'); } });
    function tool(t) {
      if (t === 'print') window.print();
      else if (t === 'view' && window.toggleDesktop) window.toggleDesktop();
      else if (t === 'top') { window.scrollTo({ top: 0, behavior: 'smooth' }); var f = h1 || main; f.setAttribute('tabindex', '-1'); f.focus({ preventScroll: true }); }
    }
    wide.addEventListener && wide.addEventListener('change', function () { if (dr.classList.contains('open')) { hide(); } });
    small.addEventListener && small.addEventListener('change', function () { if (dr.classList.contains('open')) hide(); });

    // deep links: #evidence, #ref-3, #when ... open the matching drawer tab
    function tabFor(id) {
      var t; try { t = id && d.getElementById(decodeURIComponent(id)); } catch (e) { return null; }
      if (!t) return null;
      for (var i = 0; i < tabs.length; i++) if (tabs[i].pane.contains(t)) return { T: tabs[i], el: t };
      return null;
    }
    function openHash(h, from) {
      var hit = tabFor((h || '').slice(1)); if (!hit) return false;
      show(hit.T.k, from, false);
      if (hit.el !== hit.T.pane && !hit.T.nodes.some(function (n) { return n === hit.el; })) {
        var det = hit.el.closest('details'); if (det) det.open = true;
        setTimeout(function () { hit.el.scrollIntoView({ block: 'start' }); hit.el.classList.add('cv-flash'); setTimeout(function () { hit.el.classList.remove('cv-flash'); }, 1600); }, 60);
      }
      return true;
    }
    d.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"]'); if (!a || a.closest('.cv-rail, .cv-menu')) return;
      if (openHash(a.getAttribute('href'), a)) { e.preventDefault(); try { history.replaceState(history.state, '', a.getAttribute('href')); } catch (x) {} }
    }, true);
    window.addEventListener('hashchange', function () { openHash(location.hash); });
    if (location.hash) setTimeout(function () { openHash(location.hash); }, 80);

    /* 5. floating clutter: one toolbar (rail bottom / phone menu); the theme button stays */
    var clutter = function () {
      $$('.print-btn, .scroll-top-btn, .guide-toggle-bar, .calc-nav-pill, .ca-tab, .calc-rg-btn, .float-controls-left, .dl-fab, .rcm-share-panel, .rcm-rail, .rcm-drawer, .rcm-scrim').forEach(hideI);
    };
    clutter(); window.addEventListener('load', function () { setTimeout(clutter, 50); }); setTimeout(clutter, 600);

    // print: every learn section prints expanded
    window.addEventListener('beforeprint', function () { $$('details', dr).forEach(function (x) { x.open = true; }); });
  }

  function panelMode(main, roots, file) {
    // keep only the branches of <main> that hold the calculator(s)
    roots.forEach(function (root) {
      var n = root;
      while (n && n !== main && n.parentElement) {
        Array.prototype.slice.call(n.parentElement.children).forEach(function (s) {
          if (s !== n && !s.querySelector('input, select, textarea') && !s.closest('.cv-keep') && !s.matches('.cx-head, .cx-bar, h2, h3, h4, label, legend') && !/^(SCRIPT|STYLE)$/.test(s.tagName)) s.classList.add('cv-hide');
        });
        n.classList.add('cv-keep');
        n = n.parentElement;
      }
    });
    // some site-wide rules outrank stylesheet selectors: hide the page chrome inline as well
    var hideAll = function () {
      $$('.guide-footer, .guide-toggle-bar, .site-header, .nav-strip, .related-guides, .ref-section, .glossary-section, .float-controls, .float-controls-left, .print-btn, .scroll-top-btn, .calc-nav-pill, .rcm-rail, .sc-fab, .ca-tab').forEach(function (e) { e.style.setProperty('display', 'none', 'important'); });
      $$('.hero .container > *, .hero-copy > *').forEach(function (e) { if (!e.matches('h1') && !e.querySelector('h1')) e.style.setProperty('display', 'none', 'important'); });
    };
    hideAll(); setTimeout(hideAll, 400); window.addEventListener('load', function () { setTimeout(hideAll, 50); });
    var foot = d.createElement('div'); foot.className = 'cv-panel-foot cv-keep';
    var full = new URL(location.href); full.searchParams.delete('panel'); full.searchParams.set('v2', '1');
    foot.innerHTML = '<a href="' + full.pathname + full.search.replace(/&/g, '&amp;').replace(/"/g, '&quot;') + full.hash + '" target="_top">Open the full calculator and guide</a>';
    main.appendChild(foot);
    // links inside the flyout replace the page instead of adding history, so the phone's Back closes the flyout
    d.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href]');
      if (!a || e.defaultPrevented || a.target === '_top' || a.target === '_blank' || e.button || e.ctrlKey || e.metaKey || e.shiftKey) return;
      var u; try { u = new URL(a.getAttribute('href'), location.href); } catch (x) { return; }
      if (u.origin !== location.origin) return;
      e.preventDefault();
      if (u.pathname === location.pathname && u.hash) {
        var t = d.getElementById(decodeURIComponent(u.hash.slice(1))); if (t) t.scrollIntoView({ block: 'start' });
        try { history.replaceState(history.state, '', u.hash); } catch (x) {}
      } else location.replace(u.href);
    });
    var post = function (m) { try { if (window.parent !== window) window.parent.postMessage({ rcmPanel: m }, location.origin); } catch (e) {} };
    window.addEventListener('keydown', function (e) { if (e.key === 'Escape') post('close'); }, true);
    var sx = 0, sy = 0, st = 0;
    d.addEventListener('touchstart', function (e) { var t = e.touches[0]; sx = t.clientX; sy = t.clientY; st = Date.now(); }, { passive: true });
    d.addEventListener('touchend', function (e) {
      var t = e.changedTouches[0], dx = t.clientX - sx, dy = Math.abs(t.clientY - sy);
      if (dx > 90 && dy < 50 && Date.now() - st < 600 && !(e.target.closest && e.target.closest('input[type=range], .table-wrap, table'))) post('close');
    }, { passive: true });
    // keep the focused field above the on-screen keyboard
    d.addEventListener('focusin', function (e) {
      if (/^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName)) setTimeout(function () { try { e.target.scrollIntoView({ block: 'center', behavior: 'smooth' }); } catch (x) {} }, 280);
    });
    post('ready');
  }

  function boot() { init(); }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', boot); else boot();
  // after every deferred script (calc-handoff.js prefills last)
  if (H.classList.contains('calc-v2')) {
    if (d.readyState === 'complete') v2();
    else { d.addEventListener('DOMContentLoaded', function () { setTimeout(v2, 0); }); window.addEventListener('load', v2); }
  }
})();

/* Print-only site logo (Dec 11 2026, Dr. Rivero: every printed or saved PDF shows the current kidney-in-hand logo).
   A browser print of this page starts with the primary lockup from brand/care-loop-v2; hidden on screen. */
(function () {
  var d = document;
  function add() {
    if (!d.body || d.querySelector('.rcm-pbrand')) return;
    var st = d.createElement('style'); st.id = 'rcm-pbrand-css';
    st.textContent = '.rcm-pbrand{display:none}@media print{.rcm-pbrand{display:flex!important;align-items:flex-end;justify-content:space-between;gap:12px;' +
      'margin:0 0 10px;padding:0 0 6px;border-bottom:2px solid #1a6b72;break-inside:avoid;-webkit-print-color-adjust:exact;print-color-adjust:exact}' +
      '.rcm-pbrand img{height:36px!important;width:auto!important;max-width:none!important;display:block}' +
      '.rcm-pbrand span{font:600 10px/1.3 Manrope,Inter,Arial,sans-serif;color:#4b5a6e!important}}';
    var el = d.createElement('div'); el.className = 'rcm-pbrand'; el.setAttribute('aria-hidden', 'true');
    el.innerHTML = '<img src="/brand/care-loop-v2/master/rcm-primary-color.svg" alt="Renal Care Matters"><span>renalcarematters.com</span>';
    d.head.appendChild(st); d.body.insertBefore(el, d.body.firstChild);
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', add); else add();
})();
