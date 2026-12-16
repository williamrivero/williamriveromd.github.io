/* Drug Reference redesign PREVIEW (Dec 1 2026). Source file: generate_drug_pages.py fingerprints it as
   assets/drug-v2.<hash>.js; the pre-paint head script loads it ONLY when <html> carries `drug-v2` (opt-in).
   It rearranges the page that drugdb.js already wired up: elements are MOVED (never copied or reworded), so every
   search, filter, view, interaction grade, kidney check and schedule keeps working exactly as on the normal page.
   Clinical text is never changed; the result summaries only point at what the page itself rendered. */
(function () {
  'use strict';
  // Reject missing values before URL construction; String(null) becomes a real /null request.
  function validLink(value) {
    return typeof value === 'string' && value.trim() !== '' &&
      !/(^|[/?#=&])(?:null|undefined|none)(?=$|[/?#=&.]|%23)/i.test(value);
  }
  var H = document.documentElement;
  if (!H.classList.contains('drug-v2') || window.__dv2) return;
  window.__dv2 = 1;
  var KEY = 'rcm-drug-v2';
  function $(id) { return document.getElementById(id); }
  function qs(s, r) { return (r || document).querySelector(s); }
  function qsa(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { if (attrs[k] != null) e.setAttribute(k, attrs[k]); });
    if (html != null) e.innerHTML = html;
    return e;
  }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function rd(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } }
  function wr(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  var mqPhone = matchMedia('(max-width: 760px)'), mqWide = matchMedia('(min-width: 1100px)');
  var ICON = {
    book: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/></svg>',
    play: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="m10 8.5 5.5 3.5-5.5 3.5z"/></svg>',
    print: '<svg viewBox="0 0 24 24" aria-hidden="true"><polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/></svg>',
    top: '<svg viewBox="0 0 24 24" aria-hidden="true"><polyline points="18 15 12 9 6 15"/></svg>',
    up: '<svg viewBox="0 0 24 24" aria-hidden="true"><polyline points="6 15 12 9 18 15"/></svg>',
    list: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/></svg>',
    grid: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1.5"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.5"/></svg>',
    filter: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M7 12h10M10 18h4"/></svg>',
    side: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16"/></svg>',
    search: '<svg class="dv-sico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    pill: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="8.5" width="13" height="7" rx="3.5" transform="rotate(-35 9 12)"/><path d="M7 15.3 10.8 9.9"/><circle cx="17.5" cy="16.5" r="4"/></svg>',
    clock: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    tag: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z"/><circle cx="7.5" cy="7.5" r="1.5"/></svg>',
    leaf: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19c8 0 14-6 14-15C10 4 5 9 5 15z"/><path d="M5 19 13 11"/></svg>',
    phone: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M12 7v7"/><path d="m9 11 3 3 3-3"/></svg>',
    home: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11 12 3l9 8"/><path d="M5 9.5V21h14V9.5"/></svg>'
  };

  /* ── preview banner + exit ── */
  (function banner() {
    if (H.classList.contains("dosis-reference")) return;
    var hdr = qs('header.site-header');
    var b = el('div', { 'class': 'dv-banner', role: 'note' },
      '<span><strong>Preview:</strong> the redesigned Drug Reference<span class="dv-bl">. Nothing has changed for other visitors</span>.</span>' +
      '<button type="button" id="dv-exit">Exit preview</button>');
    if (hdr && hdr.parentNode) hdr.parentNode.insertBefore(b, hdr.nextSibling); else document.body.insertBefore(b, document.body.firstChild);
    $('dv-exit').addEventListener('click', function () {
      try { localStorage.removeItem(KEY); sessionStorage.removeItem(KEY); } catch (e) {}
      var u = new URL(location.href);
      if (/\/drugs\/index-preview(\.html)?$/.test(u.pathname)) { location.href = '/drugs/'; return; }
      u.searchParams.delete('v2');
      location.href = u.pathname + (u.searchParams.toString() ? '?' + u.searchParams.toString() : '') + u.hash;
    });
  })();
  /* keep the preview when following links inside the Drug Reference from a ?v2=1 page in this tab (sessionStorage does it) */

  /* ── shared: sheets with a scrim, Esc and focus return ── */
  var scrim = el('div', { 'class': 'dv-scrim', hidden: '' });
  document.body.appendChild(scrim);
  var openSheet = null;
  function showSheet(cls, panel, opener, focusEl) {
    closeSheet(true);
    openSheet = { cls: cls, panel: panel, opener: opener };
    scrim.hidden = false; requestAnimationFrame(function () { scrim.classList.add('on'); });
    H.classList.add(cls); H.classList.add('dv-lock');
    if (opener) opener.setAttribute('aria-expanded', 'true');
    setTimeout(function () { var f = focusEl || qs('button, a, input, select', panel); if (f) f.focus({ preventScroll: true }); }, 60);
  }
  function closeSheet(quiet) {
    if (!openSheet) return;
    var s = openSheet; openSheet = null;
    H.classList.remove(s.cls); H.classList.remove('dv-lock');
    scrim.classList.remove('on'); setTimeout(function () { if (!openSheet) scrim.hidden = true; }, 260);
    if (s.opener) { s.opener.setAttribute('aria-expanded', 'false'); if (!quiet) s.opener.focus({ preventScroll: true }); }
  }
  scrim.addEventListener('click', function () { closeSheet(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && openSheet) { e.preventDefault(); closeSheet(); } });
  document.addEventListener('keydown', function (e) {   // keep Tab inside an open sheet
    if (e.key !== 'Tab' || !openSheet) return;
    var f = qsa('a[href], button:not([disabled]), input:not([disabled]), select, textarea, [tabindex="0"]', openSheet.panel)
      .filter(function (x) { return x.offsetParent !== null; });
    if (!f.length) return;
    if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
    else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
  });

  /* ── shared: the hero shows the first sentence of its text on screen; the rest stays in the page and prints ── */
  function firstSentence(p) {
    if (!p || p.getAttribute('data-dv-full')) return;
    var t = p.textContent.replace(/\s+/g, ' ').trim(), m = t.match(/^(.+?[.!?])\s+[A-Z]/);
    if (m && m[1].length < t.length) { p.setAttribute('data-dv-full', '1'); p.innerHTML = esc(m[1]) + '<span class="dv-rest"> ' + esc(t.slice(m[1].length).trim()) + '</span>'; }
  }

  var page = $('dd-index') ? 'index' : $('dd-ix') ? 'ix' : $('dd-ms') ? 'ms' : document.body.classList.contains('dd-mono') ? 'mono' : 'other';
  try {
    if (page === 'index') initIndex();
    else if (page === 'ix' || page === 'ms') initTool(page);
    else if (page === 'mono') initMono();
    if(H.classList.contains('dosis-reference')){
      var finishLayout=function(){
        if(page==='mono')arrangeReference();
        if(page==='index'||H.classList.contains('dr-reader'))referenceNavigation();
        if(page==='index')searchHome();
      };
      if(document.readyState==='complete')finishLayout();
      else document.addEventListener('DOMContentLoaded',finishLayout,{once:true});
    }
  } catch (err) { if (window.console) console.error('drug-v2', err); }

  /* ═════════════ Drug Reference home ═════════════ */
  function initIndex() {
    var idx = $('dd-index'), hero = qs('section.hero'), copy = hero && qs('.hero-copy', hero);
    var sq = $('dd-sq'), res = $('dd-results'), info = $('dd-sinfo'), az = $('dd-az'), vbox = $('dd-view');
    var browse = $('dd-browse'), facets = qs('.dd-facets', idx), alpha = $('dd-alpha');
    if (!copy || !sq || !browse) return;
    var h1 = qs('h1', copy), sub = qs('.hero-sub', copy);
    var fullSub = sub ? sub.cloneNode(true) : null;   // the full text moves to About; the hero keeps its first sentence
    firstSentence(sub);

    /* hero: search first, then compact chips */
    var sw = el('div', { 'class': 'dv-search' });
    var dds = qs('.dd-search', idx);
    sw.innerHTML = ICON.search;
    sw.appendChild(dds);
    var clr = el('button', { type: 'button', 'class': 'dv-clear', 'aria-label': 'Clear the search', hidden: '' }, '&times;');
    var kbd = el('span', { 'class': 'dv-kbd', 'aria-hidden': 'true' }, '/');
    sw.appendChild(clr); sw.appendChild(kbd);
    (sub || h1).insertAdjacentElement('afterend', sw);
    function syncClr() { clr.hidden = !sq.value; sw.classList.toggle('dv-has', !!sq.value); }
    sq.addEventListener('input', syncClr); syncClr();
    clr.addEventListener('click', function () { sq.value = ''; sq.dispatchEvent(new Event('input', { bubbles: true })); syncClr(); sq.focus(); });
    document.addEventListener('keydown', function (e) {
      if (e.altKey || !(e.key === '/' || ((e.metaKey || e.ctrlKey) && e.key === 'k'))) return;
      var t = e.target; if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
      e.preventDefault(); sq.focus(); sq.select();
    });
    var chips = el('div', { 'class': 'dv-chips no-print' });
    var ixA = qs('.dd-tool-ix', hero), msA = qs('.dd-tool-ms', hero), cta = $('dd-app-cta');
    chips.innerHTML =
      '<a class="dv-chip dv-teal" href="' + (ixA && validLink(ixA.getAttribute('href')) ? ixA.getAttribute('href') : '/drugs/interactions.html') + '">' + ICON.pill + 'Interaction checker</a>' +
      '<a class="dv-chip dv-teal" href="' + (msA && validLink(msA.getAttribute('href')) ? msA.getAttribute('href') : '/drugs/med-scheduler.html') + '">' + ICON.clock + 'Med Scheduler</a>' +
      '<a class="dv-chip" href="/drugs/supplements/">' + ICON.leaf + 'Food supplements</a>' +
      (cta ? '<a class="dv-chip dv-primary" href="#dd-app" id="dv-app">' + ICON.phone + 'Get Dosis</a>' : '');
    sw.insertAdjacentElement('afterend', chips);
    var dock=el('div',{'class':'dv-search-dock no-print',role:'search'});
    dock.appendChild(sw);
    hero.before(dock);
    var header=qs('header.site-header');
    function alignSearch(){
      dock.style.top=(header?Math.ceil(header.getBoundingClientRect().height):0)+'px';
    }
    alignSearch();
    if(header && window.ResizeObserver)new ResizeObserver(alignSearch).observe(header);
    var seeking=false;
    sq.addEventListener('input',function(){seeking=!!sq.value.trim();});
    new MutationObserver(function(){
      if(!seeking || document.activeElement!==sq)return;
      seeking=false;
      var target=res.children.length&&!info.querySelector('.dd-topic')?res:info;
      if(target)target.scrollIntoView({block:'start',behavior:'instant'});
    }).observe(res,{childList:true});
    if ($('dosis-learn')) {
      var learn = el('a', {'class':'dv-chip', href:'#dosis-learn'}, 'Discover Dosis');
      learn.onclick = function () { $('dosis-learn').open = true; };
      chips.appendChild(learn);
    }
    sq.placeholder = 'Search medicines';
    sq.setAttribute('aria-keyshortcuts', '/ Meta+k Control+k');
    var dvApp = $('dv-app');
    if (dvApp && cta) {   // same panel as the original install button (the Dosis left drawer)
      dvApp.addEventListener('click', function (e) { e.preventDefault(); cta.click(); });
      var syncCta = function () { dvApp.hidden = cta.hidden || getComputedStyle(cta).display === 'none' && cta.hasAttribute('hidden'); };
      syncCta();
    }

    /* quick chips + shelf */
    var quick = el('div', { 'class': 'dv-quick no-print', role: 'group', 'aria-label': 'Quick lists' },
      '<button type="button" class="dv-q" data-q="all" aria-pressed="true">All drugs</button>' +
      '<button type="button" class="dv-q" data-q="fav" aria-pressed="false">★ Favorites <span id="dv-nfav">0</span></button>' +
      '<button type="button" class="dv-q" data-q="rec" aria-pressed="false">Recently viewed <span id="dv-nrec">0</span></button>');
    // Remember selected drug names only, never free text typed into search.
    var historyKey = 'dosis-selected-names';
    function selectedNames() {
      var names = rd(historyKey, []);
      return Array.isArray(names) ? names.filter(function(n){return typeof n === 'string';}).slice(0,8) : [];
    }
    res.addEventListener('click',function(e){
      var a = e.target.closest('li[role=option] > a:first-child,li > a[role=option]:first-child');
      if (!a || !sq.value.trim()) return;
      var name = a.textContent.split('→').pop().trim();
      wr(historyKey,[name].concat(selectedNames().filter(function(n){return n !== name;})).slice(0,8));
    });
    quick.appendChild(el('button',{type:'button','class':'dv-q','data-q':'search','aria-pressed':'false'},'Recent searches'));
    var shelf = el('section', { 'class': 'dv-shelf no-print', id: 'dv-shelf', hidden: '', 'aria-live': 'polite' });
    var favRow = $('dd-favs');
    idx.insertBefore(quick, idx.firstChild);
    quick.insertAdjacentElement('afterend', shelf);
    var NAMES = null, namesP = null, curQ = 'all';
    function names() {
      if (!namesP) namesP = fetch(idx.getAttribute('data-src')).then(function (r) { return r.json(); }).then(function (j) { NAMES = {}; j.forEach(function (d) { NAMES[d.s] = d.n; }); }).catch(function () { NAMES = {}; });
      return namesP;
    }
    function list(k) { var v = rd(k, []); return Array.isArray(v) ? v.filter(function (x) { return typeof x === 'string' && /^[a-z0-9-]+$/.test(x); }) : []; }
    function counts() { $('dv-nfav').textContent = list('wgmr-drug-favs').length; $('dv-nrec').textContent = list('wgmr-drug-recent').length; }
    function nm(s) { return (NAMES && NAMES[s]) || s.replace(/-/g, ' '); }
    function paintShelf() {
      counts();
      qsa('.dv-q', quick).forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-q') === curQ ? 'true' : 'false'); });
      if (curQ === 'all') { shelf.hidden = true; return; }
      if (curQ === 'search') {
        shelf.hidden = false;
        var recent = selectedNames();
        shelf.innerHTML = '<h2>Recent searches</h2>';
        if (!recent.length) shelf.appendChild(el('p',{},'Medicines selected in search results will appear here on this device.'));
        recent.forEach(function(n){
          var pick = el('button',{type:'button'},esc(n));
          pick.onclick = function(){sq.value=n; sq.dispatchEvent(new Event('input')); sq.focus();};
          shelf.appendChild(pick);
        });
        if (recent.length) {
          var clear = el('button',{type:'button'},'Clear searches');
          clear.onclick = function(){wr(historyKey,[]);paintShelf();};
          shelf.appendChild(clear);
        }
        return;
      }
      var fav = curQ === 'fav', items = list(fav ? 'wgmr-drug-favs' : 'wgmr-drug-recent');
      shelf.hidden = false;
      var head = '<h2>' + (fav ? '★ Favorites' : 'Recently viewed') + '</h2>';
      if (!items.length) {
        shelf.innerHTML = head + '<p class="dv-empty">' + (fav ? 'No favorites yet. Open a drug and tap ☆ Favorite; favorites are saved only on this device.'
          : 'Nothing yet. Drugs you open or add to the interaction checker appear here, saved only on this device.') + '</p>';
        return;
      }
      var draw = function () {
        shelf.innerHTML = head + '<div class="dv-shelf-grid">' + items.map(function (s) { return '<a href="' + encodeURIComponent(s) + '.html">' + esc(nm(s)) + '</a>'; }).join('') + '</div>' +
          '<p class="dv-shelf-foot">' + (items.length > 1 ? '<a href="interactions.html?d=' + items.slice(0, 20).map(encodeURIComponent).join(',') + '">Check these together &rarr;</a>' : '') +
          (fav ? '' : '<button type="button" id="dv-rec-clear">Clear this list</button>') + '</p>';
        var c = $('dv-rec-clear');
        if (c) c.addEventListener('click', function () { wr('wgmr-drug-recent', []); paintShelf(); });
      };
      draw(); if (!NAMES) names().then(function () { if (curQ === (fav ? 'fav' : 'rec')) draw(); });
    }
    quick.addEventListener('click', function (e) { var b = e.target.closest('.dv-q'); if (!b) return; curQ = b.getAttribute('data-q'); paintShelf(); });
    sq.addEventListener('input',function(){if(curQ!=='all'){curQ='all';paintShelf();}});
    window.addEventListener('pageshow',paintShelf);
    document.addEventListener('rcm-favs', paintShelf);
    window.addEventListener('storage', paintShelf);
    counts();
    if (favRow) favRow.setAttribute('aria-hidden', 'true');

    /* sidebar: Browse by (the page's own tabs, moved), Filters (moved), More */
    var layout = el('div', { 'class': 'dv-layout' }), side = el('aside', { 'class': 'dv-side no-print', id: 'dv-side', 'aria-label': 'Browse and filter' }), main = el('div', { 'class': 'dv-main' });
    side.innerHTML = '<div class="dv-sheet-h"><span>Browse &amp; filter</span><button type="button" class="dv-sheet-x" aria-label="Close">&times;</button></div>' +
      '<div class="dv-sub" id="dv-browse-l">Browse by</div>';
    browse.setAttribute('aria-labelledby', 'dv-browse-l');
    browse.setAttribute('aria-orientation', 'vertical');
    qsa('[role=tab]', browse).forEach(function (b) { b.insertBefore(el('span', { 'class': 'dv-dot', 'aria-hidden': 'true' }), b.firstChild); });
    side.appendChild(browse);
    if (facets) { side.appendChild(el('div', { 'class': 'dv-sub' }, 'Filters')); side.appendChild(facets); }
    side.appendChild(el('div', { 'class': 'dv-sub' }, 'More'));
    side.appendChild(el('ul', { 'class': 'dv-more' },
      '<li><a href="/drugs/category/">' + ICON.tag + 'All drug classes</a></li>' +
      '<li><a href="/drugs/supplements/">' + ICON.leaf + 'Food supplements &amp; medical nutrition</a></li>' +
      '<li><a href="/drugs/interactions.html">' + ICON.pill + 'Interaction checker</a></li>' +
      '<li><a href="/drugs/med-scheduler.html">' + ICON.clock + 'Med Scheduler</a></li>'));
    var tb = el('div', { 'class': 'dv-tb', id: 'dv-tb' },
      '<div class="dv-tb-l"><h2 id="dv-title"><span class="dv-dot" aria-hidden="true"></span><span id="dv-title-t">Generic name</span></h2><span class="dv-count" id="dv-count" aria-live="polite"></span></div>' +
      '<div class="dv-tb-r no-print">' +
      '<button type="button" class="dv-btn dv-side-toggle" id="dv-side-toggle" aria-controls="dv-side" aria-expanded="true">' + ICON.side + '<span>Browse</span></button>' +
      '<button type="button" class="dv-btn dv-cats-btn" id="dv-cats" aria-controls="dv-side" aria-expanded="false">' + ICON.filter + '<span>Browse &amp; filter</span><span class="dv-badge" id="dv-nf" hidden>0</span></button>' +
      '<span class="dv-view" role="group" aria-label="Layout"><button type="button" class="dv-btn" data-m="cards" aria-label="Card layout" aria-pressed="true">' + ICON.grid + '<span>Cards</span></button>' +
      '<button type="button" class="dv-btn" data-m="list" aria-label="List layout" aria-pressed="false">' + ICON.list + '<span>List</span></button></span></div>');
    main.appendChild(tb);
    [info, res, alpha, az, vbox].forEach(function (x) { if (x) main.appendChild(x); });
    layout.appendChild(side); layout.appendChild(main);
    shelf.insertAdjacentElement('afterend', layout);
    var wrap = qs('.dd-browse-wrap', idx); if (wrap) wrap.remove();

    /* about: the rest of the hero (full intro, counts, update schedule, video) below the library */
    var about = el('section', { 'class': 'dv-about', 'aria-labelledby': 'dv-about-h' }, '<h2 id="dv-about-h">About the Drug Reference</h2>');
    var ag = el('div', { 'class': 'dv-about-grid' });
    if (fullSub) { fullSub.removeAttribute('id'); ag.appendChild(fullSub); }
    ['.dd-chips', '.hero-meta', '.xpl', 'style#xpl-css'].forEach(function (s) { var n = qs(s, copy); if (n) ag.appendChild(n); });
    about.appendChild(ag);
    var disc = qs('.disclaimer', idx);
    if (disc) disc.insertAdjacentElement('afterend', about); else idx.appendChild(about);

    /* toolbar: title, live count, Cards / List */
    var TITLES = {}; qsa('[role=tab]', browse).forEach(function (b) { TITLES[b.getAttribute('data-v')] = b.textContent.trim(); });
    var NOUN = { generic: ['generic', 'generics'], brand: ['brand', 'brands'] };
    function curView() { var b = qs('[role=tab][aria-selected="true"]', browse); return b ? b.getAttribute('data-v') : 'generic'; }
    function visibleLis(root) {
      return qsa('li', root).filter(function (li) { return !li.closest('[hidden]') && li.parentNode && li.parentNode.classList.contains('dd-list'); }).length;
    }
    var pend = 0;
    function recount() {
      if (pend) return; pend = requestAnimationFrame(function () {
        pend = 0;
        var v = curView(), t = TITLES[v] || 'Drug Reference', n, noun = NOUN[v] || ['entry', 'entries'];
        idx.setAttribute('data-dv-v', v);
        $('dv-title').querySelector('.dv-dot').parentNode.setAttribute('data-v', v);
        if (!res.hidden && v === 'generic') {
          var m = (info.textContent || '').match(/of ([\d,]+)/), opts = qsa('[role=option]', res).length;
          n = m ? parseInt(m[1].replace(/,/g, ''), 10) : opts;
          $('dv-title-t').textContent = sq.value.trim() ? 'Search results' : 'Filtered list';
          $('dv-count').textContent = n ? n.toLocaleString('en-US') + (n === 1 ? ' match' : ' matches') + (opts < n ? ' (first ' + opts + ' shown)' : '') : 'No matches';
        } else {
          $('dv-title-t').textContent = t;
          n = v === 'generic' ? visibleLis(az) : visibleLis(vbox);
          $('dv-count').textContent = n ? n.toLocaleString('en-US') + ' ' + (n === 1 ? noun[0] : noun[1]) : '';
        }
        var nf = 0; if (facets) qsa('select', facets).forEach(function (s) { if (s.value) nf++; }), qsa('input[type=checkbox]', facets).forEach(function (c) { if (c.checked) nf++; });
        var bd = $('dv-nf'); bd.textContent = nf; bd.hidden = !nf;
      });
    }
    new MutationObserver(recount).observe(main, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden', 'aria-selected'] });
    browse.addEventListener('click', function () { recount(); if (mqPhone.matches && openSheet) closeSheet(); });
    if (facets) facets.addEventListener('change', recount);
    recount();
    var MODE = 'rcm-drug-view-mode';
    function setMode(m) {
      idx.classList.toggle('dv-list', m === 'list');
      qsa('[data-m]', tb).forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-m') === m ? 'true' : 'false'); });
    }
    setMode((function () { try { return localStorage.getItem(MODE) || 'list'; } catch (e) { return 'list'; } })());
    tb.addEventListener('click', function (e) {
      var b = e.target.closest('[data-m]'); if (b) { setMode(b.getAttribute('data-m')); try { localStorage.setItem(MODE, b.getAttribute('data-m')); } catch (x) {} }
    });

    /* phones: bottom sheet; tablets: collapsible sidebar */
    var cats = $('dv-cats'), stog = $('dv-side-toggle');
    cats.addEventListener('click', function () { showSheet('dv-side-open', side, cats, qs('[role=tab][aria-selected="true"]', browse)); });
    qs('.dv-sheet-x', side).addEventListener('click', function () { closeSheet(); });
    var COL = 'rcm-drug-side';
    function setCollapsed(c) { H.classList.toggle('dv-nav-collapsed', c); stog.setAttribute('aria-expanded', c ? 'false' : 'true'); }
    setCollapsed((function () { try { return localStorage.getItem(COL) === '0'; } catch (e) { return false; } })());
    stog.addEventListener('click', function () { var c = !H.classList.contains('dv-nav-collapsed'); setCollapsed(c); try { localStorage.setItem(COL, c ? '0' : '1'); } catch (e) {} });
    mqPhone.addEventListener && mqPhone.addEventListener('change', function () { if (!mqPhone.matches && openSheet && openSheet.cls === 'dv-side-open') closeSheet(true); });
    /* a search typed in the hero shows its results in the library */
    sq.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !qs('[role=option][aria-selected="true"]', res)) { var t = $('dv-tb'); if (t && sq.value.trim()) setTimeout(function () { t.scrollIntoView({ block: 'start', behavior: 'smooth' }); }, 60); } });
  }

  /* ═════════════ Tools: interaction checker and Med Scheduler ═════════════ */
  function initTool(kind) {
    var root = $(kind === 'ix' ? 'dd-ix' : 'dd-ms'), hero = qs('section.hero'), copy = hero && qs('.hero-copy', hero);
    if (!root || !copy) return;
    firstSentence(qs('.hero-sub', copy));
    var about = qs('.dd-ix-about', root), xpl = qs('.xpl', copy);
    var out = $(kind === 'ix' ? 'dd-ix-out' : 'ms-out');

    /* hero chips */
    var other = kind === 'ix' ? ['/drugs/med-scheduler.html', ICON.clock, 'Med Scheduler'] : ['/drugs/interactions.html', ICON.pill, 'Interaction checker'];
    var chips = el('div', { 'class': 'dv-chips no-print' },
      '<button type="button" class="dv-chip dv-teal" id="dv-learn-btn" aria-controls="dv-learn" aria-expanded="false">' + ICON.book + 'Learn</button>' +
      (xpl ? '<button type="button" class="dv-chip" id="dv-video-btn" aria-controls="dv-learn" aria-expanded="false">' + ICON.play + 'Video</button>' : '') +
      '<a class="dv-chip" href="' + other[0] + '">' + other[1] + other[2] + '</a>' +
      '<a class="dv-chip dv-hide-phone" href="/drugs/">' + ICON.home + 'Drug Reference</a>');
    var meta = qs('.hero-meta', copy);
    (meta || qs('h1', copy)).insertAdjacentElement('afterend', chips);

    /* two columns: the tool (inputs and the full output) | the result summary */
    var cols = el('div', { 'class': 'dv-cols' }), tool = el('div', { 'class': 'dv-tool' });
    Array.prototype.slice.call(root.childNodes).forEach(function (n) { if (n !== about) tool.appendChild(n); });
    var resBox = el('aside', { 'class': 'dv-res no-print', id: 'dv-res', 'aria-label': kind === 'ix' ? 'Interaction check result' : 'Schedule summary' },
      '<button type="button" class="dv-res-bar" id="dv-res-bar" aria-controls="dv-res-body" aria-expanded="false"><span class="dv-res-k">' + (kind === 'ix' ? 'Result' : 'Schedule') + '</span>' +
      '<span class="dv-res-t" id="dv-res-t"></span>' + ICON.up + '</button>' +
      '<div class="dv-res-head"><h2>' + (kind === 'ix' ? 'Result' : 'Schedule summary') + '</h2><button type="button" class="dv-sheet-x" aria-label="Close">&times;</button></div>' +
      '<div class="dv-res-body" id="dv-res-body"></div><div class="dv-res-acts" id="dv-res-acts"></div>');
    cols.appendChild(tool); cols.appendChild(resBox);
    root.insertBefore(cols, root.firstChild);
    H.classList.add('dv-has-bar');
    var body = $('dv-res-body'), acts = $('dv-res-acts'), line = $('dv-res-t'), bar = $('dv-res-bar');
    bar.addEventListener('click', function () { showSheet('dv-res-open', resBox, bar, qs('.dv-sheet-x', resBox)); });
    qs('.dv-sheet-x', resBox).addEventListener('click', function () { closeSheet(); });
    mqWide.addEventListener && mqWide.addEventListener('change', function () { if (mqWide.matches && openSheet && openSheet.cls === 'dv-res-open') closeSheet(true); });
    function goTo(target) {
      if (!target) return;
      if (openSheet) closeSheet(true);
      var d = target.closest('details'); if (d && !d.open) d.open = true;
      target.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      target.classList.remove('dv-flash'); void target.offsetWidth; target.classList.add('dv-flash');
    }
    body.addEventListener('click', function (e) {
      var b = e.target.closest('[data-go]'); if (!b) return;
      e.preventDefault(); goTo($(b.getAttribute('data-go')));
    });

    /* Learn drawer: how the tool works (the page's own section, moved) and the explainer video */
    var learn = el('aside', { 'class': 'dv-learn', id: 'dv-learn', role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': 'dv-learn-t' },
      '<div class="dv-learn-h"><strong id="dv-learn-t">Learn</strong><button type="button" class="dv-sheet-x" aria-label="Close">&times;</button></div>' +
      '<div class="dv-tabs" role="tablist" aria-label="Learn"><button type="button" role="tab" id="dv-lt-how" aria-controls="dv-lp-how" aria-selected="true">How it works</button>' +
      (xpl ? '<button type="button" role="tab" id="dv-lt-vid" aria-controls="dv-lp-vid" aria-selected="false" tabindex="-1">Video</button>' : '') + '</div>' +
      '<div class="dv-learn-b"><div role="tabpanel" id="dv-lp-how" aria-labelledby="dv-lt-how"></div>' + (xpl ? '<div role="tabpanel" id="dv-lp-vid" aria-labelledby="dv-lt-vid" hidden></div>' : '') + '</div>');
    document.body.appendChild(learn);
    if (about) $('dv-lp-how').appendChild(about);
    if (xpl) { $('dv-lp-vid').appendChild(xpl); var xs = $('xpl-css'); if (xs) $('dv-lp-vid').appendChild(xs); }
    function tab(which) {
      qsa('[role=tab]', learn).forEach(function (t) { var on = t.id === 'dv-lt-' + which; t.setAttribute('aria-selected', on ? 'true' : 'false'); t.tabIndex = on ? 0 : -1; });
      qsa('[role=tabpanel]', learn).forEach(function (p) { p.hidden = p.id !== 'dv-lp-' + which; });
    }
    qsa('[role=tab]', learn).forEach(function (t) {
      t.addEventListener('click', function () { tab(t.id.slice(6)); });
      t.addEventListener('keydown', function (e) {
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
        var all = qsa('[role=tab]', learn), i = all.indexOf(t), j = (i + (e.key === 'ArrowRight' ? 1 : -1) + all.length) % all.length;
        e.preventDefault(); all[j].click(); all[j].focus();
      });
    });
    function openLearn(which, opener) { tab(which); showSheet('dv-learn-open', learn, opener, $('dv-lt-' + which)); }
    qs('.dv-sheet-x', learn).addEventListener('click', function () { closeSheet(); });
    $('dv-learn-btn').addEventListener('click', function () { openLearn('how', this); });
    if ($('dv-video-btn')) $('dv-video-btn').addEventListener('click', function () { openLearn('vid', this); });

    /* icon rail (desktop with a mouse) */
    var rail = el('nav', { 'class': 'dv-rail no-print', 'aria-label': 'Tool shortcuts' },
      '<button type="button" data-tip="How it works" aria-label="How it works" data-r="how" aria-controls="dv-learn" aria-expanded="false">' + ICON.book + '</button>' +
      (xpl ? '<button type="button" data-tip="Explainer video" aria-label="Explainer video" data-r="vid" aria-controls="dv-learn" aria-expanded="false">' + ICON.play + '</button>' : '') +
      '<button type="button" data-tip="Print" aria-label="Print" data-r="print">' + ICON.print + '</button>' +
      '<button type="button" data-tip="Back to top" aria-label="Back to top" data-r="top">' + ICON.top + '</button>');
    document.body.appendChild(rail);
    H.classList.add('dv-has-rail');
    rail.addEventListener('click', function (e) {
      var b = e.target.closest('[data-r]'); if (!b) return;
      var r = b.getAttribute('data-r');
      if (r === 'how' || r === 'vid') openLearn(r, b);
      else if (r === 'print') window.print();
      else window.scrollTo({ top: 0, behavior: 'smooth' });
    });

    /* result summary (derived from what the page rendered; nothing reworded) */
    var stale = false, lastOut = 0;
    function paint() {
      var html = '', t = '', a = '';
      if (kind === 'ix') {
        var sum = qs('.dd-ix-sum', out), pairs = qsa('.dd-ix-pair', out), kid = qs('.dd-ix-kidney', out), also = qsa('.dd-ix-also', out);
        if (!sum) {
          var n0 = qs('.dd-note', out);
          t = n0 ? n0.textContent.trim() : 'Add medicines to check them.';
          html = '<p class="dv-res-empty">' + esc(t) + '</p>';
          t = 'No check yet: add two or more medicines';
        } else {
          t = sum.textContent.replace(/\s+/g, ' ').trim();
          html = '<p class="dv-res-line">' + sum.innerHTML + '</p>';
          if (pairs.length) {
            html += '<div class="dv-res-sec"><h3>Interacting pairs</h3><ul class="dv-res-list">' + pairs.map(function (p, i) {
              if (!p.id) p.id = 'dv-pair-' + i;
              var h3 = qs('h3', p), g = h3 && qs('.dd-ix-g', h3), names = h3 ? h3.textContent.replace(g ? g.textContent : '', '').trim() : '';
              return '<li><button type="button" class="dv-res-go" data-go="' + p.id + '">' + (g ? g.outerHTML : '') + '<span>' + esc(names) + '</span></button></li>';
            }).join('') + '</ul></div>';
          }
          if (kid) {
            if (!kid.id) kid.id = 'dv-kidney';
            var kn = qsa(':scope > ul > li', kid).length;
            html += '<div class="dv-res-sec"><h3>Kidney</h3><ul class="dv-res-list"><li><button type="button" class="dv-res-go" data-go="' + kid.id + '"><span>Kidney checks' + (kn ? ' (' + kn + ')' : '') + '</span></button></li></ul></div>';
          }
          if (also.length) {
            html += '<div class="dv-res-sec"><h3>Also on the page</h3><ul class="dv-res-list">' + also.map(function (d, i) {
              if (!d.id) d.id = 'dv-also-' + i;
              var s = qs('summary', d);
              return '<li><button type="button" class="dv-res-go" data-go="' + d.id + '"><span>' + esc(s ? s.textContent.trim() : 'More') + '</span></button></li>';
            }).join('') + '</ul></div>';
          }
          var cov = qs('.dd-ix-cov', out);
          if (cov) html += '<p class="dv-res-note">' + cov.innerHTML + '</p>';
        }
        a = '<button type="button" class="dv-btn" data-act="share">Copy link</button><button type="button" class="dv-btn" data-act="print">' + ICON.print + 'Print</button>';
      } else {
        var days = qsa('.dd-ms-day', out), warn = qs('.dd-ms-warn', out), burden = qs('.dd-pc-burden', out);
        if (!days.length) {
          var n1 = qs('.dd-note', out);
          html = '<p class="dv-res-empty">' + (n1 ? esc(n1.textContent.trim()) : 'No schedule yet. Set the patient\'s day, add the medicines, then tap <strong>Build the schedule</strong>.') + '</p>';
          t = n1 ? n1.textContent.trim() : 'No schedule yet';
        } else {
          var parts = [];
          days.forEach(function (d, i) {
            if (!d.id) d.id = 'dv-day-' + i;
            var h = qs('h3', d), rows = qsa('tbody > tr', d);
            parts.push((h ? h.textContent.split(' (')[0] : 'Day') + ': ' + rows.length + ' dose time' + (rows.length === 1 ? '' : 's'));
            html += '<div class="dv-res-sec"><h3>' + esc(h ? h.textContent : '') + '</h3><table class="dv-res-tt"><tbody>' + rows.map(function (r) {
              var tm = qs('.dd-ms-time', r), meds = qsa('td li strong', r).map(function (s) { return esc(s.textContent); });
              return '<tr><th scope="row">' + esc(tm ? tm.textContent : '') + '</th><td>' + meds.join('<br>') + '</td></tr>';
            }).join('') + '</tbody></table><ul class="dv-res-list" style="margin-top:6px"><li><button type="button" class="dv-res-go" data-go="' + d.id + '"><span>Open this timetable</span></button></li></ul></div>';
          });
          if (warn) {
            if (!warn.id) warn.id = 'dv-warn';
            var wn = qsa('li', warn).length;
            parts.push(wn + ' spacing rule' + (wn === 1 ? '' : 's') + ' not met');
            html = '<ul class="dv-res-list"><li><button type="button" class="dv-res-go" data-go="' + warn.id + '"><span><strong>' + esc((qs('h3', warn) || { textContent: '' }).textContent) + '</strong> (' + wn + ')</span></button></li></ul>' + html;
          }
          if (burden) html += '<p class="dv-res-note">' + burden.innerHTML + '</p>';
          t = parts.join(' · ');
        }
        a = '<button type="button" class="dv-btn dv-go" data-act="build">Build the schedule</button>' + (days.length ? '<button type="button" class="dv-btn" data-act="print">' + ICON.print + 'Print patient sheet</button>' : '');
      }
      body.innerHTML = '<p class="dv-res-stale" id="dv-stale"' + (stale ? '' : ' hidden') + '><span>Inputs changed: ' + (kind === 'ms' ? 'build again' : 'updating') + '</span>' +
        (kind === 'ms' ? '<button type="button" data-act="build">Build again</button>' : '') + '</p>' + html;
      acts.innerHTML = a;
      line.textContent = t;
      bar.setAttribute('aria-label', (kind === 'ix' ? 'Result: ' : 'Schedule: ') + t + '. Open the summary');
    }
    function act(e) {
      var b = e.target.closest('[data-act]'); if (!b) return;
      var k = b.getAttribute('data-act');
      if (k === 'print') { closeSheet(true); window.print(); }
      else if (k === 'share') { var s = $('dd-ix-share'); if (s) { s.click(); b.textContent = 'Link copied'; setTimeout(function () { b.textContent = 'Copy link'; }, 1800); } }
      else if (k === 'build') { var bb = $('ms-build'); if (bb) { closeSheet(true); bb.click(); } }
    }
    acts.addEventListener('click', act); body.addEventListener('click', act);
    var pending = 0;
    new MutationObserver(function () {
      stale = false; lastOut = Date.now();
      if (pending) return; pending = requestAnimationFrame(function () { pending = 0; paint(); });
    }).observe(out, { childList: true, subtree: true });
    if (kind === 'ms') {   // the scheduler builds on demand: flag edits made after the last build
      var grid = qs('.dd-ms-grid', tool);
      var mark = function (e) {
        if (e && e.target && e.target.closest && e.target.closest('#ms-build')) return;
        if (!qs('.dd-ms-day', out) || Date.now() - lastOut < 800) return;
        stale = true; var s = $('dv-stale'); if (s) s.hidden = false;
        line.textContent = 'Inputs changed: build again';
      };
      if (grid) { grid.addEventListener('input', mark); grid.addEventListener('change', mark);
        new MutationObserver(function () { mark(); }).observe($('ms-list') || grid, { childList: true }); }
    }
    paint();
  }

  /* ═════════════ Monographs ═════════════ */
  function clinicalView(main) {
    var meta = JSON.parse(main.dataset.clinical || '{}');
    var adult = $('dosing-adult'), renal = $('kidney-dosing');
    var list = adult && meta.summary && qs(':scope > ul.dd-uselist',adult);
    var warning = $('boxed-warning');
    function reviewed(record) {
      return record.date ? 'Reviewed ' + record.date : 'Reviewed · date unavailable';
    }
    function jump(target, text) {
      return el('a',{href:'#'+target},esc(text));
    }
    function sourceLine(section, record, label) {
      if (!section) return;
      var line = el('div',{'class':'dc-source'});
      if (record) line.appendChild(el('span',{},esc(label + ' · ' + reviewed(record))));
      if ($('references')) line.appendChild(jump('references','References'));
      if (line.childElementCount) qs('h2',section).insertAdjacentElement('afterend',line);
    }
    var panel = el('section',{'class':'dc-overview no-print',id:'clinical-overview','aria-labelledby':'dc-title'},
      '<h2 id="dc-title">At a glance</h2>');
    var safety = el('nav',{'class':'dc-safety','aria-label':'Safety information'});
    [['boxed-warning','Boxed warning'],['contraindications','Contraindications'],['warnings','Precautions'],
     ['interactions','Interactions'],['monitoring','Monitoring']].forEach(function(pair){
      if ($(pair[0])) safety.appendChild(jump(pair[0],pair[1]));
    });
    if (safety.childElementCount) panel.appendChild(safety);
    function line(title,target,value,credit) {
      var row=el('div',{'class':'dc-line'}), heading=el('div',{'class':'dc-heading'});
      if($(target)) heading.appendChild(jump(target,title));
      else heading.textContent=title;
      if(credit) heading.appendChild(el('small',{},esc(credit)));
      row.appendChild(heading);
      if(typeof value==='string')row.appendChild(el('div',{},esc(value)));
      else {
        var copy=value.cloneNode(true);
        copy.removeAttribute('id');
        qsa('[id]',copy).forEach(function(n){n.removeAttribute('id');});
        row.appendChild(copy);
      }
      panel.appendChild(row);
    }
    var klass=qs('.dd-crumb a:nth-of-type(2)'), forms=qs('#dosage-forms > ul.dd-uselist');
    var count=qs('#dd-count');
    var formTypes=forms?qsa('li > strong',forms).map(function(x){return x.textContent.trim();}):[];
    var className=meta.className || (klass && klass.textContent.trim());
    if(klass && meta.className)klass.textContent=meta.className;
    if(meta.scopeNote)line('Reference formulation','formulations',meta.scopeNote);
    if(className)line('Drug class','drug-class',className);
    var useList=qs('#use > .dd-uselist');
    if(!list && useList && useList.textContent.length<=440)line('Uses','use',useList,qs('#use h2').textContent);
    else if(!list && $('use'))line('Uses','use',qs('#use h2').textContent);
    else if(!list && $('component-info'))line('Components','component-info','See individual ingredient information. Combination dosing is not established by component guidance.');
    if(!list)line('Adult dosing','dosing-adult',$('dosing-adult')?'See dosing and administration for the reference formulation.':'No adult regimen shown. Verify the product insert.');
    if (list) {
      var menu=el('div',{'class':'dc-line'});
      menu.appendChild(el('div',{'class':'dc-heading'},'<a href="#dosing-adult">Adult dosing</a><small>'+esc(reviewed(meta.summary))+'</small>'));
      var choices = el('div',{'class':'dc-choices'});
      qsa(':scope > li',list).forEach(function(li,i){
        var name=qs(':scope > strong',li);
        li.id='adult-regimen-'+(i+1);
        choices.appendChild(jump(li.id,name ? name.textContent.replace(/:$/,'') : 'Regimen '+(i+1)));
      });
      menu.appendChild(choices);
      var preview=el('div',{'aria-live':'polite'});
      preview.textContent='Choose an indication to see the dose.';
      choices.addEventListener('click',function(e){
        var a=e.target.closest('a');
        if(!a||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
        var item=$(a.hash.slice(1));
        if(!item)return;
        e.preventDefault();
        qsa('a',choices).forEach(function(link){
          if(link===a)link.setAttribute('aria-current','true');
          else link.removeAttribute('aria-current');
        });
        preview.replaceChildren();
        var dose=item.cloneNode(true);dose.removeAttribute('id');
        var box=el('ul',{'class':'dd-uselist'});box.appendChild(dose);preview.appendChild(box);
        var context=qs(':scope > .dd-dose-context',adult);
        if(context)preview.appendChild(context.cloneNode(true));
        var note=qs(':scope > p.dd-note',adult);
        if(note)preview.appendChild(note.cloneNode(true));
        preview.appendChild(jump(item.id,'Full dosing context'));
      });
      menu.appendChild(preview);panel.appendChild(menu);
      list.classList.add('dc-regimens');
    }
    var kidneyText=renal && qs('.dd-kidney-sum',renal);
    if(meta.kidney && renal)line('Kidney dosing','kidney-dosing',kidneyText||'See the reviewed kidney recommendations.',reviewed(meta.kidney));
    else line('Kidney dosing','kidney-dosing','No reviewed RCM regimen for this entry. Check the applicable product label.');
    var monitoring=qs('#monitoring > ul.dd-uselist');
    if(monitoring && monitoring.textContent.length<=420)line('Monitoring','monitoring',monitoring);
    var productText=count?count.textContent.trim():'Verify Philippine registration';
    formTypes=formTypes.filter(function(v){return !/\band$/i.test(v);});
    if(!formTypes.length)formTypes=meta.forms||[];
    var disp=qsa('.hero .dd-chips > :is(.dd-rx,.dd-otc,.dd-hr)').map(function(x){return x.textContent.trim();});
    if(!list && !meta.kidney && disp.length)line('Dispensing','products',disp.join(' · '));
    if(forms && !list && forms.textContent.length<=165)line('Forms and strengths','dosage-forms',forms);
    if(formTypes.length && !(forms && !list && forms.textContent.length<=165))productText+=' · '+formTypes.slice(0,3).join(', ')+(formTypes.length>3?' and '+(formTypes.length-3)+' more':'');
    line('PH products','products',productText);
    if(meta.label || $('references')){
      var sources=el('div',{'class':'dc-source'});
      if(meta.label){
        var l=meta.label, text='US label'+(l.version?' · v'+l.version:'')+(l.date?' · '+l.date:'');
        sources.appendChild(l.url && /^https?:\/\//i.test(l.url) ? el('a',{href:l.url,rel:'noopener',target:'_blank'},esc(text)+' ↗') : el('span',{},esc(text)));
      }
      if($('formulations'))sources.appendChild(jump('formulations','Check formulation'));
      if($('references'))sources.appendChild(jump('references','All sources'));
      panel.appendChild(sources);
    }
    var first=qs(':scope > section',main);

    if(first && qs('.dc-line',panel)) main.insertBefore(panel,first);
    else if(first && safety.childElementCount) main.insertBefore(safety,first);
    if(warning)warning.setAttribute('aria-label','US boxed warning');
    sourceLine(adult,list ? meta.summary : null,'RCM adult dosing');
    sourceLine(renal,meta.kidney,'RCM kidney guidance');
    // Keep all dosing notes, scope and adjacent regimens visible while navigating.
    function picker(section, items, prompt, getName){
      if(!section || items.length<2)return;
      var select=el('select',{'class':'dc-picker no-print','aria-label':prompt});
      select.add(new Option(prompt,''));
      items.forEach(function(item,i){
        if (!item.id) item.id=section.id+'-item-'+(i+1);
        select.add(new Option(getName(item,i),item.id));
      });
      select.onchange=function(){
        var target=$(select.value);
        if(!target)return;
        if(target.tagName==='DETAILS')target.open=true;
        location.hash=target.id;
        target.setAttribute('tabindex','-1');target.focus({preventScroll:true});
        target.scrollIntoView({block:'start'});
        select.selectedIndex=0;
      };
      section.insertBefore(select,items[0].parentNode===section?items[0]:items[0].parentNode);
    }
    if(list)picker(adult,qsa(':scope > li',list),'Jump to an adult regimen',function(x,i){
      var title=qs('strong',x);return title?title.textContent.replace(/:$/,''):'Regimen '+(i+1);
    });
    var group=$('label-dosage-and-administration');
    if(group)picker(group,qsa(':scope > details',group),'Jump to a US label subsection',function(x){return qs('summary',x).textContent.trim();});
    if(!renal || !meta.kidney)return;
    var nav=el('nav',{'class':'dc-settings no-print','aria-label':'Kidney dosing details'});
    var mapped={};
    qsa('.dd-kcell[id^="kd-"]',renal).forEach(function(cell){
      var key=cell.id.slice(3),field=/^b\d+$/.test(key)?'bands':key;
      if(!mapped[field]){
        mapped[field]=cell.id;
        nav.appendChild(jump(cell.id,field==='bands'?'Kidney function':qs('dt',cell).textContent+(meta.kidney.noData?.includes(field)?' · NO DATA':'')));
      }
      var refs=meta.kidney[field];
      if(!refs || !refs.length)return;
      var detail=el('details',{'class':'dc-evidence'},'<summary>Sources ('+refs.length+')</summary>');
      refs.forEach(function(r){
        var cite=el('p',{},esc(r[0]));
        if(/^https?:\/\//i.test(r[1])) cite.appendChild(el('a',{href:r[1],target:'_blank',rel:'noopener'},' Source ↗'));
        detail.appendChild(cite);
      });
      qs('dd',cell).appendChild(detail);
    });
    var start=qs(':scope > .dd-kstrip,:scope > .dd-kgrid',renal);
    if(start && nav.childElementCount>1)renal.insertBefore(nav,start);
  }

  // Organize the existing sections without rewriting or fragmenting clinical text.
  function readingView(main,toc) {
    var groups=[
      ['essentials','Prescribing essentials',['use','component-info','drug-class','contraindications','dosing-adult','kidney-dosing','kidney-injury','pn-kidney-notes']],
      ['safety','Safety and monitoring',['warnings','interactions','monitoring','adverse-reactions','overdose']],
      ['practice','Administration and special populations',['formulations','administration','dosing-hepatic','dosing-pediatric','dosing-older','pregnancy','breastfeeding']],
      ['local','Philippine products',['dosage-forms','products','formulary']],
      ['science','Pharmacology and evidence',['mechanism','pharmacodynamics','pharmacokinetics','evidence']],
      ['sources','Sources and related resources',['related-guides','references']]
    ];
    var sections=qsa(':scope > section.dd-sec',main);
    var known=groups.flatMap(function(g){return g[2];});
    sections.forEach(function(s){if(!known.includes(s.id))groups.find(function(g){return g[0]==='practice';})[2].push(s.id);});
    var jump=el('nav',{'class':'dr-topics no-print','aria-label':'Clinical topics'});
    var tocList=qs('ol',toc);
    groups.forEach(function(g){
      var nodes=g[2].map($).filter(function(x){return x && sections.includes(x);});
      if(!nodes.length)return;
      var label=el('div',{'class':'dr-tier',role:'heading','aria-level':'2',id:'dr-'+g[0]},esc(g[1]));
      main.appendChild(label);
      jump.appendChild(el('a',{href:'#'+label.id},esc(g[1])));
      var head=el('li',{'class':'dr-toc-title'},esc(g[1]));
      if(tocList)tocList.appendChild(head);
      nodes.forEach(function(sec){
        main.appendChild(sec);
        qsa('a[href^="#"]',toc).forEach(function(a){
          var target=$(a.hash.slice(1));
          if(tocList && target && (target===sec || sec.contains(target)))tocList.appendChild(a.parentElement);
        });
      });
    });
    var box=$('clinical-overview');
    if(box && jump.childElementCount)box.appendChild(jump);
    var modes=el('div',{'class':'dr-mode no-print',role:'group','aria-label':'Reading mode'},
      '<button type="button" aria-pressed="true">Quick reference</button><button type="button" aria-pressed="false">Full monograph</button>');
    var keys=qsa('button',modes);
    var positions=[];
    // Only the supplementary source text is secondary. Leave boxed warnings,
    // scope notes, exceptions, and sections with no summary in the reading flow.
    sections.forEach(function(sec){
      var labelNodes=qsa(':scope > .dd-labgroup, :scope > details.dd-acc:not(.dd-formulation):not(.dd-kfull):not(.dd-kchildren)',sec);
      var reviewed=qs(':scope > .dd-uselist,:scope > .dd-twocol,:scope > .dd-kidney-sum,:scope > .table-wrap > .dd-ix,:scope > .table-wrap > .dd-pk',sec);
      if(!reviewed || !labelNodes.length || ['warnings','contraindications','adverse-reactions'].includes(sec.id))return;
      var extra=el('button',{type:'button','class':'dr-original no-print','aria-expanded':'false'},'Read full source text');
      labelNodes[0].insertAdjacentElement('beforebegin',extra);
      function reveal(on){
        labelNodes.forEach(function(n){n.hidden=!on;});
        extra.textContent=on?'Return to summary':'Read full source text';
        extra.setAttribute('aria-expanded',String(on));
      }
      extra.onclick=function(){reveal(extra.getAttribute('aria-expanded')!=='true');};
      positions.push({nodes:labelNodes,extra:extra,reveal:reveal});
    });
    // Preserve original fragment targets and turn the many formulation cards
    // into one explicit selection. No default route or product is inferred.
    var forms=qsa('#formulations details.dd-formulation'), select;
    if(forms.length>1){
      select=el('select',{'class':'dc-picker dr-form no-print','aria-label':'Route, strength and product'});
      select.add(new Option('Choose a formulation ('+forms.length+')',''));
      forms.forEach(function(d){select.add(new Option(qs('summary',d).textContent.trim(),d.id));});
      forms[0].insertAdjacentElement('beforebegin',select);
      select.onchange=function(){forms.forEach(function(d){d.hidden=d.id!==select.value;});};
    }
    var all=qsa('details.dd-acc',main);
    all.forEach(function(d){
      d.open=true;
      var summary=qs(':scope > summary',d);
      if(!summary)return;
      var heading=el('div',{'class':'dr-caption'});
      heading.textContent=summary.textContent.trim().replace(/^Show full dosing details$/,'Dosing details');
      summary.insertAdjacentElement('afterend',heading);
      summary.hidden=true;
    });
    function setMode(full){
      keys.forEach(function(b,i){b.setAttribute('aria-pressed',String(i===Number(full)));});
      positions.forEach(function(p){p.reveal(full);p.extra.hidden=full;});
      if(select){
        select.hidden=full;
        forms.forEach(function(d){d.hidden=!full && d.id!==select.value;});
      }
    }
    function follow(hash){
      var dest=hash && $(hash.slice(1));if(!dest)return;
      positions.forEach(function(p){if(p.nodes.some(function(n){return n.contains(dest);}))p.reveal(true);});
      var form=dest.closest('.dd-formulation');
      if(select && !select.hidden && form){select.value=form.id;select.onchange();}
    }
    keys.forEach(function(b,i){b.onclick=function(){setMode(i===1);};});
    var short=qs('.dosis-links');
    if(short)short.insertAdjacentElement('beforebegin',modes);
    else main.prepend(modes);
    setMode(false);
    main.addEventListener('click',function(e){
      var a=e.target.closest('a[href^="#"]');if(a)follow(a.hash);
    },true);
    window.addEventListener('hashchange',function(){follow(location.hash);});
    follow(location.hash);
  }

  function initMono() {
    var toc = qs('.dd-toc');
    /* recently viewed (same device-only list the checker uses) */
    var can = qs('link[rel=canonical]'), m = can && can.href.match(/\/drugs\/([a-z0-9-]+)$/);
    if (m && !qs('.dd-alias-banner')) {
      var r = rd('wgmr-drug-recent', []); if (!Array.isArray(r)) r = [];
      wr('wgmr-drug-recent', [m[1]].concat(r.filter(function (x) { return x !== m[1]; })).slice(0, 12));
    }
    var main=qs('main[data-clinical]');
    if(main){
      try { clinicalView(main); }
      catch(error){ console.error('Dosis clinical navigation',error); }
    }
    if (!toc) return;
    var quick = el('nav', {'class':'dosis-links no-print', 'aria-label':'Quick reference'});
    ['dosing-adult','kidney-dosing','interactions','products','formulary'].forEach(function(id){
      var a = qs('a[href="#'+id+'"]',toc);
      if (a) quick.appendChild(a.cloneNode(true));
      else if (id==='products' && $(id)) quick.appendChild(el('a',{href:'#products'},'PH products'));
    });
    if ($('clinical-overview')) quick.prepend(el('a',{href:'#clinical-overview'},'At a glance'));
    // Classification sources and dispensing metadata remain available without repeating the breadcrumb and Rx chip.
    var classification=qs('.hero .dd-classline'), metadata=qs('.hero .hero-meta');
    if(classification && metadata && qs('.hero .dd-crumb a:nth-of-type(2)')){
      var time=qs('time',metadata);
      var record=el('details',{'class':'dc-record'},'<summary>Classification and record details'+
        (time?' · Updated '+esc(time.textContent):'')+'</summary>');
      metadata.insertAdjacentElement('beforebegin',record);
      record.appendChild(classification);
      record.appendChild(metadata);
    }
    var title = qs('.hero h1');
    if (title && quick.childElementCount) {
      title.insertAdjacentElement('afterend',quick);
    }
    var firstItem=qs('ol',toc);
    if(firstItem){
      if ($('products') && !qs('a[href="#products"]',toc)){
        var productLink=el('li',{},'<a href="#products">PH products</a>');
        var forms=qs('a[href="#dosage-forms"]',toc);
        if(forms) forms.parentElement.insertAdjacentElement('afterend',productLink);
        else firstItem.appendChild(productLink);
      }
      [['clinical-overview','At a glance'],['boxed-warning','Boxed warning']].forEach(function(pair){
        if($(pair[0])) firstItem.prepend(el('li',{},'<a href="#'+pair[0]+'">'+pair[1]+'</a>'));
      });
    }
    if(main){
      // Only add tab stops when a region actually scrolls, including after a
      // formulation opens or the viewport changes.
      var scrollRegions=qsa('table,.dd-boxed-body,.dd-kidney-label,.dd-table-wrap,.dd-tables',main);
      function updateScrollStop(node) {
        var style=getComputedStyle(node);
        var scrollable=(/auto|scroll/.test(style.overflowX)&&node.scrollWidth>node.clientWidth)||
          (/auto|scroll/.test(style.overflowY)&&node.scrollHeight>node.clientHeight);
        if(scrollable) node.tabIndex=0;
        else node.removeAttribute('tabindex');
      }
      if(window.ResizeObserver){
        var observer=new ResizeObserver(function(entries){
          entries.forEach(function(entry){updateScrollStop(entry.target);});
        });
        scrollRegions.forEach(function(node){observer.observe(node);});
      } else scrollRegions.forEach(updateScrollStop);
      try { readingView(main,toc); }
      catch(error){ console.error('Dosis reading view',error); }
    }
    var links = qsa('a', toc);
    if (!links.length) return;
    var btn = el('button', { type: 'button', 'class': 'dv-secbtn no-print', id: 'dv-secbtn', 'aria-controls': 'dv-secsheet', 'aria-expanded': 'false' },
      ICON.list + '<span>Sections</span><span class="dv-cur" id="dv-cur" aria-hidden="true"></span>');
    var sheet = el('div', { 'class': 'dv-secsheet no-print', id: 'dv-secsheet', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Sections on this page' },
      '<div class="dv-sheet-h"><span>On this page</span><button type="button" class="dv-sheet-x" aria-label="Close">&times;</button></div>' +
      '<ol>' + links.map(function (a) { if (!validLink(a.getAttribute('href'))) return '<li>' + esc(a.textContent) + '</li>'; return '<li><a href="' + esc(a.getAttribute('href')) + '">' + esc(a.textContent) + '</a></li>'; }).join('') + '</ol>');
    var layout=qs('.dd-layout');
    if(layout) layout.insertAdjacentElement('beforebegin',btn);
    else document.body.appendChild(btn);
    document.body.appendChild(sheet);
    btn.addEventListener('click', function () { showSheet('dv-sec-open', sheet, btn, qs('a[aria-current]', sheet)); });
    qs('.dv-sheet-x', sheet).addEventListener('click', function () { closeSheet(); });
    sheet.addEventListener('click', function (e) { if (e.target.closest('a')) closeSheet(true); });
    /* mirror the page's own scroll-spy (aria-current on the table of contents) */
    var sl = qsa('a', sheet);
    function sync() {
      var cur = null;
      links.forEach(function (a, i) { var on = a.hasAttribute('aria-current'); if (on) { cur = a; sl[i].setAttribute('aria-current', 'true'); } else sl[i].removeAttribute('aria-current'); });
      $('dv-cur').textContent = cur ? '· ' + cur.textContent : '';
    }
    new MutationObserver(sync).observe(toc, { subtree: true, attributes: true, attributeFilter: ['aria-current'] });
    sync();
  }

  // Keep the actual controls and their state when the reading width changes.
  function arrangeReference() {
    var hero=qs('.hero-copy'),main=qs('main[data-clinical]'),layout=qs('.dd-layout');
    var overview=$('clinical-overview'), modes=qs('.dr-mode'), chips=qs('.hero .dd-chips');
    if(!hero||!layout||!overview||!main||!modes||!chips)return;
    H.classList.add('dr-reader');
    sectionRows(main,modes);
    // Reuse the existing modality links, including the record's NO DATA text.
    // Keep a single calculator so inputs persist when switching reading modes.
    var renal=$('kidney-dosing'), headingLink=qs('.dc-heading a[href="#kidney-dosing"]',overview);
    if(renal && headingLink){
      var shortcuts=el('nav',{'class':'dr-klinks no-print','aria-label':'Kidney shortcuts'});
      var row=headingLink.closest('.dc-line');
      row.lastElementChild.append(shortcuts);
      qsa('.dc-settings a',renal).forEach(function(link){
        var copy=link.cloneNode(true);
        if(/NO DATA/.test(copy.textContent))copy.classList.add('dr-gap');
        shortcuts.append(copy);
      });
      function attachCheck(){
        var check=qs('.dc-clearance',renal);
        if(!check)return false;
        if(!check.id)check.id='kidney-check';
        check.tabIndex=-1;
        var link=el('a',{href:'#'+check.id},'Open kidney check');
        shortcuts.prepend(link);
        if(location.hash===link.hash)link.click();
        return true;
      }
      if(!attachCheck()){
        var observer=new MutationObserver(function(){if(attachCheck())observer.disconnect();});
        observer.observe(renal,{childList:true,subtree:true});
      }
    }
    var heading=qs('h1',hero), brands=qs('.dd-brands',hero),record=qs('.dc-record',hero);
    var list=qs('.ml-launch'),quick=qs('.dosis-links',hero);
    var info=el('aside',{'class':'dr-actions','aria-label':'Medicine actions'});
    var actions=el('div',{'class':'dr-controls no-print'});
    var facts=el('div',{'class':'dr-facts'});
    var toolsTitle=el('h2',{'class':'no-print'},'Medicine tools');
    var fav=qs('.dd-favbtn',chips),ix=qs('.dd-ixbtn',chips);
    var at=qs(':scope > .dd-attrib',main);
    if(at)overview.after(at);
    if(heading && brands)heading.after(brands);
    if(quick)hero.append(quick);
    if(heading) {
      var identity=el('div',{'class':'dr-identity'});
      heading.before(identity);identity.append(heading);
      if(fav)identity.append(fav);
    }
    if(ix)actions.append(ix);
    if(list)actions.prepend(list);
    facts.append(chips);
    if(record)facts.append(record);
    info.append(toolsTitle,actions,facts);
    var wide=matchMedia('(min-width:1260px)');
    function place(){
      if(wide.matches)layout.append(info);
      else hero.insertBefore(info,modes);
    }
    wide.addEventListener('change',place);place();
    var products=$('products') || $('dosage-forms');
    var keys=qsa('button',modes);
    keys[0].textContent='Overview';
    if(products){
      modes.appendChild(el('a',{'class':'dr-product-link',href:'#'+products.id},'Products'));
    }
    var warning=$('boxed-warning');
    if(warning && !qs('a[href="#clinical-overview"]',warning)){
      var jump=el('a',{href:'#clinical-overview','class':'dr-skip no-print'},'At a glance ↓');
      warning.appendChild(jump);
    }
    // One route to each task. Keep warnings and formulation limits above the overview.
    var source=qs('.dc-source',overview), safety=qs('.dc-safety',overview);
    if(safety)overview.append(safety);
    if(source)overview.append(source);
    var items=qs('.dr-topics',overview);
    if(items)items.remove();
    qsa('.dc-line',overview).forEach(function(row){
      var a=qs('.dc-heading a',row);
      if(a && a.hash==='#drug-class' && !$(a.hash.slice(1)))a.removeAttribute('href');
    });
    var group=qs('.dd-toc ol');
    if(group){
      var pinned=el('li',{'class':'dr-pin'},'<a href="#clinical-overview">At a glance</a>');
      var existing=qs('a[href="#clinical-overview"]',group);
      if(existing)group.prepend(existing.parentElement);else group.prepend(pinned);
    }
  }

  function referenceNavigation() {
    var search=$('dd-sq')||$('dn-q');
    if(!search||!qs('.ml-launch'))return;
    var sheet=el('dialog',{'class':'dr-menu no-print','aria-labelledby':'dr-menu-title'});
    var dock=el('nav',{'class':'dr-bottom no-print','aria-label':'Dosis'});
    var btn=function(key,icon,label){
      return '<button type="button" data-dr="'+key+'">'+icon+'<span>'+label+'</span></button>';
    };
    var dots='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h.1m6.9 0h.1m6.9 0h.1" stroke-width="4" stroke-linecap="round"/></svg>';
    dock.innerHTML='<a href="/drugs/"'+(page==='index'?' aria-current="page"':'')+'>'+ICON.home+'<span>Home</span></a>'+
      btn('search',ICON.search,'Search')+btn('tools',ICON.grid,'Tools')+btn('list',ICON.list,'My list')+btn('more',dots,'More');
    document.body.append(dock,sheet);
    function launch(type){
      if(type==='search'){search.focus({preventScroll:true});search.select();return;}
      if(type==='list'||type==='kidney'||type==='compare'){
        if(window.dosisWorkspace && window.dosisWorkspace.open)return window.dosisWorkspace.open(type);
        var opener=qs('.ml-launch [data-ml="open"]');
        if(opener)opener.click();
        if(type!=='list'){
          var option=qs('.ml-dialog nav [data-ml="'+type+'"]');
          if(option)option.click();
        }
        return;
      }
      var tool=type==='tools';
      sheet.innerHTML='<div class="dr-menu-title"><h2 id="dr-menu-title">'+(tool?'Clinical tools':'More from Dosis')+'</h2><button type="button" data-dr="close" aria-label="Close">×</button></div>'+
        (tool?'<a href="/drugs/interactions">'+ICON.pill+'Interaction checker</a>'+
        btn('kidney',ICON.list,'Kidney review')+btn('compare',ICON.side,'Compare medicines')+
        '<a href="/drugs/med-scheduler">'+ICON.clock+'Medication scheduler</a>'+
        '<a href="/drugs/rx-check">'+ICON.book+'Renal Rx Check</a>'+
        '<a href="/guides/calculators">'+ICON.grid+'Clinical calculators</a>'+
        '<a href="/drugs/scpwd-calculator">'+ICON.tag+'Senior and PWD discounts</a>':
        '<a href="/drugs/supplements/">'+ICON.leaf+'Food supplements</a>'+
        '<a href="/drugs/offline">'+ICON.phone+'Offline library</a>'+
        btn('print',ICON.print,'Print this page')+btn('top',ICON.up,'Back to top')+
        (qs('.rcm-tb')?btn('site',ICON.home,'Show site toolbar'):''));
      var ix=qs('.dd-ixbtn[href]');
      if(tool&&ix)qs('a',sheet).href=ix.href;
      sheet.showModal();
    }
    function action(e){
      var b=e.target.closest('[data-dr]');if(!b)return;
      var id=b.dataset.dr;
      if(sheet.open)sheet.close();
      if(id==='close')return;
      if(id==='site'){H.classList.add('dr-site-tools');return;}
      if(id==='print'){window.print();return;}
      if(id==='top'){window.scrollTo(0,0);return;}
      launch(id);
    }
    dock.addEventListener('click',action);sheet.addEventListener('click',action);
    sheet.addEventListener('click',function(e){if(e.target===sheet)sheet.close();});
    var restore=el('button',{type:'button','class':'dr-restore no-print'},'Dosis toolbar');
    restore.onclick=function(){H.classList.remove('dr-site-tools');};
    document.body.append(restore);
    var inline=el('button',{type:'button','class':'dr-tools-btn no-print'},ICON.grid+'Tools');
    inline.onclick=function(){launch('tools');};
    var host=qs('.dr-controls')||qs('.dv-chips');
    if(host)host.append(inline);
    H.classList.add('dr-app');
  }

  function sectionRows(main,modes) {
    var labels={
      use:'Indications', 'dosing-adult':'Adult dosing','dosing-pediatric':'Pediatric dosing',
      'kidney-dosing':'Kidney dosing and dialysis','dosage-forms':'Dosage forms and Philippine products',
      'dosing-hepatic':'Hepatic impairment','dosing-older':'Older adults',formulations:'Formulations and prescribing information',
      warnings:'Warnings and precautions',formulary:'Formulary and prices'
    };
    function count(n,unit){return n+' '+unit+(n===1?'':'s');}
    // Keep complete entries. Avoid clipping a condition or exception to fit a row.
    function compact(values,limit){
      var unique=Array.from(new Set(values.filter(Boolean)));
      var out=[];
      for(var value of unique){
        if(out.concat(value).join(' · ').length>limit)break;
        out.push(value);
      }
      if(!out.length)return '';
      if(out.length<unique.length)out.push((unique.length-out.length)+' more');
      return out.join(' · ');
    }
    function text(node){return node?node.textContent.replace(/\s+/g,' ').trim():'';}
    function preview(s){
      var id=s.id;
      var list=qs(':scope > .dd-uselist',s);
      var items=list?qsa(':scope > li',list):[];
      if(id==='dosing-adult' && items.length){
        var total=qsa('#clinical-overview .dc-choices a').length;
        return total?count(total,'regimen')+' · Full dosing instructions and notes':'';
      }
      if(id==='kidney-dosing'){
        return text(qs('.dd-kidney-pending',s))||text(qs('.dd-kbasis',s))||text(qs('.dd-kidney-sum',s));
      }
      if(id==='formulations'){
        var groups=qsa('.dd-formulation',s);
        if(groups.length)return count(groups.length,'formulation group')+' · Route, strength and label coverage';
      }
      if(id==='dosage-forms'){
        var products=qsa('#dd-products tbody tr',s).length;
        var forms=compact(items.map(function(x){return text(qs('strong',x)).replace(/:$/,'');}),100);
        return [products?count(products,'registration'):'',forms].filter(Boolean).join(' · ');
      }
      if(id==='formulary'){
        var prices=qsa('.dd-retail tbody tr',s).length;
        return prices?count(prices,'retail range'):'';
      }
      if(id==='references'){
        var refs=qsa('.dd-refs > li',s).length;
        return refs?count(refs,'source record')+' · Review history':'';
      }
      if(id==='related-guides'){
        var guides=qsa('.dd-rg-t',s).map(text);
        return compact(guides,110)||(guides.length?count(guides.length,'related resource'):'');
      }
      if(id==='monitoring' && items.length){
        return count(items.length,'monitoring item');
      }
      if(items.length){
        var value=items.map(text).join(' · ');
        if(id==='contraindications'||(value.length<=210&&!/…|\.\.\./.test(value)))return value;
        if(id==='use')return items.length+(items.length===1?' indication entry':' indication entries');
        return items.length===1?'':items.length+' entries';
      }
      var rows=qsa('table.dd-ix tbody tr',s);
      if(rows.length){
        var drugs=compact(rows.map(function(row){return text(row.cells[0]);}),110);
        return rows.length+(rows.length===1?' interaction entry':' interaction entries')+(drugs?' · '+drugs:'');
      }
      var topics=qsa(':scope > .dd-labgroup > details > summary',s);
      if(topics.length)return count(topics.length,'label subsection');
      if(id==='adverse-reactions'){
        var cols=qsa(':scope > .dd-twocol > div',s);
        if(cols.length)return cols.map(function(col){
          return text(qs('h3',col))+' ('+qsa('li',col).length+')';
        }).join(' · ');
      }
      var parts=qsa(':scope > .dd-kgrid dt,:scope > .table-wrap tbody tr th:first-child',s).map(text);
      if(parts.length)return compact(parts,125);
      var para=text(qs(':scope > p:not(.dd-note)',s));
      if(para && para.length<=200 && !/\.\.\.|…/.test(para))return para;
      return '';
    }
    var all=qsa(':scope > section.dd-sec[id]',main),controls=new Map();
    function set(s,on){
      var b=controls.get(s);
      if(!b)return;
      b.setAttribute('aria-expanded',String(on));
      s.classList.toggle('dr-closed',!on);
    }
    all.forEach(function(s){
      var h=qs('h2',s);
      if(!h||s.id==='boxed-warning')return;
      var title=labels[s.id]||text(h);
      var desc=preview(s);
      var b=el('button',{type:'button','class':'dr-row no-print','aria-label':title},
        '<span><strong>'+esc(title)+'</strong><span class="dr-preview">'+esc(desc)+'</span></span>'+
        '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="m9 5 7 7-7 7"/></svg>');
      var summary=qs('.dr-preview',b);
      if(desc){
        summary.id='dr-preview-'+s.id;
        b.setAttribute('aria-describedby',summary.id);
      }else summary.remove();
      controls.set(s,b);
      s.prepend(b);s.classList.add('dr-section');
      b.onclick=function(){
        var open=s.classList.contains('dr-closed');
        set(s,open);
        if(b.getBoundingClientRect().top<158)s.scrollIntoView({block:'start'});
      };
      set(s,false);
    });
    function show(hash,scroll){
      var t=hash && $(hash.slice(1));if(!t)return;
      var s=t.closest('section.dd-sec');
      while(s&&!controls.has(s))s=s.parentElement.closest('section.dd-sec');
      if(!s)return;
      set(s,true);
      if(scroll)requestAnimationFrame(function(){t.scrollIntoView({block:'start'});});
    }
    document.addEventListener('click',function(e){
      var a=e.target.closest('a[href^="#"]');if(a&&!a.closest('.dc-choices'))show(a.hash,false);
    },true);
    window.addEventListener('hashchange',function(){show(location.hash,true);});
    modes.addEventListener('click',function(e){
      var b=e.target.closest('button');if(!b)return;
      var full=b===qs('button:nth-child(2)',modes);
      main.classList.toggle('dr-full',full);
      controls.forEach(function(_,s){set(s,full);});
      if(!full)show(location.hash,false);
    });
    show(location.hash,true);
  }

  function homeResources(library){
    const resources=el('div',{'class':'dr-resources no-print'});
    const guide='/guides/medication-operational-guide';
    const menu=el('dialog',{'class':'dr-picker','aria-labelledby':'dr-heading'});
    const heading=el('h2',{id:'dr-heading'});
    const close=el('button',{type:'button','aria-label':'Close'},'×');
    close.onclick=()=>menu.close();
    const top=el('div');top.append(heading,close);
    const body=el('section');
    menu.append(top,body);document.body.append(menu);
    let generation=0;
    function show(title){
      heading.textContent=title;
      body.replaceChildren();
      menu.showModal();
      return ++generation;
    }
    function choice(label,target){
      const link=typeof target==='string';
      const item=link?el('a',{href:target}):el('button',{type:'button'});
      item.textContent=label;
      if(!link)item.onclick=target;
      body.append(item);
    }
    function query(value){
      menu.close();
      const field=$('dd-sq');
      field.value=value;
      field.dispatchEvent(new Event('input',{bubbles:true}));
      field.focus();
      window.scrollTo(0,0);
    }
    const infections=['Urinary tract infection','Uncomplicated UTI','Complicated UTI','Cystitis','Pyelonephritis','Pneumonia'];
    const topics=[...infections,'Type 2 diabetes','Diabetic nephropathy','Hypertension','Heart failure','Nonvalvular atrial fibrillation','CKD','CKD anemia','Iron deficiency anemia in CKD','Secondary hyperparathyroidism','Hyperphosphatemia','Renal edema','Gout','Gout flares','GERD','Osteoporosis','Nephrotic syndrome','Venous thromboembolism','Dyslipidemia','Angina','Diabetic neuropathy'].sort();
    const sections={
      'Conditions':topics.map(t=>[t,()=>query(t)]),
      'Antimicrobials':[['Antibiotic stewardship',guide+'#mod-12'],['Renal antibiotic calculator','/guides/calc-renal-abx-dosing'],['Tuberculosis medicines',guide+'#mod-13'],['HIV antiretrovirals',guide+'#mod-14'],...infections.map(t=>[t,()=>query(t)])],
      'Special populations':[['Pregnancy and CKD','/guides/ckd-and-pregnancy'],['Pregnancy on dialysis','/guides/pregnancy-on-dialysis'],['Children and young adults','/guides/ckd-children-young-adults'],['Pediatric eGFR','/guides/calc-pediatric-egfr'],['Older adults on hemodialysis','/guides/hemodialysis-elderly']],
      'Reference tables':[['Phosphate binders',guide+'#mod-6'],['Anticoagulation in CKD',guide+'#mod-9'],['Diabetes medicines and dialysis',guide+'#mod-10'],['Antibiotics',guide+'#mod-12'],['Tuberculosis medicines',guide+'#mod-13'],['Antiretrovirals',guide+'#mod-14']],
      'Prescribing guides':[['CKD prescribing',guide],['NSAIDs and kidneys','/guides/nsaid-kidney-injury'],['Ten myths about eGFR','/journal-club/ten-myths-egfr']],
      'Dialysis':[['Hemodialysis','hd'],['Peritoneal dialysis','pd'],['Continuous renal replacement therapy','crrt']].map(([title,key])=>[title,()=>directory(title,key)])
    };
    // Load catalogue data only when a directory is requested. Never infer a
    // dialysis recommendation from the presence of a monograph section.
    async function directory(title,key){
      const token=show(title);
      const status=el('p',{role:'status'},'Loading medicines…');
      body.append(status);
      try{
        const read=async url=>{const r=await fetch(url);if(!r.ok)throw Error();return r.json();};
        const [index,review]=await Promise.all([read($('dd-index').dataset.src),read('/drugs/medication-review.json')]);
        if(token!==generation)return;
        const modality=['hd','pd','crrt'].includes(key);
        const anchor=modality?'kd-'+key:({kidney:'kidney-dosing',products:'products',prices:'formulary'})[key];
        const statusLabels={none:'No change',adjust:'Adjust / caution',avoid:'Avoid',nodata:'NO DATA'};
        const rows=[];
        for(const d of index){
          const r=review.records[d.s];
          if(!r||!r.sections.includes(anchor))continue;
          if(key==='prices'&&!r.prices?.length)continue;
          if(key==='products'&&!r.products)continue;
          if(modality&&(!r.kidney||r.pendingReview))continue;
          const level=modality?r.kidney.levels?.[key]:null;
          const flag=modality?' · '+(r.kidney.noData?.includes(key)?'NO DATA':statusLabels[level]||'Status unverified'):'';
          rows.push({label:d.n+flag,href:'/drugs/'+d.s+'#'+anchor,terms:[d.n,...(d.b||[])].join(' ').toLowerCase()});
        }
        const input=el('input',{type:'search',placeholder:'Generic or brand name','aria-label':'Filter medicines'});
        const list=el('div');
        const more=el('button',{type:'button'},'Show more');
        body.prepend(input);body.append(list,more);
        if(modality)body.prepend(el('p',{},'Entries indicate section coverage. Check the full guidance for each medicine.'));
        let matches,offset;
        function append(){
          for(const row of matches.slice(offset,offset+50)){
            const link=el('a',{href:row.href});link.textContent=row.label;list.append(link);
          }
          offset+=50;more.hidden=offset>=matches.length;
        }
        function filter(){
          list.replaceChildren();offset=0;
          const term=input.value.trim().toLowerCase();
          matches=rows.filter(row=>row.terms.includes(term));
          status.textContent=matches.length===1?'1 medicine':matches.length+' medicines';
          append();
        }
        input.oninput=filter;more.onclick=append;filter();
      }catch(e){
        if(token===generation)status.textContent='Medicine data unavailable. Reconnect and try again.';
      }
    }
    function group(title,items){
      const section=el('section',{'class':'dr-resource-group'});
      const grid=el('div',{'class':'dr-resource-grid'});
      section.append(el('h2',{},title),grid);
      for(const [name,target,description,path] of items){
        const item=typeof target==='string'?el('a',{href:target}):el('button',{type:'button'});
        if(path)item.append(el('span',{'class':'dr-symbols'},'<svg aria-hidden="true" viewBox="0 0 24 24"><path d="'+path+'"/></svg>'));
        const label=el('span');
        label.append(el('strong',{},name));
        if(description)label.append(el('span',{'class':'dr-description'},description));
        item.append(label);
        if(typeof target==='function')item.onclick=target;
        if(!target)item.onclick=()=>{show(name);sections[name].forEach(row=>choice(...row));};
        grid.append(item);
      }
      resources.append(section);
    }
    group('Explore',[
      ['Medicines','/drugs/directory','Generic and brand','M4 20a5.7 5.7 0 0 1 0-8l8-8a5.7 5.7 0 0 1 8 8l-8 8a5.7 5.7 0 0 1-8 0M8 8l8 8'],
      ['Conditions',null,'By indication','M3 3v6a5 5 0 0 0 10 0V3M3 3h2m6 0h2M8 14v2a5 5 0 0 0 10 0v-4M18 6a3 3 0 1 0 .01 0'],
      ['Drug classes','/drugs/category/','By pharmacology','M9 3h6v5H9zM12 8v4M5 16v-4h14v4M2 16h6v5H2zM16 16h6v5h-6z'],
      ['Kidney dosing',()=>directory('Kidney dosing','kidney'),'By medicine','M9 4C3 1 0 13 4 17c3 3 7 0 5-4S13 6 9 4M15 4c6-3 9 9 5 13-3 3-7 0-5-4s-4-7 0-9M9 12q2 0 2 9m4-9q-2 0-2 9'],
      ['Dialysis',null,'HD, PD and CRRT','M12 2Q4 12 4 14a8 8 0 0 0 16 0Q20 12 12 2M8 14q0 4 4 4'],
      ['Drug safety','/guides/calc-renal-med-safety','Kidney risk review','M12 2l8 3v6c0 5-4 9-8 11-4-2-8-6-8-11V5zM12 7v6m0 3v.2'],
      ['Antimicrobials',null,'Infections and tools','M12 5a7 7 0 1 0 .1 0M12 2v3m0 14v3M2 12h3m14 0h3M5 5l2 2m10 10 2 2M5 19l2-2M17 7l2-2M10 10h.1m4 4h.1'],
      ['Special populations',null,'Age and pregnancy','M9 4a4 4 0 1 0 .1 0M2 20a7 6 0 0 1 14 0M16 5a4 4 0 0 1 0 7m1 3q5 1 5 5'],
      ['Reference tables',null,'Prescribing by class','M3 4h18v16H3zM3 9h18M3 14h18M10 9v11'],
      ['Calculators','/guides/calculators','Clinical equations','M5 2h14v20H5zM8 6h8v3H8zM8 13h1m3 0h1m3 0h.1M8 17h1m3 0h1m3 0h.1'],
      ['Philippine products',()=>directory('Philippine products','products'),'Brands and forms','M3 7l9-5 9 5v10l-9 5-9-5zM3 7l9 5 9-5M12 12v10M8 5l9 5'],
      ['Drug prices',()=>directory('Drug prices','prices'),'Retail listings','M3 3h10l9 9-10 10-9-9zM8 6a2 2 0 1 0 .1 0']
    ]);
    group('Quick access',[
      ['Renal Rx Check','/drugs/rx-check'],['Interactions','/drugs/interactions'],['Compare medicines',()=>window.dosisWorkspace.open('compare')],
      ['Medication scheduler','/drugs/med-scheduler'],['SC/PWD discount','/drugs/scpwd-calculator'],['CrCl calculator','/guides/calc-cockcroft-gault']
    ]);
    group('Your library',[['Recently viewed',()=>library('rec')],['Favorites',()=>library('fav')],['My medication list',()=>window.dosisWorkspace.open()]]);
    group('Clinical resources',[['Prescribing guides',null],['Journal Club','/journal-club/'],['KDIGO guidelines ↗','https://kdigo.org/guidelines/']]);
    return resources;
  }

  function searchHome(){
    var dock=qs('.dv-search-dock'),index=$('dd-index'),hero=qs('section.hero'),q=$('dd-sq');
    var title=qs('h1',hero),chips=qs('.dv-chips'),shelf=qs('.dv-quick');
    if(!dock||!index||!title||!chips||!shelf)return;
    var intro=el('div',{'class':'dr-intro'},'<div class="dr-brand"><img src="/brand/care-loop-v2/apps/dosis-64.png" alt="" width="42" height="42">Dosis</div>');
    title.textContent='Drug reference';
    intro.append(title);
    dock.before(intro);
    var links=el('div',{'class':'dr-home-links no-print'});
    var browse=el('button',{type:'button','class':'dr-browse','aria-controls':'dd-index','aria-expanded':'false'},ICON.book+'Browse');
    var list=qs('.ml-launch',chips),tools=qs('.dr-tools-btn',chips);
    links.append(browse);
    if(list)links.append(list);
    if(tools)links.append(tools);
    dock.after(links,homeResources(function(key){
      explicit=true;
      update();
      const tab=qs('[data-q="'+key+'"]',shelf);
      tab.click();
      tab.focus();
      tab.scrollIntoView({block:'center'});
    }));
    // Keep installation and supplementary resources available below the index.
    index.append(chips);
    hero.hidden=true;
    H.classList.add('dr-home');
    var explicit=false;
    function update(){
      var entered=!!q.value.trim();
      var open=explicit||entered||!!(location.hash&&location.hash!=='#search');
      H.classList.toggle('dr-idle',!open);
      browse.setAttribute('aria-expanded',String(open));
      browse.lastChild.textContent=open?'Search home':'Browse';
      q.placeholder=window.innerWidth<520?'Drug, brand or indication':'Search by drug, brand, class, indication or registration number';
    }
    browse.onclick=function(){
      var closing=!H.classList.contains('dr-idle');
      if(!closing){
        location.assign('/drugs/directory.html');
        return;
      }
      if(closing){
        if(location.hash)history.replaceState(null,'',location.pathname+location.search);
        if(q.value){q.value='';q.dispatchEvent(new Event('input',{bubbles:true}));}
        qs('[data-q="all"]',shelf).click();
      }
      explicit=!closing;update();window.scrollTo(0,0);
      if(closing)q.focus({preventScroll:true});
    };
    q.addEventListener('input',function(){explicit=false;update();});
    window.addEventListener('hashchange',update);
    window.addEventListener('pageshow',update);
    update();
  }

})();
