/* Floating language switch (ENG · TAG · CEB · KAP), Nov 30 2026, Dr. Rivero: "For pages with translations,
   add a floating widget above the dim, light, dark, e-paper widget ... for uniformity of placement and easy access";
   then "I don't want an upright pill": it rests as a 44 px circle (same size as the theme button) showing the current
   language, opens the four choices above itself on tap, and shrinks back to the circle once one is chosen
   (also on Esc or a tap elsewhere).
   It sits as the first item of the bottom-right .float-controls stack, directly above the theme button. It keeps no
   state of its own: a choice clicks the page's header chip (#glb-en … #glb-kap), so the page's setGuideLang, its saved
   language and the header chips stay the single source of truth; a MutationObserver mirrors the chips' "active" class.
   Dec 12 2026, Dr. Rivero ("Still add floating widget for language. ENG, TAG on lower right of page"): pages with only
   some of the chips (the 77 Academy modules with English | Taglish, #glb-en + #glb-tl) get the same button listing just
   the languages the page has; a chip whose own text is "Taglish" is named Taglish in the menu.
   Edit this file, then run patch_lang_float.py (writes assets/lang-float.<hash>.js and repoints every page). */
(function () {
  if (window.__rcmLangFloat) return;
  window.__rcmLangFloat = 1;
  var LANGS = [["en", "ENG", "English"], ["tl", "TAG", "Tagalog"], ["ceb", "CEB", "Cebuano"], ["kap", "KAP", "Kapampangan"]];

  function chip(code) { return document.getElementById("glb-" + code); }

  function init() {
    if (document.querySelector(".rcm-lf")) return;
    LANGS = LANGS.filter(function (l) { return chip(l[0]); }).map(function (l) {
      var own = (chip(l[0]).textContent || "").trim();
      return /^taglish$/i.test(own) ? [l[0], l[1], "Taglish"] : l;
    });
    if (LANGS.length < 2 || LANGS[0][0] !== "en") return;
    var css = document.createElement("style");
    css.id = "rcm-lf-css";
    css.textContent =
      ".rcm-lf{position:relative;width:44px;height:44px}" +
      ".rcm-lf-main{all:unset;box-sizing:border-box;width:44px;height:44px;border-radius:50%;display:flex;align-items:center;justify-content:center;" +
      "background:#fff;color:#1f3864;border:1px solid rgba(31,56,100,.18);box-shadow:0 6px 20px rgba(15,30,46,.18);cursor:pointer;" +
      "font:800 11px/1 Inter,system-ui,sans-serif;letter-spacing:.04em;transition:transform .15s,box-shadow .15s}" +
      ".rcm-lf-main:hover{transform:translateY(-2px);box-shadow:0 10px 28px rgba(15,30,46,.24)}" +
      ".rcm-lf-main:focus-visible{outline:2px solid #1a6b72;outline-offset:2px}" +
      ".rcm-lf-menu{position:absolute;right:0;bottom:calc(100% + 8px);display:flex;flex-direction:column;gap:2px;padding:4px;border-radius:14px;" +
      "background:#fff;border:1px solid rgba(31,56,100,.18);box-shadow:0 10px 28px rgba(15,30,46,.24);" +
      "opacity:0;visibility:hidden;transform:translateY(6px) scale(.96);transform-origin:bottom right;transition:opacity .15s,transform .15s,visibility 0s linear .15s}" +
      ".rcm-lf.open .rcm-lf-menu{opacity:1;visibility:visible;transform:none;transition:opacity .15s,transform .15s,visibility 0s}" +
      ".rcm-lf-menu button{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:8px;min-width:132px;padding:8px 10px;border-radius:10px;" +
      "font:600 13px/1.2 Manrope,Inter,system-ui,sans-serif;color:#1e2a38;cursor:pointer;white-space:nowrap}" +
      ".rcm-lf-menu button b{font:800 11px/1 Inter,system-ui,sans-serif;letter-spacing:.04em;width:30px;color:#1a6b72}" +
      ".rcm-lf-menu button:hover{background:rgba(26,107,114,.1)}" +
      ".rcm-lf-menu button:focus-visible{outline:2px solid #1a6b72;outline-offset:-2px}" +
      ".rcm-lf-menu button[aria-pressed=true]{background:#1a6b72;color:#fff}.rcm-lf-menu button[aria-pressed=true] b{color:#fff}" +
      ".rcm-lf-solo{position:fixed;right:24px;bottom:80px;z-index:9999}" +
      "html[data-theme~=dark] .rcm-lf-main{background:#1a2535;color:#e2b95f;border-color:rgba(255,255,255,.18);box-shadow:0 6px 20px rgba(0,0,0,.5)}" +
      "html[data-theme~=dark] .rcm-lf-menu{background:#1a2535;border-color:rgba(255,255,255,.18);box-shadow:0 10px 28px rgba(0,0,0,.5)}" +
      "html[data-theme~=dark] .rcm-lf-menu button{color:#e2e8f0}html[data-theme~=dark] .rcm-lf-menu button b{color:#7fd6cf}" +
      "html[data-theme~=dark] .rcm-lf-menu button:hover{background:rgba(255,255,255,.08)}" +
      "html[data-theme~=dark] .rcm-lf-menu button[aria-pressed=true]{background:#0e4a50;color:#fff}html[data-theme~=dark] .rcm-lf-menu button[aria-pressed=true] b{color:#fff}" +
      "@media (prefers-reduced-motion:reduce){.rcm-lf-main,.rcm-lf-menu{transition:none}}" +
      "@media print{.rcm-lf{display:none!important}}";
    document.head.appendChild(css);

    var box = document.createElement("div");
    box.className = "rcm-lf no-print";
    var main = document.createElement("button");
    main.type = "button";
    main.className = "rcm-lf-main";
    main.setAttribute("aria-haspopup", "true");
    main.setAttribute("aria-expanded", "false");
    var menu = document.createElement("div");
    menu.className = "rcm-lf-menu";
    menu.setAttribute("role", "group");
    menu.setAttribute("aria-label", "Language");
    var btns = {};
    LANGS.forEach(function (l) {
      var b = document.createElement("button");
      b.type = "button";
      b.setAttribute("aria-pressed", "false");
      b.innerHTML = "<b>" + l[1] + "</b>" + l[2];
      b.addEventListener("click", function () {
        var c = chip(l[0]);
        if (c) c.click();
        sync();
        close(true);
      });
      btns[l[0]] = b;
      menu.appendChild(b);
    });
    box.appendChild(menu);
    box.appendChild(main);

    function open() {
      box.classList.add("open");
      main.setAttribute("aria-expanded", "true");
      var cur = menu.querySelector("[aria-pressed=true]") || btns.en;
      cur.focus({ preventScroll: true });
    }
    function close(refocus) {
      if (!box.classList.contains("open")) return;
      box.classList.remove("open");
      main.setAttribute("aria-expanded", "false");
      if (refocus) main.focus({ preventScroll: true });
    }
    main.addEventListener("click", function () { if (box.classList.contains("open")) close(false); else open(); });
    document.addEventListener("click", function (e) { if (!box.contains(e.target)) close(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(true); });

    var stack = document.querySelector(".float-controls");
    if (stack) stack.insertBefore(box, stack.firstChild);
    else { box.classList.add("rcm-lf-solo"); document.body.appendChild(box); }

    function sync() {
      var current = "en";
      LANGS.forEach(function (l) {
        var c = chip(l[0]);
        if (c && c.classList.contains("active")) current = l[0];
      });
      LANGS.forEach(function (l) {
        var on = l[0] === current;
        var b = btns[l[0]];
        if ((b.getAttribute("aria-pressed") === "true") !== on) b.setAttribute("aria-pressed", on ? "true" : "false");
      });
      var lab = LANGS.filter(function (l) { return l[0] === current; })[0];
      if (main.textContent !== lab[1]) main.textContent = lab[1];
      var al = "Language: " + lab[2] + ". Change language";
      if (main.getAttribute("aria-label") !== al) { main.setAttribute("aria-label", al); main.title = "Language: " + lab[2]; }
    }
    var pending = false;
    var mo = new MutationObserver(function () {
      if (pending) return;
      pending = true;
      requestAnimationFrame(function () { pending = false; sync(); });
    });
    LANGS.forEach(function (l) { var c = chip(l[0]); if (c) mo.observe(c, { attributes: true, attributeFilter: ["class"] }); });
    sync();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
