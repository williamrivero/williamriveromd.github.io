/* Help panel (Dr. Rivero, Dec 25 2026: a help panel like the one in SeriousMD, without live chat).
 * Opened by the round Help button that assets/nav-aids.js adds; this file and data/help-panel.json load on the first tap.
 *   Home   search, the emergency notice, where to send a medical question
 *   Help   the "How do I...?" answers of /help
 *   News   the newest cards of /updates (opening it clears the "New" marks, as /updates does)
 *   Tasks  the "Prepare" lists of My Kidney Journey, sharing its ticks (localStorage rcm-journey)
 * Nothing typed or ticked here is sent anywhere. The words come from tools/help/build_help_panel.py. */
(function () {
  "use strict";
  if (window.rcmHelp) return;
  var D = document, H = D.documentElement, W = window, KEY = "rcm-journey";
  var MD = "https://seriousmd.com/doc/williamrivero";
  var F = "Inter,system-ui,-apple-system,'Segoe UI',sans-serif", M = "Manrope,system-ui,-apple-system,'Segoe UI',sans-serif";
  var box, body, tabs, data = null, tab = "home", path = null, opener = null;
  var SV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">';
  var I = {
    home: SV + '<path d="M3.5 11 12 4l8.5 7"/><path d="M6 9.5V20h12V9.5"/></svg>',
    help: SV + '<circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.6a2.5 2.5 0 1 1 3.6 2.3c-.8.4-1.2.9-1.2 1.7M12 16.6h.01"/></svg>',
    news: SV + '<path d="M4 10v4h3l8 4.5v-13L7 10zM18.5 9.5a4 4 0 0 1 0 5"/></svg>',
    tasks: SV + '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="m8.5 12 2.5 2.5 4.5-5"/></svg>',
    go: SV + '<path d="m9 6 6 6-6 6"/></svg>', back: SV + '<path d="m15 6-6 6 6 6"/></svg>', x: SV + '<path d="M6 6l12 12M18 6 6 18"/></svg>',
    find: SV + '<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.4-4.4"/></svg>', out: SV + '<path d="M9 5H5v14h14v-4M13 5h6v6M19 5l-8 8"/></svg>'
  };
  var TABS = [["home", "Home"], ["help", "Help"], ["news", "News"], ["tasks", "Tasks"]];
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function $(s) { return body.querySelector(s); }
  function each(s, f) { Array.prototype.forEach.call(body.querySelectorAll(s), f); }

  /* ---------- looks ---------- */
  var st = D.createElement("style"); st.id = "rcm-hp-css";
  st.textContent = [
    ".rcm-hp{--b:#fff;--t:#1e2a38;--m:#546074;--l:#dfe5ee;--s:#f3f6fa;--a:#14595f;--n:#1f3864;position:fixed;z-index:100012;right:68px;bottom:24px;width:392px;max-width:calc(100vw - 84px);height:620px;max-height:calc(100vh - 96px);",
    "display:none;flex-direction:column;overflow:hidden;background:var(--b);color:var(--t);border:1px solid var(--l);border-radius:18px;box-shadow:0 24px 60px rgba(3,10,25,.28);font:500 15px/1.5 " + M + ";text-align:left}",
    ".rcm-hp.on{display:flex}.rcm-hp *{box-sizing:border-box}.rcm-hp svg{width:20px;height:20px;flex:0 0 20px;display:block}.rcm-hp [hidden]{display:none!important}",
    "html[data-theme~=dark] .rcm-hp{--b:#172235;--t:#e8eaf0;--m:#a9b4c4;--l:#2c3a52;--s:#1d2a40;--a:#8fd3d8;--n:#e8eaf0}",
    ".rcm-hp-scrim{position:fixed;inset:0;z-index:100011;background:rgba(8,16,32,.45);display:none}",
    ".rcm-hp-top{display:flex;align-items:center;gap:4px;min-height:56px;padding:6px 8px 6px 18px;background:#1f3864;color:#fff}",
    ".rcm-hp-top h2{flex:1;min-width:0;margin:0;color:#fff;font:700 17px/1.3 " + F + "}.rcm-hp-top h2:focus{outline:none}",
    ".rcm-hp-ib{width:44px;height:44px;padding:0;border:0;border-radius:12px;background:none;color:inherit;display:inline-flex;align-items:center;justify-content:center;cursor:pointer}.rcm-hp-ib:hover{background:rgba(255,255,255,.12)}.rcm-hp-top .rcm-hp-back{margin-left:-12px}",
    ".rcm-hp-body{flex:1;min-height:0;overflow-y:auto;overscroll-behavior:contain;padding:18px}",
    ".rcm-hp h3{margin:22px 0 4px;color:var(--t);font:700 15px/1.3 " + F + "}.rcm-hp p{margin:0;color:inherit}",
    ".rcm-hp-q{display:flex;align-items:center;gap:10px;min-height:48px;padding:0 6px 0 14px;border:1.5px solid #8793a6;border-radius:12px;background:var(--b)}.rcm-hp-q:focus-within{border-color:var(--a);box-shadow:0 0 0 3px rgba(26,107,114,.2)}",
    ".rcm-hp-q input{flex:1;min-width:0;height:46px;margin:0;padding:0;border:0;outline:0;background:none;color:var(--t);font:500 16px/1 " + M + ";-webkit-appearance:none;appearance:none}.rcm-hp-q input::placeholder{color:var(--m);opacity:1}.rcm-hp-q .rcm-hp-ib{width:40px;height:40px;color:var(--a)}.rcm-hp-q .rcm-hp-ib:hover{background:var(--s)}",
    ".rcm-hp-er{margin-top:16px!important;padding:12px 14px;border:1px solid rgba(180,35,24,.35);border-radius:12px;background:rgba(180,35,24,.07);font-size:14.5px}.rcm-hp-er b{display:block;font-family:" + F + "}html[data-theme~=dark] .rcm-hp-er{background:rgba(255,138,128,.09);border-color:rgba(255,138,128,.4)}",
    ".rcm-hp ul.rcm-hp-l{list-style:none;margin:0;padding:0}.rcm-hp-l>li{margin:0;padding:0;border-top:1px solid var(--l)}.rcm-hp-l>li:first-child{border-top:0}",
    ".rcm-hp-r{display:flex;align-items:center;gap:12px;width:100%;min-height:52px;padding:10px 0;border:0;background:none;color:var(--t);text-align:left;text-decoration:none;font:600 15px/1.4 " + M + ";cursor:pointer}.rcm-hp-r>span{flex:1;min-width:0}.rcm-hp-r small{display:block;margin-top:1px;color:var(--m);font:500 13.5px/1.4 " + M + "}.rcm-hp-r svg{color:var(--a)}.rcm-hp-r b{display:block;font-weight:600}@media (hover:hover){.rcm-hp-r:hover b{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}}",
    ".rcm-hp details{margin:0;padding:0;border:0;background:none}.rcm-hp summary{list-style:none;display:flex;align-items:center;gap:12px;min-height:52px;padding:10px 0;margin:0;cursor:pointer;color:var(--t);font:600 15px/1.4 " + M + "}.rcm-hp summary::-webkit-details-marker{display:none}.rcm-hp summary::before,.rcm-hp summary::after{content:none!important}.rcm-hp summary span{flex:1}.rcm-hp summary svg{color:var(--a);transition:transform .15s}.rcm-hp details[open] summary svg{transform:rotate(90deg)}",
    ".rcm-hp-a{padding:0 0 14px;color:var(--t)}.rcm-hp-a p,.rcm-hp-a ul,.rcm-hp-a ol{margin:0 0 10px}.rcm-hp-a ul,.rcm-hp-a ol{padding-left:20px}.rcm-hp-a li{margin:0 0 5px}.rcm-hp-a a,.rcm-hp-lk{color:var(--a);font-weight:700}.rcm-hp-a .tip{color:var(--m);font-size:14px}.rcm-hp-a kbd{font:600 12.5px/1 " + F + ";padding:2px 5px;border:1px solid var(--l);border-radius:5px;background:var(--s);color:var(--t)}",
    ".rcm-hp-a .linkish,.rcm-hp-lk{display:inline;min-height:0;padding:0;border:0;background:none;color:var(--a);font:700 15px/1.5 " + M + ";text-decoration:underline;cursor:pointer}",
    ".rcm-hp-n{display:block;padding:14px 0;color:var(--t);text-decoration:none}.rcm-hp-l>li:first-child>.rcm-hp-n{padding-top:0}.rcm-hp-n b{display:block;margin:2px 0 3px;font:700 15.5px/1.35 " + F + "}.rcm-hp-n:hover b{text-decoration:underline}.rcm-hp-n small{color:var(--m);font:600 13px/1.4 " + M + "}.rcm-hp-n span{display:block;font-size:14.5px}",
    ".rcm-hp-ch{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 0}.rcm-hp-ch label{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:6px 12px;border:1px solid var(--l);border-radius:10px;background:var(--s);color:var(--t);font:600 14px/1.3 " + M + ";cursor:pointer}",
    ".rcm-hp input[type=checkbox]{flex:0 0 20px;width:20px;height:20px;margin:0;accent-color:#1a6b72;cursor:pointer}",
    ".rcm-hp-t{display:flex;align-items:flex-start;gap:12px;padding:12px 0;cursor:pointer;color:var(--t);font:500 15px/1.45 " + M + "}.rcm-hp-t input{margin-top:1px!important}.rcm-hp-t small{display:block;color:var(--m);font-size:13.5px}",
    ".rcm-hp-pr{height:8px;margin:8px 0 0;border-radius:4px;background:var(--l);overflow:hidden}.rcm-hp-pr i{display:block;height:100%;background:var(--a);transform-origin:0 50%;transition:transform .2s}",
    ".rcm-hp-btn{display:flex;align-items:center;justify-content:center;min-height:48px;margin-top:16px;padding:10px 16px;border-radius:12px;background:#1f3864;color:#fff!important;font:700 15px/1.3 " + F + ";text-decoration:none}html[data-theme~=dark] .rcm-hp-btn{background:#e3c26a;color:#1f2a44!important}",
    ".rcm-hp p.rcm-hp-nt{margin-top:14px;color:var(--m);font-size:13.5px}",
    ".rcm-hp-tabs{display:flex;border-top:1px solid var(--l);background:var(--b)}.rcm-hp-tabs button{position:relative;flex:1;min-height:60px;padding:0;border:0;background:none;color:var(--m);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;font:600 12.5px/1 " + F + ";cursor:pointer}.rcm-hp-tabs svg{width:22px;height:22px}.rcm-hp-tabs button:hover{color:var(--t)}",
    ".rcm-hp-tabs [aria-selected=true]{color:var(--a);box-shadow:inset 0 3px 0 var(--a)}.rcm-hp-tabs .dot{position:absolute;top:9px;left:calc(50% + 9px);width:9px;height:9px;border-radius:50%;background:#c9372c;border:2px solid var(--b);box-sizing:content-box}",
    ".rcm-hp :is(a,button,summary,input[type=checkbox]):focus-visible{outline:2px solid var(--a);outline-offset:2px;border-radius:8px}.rcm-hp-top button:focus-visible{outline-color:#e3c26a}.rcm-hp-tabs button:focus-visible{outline-offset:-3px}",
    "@media (max-width:640px){.rcm-hp-scrim.on{display:block}.rcm-hp{left:0;right:0;bottom:0;width:auto;max-width:none;height:min(88vh,700px);height:min(88dvh,700px);max-height:none;border:0;border-radius:18px 18px 0 0}.rcm-hp-tabs{padding-bottom:env(safe-area-inset-bottom,0px)}html.rcm-hp-lock{overflow:hidden}}",
    "@media (prefers-reduced-motion:reduce){.rcm-hp *{transition:none!important}}@media print{.rcm-hp,.rcm-hp-scrim{display:none!important}}"
  ].join("");
  D.head.appendChild(st);

  /* ---------- ticks, shared with the pathway pages ---------- */
  function journey() {
    var j = {}; try { j = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) {}
    if (!j.p || typeof j.p !== "object") j = { v: 1, p: {} };
    return j;
  }
  function state(slug) {
    var s = journey().p[slug] || {}, o = {};
    ["more", "prep", "ask", "own"].forEach(function (k) { o[k] = Array.isArray(s[k]) ? s[k] : []; });
    return o;
  }
  function tick(p, kind, id, on) {
    // on that pathway's own page the page keeps the list, so tick its box and let it save
    var own = D.body.getAttribute("data-journey") === KEYS[p.slug] && D.querySelector("main [data-" + kind + '="' + id + '"]');
    if (own) { if (own.checked !== on) own.click(); return; }
    var j = journey(), s = state(KEYS[p.slug]), i = s[kind].indexOf(id);
    if (on && i < 0) s[kind].push(id); if (!on && i >= 0) s[kind].splice(i, 1);
    j.p[KEYS[p.slug]] = s; j.last = KEYS[p.slug];
    try { localStorage.setItem(KEY, JSON.stringify(j)); } catch (e) {}
  }
  var KEYS = {};   // page address -> the key the pathway page saves under
  function due(p) { var more = state(KEYS[p.slug]).more; return p.prep.filter(function (x) { return !x[2] || more.indexOf(x[2]) >= 0; }); }
  function done(p) { var s = state(KEYS[p.slug]).prep; return due(p).filter(function (x) { return s.indexOf(x[0]) >= 0; }).length; }

  /* ---------- tabs ---------- */
  function row(attr, title, sub, icon) {
    var a = attr.indexOf("href=") === 0;
    return "<li><" + (a ? "a" : 'button type="button"') + ' class="rcm-hp-r" ' + attr + "><span><b>" + title + "</b>" + (sub ? "<small>" + sub + "</small>" : "") + "</span>" + (icon || I.go) + "</" + (a ? "a" : "button") + "></li>";
  }
  function field(label, hint) {
    return '<form class="rcm-hp-q" role="search"><input type="search" autocomplete="off" enterkeyhint="search" aria-label="' + label + '" placeholder="' + hint + '"><button class="rcm-hp-ib" aria-label="Search">' + I.find + "</button></form>";
  }
  var VIEW = {
    home: function () {
      var last = data.paths.filter(function (p) { return KEYS[p.slug] === journey().last && done(p); })[0];
      title("How can we help?");
      body.innerHTML = field("Search the whole site", "Search guides, tools, drugs…") +
        '<p class="rcm-hp-er"><b>Feeling unwell?</b>For chest pain, trouble breathing, fainting, confusion or sudden severe weakness, go to the nearest emergency room. Otherwise, contact your own doctor or dialysis unit.</p>' +
        '<h3>Start here</h3><ul class="rcm-hp-l">' +
        (last ? row('data-path="' + last.slug + '"', "Continue your list", esc(last.say) + " " + done(last) + " of " + due(last).length + " done") : row('data-tab="tasks"', "Prepare for a visit", "A checklist for where you are now")) +
        row('data-tab="help"', "How do I…?", "Save, print, search, change the language") + "</ul>" +
        '<h3>Ask or report</h3><ul class="rcm-hp-l">' +
        row('href="' + MD + '" target="_blank" rel="noopener"', "Message your doctor in SeriousMD", "For patients of Dr. Rivero. Medical questions cannot be answered on this site.", I.out) +
        row('href="/help?page=' + encodeURIComponent(location.pathname) + '#report"', "Report a problem with this page", "A broken link, a wrong display, a typo") + "</ul>";
      $("form").addEventListener("submit", function (e) {
        e.preventDefault(); var q = $("input").value.trim();
        if (!q) { $("input").focus(); return; }
        close(true); if (W.rcmSearch) W.rcmSearch.open(q); else location.href = "/guides/";
      });
    },
    help: function () {
      title("Help");
      body.innerHTML = field("Search the help answers", "Search help…") + '<ul class="rcm-hp-l" style="margin-top:8px">' + data.help.map(function (h) {
        return '<li><details data-h="' + h.id + '"><summary><span>' + esc(h.q) + "</span>" + I.go + '</summary><div class="rcm-hp-a">' + h.a + "</div></details></li>";
      }).join("") + '</ul><p class="rcm-hp-none" role="status"></p><p class="rcm-hp-nt"><a class="rcm-hp-lk" href="/help">Open the full Help page</a>, with how-to videos.</p>';
      var inp = $("input"), none = $(".rcm-hp-none");
      function filter() {
        var w = inp.value.toLowerCase().split(/\s+/).filter(Boolean), n = 0;
        each("details", function (d) { var t = d.textContent.toLowerCase(), ok = w.every(function (x) { return t.indexOf(x) >= 0; }); d.parentNode.hidden = !ok; if (ok) n++; });
        none.innerHTML = n ? "" : 'No help answer matches. <button type="button" class="rcm-hp-lk" data-site>Search the whole site</button>';
      }
      inp.addEventListener("input", filter);
      $("form").addEventListener("submit", function (e) { e.preventDefault(); filter(); });
    },
    news: function () {
      title("News");
      body.innerHTML = '<ul class="rcm-hp-l">' + data.news.map(function (n) {
        var d = new Date(n.date + "T12:00:00");
        return '<li><a class="rcm-hp-n" href="' + esc(n.link || "/updates") + '"><small>' + esc(n.tags.join(", ")) + ", " + d.toLocaleDateString("en-US", { month: "long", day: "numeric" }) + "</small><b>" + esc(n.title) + "</b><span>" + esc(n.text) + "</span></a></li>";
      }).join("") + '</ul><a class="rcm-hp-btn" href="/updates">See everything new</a>';
      try { localStorage.setItem("rcm-updates-seen", latest()); } catch (e) {}
      var dot = tabs.querySelector(".dot"); if (dot) dot.remove();
      tabs.querySelector('[data-tab="news"]').removeAttribute("aria-label");
    },
    tasks: function () {
      var p = path && data.paths.filter(function (x) { return x.slug === path; })[0];
      if (!p) {
        title("Tasks");
        body.innerHTML = "<p>Choose what sounds like you, and get a list to prepare.</p>" + '<ul class="rcm-hp-l" style="margin-top:8px">' + data.paths.map(function (x) {
          var n = done(x); return row('data-path="' + x.slug + '"', esc(x.say), n ? n + " of " + due(x).length + " done" : esc(x.line));
        }).join("") + '</ul><p class="rcm-hp-nt">From My Kidney Journey. Your ticks stay on this device only.</p>';
        return;
      }
      var s = state(KEYS[p.slug]);
      title("Prepare", true);
      body.innerHTML = '<p style="font:700 17px/1.35 ' + F.replace(/'/g, "&#39;") + '">' + esc(p.say) + '</p><p data-n role="status" style="margin-top:8px;color:var(--m)"></p><div class="rcm-hp-pr" aria-hidden="true"><i></i></div>' +
        '<h3 id="rcm-hp-m">Tick anything that applies</h3><div class="rcm-hp-ch" role="group" aria-labelledby="rcm-hp-m">' + p.more.map(function (m) {
          return '<label><input type="checkbox" data-k="more" value="' + m[0] + '"' + (s.more.indexOf(m[0]) >= 0 ? " checked" : "") + ">" + esc(m[1]) + "</label>";
        }).join("") + '</div><h3>Your list</h3><ul class="rcm-hp-l">' + p.prep.map(function (x) {
          var why = x[2] && p.more.filter(function (m) { return m[0] === x[2]; })[0];
          return '<li data-w="' + x[2] + '"><label class="rcm-hp-t"><input type="checkbox" data-k="prep" value="' + x[0] + '"' + (s.prep.indexOf(x[0]) >= 0 ? " checked" : "") + "><span>" + esc(x[1]) + (why ? "<small>For you: " + esc(why[1]) + "</small>" : "") + "</span></label></li>";
        }).join("") + '</ul><a class="rcm-hp-btn" href="/my-kidney-journey/' + p.slug + '">Open the full pathway</a>' +
        '<p class="rcm-hp-nt">The pathway adds questions to ask and a visit sheet to print. It does not replace advice from your own doctor. Your ticks stay on this device only.</p>';
      function count() {
        var more = state(KEYS[p.slug]).more, n = done(p), t = due(p).length;
        each("[data-w]", function (li) { var w = li.getAttribute("data-w"); li.hidden = !!w && more.indexOf(w) < 0; });
        $("[data-n]").textContent = n + " of " + t + " done"; $(".rcm-hp-pr i").style.transform = "scaleX(" + n / t + ")";
      }
      each("[data-k]", function (c) { c.addEventListener("change", function () { tick(p, c.getAttribute("data-k"), c.value, c.checked); count(); }); });
      count();
    }
  };
  function title(t, back) { box.querySelector("h2").textContent = t; box.querySelector(".rcm-hp-back").hidden = !back; }
  function latest() { return data.news.length ? data.news[0].date : ""; }
  function show(t, p, focus) {
    tab = t; path = p || null;
    Array.prototype.forEach.call(tabs.children, function (b) { var on = b.getAttribute("data-tab") === t; b.setAttribute("aria-selected", on); b.tabIndex = on ? 0 : -1; });
    body.setAttribute("aria-labelledby", "rcm-hp-t-" + t);
    if (data) VIEW[t](); else { title("Help"); body.innerHTML = '<p role="status">Loading…</p>'; }
    body.scrollTop = 0;
    if (focus) box.querySelector("h2").focus({ preventScroll: true });
  }

  /* ---------- the panel ---------- */
  function build() {
    var scrim = D.createElement("div"); scrim.className = "rcm-hp-scrim"; scrim.addEventListener("click", function () { close(); });
    box = D.createElement("div"); box.className = "rcm-hp"; box.id = "rcm-hp"; box.setAttribute("role", "dialog"); box.setAttribute("aria-labelledby", "rcm-hp-h");
    box.innerHTML = '<div class="rcm-hp-top"><button type="button" class="rcm-hp-ib rcm-hp-back" aria-label="Back to all lists" hidden>' + I.back + '</button><h2 id="rcm-hp-h" tabindex="-1"></h2><button type="button" class="rcm-hp-ib rcm-hp-x" aria-label="Close help">' + I.x + "</button></div>" +
      '<div class="rcm-hp-body" id="rcm-hp-b" role="tabpanel"></div><div class="rcm-hp-tabs" role="tablist" aria-label="Help sections">' + TABS.map(function (t) {
        return '<button type="button" role="tab" id="rcm-hp-t-' + t[0] + '" aria-controls="rcm-hp-b" data-tab="' + t[0] + '">' + I[t[0]] + "<span>" + t[1] + "</span></button>";
      }).join("") + "</div>";
    D.body.append(scrim, box); box.scrim = scrim;
    body = box.querySelector(".rcm-hp-body"); tabs = box.querySelector(".rcm-hp-tabs");
    box.querySelector(".rcm-hp-x").addEventListener("click", function () { close(); });
    box.querySelector(".rcm-hp-back").addEventListener("click", function () { show("tasks", null, true); });
    tabs.addEventListener("keydown", function (e) {
      var i = TABS.map(function (t) { return t[0]; }).indexOf(tab), n = { ArrowRight: i + 1, ArrowLeft: i + 3, Home: 0, End: 3 }[e.key];
      if (n == null) return; e.preventDefault(); show(TABS[n % 4][0]); tabs.children[n % 4].focus();
    });
    box.addEventListener("click", function (e) {
      var b = e.target.closest("[data-tab],[data-path],[data-look],[data-site]"); if (!b) return;
      if (b.hasAttribute("data-path")) show("tasks", b.getAttribute("data-path"), true);
      else if (b.hasAttribute("data-tab")) show(b.getAttribute("data-tab"), null, b.parentNode !== tabs);
      else if (b.hasAttribute("data-site")) { var q = $("input").value; close(true); if (W.rcmSearch) W.rcmSearch.open(q); }
      else { close(true); setTimeout(function () { if (W.rcTheme && W.rcTheme.open) W.rcTheme.open(); }, 0); }
    });
    box.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { e.stopPropagation(); close(); }
      if (e.key !== "Tab" || !matchMedia("(max-width:640px)").matches) return;   // the phone sheet covers the page: keep focus inside
      var f = Array.prototype.filter.call(box.querySelectorAll('a[href],button,input,summary'), function (n) { return n.getClientRects().length && n.tabIndex >= 0; });
      if (e.shiftKey && (D.activeElement === f[0] || D.activeElement === box.querySelector("h2"))) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && D.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    });
  }
  function load() {
    fetch("/data/help-panel.json", { cache: "no-cache" }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) {
      data = j; j.paths.forEach(function (p) { KEYS[p.slug] = p.key; });
      var seen = ""; try { seen = localStorage.getItem("rcm-updates-seen") || ""; } catch (e) {}
      if (latest() > seen) { var n = tabs.querySelector('[data-tab="news"]'), dot = D.createElement("i"); dot.className = "dot"; n.appendChild(dot); n.setAttribute("aria-label", "News, new items"); }
      show(tab, path);
    }).catch(function () { body.innerHTML = '<p role="alert">Help could not load. Check your connection, or <a class="rcm-hp-lk" href="/help">open the Help page</a>.</p>'; });
  }
  function open() {
    if (!box) build();
    opener = D.activeElement;
    box.classList.add("on"); box.scrim.classList.add("on"); H.classList.add("rcm-hp-lock");
    var b = D.querySelector(".rcm-help-fab"); if (b) b.setAttribute("aria-expanded", "true");
    show(tab, path, true);
    if (!data) load();
  }
  function close(quiet) {
    if (!box || !box.classList.contains("on")) return;
    box.classList.remove("on"); box.scrim.classList.remove("on"); H.classList.remove("rcm-hp-lock");
    var b = D.querySelector(".rcm-help-fab"); if (b) b.setAttribute("aria-expanded", "false");
    if (!quiet && opener && opener.focus) opener.focus({ preventScroll: true });
  }
  W.rcmHelp = { open: open, close: close, toggle: function () { if (box && box.classList.contains("on")) close(); else open(); } };
})();
