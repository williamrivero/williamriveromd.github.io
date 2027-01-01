/* Print booklet: folded A4 booklets from the handout PDFs (Dec 11 2026, Dr. Rivero: "a booklet print button using a folded
   A4 size"). Edit this file, then run tools/handouts/build_handouts_index.py (fingerprints it as handout-booklet.<hash>.js).

   A "Print booklet" button on a handout card (.ho-bk, data-pdf / data-title / data-slug / data-pages) opens a dialog: paper
   (A4, default, or Letter), the folding steps, "Make booklet PDF". Everything happens in the browser with pdf-lib (loaded on
   first use from the script tag's data-pdflib): each handout page is scaled onto half of a landscape sheet (A4 -> A5 pages,
   Letter -> half-letter), in saddle-stitch order, so the double-sided stack folds and staples into a booklet. The page
   count is padded to a multiple of 4 with ruled "Notes" pages placed before the last page, so the handout's own last page
   stays on the back cover. Fillable forms are flattened first, so a copy filled in and saved on the device (the "use my
   own copy" file picker) prints with its entries. Nothing is uploaded.

   Duplex flip (Dec 11 2026, Dr. Rivero: "I use a duplex printer ... back pages are top side down"): the sheets are made for
   flip-on-short-edge. Printers that only flip on the long edge (or ignore the setting for landscape) print the backs upside
   down, so the "Long edge" choice turns every back side 180 degrees. The choice is remembered (localStorage rcm-booklet-flip).

   window.rcmBooklet.order(n) and .impose(bytes, {paper}) are exposed for tests.

   Prepare & print (Dec 16 2026, Dr. Rivero: "When the user presses print in the top toolbar, can we also have the option for
   booklet printing/saving come up?"): window.rcmBooklet.open({title, slug, pages, getBytes, opener}) opens the same dialog
   for the copy being prepared. getBytes() returns a promise of that PDF (filled boxes, marks, notes page, clinic logo), so the
   "use my own copy" picker is hidden there. */
(function () {
  "use strict";
  var SCRIPT = document.currentScript;
  var PDFLIB = (SCRIPT && SCRIPT.getAttribute("data-pdflib")) || "/assets/vendor/pdf-lib-1.17.1/pdf-lib.min.js";
  var PAPER = {
    a4: { w: 841.89, h: 595.28, label: "A4", half: "A5" },
    letter: { w: 792, h: 612, label: "Letter", half: "half-letter" }
  };
  var MARGIN = 9; // points kept clear inside each half, for printers that cannot print to the edge

  /* Reading order padded to a multiple of 4: blanks (null) go before the last page so it stays the back cover. */
  /* Personal copies (Jan 1 2027): nothing written for one patient may land on the outside of the folded booklet.
     o.notesLast: the last page is the Clinician notes page, so it goes inside, just before the handout's own last page.
     o.wrap: the handout's first or last page carries entries (or the copy came from a file, so we cannot tell): a neutral front
     and back cover go around everything. "front" and "back" stand for those covers. */
  function order(n, o) {
    o = o || {};
    var pages = [], i, m = n + (o.wrap ? 2 : 0), total = Math.max(4, Math.ceil(m / 4) * 4), blanks = total - m;
    for (i = 0; i < n; i++) pages.push(i);
    if (o.wrap) {
      pages.unshift("front");
      for (i = 0; i < blanks; i++) pages.push(null);
      pages.push("back");
    } else if (o.notesLast && n >= 3) {
      pages.pop();
      var own = pages.pop();
      pages.push(n - 1);
      for (i = 0; i < blanks; i++) pages.push(null);
      pages.push(own);
    } else if (blanks && n >= 2) {
      var last = pages.pop();
      for (i = 0; i < blanks; i++) pages.push(null);
      pages.push(last);
    } else {
      for (i = 0; i < blanks; i++) pages.push(null);
    }
    var sides = [];
    for (i = 0; i < total / 4; i++) {
      sides.push([pages[total - 1 - 2 * i], pages[2 * i]]);          // front of sheet i: left, right
      sides.push([pages[2 * i + 1], pages[total - 2 - 2 * i]]);      // back of sheet i: left, right
    }
    return { total: total, blanks: blanks, sheets: total / 4, sides: sides };
  }

  var libP = null;
  function lib() {
    if (window.PDFLib) return Promise.resolve(window.PDFLib);
    if (libP) return libP;
    libP = new Promise(function (ok, no) {
      var s = document.createElement("script");
      s.src = PDFLIB; s.async = true;
      s.onload = function () { window.PDFLib ? ok(window.PDFLib) : no(new Error("pdf-lib did not load")); };
      s.onerror = function () { libP = null; no(new Error("pdf-lib did not load")); };
      document.head.appendChild(s);
    });
    return libP;
  }

  function notesPage(L, page, x, w, h, font, bold) {
    var gray = L.rgb(0.62, 0.66, 0.72), ink = L.rgb(0.12, 0.22, 0.39);
    var left = x + 34, right = x + w - 34, top = h - 46;
    page.drawText("Notes", { x: left, y: top, size: 15, font: bold, color: ink });
    for (var y = top - 30; y > 58; y -= 22) {
      page.drawLine({ start: { x: left, y: y }, end: { x: right, y: y }, thickness: 0.5, color: gray });
    }
    var credit = "© renalcarematters.com";
    page.drawText(credit, { x: x + (w - font.widthOfTextAtSize(credit, 7.5)) / 2, y: 30, size: 7.5, font: font, color: gray });
  }

  function coverPage(L, page, kind, x, w, h, font, bold) {
    var ink = L.rgb(0.12, 0.22, 0.39), gray = L.rgb(0.35, 0.4, 0.48), cx = x + w / 2;
    function mid(s, y, size, f, c) { page.drawText(s, { x: cx - f.widthOfTextAtSize(s, size) / 2, y: y, size: size, font: f, color: c }); }
    if (kind === "front") {
      mid("Your kidney care booklet", h * 0.6, 20, bold, ink);
      mid("The pages inside are personal. Please keep them private.", h * 0.6 - 26, 10.5, font, gray);
    }
    mid("\u00a9 renalcarematters.com", 30, 7.5, font, gray);
  }

  function impose(bytes, opts) {
    opts = opts || {};
    var paper = PAPER[opts.paper] || PAPER.a4;
    return lib().then(function (L) {
      return L.PDFDocument.load(bytes, { ignoreEncryption: true }).then(function (src) {
        try { src.getForm().flatten({ updateFieldAppearances: false }); } catch (e) { /* no form, or one pdf-lib cannot flatten */ }
        return L.PDFDocument.create().then(function (out) {
          var n = src.getPageCount(), plan = order(n, opts);
          return Promise.all([out.embedPages(src.getPages()), out.embedFont(L.StandardFonts.Helvetica), out.embedFont(L.StandardFonts.HelveticaBold)])
            .then(function (r) {
              var emb = r[0], font = r[1], bold = r[2], hw = paper.w / 2, tick = L.rgb(0.75, 0.78, 0.82);
              plan.sides.forEach(function (side, s) {
                var page = out.addPage([paper.w, paper.h]);
                side.forEach(function (idx, k) {
                  var x0 = k * hw;
                  if (idx === null) { notesPage(L, page, x0, hw, paper.h, font, bold); return; }
                  if (idx === "front" || idx === "back") { coverPage(L, page, idx, x0, hw, paper.h, font, bold); return; }
                  var e = emb[idx], sc = Math.min((hw - 2 * MARGIN) / e.width, (paper.h - 2 * MARGIN) / e.height);
                  var w = e.width * sc, h = e.height * sc;
                  page.drawPage(e, { x: x0 + (hw - w) / 2, y: (paper.h - h) / 2, width: w, height: h });
                });
                if (s % 2 === 0) { // fold marks on the front of each sheet, outside the page area
                  page.drawLine({ start: { x: hw, y: paper.h }, end: { x: hw, y: paper.h - 6 }, thickness: 0.4, color: tick });
                  page.drawLine({ start: { x: hw, y: 0 }, end: { x: hw, y: 6 }, thickness: 0.4, color: tick });
                }
              });
              return opts.flip === "long" ? turnBacks(L, out) : out;
            })
            .then(function (out) {
              if (opts.title) out.setTitle(opts.title + " (booklet, " + paper.label + ")");
              out.setAuthor("renalcarematters.com");
              out.setCreator("renalcarematters.com Print booklet");
              out.setProducer("pdf-lib");
              return out.save().then(function (b) { return { bytes: b, plan: plan, paper: paper, flip: opts.flip === "long" ? "long" : "short" }; });
            });
        });
      });
    });
  }

  /* Long-edge duplex: copy the imposed sheets, turning every back side (odd index) 180 degrees about its center. */
  function turnBacks(L, doc) {
    return doc.save().then(function (b) { return L.PDFDocument.load(b); }).then(function (made) {
      return L.PDFDocument.create().then(function (out) {
        return out.embedPages(made.getPages()).then(function (emb) {
          emb.forEach(function (e, i) {
            var page = out.addPage([e.width, e.height]);
            if (i % 2) page.drawPage(e, { x: e.width, y: e.height, width: e.width, height: e.height, rotate: L.degrees(180) });
            else page.drawPage(e, { x: 0, y: 0, width: e.width, height: e.height });
          });
          return out;
        });
      });
    });
  }

  window.rcmBooklet = { order: order, impose: impose, paper: PAPER, open: function (o) { openWith(o || {}); } };

  /* ------------------------------------------------------------------ dialog */
  var dlg, cur = null, lastUrl = null, opener = null;
  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (html != null) e.innerHTML = html;
    return e;
  }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }


  /* Dialog styles (Dec 11 2026: moved here from build_handouts_index.py so the /handouts/<name> pages, which load this
     script too, get them; every control is a 44 px+ touch target, Dr. Rivero: "too small for finger"). */
  var CSS =
    '#hb-dlg{width:min(560px,calc(100vw - 24px));max-height:calc(100vh - 32px);overflow:auto;border:1px solid var(--border,#d8dee8);border-radius:18px;padding:22px 22px 18px;background:var(--card,#fff);color:var(--text,#1e2a38);box-shadow:0 18px 60px rgba(15,30,46,.28);}' +
    '#hb-dlg::backdrop{background:rgba(15,21,32,.55);}' +
    '#hb-dlg .hb-x{position:absolute;top:8px;right:8px;margin:0;}' +
    '#hb-dlg .hb-x button{width:48px;height:48px;border-radius:14px;border:1px solid var(--border,#d8dee8);background:var(--card,#fff);color:var(--text,#1e2a38);font:400 28px/1 system-ui,sans-serif;cursor:pointer;}' +
    '#hb-dlg .hb-k{margin:0 0 4px;font:800 11.5px/1 Inter,system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#6b4a00;}' +
    'html[data-theme~="dark"] #hb-dlg .hb-k{color:#f3d27a;}' +
    '#hb-dlg h2{margin:0 54px 6px 0;font:800 20px/1.25 Inter,system-ui,sans-serif;color:var(--navy,#1f3864);}' +
    'html[data-theme~="dark"] #hb-dlg h2{color:#fff;}' +
    '#hb-dlg .hb-sum{margin:0 0 14px;color:var(--text-mid,#3d4a5c);font-size:15px;line-height:1.55;}' +
    '#hb-dlg .hb-paper{border:0;margin:0 0 14px;padding:0;min-width:0;display:flex;flex-wrap:wrap;gap:10px;}' +
    '#hb-dlg .hb-paper legend{font:800 12px/1 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--muted,#5b6777);margin-bottom:8px;padding:0;}' +
    '#hb-dlg .hb-paper label{flex:1 1 200px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;min-height:52px;padding:10px 14px;border:1px solid var(--border,#d8dee8);border-radius:12px;cursor:pointer;font-size:15px;}' +
    '#hb-dlg .hb-paper input{width:22px;height:22px;margin:0;flex:none;accent-color:#6b4a00;}' +
    'html[data-theme~="dark"] #hb-dlg .hb-paper input{accent-color:#f3d27a;}' +
    '#hb-dlg .hb-paper label:has(input:checked){border-color:#92710a;background:#fff8e6;}' +
    'html[data-theme~="dark"] #hb-dlg .hb-paper label:has(input:checked){background:rgba(243,210,122,.1);border-color:#e0a43a;}' +
    '#hb-dlg .hb-paper span{color:var(--muted,#5b6777);font-size:13.5px;flex:1 1 100%;padding-left:32px;margin-top:-4px;}' +
    '#hb-dlg .hb-steps{margin:0 0 10px;padding-left:22px;color:var(--text-mid,#3d4a5c);font-size:14.5px;line-height:1.55;}' +
    '#hb-dlg .hb-steps li{margin:0 0 6px;}' +
    '#hb-dlg .hb-note{margin:0 0 12px;padding:10px 12px;border-radius:12px;background:var(--soft,#f3f5f8);color:var(--text-mid,#3d4a5c);font-size:14px;line-height:1.5;}' +
    '#hb-dlg .hb-own{margin:0 0 16px;font-size:14.5px;color:var(--text-mid,#3d4a5c);border:1px solid var(--border,#d8dee8);border-radius:12px;}' +
    '#hb-dlg .hb-own summary{cursor:pointer;font-weight:700;color:var(--teal,#1A6B72);min-height:48px;display:flex;align-items:center;gap:10px;padding:8px 14px;list-style:none;}' +
    '#hb-dlg .hb-own summary::-webkit-details-marker{display:none;}' +
    '#hb-dlg .hb-own summary::before{content:"";flex:none;width:9px;height:9px;border:solid currentColor;border-width:0 2.5px 2.5px 0;transform:rotate(-45deg);transition:transform .15s;}' +
    '#hb-dlg .hb-own[open] summary::before{transform:rotate(45deg);}' +
    '#hb-dlg .hb-own[hidden],#hb-dlg .hb-prep[hidden]{display:none;}' +
    '#hb-dlg .hb-prep{margin:0 0 16px;padding:10px 12px;border-radius:12px;border:1px solid rgba(146,113,10,.45);background:#fff8e6;color:#4a3500;font-size:14px;line-height:1.5;}' +
    'html[data-theme~="dark"] #hb-dlg .hb-prep{background:rgba(243,210,122,.1);border-color:rgba(243,210,122,.45);color:#f3e2b0;}' +
    '#hb-dlg .hb-own p{margin:0 14px 10px;}' +
    '#hb-dlg .hb-own input[type=file]{display:block;width:calc(100% - 28px);margin:0 14px 14px;font-size:14.5px;color:var(--text-mid,#3d4a5c);}' +
    '#hb-dlg .hb-own input[type=file]::file-selector-button{min-height:44px;margin-right:12px;padding:10px 16px;border-radius:999px;border:2px solid rgba(146,113,10,.45);background:transparent;color:#5c3f00;font:700 14.5px/1 Inter,system-ui,sans-serif;cursor:pointer;}' +
    'html[data-theme~="dark"] #hb-dlg .hb-own input[type=file]::file-selector-button{color:#f3d27a;border-color:rgba(243,210,122,.5);}' +
    '#hb-dlg .hb-acts{display:grid;grid-template-columns:1fr 1fr;gap:12px;}' +
    '#hb-dlg .hb-b{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:52px;padding:12px 18px;border-radius:999px;font:700 16px/1.1 Inter,system-ui,sans-serif;text-align:center;text-decoration:none;border:2px solid rgba(146,113,10,.55);color:#5c3f00;background:transparent;cursor:pointer;}' +
    '#hb-dlg .hb-b svg{width:20px;height:20px;flex:none;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}' +
    '#hb-dlg .hb-b:hover{background:#fff8e6;}' +
    '#hb-dlg .hb-b.main{grid-column:1/-1;background:#6b4a00;border-color:#6b4a00;color:#fff;}' +
    '#hb-dlg .hb-b.main:hover{background:#7f5a06;}' +
    '#hb-dlg .hb-b[disabled]{opacity:.6;cursor:progress;}' +
    '#hb-dlg .hb-b[hidden]{display:none;}' +
    'html[data-theme~="dark"] #hb-dlg .hb-b{color:#f3d27a;border-color:rgba(243,210,122,.55);}' +
    'html[data-theme~="dark"] #hb-dlg .hb-b:hover{background:rgba(243,210,122,.1);}' +
    'html[data-theme~="dark"] #hb-dlg .hb-b.main{background:#f3d27a;border-color:#f3d27a;color:#1f1a12;}' +
    '#hb-dlg .hb-b:focus-visible,#hb-dlg .hb-x button:focus-visible,#hb-dlg .hb-own summary:focus-visible,#hb-dlg .hb-paper label:focus-within{outline:3px solid #b8860b;outline-offset:2px;}' +
    '#hb-dlg .hb-st{margin:12px 0 0;min-height:20px;font:600 14px/1.45 Inter,system-ui,sans-serif;color:var(--text-mid,#3d4a5c);}' +
    '#hb-dlg .hb-st:empty{margin:0;min-height:0;}' +
    '@media (max-width:600px){#hb-dlg{padding:18px 16px 14px;}#hb-dlg .hb-acts{grid-template-columns:1fr;}}';
  function addCss() {
    if (document.getElementById("hb-css")) return;
    var st = document.createElement("style");
    st.id = "hb-css"; st.textContent = CSS;
    document.head.appendChild(st);
  }
  var IC_PRINT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/></svg>';
  var IC_DL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 20h16"/></svg>';
  var IC_BOOK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 6c-2-1.5-5-2-8-2v14c3 0 6 .5 8 2 2-1.5 5-2 8-2V4c-3 0-6 .5-8 2zm0 0v14"/></svg>';

  function build() {
    addCss();
    dlg = el("dialog", { id: "hb-dlg", "aria-labelledby": "hb-h" });
    dlg.innerHTML =
      '<form method="dialog" class="hb-x"><button type="submit" aria-label="Close">×</button></form>' +
      '<p class="hb-k">Print booklet</p><h2 id="hb-h"></h2><p class="hb-sum" id="hb-sum"></p>' +
      '<fieldset class="hb-paper"><legend>Paper</legend>' +
      '<label><input type="radio" name="hb-paper" value="a4" checked> <b>A4</b> <span>folds to A5</span></label>' +
      '<label><input type="radio" name="hb-paper" value="letter"> <b>Letter</b> <span>8.5 × 11 in, folds to half-letter</span></label></fieldset>' +
      '<fieldset class="hb-paper hb-flip"><legend>Two-sided printing</legend>' +
      '<label><input type="radio" name="hb-flip" value="short" checked> <b>Flip on short edge</b> <span>most printers</span></label>' +
      '<label><input type="radio" name="hb-flip" value="long"> <b>Flip on long edge</b> <span>choose this if the back pages came out upside down</span></label></fieldset>' +
      '<ol class="hb-steps">' +
      '<li id="hb-s1"></li>' +
      '<li>Choose <b>Actual size</b> (100%). If your printer cuts off the edges, use <b>Fit to printable area</b>.</li>' +
      '<li>Keep the sheets in the order they come out, <b>fold the stack in half</b>, and staple twice on the fold. The small marks at the top and bottom edge show where to fold.</li>' +
      '<li>No two-sided printer? Print the <b>odd pages</b>, put the stack back in the tray, then print the <b>even pages</b>. Try one sheet first to check which way to load it.</li></ol>' +
      '<p class="hb-note" id="hb-note"></p>' +
      '<p class="hb-prep" id="hb-prep" hidden></p>' +
      '<details class="hb-own"><summary>Filled it in? Make the booklet from your own copy</summary>' +
      '<p>Choose the copy of this handout you filled in and saved on this device. It stays on your device: nothing is uploaded.</p>' +
      '<input type="file" id="hb-file" accept="application/pdf,.pdf"></details>' +
      '<div class="hb-acts"><button type="button" class="hb-b main" id="hb-make">' + IC_BOOK + 'Make booklet PDF</button>' +
      '<a class="hb-b" id="hb-open" hidden target="_blank" rel="noopener">' + IC_PRINT + 'Open and print</a>' +
      '<a class="hb-b" id="hb-save" hidden>' + IC_DL + 'Download</a></div>' +
      '<p class="hb-st" id="hb-st" role="status" aria-live="polite"></p>';
    document.body.appendChild(dlg);
    dlg.addEventListener("close", function () { if (opener) try { opener.focus(); } catch (e) { /* gone */ } });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    [].forEach.call(dlg.querySelectorAll('input[name="hb-paper"]'), function (r) { r.addEventListener("change", reset); });
    var saved = null; try { saved = localStorage.getItem("rcm-booklet-flip"); } catch (e) { /* private mode */ }
    if (saved === "long") dlg.querySelector('input[name="hb-flip"][value="long"]').checked = true;
    [].forEach.call(dlg.querySelectorAll('input[name="hb-flip"]'), function (r) {
      r.addEventListener("change", function () { try { localStorage.setItem("rcm-booklet-flip", flipNow()); } catch (e) { /* private mode */ } reset(); });
    });
    dlg.querySelector("#hb-file").addEventListener("change", reset);
    dlg.querySelector("#hb-make").addEventListener("click", make);
  }

  function flipNow() { var r = dlg.querySelector('input[name="hb-flip"]:checked'); return r && r.value === "long" ? "long" : "short"; }
  function flipText(f) { return f === "long" ? "flip on long edge" : "flip on short edge"; }
  function paperNow() { var r = dlg.querySelector('input[name="hb-paper"]:checked'); return r ? r.value : "a4"; }

  function reset() {
    if (lastUrl) { URL.revokeObjectURL(lastUrl); lastUrl = null; }
    dlg.querySelector("#hb-open").hidden = true;
    dlg.querySelector("#hb-save").hidden = true;
    dlg.querySelector("#hb-st").textContent = "";
    summary();
  }

  function summary() {
    if (!cur) return;
    var p = PAPER[paperNow()], own = !!dlg.querySelector("#hb-file").files.length && !cur.getBytes, plan = order(cur.pages, { wrap: cur.wrap || own, notesLast: cur.notesLast });
    dlg.querySelector("#hb-sum").textContent = plural(cur.pages, "page") + " → " + plural(plan.sheets, "sheet") + " of " + p.label +
      ", printed on both sides and folded into " + (/^(8|11|18)/.test(String(plan.total)) ? "an " : "a ") + plan.total + "-page " + p.half + " booklet" +
      (plan.blanks ? " (" + plural(plan.blanks, "Notes page") + " added to fill the last sheet)." : ".") +
      (cur.wrap || own ? " A neutral cover goes around it, so nothing personal shows on the outside." : cur.notesLast ? " The Clinician notes page is placed inside, not on the back cover." : "");
    dlg.querySelector("#hb-s1").innerHTML = flipNow() === "long"
      ? "<b>Print on both sides</b> and choose <b>Flip on long edge</b> (long-edge binding, often the printer's default). The back sides are already turned so they print right side up."
      : "<b>Print on both sides</b> and choose <b>Flip on short edge</b> (also called short-edge binding). The pages are already landscape. If the back pages come out upside down, choose <b>Flip on long edge</b> above and make the PDF again.";
    dlg.querySelector("#hb-note").innerHTML = "Pages print at about two-thirds of their A4 size. For large print, use <b>Download PDF</b> and print it full size.";
  }

  function open(btn) {
    openWith({ opener: btn, pdf: btn.getAttribute("data-pdf"), title: btn.getAttribute("data-title"),
               slug: btn.getAttribute("data-slug"), pages: parseInt(btn.getAttribute("data-pages"), 10) });
  }
  function openWith(o) {
    if (!dlg) build();
    opener = o.opener || null;
    cur = { pdf: o.pdf, getBytes: typeof o.getBytes === "function" ? o.getBytes : null, title: o.title || "Handout",
            slug: o.slug || "handout", pages: o.pages || 4, wrap: !!o.wrap, notesLast: !!o.notesLast };
    var prep = dlg.querySelector("#hb-prep");
    prep.hidden = !cur.getBytes;
    prep.textContent = cur.getBytes ? (o.note || "Made from the copy you are preparing: your filled-in boxes, marks and chosen pages are included.") : "";
    dlg.querySelector(".hb-own").hidden = !!cur.getBytes;
    dlg.querySelector("#hb-h").textContent = cur.title;
    dlg.querySelector("#hb-file").value = "";
    reset();
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
    lib().catch(function () { /* retried on Make */ });
  }

  function make() {
    var st = dlg.querySelector("#hb-st"), btn = dlg.querySelector("#hb-make"), file = dlg.querySelector("#hb-file").files[0];
    var paper = paperNow(), flip = flipNow(), mine = cur;      // mine: a booklet finished after the dialog moved on is dropped
    btn.disabled = true;
    st.textContent = "Making the booklet…";
    if (cur.getBytes) file = null;
    var src = cur.getBytes ? cur.getBytes() : file ? file.arrayBuffer() : fetch(cur.pdf).then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.arrayBuffer(); });
    src.then(function (bytes) { return impose(bytes, { paper: paper, flip: flip, title: cur.title, wrap: cur.wrap || !!file, notesLast: cur.notesLast }); })
      .then(function (res) {
        if (cur !== mine) return;
        if (lastUrl) URL.revokeObjectURL(lastUrl);
        lastUrl = URL.createObjectURL(new Blob([res.bytes], { type: "application/pdf" }));
        var o = dlg.querySelector("#hb-open"), s = dlg.querySelector("#hb-save");
        o.href = lastUrl; s.href = lastUrl; s.download = cur.slug + "-booklet-" + paper + (flip === "long" ? "-long-edge" : "") + ".pdf";
        o.hidden = s.hidden = false;
        st.textContent = "Ready: " + plural(res.plan.sheets * 2, "side") + " on " + plural(res.plan.sheets, "sheet") + " of " + res.paper.label + ". Open it and print on both sides, " + flipText(flip) + ".";
        o.focus();
      })
      .catch(function () {
        if (cur !== mine) return;
        st.textContent = file ? "That file could not be read as a PDF. Choose the saved copy of this handout, or clear it to use the original."
                              : "The booklet could not be made. Check your connection and try again, or use Download PDF.";
      })
      .then(function () { btn.disabled = false; });
  }

  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".ho-bk");
    if (!b) return;
    e.preventDefault();
    open(b);
  });
})();
