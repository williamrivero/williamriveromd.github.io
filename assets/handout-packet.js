/* Patient education packet builder, /downloads/packet (Dec 23 2026, William: "Let clinicians assemble multiple handouts into
   one printable, shareable PDF"). Edit this file, then run tools/handouts/build_handouts_index.py (it writes the
   fingerprinted handout-packet.<hash>.js; the page itself comes from tools/handouts/packet_page.py).

   - Pick handouts, choose English or Taglish, choose pages, set the order, add a cover page, then Save PDF, Print, Print
     booklet or Share. The PDF is put together in the browser with pdf-lib; nothing is uploaded.
   - The handout pages are copied unchanged (CC BY-NC-ND). Fillable boxes are flattened, so they print as blank boxes to
     write in; to type into a handout first, use Prepare & print.
   - Link: ?h=<slug>[:pages],<slug>...  ("rcm-" is dropped from slugs to keep the link and its QR code short). It holds the
     handout names and pages only, never what was typed on the cover.
   - Storage: localStorage rcm-packet = [{s: slug, p: "1-4, 6"}] (handouts only; also written by the "Add to packet" buttons
     on /downloads/). The patient's name, date and message are never stored. The clinic and clinician are filled in from
     wgmr-ms-clinician when the clinician chose "Remember" in Prepare & print or the Med Scheduler; this page only reads it.
   - One patient at a time (Dec 31 2026, William: "Clear the packet" left the last patient's cover for the next PDF): whenever
     the list becomes empty, forget() resets the cover to a fresh page's, here and in every other open builder tab
     (localStorage rcm-packet-cleared holds only a random stamp). Any change also withdraws a finished PDF waiting on "Share now"
     and drops one still being made (rev). What is typed on the cover is printed on the cover and used nowhere else: PDF
     properties, booklet and share text always say NAME. Test: tools/handouts/test_packet_privacy.cjs.
   - window.__pk is a test hook, never used by the page. */
(function () {
  "use strict";
  var CFG = JSON.parse(document.getElementById("pk-config").textContent), ALL = CFG.handouts, KEY = "rcm-packet", CLEARED = "rcm-packet-cleared", NAME = "Your kidney care packet";
  var SITE = "https://renalcarematters.com", A4 = [595.28, 841.89], MAX = CFG.max;
  var BY = {};                                     // slug -> {h: handout, v: its English or Taglish version}
  ALL.forEach(function (h) { BY[h.s] = { h: h, v: h }; if (h.tl) BY[h.tl.s] = { h: h, v: h.tl }; });
  // Same clinics, codes and logo files as Prepare & print (assets/handout-prepare.js): add a clinic in both.
  var CLINICS = [
    { id: "sjbdc", name: "St. John Biocare & Dialysis Center", logo: "/images/sjbdc-logo.webp",
      keys: ["sjbdc", "stjohnbiocaredialysiscenter", "stjohnbiocareanddialysiscenter", "stjohnbiocare", "sjbdcfoundation"] },
    { id: "sjrc", name: "St. Josef Renal Care", logo: "/images/sjrc-logo.webp",
      keys: ["sjrc", "stjosefrenalcare", "stjosefrenalcarefoundation", "sjrcf"] },
    { id: "fdmmc", name: "Fe Del Mundo Medical Center", logo: "/images/fdmmc-logo.webp",
      keys: ["fdmmc", "fedelmundo", "fedelmundomedicalcenter", "fedelmundomc", "fdmmcmanila"] },
    { id: "rcuona", name: "Renal Care Unit, ONA \u2013 RLMMC", logo: "/images/rcuona-logo.webp",
      keys: ["rcuona", "onarcu", "rcu", "renalcareunitona", "renalcareunitonarlmmc", "renalcareunit", "rcuonarlmmc"] }
  ];
  function clinicKey(v) { return String(v || "").toLowerCase().replace(/&/g, "and").replace(/[^a-z0-9]/g, ""); }
  function clinicFor(v) {
    var k = clinicKey(v); if (!k) return null;
    return CLINICS.filter(function (c) { return c.keys.indexOf(k) >= 0 || clinicKey(c.name) === k; })[0] || null;
  }

  function $(s, r) { return (r || document).querySelector(s); }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }
  function ic(d) { return '<svg viewBox="0 0 24 24" aria-hidden="true">' + d + "</svg>"; }
  var PLUS = ic('<path d="M12 5v14M5 12h14"/>'), CHECK = ic('<path d="M5 12.5l4.5 4.5L19 7.5"/>'), UP = ic('<path d="M6 15l6-6 6 6"/>'),
    DOWN = ic('<path d="M6 9l6 6 6-6"/>'), X = ic('<path d="M6 6l12 12M18 6L6 18"/>');

  /* ------------------------------------------------------------------ the packet */
  var items = [], opened = false;                  // opened: showing a packet from a link, not yet changed
  function clean(list) {
    var seen = {}, out = [];
    list.forEach(function (it) {
      var s = it && String(it.s || ""), b = BY[s] || BY["rcm-" + s];
      if (!b || seen[b.h.s] || out.length >= MAX) return;
      seen[b.h.s] = 1; out.push({ s: b.v.s, p: String(it.p || "").slice(0, 60) });
    });
    return out;
  }
  function fromUrl() {
    var h = new URLSearchParams(location.search).get("h");
    return h ? clean(h.split(",").map(function (t) { var a = t.split(":"); return { s: a[0].trim(), p: (a[1] || "").replace(/\./g, ", ") }; })) : null;
  }
  function load() { try { return clean(JSON.parse(localStorage.getItem(KEY) || "[]")); } catch (e) { return []; } }
  function save() {
    try { if (items.length) localStorage.setItem(KEY, JSON.stringify(items)); else localStorage.removeItem(KEY); } catch (e) { /* private mode */ }
    if (opened) { opened = false; history.replaceState(null, "", location.pathname); $("#pk-shared").hidden = true; }
  }
  function link() {
    return SITE + "/downloads/packet?h=" + items.map(function (it) {
      var r = pick(it); return it.s.replace(/^rcm-/, "") + (r.all || r.bad ? "" : ":" + ranges(r.idx).replace(/, /g, "."));
    }).join(",");
  }
  /* "1-4, 6" -> page indexes. Empty = every page. */
  function pick(it) {
    var n = BY[it.s].v.n, idx = [], bad = false, t = it.p.trim();
    if (!t) { for (var i = 0; i < n; i++) idx.push(i); return { idx: idx, all: true }; }
    t.replace(/[\u2013\u2014]/g, "-").split(/[,;]+/).forEach(function (part) {
      part = part.trim(); if (!part) return;
      var m = /^(\d{1,3})(?:\s*-\s*(\d{1,3}))?$/.exec(part), a = m && +m[1], b = m && (m[2] ? +m[2] : a);
      if (!m || a < 1 || b < a || b > n) { bad = true; return; }
      for (var k = a - 1; k < b; k++) if (idx.indexOf(k) < 0) idx.push(k);
    });
    idx.sort(function (x, y) { return x - y; });
    return { idx: idx, bad: bad || !idx.length, all: !bad && idx.length === n };
  }
  function ranges(idx) {
    var out = [], a, i;
    for (i = 0; i < idx.length; i++) { a = i; while (i + 1 < idx.length && idx[i + 1] === idx[i] + 1) i++; out.push(a === i ? idx[a] + 1 : (idx[a] + 1) + "-" + (idx[i] + 1)); }
    return out.join(", ");
  }
  function has(h) { return items.some(function (it) { return BY[it.s].h === h; }); }

  /* ------------------------------------------------------------------ library */
  var q = $("#pk-q"), cat = $("#pk-cat"), libEl = $("#pk-lib"), FIRST = 12, showAll = false;
  function drawLib() {
    var words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
    var hits = ALL.filter(function (h) { return (!cat.value || h.c === cat.value) && words.every(function (w) { return h.q.indexOf(w) >= 0; }); });
    var rows = showAll ? hits : hits.slice(0, FIRST);
    libEl.innerHTML = rows.map(function (h) {
      var on = has(h);
      return '<li class="pk-h' + (on ? " on" : "") + '"><img src="' + esc(h.i) + '" alt="" width="60" height="84" loading="lazy" decoding="async">' +
        '<div><a href="' + esc(h.u) + '" target="_blank" rel="noopener">' + esc(h.t) + '</a><p>' + esc(h.d) + '</p><small>' + plural(h.n, "page") +
        (h.tl ? " · English or Taglish" : "") + '</small></div><button type="button" class="pk-add" data-add="' + esc(h.s) + '" aria-pressed="' + on +
        '" aria-label="' + (on ? "Remove " : "Add ") + esc(h.t) + '">' + (on ? CHECK + "<span>Added</span>" : PLUS + "<span>Add</span>") + "</button></li>";
    }).join("");
    $("#pk-hits").textContent = hits.length ? plural(hits.length, "handout") : "No handout matches. Try another word or category.";
    var more = $("#pk-more"); more.hidden = rows.length === hits.length; more.textContent = "Show all " + hits.length;
  }
  function toggle(slug) {
    var b = BY[slug]; if (!b) return;
    if (has(b.h)) items = items.filter(function (it) { return BY[it.s].h !== b.h; });
    else if (items.length >= MAX) { status("A packet holds up to " + MAX + " handouts. Remove one to add another.", true); return; }
    else items.push({ s: slug, p: "" });
    changed(); say((has(b.h) ? "Added: " : "Removed: ") + b.v.t);
  }
  libEl.addEventListener("click", function (e) {
    var b = e.target.closest("[data-add]"); if (!b) return;
    var s = b.getAttribute("data-add"); toggle(s);
    var again = libEl.querySelector('[data-add="' + s + '"]'); if (again) again.focus({ preventScroll: true });
  });
  var qt; q.addEventListener("input", function () { clearTimeout(qt); qt = setTimeout(function () { showAll = false; drawLib(); }, 120); });
  cat.addEventListener("change", function () { showAll = false; drawLib(); });
  $("#pk-more").addEventListener("click", function () { showAll = true; drawLib(); var n = libEl.querySelectorAll(".pk-add")[FIRST]; if (n) n.focus({ preventScroll: true }); });
  $("#pk-find").addEventListener("submit", function (e) { e.preventDefault(); showAll = false; drawLib(); });

  /* ------------------------------------------------------------------ packet list */
  var listEl = $("#pk-list");
  function drawList() {
    listEl.innerHTML = items.map(function (it, i) {
      var b = BY[it.s], h = b.h, v = b.v, r = pick(it);
      return '<li data-i="' + i + '"><span class="pk-no" aria-hidden="true">' + (i + 1) + '</span><div class="pk-it"><b>' + esc(v.t) + "</b>" +
        '<div class="pk-opt">' + (h.tl ? '<span class="pk-lang" role="group" aria-label="Language of ' + esc(v.t) + '"><button type="button" data-lang="en" aria-pressed="' + (v === h) +
          '">English</button><button type="button" data-lang="tl" aria-pressed="' + (v !== h) + '">Taglish</button></span>' : "") +
        '<label class="pk-pp">Pages <input type="text" inputmode="text" autocomplete="off" maxlength="60" placeholder="All ' + v.n + '" value="' + esc(it.p) +
        '" aria-label="Pages of ' + esc(v.t) + ' to include, for example 1-4, 6. Leave empty for all ' + v.n + '"' + (r.bad ? ' aria-invalid="true"' : "") + "></label></div>" +
        '<p class="pk-bad"' + (r.bad ? "" : " hidden") + '>Use page numbers from 1 to ' + v.n + ", like 1-4, 6.</p></div>" +
        '<div class="pk-mv"><button type="button" data-mv="-1" aria-label="Move ' + esc(v.t) + ' up"' + (i ? "" : " disabled") + ">" + UP + "</button>" +
        '<button type="button" data-mv="1" aria-label="Move ' + esc(v.t) + ' down"' + (i < items.length - 1 ? "" : " disabled") + ">" + DOWN + "</button>" +
        '<button type="button" data-rm aria-label="Remove ' + esc(v.t) + '">' + X + "</button></div></li>";
    }).join("");
  }
  listEl.addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    var i = +b.closest("li").getAttribute("data-i"), it = items[i], f;
    if (b.hasAttribute("data-mv")) {
      var d = +b.getAttribute("data-mv"), j = i + d; items.splice(i, 1); items.splice(j, 0, it); changed();
      f = listEl.children[j].querySelector('[data-mv="' + d + '"]'); if (f.disabled) f = listEl.children[j].querySelector('[data-mv="' + -d + '"]');
      if (f) f.focus({ preventScroll: true });
      say(BY[it.s].v.t + " is now number " + (j + 1));
    } else if (b.hasAttribute("data-rm")) {
      items.splice(i, 1); changed(); f = listEl.children[Math.min(i, items.length - 1)]; (f ? f.querySelector("[data-rm]") : q).focus({ preventScroll: true });
      say("Removed: " + BY[it.s].v.t);
    } else {
      var h = BY[it.s].h, lang = b.getAttribute("data-lang"), nv = lang === "tl" ? h.tl : h;
      if (nv.s === it.s) return;
      if (nv.n !== BY[it.s].v.n) it.p = "";           // the page numbers would not match
      it.s = nv.s; changed(); listEl.children[i].querySelector('[data-lang="' + lang + '"]').focus({ preventScroll: true });
    }
  });
  listEl.addEventListener("input", function (e) {
    if (e.target.tagName !== "INPUT") return;
    var li = e.target.closest("li"), it = items[+li.getAttribute("data-i")]; it.p = e.target.value;
    var bad = !!pick(it).bad; $(".pk-bad", li).hidden = !bad;
    if (bad) e.target.setAttribute("aria-invalid", "true"); else e.target.removeAttribute("aria-invalid");
    save(); touch(); summary();
  });
  $("#pk-clear").addEventListener("click", function () { items = []; changed(); say("Packet and cover details cleared"); q.focus({ preventScroll: true }); });

  /* ------------------------------------------------------------------ summary */
  var statusEl = $("#pk-status"), sayEl = $("#pk-say");
  function status(t, err) { statusEl.textContent = t || ""; statusEl.classList.toggle("err", !!err); }
  function say(t) { sayEl.textContent = t; }
  function cover() { return $("#pk-cover").checked; }
  function sheets() { return $("#pk-sheet").checked; }
  function bad() { return items.some(function (it) { return pick(it).bad; }); }
  function count(duplex) {                          // pages of the finished PDF, blank backs included
    var n = cover() ? 1 : 0; if (n && duplex) n = 2;
    items.forEach(function (it, i) { var k = pick(it).idx.length; n += k; if (duplex && k % 2 && i < items.length - 1) n++; });
    return n;
  }
  function mb() { return items.reduce(function (a, it) { return a + BY[it.s].v.b; }, 0) / 1048576; }
  function summary() {
    var n = items.length, b = bad(), size = mb();
    $("#pk-n").textContent = n; $("#pk-jump-n").textContent = plural(n, "handout");
    $("#pk-jump").hidden = !n; $("#pk-empty").hidden = !!n; $("#pk-full").hidden = !n;
    if (!n) return;
    var p = count(sheets());
    $("#pk-sum").textContent = plural(n, "handout") + ", " + plural(p, "page") + (sheets() ? " with blank backs" : "") + ", up to " + (size < 10 ? size.toFixed(1) : Math.round(size)) + " MB";
    $("#pk-big").hidden = size < 24;
    ["#pk-save", "#pk-print", "#pk-book", "#pk-file", "#pk-link"].forEach(function (s) { $(s).disabled = b || busyNow; });
    var L = $("#pk-link"); L.setAttribute("data-share-url", link()); L.setAttribute("data-share-title", NAME);
    L.setAttribute("data-share-text", "Free handouts from Renal Care Matters: " + items.map(function (it) { return BY[it.s].v.t; }).join("; "));
  }
  function redraw() { drawList(); drawLib(); summary(); }
  function changed() { save(); touch(); status(""); if (!items.length) { forget(); stampCleared(); } redraw(); }

  /* ------------------------------------------------------------------ one patient at a time */
  var rev = 0, seen = stamp();                     // rev: goes up with every change, so a PDF made before it is never handed out
  function stamp() { try { return localStorage.getItem(CLEARED); } catch (e) { return null; } }
  function stampCleared() { seen = Date.now() + "-" + Math.random().toString(36).slice(2, 8); try { localStorage.setItem(CLEARED, seen); } catch (e) { /* private mode */ } }
  function touch() { rev++; var b = $("#pk-ready"); b.hidden = true; b.onclick = null; }
  function forget() {                               // the cover as on a fresh page, and nothing left that was made from the old one
    touch();
    $("#pk-title").value = $("#pk-name").value = $("#pk-msg").value = ""; today(); sender();
    $("#pk-cover").checked = true; $("#pk-fields").hidden = false;
    var fr = $("#pk-frame"), dlg = $("#hb-dlg"), pop = $(".hs-pop"); if (fr) fr.remove(); if (dlg && dlg.open) dlg.close(); if (pop) pop.remove();
  }
  function sync() {                                 // another tab changed or cleared the packet
    var was = seen, wiped; seen = stamp(); wiped = seen !== was;
    if (!opened) { items = load(); touch(); }
    if (wiped || !items.length) forget();
    redraw();
    if (wiped) { status("The packet was cleared in another tab, so the cover details here were cleared too."); say(statusEl.textContent); }
  }

  /* ------------------------------------------------------------------ cover fields */
  var clin = $("#pk-clinic");
  function sender() {                               // the clinic and clinician remembered on this device, else blank
    clin.value = $("#pk-clin").value = "";
    try {
      var c0 = JSON.parse(localStorage.getItem("wgmr-ms-clinician") || "null");
      if (c0 && c0.version === 1) { if (typeof c0.clinic === "string") clin.value = c0.clinic.slice(0, 160); if (typeof c0.clinician === "string") $("#pk-clin").value = c0.clinician.slice(0, 160); }
    } catch (e) { /* nothing saved */ }
    clinicNote();
  }
  function clinicNote() { var c = clinicFor(clin.value); $("#pk-clinic-n").textContent = c ? "Prints as " + c.name + ", with its logo." : ""; }
  clin.addEventListener("input", clinicNote); sender();
  function today() { var d = new Date(); $("#pk-date").value = d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  today();
  // the phone jump bar steps aside once the packet itself is on screen
  if (window.IntersectionObserver) new IntersectionObserver(function (es) { $("#pk-jump").toggleAttribute("data-off", es[es.length - 1].isIntersecting); }, { rootMargin: "-120px 0px -25% 0px" }).observe($("#pk-panel"));
  function fmtDate(iso) {
    var p = String(iso || "").split("-"); if (p.length !== 3) return "";
    return "January February March April May June July August September October November December".split(" ")[+p[1] - 1] + " " + (+p[2]) + ", " + p[0];
  }
  $("#pk-cover").addEventListener("change", function () { $("#pk-fields").hidden = !cover(); touch(); summary(); });
  $("#pk-sheet").addEventListener("change", function () { touch(); summary(); });
  $("#pk-fields").addEventListener("input", touch);

  /* ------------------------------------------------------------------ making the PDF */
  function script(src) { return new Promise(function (ok, no) { var s = document.createElement("script"); s.src = src; s.onload = ok; s.onerror = function () { no(new Error("a page script did not load")); }; document.head.appendChild(s); }); }
  var libP = null, cache = {};
  function lib() {
    if (window.PDFLib) return Promise.resolve(window.PDFLib);
    return libP || (libP = script(CFG.pdflib).then(function () { return window.PDFLib; }, function (e) { libP = null; throw e; }));
  }
  function bytes(v) {
    return cache[v.s] || (cache[v.s] = fetch(v.f).then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.arrayBuffer(); })
      .catch(function (e) { delete cache[v.s]; throw new Error("“" + v.t + "” could not be loaded (" + (e.message || e) + ")"); }));
  }
  function image(src, max) {                       // any image -> PNG bytes, transparent edges trimmed
    return new Promise(function (ok) {
      var im = new Image();
      im.onerror = function () { ok(null); };
      im.onload = function () {
        try {
          var W = im.naturalWidth, H = im.naturalHeight, cv = document.createElement("canvas"); cv.width = W; cv.height = H;
          var cx = cv.getContext("2d"); cx.drawImage(im, 0, 0);
          var d = cx.getImageData(0, 0, W, H).data, x0 = W, y0 = H, x1 = -1, y1 = -1, x, y;
          for (y = 0; y < H; y++) for (x = 0; x < W; x++) if (d[(y * W + x) * 4 + 3] > 24) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
          if (x1 < 0) { x0 = y0 = 0; x1 = W - 1; y1 = H - 1; }
          var w = x1 - x0 + 1, h = y1 - y0 + 1, k = Math.min(1, max / Math.max(w, h)), o = document.createElement("canvas");
          o.width = Math.round(w * k); o.height = Math.round(h * k);
          var ox = o.getContext("2d"); ox.imageSmoothingQuality = "high"; ox.drawImage(cv, x0, y0, w, h, 0, 0, o.width, o.height);
          ok(o.toDataURL("image/png"));
        } catch (e) { ok(null); }
      };
      im.src = src;
    });
  }
  function safe(font, s) {
    s = String(s || "").replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').replace(/₱/g, "PHP ").replace(/\r/g, "").replace(/\t/g, " ");
    var out = "", i, ch;
    for (i = 0; i < s.length; i++) { ch = s[i]; if (ch === "\n") { out += ch; continue; } try { font.encodeText(ch); out += ch; } catch (e) { out += "?"; } }
    return out;
  }
  function wrap(font, text, size, maxW) {
    var lines = [];
    function wide(t) { return font.widthOfTextAtSize(t, size) > maxW; }
    text.split("\n").forEach(function (para) {
      var line = "";
      para.split(/ +/).forEach(function (w) {
        if (line && !wide(line + " " + w)) { line += " " + w; return; }
        if (line) lines.push(line);
        while (wide(w)) { var n = w.length - 1; while (n > 1 && wide(w.slice(0, n))) n--; lines.push(w.slice(0, n)); w = w.slice(n); }
        line = w;
      });
      lines.push(line);
    });
    return lines;
  }

  function drawCover(L, doc, F, art) {
    var W = A4[0], H = A4[1], m = 48, pg = doc.addPage(A4), y, links = [];
    var navy = L.rgb(0.027, 0.106, 0.259), teal = L.rgb(0, 0.549, 0.51), ink = L.rgb(0.12, 0.16, 0.22), gray = L.rgb(0.33, 0.38, 0.45), rule = L.rgb(0.78, 0.81, 0.86);
    function t(s, x, yy, size, f, c) { pg.drawText(s, { x: x, y: yy, size: size, font: f || F.r, color: c || ink }); }
    function line(x0, x1, yy, w, c) { pg.drawLine({ start: { x: x0, y: yy }, end: { x: x1, y: yy }, thickness: w, color: c }); }
    pg.drawRectangle({ x: 0, y: H - 8, width: W, height: 8, color: navy });
    if (art.logo) { var lw = 150, lh = lw * art.logo.height / art.logo.width; pg.drawImage(art.logo, { x: m, y: H - 34 - lh, width: lw, height: lh }); }
    if (art.clinic) { var sh = 62, sw = Math.min(150, sh * art.clinic.width / art.clinic.height); sh = sw * art.clinic.height / art.clinic.width; pg.drawImage(art.clinic, { x: W - m - sw, y: H - 26 - sh, width: sw, height: sh }); }
    y = H - 124;
    wrap(F.b, safe(F.b, $("#pk-title").value.trim() || NAME), 25, W - 2 * m).slice(0, 2).forEach(function (s) { t(s, m, y, 25, F.b, navy); y -= 30; });
    y -= 4;
    var cl = clinicFor(clin.value), half = (W - 2 * m) / 2;
    function field(label, val, x, w) {
      t(label, x, y, 8.5, F.b, gray);
      var s = safe(F.r, val).replace(/\n/g, " "), z = 12; while (z > 8 && F.r.widthOfTextAtSize(s, z) > w - 14) z -= 0.5;
      if (s) t(wrap(F.r, s, z, w - 14)[0], x, y - 17, z);
      line(x, x + w - 12, y - 22, 0.7, rule);
    }
    field("FOR", $("#pk-name").value.trim(), m, half * 1.25); field("DATE", fmtDate($("#pk-date").value), m + half * 1.25, half * 0.75 + 12); y -= 42;
    field("CLINIC", cl ? cl.name : clin.value.trim(), m, half * 1.25); field("FROM", $("#pk-clin").value.trim(), m + half * 1.25, half * 0.75 + 12); y -= 50;

    t("In this packet", m, y, 14, F.b, teal); y -= 21;
    items.forEach(function (it, i) {
      var r = pick(it), v = BY[it.s].v, info = r.all ? plural(v.n, "page") : "page" + (r.idx.length > 1 ? "s " : " ") + ranges(r.idx);
      if (info.length > 26) info = plural(r.idx.length, "page");
      var iw = F.r.widthOfTextAtSize(info, 9.5), ls = wrap(F.r, safe(F.r, v.t), 11.5, W - 2 * m - 26 - iw - 14).slice(0, 2), top = y + 11;
      t(String(i + 1), m, y, 11.5, F.b, navy); t(info, W - m - iw, y, 9.5, F.r, gray);
      ls.forEach(function (s, k) { t(s, m + 22, y - k * 14, 11.5); }); y -= (ls.length - 1) * 14 + 7;
      line(m, W - m, y, 0.4, rule); links.push({ page: pg, rect: [m, y, W - m, top] }); y -= 15;
    });

    // QR code, bottom right; the message fills what is left and runs on to a second page if it has to
    var qs = 0, floor = 74;
    if (art.qr) {
      var n = art.qr.getModuleCount(); qs = n > 65 ? 104 : 86;
      var u = qs / n, qx = W - m - qs, qy = 88, a, b, e;
      for (a = 0; a < n; a++) for (b = 0; b < n; b++) if (art.qr.isDark(a, b)) { e = b; while (e + 1 < n && art.qr.isDark(a, e + 1)) e++; pg.drawRectangle({ x: qx + b * u, y: qy + (n - 1 - a) * u, width: (e - b + 1) * u, height: u * 1.02, color: navy }); b = e; }
      t("Scan to open this packet", W - m - F.r.widthOfTextAtSize("Scan to open this packet", 8), 76, 8, F.r, gray);
    }
    function foot() {
      line(m, W - m, 62, 0.5, rule);
      t("Education, not personal medical advice. Follow the plan your care team agreed with you.", m, 48, 8.5, F.r, gray);
      t("© renalcarematters.com", W - m - F.b.widthOfTextAtSize("© renalcarematters.com", 8.5), 48, 8.5, F.b, gray);
    }
    foot(); y -= 10;
    var msg = safe(F.r, $("#pk-msg").value.trim()), tw = W - 2 * m - (qs ? qs + 24 : 0);
    if (y < floor + 60 && msg) { pg = doc.addPage(A4); foot(); y = H - 70; tw = W - 2 * m; }
    if (y >= floor + 40) {
      t(msg ? "From your care team" : "Notes and questions for my next visit", m, y, 14, F.b, teal); y -= 20;
      if (msg) wrap(F.r, msg, 11.5, tw).forEach(function (s) {
        if (y < floor) { pg = doc.addPage(A4); foot(); y = H - 70; }
        t(s, m, y, 11.5); y -= 16;
      });
      else for (y -= 6; y > floor + 4; y -= 24) line(m, m + tw, y, 0.6, rule);
    }
    return links;
  }

  /* Bookmarks (one per handout) and tappable lines on the cover, so the PDF is easy to move around on a phone. */
  function navigate(L, doc, marks, links) {
    var c = doc.context, N = L.PDFName, root = c.nextRef(), refs = marks.map(function () { return c.nextRef(); }), pg = doc.getPages();
    function dest(i) { return c.obj([pg[i].ref, N.of("XYZ"), null, pg[i].getHeight(), null]); }
    marks.forEach(function (k, i) {
      var d = { Title: L.PDFHexString.fromText(k.t), Parent: root, Dest: dest(k.at) };
      if (i) d.Prev = refs[i - 1]; if (i < marks.length - 1) d.Next = refs[i + 1];
      c.assign(refs[i], c.obj(d));
    });
    c.assign(root, c.obj({ Type: "Outlines", First: refs[0], Last: refs[refs.length - 1], Count: marks.length }));
    doc.catalog.set(N.of("Outlines"), root);
    links.forEach(function (l, i) {
      l.page.node.addAnnot(c.register(c.obj({ Type: "Annot", Subtype: "Link", Rect: l.rect, Border: [0, 0, 0], Dest: dest(marks[marks.length - links.length + i].at) })));
    });
  }

  function build(o) {                                 // o.duplex: every handout starts on the front of a sheet
    var duplex = o && o.duplex, list = items.map(function (it) { return { v: BY[it.s].v, idx: pick(it).idx }; }), cl = clinicFor(clin.value);
    list.forEach(function (x) { bytes(x.v).catch(function () { /* reported below */ }); });
    var needs = cover() ? [image("/brand/logo-horizontal-light-transparent.png", 700), cl ? image(cl.logo, 360) : null,
      window.qrcode ? null : script(CFG.qr).catch(function () { /* the cover prints without a QR code */ })] : [];
    return Promise.all([lib()].concat(needs)).then(function (r) {
      var L = r[0];
      return L.PDFDocument.create().then(function (doc) {
        var marks = [], links = [], chain = Promise.resolve();
        function even() { if (duplex && doc.getPageCount() % 2) doc.addPage(A4); }
        if (cover()) chain = Promise.all([doc.embedFont(L.StandardFonts.Helvetica), doc.embedFont(L.StandardFonts.HelveticaBold), r[1] ? doc.embedPng(r[1]) : null, r[2] ? doc.embedPng(r[2]) : null]).then(function (f) {
          var code = null; if (window.qrcode) try { code = window.qrcode(0, "L"); code.addData(link()); code.make(); } catch (e) { code = null; }
          links = drawCover(L, doc, { r: f[0], b: f[1] }, { logo: f[2], clinic: f[3], qr: code }); marks.push({ t: "Cover", at: 0 });
        });
        list.forEach(function (x, i) {
          chain = chain.then(function () { if (o && o.step) o.step(i + 1, list.length); return bytes(x.v); })
            .then(function (b) { return L.PDFDocument.load(b, { ignoreEncryption: true, updateMetadata: false }); })
            .then(function (src) {
              try { src.getForm().flatten({ updateFieldAppearances: false }); } catch (e) { /* no form, or one pdf-lib cannot flatten: its boxes are copied as they are */ }
              return doc.copyPages(src, x.idx);
            })
            .then(function (ps) { even(); marks.push({ t: x.v.t, at: doc.getPageCount() }); ps.forEach(function (p) { doc.addPage(p); }); });
        });
        return chain.then(function () {
          navigate(L, doc, marks, links);
          doc.setTitle(NAME); doc.setAuthor("renalcarematters.com"); doc.setCreator("renalcarematters.com packet builder"); doc.setLanguage("en-PH");
          return doc.save();
        });
      });
    });
  }

  /* ------------------------------------------------------------------ output */
  var busyNow = false, isIOS = /iP(ad|hone|od)/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  function fname() { return "kidney-care-packet-" + new Date().toLocaleDateString("en-CA") + ".pdf"; }    // never the patient's name
  function busy(on) { busyNow = on; $("#pk-panel").setAttribute("aria-busy", String(on)); summary(); }
  function make(opts, then, fail) {
    if (busyNow || !items.length || bad()) return;
    touch(); status("Putting the packet together…"); busy(true);
    var at = rev;
    function stale() { if (at === rev) return false; if (fail) fail(); status(items.length ? "The packet changed while the PDF was being made. Try again." : "", true); return true; }
    build({ duplex: opts.duplex, step: function (i, n) { status("Adding handout " + i + " of " + n + "…"); } }).then(function (out) { busy(false); if (!stale()) then(out); }, function (e) {
      busy(false); if (stale()) return; if (fail) fail(); status("The packet could not be made: " + (e && e.message || e) + ". Check your connection and try again.", true);
    });
  }
  function url(out) { var u = URL.createObjectURL(new Blob([out], { type: "application/pdf" })); setTimeout(function () { URL.revokeObjectURL(u); }, 600000); return u; }
  $("#pk-save").addEventListener("click", function () {
    make({ duplex: sheets() }, function (out) {
      var a = document.createElement("a"); a.href = url(out); a.download = fname(); document.body.appendChild(a); a.click(); a.remove();
      status("Saved as " + a.download + " (" + (out.length / 1048576).toFixed(1) + " MB).");
    });
  });
  $("#pk-print").addEventListener("click", function () {
    if (busyNow) return;
    var win = isIOS ? window.open("", "_blank") : null;       // opened inside the tap, filled when the PDF is ready
    make({ duplex: sheets() }, function (out) {
      var u = url(out); status("Opening the print box. Choose A4 and Actual size (100%).");
      if (win) { win.location.href = u; return; }
      var fr = $("#pk-frame"); if (fr) fr.remove();
      fr = document.createElement("iframe"); fr.id = "pk-frame"; fr.title = "Print preview"; fr.style.cssText = "position:fixed;right:0;bottom:0;width:1px;height:1px;border:0;opacity:0";
      fr.onload = function () { setTimeout(function () { try { fr.contentWindow.focus(); fr.contentWindow.print(); } catch (e) { window.open(u, "_blank"); } }, 250); };
      fr.src = u; document.body.appendChild(fr);
    }, function () { if (win) win.close(); });
  });
  $("#pk-book").addEventListener("click", function () {
    if (!window.rcmBooklet) return;
    window.rcmBooklet.open({ title: NAME, slug: "kidney-care-packet", pages: count(false), opener: this, getBytes: function () { var at = rev; return build({}).then(function (out) { if (at !== rev) throw new Error("the packet changed"); return out; }); },
      note: "Made from your whole packet, in the order you chose." + (count(false) > 60 ? " This is a thick booklet: most staplers hold about 15 folded sheets (60 pages)." : "") });
  });
  var fileBtn = $("#pk-file"), canFile = false;
  try { canFile = !!(navigator.canShare && navigator.canShare({ files: [new File(["x"], "x.pdf", { type: "application/pdf" })] })); } catch (e) { /* no file sharing here */ }
  fileBtn.hidden = !canFile;
  fileBtn.addEventListener("click", function () {
    make({ duplex: false }, function (out) {
      var file = new File([out], fname(), { type: "application/pdf" }), at = rev;
      function go() {
        navigator.share({ files: [file], title: NAME }).then(function () { if (at === rev) { status("Shared."); touch(); } }, function (e) {
          if (at !== rev) return;
          if (e && e.name === "AbortError") { status(""); return; }
          if (e && e.name === "NotAllowedError") { wait(); return; }
          status("This device could not share the file. Use Save PDF instead.", true);
        });
      }
      function wait() { status("The PDF is ready."); var b = $("#pk-ready"); b.hidden = false; b.onclick = go; b.focus(); }
      if (navigator.userActivation && navigator.userActivation.isActive) go(); else wait();
    });
  });
  $("#pk-form").addEventListener("submit", function (e) { e.preventDefault(); });

  /* ------------------------------------------------------------------ start */
  var shared = fromUrl();
  if (shared && shared.length) { items = shared; opened = true; $("#pk-shared").hidden = false; $("#pk-cover").checked = false; $("#pk-fields").hidden = true; }
  else items = load();
  window.addEventListener("storage", function (e) { if (e.key === CLEARED || e.key === null || (e.key === KEY && !opened)) sync(); });
  window.addEventListener("pageshow", function (e) { if (e.persisted) sync(); });
  // a tab that slept through the clearing (phones pause hidden tabs) catches up when it is looked at again
  document.addEventListener("visibilitychange", function () { if (!document.hidden && stamp() !== seen) sync(); });
  redraw();
  $("#pk").hidden = false;
  window.__pk = { build: build, items: function () { return items; }, set: function (l) { items = clean(l); changed(); }, count: count, link: link, pick: pick };
})();
