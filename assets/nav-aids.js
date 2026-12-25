/* Navigation aids (Dr. Rivero, Dec 8 2026: "Do this, some are there already, improve on them").
 * Loaded by assets/site-nav.js (deferred, fingerprinted by patch_site_nav.py) on every page with the shared header.
 *   1. Recently viewed + saved pages: localStorage only (rcm-recent, rcm-saved), no login, nothing sent anywhere.
 *      "Your pages" panel: bookmark button beside the search magnifier (wider screens) or "Saved" in the phone tab bar.
 *   2. Patient / clinician preference (rcm-audience): the guides library opens filtered for it.
 *   3. Reading-progress bar on long pages (3 px, top of the screen); back-to-top already exists (site-nav.js).
 *   4. Sections of a long page (the page's own section pills: .nav-strip / .algo-nav / .toc): the current section is
 *      highlighted while you scroll; desktop gets a sticky "On this page" list in the free right margin once the hero has
 *      scrolled away; phones get a "Jump to" button at the start of the pill bar that opens the full list.
 *   5. "Keep going" at the end of a guide: the matching handout, tool, calculator and video (data/nav-aids.json,
 *      built by tools/nav/build_nav_aids.py, which also writes the breadcrumbs into each guide).
 *   6. Phone tab bar (<= 640 px): Search, Tools, Handouts & Booklets (two-line label, Dec 10 2026), Saved, Menu. It slides away while you read (scrolling down)
 *      like the floating buttons and comes back when you scroll up; the floating-button dock sits above it.
 * Edit this file, then run patch_site_nav.py (it fingerprints this file and writes its name into site-nav.js). */
(function () {
  "use strict";
  if (window.__rcmNavAids) return;
  window.__rcmNavAids = 1;
  var D = document, H = D.documentElement, W = window;
  var header = D.querySelector(".site-header");
  if (!header) return;
  var F = "Inter,system-ui,-apple-system,'Segoe UI',sans-serif", M = "Manrope,system-ui,-apple-system,'Segoe UI',sans-serif";
  var PHONE = "(max-width: 640px)";
  var path = location.pathname.replace(/\.html$/, "").replace(/\/index$/, "/") || "/";
  var HOME = path === "/";
  var noindex = !!D.querySelector('meta[name="robots"][content*="noindex"]');
  var is404 = /^Page not found/.test(D.title || "") || !!D.getElementById("nf-css");
  function get(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } }
  function put(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function onReady(f) { if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", f); else f(); }
  var SV = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"';
  var I = {
    mark: '<svg ' + SV + '><path d="M6 3.5h12v17l-6-4.2-6 4.2z"/></svg>',
    markOn: '<svg viewBox="0 0 24 24" fill="currentColor" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M6 3.5h12v17l-6-4.2-6 4.2z"/></svg>',
    search: '<svg ' + SV + '><circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.4-4.4"/></svg>',
    tools: '<svg ' + SV + '><rect x="4" y="3" width="16" height="18" rx="2.5"/><path d="M8 7h8M8 11.5h2M12 11.5h0M16 11.5h0M8 15.5h2M12 15.5h0M16 15.5h0"/></svg>',
    doc: '<svg ' + SV + '><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>',
    menu: '<svg ' + SV + '><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    list: '<svg ' + SV + '><path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/></svg>',
    x: '<svg ' + SV + '><path d="M6 6l12 12M18 6 6 18"/></svg>',
    video: '<svg ' + SV + '><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m10 9 5 3-5 3z"/></svg>',
    calc: '<svg ' + SV + '><rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M8 7h8M8.5 12h.01M12 12h.01M15.5 12h.01M8.5 16h.01M12 16h.01M15.5 16h.01"/></svg>',
    tool: '<svg ' + SV + '><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L4 17l3 3 5.3-5.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/></svg>',
    back: '<svg ' + SV + '><path d="M19 12H5M11 5l-7 7 7 7"/></svg>',
    a2hs: '<svg ' + SV + '><rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8.5v7M8.5 12h7"/></svg>',
    fwd: '<svg ' + SV + '><path d="M5 12h14M13 5l7 7-7 7"/></svg>',
    home: '<svg ' + SV + '><path d="M3.5 11 12 4l8.5 7"/><path d="M6 9.5V20h4.5v-5.5h3V20H18V9.5"/></svg>'
  };

  /* ---------- page identity ---------- */
  function kindOf(p) {
    if (/^\/guides\/(calc-|mdcalc-|ckd-dri-calculator)/.test(p)) return "Calculator";
    if (/^\/guides\/calculators/.test(p)) return "Calculators";
    if (/^\/guides\/nephrology-atlas|^\/atlas\//.test(p)) return "Atlas";
    if (/^\/guides\/?$/.test(p)) return "Guides";
    if (/^\/guides\//.test(p)) return "Guide";
    if (/^\/drugs\//.test(p)) return "Drug Reference";
    if (/^\/academy\/|^\/paratus\//.test(p)) return "Academy";
    if (/^\/watch\//.test(p)) return "Video";
    if (/^\/downloads\//.test(p)) return "Handout";
    if (/^\/journal-club\//.test(p)) return "Journal Club";
    if (/^\/clinical-reasoning\//.test(p)) return "Renal Rounds";
    if (/^\/kidney-care\//.test(p)) return "Finder";
    return "Page";
  }
  function pageTitle() {
    var hs = D.querySelectorAll("main h1, h1"), t = "";
    for (var i = 0; i < hs.length; i++) if (hs[i].getClientRects().length) { t = hs[i].innerText || hs[i].textContent; break; }   // innerText skips the hidden language copies
    if (!t) t = (D.title || "").split(/\s+[·|]\s+/)[0];
    t = t.replace(/\s+/g, " ").trim();
    return t.length > 90 ? t.slice(0, 88).replace(/\s+\S*$/, "") + "…" : t;
  }
  var trackable = !HOME && !is404 && !noindex && !/^\/(review-admin|verify)/.test(path);
  function here() { return { u: path + location.search.replace(/[?&](cb|v|utm_[a-z]+)=[^&]*/g, "").replace(/^&/, "?"), t: pageTitle(), k: kindOf(path), at: Date.now() }; }

  /* ---------- 1. recently viewed + saved ---------- */
  function recent() { return get("rcm-recent", []).filter(function (x) { return x && x.u && x.t; }); }
  function saved() { return get("rcm-saved", []).filter(function (x) { return x && x.u && x.t; }); }
  function isSaved(u) { return saved().some(function (x) { return x.u === u; }); }
  function toggleSave() {
    var me = here(), s = saved(), on = s.some(function (x) { return x.u === me.u; });
    s = s.filter(function (x) { return x.u !== me.u; });
    if (!on) s.unshift(me);
    put("rcm-saved", s.slice(0, 60));
    syncSave();
    return !on;
  }
  if (trackable) {
    W.addEventListener("load", function () {
      setTimeout(function () {
        var me = here(); if (!me.t) return;
        put("rcm-recent", [me].concat(recent().filter(function (x) { return x.u !== me.u; })).slice(0, 24));
      }, 1200);
    });
  }

  /* ---------- styles ---------- */
  var css = [
    // Your pages panel + bookmark button
    ".rcm-ybtn{display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;margin:0;padding:0;border:0;border-radius:12px;background:transparent;",
    "color:rgba(255,255,255,.86);cursor:pointer;flex-shrink:0;-webkit-tap-highlight-color:transparent}.rcm-ybtn:hover{background:rgba(255,255,255,.1);color:#fff}",
    ".rcm-ybtn:focus-visible{outline:2px solid #e3c26a;outline-offset:1px}.rcm-ybtn svg{width:20px;height:20px;display:block}",
    "@media " + PHONE + "{.rcm-ybtn{display:none!important}}",
    "@media (min-width:641px) and (max-width:900px){.rcm-ybtn{width:34px}}",
    ".rcm-yp{position:fixed;z-index:100015;inset:0;display:none;font-family:" + M + "}.rcm-yp.on{display:block}",
    ".rcm-yp-scrim{position:absolute;inset:0;background:rgba(8,16,32,.35)}",
    ".rcm-yp-box{position:absolute;top:64px;right:max(16px,var(--rc-edge,16px));width:min(420px,calc(100vw - 32px));max-height:calc(100vh - 88px);overflow:auto;",
    "background:#fff;color:#1e2a38;border:1px solid #d8dee8;border-radius:16px;box-shadow:0 24px 60px rgba(3,10,25,.3);padding:16px 18px 18px;overscroll-behavior:contain}",
    "@media " + PHONE + "{.rcm-yp-box{top:auto;bottom:0;right:0;left:0;width:auto;max-height:82vh;border-radius:18px 18px 0 0;padding-bottom:calc(18px + env(safe-area-inset-bottom,0px))}}",
    ".rcm-yp h2{font:800 17px/1.2 " + F + ";margin:0;color:inherit;letter-spacing:-.01em}",
    ".rcm-yp h3{font:700 11.5px/1.2 " + F + ";letter-spacing:.12em;text-transform:uppercase;color:#5b6678;margin:18px 0 8px}",
    ".rcm-yp-top{display:flex;align-items:center;justify-content:space-between;gap:10px}",
    ".rcm-yp-x{width:40px;height:40px;border:0;border-radius:12px;background:transparent;color:inherit;cursor:pointer;display:inline-flex;align-items:center;justify-content:center}",
    ".rcm-yp-x:hover{background:#eef2f7}.rcm-yp-x svg{width:20px;height:20px}",
    ".rcm-yp-save{display:flex;align-items:center;gap:10px;width:100%;min-height:48px;margin:12px 0 0;padding:10px 14px;border:1px solid #c9d3e0;border-radius:12px;background:#f6f8fb;",
    "color:#1e2a38;font:700 14.5px/1.3 " + F + ";text-align:left;cursor:pointer}.rcm-yp-save svg{width:20px;height:20px;flex:0 0 20px;color:#1a6b72}",
    ".rcm-yp-save[aria-pressed=true]{background:#e6f3f2;border-color:#1a6b72}.rcm-yp-save small{display:block;font:500 12.5px/1.3 " + M + ";color:#5b6678}",
    ".rcm-yp-seg{display:flex;gap:6px;flex-wrap:wrap}.rcm-yp-seg button{min-height:40px;padding:0 14px;border:1px solid #c9d3e0;border-radius:999px;background:#fff;color:#1e2a38;",
    "font:600 13.5px/1 " + F + ";cursor:pointer}.rcm-yp-seg button[aria-pressed=true]{background:#1f3864;border-color:#1f3864;color:#fff}",
    ".rcm-yp-note{font:500 12.5px/1.45 " + M + ";color:#5b6678;margin:8px 0 0}",
    ".rcm-yp ul{list-style:none;margin:0;padding:0}.rcm-yp li{display:flex;align-items:center;gap:6px;border-top:1px solid #edf0f5}",
    ".rcm-yp li:first-child{border-top:0}.rcm-yp li a{flex:1;min-width:0;display:block;padding:9px 4px;color:#1e2a38;text-decoration:none;font:600 14.5px/1.35 " + M + "}",
    ".rcm-yp li a:hover .rcm-yp-t{text-decoration:underline}.rcm-yp li a span{display:block}.rcm-yp-k{font:700 11px/1.3 " + F + ";letter-spacing:.06em;text-transform:uppercase;color:#1a6b72;margin-bottom:2px}",
    ".rcm-yp li button{flex:0 0 36px;width:36px;height:36px;border:0;border-radius:10px;background:transparent;color:#5b6678;cursor:pointer;display:inline-flex;align-items:center;justify-content:center}",
    ".rcm-yp li button:hover{background:#eef2f7;color:#b91c1c}.rcm-yp li button svg{width:16px;height:16px}",
    ".rcm-yp-empty{font:500 14px/1.5 " + M + ";color:#5b6678;margin:0}",
    ".rcm-yp-clear{margin:8px 0 0;padding:6px 0;border:0;background:none;color:#1a6b72;font:700 13px/1 " + F + ";cursor:pointer;text-decoration:underline}",
    "html[data-theme~=dark] .rcm-yp-box{background:#172235;color:#e8eaf0;border-color:#2a3548}",
    "html[data-theme~=dark] .rcm-yp h3,html[data-theme~=dark] .rcm-yp-note,html[data-theme~=dark] .rcm-yp-empty,html[data-theme~=dark] .rcm-yp-save small,html[data-theme~=dark] .rcm-yp li button{color:#a9b4c4}",
    "html[data-theme~=dark] .rcm-yp li{border-color:#26324a}html[data-theme~=dark] .rcm-yp li a{color:#e8eaf0}html[data-theme~=dark] .rcm-yp-k{color:#8fd3d8}",
    "html[data-theme~=dark] .rcm-yp-save{background:#1d2a40;border-color:#34425c;color:#e8eaf0}html[data-theme~=dark] .rcm-yp-save[aria-pressed=true]{background:#123b3e;border-color:#8fd3d8}",
    "html[data-theme~=dark] .rcm-yp-save svg,html[data-theme~=dark] .rcm-yp-clear{color:#8fd3d8}",
    "html[data-theme~=dark] .rcm-yp-seg button{background:#1d2a40;border-color:#34425c;color:#e8eaf0}html[data-theme~=dark] .rcm-yp-seg button[aria-pressed=true]{background:#e3c26a;border-color:#e3c26a;color:#1f2a44}",
    "html[data-theme~=dark] .rcm-yp-x:hover,html[data-theme~=dark] .rcm-yp li button:hover{background:#26324a}",
    // reading progress
    ".rcm-rp{position:fixed;top:0;left:0;right:0;height:3px;z-index:100005;pointer-events:none;transform-origin:0 50%;transform:scaleX(0);background:#e3c26a}",
    "html[data-shade=epaper] .rcm-rp{background:#000}@media print{.rcm-rp,.rcm-yp,.rcm-toc,.rcm-tb,.rcm-jt,.rcm-jts{display:none!important}}",
    // section highlight in the page's own pill bar
    ".nav-strip .nav-pill.rcm-cur,nav:is(.algo-nav,.toc) a.rcm-cur{background:#1a6b72!important;border-color:#1a6b72!important;color:#fff!important}",
    "html[data-theme~=dark] .nav-strip .nav-pill.rcm-cur,html[data-theme~=dark] nav:is(.algo-nav,.toc) a.rcm-cur{background:#8fd3d8!important;border-color:#8fd3d8!important;color:#0b2427!important}",
    "html[data-shade=epaper] .nav-strip .nav-pill.rcm-cur{background:#000!important;color:#fff!important}",
    // desktop "On this page"
    ".rcm-toc{position:fixed;z-index:40;width:240px;max-height:calc(100vh - 160px);overflow:auto;padding:4px 0 8px;font-family:" + M + ";opacity:0;visibility:hidden;transition:opacity .2s,visibility .2s;scrollbar-width:thin}",
    ".rcm-toc.on{opacity:1;visibility:visible}",
    ".rcm-toc-h{font:700 11.5px/1.2 " + F + ";letter-spacing:.12em;text-transform:uppercase;color:#5b6678;margin:0 0 8px 12px}",
    ".rcm-toc a{display:block;padding:6px 10px 6px 12px;border-left:2px solid #dde3ec;color:#3d4a5c;text-decoration:none;font:500 13.5px/1.35 " + M + "}",
    ".rcm-toc a:hover{color:#1a6b72;border-left-color:#9fc9cc}.rcm-toc a.rcm-cur{color:#0e4a50;font-weight:700;border-left:3px solid #1a6b72;padding-left:11px;background:rgba(26,107,114,.06)}",
    ".rcm-toc a:focus-visible{outline:2px solid #1a6b72;outline-offset:1px}",
    ".rcm-toc-pct{margin:10px 0 0 12px;font:600 12px/1 " + F + ";color:#5b6678}",
    "html[data-theme~=dark] .rcm-toc-h,html[data-theme~=dark] .rcm-toc-pct{color:#a9b4c4}html[data-theme~=dark] .rcm-toc a{color:#c3cbd8;border-left-color:#2a3548}",
    "html[data-theme~=dark] .rcm-toc a:hover{color:#8fd3d8}html[data-theme~=dark] .rcm-toc a.rcm-cur{color:#8fd3d8;border-left-color:#8fd3d8;background:rgba(143,211,216,.07)}",
    "@media (prefers-reduced-motion:reduce){.rcm-toc{transition:none}}",
    // phone "Jump to" button inside the pill bar + its sheet
    ".rcm-jt{position:sticky;left:0;z-index:2;flex:0 0 auto;display:inline-flex;align-items:center;gap:6px;min-height:36px;padding:0 12px;margin-right:4px;border:1px solid #1f3864;border-radius:999px;",
    "background:#1f3864;color:#fff;font:700 13px/1 " + F + ";cursor:pointer;box-shadow:6px 0 8px -4px rgba(0,0,0,.18);white-space:nowrap}.rcm-jt svg{width:16px;height:16px}",
    "html[data-theme~=dark] .rcm-jt{background:#e3c26a;border-color:#e3c26a;color:#1f2a44}",
    "@media (min-width:1025px){.rcm-jt{display:none!important}}",
    ".rcm-jts{position:fixed;inset:0;z-index:100014;display:none}.rcm-jts.on{display:block}",
    ".rcm-jts .rcm-yp-box{padding-top:12px}.rcm-jts ol{list-style:none;margin:8px 0 0;padding:0;counter-reset:j}",
    ".rcm-jts li{border-top:1px solid #edf0f5}.rcm-jts li:first-child{border-top:0}",
    ".rcm-jts a{display:flex;gap:10px;align-items:baseline;padding:11px 4px;color:#1e2a38;text-decoration:none;font:600 15px/1.35 " + M + "}",
    ".rcm-jts a:before{counter-increment:j;content:counter(j);flex:0 0 22px;font:700 12px/1.6 " + F + ";color:#5b6678}",
    ".rcm-jts a.rcm-cur{color:#0e4a50}.rcm-jts a.rcm-cur:after{content:'You are here';margin-left:auto;padding:2px 8px;border-radius:999px;background:#e6f3f2;color:#0e4a50;font:700 11px/1.5 " + F + ";white-space:nowrap}",
    "html[data-theme~=dark] .rcm-jts li{border-color:#26324a}html[data-theme~=dark] .rcm-jts a{color:#e8eaf0}html[data-theme~=dark] .rcm-jts a.rcm-cur{color:#8fd3d8}",
    "html[data-theme~=dark] .rcm-jts a.rcm-cur:after{background:#123b3e;color:#8fd3d8}html[data-theme~=dark] .rcm-jts a:before{color:#a9b4c4}",
    // Keep going
    ".rcm-keep{margin:40px 0 8px;padding:22px 0 0;border-top:1px solid var(--border,#dde3ec)}",
    ".rcm-keep h2{font:800 22px/1.2 " + F + "!important;margin:0 0 4px!important;color:var(--navy,#1f3864)}",
    "html[data-theme~=dark] .rcm-keep h2{color:#e8eaf0}",
    ".rcm-keep>p{margin:0 0 14px!important;color:var(--text-mid,#3d4a5c);font:500 15px/1.5 " + M + "!important;text-align:left!important}",
    // auto-fit (Dec 13 2026, Dr. Rivero on iPad: one card sat small and pinned left): the cards share the row
    ".rcm-keep-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:12px}",
    ".rcm-keep a{display:flex;gap:12px;align-items:flex-start;padding:14px;border:1px solid var(--rc-card-bd,#d8dee8);border-radius:14px;background:var(--white,#fff);color:inherit;text-decoration:none;transition:transform .15s,box-shadow .15s}",
    ".rcm-keep a:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(15,30,60,.1)}",
    ".rcm-keep i{flex:0 0 36px;width:36px;height:36px;border-radius:10px;display:inline-flex;align-items:center;justify-content:center;color:#fff}",
    ".rcm-keep i svg{width:19px;height:19px}.rcm-keep b{display:block;font:700 11px/1.3 " + F + ";letter-spacing:.08em;text-transform:uppercase;margin-bottom:3px}",
    ".rcm-keep span{display:block;font:700 14.5px/1.35 " + M + ";color:var(--text,#1e2a38)}",
    ".rcm-keep .k-handout i{background:#92710a}.rcm-keep .k-handout b{color:#7a5d06}.rcm-keep .k-tool i{background:#1a6b72}.rcm-keep .k-tool b{color:#14595f}",
    ".rcm-keep .k-calculator i{background:#4f46e5}.rcm-keep .k-calculator b{color:#4338ca}.rcm-keep .k-video i{background:#b91c1c}.rcm-keep .k-video b{color:#a31818}",
    "html[data-theme~=dark] .rcm-keep a{background:#172235;border-color:#2a3548}html[data-theme~=dark] .rcm-keep span{color:#e8eaf0}",
    "html[data-theme~=dark] .rcm-keep .k-handout b{color:#ecd08a}html[data-theme~=dark] .rcm-keep .k-tool b{color:#8fd3d8}html[data-theme~=dark] .rcm-keep .k-calculator b{color:#a5b4fc}html[data-theme~=dark] .rcm-keep .k-video b{color:#f8a5a5}",
    "@media (prefers-reduced-motion:reduce){.rcm-keep a{transition:none}.rcm-keep a:hover{transform:none}}",
    // phone tab bar
    ".rcm-tb{display:none}",
    "@media " + PHONE + "{html.rcm-tb-on .rcm-tb{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:9992;height:calc(58px + env(safe-area-inset-bottom,0px));padding:0 4px env(safe-area-inset-bottom,0px);",
    "background:#1f3864;border-top:1px solid rgba(255,255,255,.12);box-shadow:0 -4px 16px rgba(0,0,0,.18);transition:transform .25s}",
    "html.rcm-tb-on body{padding-bottom:calc(70px + env(safe-area-inset-bottom,0px))}",
    "html.rcm-tb-on.rcm-fw-hide .rcm-tb{transform:translateY(110%)}",
    "html.rcm-tb-on body.rcm-tts-on .rcm-tb{display:none}}",
    ".rcm-tb button,.rcm-tb a{flex:1;min-width:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;border:0;background:none;color:rgba(255,255,255,.82);",
    "font:600 11px/1 " + F + ";text-decoration:none;cursor:pointer;-webkit-tap-highlight-color:transparent;padding:0}",
    ".rcm-a2-s{padding:12px 4px}.rcm-a2-s span{display:block}.rcm-a2-s .rcm-yp-t{font:500 15px/1.45 " + M + ";margin-top:3px}",
    ".rcm-a2-done{display:block;width:100%;min-height:48px;margin-top:14px;border:0;border-radius:12px;background:#1f3864;color:#fff;font:700 15px/1 " + F + ";cursor:pointer}",
    "html[data-theme~=dark] .rcm-a2-done{background:#e3c26a;color:#1f2a44}html[data-shade=epaper] .rcm-a2-done{background:#000;color:#fff}",
    ".rcm-tb span{white-space:nowrap}.rcm-tb .rcm-tb-nav{flex:1.4 1 0;min-width:0;display:flex}.rcm-tb .rcm-tb-nav>*{flex:1 1 0;min-width:44px}",
    ".rcm-tb .rcm-tb-nav>*+*{box-shadow:inset 1px 0 0 rgba(255,255,255,.14)}html[data-shade=epaper] .rcm-tb .rcm-tb-nav>*+*{box-shadow:inset 1px 0 0 #000}",
    "@media (max-width:359px){.rcm-tb .rcm-tb-nav span{font-size:10px}}.rcm-tb [aria-disabled=true]{opacity:.38;cursor:default}",
    ".rcm-tb .rcm-tb-2l{font-size:10px;line-height:1.1;text-align:center;white-space:normal;max-width:68px}.rcm-tb svg{width:22px;height:22px}.rcm-tb .on{color:#e3c26a}.rcm-tb :focus-visible{outline:2px solid #e3c26a;outline-offset:-4px;border-radius:10px}",
    "html[data-shade=epaper] .rcm-tb{background:#fff;border-top:1px solid #000}html[data-shade=epaper] .rcm-tb :is(a,button){color:#000}",
    "@media (prefers-reduced-motion:reduce){.rcm-tb{transition:none!important}}",
    // Help button
    ".rcm-help-fab{position:fixed;right:8px;bottom:24px;z-index:9990;width:44px;height:44px;padding:0;border:1px solid #1f3864;border-radius:12px;background:#1f3864;color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 4px 16px rgba(31,56,100,.22)}",
    ".rcm-help-fab svg{width:24px;height:24px}.rcm-help-fab:hover{background:#162848}.rcm-help-fab:focus-visible{outline:3px solid #e2c06a;outline-offset:2px}",
    "html[data-theme~=dark] .rcm-help-fab{background:#e3c26a;border-color:#e3c26a;color:#1f2a44}@media print{.rcm-help-fab{display:none!important}}"
  ].join("");
  var st = D.createElement("style"); st.id = "rcm-nav-aids-css"; st.textContent = css; D.head.appendChild(st);

  /* ---------- sheet helper (Your pages, Tools, Jump to) ---------- */
  var lastFocus = null;
  function sheet(cls, label) {
    var w = D.createElement("div");
    w.className = cls;
    w.setAttribute("role", "dialog"); w.setAttribute("aria-modal", "true"); w.setAttribute("aria-label", label);
    w.innerHTML = '<div class="rcm-yp-scrim"></div><div class="rcm-yp-box" tabindex="-1"></div>';
    w.firstChild.addEventListener("click", function () { closeSheet(w); });
    w.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { e.stopPropagation(); closeSheet(w); }
      if (e.key === "Tab") {   // keep focus inside
        var f = w.querySelectorAll("a[href],button"); if (!f.length) return;
        var a = f[0], z = f[f.length - 1];
        if (e.shiftKey && D.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && D.activeElement === z) { e.preventDefault(); a.focus(); }
      }
    });
    D.body.appendChild(w);
    return w;
  }
  function openSheet(w) {
    lastFocus = D.activeElement;
    w.classList.add("on");
    var f = w.querySelector(".rcm-yp-x") || w.querySelector(".rcm-yp-box");
    try { f.focus({ preventScroll: true }); } catch (e) {}
  }
  function closeSheet(w) {
    w.classList.remove("on");
    if (lastFocus && lastFocus.focus) try { lastFocus.focus({ preventScroll: true }); } catch (e) {}
  }
  function topRow(title) {
    return '<div class="rcm-yp-top"><h2>' + title + '</h2><button type="button" class="rcm-yp-x" aria-label="Close">' + I.x + "</button></div>";
  }
  function wireClose(w) { w.querySelector(".rcm-yp-x").addEventListener("click", function () { closeSheet(w); }); }

  /* ---------- Your pages ---------- */
  var yp = null, saveBtns = [];
  function rel(at) {
    var m = Math.round((Date.now() - at) / 6e4);
    if (m < 1) return "just now"; if (m < 60) return m + " min ago";
    var h = Math.round(m / 60); if (h < 24) return h + " h ago";
    var d = Math.round(h / 24); return d === 1 ? "yesterday" : d + " days ago";
  }
  function listHtml(list, which, withTime) {
    if (!list.length) return '<p class="rcm-yp-empty">' + (which === "saved"
      ? "Nothing saved yet. Tap “Save this page” on any guide, calculator or tool to keep it here."
      : "Pages you open on this device will appear here.") + "</p>";
    return "<ul>" + list.map(function (x, i) {
      return '<li><a href="' + esc(x.u) + '"><span class="rcm-yp-k">' + esc(x.k || "Page") + (withTime ? " · " + rel(x.at) : "") + '</span><span class="rcm-yp-t">' + esc(x.t) + "</span></a>" +
        '<button type="button" data-rm="' + which + '" data-i="' + i + '" aria-label="Remove ' + esc(x.t) + '">' + I.x + "</button></li>";
    }).join("") + "</ul>";
  }
  function audLabel(a) { return a === "patients" ? "Patients & families" : a === "clinicians" ? "Clinicians" : "Everyone"; }
  function renderYp() {
    var box = yp.querySelector(".rcm-yp-box"), aud = get("rcm-audience", "");
    var me = here(), on = isSaved(me.u);
    var rc = recent().filter(function (x) { return x.u !== me.u; }).slice(0, 8);
    box.innerHTML = topRow("Your pages") +
      (trackable ? '<button type="button" class="rcm-yp-save" aria-pressed="' + on + '">' + (on ? I.markOn : I.mark) +
        "<span>" + (on ? "Saved on this device" : "Save this page") + "<small>" + esc(me.t) + "</small></span></button>" : "") +
      "<h3>Saved</h3>" + listHtml(saved(), "saved", false) +
      "<h3>Recently viewed</h3>" + listHtml(rc, "recent", true) +
      (rc.length ? '<button type="button" class="rcm-yp-clear" data-clear="1">Clear history</button>' : "") +
      "<h3>I am reading as</h3>" +
      '<div class="rcm-yp-seg" role="group" aria-label="I am reading as">' + ["", "patients", "clinicians"].map(function (a) {
        return '<button type="button" data-aud="' + a + '" aria-pressed="' + (aud === a) + '">' + audLabel(a) + "</button>";
      }).join("") + "</div>" +
      '<p class="rcm-yp-note">The guides library opens filtered for your choice. Kept on this device only; there is no account and nothing is sent anywhere.</p>' +
      '<p class="rcm-yp-note"><a href="/help">Need help? How do I…?</a></p>';   // Help page link (Dec 11 2026)
    wireClose(yp);
    var sb = box.querySelector(".rcm-yp-save");
    if (sb) sb.addEventListener("click", function () { toggleSave(); renderYp(); var s2 = yp.querySelector(".rcm-yp-save"); if (s2) s2.focus(); });
    Array.prototype.forEach.call(box.querySelectorAll("[data-rm]"), function (b) {
      b.addEventListener("click", function () {
        var k = b.getAttribute("data-rm") === "saved" ? "rcm-saved" : "rcm-recent";
        var src = k === "rcm-saved" ? saved() : rc, gone = src[+b.getAttribute("data-i")];
        put(k, (k === "rcm-saved" ? saved() : recent()).filter(function (x) { return !gone || x.u !== gone.u; }));
        renderYp(); syncSave(); var x = yp.querySelector(".rcm-yp-x"); if (x) x.focus();
      });
    });
    var cl = box.querySelector("[data-clear]");
    if (cl) cl.addEventListener("click", function () { put("rcm-recent", recent().filter(function (x) { return x.u === me.u; })); renderYp(); yp.querySelector(".rcm-yp-x").focus(); });
    Array.prototype.forEach.call(box.querySelectorAll("[data-aud]"), function (b) {
      b.addEventListener("click", function () {
        put("rcm-audience", b.getAttribute("data-aud")); renderYp();
        var nb = yp.querySelector('[data-aud="' + b.getAttribute("data-aud") + '"]'); if (nb) nb.focus();
        if (/^\/guides\/?$/.test(path)) applyAudience(true);
      });
    });
  }
  function openYp() {
    if (!yp) yp = sheet("rcm-yp", "Your pages");
    renderYp(); openSheet(yp);
  }
  function syncSave() {
    var on = trackable && isSaved(here().u);
    saveBtns.forEach(function (b) { b.innerHTML = on ? I.markOn : I.mark; });   // a filled bookmark: this page is saved
  }
  W.rcmYourPages = { open: openYp, save: toggleSave };

  /* ---------- 2. audience preference on the guides library ---------- */
  function applyAudience(now) {
    var a = get("rcm-audience", ""), f = a === "patients" ? "patients" : a === "clinicians" ? "physicians" : "all";
    var qs = ""; try { qs = new URLSearchParams(location.search).get("for") || ""; } catch (e) {}
    if (!now && (qs || location.hash || !a)) return;   // a link that asks for a role or a section wins
    var b = D.querySelector('.filter-btn[data-filter="' + f + '"]');
    if (b && !b.classList.contains("active")) b.click();
  }
  if (/^\/guides\/?$/.test(path)) W.addEventListener("load", function () { setTimeout(function () { applyAudience(false); }, 60); });

  onReady(function () {
    /* bookmark button beside the magnifier (> 640 px) */
    var sbtn = header.querySelector(".rcm-sbtn");
    var yb = D.createElement("button");
    yb.type = "button"; yb.className = "rcm-ybtn"; yb.setAttribute("aria-label", "Your pages: saved and recently viewed"); yb.title = "Your pages";
    yb.setAttribute("aria-haspopup", "dialog");
    yb.innerHTML = I.mark;
    yb.addEventListener("click", openYp);
    if (sbtn && sbtn.parentNode) sbtn.parentNode.insertBefore(yb, sbtn); else (header.querySelector(".rcm-dnav") || header).appendChild(yb);
    saveBtns.push(yb); syncSave();

    progress();
    sections();
    tabBar();
    keepGoing();
    helpButton();
  });

  /* ---------- 7. Help button (Dec 25 2026) ----------
   * Opens assets/help-panel.js: Home, Help, News, Tasks. The panel and its data load on the first tap. site-nav.js stacks
   * the button above the other right-hand buttons; on phones it joins the "This page" sheet. Not on the Finder map, which
   * has its own controls in that corner. */
  function helpButton() {
    if (/^\/kidney-care\/map/.test(path)) return;
    var b = D.createElement("button"), wait = false;
    b.type = "button"; b.className = "rcm-help-fab"; b.title = "Help"; b.setAttribute("aria-label", "Help");
    b.setAttribute("aria-haspopup", "dialog"); b.setAttribute("aria-expanded", "false");
    b.innerHTML = "<svg " + SV + '><path d="M9 9.2a3.1 3.1 0 1 1 4.5 2.8c-1 .5-1.5 1.1-1.5 2.2M12 18h.01"/></svg>';
    b.addEventListener("click", function () {
      if (W.rcmHelp) return W.rcmHelp.toggle();
      if (wait) return; wait = true;
      var s = D.createElement("script"); s.src = "/assets/help-panel.js?v=1";   // raise v when help-panel.js changes: browsers cache the file
      s.onload = function () { wait = false; W.rcmHelp.open(); };
      s.onerror = function () { location.href = "/help"; };
      D.head.appendChild(s);
    });
    D.body.appendChild(b);
    try { W.dispatchEvent(new Event("resize")); } catch (e) {}
  }

  /* ---------- 3. reading progress ---------- */
  function progress() {
    if (HOME || is404 || H.classList.contains("calc-v2")) return;
    var bar = null, SH = 0, tick = false;
    function measure() { SH = Math.max(0, H.scrollHeight - innerHeight); if (bar) bar.style.display = SH > innerHeight * 1.5 ? "" : "none"; }
    function draw() { tick = false; if (!bar || !SH) return; bar.style.transform = "scaleX(" + Math.min(1, Math.max(0, (W.pageYOffset || 0) / SH)) + ")"; }
    function start() {
      if (H.scrollHeight < innerHeight * 2.5) return;
      bar = D.createElement("div"); bar.className = "rcm-rp"; bar.setAttribute("aria-hidden", "true"); D.body.appendChild(bar);
      measure(); draw();
      W.addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(draw); } }, { passive: true });
      W.addEventListener("resize", function () { measure(); draw(); }, { passive: true });
      if (W.ResizeObserver) new ResizeObserver(function () { measure(); draw(); }).observe(D.body);
    }
    if (D.readyState === "complete") start(); else W.addEventListener("load", start);
  }

  /* ---------- 4. sections: highlight, "On this page", "Jump to" ---------- */
  function sections() {
    if (H.classList.contains("calc-v2") || D.querySelector(".dd-toc")) return;
    var bar = D.querySelector("nav.nav-strip, body>nav.algo-nav, body>nav.toc");
    if (!bar) return;
    var scroller = bar.querySelector(".nav-pills, .algo-nav-inner, .toc-in") || bar;
    var all = [].slice.call(bar.querySelectorAll('a[href^="#"]'));
    if (all.length < 3) return;
    var items = [], toc = null, jt = null, js = null, cur = -1, tick = false;
    function visible(e) { return !!(e && e.getClientRects().length); }
    function collect() {
      items = [];
      all.forEach(function (a) {
        if (!visible(a)) return;
        var id = decodeURIComponent(a.getAttribute("href").slice(1)), t = id && D.getElementById(id);
        if (t && visible(t)) items.push({ a: a, t: t, label: a.textContent.replace(/\s+/g, " ").trim() });
      });
    }
    function offset() { var r = bar.getBoundingClientRect(); return Math.max(80, (getComputedStyle(bar).position === "sticky" || getComputedStyle(bar).position === "fixed" ? r.bottom : header.getBoundingClientRect().bottom)) + 24; }
    function update() {
      tick = false;
      if (!items.length) return;
      var off = offset(), idx = -1;
      for (var i = 0; i < items.length; i++) { if (items[i].t.getBoundingClientRect().top <= off) idx = i; else break; }
      if (W.innerHeight + (W.pageYOffset || 0) >= H.scrollHeight - 4 && items[items.length - 1].t.getBoundingClientRect().top < innerHeight) idx = items.length - 1;
      if (idx !== cur) {
        cur = idx;
        items.forEach(function (it, i) { var on = i === idx; if (it.a.classList.contains("rcm-cur") !== on) { it.a.classList.toggle("rcm-cur", on); if (on) it.a.setAttribute("aria-current", "true"); else it.a.removeAttribute("aria-current"); } });
        if (idx >= 0 && scroller.scrollWidth > scroller.clientWidth) {   // keep the current pill in view inside the bar, never scrolling the page
          var a = items[idx].a, sr = scroller.getBoundingClientRect(), ar = a.getBoundingClientRect(), pad = jt ? jt.offsetWidth + 16 : 16;
          if (ar.left < sr.left + pad || ar.right > sr.right - 16) scroller.scrollTo({ left: scroller.scrollLeft + ar.left - sr.left - pad, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
        }
        if (toc) {
          [].forEach.call(toc.querySelectorAll("a"), function (a, i) { a.classList.toggle("rcm-cur", i === idx); if (i === idx) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
          var ca = toc.querySelectorAll("a")[idx];
          if (ca && (ca.offsetTop < toc.scrollTop || ca.offsetTop > toc.scrollTop + toc.clientHeight - 40)) toc.scrollTop = ca.offsetTop - 40;
        }
      }
      if (toc) placeToc();
    }
    function go(it, e) {
      if (e) e.preventDefault();
      var y = it.t.getBoundingClientRect().top + (W.pageYOffset || 0) - offset() + 18;
      W.scrollTo({ top: Math.max(0, y), behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
      try { history.replaceState(null, "", "#" + it.t.id); } catch (x) {}
      if (!it.t.hasAttribute("tabindex")) it.t.setAttribute("tabindex", "-1");
      try { it.t.focus({ preventScroll: true }); } catch (x) {}
    }
    function buildToc() {
      if (!toc) {
        toc = D.createElement("nav"); toc.className = "rcm-toc"; toc.setAttribute("aria-label", "On this page");
        D.body.appendChild(toc);
      }
      toc.innerHTML = '<div class="rcm-toc-h">On this page</div>' + items.map(function (it, i) { return '<a href="#' + esc(it.t.id) + '" data-i="' + i + '">' + esc(it.label) + "</a>"; }).join("") + '<div class="rcm-toc-pct" aria-hidden="true"></div>';
      [].forEach.call(toc.querySelectorAll("a"), function (a) { a.addEventListener("click", function (e) { go(items[+a.getAttribute("data-i")], e); }); });
      cur = -2;
    }
    function placeToc() {
      var main = D.querySelector("main.container, main") || items[0].t.parentNode;
      var mr = main.getBoundingClientRect(), right = mr.right;
      // the reading column inside a wide main
      var p = items[0].t, pr = p.getBoundingClientRect(); if (pr.width && pr.right < right) right = pr.right;
      var rail = D.querySelector(".rcm-rail"), limit = innerWidth - 16;
      if (rail && visible(rail)) limit = Math.min(limit, rail.getBoundingClientRect().left - 12);
      var space = limit - right - 40, show = innerWidth >= 1200 && space >= 190 && items[0].t.getBoundingClientRect().top < innerHeight * 0.6 && !D.querySelector(".rcm-drawer.open,.rcm-drawer.is-open");
      if (show) {
        var top = Math.max(header.getBoundingClientRect().bottom, bar.getBoundingClientRect().bottom) + 24;
        toc.style.left = (right + 40) + "px"; toc.style.top = top + "px"; toc.style.width = Math.min(260, space) + "px";
        toc.style.maxHeight = "calc(100vh - " + (top + 24) + "px)";
        var pct = toc.querySelector(".rcm-toc-pct"), SH = H.scrollHeight - innerHeight;
        if (pct && SH > 0) pct.textContent = Math.round(Math.min(1, (W.pageYOffset || 0) / SH) * 100) + "% read";
      }
      if (toc.classList.contains("on") !== show) toc.classList.toggle("on", show);
      toc.setAttribute("aria-hidden", show ? "false" : "true");
      [].forEach.call(toc.querySelectorAll("a"), function (a) { a.tabIndex = show ? 0 : -1; });
    }
    function buildJump() {
      if (!jt) {
        jt = D.createElement("button"); jt.type = "button"; jt.className = "rcm-jt"; jt.setAttribute("aria-haspopup", "dialog");
        jt.innerHTML = I.list + "<span>Jump to</span>";
        scroller.insertBefore(jt, scroller.firstChild);
        jt.addEventListener("click", function () {
          if (!js) js = sheet("rcm-jts", "Jump to a section");
          var box = js.querySelector(".rcm-yp-box");
          box.innerHTML = topRow("Jump to") + "<ol>" + items.map(function (it, i) { return '<li><a href="#' + esc(it.t.id) + '" data-i="' + i + '"' + (i === cur ? ' class="rcm-cur" aria-current="true"' : "") + ">" + esc(it.label) + "</a></li>"; }).join("") + "</ol>";
          wireClose(js);
          [].forEach.call(box.querySelectorAll("a"), function (a) { a.addEventListener("click", function (e) { e.preventDefault(); js.classList.remove("on"); go(items[+a.getAttribute("data-i")]); }); });
          openSheet(js);
          var c = box.querySelector(".rcm-cur"); if (c) box.scrollTop = Math.max(0, c.offsetTop - 120);
        });
      }
    }
    function rebuild() { collect(); if (items.length < 3) { if (toc) toc.classList.remove("on"); return; } buildToc(); buildJump(); update(); }
    rebuild();
    W.addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(update); } }, { passive: true });
    W.addEventListener("resize", function () { if (!tick) { tick = true; requestAnimationFrame(update); } }, { passive: true });
    W.addEventListener("load", function () { setTimeout(rebuild, 300); });
    // audience tabs (Patients / Clinicians) and language switches show other pills: rebuild when the body class changes
    var bc = D.body.className;
    new MutationObserver(function () { if (D.body.className !== bc) { bc = D.body.className; setTimeout(rebuild, 60); } }).observe(D.body, { attributes: true, attributeFilter: ["class"] });
  }

  /* ---------- 5. Keep going ---------- */
  var LANGS = ["en", "tl", "ceb", "kap"];
  function curLang() { for (var i = 0; i < LANGS.length; i++) { var b = D.getElementById("glb-" + LANGS[i]); if (b && b.classList.contains("active")) return LANGS[i]; } return "en"; }
  function ml(o) {
    var c = curLang();
    if (!D.getElementById("glb-en")) return esc(H.lang === "tl" && o.tl ? o.tl : o.en);   // standalone /tl/ pages (Dec 20 2026)
    return LANGS.map(function (l) { return '<span data-lang="' + l + '"' + (l === c ? "" : ' class="lang-hidden"') + ">" + esc(o[l] || o.en) + "</span>"; }).join("");
  }
  function keepGoing() {
    // A standalone Filipino page (/tl/<slug>, Dec 20 2026) shows the list of its English guide (hreflang="en").
    var key = path, alt = /^\/tl\/[a-z0-9-]+$/.test(path) && D.querySelector('link[rel="alternate"][hreflang="en"]');
    if (alt) { try { key = new URL(alt.href).pathname; } catch (e) {} }
    if (!/^\/guides\/[a-z0-9-]+$/.test(key) || /^\/guides\/(calc|mdcalc)-/.test(key) || !W.fetch) return;
    var main = D.querySelector("main.container") || D.querySelector("main");
    if (!main || main.querySelector(".rcm-keep")) return;
    var go = function () {
      fetch("/data/nav-aids.json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
        var list = j && j.k && j.k[key];
        if (!list || !list.length) return;
        var KIND = { handout: ["Handout", I.doc], tool: ["Tool", I.tool], calculator: ["Calculator", I.calc], video: ["Video", I.video] };
        var s = D.createElement("section");
        s.className = "rcm-keep"; s.setAttribute("aria-labelledby", "rcm-keep-h");
        s.innerHTML = '<h2 id="rcm-keep-h">' + ml({ en: "Keep going", tl: "Ituloy pa", ceb: "Padayon pa", kap: "Ituloy pa" }) + "</h2>" +
          "<p>" + ml({ en: "The handout, tool, calculator or video that goes with this guide.", tl: "Ang handout, tool, calculator o video na kasama ng gabay na ito.",
            ceb: "Ang handout, tool, calculator o video nga kauban niini nga giya.", kap: "Ing handout, tool, calculator o video a kayabe na ning gabay a iti." }) + "</p>" +
          '<div class="rcm-keep-g">' + list.map(function (x) {
            var k = KIND[x[0]] || KIND.tool, ext = /\.pdf$/.test(x[2]);
            return '<a class="k-' + esc(x[0]) + '" href="' + esc(x[2]) + '"' + (ext ? ' target="_blank" rel="noopener"' : "") + "><i>" + k[1] + "</i><div><b>" + k[0] + "</b><span>" + esc(x[1]) + "</span></div></a>";
          }).join("") + "</div>";
        main.appendChild(s);
      }).catch(function () {});
    };
    if (W.requestIdleCallback) requestIdleCallback(go, { timeout: 3000 }); else setTimeout(go, 1500);
  }

  /* ---------- 6. phone tab bar ----------
   * Dec 13 2026 (Dr. Rivero, testing on Android + iPhone): Search and Menu duplicated the top bar, and Chrome on Android
   * shows no Back button. The bar is now Back, Tools, Handouts, Saved and, where the page has page tools, "This page"
   * (added by site-nav.js). Back = history.back() when the previous page was on this site; when it was not (arrived from
   * Google, a shared link, a fresh app launch) the slot becomes Home, and on the home page itself it is greyed out.
   * Shown in installed apps (standalone) too, where there is no browser Back at all. (Dr. Rivero chose this layout, "A",
   * over Back, Home, Tools, Saved, This page.) */
  /* Dec 13 2026 (Dr. Rivero: "If forward nav can fit maybe we can add that too"): the first slot is a split Back | Forward
   * pair, 1.4 slots wide so each half keeps a 44 px+ target. Where the browser has the Navigation API (Chrome, Edge,
   * recent Safari) it says exactly whether a previous / next entry on this site exists; elsewhere Back falls back to the
   * same-origin referrer and Forward stays enabled (history.forward() does nothing when there is no next page). */
  // iPhone and iPad browsers (Safari, and Chrome on iOS) already show Back and Forward in their own bottom toolbar, so
  // there the slot is Home instead (Dr. Rivero, Dec 13 2026: "It might appear redundant on iphones"). Installed apps
  // (Home Screen, standalone) have no browser toolbar, so they keep Back | Forward.
  var STANDALONE = false; try { STANDALONE = matchMedia("(display-mode: standalone)").matches || navigator.standalone === true; } catch (e) {}
  var IOS = /iP(hone|od|ad)/.test(navigator.userAgent || "") || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  var NATIVE_NAV = IOS && !STANDALONE;
  // There the slot offers "Add to Home" (Dr. Rivero: "Maybe bookmark? Or add to home?"; Saved already keeps pages):
  // iOS has no install prompt, so it opens the steps. "I've added it" (localStorage rcm-a2hs) turns the slot into Home.
  var NAV = (function () { try { return W.navigation && W.navigation.currentEntry ? W.navigation : null; } catch (e) { return null; } })();
  function canGoBack() {
    if (NAV) { try { return NAV.currentEntry.index > 0; } catch (e) {} }
    try { var r = D.referrer; return !!r && new URL(r).origin === location.origin && history.length > 1 && r !== location.href; } catch (e) { return false; }
  }
  function canGoFwd() {
    if (NAV) { try { return NAV.currentEntry.index < NAV.entries().length - 1; } catch (e) {} }
    return true;
  }
  function navSlot() {
    var back = canGoBack(), fwd = canGoFwd();
    return (back ? '<button type="button" data-t="back" aria-label="Back to the previous page">' + I.back + "<span>Back</span></button>"
      : HOME ? '<button type="button" data-t="back" aria-disabled="true" aria-label="Back (no previous page on this site)">' + I.back + "<span>Back</span></button>"
      : '<a href="/" data-t="home" aria-label="Home (no previous page on this site)">' + I.home + "<span>Home</span></a>") +
      '<button type="button" data-t="fwd"' + (fwd ? ' aria-label="Forward to the next page"' : ' aria-disabled="true" aria-label="Forward (no next page)"') + ">" + I.fwd + "<span>Forward</span></button>";
  }
  function tabBar() {
    if (H.classList.contains("calc-v2") || D.querySelector(".cv-bbar,.calc-nav-pill,.sch-bar,.pa-bar,.ca-bar") || D.getElementById("why-free")) return;
    var tools = null, a2 = null;
    var TOOLS = [["/guides/calculators", "Calculators", "More than 250 clinical calculators"], ["/drugs/", "Drug Reference", "Philippine medicines, kidney dosing"],
      ["/drugs/interactions", "Interaction Analyzer", "Check a prescription for interactions"], ["/guides/lab-interpreter-guide", "Lab Interpreter", "What your lab numbers mean"],
      ["/guides/calculators#nutrition", "Nutrition Tools", "Diet prescription, recipes, food labels"], ["/guides/symptom-checker", "Symptom Checker", "When should you worry?"],
      ["/kidney-care/", "Kidney Care Finder", "Dialysis and kidney care near you"]];
    var bar = D.createElement("div");
    bar.className = "rcm-tb"; bar.setAttribute("role", "navigation"); bar.setAttribute("aria-label", "Quick links");
    var hand = /^\/downloads\//.test(path);
    function homeSlot() { return '<a href="/" data-t="home"' + (HOME ? ' class="on" aria-current="page"' : "") + ">" + I.home + "<span>Home</span></a>"; }
    bar.innerHTML = (NATIVE_NAV ? (get("rcm-a2hs", 0) ? homeSlot() : '<button type="button" data-t="a2hs" aria-haspopup="dialog">' + I.a2hs + "<span>Add to Home</span></button>")
      : '<div class="rcm-tb-nav">' + navSlot() + "</div>") +
      '<button type="button" data-t="tools" aria-haspopup="dialog">' + I.tools + "<span>Tools</span></button>" +
      '<a href="/downloads/" aria-label="Handouts &amp; Booklets"' + (hand ? ' class="on" aria-current="page"' : "") + ">" + I.doc + '<span>Handouts</span></a>' +
      '<button type="button" data-t="saved" aria-haspopup="dialog">' + I.mark + "<span>Saved</span></button>";
    D.body.appendChild(bar);
    H.classList.add("rcm-tb-on");
    // the pair can change without a reload: back/forward cache restores, and in-page (#section) entries
    var navBox = bar.querySelector(".rcm-tb-nav");
    function refresh() { if (!navBox) return; var h = navSlot(); if (navBox.innerHTML !== h) navBox.innerHTML = h; }
    W.addEventListener("pageshow", function (e) { if (e.persisted) refresh(); });
    W.addEventListener("hashchange", refresh);
    if (NAV) try { NAV.addEventListener("currententrychange", refresh); } catch (e) {}
    bar.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest("button[data-t]"); if (!b) return;
      var t = b.getAttribute("data-t");
      if (t === "back" || t === "fwd") { if (b.getAttribute("aria-disabled") !== "true") { if (t === "back") history.back(); else history.forward(); } }
      else if (t === "saved") openYp();
      else if (t === "a2hs") {
        if (!a2) a2 = sheet("rcm-yp", "Add to Home Screen");
        var bx = a2.querySelector(".rcm-yp-box");
        var STEPS = [["Step 1", "Tap the Share button (a square with an arrow). In Safari it is in the bottom toolbar, or under the ••• button on newer iPhones."],
          ["Step 2", "Scroll down and tap “Add to Home Screen”."], ["Step 3", "Tap Add. Renal Care Matters now opens from its own icon."]];
        bx.innerHTML = topRow("Add to Home Screen") + "<ul>" + STEPS.map(function (x) {
          return '<li><div class="rcm-a2-s"><span class="rcm-yp-k">' + x[0] + '</span><span class="rcm-yp-t">' + esc(x[1]) + "</span></div></li>";
        }).join("") + '</ul><button type="button" class="rcm-a2-done">I’ve added it</button>';
        wireClose(a2);
        bx.querySelector(".rcm-a2-done").addEventListener("click", function () {
          put("rcm-a2hs", 1); var sl = bar.querySelector("[data-t=a2hs]"); if (sl) sl.outerHTML = homeSlot(); closeSheet(a2);
        });
        openSheet(a2);
      }
      else if (t === "tools") {
        if (!tools) tools = sheet("rcm-yp", "Tools");
        var box = tools.querySelector(".rcm-yp-box");
        box.innerHTML = topRow("Tools") + "<ul>" + TOOLS.map(function (x) {
          return '<li><a href="' + x[0] + '"><span class="rcm-yp-k">' + esc(x[2]) + '</span><span class="rcm-yp-t">' + esc(x[1]) + "</span></a></li>";
        }).join("") + "</ul>";
        wireClose(tools); openSheet(tools);
      }
    });
    // the floating-button dock (site-nav.js) measures fixed bottom bars and sits above them
    try { W.dispatchEvent(new Event("resize")); } catch (e) {}
  }
})();
