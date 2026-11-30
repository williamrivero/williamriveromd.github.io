/* Journal Club search (Nov 30 2026, Dr. Rivero). Modeled on the Academy search (assets/academy-search.js).
   The index (journal-club/pagefind/) is built by Pagefind from the appraisals and the landing page; it is plain
   static files fetched on demand. Nothing typed here is sent anywhere.
   Entry points are written into the HTML (no layout shift): the search field in the landing hero and the "Search"
   pill in each appraisal's "On this page" row (both carry data-jc-search). Also "/" or Ctrl/Cmd+K, and
   /journal-club/?search=<words> opens the dialog with those words.

   Source file: edit assets/journal-club-search.js, then run python3 tools/journal_club/apply_study_tools.py
   (fingerprints it, tags the pages and rebuilds the index). Never link the unhashed file. */
(function () {
  "use strict";
  if (window.__jcSearch) return;
  window.__jcSearch = true;

  var BASE = "/journal-club/pagefind/";
  var PAGE = 10;
  var pf = null, loading = null, dlg = null, input, list, status, chipBar, moreBtn;
  var lastFocus = null, verdict = "", results = [], shown = 0, seq = 0;

  function ss(k, v) { try { if (v === undefined) return sessionStorage.getItem(k); sessionStorage.setItem(k, v); } catch (e) { return null; } }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  var ICON = '<svg viewBox="0 0 24 24" aria-hidden="true" width="16" height="16"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M20 20l-4.2-4.2" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>';

  var CSS = '' +
    '.jcs{position:fixed;inset:0;z-index:2147483000;display:none;background:rgba(10,18,30,.55);}' +
    '.jcs.open{display:block;}' +
    '.jcs-box{position:absolute;left:50%;top:6vh;transform:translateX(-50%);width:min(720px,94vw);max-height:86vh;display:flex;flex-direction:column;' +
    'background:var(--card,#fff);color:var(--text,#1e2a38);border-radius:16px;box-shadow:0 24px 60px rgba(0,0,0,.35);overflow:hidden;font-family:Manrope,Inter,system-ui,sans-serif;}' +
    '.jcs-top{display:flex;align-items:center;gap:10px;padding:14px 16px;border-bottom:1px solid var(--border,#dde3ec);}' +
    '.jcs-top svg{width:20px;height:20px;color:var(--purple,#4B3280);flex:none;}' +
    '.jcs-top input{flex:1;min-width:0;border:0;outline:0;background:transparent;color:inherit;font:500 17px/1.3 Manrope,Inter,system-ui,sans-serif;}' +
    '.jcs-x{border:0;background:var(--soft,#eef2f7);color:var(--muted,#5b6678);border-radius:8px;padding:6px 10px;font:600 13px Inter,system-ui,sans-serif;cursor:pointer;}' +
    '.jcs-f{display:flex;flex-wrap:wrap;align-items:center;gap:6px;padding:10px 16px;border-bottom:1px solid var(--border,#dde3ec);}' +
    '.jcs-f button{border:1px solid var(--border,#dde3ec);background:transparent;color:var(--muted,#5b6678);border-radius:999px;padding:5px 11px;font:600 12.5px Inter,system-ui,sans-serif;cursor:pointer;}' +
    '.jcs-f button[aria-pressed="true"]{background:#4B3280;border-color:#4B3280;color:#fff;}' +
    'html[data-theme~="dark"] .jcs-f button[aria-pressed="true"]{background:#3b2a66;border-color:#b9a3e3;color:#fff;}' +
    '.jcs-st{padding:8px 16px;font-size:13px;color:var(--muted,#5b6678);}' +
    '.jcs-list{list-style:none;margin:0;padding:0 8px 8px;overflow-y:auto;}' +
    '.jcs-r{border-radius:12px;padding:10px;margin:2px 0;}' +
    '.jcs-r:hover,.jcs-r:focus-within{background:var(--soft,#eef2f7);}' +
    '.jcs-k{font:700 11px/1.3 Inter,system-ui,sans-serif;letter-spacing:.05em;text-transform:uppercase;color:var(--purple,#4B3280);}' +
    '.jcs-t{display:block;margin:2px 0 3px;font:700 16px/1.3 Inter,system-ui,sans-serif;color:var(--navy,#1F3864);text-decoration:none;}' +
    'html[data-theme~="dark"] .jcs-t{color:var(--text,#e6ebf2);}' +
    '.jcs-t:hover{text-decoration:underline;}' +
    '.jcs-e{font-size:14px;line-height:1.5;color:var(--text-mid,#3d4a5c);margin:0;}' +
    '.jcs-e mark,.jcs-sub mark{background:#fde68a;color:#1e2a38;border-radius:3px;padding:0 1px;}' +
    '.jcs-subs{list-style:none;margin:6px 0 0;padding:0 0 0 12px;border-left:3px solid var(--border,#dde3ec);}' +
    '.jcs-sub{margin:4px 0;font-size:13.5px;line-height:1.45;}' +
    '.jcs-sub a{font-weight:700;color:var(--teal,#1A6B72);text-decoration:none;}' +
    '.jcs-sub a:hover{text-decoration:underline;}' +
    '.jcs-sub span{color:var(--text-mid,#3d4a5c);}' +
    '.jcs-more{margin:6px 8px 12px;padding:10px;border-radius:10px;border:1px solid var(--border,#dde3ec);background:transparent;color:var(--teal,#1A6B72);font:700 14px Inter,system-ui,sans-serif;cursor:pointer;}' +
    '.jcs-foot{padding:8px 16px;border-top:1px solid var(--border,#dde3ec);font-size:12px;color:var(--muted,#5b6678);}' +
    '.jcs-x:focus-visible,.jcs-f button:focus-visible,.jcs-more:focus-visible,.jcs-t:focus-visible,.jcs-sub a:focus-visible{outline:3px solid #c9a227;outline-offset:2px;}' +
    '@media (max-width:640px){.jcs-box{top:0;left:0;transform:none;width:100vw;height:100%;max-height:none;border-radius:0;}}' +
    '@media print{.jcs{display:none!important;}}';

  function addCss() { var st = document.createElement("style"); st.id = "jcs-css"; st.textContent = CSS; document.head.appendChild(st); }

  function load() {
    if (pf) return Promise.resolve(pf);
    if (!loading) {
      loading = import(BASE + "pagefind.js").then(function (m) {
        pf = m;
        return Promise.resolve(m.options ? m.options({ excerptLength: 26 }) : null).then(function () { if (m.init) m.init(); return m; });
      }).catch(function (e) { loading = null; throw e; });
    }
    return loading;
  }

  function build() {
    dlg = document.createElement("div");
    dlg.className = "jcs rcn-ui";
    dlg.setAttribute("role", "dialog");
    dlg.setAttribute("aria-modal", "true");
    dlg.setAttribute("aria-label", "Search the Journal Club");
    dlg.innerHTML = '<div class="jcs-box">' +
      '<div class="jcs-top">' + ICON + '<input type="search" placeholder="Search every appraisal" aria-label="Search the Journal Club" autocomplete="off" spellcheck="false" enterkeyhint="search">' +
      '<button type="button" class="jcs-x" aria-label="Close search">Esc</button></div>' +
      '<div class="jcs-f" role="group" aria-label="Filter by verdict"><button type="button" data-v="" aria-pressed="true">All</button></div>' +
      '<div class="jcs-st" aria-live="polite"></div>' +
      '<ol class="jcs-list"></ol>' +
      '<button type="button" class="jcs-more" hidden>Show more results</button>' +
      '<div class="jcs-foot">Searches the Journal Club only. Nothing you type is sent anywhere.</div>' +
      "</div>";
    document.body.appendChild(dlg);
    input = dlg.querySelector("input");
    list = dlg.querySelector(".jcs-list");
    status = dlg.querySelector(".jcs-st");
    chipBar = dlg.querySelector(".jcs-f");
    moreBtn = dlg.querySelector(".jcs-more");
    dlg.addEventListener("click", function (e) { if (e.target === dlg) close(); });
    dlg.querySelector(".jcs-x").addEventListener("click", close);
    input.addEventListener("input", function () { ss("jcs-q", input.value); run(); });
    input.addEventListener("keydown", function (e) {
      if (e.key === "Enter") { var a = list.querySelector("a"); if (a) { e.preventDefault(); a.click(); } }
      if (e.key === "ArrowDown") { var f = list.querySelector("a"); if (f) { e.preventDefault(); f.focus(); } }
    });
    chipBar.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-v]"); if (!b) return;
      verdict = b.getAttribute("data-v");
      chipBar.querySelectorAll("button[data-v]").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      run();
    });
    moreBtn.addEventListener("click", function () { render(shown + PAGE); });
    dlg.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { e.preventDefault(); close(); return; }
      if (e.key === "Tab") {
        var f = dlg.querySelectorAll("input,button:not([hidden]),a[href]");
        if (!f.length) return;
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    load().then(function (m) { return m.filters ? m.filters() : {}; }).then(function (f) {
      var v = (f && f.verdict) || {};
      Object.keys(v).sort().forEach(function (name) {
        var b = document.createElement("button");
        b.type = "button"; b.setAttribute("data-v", name); b.setAttribute("aria-pressed", "false"); b.textContent = name;
        chipBar.appendChild(b);
      });
    }).catch(function () {});
  }

  function open() {
    if (!dlg) build();
    lastFocus = document.activeElement;
    dlg.classList.add("open");
    document.documentElement.style.overflow = "hidden";
    var q = ss("jcs-q");
    if (q && !input.value) input.value = q;
    setTimeout(function () { input.focus(); input.select(); }, 30);
    status.textContent = "Loading the search index…";
    load().then(function () { status.textContent = input.value.trim() ? "" : "Type a word or phrase, for example: hyperkalemia, crossover, dipstick, retraction."; if (input.value.trim()) run(); })
      .catch(function () { status.textContent = navigator.onLine ? "Search could not load. Reload the page and try again." : "Search needs a connection the first time."; });
  }
  function close() {
    if (!dlg) return;
    dlg.classList.remove("open");
    document.documentElement.style.overflow = "";
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  function run() {
    var q = input.value.trim(), my = ++seq;
    if (!q) { list.innerHTML = ""; moreBtn.hidden = true; status.textContent = "Type a word or phrase to search."; return; }
    load().then(function (m) {
      var opts = { filters: verdict ? { verdict: verdict } : {} };
      return m.debouncedSearch ? m.debouncedSearch(q, opts, 180) : m.search(q, opts);
    }).then(function (res) {
      if (my !== seq || !res) return;
      results = res.results || [];
      list.innerHTML = "";
      shown = 0;
      status.textContent = results.length ? results.length + (results.length === 1 ? " page" : " pages") + " found" : "No matches. Try fewer words or another spelling.";
      render(PAGE);
    }).catch(function () {});
  }

  function render(upto) {
    var my = seq, slice = results.slice(shown, upto);
    shown = Math.min(upto, results.length);
    moreBtn.hidden = shown >= results.length;
    Promise.all(slice.map(function (r) { return r.data(); })).then(function (rows) {
      if (my !== seq) return;
      rows.forEach(function (d) {
        var meta = d.meta || {};
        var where = [meta.kind, meta.verdict].filter(Boolean).join(" · ");
        var subs = (d.sub_results || []).filter(function (s) { return s.url !== d.url && s.title && s.title !== meta.title; }).slice(0, 3);
        var li = document.createElement("li");
        li.className = "jcs-r";
        li.innerHTML = '<div class="jcs-k">' + esc(where) + "</div>" +
          '<a class="jcs-t" href="' + esc(d.url) + '">' + esc(meta.title || d.url) + "</a>" +
          (subs.length ? "" : '<p class="jcs-e">' + (d.excerpt || "") + "</p>") +
          (subs.length ? '<ul class="jcs-subs">' + subs.map(function (s) {
            return '<li class="jcs-sub"><a href="' + esc(s.url) + '">' + esc(s.title) + "</a> <span>" + (s.excerpt || "") + "</span></li>";
          }).join("") + "</ul>" : "");
        list.appendChild(li);
      });
    }).catch(function () {});
  }

  function sameDocJump(e) {                                  // a result on this page: close the dialog, then jump
    var a = e.target.closest("a[href]"); if (!a || !dlg.contains(a)) return;
    var u = new URL(a.href, location.href);
    if (u.pathname.replace(/\.html$/, "") === location.pathname.replace(/\.html$/, "") && u.hash) close();
  }

  function mount() {
    addCss();
    document.querySelectorAll("[data-jc-search]").forEach(function (h) {
      h.addEventListener("click", function (e) { e.preventDefault(); open(); });
    });
    document.addEventListener("keydown", function (e) {
      var t = e.target, typing = t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName));
      if ((e.key === "/" && !typing && !e.ctrlKey && !e.metaKey && !e.altKey) || ((e.ctrlKey || e.metaKey) && (e.key === "k" || e.key === "K"))) {
        if (dlg && dlg.classList.contains("open")) return;
        e.preventDefault();
        open();
      }
    });
    document.addEventListener("click", function (e) { if (dlg && dlg.classList.contains("open")) sameDocJump(e); }, true);
    if (/[?&]search=/.test(location.search)) {
      var q = new URLSearchParams(location.search).get("search");
      if (q) { ss("jcs-q", q); open(); }
    }
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount);
  else mount();
})();
