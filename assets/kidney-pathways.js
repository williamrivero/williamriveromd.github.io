/* Kidney Pathways for Doctors: the risk grid, the copy button and the step rail. Nothing is stored or sent. */
(function () {
  "use strict";
  var doc = document;
  function $$(s, r) { return Array.prototype.slice.call((r || doc).querySelectorAll(s)); }
  function $(s, r) { return (r || doc).querySelector(s); }
  function el(tag, text) { var n = doc.createElement(tag); if (text) n.textContent = text; return n; }

  var out = $("[data-out]"), cells = $$(".kp-grid button");
  cells.forEach(function (b) {
    b.setAttribute("aria-pressed", "false");
    b.addEventListener("click", function () {
      var d = b.dataset, a = el("a", d.got), p = el("p", "Go to: ");
      cells.forEach(function (c) { c.setAttribute("aria-pressed", c === b); });
      a.href = d.go; p.appendChild(a);
      out.textContent = "";
      out.append(el("strong", d.g + " " + d.a + ": " + d.risk.toLowerCase()), el("p", d.say), el("p", "Test eGFR and UACR " + (d.n === "1" ? "once" : d.n === "4+" ? "4 or more times" : d.n + " times") + " a year."), p);
    });
  });

  var copy = $("[data-copy]");
  if (copy) copy.addEventListener("click", function () {
    var ul = $("[data-list]"), said = $("[data-said]");
    var text = ul.getAttribute("data-title").toUpperCase() + "\n" + $$("li", ul).map(function (l) { return "- " + l.textContent; }).join("\n");
    function done(ok) { said.textContent = ok ? "Copied. Paste it into the chart." : "Your browser blocked copying. The list is selected: copy it from here."; }
    function select() { var r = doc.createRange(); r.selectNodeContents(ul); var s = getSelection(); s.removeAllRanges(); s.addRange(r); done(false); }
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(function () { done(true); }, select); else select();
  });

  var links = $$(".kp-rail a"), stops = links.map(function (a) { return $(a.getAttribute("href")); }), tick = 0;
  function here() {
    tick = 0; var at = 0;
    stops.forEach(function (n, i) { if (n.getBoundingClientRect().top < innerHeight * 0.4) at = i; });
    links.forEach(function (a, i) { a.classList.toggle("is-here", i <= at); if (i === at) a.setAttribute("aria-current", "step"); else a.removeAttribute("aria-current"); });
  }
  if (links.length) { addEventListener("scroll", function () { if (!tick) tick = requestAnimationFrame(here); }, { passive: true }); here(); }
})();
