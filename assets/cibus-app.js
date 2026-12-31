/* Cibus: the Food Label Scanner as an installable app (renalcarematters.com, Dec 12 2026).
   Loaded on guides/ckd-label-scanner.html by build_cibus_app.py. Same pattern as Calculo (assets/calc-app.js):
   - registers the service worker (guides/cibus-sw.js, scope /guides/ckd-label-scanner)
   - a left drawer (#cibus-app, opened by the "Cibus" tab on the left edge or any #cibus-app link) with install steps,
     the one complete offline download (page + reading engines, from guides/cibus-offline-manifest.json) and About/privacy
   - "Save to my scans": a scan history kept only in this browser (localStorage rcm-cibus-history, newest first, 50 at most);
     the history sheet (#cibus-history) reopens, deletes or prints saved scans
   - in the installed app: a bottom bar (Scan · My scans · Profile · More) in place of the page's floating controls
   Reads the scanner's own fields (#cnl-*) and result (#cnl-out, #cnl-ingout); it never changes how a label is judged. */
(function () {
  'use strict';
  var SAVED = 'rcm-cibus-saved', KEY = 'rcm-cibus-offline', HKEY = 'rcm-cibus-history', MAN = '/guides/cibus-offline-manifest.json';
  var SCOPE = '/guides/ckd-label-scanner', ICON = '/images/app/cibus-192.png', HMAX = 50;
  var FIELDS = [['kcal', 'Energy', 'kcal'], ['protein', 'Protein', 'g'], ['sodium', 'Sodium', 'mg'], ['potassium', 'Potassium', 'mg'],
    ['phosphorus', 'Phosphorus', 'mg'], ['carb', 'Carbohydrate', 'g'], ['sugar', 'Sugars', 'g'], ['fat', 'Total fat', 'g']];

  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('/guides/cibus-sw.js', { scope: SCOPE }).catch(function () {});
    });
  }

  function standalone() { return (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true; }
  function ios() { return /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1); }
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function num(n) { return Number(n).toLocaleString('en-US'); }

  var G = '#3E7B35', GD = '#2c5a26';
  var css = ''
    + '[data-cb][hidden],.cb-hidden{display:none!important}'
    + '.cb-panel{position:fixed;z-index:100001;top:0;left:0;bottom:0;margin:0;width:min(460px,94vw);box-sizing:border-box;overflow-y:auto;overscroll-behavior:contain;'
    + 'padding:20px 22px calc(24px + env(safe-area-inset-bottom,0px));border:0;border-right:1px solid #c5dfc0;border-radius:0 16px 16px 0;background:linear-gradient(180deg,#eef6ec,#fff);color:#1e2a38;'
    + 'box-shadow:6px 0 28px rgba(15,30,46,.18);transform:translateX(-105%);visibility:hidden;transition:transform .22s ease,visibility 0s linear .22s;text-align:left}'
    + '.cb-panel.cb-open{transform:none;visibility:visible;transition:transform .22s ease}'
    + '.cb-panel h2{display:flex;align-items:center;gap:10px;font:800 21px/1.25 Inter,system-ui,sans-serif;margin:0 0 6px;color:' + GD + '}'
    + '.cb-panel h2 img{width:34px;height:34px;border-radius:9px}'
    + '.cb-x{margin-left:auto;align-self:flex-start;border:0;background:none;font-size:28px;line-height:1;color:' + GD + ';cursor:pointer;padding:0 4px}'
    + '.cb-lead{font-size:15px;line-height:1.6;margin:0 0 14px;color:#34455f}'
    + '.cb-grid{display:grid;grid-template-columns:1fr;gap:14px}'
    + '.cb-scrim{position:fixed;inset:0;z-index:100000;background:rgba(10,18,32,.45);opacity:0;pointer-events:none;transition:opacity .2s}.cb-scrim.cb-open{opacity:1;pointer-events:auto}'
    + '.cb-tab{position:fixed;z-index:9996;left:0;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;align-items:center;gap:8px;padding:12px 7px;border:0;border-radius:0 12px 12px 0;'
    + 'background:' + GD + ';color:#fff;cursor:pointer;box-shadow:4px 6px 20px rgba(15,30,46,.25)}'
    + '.cb-tab img{border-radius:6px}.cb-tab span{writing-mode:vertical-rl;transform:rotate(180deg);font:700 13px Inter,system-ui,sans-serif;letter-spacing:.04em}.cb-tab:hover{background:' + G + '}'
    + '@media (max-width:640px){.cb-tab{top:auto;left:24px;bottom:calc(136px + env(safe-area-inset-bottom,0px));transform:none;width:44px;height:44px;padding:0;border-radius:50%;justify-content:center}'
    + '.cb-tab span{display:none}.cb-tab img{width:30px;height:30px;border-radius:8px}}'
    + 'html.cb-standalone .cb-tab{display:none}'
    + '.cb-card{border:1px solid var(--border,#dfe6f0);border-radius:12px;padding:16px 18px;background:var(--bg,#f9fafb)}'
    + '.cb-card h3{font:700 15.5px/1.3 Inter,system-ui,sans-serif;margin:0 0 8px;color:var(--text,#1e2a38)}'
    + '.cb-card p,.cb-card li{font-size:14px;line-height:1.6;color:var(--text-mid,#34455f);text-align:left}'
    + '.cb-card p{margin:0 0 10px}.cb-card ol,.cb-card ul{margin:4px 0 6px 20px;padding:0}.cb-card li{margin:0 0 4px}'
    + '.cb-card a{color:' + GD + ';font-weight:600}'
    + '.cb-btn{display:inline-flex;align-items:center;font:600 13.5px/1 Inter,system-ui,sans-serif;color:#fff;background:' + G + ';border:1px solid ' + G + ';border-radius:8px;padding:10px 14px;margin:2px 8px 8px 0;cursor:pointer;min-height:44px;box-sizing:border-box}'
    + '.cb-btn:hover{background:' + GD + '}.cb-btn[disabled]{opacity:.6;cursor:progress}'
    + '.cb-btn.cb-ghost{color:' + GD + ';background:transparent;border-color:rgba(62,123,53,.5)}'
    + '.cb-meta{display:block;font-size:13px;color:var(--text-muted,#5b6b82);margin:0 0 8px}'
    + '.cb-note{font-size:13px;color:var(--text-muted,#5b6b82);line-height:1.6}'
    + '.cb-warn{font-size:13.5px;line-height:1.55;color:#6b4200;background:#fff7e6;border:1px solid #f0c674;border-radius:10px;padding:10px 12px;margin:6px 0 10px}'
    + '.cb-card progress{width:100%;height:8px;margin:2px 0 10px;accent-color:' + G + '}'
    /* Save row under the result */
    + '.cb-save{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:12px 0 0;padding:12px 14px;border:1px dashed #9cc794;border-radius:12px;background:#f4faf2}'
    + '.cb-save input{flex:1 1 200px;min-height:44px;box-sizing:border-box;border:1px solid #c5dfc0;border-radius:8px;padding:8px 10px;font:16px Inter,system-ui,sans-serif;background:#fff;color:#1e2a38}'
    + '.cb-save .cb-btn{margin:0}.cb-save small{flex-basis:100%;color:#5b6b82;font-size:12.5px}'
    /* History list */
    + '.cb-h-empty{font-size:14px;color:#5b6b82}'
    + '.cb-h{list-style:none;margin:0;padding:0}.cb-h li{border:1px solid var(--border,#dfe6f0);border-radius:12px;padding:12px 14px;margin:0 0 10px;background:var(--bg,#fff)}'
    + '.cb-h-top{display:flex;align-items:center;gap:8px}.cb-h-top b{flex:1;font:700 15px/1.3 Inter,system-ui,sans-serif;color:var(--text,#1e2a38)}'
    + '.cb-h-dot{flex:none;width:12px;height:12px;border-radius:50%;background:#9aa5b1}.cb-h-dot.ok{background:#2e8b57}.cb-h-dot.caution{background:#d99a00}.cb-h-dot.high{background:#c0392b}'
    + '.cb-h-v{font-size:13.5px;margin:4px 0 2px;color:var(--text-mid,#34455f)}.cb-h-d{font-size:12.5px;color:var(--text-muted,#5b6b82)}'
    + '.cb-h-n{font-size:12.5px;color:var(--text-muted,#5b6b82);margin:4px 0 0}'
    + '.cb-h-act{display:flex;gap:8px;margin-top:8px}.cb-h-act .cb-btn{margin:0;min-height:40px;padding:8px 12px}'
    + 'html[data-theme="dark"] .cb-panel{background:#14211a;border-color:#2b4a2e;color:#eef2fb}'
    + 'html[data-theme="dark"] .cb-panel h2,html[data-theme="dark"] .cb-x{color:#bfe3b6}html[data-theme="dark"] .cb-lead{color:#c9d2e0}'
    + 'html[data-theme="dark"] .cb-card,html[data-theme="dark"] .cb-h li{background:#141e2c;border-color:#2c3a52}'
    + 'html[data-theme="dark"] .cb-card h3,html[data-theme="dark"] .cb-h-top b{color:#eef2fb}'
    + 'html[data-theme="dark"] .cb-card p,html[data-theme="dark"] .cb-card li,html[data-theme="dark"] .cb-h-v{color:#c9d2e0}'
    + 'html[data-theme="dark"] .cb-card a{color:#bfe3b6}'
    + 'html[data-theme="dark"] .cb-btn.cb-ghost{color:#bfe3b6;border-color:#5f9b55}'
    + 'html[data-theme="dark"] .cb-save{background:#16261a;border-color:#3f6b3a}html[data-theme="dark"] .cb-save input{background:#0f1720;color:#eef2fb;border-color:#2b4a2e}'
    + 'html[data-theme="dark"] .cb-warn{color:#fde68a;background:#2a1d05;border-color:#6b4f12}'
    + 'html.cb-offline body::after{content:"Offline · Cibus reads labels on this device";position:fixed;left:50%;top:10px;transform:translateX(-50%);z-index:9999;'
    + 'font:600 12.5px/1 Inter,system-ui,sans-serif;color:#fff;background:#7a4b00;padding:8px 14px;border-radius:20px;box-shadow:0 4px 14px rgba(0,0,0,.18);pointer-events:none}'
    /* Installed app: bottom bar */
    + 'html.cb-standalone body{padding-bottom:calc(76px + env(safe-area-inset-bottom,0px))}'
    + 'html.cb-standalone #desktopToggle,html.cb-standalone .float-controls-left,html.cb-standalone [onclick="toggleDesktop()"]{display:none!important}'
    + 'html.cb-standalone .float-controls,html.cb-standalone .sc-fab{bottom:calc(76px + env(safe-area-inset-bottom,0px))!important}'
    + 'html.cb-standalone .scroll-top-btn{bottom:calc(132px + env(safe-area-inset-bottom,0px))!important}'
    + '.cb-appbar{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:9998;display:flex;gap:2px;padding:5px;border-radius:999px;background:' + GD + ';box-shadow:0 6px 22px rgba(15,30,51,.28)}'
    + '.cb-appbar button{display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:0 13px;border:0;border-radius:999px;background:transparent;color:#fff;'
    + 'font:600 13px/1 Inter,system-ui,sans-serif;cursor:pointer;white-space:nowrap;-webkit-tap-highlight-color:transparent}'
    + '.cb-appbar button:active,.cb-appbar button[aria-expanded="true"]{background:rgba(255,255,255,.16)}'
    + '.cb-appbar svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}'
    + '@media (max-width:400px){.cb-appbar button{padding:0 10px;font-size:12px}}'
    + '@media print{.cb-appbar,.cb-panel,.cb-tab,.cb-scrim,.cb-save{display:none!important}html.cb-offline body::after{display:none}'
    + 'html.cb-print-history body>*:not(#cibus-history){display:none!important}'
    + 'html.cb-print-history #cibus-history{display:block!important;position:static!important;transform:none!important;visibility:visible!important;width:auto!important;box-shadow:none!important;border:0!important;background:#fff!important;overflow:visible!important}'
    + 'html.cb-print-history #cibus-history .cb-x,html.cb-print-history #cibus-history .cb-h-act,html.cb-print-history #cibus-history [data-cbh="tools"]{display:none!important}'
    + 'html.cb-print-history .cb-h li{break-inside:avoid}}';
  var st = document.createElement('style'); st.id = 'cibus-app-style'; st.textContent = css; document.head.appendChild(st);

  function net() { document.documentElement.classList.toggle('cb-offline', navigator.onLine === false); }
  window.addEventListener('online', net); window.addEventListener('offline', net); net();

  function rec() { try { var r = JSON.parse(localStorage.getItem(KEY) || 'null'); return r && r.v === 1 ? r : null; } catch (e) { return null; } }
  function setRec(r) { try { localStorage.setItem(KEY, JSON.stringify(r)); } catch (e) {} }

  /* ── Sheets (drawer + history), Calculo-style ── */
  var sheets = [];
  function sheet(id, title, inner) {
    var box = document.createElement('aside'); box.className = 'cb-panel no-print'; box.id = id;
    box.setAttribute('aria-labelledby', id + '-h'); box.setAttribute('aria-hidden', 'true'); box.setAttribute('role', 'dialog');
    box.innerHTML = '<h2 id="' + id + '-h"><img src="' + ICON + '" alt="">' + title + '<button type="button" class="cb-x" aria-label="Close">&times;</button></h2>' + inner;
    document.body.appendChild(box);
    var s = { box: box, opener: null };
    s.open = function (from) {
      sheets.forEach(function (o) { if (o !== s) o.close(true); });
      s.opener = from || document.activeElement; box.classList.add('cb-open'); scrim.classList.add('cb-open'); box.setAttribute('aria-hidden', 'false');
      if (s.onopen) s.onopen(); box.querySelector('.cb-x').focus(); sync();
    };
    s.close = function (quiet) {
      if (!box.classList.contains('cb-open')) return;
      box.classList.remove('cb-open'); box.setAttribute('aria-hidden', 'true');
      if (!sheets.some(function (o) { return o.box.classList.contains('cb-open'); })) scrim.classList.remove('cb-open');
      if ('#' + id === location.hash) try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
      if (!quiet && s.opener && s.opener.focus) try { s.opener.focus(); } catch (e) {}
      sync();
    };
    s.isOpen = function () { return box.classList.contains('cb-open'); };
    box.querySelector('.cb-x').addEventListener('click', function () { s.close(); });
    sheets.push(s);
    return s;
  }
  var scrim, tab, bar;
  function sync() {
    if (tab) tab.setAttribute('aria-expanded', String(app.isOpen()));
    if (bar) {
      bar.querySelector('[data-ab="more"]').setAttribute('aria-expanded', String(app.isOpen()));
      bar.querySelector('[data-ab="hist"]').setAttribute('aria-expanded', String(hist.isOpen()));
    }
  }

  var app, hist;
  function build() {
    scrim = document.createElement('div'); scrim.className = 'cb-scrim no-print'; document.body.appendChild(scrim);
    scrim.addEventListener('click', function () { sheets.forEach(function (o) { o.close(true); }); });
    app = sheet('cibus-app', 'Cibus: the label scanner as an app',
      '<p class="cb-lead">Cibus checks food packs in three steps, one at a time: <strong>Barcode Check</strong>, <strong>Ingredients Check</strong> and <strong>Nutrition Facts Check</strong>. It shows what each means for the kidneys. Install it like an app, and download it once so it works in the store with no signal.</p>'
      + '<div class="cb-grid"><div class="cb-card"><h3>Install on your phone or computer</h3>'
      + '<p data-cb="hint">Add Cibus to your home screen from your browser menu (<strong>Install app</strong> or <strong>Add to Home Screen</strong>). It opens full screen, like an app.</p>'
      + '<button type="button" class="cb-btn" data-cb="install" hidden>Install Cibus</button>'
      + '<ol data-cb="iossteps" hidden><li>In <strong>Safari</strong>, tap the <strong>&#8801;</strong> icon at the left end of the address bar (iPad) or the <strong>&#8943;</strong> button (iPhone). On versions before iOS 26, tap the <strong>Share</strong> button (a square with an arrow pointing up) and skip to step 3.</li>'
      + '<li>Tap <strong>Share</strong>.</li><li>Tap <strong>Add to Home Screen</strong>. If you don\'t see it, scroll down or tap <strong>View More</strong>.</li>'
      + '<li>Keep <strong>Open as Web App</strong> switched on, then tap <strong>Add</strong>.</li>'
      + '<li>Open <strong>Cibus</strong> from your Home Screen, tap <strong>More</strong>, then <strong>Download Cibus for offline use</strong>. Download inside the Home Screen app, not in a Safari tab: the two keep separate storage, and only the app\'s copy works offline.</li></ol></div>'
      + '<div class="cb-card" data-cb="off"><h3>Offline use</h3>'
      + '<p>The barcode reader, the text reader, the ingredient library and the page are saved on this device, so all three checks work with no signal. Only the optional online barcode lookup needs a connection.</p>'
      + '<button type="button" class="cb-btn" data-cb="dl">Download Cibus for offline use</button><span class="cb-meta" data-cb="meta"></span>'
      + '<p class="cb-warn" data-cb="iosnote" hidden><strong>iPhone and iPad:</strong> add Cibus to your Home Screen first, then open it from there and download. Safari and the Home Screen app keep separate storage, so a download in a Safari tab does not carry over.</p>'
      + '<p class="cb-note" data-cb="status" aria-live="polite"></p><progress data-cb="bar" max="1" value="0" hidden></progress>'
      + '<button type="button" class="cb-btn cb-ghost" data-cb="rm" hidden>Remove the offline copy</button>'
      + '<p class="cb-note">Use Wi-Fi and keep this page open while it downloads. If it stops, tap the button again: files already saved are kept. Updates download only what changed.</p></div>'
      + '<div class="cb-card"><h3>Your photos stay on your phone</h3>'
      + '<p>Labels and barcodes are read on this device. Photos, your profile and your saved scans are never uploaded. There are no accounts, ads or tracking.</p>'
      + '<p>The online barcode lookup is your choice (ask each time, always or never, under <strong>Choose your checks</strong>). It sends only the barcode number to Open Food Facts, a free public food database.</p>'
      + '<button type="button" class="cb-btn cb-ghost" data-cb="hist">My scans</button></div>'
      + '<div class="cb-card"><h3>About the scanner</h3><ul>'
      + '<li><a href="#cnc-barcode" data-cb="go">Barcode Check</a></li><li><a href="#ingredients" data-cb="go">Ingredients Check</a></li><li><a href="#cnc-nf" data-cb="go">Nutrition Facts Check</a></li>'
      + '<li><a href="/help" data-cb="go">Help and how-to</a></li>'
      + '<li><a href="/guides/calc-ckd-nutrition-rx" data-cb="go">Nutrition Calculator &amp; Meal Planner</a></li></ul>'
      + '<p class="cb-note">Cibus can misread a label, and labels can be wrong: always check the numbers against the package. Results are general guidance for your kidney stage, not a diet prescription. Your kidney doctor and dietitian set your limits.</p>'
      + '<p class="cb-note" data-cb="ver"></p></div></div>');
    hist = sheet('cibus-history', 'My scans',
      '<p class="cb-lead">Scans you saved on this device, newest first (up to ' + HMAX + '). They stay in this browser only.</p>'
      + '<div data-cbh="tools"><button type="button" class="cb-btn cb-ghost" data-cbh="print">Print for my doctor</button><button type="button" class="cb-btn cb-ghost" data-cbh="clear">Delete all</button></div>'
      + '<div data-cbh="list"></div>');
    hist.onopen = drawHistory;
    tab = document.createElement('button'); tab.type = 'button'; tab.className = 'cb-tab no-print';
    tab.setAttribute('aria-label', 'Open Cibus: install the label scanner app and download it for use without signal'); tab.setAttribute('aria-controls', 'cibus-app'); tab.setAttribute('aria-expanded', 'false');
    tab.innerHTML = '<img src="' + ICON + '" alt="" width="26" height="26"><span>Cibus</span>';
    document.body.appendChild(tab);
    tab.addEventListener('click', function () { app.isOpen() ? app.close() : app.open(tab); });
    app.box.querySelector('[data-cb="hist"]').addEventListener('click', function () { hist.open(); });
    app.box.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('[data-cb="go"]'); if (a && a.getAttribute('href').charAt(0) === '#') app.close(true); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') sheets.forEach(function (o) { if (o.isOpen()) o.close(); }); });
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href$="#cibus-app"],a[href$="#cibus-history"]'); if (!a) return;
      e.preventDefault(); (/history$/.test(a.getAttribute('href')) ? hist : app).open(a);
    });
    function fromHash() { if (location.hash === '#cibus-app') app.open(); else if (location.hash === '#cibus-history') hist.open(); else if (location.hash === '#scan') goScan(); }
    window.addEventListener('hashchange', fromHash);
    setTimeout(fromHash, 300);
  }

  /* ── Scan history ── */
  function hget() { try { var a = JSON.parse(localStorage.getItem(HKEY) || '[]'); return Array.isArray(a) ? a : []; } catch (e) { return []; } }
  function hset(a) { try { localStorage.setItem(HKEY, JSON.stringify(a.slice(0, HMAX))); return true; } catch (e) { return false; } }
  function anyDone() { return !!document.querySelector('#cnl-sumlist li.done, #cnl-sumlist li.db, #cnl-sumlist li.part'); }
  function current() {
    var out = $('cnl-out'), v = out && out.querySelector('.cn-verdict');
    if (!anyDone()) return null;
    var level = v ? ['ok', 'caution', 'high', 'unknown'].filter(function (c) { return v.classList.contains(c); })[0] || 'unknown' : 'unknown';
    var ls = window.RCMLabelState ? window.RCMLabelState.get() : {};
    var checks = [].slice.call(document.querySelectorAll('#cnl-sumlist li')).map(function (li) { return { c: li.className, t: [].slice.call(li.children).map(function (x) { return x.textContent.replace(/\s+/g, ' ').trim(); }).filter(Boolean).join(': ').slice(0, 160) }; });
    var vals = {}; FIELDS.forEach(function (f) { var x = $('cnl-' + f[0]); vals[f[0]] = x && x.value !== '' ? x.value : ''; });
    var ing = $('cnl-ing') ? $('cnl-ing').value : '';
    var flags = [].slice.call(document.querySelectorAll('#cnl-ingout .cni-item > summary')).map(function (s) { var lv = s.querySelector('.cni-lv'), nm = s.querySelector('b'); return ((lv ? lv.textContent.trim() + ': ' : '') + (nm ? nm.textContent : s.textContent)).replace(/\s+/g, ' ').trim().slice(0, 80); }).slice(0, 12);
    var sum = document.querySelector('#cnl-ingout .cni-sum'); sum = sum ? [].slice.call(sum.children).map(function (x) { return x.textContent.trim(); }).join(' · ') : '';
    return { t: Date.now(), level: level, verdict: v ? (v.querySelector('h4') || v).textContent.trim() : out && out.querySelector('.cn-needprofile') ? 'Not judged: patient not confirmed' : 'Nutrition Facts Check not done',
      who: window.RCMLabelState && window.RCMLabelState.who ? window.RCMLabelState.who() : '', state: ls, checks: checks,
      basis: $('cnl-basis') ? $('cnl-basis').value : 'serving', sg: ($('cnl-sg') || {}).value || '', amt: ($('cnl-amt') || {}).value || '', amtu: ($('cnl-amtu') || {}).value || 'serving',
      vals: vals, ing: ing.slice(0, 3000), flags: flags, sum: sum };
  }
  function saveRow() {
    var out = $('cnl-sumlist'); if (!out) return;
    var row = document.createElement('div'); row.className = 'cb-save no-print'; row.id = 'cibus-save'; row.hidden = true;
    row.innerHTML = '<input type="text" maxlength="80" placeholder="Product name (optional)" aria-label="Product name for this scan">'
      + '<button type="button" class="cb-btn">Save to my scans</button><button type="button" class="cb-btn cb-ghost" data-cbs="open">My scans</button>'
      + '<small aria-live="polite">Saved only on this device.</small>';
    out.parentNode.insertBefore(row, out.nextSibling);
    var inp = row.querySelector('input'), btn = row.querySelector('.cb-btn'), msg = row.querySelector('small');
    btn.addEventListener('click', function () {
      var c = current(); if (!c) return;
      c.name = inp.value.trim().slice(0, 80) || (c.state && c.state.product && c.state.product.name) || (c.state && c.state.barcode ? 'Barcode ' + c.state.barcode : 'Unnamed product');
      var a = hget(); a.unshift(c);
      if (hset(a)) { msg.textContent = 'Saved "' + c.name + '" to My scans on this device.'; inp.value = ''; }
      else msg.textContent = 'Could not save: this browser\'s storage is full or switched off.';
    });
    row.querySelector('[data-cbs="open"]').addEventListener('click', function () { hist.open(row.querySelector('[data-cbs="open"]')); });
    function show() { row.hidden = !anyDone(); }
    if (window.MutationObserver) new MutationObserver(show).observe(out, { childList: true, subtree: true });
    show();
  }
  function fmtWhen(ms) { try { return new Date(ms).toLocaleString('en-US', { year: 'numeric', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' }); } catch (e) { return ''; } }
  function drawHistory() {
    var a = hget(), box = hist.box.querySelector('[data-cbh="list"]'), tools = hist.box.querySelector('[data-cbh="tools"]');
    tools.hidden = !a.length;
    if (!a.length) { box.innerHTML = '<p class="cb-h-empty">No saved scans yet. After reading a label, tap <strong>Save to my scans</strong> under the result.</p>'; return; }
    box.innerHTML = '<ul class="cb-h">' + a.map(function (s, i) {
      var v = FIELDS.filter(function (f) { return s.vals && s.vals[f[0]] !== ''; }).map(function (f) { return f[1] + ' ' + s.vals[f[0]] + ' ' + f[2]; }).join(', ');
      return '<li><div class="cb-h-top"><span class="cb-h-dot ' + esc(s.level) + '" aria-hidden="true"></span><b>' + esc(s.name) + '</b></div>'
        + '<p class="cb-h-v">' + esc(s.verdict) + '</p>'
        + (s.who ? '<p class="cb-h-n">Judged for: ' + esc(s.who) + '</p>' : '')
        + (v ? '<p class="cb-h-n">Label (' + (s.basis === '100g' ? 'per 100 g or mL' : s.basis === '' ? 'basis not chosen' : 'per serving') + '): ' + esc(v) + '</p>' : '')
        + (s.checks && s.checks.length ? '<p class="cb-h-n">' + s.checks.filter(function (c) { return !/\b(todo|off)\b/.test(c.c); }).map(function (c) { return esc(c.t); }).join('<br>') + '</p>' : '')
        + (s.sum ? '<p class="cb-h-n">Ingredients: ' + esc(s.sum) + (s.flags && s.flags.length ? ' (' + esc(s.flags.join('; ')) + ')' : '') + '</p>' : '')
        + '<p class="cb-h-d">' + esc(fmtWhen(s.t)) + '</p>'
        + '<div class="cb-h-act"><button type="button" class="cb-btn cb-ghost" data-i="' + i + '" data-act="open">Open</button><button type="button" class="cb-btn cb-ghost" data-i="' + i + '" data-act="del">Delete</button></div></li>';
    }).join('') + '</ul>';
  }
  function reopen(s) {
    function set(id, v) { var x = $(id); if (x && v != null) x.value = v; }
    set('cnl-basis', s.basis); set('cnl-sg', s.sg); set('cnl-amt', s.amt); set('cnl-amtu', s.amtu);
    FIELDS.forEach(function (f) { set('cnl-' + f[0], s.vals ? s.vals[f[0]] : ''); });
    set('cnl-ing', s.ing || '');
    var fields = $('cnl-fields'); if (fields) fields.hidden = false;
    var hasV = FIELDS.some(function (f) { return s.vals && s.vals[f[0]] !== ''; });
    if (fields) fields.hidden = !hasV;
    [$('cnl-fields'), $('cnl-ing')].forEach(function (x) { if (x) { x.dispatchEvent(new Event('input', { bubbles: true })); x.dispatchEvent(new Event('change', { bubbles: true })); } });
    if (window.RCMLabelState && s.state) window.RCMLabelState.set(s.state);
    hist.close(true);
    var sum = $('cnl-sum'); if (sum) setTimeout(function () { sum.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 60);
  }
  function wireHistory() {
    hist.box.addEventListener('click', function (e) {
      var b = e.target.closest && e.target.closest('button[data-act]');
      if (b) {
        var a = hget(), i = +b.getAttribute('data-i');
        if (b.getAttribute('data-act') === 'del') { a.splice(i, 1); hset(a); drawHistory(); }
        else if (a[i]) reopen(a[i]);
        return;
      }
      var t = e.target.closest && e.target.closest('[data-cbh]');
      if (!t) return;
      if (t.getAttribute('data-cbh') === 'clear') {
        if (t.getAttribute('data-sure') === '1') { try { localStorage.removeItem(HKEY); } catch (x) {} t.removeAttribute('data-sure'); t.textContent = 'Delete all'; drawHistory(); }
        else { t.setAttribute('data-sure', '1'); t.textContent = 'Tap again to delete all'; setTimeout(function () { t.removeAttribute('data-sure'); t.textContent = 'Delete all'; }, 4000); }
      } else if (t.getAttribute('data-cbh') === 'print') {
        var h = document.documentElement; h.classList.add('cb-print-history');
        var done = function () { h.classList.remove('cb-print-history'); window.removeEventListener('afterprint', done); };
        window.addEventListener('afterprint', done); window.print(); setTimeout(done, 1500);
      }
    });
  }

  /* ── Installed app: bottom bar ── */
  function goScan() {
    sheets.forEach(function (o) { o.close(true); });
    var L = window.RCMLabelState;
    if (L) L.go(L.first());
  }
  function appBar() {
    document.documentElement.classList.add('cb-standalone');
    bar = document.createElement('nav'); bar.className = 'cb-appbar no-print'; bar.setAttribute('aria-label', 'Cibus navigation');
    bar.innerHTML =
      '<button type="button" data-ab="scan"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8V6a2 2 0 0 1 2-2h2M16 4h2a2 2 0 0 1 2 2v2M20 16v2a2 2 0 0 1-2 2h-2M8 20H6a2 2 0 0 1-2-2v-2"/><path d="M9 9h6M9 12h6M9 15h4"/></svg><span>Scan</span></button>'
      + '<button type="button" data-ab="hist" aria-controls="cibus-history" aria-expanded="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/><path d="M12 7v5l3 2"/></svg><span>My scans</span></button>'
      + '<button type="button" data-ab="prof"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg><span>Profile</span></button>'
      + '<button type="button" data-ab="more" aria-controls="cibus-app" aria-expanded="false"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="5" cy="12" r="1.2"/><circle cx="12" cy="12" r="1.2"/><circle cx="19" cy="12" r="1.2"/></svg><span>More</span></button>';
    document.body.appendChild(bar);
    bar.addEventListener('click', function (e) {
      var b = e.target.closest && e.target.closest('button[data-ab]'); if (!b) return;
      var k = b.getAttribute('data-ab');
      if (k === 'scan') goScan();
      else if (k === 'hist') hist.isOpen() ? hist.close() : hist.open(b);
      else if (k === 'more') app.isOpen() ? app.close() : app.open(b);
      else if (k === 'prof') { sheets.forEach(function (o) { o.close(true); }); var p = $('cnl-prof'); if (p) p.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    });
  }

  /* ── Install + one complete download (same rules as Calculo) ── */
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

  function offlineCard() {
    var box = app.box;
    function q(n) { return box.querySelector('[data-cb="' + n + '"]'); }
    var deferred = null;
    function showInstall() {
      var hint = q('hint'), btn = q('install'), steps = q('iossteps'), note = q('iosnote');
      if (standalone()) { btn.hidden = true; steps.hidden = true; note.hidden = true; hint.textContent = 'You are using the installed Cibus app.'; return; }
      if (ios()) { btn.hidden = true; steps.hidden = false; note.hidden = false; hint.textContent = 'On iPhone or iPad, add Cibus to your Home Screen:'; return; }
      if (deferred) { btn.hidden = false; hint.textContent = 'Adds a Cibus icon to your home screen or desktop. It opens full screen and works offline.'; }
    }
    window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); deferred = e; showInstall(); });
    window.addEventListener('appinstalled', function () { deferred = null; showInstall(); });
    showInstall();
    q('install').addEventListener('click', function () {
      if (!deferred) return; deferred.prompt();
      (deferred.userChoice || Promise.resolve()).then(function () { deferred = null; showInstall(); });
    });

    var dl = q('dl'), rm = q('rm'), stx = q('status'), bar2 = q('bar');
    if (!('caches' in window) || !('serviceWorker' in navigator)) { q('off').hidden = true; return; }
    var busy = false, cur = null, LABEL = 'Download Cibus for offline use';
    function fmtDate(ms) { try { return new Date(ms).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }); } catch (e) { return ''; } }
    function manifest() { return fetch(MAN, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); }
    function label(t) { tab.querySelector('span').textContent = t; }
    function status() {
      var r = rec(); dl.disabled = busy; rm.disabled = busy; dl.textContent = LABEL;
      if (!r) { stx.textContent = 'Not downloaded on this device yet.'; rm.hidden = true; return; }
      rm.hidden = false;
      var msg = r.done ? 'Cibus is saved on this device (' + num(r.n) + ' files, ' + fmtDate(r.at) + ').'
        : 'Download interrupted at ' + num(r.n) + ' of ' + num(r.total) + ' files. Tap the button again to resume.';
      if (!r.done) dl.textContent = 'Resume download';
      else if (cur && cur.h !== r.h) { msg += ' An update is available.'; dl.textContent = 'Update Cibus'; }
      else if (cur) dl.textContent = 'Up to date · check again';
      stx.textContent = msg;
    }
    status();
    function sizes(m) {
      var b = 0; m.files.forEach(function (f) { b += f[2]; });
      q('meta').textContent = 'About ' + Math.max(1, Math.round(b / 1e6)) + ' MB on the device';
      q('ver').textContent = 'Offline set ' + m.h + '.';
    }
    if (navigator.onLine !== false) manifest().then(function (m) {
      cur = m; sizes(m); if (!busy) status();
      var r0 = rec(); if (r0 && r0.done && r0.h && m.h !== r0.h && !busy) run();   // saved copy updates itself
    }, function () {});

    function run() {
      if (busy) return;
      if (navigator.onLine === false) { stx.textContent = 'You are offline. Connect to the internet to download.'; return; }
      busy = true; status(); bar2.hidden = false; bar2.value = 0; stx.textContent = 'Checking what needs downloading…';
      var lock = null; try { if (navigator.wakeLock) navigator.wakeLock.request('screen').then(function (l) { lock = l; }, function () {}); } catch (e) {}
      if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(function () {});
      var m, c, want = {}, have = {}, todo = [], ok = 0, failed = 0, total = 0;
      manifest().then(function (x) {
        m = x; cur = x; m.files.forEach(function (p) { want[location.origin + p[0]] = p; });
        return caches.open(SAVED);
      }).then(function (cache) { c = cache; return c.keys(); }).then(function (keys) {
        return Promise.all(keys.map(function (k) {
          if (!want[k.url]) return c.delete(k);
          return c.match(k).then(function (res) { have[k.url] = res && res.headers.get('X-RCM-Hash'); });
        }));
      }).then(function () {
        Object.keys(want).forEach(function (u) { if (have[u] !== want[u][1]) todo.push(u); });
        total = Object.keys(want).length; ok = total - todo.length;
        var need = todo.reduce(function (a, u) { return a + want[u][2]; }, 0);
        var room = (navigator.storage && navigator.storage.estimate) ? navigator.storage.estimate() : Promise.resolve(null);
        return room.then(function (e) {
          if (e && e.quota && e.quota - e.usage < need * 1.15) throw { msg: 'Not enough free storage on this device (about ' + num(Math.ceil(need / 1e6)) + ' MB more is needed). Free some space and tap the button again.' };
          bar2.max = total; bar2.value = ok;
          if (!todo.length) return;
          var i = 0;
          function save() { setRec({ v: 1, n: ok, total: total, at: Date.now(), h: m.h, done: false }); }
          function next() {
            if (i >= todo.length) return Promise.resolve();
            var u = todo[i++], p = want[u];
            return dlGet(u).then(function (v) {
              var ct = v[1] || 'application/octet-stream';
              return c.put(u, new Response(v[0], { headers: { 'Content-Type': ct, 'X-RCM-Hash': p[1] } }));
            }).then(function () { ok++; if (ok % 10 === 0) save(); }, function () { failed++; })
              .then(function () { bar2.value = ok; stx.textContent = 'Saving ' + num(ok) + ' of ' + num(total) + ' files… keep this page open.'; label('Saving ' + Math.floor(ok * 100 / total) + '%'); return next(); });
          }
          save();
          return dlPool(next);
        });
      }).then(function () {
        setRec({ v: 1, n: ok, total: total, at: Date.now(), h: failed ? '' : m.h, done: !failed });
        busy = false; bar2.hidden = true; status(); label('Cibus');
        if (failed) stx.textContent = num(failed) + (failed === 1 ? ' file' : ' files') + ' could not be saved, even after a retry. Tap Resume download to try just those again; files already saved are kept.';
      }).catch(function (err) {
        busy = false; bar2.hidden = true; status(); label('Cibus');
        stx.textContent = (err && err.msg) || 'The download stopped. Check your connection and tap the button again; files already saved are kept.';
      }).then(function () { try { if (lock) lock.release(); } catch (e) {} });
    }
    dl.addEventListener('click', run);
    rm.addEventListener('click', function () { if (busy) return; caches.delete(SAVED).then(function () { try { localStorage.removeItem(KEY); } catch (e) {} status(); }); });
  }

  function init() {
    if (document.querySelector('.cb-panel')) return;
    build(); wireHistory();
    if (standalone()) appBar();
    offlineCard();
    if ($('cnl-sumlist')) saveRow();
    else setTimeout(function () { if ($('cnl-sumlist') && !$('cibus-save')) saveRow(); }, 1500);   // the scanner draws its tool after load
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
