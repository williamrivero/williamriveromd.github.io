/* My Kidney Journey: ticks, "more about you" answers, own questions and the printed visit sheet.
   Everything is kept in this browser (localStorage rcm-journey) and is never sent anywhere. */
(function () {
  "use strict";
  var KEY = "rcm-journey", doc = document, page = doc.body.getAttribute("data-journey");
  var all = {};
  try { all = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) {}
  if (!all.p || typeof all.p !== "object") all = { v: 1, p: {} };
  function $$(s, r) { return Array.prototype.slice.call((r || doc).querySelectorAll(s)); }
  function $(s, r) { return (r || doc).querySelector(s); }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(all)); } catch (e) {} }
  function el(tag, cls, text) { var n = doc.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }

  /* The map: choosing a place shows "you are here" and the roads that may come next. A second tap opens the pathway. */
  if (page === "hub") {
    var map = $(".kj-map"), panel = $("[data-here]"), places = $$("a[data-key]", map), picked = null;
    function used(k) { var s = all.p[k]; return s && ["prep", "ask", "own", "more"].some(function (n) { return (s[n] || []).length; }) ? s : null; }
    function pick(a) {
      var k = a.getAttribute("data-key"), next = a.getAttribute("data-next").split("|").map(function (t) { return t.split("~"); });
      var lights = a.getAttribute("data-lights").split(" "), mine = used(k), n = mine ? (mine.prep || []).length : 0;
      picked = a;
      places.forEach(function (p) { p.setAttribute("aria-pressed", p === a); });
      $$("li", map).forEach(function (li) {
        var id = li.getAttribute("data-mark") || ($("a[data-key]", li) || a).getAttribute("data-key");
        li.classList.toggle("is-here", li.contains(a));
        li.classList.toggle("is-next", next.some(function (t) { return t[0] === id; }));
      });
      $$("[data-lit]", map).forEach(function (r) { r.classList.toggle("is-on", lights.indexOf(r.getAttribute("data-lit")) >= 0); });
      var here = el("div"), go = el("a", "kj-go", "Open this pathway"), then = el("div"), ul = el("ul");
      go.href = a.getAttribute("href");
      here.append(el("p", "kj-tag", "You are here"), el("b", "", $("b", a).textContent), el("p", "", n ? n + (n === 1 ? " thing" : " things") + " prepared so far" : a.getAttribute("data-line")));
      next.forEach(function (t) { var li = el("li"), l = el("a", "", t[1]); l.href = t[2]; li.appendChild(l); ul.appendChild(li); });
      then.append(el("p", "kj-tag", "What may come next"), ul);
      panel.textContent = ""; panel.append(here, go, then); panel.hidden = false;
    }
    places.forEach(function (a) {
      a.setAttribute("role", "button"); a.setAttribute("aria-pressed", "false");
      a.addEventListener("click", function (e) {
        if (e.metaKey || e.ctrlKey || e.shiftKey || a === picked) return;
        e.preventDefault(); pick(a);
        (getComputedStyle(panel).position === "sticky" ? a.parentNode : panel).scrollIntoView({ block: "nearest", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
      });
      a.addEventListener("keydown", function (e) { if (e.key === " ") { e.preventDefault(); a.click(); } });
    });
    var last = used(all.last) && $('a[data-key="' + all.last + '"]', map);
    if (last) {
      var c = $("[data-continue]"), l = el("a", "", $("b", last).textContent);
      l.href = last.getAttribute("href");
      c.append("Pick up where you left off: ", l); c.hidden = false;
      pick(last);
    }
    return;
  }

  var s = all.p[page] || {};
  ["more", "prep", "ask", "own"].forEach(function (k) { if (!Array.isArray(s[k])) s[k] = []; });
  function commit() { all.p[page] = s; all.last = page; save(); }
  function toggle(list, id, on) { var i = list.indexOf(id); if (on && i < 0) list.push(id); if (!on && i >= 0) list.splice(i, 1); }
  function shown(sel) { return $$(sel).filter(function (n) { var li = n.closest("[data-when]"); return !li || li.classList.contains("is-on"); }); }

  function counts() {
    var p = shown("[data-prep]"), done = p.filter(function (n) { return n.checked; }).length, q = shown("[data-ask]").filter(function (n) { return n.checked; }).length;
    $('[data-count="prepare"]').textContent = done + " of " + p.length + " done";
    $('[data-count="ask"]').textContent = q ? q + " chosen" : "";
  }
  function reveal(say) {
    var added = 0;
    $$("main [data-when]").forEach(function (n) { var on = s.more.indexOf(n.getAttribute("data-when")) >= 0; n.classList.toggle("is-on", on); if (on) added++; });
    $("[data-said]").textContent = s.more.length ? added + " items added below and marked “For you.”" : "";
    counts();
  }
  function ownRow(text) {
    var li = el("li"), box = el("input"), d = el("div"), lab = el("label", "", text), id = "own-" + Math.random().toString(36).slice(2, 8), rm = el("button", "kj-text", "Remove");
    box.type = "checkbox"; box.id = id; box.checked = true; box.setAttribute("data-ask", "own"); lab.htmlFor = id; rm.type = "button";
    rm.setAttribute("aria-label", "Remove: " + text);
    box.addEventListener("change", counts);
    rm.addEventListener("click", function () { s.own.splice(s.own.indexOf(text), 1); li.remove(); commit(); counts(); $("#own-q").focus(); });
    d.appendChild(lab); li.append(box, d, rm); $("[data-asks]").appendChild(li);
  }

  $$("[data-more]").forEach(function (c) {
    var k = c.getAttribute("data-more"); c.checked = s.more.indexOf(k) >= 0;
    c.addEventListener("change", function () { toggle(s.more, k, c.checked); commit(); reveal(); });
  });
  [["prep", "data-prep"], ["ask", "data-ask"]].forEach(function (t) {
    $$("[" + t[1] + "]").forEach(function (c) {
      var id = c.getAttribute(t[1]); c.checked = s[t[0]].indexOf(id) >= 0;
      c.addEventListener("change", function () { toggle(s[t[0]], id, c.checked); commit(); counts(); });
    });
  });
  s.own.forEach(ownRow);
  reveal();

  $("[data-own]").addEventListener("submit", function (e) {
    e.preventDefault();
    var i = $("#own-q"), v = i.value.trim();
    if (v && s.own.indexOf(v) < 0) { s.own.push(v); ownRow(v); commit(); counts(); }
    i.value = ""; i.focus();
  });
  $("[data-clear]").addEventListener("click", function () {
    delete all.p[page]; if (all.last === page) delete all.last;
    if (Object.keys(all.p).length) save(); else try { localStorage.removeItem(KEY); } catch (e) {}
    s = { more: [], prep: [], ask: [], own: [] };
    $$("main input[type=checkbox]").forEach(function (c) { c.checked = false; });
    $$('[data-ask="own"]').forEach(function (c) { c.closest("li").remove(); });
    reveal(); $("[data-said]").textContent = "Your answers were cleared."; window.scrollTo(0, 0);
  });

  /* The visit sheet: chosen questions with room to write (all of them if none is chosen), the list, the warning signs. */
  function label(c) { return $("label", c.closest("li")).textContent; }
  function sheet() {
    var out = $("#kj-print"), qs = shown("[data-ask]"), picked = qs.filter(function (c) { return c.checked; });
    out.textContent = "";
    out.append(el("h1", "", "My visit sheet"), el("p", "", $("main h1").textContent));
    var hd = el("div", "hd"); ["Name", "Date of visit", "Doctor or clinic"].forEach(function (t) { hd.appendChild(el("span", "", t)); }); out.appendChild(hd);
    var q = el("ol", "q"); (picked.length ? picked : qs).forEach(function (c, i) { q.appendChild(el("li", "", i + 1 + ". " + label(c))); });
    out.append(el("h2", "", "My questions"), q);
    var t = el("ul", "t"); shown("[data-prep]").forEach(function (c) { t.appendChild(el("li", c.checked ? "on" : "", label(c))); });
    out.append(el("h2", "", "My list"), t);
    var w = el("div", "w"); $$(".kj-urgent > *").forEach(function (n) { w.appendChild(n.tagName === "H2" ? el("p", "", "WHEN NOT TO WAIT") : n.tagName === "UL" ? el("p", "", $$("li", n).map(function (l) { return l.textContent; }).join(". ") + ".") : el("p", "", n.textContent)); });
    out.append(w, el("p", "f", "renalcarematters.com" + location.pathname.replace(/\.html$/, "") + " · For preparing your visit. It does not replace advice from your doctor."));
  }
  addEventListener("beforeprint", sheet);
  $$("[data-print]").forEach(function (b) { b.addEventListener("click", function () { sheet(); print(); }); });

  /* Fill the stop you are reading. */
  var links = $$(".kj-rail a"), stops = links.map(function (a) { return $(a.getAttribute("href")); }), tick = 0;
  function here() {
    tick = 0; var at = 0;
    stops.forEach(function (n, i) { if (n.getBoundingClientRect().top < innerHeight * 0.4) at = i; });
    links.forEach(function (a, i) { a.classList.toggle("is-here", i <= at); if (i === at) a.setAttribute("aria-current", "step"); else a.removeAttribute("aria-current"); });
  }
  addEventListener("scroll", function () { if (!tick) tick = requestAnimationFrame(here); }, { passive: true });
  here();
})();
