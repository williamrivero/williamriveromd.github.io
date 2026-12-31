/* Handouts "Prepare & print" (Dec 1 2026, Dr. Rivero: "Infuse with tools before printing, e.g. if the clinician wants to
   annotate and add notes before sending to print").
   Source file: edit this, then run python3 tools/handouts/build_handouts_index.py (writes assets/handout-prepare.<hash>.js
   and points downloads/prepare.html at it). Works on the PDF itself, so it covers every handout, new ones included.
   - pdf.js 4.10.38 (Apache-2.0) shows the pages; pdf-lib 1.17.1 (MIT) fills, draws and flattens. Both vendored in
     assets/vendor/; no CDN. Nothing is uploaded: the PDF is fetched from this site and changed in memory.
   - Coordinates are PDF points with the origin at the top left of the page's media box (y down).
   - The "renalcarematters.com" credit lines on each page (found in the page text) are protected: notes and stamps are
     moved off them, and pen or highlighter strokes are cut where they cross them.
   - Storage (localStorage, opt-in only): wgmr-ms-clinician {version, clinician, clinic, contact}, shared with Med Scheduler;
     rcm-hp-draft:<slug> (fields, marks, notes, pages) when "Keep this draft on this device" is ticked.
   - Clinic logo (Dec 16 2026, Dr. Rivero: "if sjbdc, sjrc, rcuona, etc. are put there then the logo will be stamped on the
     pdf", like the Lab Interpreter): a known clinic typed in the Clinic box stamps that clinic's seal at the top right of
     the first printed page, in a spot clear of the page's text and fill-in boxes, and on the Clinician notes page, where a
     short code prints as the clinic's full name. Unknown text prints as typed, with no logo. Add clinics to CLINICS.
   - Print and Save PDF (Dec 16 2026, Dr. Rivero: "when the user presses print ... also have the option for booklet
     printing/saving come up"): on portrait handouts each opens a small menu, full pages or a folded booklet; the booklet
     choice opens the Print booklet dialog (assets/handout-booklet.js) with this prepared copy. */
(function () {
  "use strict";
  var cfgEl = document.getElementById("hp-config");
  if (!cfgEl) return;
  var CFG = JSON.parse(cfgEl.textContent);
  var app = document.getElementById("hp-app"), pick = document.getElementById("hp-pick");
  var slug = (new URLSearchParams(location.search).get("h") || "").trim();
  // Handout files were renamed from wgmr-<name> to rcm-<name> (Dec 10 2026): links already shared with the old name
  // still open the right handout. Drafts kept under the old name are handled at draft load (both links), never deleted.
  if (/^wgmr-/.test(slug) && CFG.handouts["rcm-" + slug.slice(5)]) {
    slug = "rcm-" + slug.slice(5);
    try {
      var q = new URLSearchParams(location.search); q.set("h", slug);
      history.replaceState(null, "", location.pathname + "?" + q.toString() + location.hash);
    } catch (e) {}
  }
  var H = CFG.handouts[slug];
  if (!H) { pick.hidden = false; return; }

  var LANG = { en: "English", tl: "Tagalog", ceb: "Cebuano", kap: "Kapampangan" };
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var COLORS = {
    hl: [["yellow", "#ffe14d"], ["green", "#7ee08a"], ["pink", "#ff8fc7"]],
    pen: [["red", "#d11a1a"], ["blue", "#1d4ed8"], ["black", "#111111"]],
    text: [["black", "#111111"], ["red", "#b91c1c"], ["blue", "#1d4ed8"]]
  };
  var STAMPS = [["foryou", "For you"], ["important", "Important"], ["check", "Check mark"], ["ask", "Ask us about this"],
    ["circle", "Circle"], ["arrow", "Arrow"]];
  var STAMP_SIZE = { foryou: [80, 24], important: [92, 24], ask: [140, 24], check: [28, 28], circle: [70, 40], arrow: [64, 28] };
  // Clinic logos: same files and short codes as the Lab Interpreter and the CKD Nutrition Calculator. Keys are matched
  // after lower-casing and dropping spaces and punctuation, so "SJBDC", "sj bdc", "RCU/ONA" and "RCU-ONA" all match.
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
    for (var i = 0; i < CLINICS.length; i++) if (CLINICS[i].keys.indexOf(k) >= 0 || clinicKey(CLINICS[i].name) === k) return CLINICS[i];
    return null;
  }
  var TARGETS = [["bp", "Blood pressure"], ["weight", "Weight"], ["fluid", "Fluid allowance"], ["k", "Potassium"],
    ["phos", "Phosphorus"], ["na", "Sodium"], ["a1c", "HbA1c"]];

  function $(s, r) { return (r || document).querySelector(s); }
  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === "class") e.className = attrs[k]; else if (k === "text") e.textContent = attrs[k]; else e.setAttribute(k, attrs[k]);
    });
    if (html != null) e.innerHTML = html;
    return e;
  }
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { return null; } }
  function uid() { return Math.random().toString(36).slice(2, 9); }
  function fmtDate(iso) { if (!iso) return ""; var p = iso.split("-"); if (p.length !== 3) return iso; return MONTHS[+p[1] - 1] + " " + (+p[2]) + ", " + p[0]; }
  function todayIso() { var d = new Date(); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  function hex(c) { return [parseInt(c.slice(1, 3), 16) / 255, parseInt(c.slice(3, 5), 16) / 255, parseInt(c.slice(5, 7), 16) / 255]; }

  var ICONS = {
    select: '<path d="M5 3l13 8-6 1.5L9 19z"/>',
    note: '<path d="M4 4h16v11l-5 5H4z"/><path d="M15 20v-5h5"/>',
    text: '<path d="M5 6V4h14v2M12 4v16M9 20h6"/>',
    hl: '<path d="M4 20h7"/><path d="M14.5 4.5l5 5L11 18H6v-5z"/>',
    pen: '<path d="M4 20l4.5-1 10-10a2.1 2.1 0 0 0-3-3l-10 10z"/>',
    erase: '<path d="M7 21h12"/><path d="M3.5 13.5l8-8a2 2 0 0 1 3 0l4 4a2 2 0 0 1 0 3L13 18H8z"/>',
    stamp: '<path d="M9 3h6l-1 7h4l1 4H5l1-4h4z"/><path d="M5 18h14"/>',
    undo: '<path d="M9 14L4 9l5-5"/><path d="M4 9h11a5 5 0 0 1 0 10h-3"/>',
    redo: '<path d="M15 14l5-5-5-5"/><path d="M20 9H9a5 5 0 0 0 0 10h3"/>',
    print: '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>',
    save: '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    share: '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/>',
    bold: '<path d="M7 4h6a4 4 0 0 1 0 8H7zM7 12h7a4 4 0 0 1 0 8H7z"/>',
    book: '<path d="M12 6c-2-1.5-5-2-8-2v14c3 0 6 .5 8 2 2-1.5 5-2 8-2V4c-3 0-6 .5-8 2zm0 0v14"/>'
  };
  function ic(n) { return '<svg viewBox="0 0 24 24" aria-hidden="true">' + ICONS[n] + "</svg>"; }

  // ------------------------------------------------------------------ state
  var S = {
    tool: "select", hl: "#ffe14d", pen: "#d11a1a", tcol: "#111111", tsize: 12, bold: false, stamp: "foryou",
    items: [], fields: {}, off: {}, notes: {}, notesOn: false
  };
  var undoStack = [], redoStack = [];
  var pdf = null, bytes = null, pages = [], fieldsMeta = {}, fieldPages = {}, sel = null;
  var draftKey = "rcm-hp-draft:" + slug;
  // Draft saved before the rename (key rcm-hp-draft:wgmr-<name>), and the marker that records it was carried over.
  var legacyKey = /^rcm-/.test(slug) ? "rcm-hp-draft:wgmr-" + slug.slice(4) : null;
  var legacySeenKey = legacyKey ? "rcm-hp-legacy-seen:" + slug : null;

  function snapshot() { return JSON.stringify(S.items); }
  function pushUndo() { undoStack.push(snapshot()); if (undoStack.length > 100) undoStack.shift(); redoStack = []; syncUndo(); }
  function syncUndo() { $("#hp-undo").disabled = !undoStack.length; $("#hp-redo").disabled = !redoStack.length; }
  function restore(json) { S.items = JSON.parse(json); sel = null; pages.forEach(function (p) { drawItems(p); }); changed(); }

  // ------------------------------------------------------------------ UI
  app.hidden = false;
  document.getElementById("hp-title").textContent = "Prepare: " + H.t;
  document.title = "Prepare & print: " + H.t + " · Renal Care Matters";

  function toolBtn(id, label, icon, short) {
    return '<button type="button" class="hp-b hp-tool" data-tool="' + id + '" aria-pressed="false" aria-label="' + label + '" title="' + label + '">' + ic(icon) +
      '<span class="l">' + label + "</span>" + (short ? '<span class="s" aria-hidden="true">' + short + "</span>" : "") + "</button>";
  }
  var sw = function (group) {
    return COLORS[group].map(function (c) {
      return '<button type="button" class="hp-sw" data-sw="' + group + '" data-c="' + c[1] + '" style="background:' + c[1] + '" aria-label="' + c[0] + '" aria-pressed="false"></button>';
    }).join("");
  };
  app.innerHTML =
    '<div class="hp-bar" role="toolbar" aria-label="Prepare tools"><div class="hp-row">' +
    '<div class="grp hp-tools" role="group" aria-label="Mark up">' + toolBtn("select", "Fill & select", "select", "Fill") + toolBtn("note", "Note", "note") + toolBtn("text", "Text", "text") +
    toolBtn("hl", "Highlight", "hl") + toolBtn("pen", "Pen", "pen") + toolBtn("erase", "Eraser", "erase") + toolBtn("stamp", "Stamp", "stamp") + "</div>" +
    '<div class="grp hp-hist" role="group" aria-label="Undo and redo"><button type="button" class="hp-b hp-ico" id="hp-undo" title="Undo (Ctrl+Z)" aria-label="Undo" disabled>' + ic("undo") + "</button>" +
    '<button type="button" class="hp-b hp-ico" id="hp-redo" title="Redo (Ctrl+Y)" aria-label="Redo" disabled>' + ic("redo") + "</button></div>" +
    '<div class="grp hp-out" role="group" aria-label="Print, save or share"><button type="button" class="hp-b main" id="hp-print">' + ic("print") + "<span>Print</span></button>" +
    '<button type="button" class="hp-b hp-ghost" id="hp-save">' + ic("save") + "<span>Save PDF</span></button>" +
    '<button type="button" class="hp-b hp-ghost" id="hp-share" hidden>' + ic("share") + "<span>Share</span></button></div>" +
    '</div><div class="hp-opts" id="hp-opts"></div></div>' +
    '<p class="hp-status" id="hp-status" role="status" aria-live="polite">Loading the handout…</p>' +
    (H.lang && H.lang.length > 1 ? '<p class="hp-lang">This handout has pages in ' + H.lang.map(function (l) { return LANG[l]; }).join(", ").replace(/, ([^,]*)$/, " and $1") +
      '. Untick the pages that are not in the patient&rsquo;s language (page list on the left) before you print.</p>' : "") +
    '<div class="hp-wrap"><div class="hp-thumbs" id="hp-thumbs" aria-label="Pages"></div>' +
    '<div class="hp-pages" id="hp-pages"></div>' +
    '<aside class="hp-side" id="hp-side"></aside></div>';

  // Dec 18 2026 (Renal Care Matters: "streamline"): the side panel is four folding cards, each with a one-line
  // state in its header. Clinic first (its logo goes on the handout's own pages), then the optional notes page,
  // whose fields show only while it is ticked, then the draft and privacy controls, then the help (folded).
  // Under 1100 px the panel sits above the pages with every card folded, so the handout is not pushed down.
  function card(k, title, body, open) {
    return '<details class="hp-card" data-k="' + k + '"' + (open ? " open" : "") + '><summary><span class="t">' + title +
      '</span><span class="st" id="hp-st-' + k + '"></span></summary><div class="bd">' + body + "</div></details>";
  }
  function buildSide() {
    var t = TARGETS.map(function (x) {
      return '<div><label for="hp-t-' + x[0] + '">' + x[1] + '</label><input type="text" id="hp-t-' + x[0] + '" data-n="t_' + x[0] + '" autocomplete="off"></div>';
    }).join("");
    $("#hp-side").innerHTML =
      card("clinic", "Your clinic",
        '<label for="hp-n-clinic">Clinic</label><input type="text" id="hp-n-clinic" data-n="clinic" autocomplete="off" aria-describedby="hp-clinic-logo">' +
        '<div class="hp-clogo-st" id="hp-clinic-logo" role="status" aria-live="polite"></div>' +
        '<label for="hp-n-clin">Clinician&rsquo;s name</label><input type="text" id="hp-n-clin" data-n="clin" autocomplete="off">' +
        '<label class="chk"><input type="checkbox" id="hp-remember"> <span>Remember on this browser (also fills Med Scheduler)</span></label>' +
        '<p class="small" id="hp-clinician-status" role="status"></p>', true) +
      card("notes", "Clinician notes page",
        '<label class="chk"><input type="checkbox" id="hp-notes-on"> <span>Add a Clinician notes page at the end</span></label>' +
        '<div class="hp-notes-body"><p class="small">Write only what you have agreed with this patient.</p>' +
        '<label for="hp-n-patient">Patient&rsquo;s name</label><input type="text" id="hp-n-patient" data-n="patient" autocomplete="off">' +
        '<div class="row2"><div><label for="hp-n-date">Date</label><input type="date" id="hp-n-date" data-n="date"></div>' +
        '<div><label for="hp-n-next">Next visit</label><input type="text" id="hp-n-next" data-n="next" autocomplete="off"></div></div>' +
        '<p class="small" id="hp-date-show"></p><button type="button" class="hp-b hp-ghost hp-sm" id="hp-today">Use today&rsquo;s date</button>' +
        '<h4>Targets</h4><div class="row2">' + t + "</div>" +
        '<label for="hp-n-meds">Medicines to note</label><textarea id="hp-n-meds" data-n="meds"></textarea>' +
        '<label for="hp-n-other">Other notes</label><textarea id="hp-n-other" data-n="other"></textarea></div>', true) +
      card("draft", "Draft &amp; privacy",
        '<p class="small" style="margin-top:0">Everything stays in this browser; nothing is uploaded.</p>' +
        '<label class="chk"><input type="checkbox" id="hp-keep"> <span>Keep this draft on this device (patient details included). Leave it off on a shared computer.</span></label>' +
        '<button type="button" class="hp-b hp-ghost hp-sm" id="hp-clear">Clear everything</button>', false) +
      card("help", "How to use",
        '<ul class="hp-help"><li><b>Fill</b>: type in the handout&rsquo;s own boxes; tap a note or stamp to move or delete it.</li>' +
        '<li><b>Note</b>, <b>Text</b>, <b>Stamp</b>: tap the page where it goes.</li>' +
        '<li><b>Highlight</b>, <b>Pen</b>: draw with a finger, mouse or Apple Pencil. On a phone, switch back to Fill to scroll.</li>' +
        '<li><b>Pages</b>: untick a page in the page list to leave it out.</li>' +
        '<li><b>Print</b> at &ldquo;Actual size&rdquo; on A4. The &copy; renalcarematters.com credit stays on every page.</li></ul>', false);
    if (window.matchMedia && matchMedia("(max-width:1100px)").matches)
      [].forEach.call(document.querySelectorAll("#hp-side details"), function (d) { d.open = false; });
  }
  // The one-line state shown in each card's header (visible while the card is folded).
  function sideState() {
    var c = $("#hp-n-clinic").value.trim(), lg = $("#hp-clinic-logo");
    $("#hp-st-clinic").textContent = lg && lg.classList.contains("on") ? "Logo on" : c ? c.slice(0, 28) : "Optional";
    $("#hp-st-notes").textContent = $("#hp-notes-on").checked ? "On" : "Off";
    $("#hp-st-draft").textContent = $("#hp-keep").checked ? "Saved here" : "Not saved";
    $("#hp-st-help").textContent = "";
  }
  buildSide();

  var statusEl = $("#hp-status");
  function status(html, err) { statusEl.innerHTML = err ? '<span class="hp-err">' + html + "</span>" : html; }

  function setTool(t) {
    S.tool = t;
    app.querySelectorAll("[data-tool]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-tool") === t)); });
    app.className = "hp-tool-" + (t === "hl" || t === "pen" ? "draw" : t);
    if (t !== "select") select(null);
    var o = $("#hp-opts"), h = "";
    if (t === "hl") h = "<span>Color</span>" + sw("hl");
    else if (t === "pen") h = "<span>Color</span>" + sw("pen");
    else if (t === "note" || t === "text") {
      h = "<span>Color</span>" + sw("text") + '<label>Size <select id="hp-size">' + [9, 10, 12, 14, 18, 24].map(function (s) {
        return '<option value="' + s + '"' + (s === S.tsize ? " selected" : "") + ">" + s + "</option>";
      }).join("") + '</select></label><button type="button" class="hp-b" id="hp-bold" aria-pressed="' + S.bold + '" title="Bold">' + ic("bold") + "</button>";
    } else if (t === "stamp") {
      h = '<label>Stamp <select id="hp-stamp">' + STAMPS.map(function (s) {
        return '<option value="' + s[0] + '"' + (s[0] === S.stamp ? " selected" : "") + ">" + s[1] + "</option>";
      }).join("") + "</select></label><span>Color</span>" + sw("pen");
    } else if (t === "erase") h = "<span class=\"hint\">Tap or drag over a mark, note or stamp to remove it.</span>";
    else h = "<span class=\"hint\">Type in the handout&rsquo;s boxes; tap a note to move it.</span>";
    o.innerHTML = h;
    var cur = t === "hl" ? S.hl : (t === "pen" || t === "stamp") ? S.pen : S.tcol;
    o.querySelectorAll(".hp-sw").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-c") === cur)); });
    var sz = $("#hp-size"); if (sz) sz.addEventListener("change", function () { S.tsize = +sz.value; applySel({ size: S.tsize }); });
    var bd = $("#hp-bold"); if (bd) bd.addEventListener("click", function () { S.bold = !S.bold; bd.setAttribute("aria-pressed", String(S.bold)); applySel({ bold: S.bold }); });
    var st = $("#hp-stamp"); if (st) st.addEventListener("change", function () { S.stamp = st.value; });
  }
  app.addEventListener("click", function (e) {
    var b = e.target.closest("[data-tool]"); if (b) { setTool(b.getAttribute("data-tool")); return; }
    var s = e.target.closest(".hp-sw");
    if (s) {
      var c = s.getAttribute("data-c"), g = s.getAttribute("data-sw");
      if (g === "hl") S.hl = c; else if (g === "pen") S.pen = c; else S.tcol = c;
      s.parentNode.querySelectorAll(".hp-sw").forEach(function (x) { x.setAttribute("aria-pressed", String(x === s)); });
      if (g === "text") applySel({ color: c });
      if (g === "pen" && S.tool === "stamp") applySel({ color: c });
    }
  });
  function applySel(p) {
    if (!sel) return;
    var it = find(sel); if (!it || it.type === "ink" || it.type === "hl") return;
    pushUndo(); Object.keys(p).forEach(function (k) { if (k in it || it.type !== "stamp" || k === "color") it[k] = p[k]; });
    drawItems(pageOf(it)); changed();
  }

  // ------------------------------------------------------------------ pages
  function find(id) { for (var i = 0; i < S.items.length; i++) if (S.items[i].id === id) return S.items[i]; return null; }
  function pageOf(it) { return pages[it.page]; }

  function toPt(P, e) {
    var r = P.div.getBoundingClientRect();
    return [(e.clientX - r.left) / r.width * P.w, (e.clientY - r.top) / r.height * P.h];
  }
  function inProt(P, x, y, pad) {
    pad = pad || 0;
    for (var i = 0; i < P.prot.length; i++) { var q = P.prot[i]; if (x >= q[0] - pad && x <= q[0] + q[2] + pad && y >= q[1] - pad && y <= q[1] + q[3] + pad) return true; }
    return false;
  }
  function clearOfProt(P, it) {      // move a box off the credit lines (upward, else downward)
    for (var n = 0; n < 6; n++) {
      var hit = null;
      P.prot.forEach(function (q) { if (it.x < q[0] + q[2] && it.x + it.w > q[0] && it.y < q[1] + q[3] && it.y + it.h > q[1]) hit = q; });
      if (!hit) break;
      var up = hit[1] - it.h - 3;
      it.y = up >= 0 ? up : hit[1] + hit[3] + 3;
    }
    it.x = Math.max(0, Math.min(it.x, P.w - it.w)); it.y = Math.max(0, Math.min(it.y, P.h - it.h));
  }

  function makePage(i, pg) {
    var v = pg.view, w = v[2] - v[0], h = v[3] - v[1];
    var div = el("div", { class: "hp-page", "data-p": i, role: "region", "aria-label": "Page " + (i + 1) });
    div.style.width = "100%"; div.style.maxWidth = Math.round(w * 1.5) + "px"; div.style.aspectRatio = w + " / " + h;
    var cv = el("canvas", { class: "pdf", "aria-hidden": "true" }), ink = el("canvas", { class: "ink", "aria-hidden": "true" });
    var flds = el("div", { class: "flds" }), lay = el("div", { class: "lay" });
    div.appendChild(cv); div.appendChild(ink); div.appendChild(flds); div.appendChild(lay);
    var P = { i: i, pg: pg, w: w, h: h, x0: v[0], y0: v[1], div: div, cv: cv, ink: ink, flds: flds, lay: lay, prot: [], rendered: false, k: 1 };
    new ResizeObserver(function () { layout(P); }).observe(div);
    bindDraw(P);
    return P;
  }
  function layout(P) {
    var r = P.div.getBoundingClientRect(); if (!r.width) return;
    P.k = r.width / P.w; P.div.style.setProperty("--k", P.k);
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    P.ink.width = Math.round(r.width * dpr); P.ink.height = Math.round(r.height * dpr);
    drawItems(P);
    P.flds.querySelectorAll(".hp-f").forEach(function (f) { f.style.fontSize = (+f.getAttribute("data-fs") * P.k) + "px"; });
    if (P.rendered && Math.abs((P.rw || 0) - r.width) > 40) render(P);
  }
  function render(P) {
    var r = P.div.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2);
    var scale = Math.max(r.width, 300) / P.w * dpr;
    var vp = P.pg.getViewport({ scale: scale });
    P.cv.width = Math.round(vp.width); P.cv.height = Math.round(vp.height);
    P.rw = r.width; P.rendered = true;
    if (P.task) try { P.task.cancel(); } catch (e) { /* ignore */ }
    P.task = P.pg.render({ canvasContext: P.cv.getContext("2d"), viewport: vp, annotationMode: pdfjsLib.AnnotationMode.ENABLE_FORMS });
    P.task.promise.catch(function () { /* cancelled */ });
  }

  // form fields: the PDF's own AcroForm boxes, as HTML inputs over the page
  function addFields(P, annots) {
    annots.forEach(function (a) {
      if (a.subtype !== "Widget" || !a.fieldName || a.hidden) return;
      var r = a.rect, x = Math.min(r[0], r[2]) - P.x0, y = (P.y0 + P.h) - Math.max(r[1], r[3]), w = Math.abs(r[2] - r[0]), h = Math.abs(r[3] - r[1]);
      (P.wr = P.wr || []).push([x, y, w, h]);
      (fieldPages[a.fieldName] = fieldPages[a.fieldName] || []).push(P.i);
      var name = a.fieldName, f, fs = Math.max(7, Math.min(11, h * 0.62));
      if (a.fieldType === "Tx") {
        f = a.multiLine ? el("textarea") : el("input", { type: "text" });
        if (a.multiLine) fs = Math.min(fs, 10);
        if (a.maxLen) f.maxLength = a.maxLen;
        fieldsMeta[name] = fieldsMeta[name] || { type: "text" };
        if (S.fields[name] == null) S.fields[name] = a.fieldValue || "";
        f.value = S.fields[name];
        f.addEventListener("input", function () { S.fields[name] = f.value; syncSame(name, f); changed(); });
      } else if (a.fieldType === "Btn" && a.checkBox) {
        f = el("input", { type: "checkbox" });
        fieldsMeta[name] = { type: "check" };
        if (S.fields[name] == null) S.fields[name] = !!(a.fieldValue && a.fieldValue !== "Off");
        f.checked = !!S.fields[name];
        f.addEventListener("change", function () { S.fields[name] = f.checked; syncSame(name, f); changed(); });
      } else if (a.fieldType === "Btn" && a.radioButton) {
        f = el("input", { type: "radio", name: "r-" + name, value: a.buttonValue });
        fieldsMeta[name] = { type: "radio" };
        if (S.fields[name] == null) S.fields[name] = a.fieldValue && a.fieldValue !== "Off" ? a.fieldValue : "";
        f.checked = S.fields[name] === a.buttonValue;
        f.addEventListener("change", function () { if (f.checked) { S.fields[name] = a.buttonValue; changed(); } });
      } else if (a.fieldType === "Ch") {
        f = el("select");
        (a.options || []).forEach(function (o) { f.appendChild(el("option", { value: o.exportValue, text: o.displayValue })); });
        fieldsMeta[name] = { type: "choice" };
        if (S.fields[name] == null) S.fields[name] = Array.isArray(a.fieldValue) ? a.fieldValue[0] || "" : a.fieldValue || "";
        f.value = S.fields[name];
        f.addEventListener("change", function () { S.fields[name] = f.value; changed(); });
      } else return;
      f.className = "hp-f"; f.setAttribute("data-name", name); f.setAttribute("data-fs", fs.toFixed(1));
      f.setAttribute("aria-label", (a.alternativeText || name.replace(/[_.]+/g, " ")) + " (page " + (P.i + 1) + ")");
      f.style.left = (x / P.w * 100) + "%"; f.style.top = (y / P.h * 100) + "%";
      f.style.width = (w / P.w * 100) + "%"; f.style.height = (h / P.h * 100) + "%";
      f.style.fontSize = (fs * P.k) + "px";
      P.flds.appendChild(f);
    });
  }
  function syncSame(name, src) {
    document.querySelectorAll('.hp-f[data-name="' + CSS.escape(name) + '"]').forEach(function (o) {
      if (o === src) return; if (o.type === "checkbox") o.checked = src.checked; else o.value = src.value;
    });
  }

  // ------------------------------------------------------------------ marks: draw and edit
  function drawItems(P) {
    if (!P) return;
    var c = P.ink.getContext("2d"), sx = P.ink.width / P.w, sy = P.ink.height / P.h;
    c.clearRect(0, 0, P.ink.width, P.ink.height);
    S.items.forEach(function (it) {
      if (it.page !== P.i || (it.type !== "ink" && it.type !== "hl")) return;
      strokes(P, it).forEach(function (pts) {
        if (pts.length < 2 && it.type === "hl") return;
        c.save(); c.lineCap = "round"; c.lineJoin = "round"; c.strokeStyle = it.color;
        c.lineWidth = it.width * sx;
        if (it.type === "hl") { c.globalAlpha = 0.38; c.globalCompositeOperation = "multiply"; }
        c.beginPath(); c.moveTo(pts[0][0] * sx, pts[0][1] * sy);
        if (pts.length === 1) c.lineTo(pts[0][0] * sx + 0.1, pts[0][1] * sy);
        for (var k = 1; k < pts.length; k++) c.lineTo(pts[k][0] * sx, pts[k][1] * sy);
        c.stroke(); c.restore();
      });
    });
    // box items as DOM
    P.lay.querySelectorAll(".hp-a").forEach(function (n) { if (!find(n.getAttribute("data-id"))) n.remove(); });
    S.items.forEach(function (it) { if (it.page === P.i && it.type !== "ink" && it.type !== "hl") boxNode(P, it); });
  }
  function strokes(P, it) {              // the stroke split wherever it crosses the credit line
    var out = [], cur = [];
    it.pts.forEach(function (p) { if (inProt(P, p[0], p[1], it.width / 2)) { if (cur.length) out.push(cur); cur = []; } else cur.push(p); });
    if (cur.length) out.push(cur);
    return out;
  }
  function stampSvg(it) {
    var c = it.color, w = it.w, h = it.h;
    if (it.kind === "check") return '<svg viewBox="0 0 28 28" width="100%" height="100%"><path d="M5 15l6 6L23 7" fill="none" stroke="' + c + '" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    if (it.kind === "circle") return '<svg viewBox="0 0 ' + w + " " + h + '" width="100%" height="100%" preserveAspectRatio="none"><ellipse cx="' + w / 2 + '" cy="' + h / 2 + '" rx="' + (w / 2 - 2) + '" ry="' + (h / 2 - 2) + '" fill="none" stroke="' + c + '" stroke-width="2.2"/></svg>';
    if (it.kind === "arrow") return '<svg viewBox="0 0 64 28" width="100%" height="100%"><path d="M3 14h54M45 4l12 10-12 10" fill="none" stroke="' + c + '" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    var label = { foryou: "FOR YOU", important: "IMPORTANT", ask: "ASK US ABOUT THIS" }[it.kind];
    return '<span style="display:flex;align-items:center;justify-content:center;width:100%;height:100%;border:calc(var(--k)*1.8px) solid ' + c + ';border-radius:calc(var(--k)*4px);color:' + c +
      ';font:700 calc(var(--k)*10px)/1 Helvetica,Arial,sans-serif;letter-spacing:.04em;white-space:nowrap">' + label + "</span>";
  }
  function boxNode(P, it) {
    var n = P.lay.querySelector('.hp-a[data-id="' + it.id + '"]');
    if (!n) {
      n = el("div", { class: "hp-a " + it.type, "data-id": it.id, tabindex: "0" });
      if (it.type === "stamp") n.setAttribute("aria-label", "Stamp: " + STAMPS.filter(function (s) { return s[0] === it.kind; })[0][1]);
      if (it.type !== "stamp") {
        var ta = el("textarea", { "aria-label": it.type === "note" ? "Note" : "Text box", spellcheck: "true" });
        ta.value = it.text || "";
        ta.addEventListener("focus", function () { select(it.id); ta._before = snapshot(); });
        ta.addEventListener("input", function () { it.text = ta.value; autoGrow(P, it, ta); changed(); });
        ta.addEventListener("blur", function () { if (ta._before && ta._before !== snapshot()) { undoStack.push(ta._before); redoStack = []; syncUndo(); } });
        n.appendChild(ta);
      }
      var x = el("button", { type: "button", class: "x", "aria-label": "Remove" }, "×");
      x.addEventListener("click", function (e) { e.stopPropagation(); removeItem(it.id); });
      var g = el("span", { class: "grip", "aria-hidden": "true" });
      n.appendChild(x); n.appendChild(g);
      bindMove(P, n, g, it);
      P.lay.appendChild(n);
    }
    n.style.left = (it.x / P.w * 100) + "%"; n.style.top = (it.y / P.h * 100) + "%";
    n.style.width = (it.w / P.w * 100) + "%"; n.style.height = (it.h / P.h * 100) + "%";
    n.classList.toggle("sel", sel === it.id);
    if (it.type === "stamp") { var keep = [].slice.call(n.children); n.innerHTML = stampSvg(it); keep.forEach(function (k) { n.appendChild(k); }); }
    else {
      var t = n.querySelector("textarea");
      t.style.fontSize = "calc(var(--k) * " + it.size + "px)"; t.style.fontWeight = it.bold ? "700" : "400"; t.style.color = it.color;
      if (document.activeElement !== t && t.value !== (it.text || "")) t.value = it.text || "";
    }
  }
  function autoGrow(P, it, ta) {
    var need = ta.scrollHeight / P.k + (it.type === "note" ? 8 : 4);
    if (need > it.h + 1) { it.h = Math.min(need, P.h - it.y); boxNode(P, it); }
  }
  function select(id) {
    sel = id;
    pages.forEach(function (P) { P.lay.querySelectorAll(".hp-a").forEach(function (n) { n.classList.toggle("sel", n.getAttribute("data-id") === id); }); });
  }
  function removeItem(id) { pushUndo(); S.items = S.items.filter(function (i) { return i.id !== id; }); if (sel === id) sel = null; pages.forEach(drawItems); changed(); }

  function bindMove(P, n, grip, it) {
    function start(e) {
      if (S.tool === "erase") { removeItem(it.id); return; }
      if (e.target.tagName === "TEXTAREA" && e.currentTarget !== grip) { select(it.id); return; }
      if (e.target.classList.contains("x")) return;
      e.preventDefault(); e.stopPropagation(); select(it.id);
      var p0 = toPt(P, e), x0 = it.x, y0 = it.y, before = snapshot(), moved = false;
      var tgt = e.currentTarget; tgt.setPointerCapture(e.pointerId);
      function mv(ev) { var p = toPt(P, ev); it.x = Math.max(0, Math.min(P.w - it.w, x0 + p[0] - p0[0])); it.y = Math.max(0, Math.min(P.h - it.h, y0 + p[1] - p0[1])); moved = true; boxNode(P, it); }
      function up() {
        tgt.removeEventListener("pointermove", mv); tgt.removeEventListener("pointerup", up); tgt.removeEventListener("pointercancel", up);
        if (moved) { clearOfProt(P, it); boxNode(P, it); undoStack.push(before); redoStack = []; syncUndo(); changed(); }
      }
      tgt.addEventListener("pointermove", mv); tgt.addEventListener("pointerup", up); tgt.addEventListener("pointercancel", up);
    }
    grip.addEventListener("pointerdown", start);
    n.addEventListener("pointerdown", function (e) { if (it.type === "stamp" || e.target === n) start(e); });
    n.addEventListener("focus", function () { select(it.id); });
    n.addEventListener("keydown", function (e) {
      if (e.target.tagName === "TEXTAREA") return;
      var d = e.shiftKey ? 10 : 2, k = e.key;
      if (k === "Delete" || k === "Backspace") { e.preventDefault(); removeItem(it.id); return; }
      var dx = k === "ArrowLeft" ? -d : k === "ArrowRight" ? d : 0, dy = k === "ArrowUp" ? -d : k === "ArrowDown" ? d : 0;
      if (dx || dy) { e.preventDefault(); pushUndo(); it.x = Math.max(0, Math.min(P.w - it.w, it.x + dx)); it.y = Math.max(0, Math.min(P.h - it.h, it.y + dy)); clearOfProt(P, it); boxNode(P, it); changed(); }
    });
  }

  function bindDraw(P) {
    var cur = null;
    P.lay.addEventListener("pointerdown", function (e) {
      if (e.target !== P.lay) return;
      var t = S.tool, p = toPt(P, e);
      if (t === "select") { select(null); return; }
      if (t === "note" || t === "text" || t === "stamp") {
        e.preventDefault();
        var it;
        if (t === "stamp") { var sz = STAMP_SIZE[S.stamp]; it = { id: uid(), page: P.i, type: "stamp", kind: S.stamp, color: S.pen, w: sz[0], h: sz[1] }; }
        else it = { id: uid(), page: P.i, type: t, text: "", size: S.tsize, bold: S.bold, color: S.tcol, w: t === "note" ? 160 : 200, h: t === "note" ? 56 : S.tsize * 1.6 + 6 };
        it.x = p[0] - (t === "stamp" ? it.w / 2 : 4); it.y = p[1] - (t === "stamp" ? it.h / 2 : 4);
        it.x = Math.max(0, Math.min(P.w - it.w, it.x)); it.y = Math.max(0, Math.min(P.h - it.h, it.y));
        clearOfProt(P, it);
        pushUndo(); S.items.push(it); drawItems(P); changed();
        if (t !== "stamp") { setTool("select"); select(it.id); var ta = P.lay.querySelector('.hp-a[data-id="' + it.id + '"] textarea'); if (ta) ta.focus(); }
        return;
      }
      if (t === "erase") { e.preventDefault(); P.lay.setPointerCapture(e.pointerId); cur = { erase: true, before: snapshot(), hit: false }; eraseAt(P, p, cur); return; }
      if (t === "hl" || t === "pen") {
        e.preventDefault(); P.lay.setPointerCapture(e.pointerId);
        var w = t === "hl" ? 12 : 1.6;
        if (t === "pen" && e.pointerType === "pen" && e.pressure > 0) w = 1.6 * (0.6 + e.pressure);
        cur = { id: uid(), page: P.i, type: t === "hl" ? "hl" : "ink", color: t === "hl" ? S.hl : S.pen, width: w, pts: [[p[0], p[1]]] };
        pushUndo(); S.items.push(cur); drawItems(P);
      }
    });
    P.lay.addEventListener("pointermove", function (e) {
      if (!cur) return;
      var p = toPt(P, e);
      if (cur.erase) { eraseAt(P, p, cur); return; }
      var last = cur.pts[cur.pts.length - 1];
      if (Math.abs(p[0] - last[0]) + Math.abs(p[1] - last[1]) < 0.8) return;
      if (cur.type === "hl" && e.shiftKey) p[1] = cur.pts[0][1];
      cur.pts.push([+p[0].toFixed(1), +p[1].toFixed(1)]);
      if (!P.raf) P.raf = requestAnimationFrame(function () { P.raf = 0; drawItems(P); });
    });
    function end() {
      if (!cur) return;
      if (cur.erase) { if (cur.hit) { undoStack.push(cur.before); redoStack = []; syncUndo(); changed(); } }
      else changed();
      cur = null;
    }
    P.lay.addEventListener("pointerup", end); P.lay.addEventListener("pointercancel", end);
  }
  function eraseAt(P, p, st) {
    var r = 6, keep = S.items.filter(function (it) {
      if (it.page !== P.i) return true;
      if (it.type === "ink" || it.type === "hl") {
        for (var k = 0; k < it.pts.length; k++) if (Math.hypot(it.pts[k][0] - p[0], it.pts[k][1] - p[1]) < r + it.width / 2) return false;
        return true;
      }
      return !(p[0] >= it.x && p[0] <= it.x + it.w && p[1] >= it.y && p[1] <= it.y + it.h);
    });
    if (keep.length !== S.items.length) { S.items = keep; st.hit = true; drawItems(P); }
  }

  document.addEventListener("keydown", function (e) {
    var t = e.target, typing = t && (t.tagName === "INPUT" || t.tagName === "TEXTAREA" || t.tagName === "SELECT");
    if ((e.ctrlKey || e.metaKey) && !typing && (e.key === "z" || e.key === "Z" || e.key === "y")) {
      e.preventDefault();
      if (e.key === "y" || e.shiftKey) $("#hp-redo").click(); else $("#hp-undo").click();
    }
  });
  $("#hp-undo").addEventListener("click", function () { if (!undoStack.length) return; redoStack.push(snapshot()); restore(undoStack.pop()); syncUndo(); });
  $("#hp-redo").addEventListener("click", function () { if (!redoStack.length) return; undoStack.push(snapshot()); restore(redoStack.pop()); syncUndo(); });

  // ------------------------------------------------------------------ clinician notes, storage
  function notesInputs() { return [].slice.call(document.querySelectorAll("#hp-side [data-n]")); }
  function readNotes() { var o = {}; notesInputs().forEach(function (i) { o[i.getAttribute("data-n")] = i.value; }); return o; }
  function writeNotes(o) { notesInputs().forEach(function (i) { var k = i.getAttribute("data-n"); i.value = o && o[k] != null ? o[k] : ""; }); showDate(); if (pages.length) showClinicLogo(); }
  function showDate() { var d = $("#hp-n-date").value; $("#hp-date-show").textContent = d ? "Prints as " + fmtDate(d) : ""; }
  // The Your clinic card (clinic for its logo, clinician's name) does not switch the notes page on.
  function anyNotes() { var o = readNotes(); return Object.keys(o).some(function (k) { return k !== "clinic" && k !== "clin" && o[k].trim(); }); }
  notesInputs().forEach(function (i) {
    i.addEventListener("input", function () {
      S.notes = readNotes(); showDate();
      if (anyNotes() && !S.notesTouched) { $("#hp-notes-on").checked = true; S.notesOn = true; }
      if ($("#hp-remember").checked && (i.id === "hp-n-clin" || i.id === "hp-n-clinic")) saveClinician();
      if (i.id === "hp-n-clinic") showClinicLogo();
      changed();
    });
  });
  $("#hp-notes-on").addEventListener("change", function (e) { S.notesOn = e.target.checked; S.notesTouched = true; changed(); showClinicLogo(); });
  $("#hp-today").addEventListener("click", function () { $("#hp-n-date").value = todayIso(); S.notes = readNotes(); showDate(); changed(); });
  var clinicianKey = "wgmr-ms-clinician";
  function clinicianProfile() {
    try {
      var c = JSON.parse(localStorage.getItem(clinicianKey) || "null");
      return c && c.version === 1 && ["clinician", "clinic", "contact"].every(function (k) { return typeof c[k] === "string"; }) ? c : null;
    } catch (e) { return null; }
  }
  function removeLegacyClinician() {
    localStorage.removeItem("rcm-hp-remember"); localStorage.removeItem("rcm-hp-clinician");
  }
  function saveClinician() {
    var previous = clinicianProfile();
    try {
      localStorage.setItem(clinicianKey, JSON.stringify({ version: 1, clinician: $("#hp-n-clin").value.slice(0, 160),
        clinic: $("#hp-n-clinic").value.slice(0, 160), contact: previous ? previous.contact.slice(0, 160) : "" }));
      removeLegacyClinician();
      $("#hp-clinician-status").textContent = "Clinician details saved for handouts and Med Scheduler on this browser. Patient details are not part of this profile.";
    } catch (e) {
      $("#hp-remember").checked = false;
      $("#hp-clinician-status").textContent = "This browser could not save clinician details. Your entries are still available for this visit.";
    }
  }
  $("#hp-remember").addEventListener("change", function (e) {
    if (e.target.checked) saveClinician();
    else {
      try {
        localStorage.removeItem(clinicianKey); removeLegacyClinician();
        $("#hp-clinician-status").textContent = "Saved clinician profile removed for handouts and Med Scheduler. Current form entries are kept.";
      } catch (error) { $("#hp-clinician-status").textContent = "This browser could not remove saved details. Clear this site’s data in browser settings to remove them."; }
    }
  });
  // Turning "Keep this draft" off or "Clear everything" is the reader's own request, so it removes the pre-rename copy too.
  function dropDrafts() { ls(draftKey, null); if (legacyKey) { ls(legacyKey, null); ls(legacySeenKey, null); } var n = $("#hp-legacy"); if (n) n.remove(); }
  $("#hp-keep").addEventListener("change", function (e) { if (e.target.checked) saveDraft(); else dropDrafts(); sideState(); });
  $("#hp-clear").addEventListener("click", function () {
    if (!confirm("Clear everything you added to this handout (fields, notes, marks, page choices) and the saved draft?")) return;
    dropDrafts(); $("#hp-keep").checked = false;
    pushUndo(); S.items = []; S.off = {};
    Object.keys(S.fields).forEach(function (k) { S.fields[k] = fieldsMeta[k] && fieldsMeta[k].type === "check" ? false : ""; });
    document.querySelectorAll(".hp-f").forEach(function (f) { if (f.type === "checkbox" || f.type === "radio") f.checked = false; else f.value = ""; });
    var keepC = $("#hp-remember").checked ? { clin: $("#hp-n-clin").value, clinic: $("#hp-n-clinic").value } : {};
    writeNotes(keepC); S.notes = readNotes(); S.notesOn = false; $("#hp-notes-on").checked = false;
    document.querySelectorAll(".hp-th input").forEach(function (c) { c.checked = true; });
    pages.forEach(function (P) { P.div.classList.remove("off"); drawItems(P); });
    sideState(); status("Cleared.");
  });
  var saveT;
  function changed() { sideState(); if ($("#hp-keep").checked) { clearTimeout(saveT); saveT = setTimeout(saveDraft, 400); } }
  function saveDraft() {
    ls(draftKey, JSON.stringify({ v: 1, fields: S.fields, items: S.items, notes: readNotes(), notesOn: S.notesOn, off: S.off, at: Date.now() }));
  }

  // ------------------------------------------------------------------ load
  function loadScript(src) { return new Promise(function (ok, no) { var s = document.createElement("script"); s.src = src; s.onload = ok; s.onerror = no; document.head.appendChild(s); }); }
  var pdfjsLib;
  setTool("select");
  var savedClinician = clinicianProfile();
  if (!savedClinician && ls("rcm-hp-remember") === "1") {
    try {
      var legacy = JSON.parse(ls("rcm-hp-clinician") || "null");
      if (legacy && typeof legacy.clin === "string" && typeof legacy.clinic === "string") {
        savedClinician = { version: 1, clinician: legacy.clin.slice(0, 160), clinic: legacy.clinic.slice(0, 160), contact: "" };
        localStorage.setItem(clinicianKey, JSON.stringify(savedClinician)); removeLegacyClinician();
      }
    } catch (error) { /* Keep legacy entries available for this visit if storage is unavailable. */ }
  }
  if (savedClinician) {
    $("#hp-remember").checked = true;
    $("#hp-n-clin").value = savedClinician.clinician.slice(0, 160); $("#hp-n-clinic").value = savedClinician.clinic.slice(0, 160);
    $("#hp-clinician-status").textContent = "Saved clinician name and clinic restored from the shared browser profile.";
  }
  var draft = null;
  // Pre-rename draft: copy it to the new name when it is the only one (the old copy stays); when both exist and
  // differ, open the newer-name draft and offer the earlier one (a swap, so both copies are always kept).
  var legacyRaw = legacyKey ? ls(legacyKey) : null, legacyNote = false;
  if (legacyRaw) {
    var curRaw = ls(draftKey), seen = ls(legacySeenKey);
    if (!curRaw) { ls(draftKey, legacyRaw); ls(legacySeenKey, legacyRaw.length + ":" + hashStr(legacyRaw)); }
    else if (curRaw !== legacyRaw && seen !== legacyRaw.length + ":" + hashStr(legacyRaw)) legacyNote = true;
  }
  try { draft = JSON.parse(ls(draftKey) || "null"); } catch (e) { draft = null; }
  if (draft) {
    $("#hp-keep").checked = true;
    S.fields = draft.fields || {}; S.items = draft.items || []; S.off = draft.off || {}; S.notesOn = !!draft.notesOn;
    var keepRem = { clin: $("#hp-n-clin").value, clinic: $("#hp-n-clinic").value };
    writeNotes(draft.notes || {});
    if (!$("#hp-n-clin").value && keepRem.clin) $("#hp-n-clin").value = keepRem.clin;
    if (!$("#hp-n-clinic").value && keepRem.clinic) $("#hp-n-clinic").value = keepRem.clinic;
    $("#hp-notes-on").checked = S.notesOn; S.notesTouched = true;
  }
  S.notes = readNotes(); sideState();
  if (legacyNote) showLegacyNote();
  function hashStr(t) { var h = 0; for (var i = 0; i < t.length; i++) h = (h * 31 + t.charCodeAt(i)) | 0; return String(h >>> 0); }
  function when(raw) { try { var a = JSON.parse(raw).at; return a ? new Date(a).toLocaleString("en-US", { dateStyle: "medium", timeStyle: "short" }) : ""; } catch (e) { return ""; } }
  function showLegacyNote() {
    var oldRaw = ls(legacyKey), curRaw = ls(draftKey); if (!oldRaw || !curRaw) return;
    var box = el("div", { id: "hp-legacy", class: "hp-legacy", role: "note" },
      "<p><b>Another saved draft of this handout is on this device.</b> It was saved before the handout was renamed" +
      (when(oldRaw) ? " (last saved " + when(oldRaw) + ")" : "") + ". The draft open now" + (when(curRaw) ? " was saved " + when(curRaw) : " is the newer name") +
      ". Both are kept.</p>" +
      '<button type="button" class="hp-b hp-ghost" id="hp-legacy-open">Open the earlier draft</button> ' +
      '<button type="button" class="hp-b hp-ghost" id="hp-legacy-hide">Keep the one open now</button>');
    var keep = $("#hp-keep").closest(".hp-card"), chk = $("#hp-keep").closest("label"); keep.open = true; chk.parentNode.insertBefore(box, chk);
    $("#hp-legacy-open").addEventListener("click", function () {
      // Swap the two copies, so the one open now becomes the "earlier draft" and can be reopened the same way.
      clearTimeout(saveT); var a = ls(draftKey), b = ls(legacyKey);
      ls(draftKey, b); ls(legacyKey, a); ls(legacySeenKey, null); location.reload();
    });
    $("#hp-legacy-hide").addEventListener("click", function () {
      var r = ls(legacyKey); if (r) ls(legacySeenKey, r.length + ":" + hashStr(r));
      box.remove(); status("The earlier draft is still kept on this device. Clear everything removes both.");
    });
  }

  import(CFG.pdfjs).then(function (m) {
    pdfjsLib = m; m.GlobalWorkerOptions.workerSrc = CFG.worker;
    return fetch(H.pdf).then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.arrayBuffer(); });
  }).then(function (buf) {
    bytes = new Uint8Array(buf);
    return pdfjsLib.getDocument({ data: bytes.slice(0), isEvalSupported: false }).promise;
  }).then(function (doc) {
    pdf = doc;
    var host = $("#hp-pages"), thumbs = $("#hp-thumbs"), chain = Promise.resolve();
    for (var i = 1; i <= doc.numPages; i++) (function (i) {
      chain = chain.then(function () { return doc.getPage(i); }).then(function (pg) {
        var P = makePage(i - 1, pg); pages.push(P); host.appendChild(P.div);
        if (S.off[P.i]) P.div.classList.add("off");
        var th = el("div", { class: "hp-th" + (S.off[P.i] ? " off" : "") }), tc = el("canvas", { "aria-hidden": "true" });
        var lab = el("label", null, '<input type="checkbox"' + (S.off[P.i] ? "" : " checked") + "> <span>Page " + i + "</span>");
        th.appendChild(tc); th.appendChild(lab); thumbs.appendChild(th); P.th = th; P.tc = tc;
        tc.addEventListener("click", function () { P.div.scrollIntoView({ behavior: "smooth", block: "start" }); });
        lab.querySelector("input").addEventListener("change", function (e) {
          if (e.target.checked) delete S.off[P.i]; else S.off[P.i] = 1;
          th.classList.toggle("off", !e.target.checked); P.div.classList.toggle("off", !e.target.checked); changed(); showClinicLogo();
          var n = pages.length - Object.keys(S.off).length; status(n + " of " + pages.length + " pages will be printed.");
        });
        return Promise.all([pg.getAnnotations({ intent: "display" }), pg.getTextContent()]).then(function (res) {
          addFields(P, res[0]);
          res[1].items.forEach(function (t) {
            if (t.str && t.str.trim()) {
              var th_ = t.height || Math.abs(t.transform[3]) || 8;
              (P.txt = P.txt || []).push([t.transform[4] - P.x0, (P.y0 + P.h) - t.transform[5] - th_, t.width, th_ * 1.25]);
            }
            if (!/renalcarematters\.com/i.test(t.str)) return;
            var fh = t.height || Math.abs(t.transform[3]) || 8;
            P.prot.push([t.transform[4] - P.x0 - 2, (P.y0 + P.h) - t.transform[5] - fh - 1, t.width + 4, fh + 4]);
          });
          layout(P);
        });
      });
    })(i);
    return chain.then(function () {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (!e.isIntersecting) return;
          var P = pages[+e.target.getAttribute("data-p")]; if (!P.rendered) render(P);
          if (!P.thumbed) { P.thumbed = true; thumb(P); }
        });
      }, { rootMargin: "600px 0px" });
      pages.forEach(function (P) { io.observe(P.div); });
      var io2 = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { var P = pages.filter(function (p) { return p.th === e.target; })[0]; if (P && !P.thumbed) { P.thumbed = true; thumb(P); } } });
      }, { root: thumbs.scrollHeight > thumbs.clientHeight ? thumbs : null, rootMargin: "300px" });
      pages.forEach(function (P) { io2.observe(P.th); });
      showClinicLogo();
      var nf = Object.keys(fieldsMeta).length;
      status(pages.length + " page" + (pages.length === 1 ? "" : "s") + (nf ? " · " + nf + " fill-in boxes" : "") + ". Ready." + (draft ? " Your saved draft was restored." : ""));
      if (navigator.canShare && window.File) {
        try { if (navigator.canShare({ files: [new File([new Uint8Array(1)], "x.pdf", { type: "application/pdf" })] })) $("#hp-share").hidden = false; } catch (e) { /* no */ }
      }
    });
  }).catch(function (e) {
    status("The handout could not be opened (" + (e && e.message || e) + "). Check your connection and reload, or <a href=\"" + H.pdf + "\">download the PDF</a>.", true);
  });

  function thumb(P) {
    var vp = P.pg.getViewport({ scale: 220 / P.w });
    P.tc.width = Math.round(vp.width); P.tc.height = Math.round(vp.height);
    P.pg.render({ canvasContext: P.tc.getContext("2d"), viewport: vp }).promise.catch(function () {});
  }

  // ------------------------------------------------------------------ clinic logo
  var logoCache = {};
  function loadLogo(c) {        // -> Promise of {url (PNG data URL), w, h}, transparent edges trimmed, at most 320 px
    if (!c) return Promise.resolve(null);
    if (logoCache[c.id]) return logoCache[c.id];
    logoCache[c.id] = new Promise(function (ok) {
      var img = new Image();
      img.onload = function () {
        try {
          var W = img.naturalWidth, Hh = img.naturalHeight, cv = document.createElement("canvas"); cv.width = W; cv.height = Hh;
          var cx = cv.getContext("2d"); cx.drawImage(img, 0, 0);
          var d = cx.getImageData(0, 0, W, Hh).data, x0 = W, y0 = Hh, x1 = -1, y1 = -1;
          for (var y = 0; y < Hh; y += 2) for (var x = 0; x < W; x += 2) if (d[(y * W + x) * 4 + 3] > 24) {
            if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
          }
          if (x1 < 0) { x0 = 0; y0 = 0; x1 = W - 1; y1 = Hh - 1; }
          var cw = x1 - x0 + 2, ch = y1 - y0 + 2, k = Math.min(1, 320 / Math.max(cw, ch));
          var out = document.createElement("canvas"); out.width = Math.round(cw * k); out.height = Math.round(ch * k);
          var ox = out.getContext("2d"); ox.imageSmoothingQuality = "high"; ox.drawImage(cv, x0, y0, cw, ch, 0, 0, out.width, out.height);
          ok({ url: out.toDataURL("image/png"), w: out.width, h: out.height });
        } catch (e) { ok(null); }
      };
      img.onerror = function () { delete logoCache[c.id]; ok(null); };
      img.src = c.logo;
    });
    return logoCache[c.id];
  }
  function firstOn() { for (var i = 0; i < pages.length; i++) if (!S.off[i]) return pages[i]; return null; }
  // Seal size and spot (PDF points, top-left origin): the highest clear spot at the right edge, else the top-most, then
  // right-most clear spot in the top right of the page,
  // clear of text, fill-in boxes, the credit line and anything drawn there (pictures, rules, the page's own logo), on one
  // plain background color, found on a small white-background render of the page. Falls back to the top right corner on a white card.
  function pageMask(P) {
    if (P.maskP) return P.maskP;
    P.maskP = Promise.resolve().then(function () {
      var vp = P.pg.getViewport({ scale: 1 }), cv = document.createElement("canvas");
      cv.width = Math.ceil(vp.width); cv.height = Math.ceil(vp.height);
      var cx = cv.getContext("2d"); cx.fillStyle = "#fff"; cx.fillRect(0, 0, cv.width, cv.height);
      return P.pg.render({ canvasContext: cx, viewport: vp, annotationMode: pdfjsLib.AnnotationMode.ENABLE_FORMS }).promise.then(function () {
        P.mask = { w: cv.width, h: cv.height, d: cx.getImageData(0, 0, cv.width, cv.height).data };
      });
    }).catch(function () { P.mask = null; });
    return P.maskP;
  }
  function logoBox(P, lg) {
    var pad = 5, busy = (P.txt || []).concat(P.wr || [], P.prot || []), M = P.mask, hgt, wid;
    function size(k) {
      // Dec 16 2026 (William): 25% bigger than the first version (was 40-56 pt, 8% of the page width)
      hgt = Math.max(50, Math.min(70, P.w * 0.1)) * k; wid = hgt * lg.w / lg.h;
      if (wid > hgt * 1.7) { wid = hgt * 1.7; hgt = wid * lg.h / lg.w; }
    }
    function clear(x, y) {
      if (x < 12 || y < 12 || x + wid > P.w - 12 || y + hgt > P.h - 12) return false;
      for (var i = 0; i < busy.length; i++) {
        var q = busy[i];
        if (x - pad < q[0] + q[2] && x + wid + pad > q[0] && y - pad < q[1] + q[3] && y + hgt + pad > q[1]) return false;
      }
      if (M) {
        var x0 = Math.max(0, Math.floor(x - pad)), x1 = Math.min(M.w - 1, Math.ceil(x + wid + pad)),
            y0 = Math.max(0, Math.floor(y - pad)), y1 = Math.min(M.h - 1, Math.ceil(y + hgt + pad));
        // one plain background color under the seal (white paper or a flat colored band), nothing drawn on it
        var r0 = (y0 * M.w + x0) * 4, R = M.d[r0], G = M.d[r0 + 1], B = M.d[r0 + 2];
        for (var yy = y0; yy <= y1; yy += 2) for (var xx = x0; xx <= x1; xx += 2) {
          var o = (yy * M.w + xx) * 4;
          if (Math.abs(M.d[o] - R) > 12 || Math.abs(M.d[o + 1] - G) > 12 || Math.abs(M.d[o + 2] - B) > 12) return false;
        }
      }
      return true;
    }
    function box(x, y) { return { x: x, y: y, w: wid, h: hgt }; }
    var x, y, k, xr;
    size(1); xr = P.w - 24 - wid;
    for (y = 18; y <= 110; y += 3) if (clear(xr, y)) return box(xr, y);           // the right edge first
    for (y = 18; y <= Math.min(170, P.h * 0.22); y += 3)                           // then the top right
      for (x = xr; x >= P.w * 0.55; x -= 6) if (clear(x, y)) return box(x, y);
    for (k = 1; k >= 0.7; k -= 0.15) {                                             // then a smaller seal, wider search:
      size(k); xr = P.w - 24 - wid;                                                // top third, then the bottom strip
      for (y = 14; y <= P.h * 0.3; y += 3) for (x = xr; x >= P.w * 0.3; x -= 6) if (clear(x, y)) return box(x, y);
      for (y = P.h - 24 - hgt; y >= P.h * 0.8; y -= 3) for (x = xr; x >= P.w * 0.3; x -= 6) if (clear(x, y)) return box(x, y);
    }
    size(1); xr = P.w - 24 - wid;
    var b = box(xr, 18); b.tight = true; return b;
  }
  var logoReq = 0;
  function showClinicLogo() {
    var c = clinicFor($("#hp-n-clinic").value), st = $("#hp-clinic-logo"), my = ++logoReq;
    document.querySelectorAll(".hp-clogo").forEach(function (n) { n.remove(); });
    if (!c) {
      // Dec 16 2026 (William): the page is public, so the clinic codes are not listed here; a known code still stamps its logo
      st.textContent = "";
      st.classList.remove("on"); sideState(); return;
    }
    var P0 = firstOn();
    Promise.all([loadLogo(c), P0 ? pageMask(P0) : null]).then(function (r) {
      var lg = r[0];
      if (my !== logoReq) return;
      if (!lg) { st.textContent = "The " + c.name + " logo could not be loaded. Check your connection and type the clinic again."; st.classList.remove("on"); sideState(); return; }
      var P = firstOn();
      st.innerHTML = '<img src="' + lg.url + '" alt=""><span><b>' + c.name + "</b> logo will be stamped on " +
        (P ? "page " + (P.i + 1) : "the first page") + (S.notesOn ? " and the Clinician notes page" : "") + ".</span>";
      st.classList.add("on"); sideState();
      if (!P) return;
      var b = logoBox(P, lg), n = el("img", { class: "hp-clogo", src: lg.url, alt: c.name + " logo (will be printed)" });
      n.style.left = "calc(var(--k) * " + b.x.toFixed(1) + "px)"; n.style.top = "calc(var(--k) * " + b.y.toFixed(1) + "px)";
      n.style.width = "calc(var(--k) * " + b.w.toFixed(1) + "px)"; n.style.height = "calc(var(--k) * " + b.h.toFixed(1) + "px)";
      P.div.appendChild(n);
    });
  }

  // ------------------------------------------------------------------ output
  var PL;
  function lib() { return PL ? Promise.resolve(PL) : loadScript(CFG.pdflib).then(function () { PL = window.PDFLib; return PL; }); }
  function safe(font, s) {
    s = String(s || "").replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/[–—]/g, "-").replace(/…/g, "...").replace(/₱/g, "PHP ");
    var out = "";
    for (var i = 0; i < s.length; i++) { var ch = s[i]; if (ch === "\n") { out += ch; continue; } try { font.encodeText(ch); out += ch; } catch (e) { out += "?"; } }
    return out;
  }
  function wrap(font, text, size, maxW) {
    var lines = [];
    String(text).split("\n").forEach(function (para) {
      var words = para.split(/\s+/), line = "";
      words.forEach(function (w) {
        var t = line ? line + " " + w : w;
        if (font.widthOfTextAtSize(t, size) <= maxW || !line) line = t; else { lines.push(line); line = w; }
      });
      lines.push(line);
    });
    return lines;
  }

  function build() {
    var clinic = clinicFor((readNotes().clinic || ""));
    var P0 = clinic && firstOn();
    return Promise.all([lib(), loadLogo(clinic), P0 ? pageMask(P0) : null]).then(function (r0) {
      var L = r0[0], logo = r0[1];
      return L.PDFDocument.load(bytes.slice(0), { ignoreEncryption: true, updateMetadata: false }).then(function (doc) {
        return Promise.all([doc.embedFont(L.StandardFonts.Helvetica), doc.embedFont(L.StandardFonts.HelveticaBold),
          logo ? doc.embedPng(logo.url) : null]).then(function (F) {
          var helv = F[0], bold = F[1], seal = F[2];
          // 1) form fields, then flatten so the printout shows the values
          try {
            var form = doc.getForm();
            Object.keys(S.fields).forEach(function (name) {
              var v = S.fields[name], f;
              try { f = form.getField(name); } catch (e) { return; }
              try {
                if (f instanceof L.PDFTextField) { f.setText(safe(helv, v)); }
                else if (f instanceof L.PDFCheckBox) { if (v) f.check(); else f.uncheck(); }
                else if (f instanceof L.PDFRadioGroup) { if (v) f.select(v); }
                else if (f instanceof L.PDFDropdown || f instanceof L.PDFOptionList) { if (v) f.select(v); }
              } catch (e) { /* a value the field refuses: leave it */ }
            });
            try { form.updateFieldAppearances(helv); } catch (e) { /* keep going */ }
            try { form.flatten({ updateFieldAppearances: false }); } catch (e) { /* not flattenable: values stay in the boxes */ }
          } catch (e) { /* no form */ }
          // 2) marks
          var dpages = doc.getPages();
          S.items.forEach(function (it) {
            var P = pages[it.page], pg = dpages[it.page]; if (!P || !pg) return;
            var X = function (x) { return P.x0 + x; }, Y = function (y) { return P.y0 + P.h - y; };
            var col = function (c) { var h = hex(c); return L.rgb(h[0], h[1], h[2]); };
            if (it.type === "ink" || it.type === "hl") {
              strokes(P, it).forEach(function (pts) {
                if (pts.length === 1) pts = [pts[0], [pts[0][0] + 0.2, pts[0][1]]];
                var d = "M " + pts.map(function (p) { return p[0].toFixed(2) + " " + p[1].toFixed(2); }).join(" L ");
                pg.drawSvgPath(d, { x: P.x0, y: P.y0 + P.h, borderColor: col(it.color), borderWidth: it.width, borderLineCap: L.LineCapStyle.Round,
                  borderOpacity: it.type === "hl" ? 0.4 : 1, blendMode: it.type === "hl" ? L.BlendMode.Multiply : undefined });
              });
            } else if (it.type === "note" || it.type === "text") {
              var f = it.bold ? bold : helv, pad = it.type === "note" ? 4 : 2, lh = it.size * 1.2;
              var lines = wrap(f, safe(f, it.text || ""), it.size, it.w - pad * 2);
              var hgt = Math.max(it.h, lines.length * lh + pad * 2);
              if (it.type === "note") pg.drawRectangle({ x: X(it.x), y: Y(it.y + hgt), width: it.w, height: hgt, color: L.rgb(0.996, 0.953, 0.655), borderColor: L.rgb(0.83, 0.69, 0.02), borderWidth: 0.8 });
              lines.forEach(function (ln, k) { pg.drawText(ln, { x: X(it.x + pad), y: Y(it.y + pad + it.size * 0.95 + k * lh), size: it.size, font: f, color: col(it.color) }); });
            } else if (it.type === "stamp") {
              var c = col(it.color);
              if (it.kind === "check") pg.drawSvgPath("M 5 15 L 11 21 L 23 7", { x: X(it.x), y: Y(it.y), scale: it.w / 28, borderColor: c, borderWidth: 3.5, borderLineCap: L.LineCapStyle.Round });
              else if (it.kind === "circle") pg.drawEllipse({ x: X(it.x + it.w / 2), y: Y(it.y + it.h / 2), xScale: it.w / 2 - 2, yScale: it.h / 2 - 2, borderColor: c, borderWidth: 2.2 });
              else if (it.kind === "arrow") pg.drawSvgPath("M 3 14 L 57 14 M 45 4 L 57 14 L 45 24", { x: X(it.x), y: Y(it.y), scale: it.w / 64, borderColor: c, borderWidth: 3, borderLineCap: L.LineCapStyle.Round });
              else {
                var lab = { foryou: "FOR YOU", important: "IMPORTANT", ask: "ASK US ABOUT THIS" }[it.kind];
                pg.drawRectangle({ x: X(it.x), y: Y(it.y + it.h), width: it.w, height: it.h, borderColor: c, borderWidth: 1.8 });
                var tw = bold.widthOfTextAtSize(lab, 10);
                pg.drawText(lab, { x: X(it.x + (it.w - tw) / 2), y: Y(it.y + it.h / 2 + 3.5), size: 10, font: bold, color: c });
              }
            }
          });
          // 2b) clinic logo on the first printed page
          var P1 = seal && firstOn();
          if (P1) {
            var lb = logoBox(P1, logo), pg1 = doc.getPages()[P1.i];
            if (lb.tight) pg1.drawRectangle({ x: P1.x0 + lb.x - 3, y: P1.y0 + P1.h - lb.y - lb.h - 3, width: lb.w + 6, height: lb.h + 6, color: L.rgb(1, 1, 1) });
            pg1.drawImage(seal, { x: P1.x0 + lb.x, y: P1.y0 + P1.h - lb.y - lb.h, width: lb.w, height: lb.h });
          }
          // 3) Clinician notes page
          if (S.notesOn) notesPage(L, doc, helv, bold, seal ? { img: seal, w: logo.w, h: logo.h, name: clinic.name } : null);
          // 4) drop the unticked pages (from the end, so indexes stay valid)
          Object.keys(S.off).map(Number).sort(function (a, b) { return b - a; }).forEach(function (i) { if (i < doc.getPageCount()) doc.removePage(i); });
          if (!doc.getPageCount()) throw new Error("Choose at least one page.");
          doc.setModificationDate(new Date());
          return doc.save();
        });
      });
    });
  }
  function notesPage(L, doc, helv, bold, seal) {
    var last = pages[pages.length - 1], W = last ? last.w : 595.28, Hh = last ? last.h : 841.89;
    var pg = doc.addPage([W, Hh]), n = readNotes(), m = 48, y = Hh - m, ink = L.rgb(0.12, 0.16, 0.22), rule = L.rgb(0.75, 0.72, 0.62), gold = L.rgb(0.57, 0.44, 0.04);
    function txt(s, x, yy, size, f, c) { pg.drawText(safe(f || helv, s), { x: x, y: yy, size: size || 10.5, font: f || helv, color: c || ink }); }
    pg.drawRectangle({ x: 0, y: Hh - 10, width: W, height: 10, color: gold });
    if (seal) {                       // clinic seal top right; a typed short code prints as the clinic's full name
      var sh = 72, sw_ = Math.min(sh * seal.w / seal.h, 125); sh = sw_ * seal.h / seal.w;   // 25% bigger, top raised to stay clear of the rows
      pg.drawImage(seal.img, { x: W - m - sw_, y: Hh - 18 - sh, width: sw_, height: sh });
      if (clinicKey(n.clinic) !== clinicKey(seal.name)) n.clinic = seal.name;
    }
    txt("Clinician notes", m, y - 18, 22, bold); y -= 30;
    txt("For: " + H.t, m, y - 12, 10.5, helv, L.rgb(0.3, 0.33, 0.38)); y -= 30;
    function row(label, val, wFrac, x0) {
      x0 = x0 || m; var w = (W - 2 * m) * (wFrac || 1);
      txt(label, x0, y - 10, 9, bold, L.rgb(0.35, 0.3, 0.2));
      if (val) txt(val, x0, y - 26, 11.5);
      pg.drawLine({ start: { x: x0, y: y - 30 }, end: { x: x0 + w - 10, y: y - 30 }, thickness: 0.7, color: rule });
    }
    row("PATIENT'S NAME", n.patient, 0.62); row("DATE", fmtDate(n.date), 0.38, m + (W - 2 * m) * 0.62); y -= 44;
    row("CLINICIAN", n.clin, 0.5); row("CLINIC", n.clinic, 0.5, m + (W - 2 * m) * 0.5); y -= 50;
    txt("YOUR TARGETS", m, y - 10, 11, bold, gold); y -= 22;
    TARGETS.forEach(function (t, k) {
      var col = k % 2, x0 = m + col * (W - 2 * m) / 2;
      row(t[1].toUpperCase(), n["t_" + t[0]], 0.5, x0);
      if (col === 1 || k === TARGETS.length - 1) y -= 42;
    });
    y -= 6;
    function block(label, val, lines) {
      txt(label, m, y - 10, 11, bold, gold); y -= 18;
      var ls_ = wrap(helv, safe(helv, val || ""), 11, W - 2 * m), rows = Math.max(lines, ls_.length);
      for (var k = 0; k < rows; k++) {
        if (ls_[k]) txt(ls_[k], m, y - 14, 11);
        pg.drawLine({ start: { x: m, y: y - 18 }, end: { x: W - m, y: y - 18 }, thickness: 0.6, color: rule }); y -= 22;
      }
      y -= 10;
    }
    block("MEDICINES TO NOTE", n.meds, 4);
    block("NEXT VISIT", n.next, 1);
    if (y > 120) block("OTHER NOTES", n.other, Math.max(2, Math.floor((y - 90) / 22) - 1));
    txt("Education, not personal medical advice. Follow the plan your care team agreed with you.", m, 50, 8.5, helv, L.rgb(0.35, 0.38, 0.42));
    txt("© renalcarematters.com", W - m - bold.widthOfTextAtSize("© renalcarematters.com", 9), 34, 9, bold, L.rgb(0.35, 0.38, 0.42));
  }

  // Dec 9 2026 (Dr. Rivero: "Share button of pdf needs a note when shared"): the message that goes with the file.
  function shareNote() {
    var site = "https://renalcarematters.com";
    return H.t + "\n\nA free patient handout from Renal Care Matters." +
      (H.guide ? "\nRead the full guide: " + site + "/guides/" + H.guide : "") +
      "\nMore handouts: " + site + "/downloads/";
  }
  function fname() { return slug + "-" + todayIso() + ".pdf"; }
  function busy(on, msg) { ["#hp-print", "#hp-save", "#hp-share"].forEach(function (s) { $(s).disabled = on; }); if (msg) status(msg); }
  var isIOS = /iP(ad|hone|od)/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);

  function doSave() {
    if (!bytes) return; busy(true, "Preparing the PDF…");
    build().then(function (out) {
      var url = URL.createObjectURL(new Blob([out], { type: "application/pdf" }));
      var a = el("a", { href: url, download: fname() }); document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(url); }, 60000);
      busy(false, "Saved as " + fname() + ".");
    }).catch(function (e) { busy(false); status("Could not make the PDF: " + (e && e.message || e), true); });
  }
  function doPrint() {
    if (!bytes) return;
    var win = isIOS ? window.open("", "_blank") : null;      // opened inside the tap, filled when the PDF is ready
    busy(true, "Preparing the PDF for printing…");
    build().then(function (out) {
      var url = URL.createObjectURL(new Blob([out], { type: "application/pdf" }));
      busy(false, "Opening the print dialog… Choose A4 and Actual size (100%).");
      if (win) { win.location.href = url; return; }
      var fr = $("#hp-frame");
      if (fr) fr.remove();
      fr = el("iframe", { id: "hp-frame", title: "Print preview", style: "position:fixed;right:0;bottom:0;width:1px;height:1px;border:0;opacity:0" });
      fr.onload = function () {
        setTimeout(function () {
          try { fr.contentWindow.focus(); fr.contentWindow.print(); }
          catch (e) { window.open(url, "_blank"); }
        }, 250);
      };
      fr.src = url; document.body.appendChild(fr);
    }).catch(function (e) { if (win) win.close(); busy(false); status("Could not make the PDF: " + (e && e.message || e), true); });
  }

  // Print / Save PDF menu: full pages or a folded booklet (portrait handouts; booklets need 3+ printed pages, as on /downloads/)
  function outCount() { return pages.length - Object.keys(S.off).length + (S.notesOn ? 1 : 0); }
  function canBooklet() { return pages.length && pages[0].h > pages[0].w && window.rcmBooklet && window.rcmBooklet.open; }
  // a booklet's outside is the first and last printed page: true when either one carries something entered for this patient
  function outsideMarked() {
    var on = pages.filter(function (P) { return !S.off[P.i]; }), ends = [on[0], on[on.length - 1]].filter(Boolean).map(function (P) { return P.i; });
    if (S.items.some(function (it) { return ends.indexOf(it.page) >= 0; })) return true;
    return Object.keys(S.fields).some(function (k) { var v = S.fields[k], on_ = fieldPages[k]; return v && !(on_ && !on_.some(function (i) { return ends.indexOf(i) >= 0; })); });
  }
  function openBooklet(btn) {
    var c = clinicFor(readNotes().clinic || "");
    window.rcmBooklet.open({ title: H.t, slug: slug, pages: outCount(), opener: btn, getBytes: build, notesLast: S.notesOn, wrap: outsideMarked(),
      note: "Made from the copy you are preparing: your filled-in boxes, marks, chosen pages" + (S.notesOn ? ", the Clinician notes page" : "") +
        (c ? " and the " + c.name + " logo" : "") + " are included." });
  }
  var menu = null, menuFor = null;
  function closeMenu(refocus) {
    if (!menu || menu.hidden) return;
    menu.hidden = true; if (menuFor) { menuFor.setAttribute("aria-expanded", "false"); if (refocus) menuFor.focus(); }
  }
  function openMenu(btn, kind) {
    if (!bytes) return;
    if (!canBooklet()) { if (kind === "print") doPrint(); else doSave(); return; }
    if (!menu) {
      menu = el("div", { id: "hp-menu", class: "hp-menu", role: "menu" }); menu.hidden = true; document.body.appendChild(menu);
      menu.addEventListener("click", function (e) {
        var b = e.target.closest("[data-act]"); if (!b || b.disabled) return;
        var act = b.getAttribute("data-act"), from = menuFor; closeMenu(false);
        if (act === "print") doPrint(); else if (act === "save") doSave(); else openBooklet(from);
      });
      menu.addEventListener("keydown", function (e) {
        var its = [].slice.call(menu.querySelectorAll("[data-act]:not([disabled])")), i = its.indexOf(document.activeElement);
        if (e.key === "Escape") { e.preventDefault(); closeMenu(true); }
        else if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); its[(i + (e.key === "ArrowDown" ? 1 : its.length - 1)) % its.length].focus(); }
        else if (e.key === "Tab") closeMenu(false);
      });
      document.addEventListener("pointerdown", function (e) { if (menu && !menu.hidden && !menu.contains(e.target) && !(menuFor && menuFor.contains(e.target))) closeMenu(false); });
      window.addEventListener("resize", function () { closeMenu(false); });
      window.addEventListener("scroll", function () { if (menu && !menu.hidden) place(); }, { passive: true });
    }
    if (!menu.hidden && menuFor === btn) { closeMenu(true); return; }
    var n = outCount(), ok = n >= 3, bk = ok ? "Two pages on each side of " + "A4 or Letter, fold and staple" : "Needs 3 or more pages (" + n + " chosen)";
    menu.innerHTML = kind === "print"
      ? '<button type="button" role="menuitem" data-act="print">' + ic("print") + "<span><b>Print full pages</b><small>One handout page per sheet, " + n + " page" + (n === 1 ? "" : "s") + "</small></span></button>" +
        '<button type="button" role="menuitem" data-act="booklet"' + (ok ? "" : " disabled") + ">" + ic("book") + "<span><b>Print as a booklet</b><small>" + bk + "</small></span></button>"
      : '<button type="button" role="menuitem" data-act="save">' + ic("save") + "<span><b>Save full-size PDF</b><small>The handout as you prepared it</small></span></button>" +
        '<button type="button" role="menuitem" data-act="booklet"' + (ok ? "" : " disabled") + ">" + ic("book") + "<span><b>Save as a booklet PDF</b><small>" + bk + "</small></span></button>";
    if (menuFor && menuFor !== btn) menuFor.setAttribute("aria-expanded", "false");
    menuFor = btn; btn.setAttribute("aria-expanded", "true"); menu.setAttribute("aria-label", kind === "print" ? "Print options" : "Save options");
    menu.hidden = false; place();
    menu.querySelector("[data-act]").focus();
  }
  function place() {
    var r = menuFor.getBoundingClientRect(), mw = Math.min(340, window.innerWidth - 16);
    menu.style.width = mw + "px";
    menu.style.left = Math.max(8, Math.min(r.right - mw, window.innerWidth - mw - 8)) + "px";
    menu.style.top = (r.bottom + 6) + "px";
  }
  ["#hp-print", "#hp-save"].forEach(function (id) {
    var b = $(id); b.setAttribute("aria-haspopup", "menu"); b.setAttribute("aria-expanded", "false");
    b.addEventListener("click", function () { openMenu(b, id === "#hp-print" ? "print" : "save"); });
  });
  $("#hp-share").addEventListener("click", function () {
    if (!bytes) return; var t0 = Date.now(); busy(true, "Preparing the PDF…");
    build().then(function (out) {
      var file = new File([out], fname(), { type: "application/pdf" });
      busy(false);
      function go() {
        navigator.share({ files: [file], title: H.t, text: shareNote() }).then(function () { status("Shared."); }, function (e) {
          if (e && e.name === "AbortError") { status(""); return; }
          if (e && e.name === "NotAllowedError") {
            status('The PDF is ready. <button type="button" class="hp-b main" id="hp-share-now">Share now</button>');
            $("#hp-share-now").addEventListener("click", go); return;
          }
          status("This device could not share the file. Use Save PDF instead.", true);
        });
      }
      var active = navigator.userActivation ? navigator.userActivation.isActive : Date.now() - t0 < 1000;
      if (active) go();
      else { status('The PDF is ready. <button type="button" class="hp-b main" id="hp-share-now">Share now</button>'); $("#hp-share-now").addEventListener("click", go); }
    }).catch(function (e) { busy(false); status("Could not make the PDF: " + (e && e.message || e), true); });
  });

  // test hook (headless checks): window.__hp exposes the state, never used by the page itself
  window.__hp = { S: S, pages: pages, build: build, clinicFor: clinicFor, logoBox: logoBox };
})();
