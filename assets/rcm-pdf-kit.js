/* RCM clinical PDF kit: one medical-document style for the site's PDF exports (A4 portrait, mm).
   Used by the Nutrition Calculator & Meal Planner, the CKD Recipe Analyzer, the Lab Interpreter and Renal Rx Check. Edit this file (no build step).
   Needs jsPDF (/assets/vendor/jspdf-2.5.1); RCMPdf.load() injects it when the page has not loaded it.
   Fonts: Inter subsets in /assets/fonts/inter-pdf/ (SIL OFL 1.1), so ≤ ≥ – · µ print correctly.
   Logo: the kidney-in-hand logo, primary lockup (PNG export of brand/care-loop-v2/master/rcm-primary-color.svg, 1280 x 474; same 640:237 shape as before). Print-safe colors only. */
(function () {
  'use strict';
  var JSPDF = '/assets/vendor/jspdf-2.5.1/jspdf.umd.min.js';
  var FONTS = { r: '/assets/fonts/inter-pdf/inter-regular.ttf', b: '/assets/fonts/inter-pdf/inter-semibold.ttf', x: '/assets/fonts/inter-pdf/inter-extrabold.ttf' };
  var LOGO = '/images/brand-rcm-logo-pdf.png?v=2';
  var cache = { fonts: null, logo: null };

  // Print-safe palette (all text ≥ 4.5:1 on white).
  var C = {
    ink: [17, 24, 39], body: [44, 52, 66], muted: [90, 99, 114], faint: [128, 136, 150],
    navy: [7, 27, 66], teal: [0, 110, 102], rule: [203, 210, 219], hair: [226, 231, 237],
    head: [237, 241, 245], zebra: [248, 250, 251], tint: [242, 247, 247],
    red: [155, 28, 28], redBg: [253, 242, 242], amber: [146, 64, 14], amberBg: [255, 247, 237],
    green: [22, 101, 52], greenBg: [240, 249, 243], blue: [30, 64, 138], blueBg: [239, 244, 252]
  };
  var TONE = { danger: [C.red, C.redBg], warn: [C.amber, C.amberBg], ok: [C.green, C.greenBg], info: [C.blue, C.blueBg], neutral: [C.navy, C.tint] };

  function b64(buf) {
    var s = '', a = new Uint8Array(buf), n = 0x8000;
    for (var i = 0; i < a.length; i += n) s += String.fromCharCode.apply(null, a.subarray(i, i + n));
    return btoa(s);
  }
  function getBuf(url) { return fetch(url).then(function (r) { if (!r.ok) throw new Error(url + ' ' + r.status); return r.arrayBuffer(); }); }
  function script(src) {
    return new Promise(function (ok, no) {
      if (window.jspdf) return ok();
      var s = document.createElement('script'); s.src = src; s.onload = function () { ok(); }; s.onerror = function () { no(new Error('Could not load the PDF library')); };
      document.head.appendChild(s);
    });
  }

  /* load(cb): jsPDF + fonts + logo, cached. cb(err) */
  function load(cb) {
    var jobs = [script(JSPDF)];
    if (!cache.fonts) jobs.push(Promise.all(['r', 'b', 'x'].map(function (k) { return getBuf(FONTS[k]).then(b64); })).then(function (a) { cache.fonts = a; }));
    if (!cache.logo) jobs.push(getBuf(LOGO).then(function (buf) { cache.logo = 'data:image/png;base64,' + b64(buf); }).catch(function () { cache.logo = ''; }));
    Promise.all(jobs).then(function () { cb(null); }, function (e) { cb(e); });
  }

  // Text clean-up: strip tags and entities, keep only characters the font subset carries.
  var ENT = { '&le;': '≤', '&ge;': '≥', '&lt;': '<', '&gt;': '>', '&amp;': '&', '&nbsp;': ' ', '&thinsp;': ' ', '&ndash;': '–', '&mdash;': '—', '&middot;': '·', '&times;': '×', '&rarr;': '→', '&quot;': '"', '&#39;': '\'' };
  var OK = /[ -~ -ÿŒœŠšŸŽžƒˆ˜Δαβμ‐-‧‰′″‹›⁰-₟₱™←-↕−≈≠≤≥●✓]/;
  function clean(s) {
    if (s === null || s === undefined) return '';
    s = String(s).replace(/[\u2000-\u200A\u202F]/g, ' ').replace(/[\u200B-\u200D\uFEFF]/g, '').replace(/<br\s*\/?>/gi, ' ').replace(/<[^>]+>/g, '').replace(/&[a-z#0-9]+;/gi, function (e) { return ENT[e] !== undefined ? ENT[e] : ''; });
    var out = '';
    for (var i = 0; i < s.length; i++) { var c = s[i]; if (c === '\t' || c === '\n' || c === '\r') out += ' '; else if (OK.test(c)) out += c; }
    return out.replace(/\s+/g, ' ').trim();
  }

  /* doc(opts) → kit. opts: {title, subtitle, label (running header/footer name), patient, date, clinicLogo:{dataUrl,w,h}, disclaimer} */
  function create(o) {
    var J = window.jspdf.jsPDF;
    var d = new J({ orientation: 'portrait', unit: 'mm', format: 'a4', compress: true });
    d.addFileToVFS('inter-r.ttf', cache.fonts[0]); d.addFont('inter-r.ttf', 'Inter', 'normal');
    d.addFileToVFS('inter-b.ttf', cache.fonts[1]); d.addFont('inter-b.ttf', 'Inter', 'bold');
    d.addFileToVFS('inter-x.ttf', cache.fonts[2]); d.addFont('inter-x.ttf', 'InterX', 'normal');
    d.setLineHeightFactor(1.25);
    var W = 210, H = 297, M = 15, CW = W - 2 * M, BOTTOM = 277;
    var K = { doc: d, W: W, M: M, CW: CW, y: M, C: C, clean: clean };

    function font(st, size, col) {
      if (st === 'x') d.setFont('InterX', 'normal'); else d.setFont('Inter', st === 'b' ? 'bold' : 'normal');
      d.setFontSize(size || 9); d.setTextColor.apply(d, col || C.body);
    }
    function lh(size) { return size * 0.3528 * 1.3; }               // line height in mm for a font size in pt
    function fill(col) { d.setFillColor.apply(d, col); }
    function stroke(col, w) { d.setDrawColor.apply(d, col); d.setLineWidth(w || 0.2); }
    function wrap(s, w) { return d.splitTextToSize(clean(s), w); }
    K.font = font; K.lh = lh; K.wrap = wrap;
    K.text = function (s, x, y, opt) { d.text(typeof s === 'string' ? clean(s) : s, x, y, opt || {}); };

    function running() {
      if (cache.logo) d.addImage(cache.logo, 'PNG', M, 8, 24, 24 * 237 / 640);
      font('b', 7.5, C.navy); d.text(clean(o.label || o.title), W - M, 11, { align: 'right' });
      font('r', 7, C.muted); d.text(clean([o.patient, o.date].filter(Boolean).join(' · ')), W - M, 14.6, { align: 'right' });
      stroke(C.rule, 0.25); d.line(M, 18.5, W - M, 18.5);
      K.y = 24;
    }
    K.ensure = function (h) { if (K.y + h > BOTTOM) { d.addPage(); running(); return true; } return false; };

    /* Right-aligned letter-spaced text: jsPDF leaves charSpace out of the width it aligns by, so the
       text ran past the right margin. Measure it with the spacing and draw it left-aligned instead. */
    function rspaced(txt, x, y, cs) {
      var w = d.getTextWidth(txt) + cs * Math.max(0, txt.length - 1);
      d.text(txt, x - w, y, { charSpace: cs });
    }
    K.rspaced = rspaced;

    /* First-page header: logo, title block, optional clinic logo. */
    K.header = function () {
      var lw = 42, lhgt = lw * 237 / 640;
      if (cache.logo) d.addImage(cache.logo, 'PNG', M, 10.5, lw, lhgt);
      font('r', 6, C.muted); d.text('Built in clinical practice · shared by Renal Care Matters', M, 28.1);
      var rx = W - M;
      if (o.clinicLogo && o.clinicLogo.dataUrl) {
        try {
          var a = o.clinicLogo.w / o.clinicLogo.h, ch = 15, cw = ch * a; if (cw > 34) { cw = 34; ch = cw / a; }
          d.addImage(o.clinicLogo.dataUrl, 'PNG', rx - cw, 10.5, cw, ch); rx -= cw + 5;
        } catch (e) {}
      }
      font('b', 7, C.teal); rspaced(clean((o.kicker || 'Clinical document').toUpperCase()), rx, 13.5, 0.35);
      font('x', 16, C.navy); d.text(clean(o.title), rx, 20.5, { align: 'right' });
      if (o.subtitle) { font('r', 8, C.muted); d.text(clean(o.subtitle), rx, 25.2, { align: 'right' }); }
      stroke(C.navy, 0.6); d.line(M, 30.4, W - M, 30.4);
      stroke(C.teal, 0.6); d.line(M, 31.3, M + 30, 31.3);
      K.y = 36;
    };

    /* Label/value grid in a ruled box. fields: [[label, value], ...] (empty values print as a blank line to fill in). */
    K.fields = function (fields, cols, title) {
      cols = cols || 4;
      var cw = CW / cols, pad = 3, rows = [];
      for (var i = 0; i < fields.length; i += cols) rows.push(fields.slice(i, i + cols));
      var heights = rows.map(function (r) {
        font('b', 8.6);
        return Math.max.apply(null, r.map(function (f) { return wrap(f[1] || ' ', cw - 2 * pad).length; })) * lh(8.6) + 6.2;
      });
      var tot = heights.reduce(function (a, b) { return a + b; }, 0) + (title ? 6 : 0);
      K.ensure(tot + 2);
      var y0 = K.y;
      fill(C.zebra); stroke(C.rule, 0.25); d.rect(M, y0, CW, tot, 'FD');
      var y = y0;
      if (title) { font('b', 7, C.teal); d.text(clean(title.toUpperCase()), M + pad, y + 4.4, { charSpace: 0.3 }); y += 6; stroke(C.hair, 0.2); d.line(M, y, M + CW, y); }
      rows.forEach(function (r, ri) {
        r.forEach(function (f, ci) {
          var x = M + ci * cw;
          if (ci) { stroke(C.hair, 0.2); d.line(x, y + 1.5, x, y + heights[ri] - 1.5); }
          font('r', 6.4, C.muted); d.text(clean(f[0]).toUpperCase(), x + pad, y + 3.6, { charSpace: 0.2 });
          if (f[1]) { font('b', 8.6, C.ink); d.text(wrap(f[1], cw - 2 * pad), x + pad, y + 7.6); }
          else { stroke(C.faint, 0.2); d.line(x + pad, y + 8.2, x + cw - pad, y + 8.2); }
        });
        y += heights[ri];
        if (ri < rows.length - 1) { stroke(C.hair, 0.2); d.line(M, y, M + CW, y); }
      });
      K.y = y0 + tot + 5;
    };

    /* Section heading. keep = mm of following content that must fit on the same page. */
    K.section = function (title, num, keep) {
      K.ensure(10 + (keep || 14));
      var x = M;
      if (num) { font('x', 10, C.teal); d.text(String(num), x, K.y + 4); x += d.getTextWidth(String(num)) + 2.4; }
      font('x', 10, C.navy); d.text(clean(title), x, K.y + 4);
      stroke(C.navy, 0.35); d.line(M, K.y + 6.2, W - M, K.y + 6.2);
      K.y += 9.5;
    };

    K.para = function (s, opt) {
      opt = opt || {};
      var size = opt.size || 8.2, w = opt.width || CW, x = opt.x || M;
      font(opt.bold ? 'b' : 'r', size, opt.color || C.body);
      var lines = wrap(s, w), h = lines.length * lh(size);
      K.ensure(h + 1);
      d.text(lines, x, K.y + size * 0.3528);
      K.y += h + (opt.after === undefined ? 2 : opt.after);
    };

    /* Table. cols: [{h, w (mm; one col may omit w to take the rest), align}]. rows: arrays of cells.
       A cell is a string or {t, b (bold), color, sub (second, smaller line), lines (array of smaller lines, each wrapped), tag:{t, tone}}. */
    K.table = function (cols, rows, opt) {
      opt = opt || {};
      var size = opt.size || 7.6, subSize = size - 1, pad = 1.8, fixed = 0, free = 0;
      cols.forEach(function (c) { if (c.w) fixed += c.w; else free++; });
      cols.forEach(function (c) { c._w = c.w || (CW - fixed) / Math.max(free, 1); });
      function cellParts(c, w) {
        if (typeof c !== 'object' || c === null) c = { t: c };
        var parts = [], h = 0;
        if (c.tag) { font('b', 6, C.ink); parts.push({ kind: 'tag', t: clean(c.tag.t).toUpperCase(), tone: c.tag.tone }); h += 4; }
        if (c.t !== undefined && c.t !== null && c.t !== '') { font(c.b ? 'b' : 'r', size); var L = wrap(c.t, w); parts.push({ kind: 't', L: L, b: c.b, color: c.color }); h += L.length * lh(size); }
        if (c.sub) { font('r', subSize); var S = wrap(c.sub, w); parts.push({ kind: 's', L: S, color: c.subColor }); h += S.length * lh(subSize) + 0.4; }
        if (c.lines) c.lines.forEach(function (ln) { font('r', subSize); var LL = wrap(ln, w); parts.push({ kind: 's', L: LL, color: C.body }); h += LL.length * lh(subSize) + 0.9; });
        if (c.note) { font('b', subSize); var N2 = wrap(c.note, w); parts.push({ kind: 's', L: N2, color: C.amber, b: true }); h += N2.length * lh(subSize) + 0.4; }
        return { parts: parts, h: h };
      }
      function head() {
        var hh = 6.4;
        fill(C.head); d.rect(M, K.y, CW, hh, 'F');
        stroke(C.navy, 0.3); d.line(M, K.y + hh, M + CW, K.y + hh);
        var x = M;
        cols.forEach(function (c) {
          font('b', 6.5, C.navy);
          var tx = c.align === 'r' ? x + c._w - pad : c.align === 'c' ? x + c._w / 2 : x + pad;
          (function (ht) { var hw = d.getTextWidth(ht) + 0.15 * Math.max(0, ht.length - 1); d.text(ht, c.align === 'r' ? tx - hw : c.align === 'c' ? tx - hw / 2 : tx, K.y + 4.2, { charSpace: 0.15 }); })(clean(c.h).toUpperCase());
          x += c._w;
        });
        K.y += hh;
      }
      if (opt.title) { K.ensure(16); font('b', 8.2, C.navy); d.text(clean(opt.title), M, K.y + 3); K.y += 5; }
      K.ensure(14); head();
      rows.forEach(function (row, ri) {
        var cells = row.map(function (c, i) { return cellParts(c, cols[i]._w - 2 * pad); });
        var rh = Math.max.apply(null, cells.map(function (c) { return c.h; })) + 2 * pad - 0.9;
        if (K.ensure(rh)) head();
        if (opt.zebra !== false && ri % 2 === 1) { fill(C.zebra); d.rect(M, K.y, CW, rh, 'F'); }
        if (row._tone) { fill(TONE[row._tone][1]); d.rect(M, K.y, CW, rh, 'F'); }
        var x = M;
        cells.forEach(function (c, i) {
          var col = cols[i], yy = K.y + pad + size * 0.3528, al = col.align === 'r' ? 'right' : col.align === 'c' ? 'center' : 'left';
          var tx = col.align === 'r' ? x + col._w - pad : col.align === 'c' ? x + col._w / 2 : x + pad;
          c.parts.forEach(function (p) {
            if (p.kind === 'tag') {
              var tc = (TONE[p.tone] || TONE.neutral);
              font('b', 5.8, tc[0]); var tw = d.getTextWidth(p.t) + 2.4;
              fill(tc[1]); stroke(tc[0], 0.15); d.roundedRect(x + pad, yy - 2.5, tw, 3.3, 0.7, 0.7, 'FD');
              d.text(p.t, x + pad + 1.2, yy - 0.2); yy += 4;
            } else if (p.kind === 't') {
              font(p.b ? 'b' : 'r', size, p.color || C.ink); d.text(p.L, tx, yy, { align: al }); yy += p.L.length * lh(size);
            } else {
              font(p.b ? 'b' : 'r', subSize, p.color || C.muted); d.text(p.L, tx, yy - 0.2 + 0.4, { align: al }); yy += p.L.length * lh(subSize);
            }
          });
          x += col._w;
        });
        K.y += rh;
        stroke(C.hair, 0.2); d.line(M, K.y, M + CW, K.y);
      });
      stroke(C.rule, 0.3); d.line(M, K.y, M + CW, K.y);
      K.y += opt.after === undefined ? 5 : opt.after;
    };

    /* Stat tiles: [{label, value, unit, mark:{t, tone}}], perRow per line. */
    K.stats = function (cells, perRow) {
      perRow = perRow || 5;
      var gap = 2.4, w = (CW - (perRow - 1) * gap) / perRow, h = 18.5;
      for (var i = 0; i < cells.length; i += perRow) {
        K.ensure(h + gap);
        cells.slice(i, i + perRow).forEach(function (c, j) {
          var x = M + j * (w + gap), y = K.y;
          stroke(C.rule, 0.25); fill([255, 255, 255]); d.rect(x, y, w, h, 'FD');
          var tc = c.mark ? (TONE[c.mark.tone] || TONE.neutral) : null;
          if (tc) { fill(tc[0]); d.rect(x, y, w, 0.9, 'F'); }
          font('b', 6.2, C.muted); d.text(clean(c.label).toUpperCase(), x + 2.4, y + 4.6, { charSpace: 0.2 });
          var v = clean(c.value), size = 12.5;
          font('x', size, C.navy); while (d.getTextWidth(v) > w - 4.8 && size > 7.5) { size -= 0.5; font('x', size, C.navy); }
          d.text(v, x + 2.4, y + 10.8);
          font('r', 6.4, C.muted); d.text(clean(c.unit || ''), x + 2.4, y + 15.4);
          if (tc && c.mark.t) { font('b', 6.2, tc[0]); rspaced(clean(c.mark.t).toUpperCase(), x + w - 2.4, y + 15.4, 0.2); }
        });
        K.y += h + gap;
      }
      K.y += 2.6;
    };

    /* Bulleted or numbered list. items: strings (may contain <b>…</b> lead-ins, which print bold). */
    K.list = function (items, opt) {
      opt = opt || {};
      var size = opt.size || 8, colsN = opt.cols || 1, gap = 6, w = (CW - (colsN - 1) * gap) / colsN, ind = opt.numbered ? 5 : 3.6;
      function measure(it) {
        var m = /^\s*<b>([\s\S]*?)<\/b>\s*([\s\S]*)$/.exec(it), lead = m ? clean(m[1]) : '', rest = m ? clean(m[2]) : clean(it);
        font('r', size); var L = wrap((lead ? lead + ' ' : '') + rest, w - ind);
        return { L: L, lead: lead, h: L.length * lh(size) + 1.3 };
      }
      var M2 = items.map(measure);
      if (colsN === 1) {
        M2.forEach(function (m, i) {
          K.ensure(m.h);
          draw(m, i, M, K.y); K.y += m.h;
        });
      } else {
        var per = Math.ceil(M2.length / colsN), colH = [];
        for (var c = 0; c < colsN; c++) colH.push(M2.slice(c * per, (c + 1) * per).reduce(function (a, m) { return a + m.h; }, 0));
        K.ensure(Math.max.apply(null, colH));
        var y0 = K.y;
        for (c = 0; c < colsN; c++) { var y = y0; M2.slice(c * per, (c + 1) * per).forEach(function (m, j) { draw(m, c * per + j, M + c * (w + gap), y); y += m.h; }); }
        K.y = y0 + Math.max.apply(null, colH);
      }
      K.y += opt.after === undefined ? 3 : opt.after;
      function draw(m, i, x, y) {
        var base = y + size * 0.3528;
        if (opt.numbered) { font('b', size, C.teal); d.text((i + 1) + '.', x, base); }
        else { fill(opt.dot || C.teal); d.circle(x + 1, base - 1, 0.55, 'F'); }
        // first line: bold lead-in, then the rest
        var first = m.L[0], tx = x + ind;
        if (m.lead && first.indexOf(m.lead) === 0) {
          font('b', size, C.ink); d.text(m.lead, tx, base); var lw = d.getTextWidth(m.lead + ' ');
          font('r', size, C.body); d.text(first.slice(m.lead.length).replace(/^ /, ''), tx + lw, base);
        } else if (m.lead) {
          // lead-in longer than one line: print the whole first line bold
          font('b', size, C.ink); d.text(first, tx, base);
        } else { font('r', size, C.body); d.text(first, tx, base); }
        font('r', size, C.body);
        if (m.L.length > 1) d.text(m.L.slice(1), tx, base + lh(size));
      }
    };

    /* Callout box with a colored left bar. {title, text, items, tone} */
    K.callout = function (c) {
      var tone = TONE[c.tone || 'info'], pad = 3, w = CW - 2 * pad - 2, size = c.size || 8;
      var tl = c.title ? (font('b', 8.6), wrap(c.title, w)) : [];
      var body = c.text ? (font('r', size), wrap(c.text, w)) : [];
      var items = (c.items || []).map(function (it) { font('r', size); return wrap(it, w - 3.6); });
      var h = pad * 2 + tl.length * lh(8.6) + body.length * lh(size) + items.reduce(function (a, L) { return a + L.length * lh(size) + 0.8; }, 0) + (tl.length && (body.length || items.length) ? 1 : 0);
      K.ensure(h + 2);
      fill(tone[1]); d.rect(M, K.y, CW, h, 'F'); fill(tone[0]); d.rect(M, K.y, 1.2, h, 'F');
      var y = K.y + pad + 8.6 * 0.3528, x = M + pad + 1.2;
      if (tl.length) { font('b', 8.6, tone[0]); d.text(tl, x, y); y += tl.length * lh(8.6) + 1; }
      if (body.length) { font('r', size, C.ink); d.text(body, x, y); y += body.length * lh(size); }
      items.forEach(function (L) { fill(tone[0]); d.circle(x + 1, y - 1, 0.5, 'F'); font('r', size, C.ink); d.text(L, x + 3.6, y); y += L.length * lh(size) + 0.8; });
      K.y += h + 4;
    };

    /* Ruled box for orders: typed text (optional) prints on the rules; at least n lines, plus one spare line for handwriting. */
    K.writeBox = function (title, n, text) {
      var lines = [];
      font('r', 8.6, C.ink);
      String(text || '').split(/\r?\n/).forEach(function (para) { if (clean(para).trim()) lines = lines.concat(wrap(para.trim(), CW - 6)); });
      var rows = Math.max(n, lines.length ? lines.length + 1 : 0), h = 8 + rows * 7;
      K.ensure(h + 2);
      stroke(C.rule, 0.3); d.rect(M, K.y, CW, h);
      font('b', 7, C.teal); d.text(clean(title.toUpperCase()), M + 3, K.y + 5, { charSpace: 0.3 });
      stroke(C.hair, 0.25);
      for (var i = 0; i < rows; i++) {
        d.line(M + 3, K.y + 12 + i * 7, M + CW - 3, K.y + 12 + i * 7);
        if (lines[i]) { font('r', 8.6, C.ink); d.text(lines[i], M + 3.5, K.y + 11 + i * 7); }
      }
      K.y += h + 5;
    };

    /* Signature block: [{label, value}] columns with a line above each label. */
    K.signature = function (cells, note) {
      var h = 18 + (note ? 5 : 0);
      K.ensure(h);
      var gap = 6, w = (CW - (cells.length - 1) * gap) / cells.length, base = K.y + 11;
      cells.forEach(function (c, i) {
        var x = M + i * (w + gap);
        if (c.value) { font('b', 8.6, C.ink); d.text(wrap(c.value, w)[0], x, base - 1.6); }
        stroke(C.ink, 0.3); d.line(x, base, x + w, base);
        font('r', 6.6, C.muted); d.text(clean(c.label), x, base + 3.4);
        if (c.sub) { font('r', 6.6, C.muted); d.text(wrap(c.sub, w)[0], x, base + 6.6); }
      });
      K.y += 18;
      if (note) { K.para(note, { size: 6.6, color: C.muted, after: 2 }); }
    };

    /* References in small print, numbered. */
    K.references = function (list, title) {
      K.ensure(10 + list.length * 4);
      font('b', 7, C.navy); d.text(clean((title || 'References').toUpperCase()), M, K.y + 3, { charSpace: 0.3 });
      K.y += 5;
      list.forEach(function (r, i) {
        font('r', 6.6, C.muted);
        var L = wrap(r, CW - 5); K.ensure(L.length * lh(6.6) + 0.8);
        d.text((i + 1) + '.', M, K.y + 2.4); d.text(L, M + 5, K.y + 2.4);
        K.y += L.length * lh(6.6) + 0.8;
      });
      K.y += 2;
    };

    /* Footer on every page, then save. */
    K.finish = function (filename) {
      var n = d.getNumberOfPages();
      for (var i = 1; i <= n; i++) {
        d.setPage(i);
        stroke(C.rule, 0.25); d.line(M, 282, W - M, 282);
        font('b', 6.8, C.navy); d.text(clean(o.label || o.title), M, 286);
        var lw = d.getTextWidth(clean(o.label || o.title));
        font('r', 6.8, C.muted); d.text(clean([o.patient, o.date].filter(Boolean).map(function (s) { return '  ·  ' + s; }).join('')), M + lw, 286);
        d.text('Page ' + i + ' of ' + n, W - M, 286, { align: 'right' });
        font('r', 6, C.faint);
        d.text(wrap(o.disclaimer || 'Educational estimate to support, not replace, the care team’s judgment.', CW - 30), M, 289.6);
        d.text('renalcarematters.com', W - M, 289.6, { align: 'right' });
      }
      d.setProperties({ title: clean(o.title + (o.patient ? ' · ' + o.patient : '')), subject: clean(o.subtitle || ''), author: 'Renal Care Matters (renalcarematters.com)', creator: 'renalcarematters.com' });
      d.save(filename);
    };

    return K;
  }

  window.RCMPdf = { load: load, create: create, clean: clean, C: C };
})();
