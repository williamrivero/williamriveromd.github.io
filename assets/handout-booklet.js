/* Print booklet: folded A4 booklets from the handout PDFs (Dec 11 2026, Dr. Rivero: "a booklet print button using a folded
   A4 size"). Edit this file, then run tools/handouts/build_handouts_index.py (fingerprints it as handout-booklet.<hash>.js).

   A "Print booklet" button on a handout card (.ho-bk, data-pdf / data-title / data-slug / data-pages) opens a dialog: paper
   (A4, default, or Letter), the folding steps, "Make booklet PDF". Everything happens in the browser with pdf-lib (loaded on
   first use from the script tag's data-pdflib): each handout page is scaled onto half of a landscape sheet (A4 -> A5 pages,
   Letter -> half-letter), in saddle-stitch order, so the double-sided stack folds and staples into a booklet. The page
   count is padded to a multiple of 4 with ruled "Notes" pages placed before the last page, so the handout's own last page
   stays on the back cover. Fillable forms are flattened first, so a copy filled in and saved on the device (the "use my
   own copy" file picker) prints with its entries. Nothing is uploaded.

   window.rcmBooklet.order(n) and .impose(bytes, {paper}) are exposed for tests. */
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
  function order(n) {
    var pages = [], i, total = Math.max(4, Math.ceil(n / 4) * 4), blanks = total - n;
    for (i = 0; i < n; i++) pages.push(i);
    if (blanks && n >= 2) {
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

  function impose(bytes, opts) {
    opts = opts || {};
    var paper = PAPER[opts.paper] || PAPER.a4;
    return lib().then(function (L) {
      return L.PDFDocument.load(bytes, { ignoreEncryption: true }).then(function (src) {
        try { src.getForm().flatten({ updateFieldAppearances: false }); } catch (e) { /* no form, or one pdf-lib cannot flatten */ }
        return L.PDFDocument.create().then(function (out) {
          var n = src.getPageCount(), plan = order(n);
          return Promise.all([out.embedPages(src.getPages()), out.embedFont(L.StandardFonts.Helvetica), out.embedFont(L.StandardFonts.HelveticaBold)])
            .then(function (r) {
              var emb = r[0], font = r[1], bold = r[2], hw = paper.w / 2, tick = L.rgb(0.75, 0.78, 0.82);
              plan.sides.forEach(function (side, s) {
                var page = out.addPage([paper.w, paper.h]);
                side.forEach(function (idx, k) {
                  var x0 = k * hw;
                  if (idx === null) { notesPage(L, page, x0, hw, paper.h, font, bold); return; }
                  var e = emb[idx], sc = Math.min((hw - 2 * MARGIN) / e.width, (paper.h - 2 * MARGIN) / e.height);
                  var w = e.width * sc, h = e.height * sc;
                  page.drawPage(e, { x: x0 + (hw - w) / 2, y: (paper.h - h) / 2, width: w, height: h });
                });
                if (s % 2 === 0) { // fold marks on the front of each sheet, outside the page area
                  page.drawLine({ start: { x: hw, y: paper.h }, end: { x: hw, y: paper.h - 6 }, thickness: 0.4, color: tick });
                  page.drawLine({ start: { x: hw, y: 0 }, end: { x: hw, y: 6 }, thickness: 0.4, color: tick });
                }
              });
              if (opts.title) out.setTitle(opts.title + " (booklet, " + paper.label + ")");
              out.setAuthor("renalcarematters.com");
              out.setCreator("renalcarematters.com Print booklet");
              out.setProducer("pdf-lib");
              return out.save().then(function (b) { return { bytes: b, plan: plan, paper: paper }; });
            });
        });
      });
    });
  }

  window.rcmBooklet = { order: order, impose: impose, paper: PAPER };

  /* ------------------------------------------------------------------ dialog */
  var dlg, cur = null, lastUrl = null, opener = null;
  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    if (html != null) e.innerHTML = html;
    return e;
  }
  function plural(n, w) { return n + " " + w + (n === 1 ? "" : "s"); }

  function build() {
    dlg = el("dialog", { id: "hb-dlg", "aria-labelledby": "hb-h" });
    dlg.innerHTML =
      '<form method="dialog" class="hb-x"><button type="submit" aria-label="Close">×</button></form>' +
      '<p class="hb-k">Print booklet</p><h2 id="hb-h"></h2><p class="hb-sum" id="hb-sum"></p>' +
      '<fieldset class="hb-paper"><legend>Paper</legend>' +
      '<label><input type="radio" name="hb-paper" value="a4" checked> <b>A4</b> <span>folds to A5</span></label>' +
      '<label><input type="radio" name="hb-paper" value="letter"> <b>Letter</b> <span>8.5 × 11 in, folds to half-letter</span></label></fieldset>' +
      '<ol class="hb-steps">' +
      '<li><b>Print on both sides</b> and choose <b>Flip on short edge</b> (also called short-edge binding). The pages are already landscape.</li>' +
      '<li>Choose <b>Actual size</b> (100%). If your printer cuts off the edges, use <b>Fit to printable area</b>.</li>' +
      '<li>Keep the sheets in the order they come out, <b>fold the stack in half</b>, and staple twice on the fold. The small marks at the top and bottom edge show where to fold.</li>' +
      '<li>No two-sided printer? Print the <b>odd pages</b>, put the stack back in the tray, then print the <b>even pages</b>. Try one sheet first to check which way to load it.</li></ol>' +
      '<p class="hb-note" id="hb-note"></p>' +
      '<details class="hb-own"><summary>Filled it in? Make the booklet from your own copy</summary>' +
      '<p>Choose the copy of this handout you filled in and saved on this device. It stays on your device: nothing is uploaded.</p>' +
      '<input type="file" id="hb-file" accept="application/pdf,.pdf"></details>' +
      '<div class="hb-acts"><button type="button" class="hb-b main" id="hb-make">Make booklet PDF</button>' +
      '<a class="hb-b" id="hb-open" hidden target="_blank" rel="noopener">Open and print</a>' +
      '<a class="hb-b" id="hb-save" hidden>Download</a></div>' +
      '<p class="hb-st" id="hb-st" role="status" aria-live="polite"></p>';
    document.body.appendChild(dlg);
    dlg.addEventListener("close", function () { if (opener) try { opener.focus(); } catch (e) { /* gone */ } });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    [].forEach.call(dlg.querySelectorAll('input[name="hb-paper"]'), function (r) { r.addEventListener("change", reset); });
    dlg.querySelector("#hb-file").addEventListener("change", reset);
    dlg.querySelector("#hb-make").addEventListener("click", make);
  }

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
    var p = PAPER[paperNow()], plan = order(cur.pages);
    dlg.querySelector("#hb-sum").textContent = plural(cur.pages, "page") + " → " + plural(plan.sheets, "sheet") + " of " + p.label +
      ", printed on both sides and folded into " + (/^(8|11|18)/.test(String(plan.total)) ? "an " : "a ") + plan.total + "-page " + p.half + " booklet" +
      (plan.blanks ? " (" + plural(plan.blanks, "Notes page") + " added to fill the last sheet)." : ".");
    dlg.querySelector("#hb-note").innerHTML = "Pages print at about two-thirds of their A4 size. For large print, use <b>Download PDF</b> and print it full size.";
  }

  function open(btn) {
    if (!dlg) build();
    opener = btn;
    cur = { pdf: btn.getAttribute("data-pdf"), title: btn.getAttribute("data-title") || "Handout",
            slug: btn.getAttribute("data-slug") || "handout", pages: parseInt(btn.getAttribute("data-pages"), 10) || 4 };
    dlg.querySelector("#hb-h").textContent = cur.title;
    dlg.querySelector("#hb-file").value = "";
    reset();
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
    lib().catch(function () { /* retried on Make */ });
  }

  function make() {
    var st = dlg.querySelector("#hb-st"), btn = dlg.querySelector("#hb-make"), file = dlg.querySelector("#hb-file").files[0];
    var paper = paperNow();
    btn.disabled = true;
    st.textContent = "Making the booklet…";
    var src = file ? file.arrayBuffer() : fetch(cur.pdf).then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.arrayBuffer(); });
    src.then(function (bytes) { return impose(bytes, { paper: paper, title: cur.title }); })
      .then(function (res) {
        if (lastUrl) URL.revokeObjectURL(lastUrl);
        lastUrl = URL.createObjectURL(new Blob([res.bytes], { type: "application/pdf" }));
        var o = dlg.querySelector("#hb-open"), s = dlg.querySelector("#hb-save");
        o.href = lastUrl; s.href = lastUrl; s.download = cur.slug + "-booklet-" + paper + ".pdf";
        o.hidden = s.hidden = false;
        st.textContent = "Ready: " + plural(res.plan.sheets * 2, "side") + " on " + plural(res.plan.sheets, "sheet") + " of " + res.paper.label + ". Open it and print on both sides, flip on short edge.";
        o.focus();
      })
      .catch(function () {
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
