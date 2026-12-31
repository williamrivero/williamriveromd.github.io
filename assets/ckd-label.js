/* CKD Nutrition Label Scanner (guides/ckd-label-scanner.html). Edit this file.
   Reads a Nutrition Facts panel with on-device OCR (self-hosted Tesseract), lets the reader correct every value,
   and judges the amount eaten against one patient's per-meal budget. Values missing from the label stay unknown.
   Dec 2026: Ingredients check (assets/ckd-ingredients.js, RCMIngredients): flags kidney cautions and general-health/cancer
   classifications on the ingredient list, by kidney context; PDFs are read too (text layer first, else page 1 by OCR). */
(function () {
  'use strict';
  var N = window.RCMNutri, U = window.RCMNutriUI, IG = window.RCMIngredients;
  var root = document.getElementById('cn-label');
  if (!root || !N || !U) return;
  var esc = U.esc, fmt = U.fmt;
  var $ = function (id) { return document.getElementById(id); };
  var T = location.origin + '/assets/vendor/tesseract-6.0.1', PDFJS = location.origin + '/assets/vendor/pdfjs-4.10.38/';

  // Fictional sample labels (typical of Philippine packs; not real products).
  var SAMPLES = {
    noodles: ['Instant noodles, chicken flavor (sample)', 'Nutrition Facts\nServing size 1 pack (55 g)\nServings per container 1\nAmount per serving\nEnergy 250 kcal\nTotal Fat 10 g\nTotal Carbohydrate 35 g\nSugars 2 g\nProtein 5 g\nSodium 1,380 mg\nINGREDIENTS: Noodles (wheat flour, palm oil, salt, potassium carbonate, sodium carbonate, sodium tripolyphosphate), seasoning (salt, monosodium glutamate, sugar, chicken powder, disodium inosinate, disodium guanylate, garlic, pepper).'],
    corned: ['Corned beef, canned (sample)', 'Nutrition Facts\nServing size 3 tbsp (50 g)\nServings per container about 3\nAmount per serving\nCalories 110\nTotal Fat 7 g\nTotal Carbohydrate 2 g\nProtein 9 g\nSodium 420 mg\nINGREDIENTS: Beef, water, salt, textured soy protein, sugar, sodium phosphate, sodium nitrite, flavorings.'],
    crackers: ['Crackers, unsalted tops (sample)', 'Nutrition Facts\nServing size 4 pieces (25 g)\nServings per pack 8\nEnergy 120 kcal\nTotal fat 4 g\nCarbohydrates 19 g\nSugar 2 g\nProtein 2 g\nSodium 95 mg\nIngredients: Wheat flour, vegetable shortening, sugar, yeast, salt, ammonium bicarbonate.'],
    hotdog: ['Hotdog, jumbo (sample)', 'Nutrition Facts\nServing size 1 piece (45 g)\nAmount per serving\nEnergy 140 kcal\nTotal Fat 12 g\nTotal Carbohydrate 3 g\nProtein 5 g\nSodium 480 mg\nINGREDIENTS: Mechanically deboned chicken, pork, water, textured soy protein, salt, sugar, potato starch, sodium tripolyphosphate (451), potassium lactate, monosodium glutamate, spices, sodium erythorbate, sodium nitrite (250), color (Allura Red, 129), smoke flavor.'],
    energy: ['Energy drink (sample)', 'Nutrition Information\nServing size 250 mL\nPer serving\nEnergy 110 kcal\nCarbohydrates 27 g\nSodium 105 mg\nIngredients: Carbonated water, sucrose, glucose, citric acid, taurine, sodium citrate, caffeine (80 mg), guarana extract, sodium benzoate, ascorbic acid, caramel color (150d), niacinamide, flavors.'],
    juice: ['Orange juice drink, low sugar (sample)', 'Nutrition Information\nServing size 250 mL\nPer serving\nEnergy 90 kcal\nProtein 1 g\nCarbohydrates 21 g\nSodium 30 mg\nPotassium 450 mg\nIngredients: Water, orange juice concentrate, citric acid, potassium citrate, vitamin C.']
  };

  window.RCMLabelSamples = SAMPLES;   // read by the landing hero (assets/ckd-nutri-landing.js)

  var FIELDS = [
    ['kcal', 'Energy', 'kcal'], ['protein', 'Protein', 'g'], ['sodium', 'Sodium', 'mg'], ['potassium', 'Potassium', 'mg'],
    ['phosphorus', 'Phosphorus', 'mg'], ['carb', 'Carbohydrate', 'g'], ['sugar', 'Sugars', 'g'], ['fat', 'Total fat', 'g']
  ];

  var profile, worker = null, workerP = null, notes = [];
  var lastNF = null, lastIng = null, foldU = {};   // the answer card's inputs; foldU = the reader's own open/fold choices
  var mode = 'nf';   // which check the photo or PDF being read belongs to: 'nf' (Nutrition Facts) or 'ing' (Ingredients)

  // ── OCR ──
  function loadTess() {
    if (window.Tesseract) return Promise.resolve();
    return new Promise(function (res, rej) {
      var s = document.createElement('script'); s.src = T + '/tesseract.min.js'; s.onload = res;
      s.onerror = function () { rej(new Error('The text reader could not load. Check the connection once; after that it works offline.')); };
      document.head.appendChild(s);
    });
  }
  function getWorker(log) {
    if (worker) return Promise.resolve(worker);
    if (!workerP) workerP = loadTess().then(function () {
      return Tesseract.createWorker('eng', 1, { workerPath: T + '/worker.min.js', corePath: T, langPath: T, logger: function (m) { log && log(m); } });
    }).then(function (w) {
      return w.setParameters({ tessedit_pageseg_mode: '6', preserve_interword_spaces: '1' }).then(function () { worker = w; return w; });
    }).catch(function (e) { workerP = null; throw e; });
    return workerP;
  }
  function canvasFrom(file) {
    var src = (window.createImageBitmap ? createImageBitmap(file, { imageOrientation: 'from-image' }) : Promise.reject()).catch(function () {
      return new Promise(function (res, rej) {
        var url = URL.createObjectURL(file), img = new Image();
        img.onload = function () { URL.revokeObjectURL(url); res(img); };
        img.onerror = function () { URL.revokeObjectURL(url); rej(new Error('This image could not be opened. Use a JPEG, PNG or WebP photo.')); };
        img.src = url;
      });
    });
    return src.then(prep);
  }
  // From any drawable (photo, camera shot): a working copy for the first read, a full-detail copy for close-ups,
  // and a darkest-channel copy for text printed on colored packs (red on yellow, white on orange).
  function prep(img) {
    var w = img.width, h = img.height, long = Math.max(w, h);
    function draw(max, min, color) {
      var k = long > max ? max / long : (long < min ? min / long : 1);
      var c = document.createElement('canvas'); c.width = Math.round(w * k); c.height = Math.round(h * k);
      var g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);
      if (!color) g.filter = 'grayscale(1) contrast(1.25)';
      g.drawImage(img, 0, 0, c.width, c.height);
      if (color) minChannel(c);
      return c;
    }
    var c = draw(2400, 1600); c.full = long > 2400 ? draw(4200, 1600) : c; c.mc = draw(2400, 1600, true);
    if (img.close) img.close();
    return c;
  }
  // Each pixel becomes its darkest color channel: a colored background turns light while dark text stays dark,
  // and light text on a dark or colored panel turns dark-on-light once inverted (Tesseract handles that).
  function minChannel(c) {
    var g = c.getContext('2d'), id = g.getImageData(0, 0, c.width, c.height), d = id.data;
    for (var i = 0; i < d.length; i += 4) { var v = Math.min(d[i], d[i + 1], d[i + 2]); d[i] = d[i + 1] = d[i + 2] = v; }
    g.putImageData(id, 0, 0);
    return c;
  }
  function rotate(c, deg) {
    var r = document.createElement('canvas'), q = deg % 180 !== 0;
    r.width = q ? c.height : c.width; r.height = q ? c.width : c.height;
    var g = r.getContext('2d'); g.translate(r.width / 2, r.height / 2); g.rotate(deg * Math.PI / 180); g.drawImage(c, -c.width / 2, -c.height / 2);
    return r;
  }
  function found(p) { return ['kcal', 'protein', 'sodium', 'carb', 'fat', 'potassium', 'phosphorus'].filter(function (k) { return p[k] !== null; }).length + (p.servingG ? 1 : 0); }
  function status(msg, pct) {
    var s = $(mode === 'ing' ? 'cni-status' : 'cnl-status'); s.hidden = !msg; s.querySelector('span').textContent = msg || '';
    var bar = s.querySelector('i'); bar.style.width = (pct == null ? 0 : Math.round(pct * 100)) + '%';
  }
  // PDF: use the text layer when the PDF has one (a spec sheet or a supplier's label file); otherwise read page 1 as a picture.
  var pdfLibP = null;
  function pdfLib() {
    if (!pdfLibP) pdfLibP = import(PDFJS + 'pdf.min.mjs').then(function (lib) { lib.GlobalWorkerOptions.workerSrc = PDFJS + 'pdf.worker.min.mjs'; return lib; })
      .catch(function (e) { pdfLibP = null; throw new Error('The PDF reader could not load. Check the connection and try again.'); });
    return pdfLibP;
  }
  function readPdf(file) {
    status('Opening the PDF…', 0.03);
    return file.arrayBuffer().then(function (buf) { return pdfLib().then(function (lib) { return lib.getDocument({ data: new Uint8Array(buf), isEvalSupported: false }).promise; }); })
      .then(function (doc) {
        var n = Math.min(doc.numPages, 6), texts = [];
        function page(i) {
          if (i > n) return Promise.resolve();
          return doc.getPage(i).then(function (pg) { return pg.getTextContent().then(function (tc) {
            var line = '', out = [], lastY = null;
            tc.items.forEach(function (it) { var y = it.transform ? Math.round(it.transform[5]) : null; if (lastY !== null && y !== null && Math.abs(y - lastY) > 2) { out.push(line); line = ''; } line += (line && !/\s$/.test(line) ? ' ' : '') + it.str; lastY = y; });
            out.push(line); texts.push(out.join('\n'));
          }); }).then(function () { return page(i + 1); });
        }
        return page(1).then(function () {
          var text = texts.join('\n\n').replace(/[ \t]+\n/g, '\n').trim();
          if (text.replace(/\s/g, '').length >= 40) return { text: text };
          return doc.getPage(1).then(function (pg) {
            var vp0 = pg.getViewport({ scale: 1 }), k = Math.min(4, 2400 / Math.max(vp0.width, vp0.height)), vp = pg.getViewport({ scale: k });
            var c = document.createElement('canvas'); c.width = Math.round(vp.width); c.height = Math.round(vp.height);
            var g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);
            return pg.render({ canvasContext: g, viewport: vp }).promise.then(function () { c.full = c; return { canvas: c }; });
          });
        });
      });
  }
  function isPdf(file) { return /pdf/i.test(file.type || '') || /\.pdf$/i.test(file.name || ''); }
  function readImage(file, m) {
    mode = m || 'nf';
    var mine = product;
    if (isPdf(file)) {
      readPdf(file).then(function (r) {
        if (mine !== product) { status(''); return; }
        if (r.text) { status(''); $('cnl-text').value = r.text; $('cnl-textbox').open = mode === 'nf'; done(N.parseLabel(r.text), r.text, 'pdf', 'Read from the PDF\'s own text: check it against the pack.'); }
        else ocrCanvas(r.canvas, 'Read from a scanned PDF (page 1): check each value against the pack before relying on it.', 'pdf');
      }).catch(function (e) { status(''); msgFor(mode, e.message || String(e)); });
      return;
    }
    if (!/^image\//.test(file.type || '') && !/\.(jpe?g|png|webp|heic)$/i.test(file.name || '')) { msgFor(mode, 'That file is not a photo or PDF. Use a JPEG, PNG or WebP picture, or a PDF of the label.'); return; }
    status('Opening the photo…', 0.02);
    canvasFrom(file).then(function (c) { if (mine !== product) { status(''); return; } ocrCanvas(c); }).catch(function (e) { status(''); msgFor(mode, e.message || String(e)); });
  }
  function ocrCanvas(c0, readMsg, src) {
    var cv, ingMode = mode === 'ing', mine = product;
    Promise.resolve(c0).then(function (c) {
      cv = c;
      status('Loading the text reader (first time only, about 5 MB)…', 0.05);
      return getWorker(function (m) { if (m.status === 'recognizing text') status('Reading the label…', 0.1 + m.progress * 0.85); });
    }).then(function (w) {
      var tries = [0, 90, 270, 180], best = null;
      function next(i) {
        if (i >= tries.length) return Promise.resolve(best);
        var img = tries[i] ? rotate(cv, tries[i]) : cv;
        img.deg = tries[i];
        if (tries[i]) status('Trying the photo turned ' + tries[i] + '°…', 0.1);
        return w.recognize(img, {}, { text: true, blocks: true }).then(function (r) {
          var text = r.data.text || '', p = N.parseLabel(text), n = found(p);
          // an ingredient list has no numbers to count: score it by readable words instead
          if (ingMode) n = Math.round(((text.match(/[A-Za-z]{3,}/g) || []).length) * (r.data.confidence || 0) / 100);
          if (!best || n > best.n) best = { text: text, n: n, p: p, img: img, words: wordsOf(r.data) };
          return (ingMode ? n >= 8 && r.data.confidence > 60 : n >= 3) ? best : next(i + 1);
        });
      }
      return next(0).then(function (b) {
        if (ingMode) return ingPass(b, b);
        return Promise.resolve(panelPass(b)).then(function (res) { return ingPass(b, res); });
      });
      // Ingredient list in its own column: a page read in rows mixes it with the panel beside it,
      // so crop from the "Ingredients" word down (beside the panel, never across it) and read that alone.
      function ingPass(b, res) {
        if (!b || !res) return res;
        var extra = [];
        function cur() { return res.ingText || (res.merged ? res.merged.ingredients : N.parseLabel(res.text || '').ingredients) || ''; }
        function take(t) {
          var P = N.parseLabel(t || ''); extra.push(P);
          if (P.ingredients && P.ingredients.length > (res.ingText || '').length && (!res.ingText || cur().length < 40)) res.ingText = P.ingredients;
          if (P.ingredients) res.text = (res.text || '') + '\n\n' + t;
        }
        var tries = [], ib = ingBox(b.words, b.img);
        var src = cv.full === cv ? b.img : (b.img.deg ? rotate(cv.full, b.img.deg) : cv.full), s = src.width / b.img.width;
        if (ib) tries.push({ img: function () { return cropCanvas(src, { x: ib.x * s, y: ib.y * s, w: ib.w * s, h: ib.h * s }, 2400); }, psm: '6', always: true });
        // no usable list yet: read the whole label by its own layout (columns), then the darkest-channel copy
        tries.push({ img: function () { return b.img; }, psm: '3' });
        tries.push({ img: function () { return b.img.deg ? rotate(cv.mc, b.img.deg) : cv.mc; }, psm: '6' });
        tries.push({ img: function () { return b.img.deg ? rotate(cv.mc, b.img.deg) : cv.mc; }, psm: '3' });
        function step(i) {
          if (i >= tries.length || (!tries[i].always && cur().length >= 40)) return Promise.resolve();
          status('Reading the ingredient list…', 0.92 + i * 0.02);
          return w.setParameters({ tessedit_pageseg_mode: tries[i].psm }).then(function () { return w.recognize(tries[i].img()); })
            .then(function (r) { take(r.data.text); return step(i + 1); });
        }
        return step(0).then(function () { return w.setParameters({ tessedit_pageseg_mode: '6' }); }).then(function () {
          // values the first passes missed: fill gaps only, never overrule a value already read
          if (extra.length) {
            var m = res.merged || N.parseLabel(res.text || '');
            ['kcal', 'protein', 'fat', 'carb', 'sugar', 'sodium', 'potassium', 'phosphorus', 'servingG'].forEach(function (k) {
              if (m[k] != null) return;
              var got = extra.map(function (P) { return P[k]; }).filter(function (x) { return x != null; });
              if (got.length >= 2 && got.every(function (x) { return x === got[0]; })) m[k] = got[0];
            });
            res.merged = m; res.n = found(m);
          }
          // Calories must roughly agree with fat, carbohydrate and protein (9-4-4). A misread such as "280" -> "2"
          // is swapped for a reading from another pass that agrees, or left blank for the reader to type.
          var mm = res.merged;
          if (mm && mm.kcal != null && mm.fat != null && mm.carb != null && mm.protein != null) {
            var est = 9 * mm.fat + 4 * mm.carb + 4 * mm.protein;
            if (est > 20 && Math.abs(mm.kcal - est) > est * 0.5) {
              var near = function (P) { return P.kcal != null && Math.abs(P.kcal - est) <= est * 0.25 ? P.kcal : null; };
              var alt = extra.concat([N.parseLabel(res.text || '')]).map(near).filter(function (x) { return x != null; })[0];
              var settle = function (a) {
                mm.kcal = a == null ? null : a;
                mm.notes = (mm.notes || []).concat([a == null ? 'Calories were left blank: the number read did not match the fat, carbohydrate and protein. Type it from the pack'
                  : 'Calories re-checked against the fat, carbohydrate and protein']);
                res.n = found(mm);
                return res;
              };
              if (alt != null) return settle(alt);
              // one more look with the darkest-channel copy, which often reads big colored numbers
              return w.recognize(b.img.deg ? rotate(cv.mc, b.img.deg) : cv.mc).then(function (r) { return settle(near(N.parseLabel(r.data.text || ''))); });
            }
          }
          return res;
        });
      }
      function panelPass(b) {
        // Second look: crop to the nutrition panel (found from its own words), enlarge, and read it twice.
        // Curved cans and busy backgrounds read far better this way; values are then chosen by agreement.
        var box = panelBox(b && b.words, b && b.img);
        if (!box) return b;
        status('Reading the nutrition panel more closely…', 0.9);
        // crop from the full-detail copy (turned the same way), so a small label is not just enlarged blur
        var src = cv.full === cv ? b.img : (b.img.deg ? rotate(cv.full, b.img.deg) : cv.full), s = src.width / b.img.width;
        var fb = { x: box.x * s, y: box.y * s, w: box.w * s, h: box.h * s };
        var crop = cropCanvas(src, fb, 2400), crop2 = threshold(cropCanvas(src, fb, 2400));
        return w.recognize(crop).then(function (r1) {
          return w.setParameters({ tessedit_pageseg_mode: '4' }).then(function () { return w.recognize(crop2); }).then(function (r2) {
            return w.setParameters({ tessedit_pageseg_mode: '6' }).then(function () {
              var texts = [r1.data.text || '', r2.data.text || '', b.text];
              var parsed = texts.map(N.parseLabel), merged = vote(parsed);
              return { text: texts[0] + '\n\n' + texts[1], n: found(merged), merged: merged };
            });
          });
        });
      }
    }).then(function (best) {
      if (cv.full) cv.full.width = cv.full.height = 0;
      if (cv.mc) cv.mc.width = cv.mc.height = 0;
      cv.width = cv.height = 0;
      status('');
      if (mine !== product) return;   // another product was started while this photo was being read
      var text = best ? best.text : '';
      if (!ingMode) { $('cnl-text').value = text; $('cnl-textbox').open = true; }
      var p = best && best.merged ? best.merged : N.parseLabel(text);
      if (best && best.ingText) p.ingredients = best.ingText;
      var weak = !best || (ingMode ? tidy(p.ingredients || cleanList(text)).length < 25 : best.n < 3);
      var msg = weak ? 'The photo was hard to read. Check it against the pack, or retake it flat, close and in good light.'
        : (readMsg || 'Read from a photo: check it against the pack before relying on it.');
      done(p, text, src || 'photo', msg);
    }).catch(function (e) { status(''); msgFor(mode, e.message || String(e)); });
  }

  function wordsOf(d) {
    var out = [];
    (d.blocks || []).forEach(function (b) { (b.paragraphs || []).forEach(function (p) { (p.lines || []).forEach(function (l) { (l.words || []).forEach(function (x) { out.push(x); }); }); }); });
    return out;
  }
  var PANEL_WORD = /^(nutrition|facts|information|serving|servings|calories|energy|sodium|protein|fat|carbohydrates?|carb|cholesterol|sugars?|fiber|fibre|potassium|daily|value|amount|saturated|trans|dietary|calcium|iron|vitamin)$/i;
  // Bounding box of the panel's own words (outliers dropped), widened to the right for the value and % columns.
  function panelBox(words, img) {
    if (!words || !img) return null;
    var ws = words.filter(function (x) { return x.confidence > 45 && PANEL_WORD.test(String(x.text).replace(/[^A-Za-z]/g, '')); });
    if (ws.length < 3) return null;
    var cx = ws.map(function (x) { return (x.bbox.x0 + x.bbox.x1) / 2; }).sort(function (a, b) { return a - b; });
    var cy = ws.map(function (x) { return (x.bbox.y0 + x.bbox.y1) / 2; }).sort(function (a, b) { return a - b; });
    var q = function (a, f) { return a[Math.floor((a.length - 1) * f)]; }, ix = q(cx, 0.75) - q(cx, 0.25), iy = q(cy, 0.75) - q(cy, 0.25);
    var keep = ws.filter(function (x) {
      var mx = (x.bbox.x0 + x.bbox.x1) / 2, my = (x.bbox.y0 + x.bbox.y1) / 2;
      return mx >= q(cx, 0.25) - 1.5 * ix - 60 && mx <= q(cx, 0.75) + 1.5 * ix + 60 && my >= q(cy, 0.25) - 1.5 * iy - 60 && my <= q(cy, 0.75) + 1.5 * iy + 60;
    });
    var x0 = Math.min.apply(null, keep.map(function (x) { return x.bbox.x0; })), x1 = Math.max.apply(null, keep.map(function (x) { return x.bbox.x1; }));
    var y0 = Math.min.apply(null, keep.map(function (x) { return x.bbox.y0; })), y1 = Math.max.apply(null, keep.map(function (x) { return x.bbox.y1; }));
    var lh = Math.max(16, Math.max.apply(null, keep.map(function (x) { return x.bbox.y1 - x.bbox.y0; })));
    var box = { x: Math.max(0, x0 - lh * 1.5), y: Math.max(0, y0 - lh * 2) };
    box.w = Math.min(img.width - box.x, x1 + (x1 - x0) * 0.35 + lh * 2 - box.x);
    box.h = Math.min(img.height - box.y, y1 + lh * 3 - box.y);
    // the first read often catches only the panel's big top lines (title, Calories): panels are tall, so reach down
    if (box.h < box.w * 2) box.h = Math.min(img.height - box.y, box.w * 2.2);
    if (box.w < 40 || box.h < 40 || box.w * box.h > img.width * img.height * 0.85) return null; // already the whole photo
    return box;
  }
  // Box for the ingredient list: from its header word down; beside a panel it stops at the panel's edge.
  // words that only a nutrition panel uses (sodium, potassium, protein also turn up in ingredient lists)
  var PANEL_ONLY = /^(nutrition|facts|information|serving|servings|calories|carbohydrates?|cholesterol|saturated|daily|amount|energy)$/i;
  function ingBox(words, img) {
    if (!words || !img) return null;
    var h = words.filter(function (x) { return x.confidence > 40 && /^(ingredients?|sangkap)$/i.test(String(x.text).replace(/[^A-Za-z]/g, '')); })[0];
    if (!h) return null;
    var hb = h.bbox, lh = Math.max(12, hb.y1 - hb.y0), x0 = 0, x1 = img.width, y1 = img.height;
    // Nutrition-panel words beside the list (left, right) or below it bound the crop.
    var pw = words.filter(function (x) { return x.confidence > 45 && PANEL_ONLY.test(String(x.text).replace(/[^A-Za-z]/g, '')) && x.bbox.y1 > hb.y0 - lh * 4; });
    var left = pw.filter(function (x) { return x.bbox.x1 < hb.x0; }), right = pw.filter(function (x) { return x.bbox.x0 > hb.x1; });
    if (left.length >= 2) x0 = Math.max(0, hb.x0 - lh);
    if (right.length >= 2) x1 = Math.min.apply(null, right.map(function (x) { return x.bbox.x0; })) - lh;
    if (left.length < 2 && right.length < 2) {
      var below = pw.filter(function (x) { return x.bbox.y0 > hb.y1 + lh * 2; });
      if (below.length >= 2) y1 = Math.min.apply(null, below.map(function (x) { return x.bbox.y0; })) - lh;
    }
    var box = { x: x0, y: Math.max(0, hb.y0 - lh), w: x1 - x0 };
    box.h = y1 - box.y;
    return box.w > 40 && box.h > 20 ? box : null;
  }
  function cropCanvas(img, b, long) {
    var k = Math.min(3, long / Math.max(b.w, b.h)), c = document.createElement('canvas');
    c.width = Math.round(b.w * k); c.height = Math.round(b.h * k);
    var g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);
    g.drawImage(img, b.x, b.y, b.w, b.h, 0, 0, c.width, c.height);
    return c;
  }
  // Local (adaptive) threshold: evens out glare and shadow on curved packs.
  function threshold(c) {
    var g = c.getContext('2d'), W = c.width, H = c.height, id = g.getImageData(0, 0, W, H), d = id.data, I = new Float64Array((W + 1) * (H + 1)), gr = new Float32Array(W * H), x, y;
    for (var i = 0; i < W * H; i++) gr[i] = 0.299 * d[i * 4] + 0.587 * d[i * 4 + 1] + 0.114 * d[i * 4 + 2];
    for (y = 0; y < H; y++) { var row = 0; for (x = 0; x < W; x++) { row += gr[y * W + x]; I[(y + 1) * (W + 1) + x + 1] = I[y * (W + 1) + x + 1] + row; } }
    var r = Math.max(8, Math.round(W / 50));
    for (y = 0; y < H; y++) for (x = 0; x < W; x++) {
      var a = Math.max(0, x - r), b2 = Math.max(0, y - r), e = Math.min(W, x + r + 1), f = Math.min(H, y + r + 1);
      var m = (I[f * (W + 1) + e] - I[b2 * (W + 1) + e] - I[f * (W + 1) + a] + I[b2 * (W + 1) + a]) / ((e - a) * (f - b2));
      var v = gr[y * W + x] < m * 0.88 ? 0 : 255, j = (y * W + x) * 4; d[j] = d[j + 1] = d[j + 2] = v;
    }
    g.putImageData(id, 0, 0);
    return c;
  }
  // Per value, take the reading most passes agree on (first pass wins a tie).
  function vote(list) {
    var out = JSON.parse(JSON.stringify(list[0]));
    ['kcal', 'protein', 'fat', 'carb', 'sugar', 'sodium', 'potassium', 'phosphorus', 'servingG', 'servingsPerPack'].forEach(function (k) {
      var vals = list.map(function (p) { return p[k]; }).filter(function (v) { return v !== null && v !== undefined; });
      if (!vals.length) { out[k] = null; return; }
      var best = vals[0], bestN = 0;
      vals.forEach(function (v) { var n = vals.filter(function (u) { return Math.abs(u - v) <= Math.max(0.5, v * 0.02); }).length; if (n > bestN) { best = v; bestN = n; } });
      out[k] = best;
      var src = list.filter(function (p) { return p[k] === best; })[0];
      if (src && src.fromPct && src.fromPct[k]) out.fromPct[k] = src.fromPct[k]; else if (out.fromPct) delete out.fromPct[k];
    });
    out.reference = list.map(function (p) { return p.reference; }).filter(Boolean)[0] || null;
    if (!out.servingG) out.serving = (list.filter(function (p) { return p.servingG; })[0] || out).serving;
    // passes must agree on what the numbers are for; if they do not, the reader is asked
    var bs = list.map(function (p) { return p.basisSeen; }).filter(Boolean);
    out.ambiguous = list.some(function (p) { return p.ambiguous; }) || bs.some(function (b) { return b !== bs[0]; });
    out.basisSeen = out.ambiguous ? null : bs[0] || null; out.per100 = out.basisSeen === '100g'; out.basis = out.ambiguous ? null : out.basisSeen || 'serving';
    out.ingredients = list.map(function (p) { return p.ingredients; }).filter(Boolean).sort(function (a, b) { return b.length - a.length; })[0] || null;
    // the reference that produced a chosen percent-based value wins (passes can disagree on old vs new US format)
    var pk = Object.keys(out.fromPct || {})[0];
    if (pk) { var ps = list.filter(function (p) { return p[pk] === out[pk] && p.fromPct && p.fromPct[pk]; })[0]; if (ps && ps.reference) out.reference = ps.reference; }
    var seen = {}; out.notes = [];
    list.forEach(function (p) { p.notes.forEach(function (n) {
      // "estimated from %" notes: keep only the one whose amount matches the value chosen
      var m = /^(Sodium|Potassium|Phosphorus|Protein|Energy) estimated.*= about ([\d,.]+)/.exec(n);
      if (m) { var k = m[1] === 'Energy' ? 'kcal' : m[1].toLowerCase(); if (!out.fromPct || !out.fromPct[k] || +m[2].replace(/,/g, '') !== out[k]) return; }
      if (/^Label percentages read as/.test(n)) n = 'Label percentages read as ' + (out.reference ? out.reference.name : '');
      var key = n.split(' (')[0]; if (!seen[key]) { seen[key] = 1; out.notes.push(n); }
    }); });
    if (!Object.keys(out.fromPct || {}).length) out.notes = out.notes.filter(function (n) { return !/^Label percentages read as/.test(n); });
    return out;
  }

  // ── fields ──
  // Where each check's data came from: photo, pdf, typed, sample, db (Open Food Facts, not checked against this pack).
  var st = { barcode: { src: null }, ing: { src: null }, nf: { src: null } };
  var newProduct = function () { return ''; };   // set near the end (clears the previous product)
  var CHECK_NAME = { barcode: 'Barcode Check', ing: 'Ingredients Check', nf: 'Nutrition Facts Check' };
  var SRC_NAME = { photo: 'from a photo', pdf: 'from a PDF', typed: 'typed in', sample: 'sample label', db: 'from Open Food Facts, not checked against this pack', rcm: 'from the Cibus database (reviewed), not checked against this pack' };
  function isDb(src) { return src === 'db' || src === 'rcm'; }
  function msgFor(m, text, kind, html) {
    var box = $({ ing: 'cni-msg', barcode: 'cnb-msg' }[m] || 'cnl-msg');
    box.innerHTML = text || html ? '<div class="cn-alert ' + (kind || 'warn') + '">' + (text ? esc(text) : '') + (html || '') + '</div>' : '';
  }
  function showMsg(m, kind) { msgFor('nf', m, kind); }
  function vals() { var o = {}; FIELDS.forEach(function (f) { o[f[0]] = val('cnl-' + f[0]); }); o.servingG = val('cnl-sg'); o.basis = $('cnl-basis').value; return o; }
  function anyVal() { return FIELDS.some(function (f) { return val('cnl-' + f[0]) !== null; }); }
  function fillFrom(text, msg, keepIng, src) { fillParsed(N.parseLabel(text), msg, keepIng, src); }
  function fillParsed(p, msg, keepIng, src) {
    notes = p.notes.slice();
    $('cnl-basis').value = p.ambiguous ? '' : p.per100 ? '100g' : 'serving';
    $('cnl-sg').value = p.servingG == null ? '' : p.servingG;
    FIELDS.forEach(function (f) { $('cnl-' + f[0]).value = p[f[0]] == null ? '' : Math.round(p[f[0]] * 10) / 10; });
    if (!keepIng && (p.ingredients || !$('cnl-ing').value.trim())) setIng(p.ingredients || '', src);
    $('cnl-amt').value = p.per100 ? (p.servingG || '') : 1;   // per 100 with no serving size: the amount eaten is asked, never assumed
    $('cnl-amtu').value = p.per100 ? 'g' : 'serving';
    $('cnl-fields').hidden = false;
    st.nf.src = anyVal() ? (src || 'typed') : null;
    setColl('cnl-fieldbody', !/^(db|rcm|sample)$/.test(st.nf.src || ''));
    showMsg(msg || (found(p) ? '' : (p.ingredients ? 'No Nutrition Facts values were found; the ingredient list was read. Type the values from the pack if you have them.' : 'No nutrient values were found in that text. Type them from the pack below.')), 'warn');
    render(); renderIng(); paint();
  }
  function setIng(text, src) {
    $('cnl-ing').value = text || '';
    st.ing.src = text ? (src || 'typed') : null;
    renderIng(); render(); paint();
  }
  // A list framed on its own may have no "Ingredients:" header: keep the words, drop stray symbols and blank lines.
  function cleanList(t) {
    return String(t || '').split(/\n+/).map(function (l) { return l.replace(/[|_~¢©®«»]+/g, ' ').replace(/\s{2,}/g, ' ').trim(); })
      .filter(function (l) { return (l.match(/[A-Za-z]{3,}/g) || []).length >= 1; }).join(' ').trim();
  }
  // A photo or PDF read for one check fills only that check.
  function done(p, text, src, msg) {
    if (mode === 'ing') {
      var ing = tidy(p.ingredients || cleanList(text));
      if (!ing) { msgFor('ing', 'No ingredient list was found in this picture. Retake it with the list filling the box, or type it below.'); return; }
      setIng(ing, src);
      msgFor('ing', msg + (p.ingredients ? '' : ' No "Ingredients" heading was seen, so the whole picture was read as the list.'));
      nextUp('ing');
      return;
    }
    var before = isDb(st.nf.src) ? vals() : null, hadIng = !!$('cnl-ing').value.trim();
    fillParsed(p, msg, true, src);
    var extra = '';
    if (before) {
      // compare per 100 g: the database may give per 100 g while the pack gives per serving
      var after = vals(), k1 = per100k(before), k2 = per100k(after);
      if (k1 && k2) {
        var both = FIELDS.filter(function (f) { return before[f[0]] != null && after[f[0]] != null; }).map(function (f) { return f[1].toLowerCase(); });
        var diff = FIELDS.filter(function (f) { var a = before[f[0]] == null ? null : before[f[0]] * k1, b = after[f[0]] == null ? null : after[f[0]] * k2; return a != null && b != null && Math.abs(a - b) > Math.max(1, Math.abs(a) * 0.1); })
          .map(function (f) { return f[1] + ' ' + fmt(before[f[0]] * k1, 1) + ' → ' + fmt(after[f[0]] * k2, 1) + ' ' + f[2]; });
        extra = diff.length ? ' The pack differs from the database (per 100 g): ' + diff.join('; ') + '. The values from the pack are used.' : both.length ? ' The pack agrees with the database on ' + both.join(', ') + '.' + (both.length < FIELDS.length ? ' Other values could not be compared.' : '')
          : ' The pack and the database list different nutrients, so nothing could be compared. The values from the pack are used.';
      } else extra = ' The pack\'s values replace the database values (' + (after.basis ? 'add the serving size' : 'choose what the label values are for') + ' to compare them).';
    }
    if (p.ingredients && !hadIng) {
      pendingIng = p.ingredients;
      msgFor('nf', msg + extra, 'warn', ' <button type="button" class="cn-chip" id="cnl-useing">This picture also shows an ingredient list: use it in the Ingredients Check</button>');
      $('cnl-useing').addEventListener('click', function () { setIng(pendingIng, src); msgFor('nf', ''); go('ing'); });
    } else msgFor('nf', msg + extra);
    nextUp('nf');
  }
  var pendingIng = '';
  function per100k(v) { return v.basis === '100g' ? 1 : (v.basis === 'serving' && v.servingG ? 100 / v.servingG : null); }
  // Stray marks from the pack edge ("i Cooked Beef", ": Iodized Salt") come off each line's ends.
  function tidy(t) {
    return String(t || '').split(/\n+/).map(function (l) {
      return l.replace(/^(?:[^A-Za-z0-9(]+|[A-Za-z](?=\s)\s*)+/, '').replace(/(?:\s[^A-Za-z0-9).,\]]+|\s[A-Za-z])+$/, '').trim();
    }).filter(Boolean).join(' ')
      .replace(/[{}|~¢©®«»]+/g, ' ').replace(/([,;])\s*[:;.'"`]+\s+/g, '$1 ').replace(/([,;])\s+[a-z]\s+(?=[A-Z])/g, '$1 ')
      .replace(/\s+([,.;)])/g, '$1').replace(/\s{2,}/g, ' ').trim();
  }
  function val(id) { var v = $(id).value.trim().replace(',', ''); if (v === '') return null; v = +v; return isFinite(v) && v >= 0 ? v : null; }

  function render() {
    var out = $('cnl-out');
    var p = profile.get();
    if (!p) {   // no confirmed patient: no verdict, and nothing left over from the last one
      lastNF = null;
      out.innerHTML = FIELDS.some(function (f) { return val('cnl-' + f[0]) !== null; }) ? U.needProfile('The label values are kept. Confirm whose targets to use, then the verdict appears here.') : '';
      return;
    }
    var t = N.targets(p), b = N.mealBudget(t);
    var basis = $('cnl-basis').value, sg = val('cnl-sg'), amt = val('cnl-amt'), au = $('cnl-amtu').value;
    var vals = {}; FIELDS.forEach(function (f) { vals[f[0]] = val('cnl-' + f[0]); });
    var any = FIELDS.some(function (f) { return vals[f[0]] !== null; });
    if (!any) { out.innerHTML = ''; lastNF = null; return; }
    // factor from label basis to the amount eaten
    var factor = null, why = '';
    if (amt === null) amt = au === 'g' ? sg : 1;
    if (basis !== 'serving' && basis !== '100g') why = 'Choose what the label values are for (per serving, or per 100 g or 100 mL) to see the verdict. This label shows more than one column.';
    else if (amt === null) why = 'Enter the serving size or the amount eaten to see the verdict.';
    else if (basis === 'serving') {
      if (au === 'serving') factor = amt;
      else if (sg) factor = amt / sg;
      else why = 'Enter the serving size in grams to convert grams eaten.';
    } else {
      if (au === 'g') factor = amt / 100;
      else if (sg) factor = amt * sg / 100;
      else why = 'Enter the serving size in grams, or the grams eaten.';
    }
    if (factor === null) { out.innerHTML = '<div class="cn-alert warn">' + esc(why) + '</div>'; lastNF = null; return; }
    var e = {}; FIELDS.forEach(function (f) { e[f[0]] = vals[f[0]] === null ? null : vals[f[0]] * factor; });
    var adds = N.scanIngredients($('cnl-ing').value);
    var addP = adds.filter(function (a) { return a.kind === 'phosphorus'; }), addK = adds.filter(function (a) { return a.kind === 'potassium'; }), addNa = adds.filter(function (a) { return a.kind === 'sodium'; });
    var hasIng = !!$('cnl-ing').value.trim();

    var reasons = [], worst = 'ok', rank = { ok: 0, info: 0, caution: 1, unknown: 1, high: 2, low: 1 };
    function bump(l) { if (rank[l] > rank[worst]) worst = l; }
    [['sodium', 'Sodium', b.sodium], ['potassium', 'Potassium', b.potassium], ['phosphorus', 'Phosphorus', b.phosphorus]].forEach(function (x) {
      if (!x[2]) return;
      var lv = N.rate(e[x[0]], x[2]).level;
      if (lv === 'high') reasons.push(x[1] + ' is ' + Math.round(e[x[0]] / x[2] * 100) + '% of this patient\'s target for one meal');
      else if (lv === 'caution') reasons.push(x[1] + ' is above this patient\'s target for one meal (' + Math.round(e[x[0]] / x[2] * 100) + '%)');
      else if (lv === 'unknown') reasons.push(x[1] + ' is not on the label, so it cannot be judged');
      bump(lv);
    });
    if (addP.length && b.phosphorus) { reasons.push('Phosphate additive in the ingredients: absorbed far more than natural phosphorus'); bump(e.phosphorus === null ? 'high' : 'caution'); }
    if (addK.length && b.potassium && addK.some(function (a) { return /chloride|508|kcl/i.test(a.text); })) { reasons.push('Contains potassium chloride (salt substitute)'); bump('high'); }
    else if (addK.length && b.potassium) { reasons.push('Potassium additive in the ingredients'); bump('caution'); }
    // Late CKD or PD with no serum potassium: the food's potassium was not compared with anything, so never call it a fit.
    var kOpen = t.potassium.assumed && !t.potassium.restrict && N.STAGES[t.stage].late;
    if (kOpen) reasons.push('Potassium was not judged: no serum potassium entered for this patient');
    if (kOpen && worst === 'ok') worst = 'unjudged';
    var title = { unjudged: 'Potassium not judged: enter the serum potassium', ok: 'Fits this patient\'s targets for one meal', caution: 'Use with care: smaller amount or less often', high: 'Not a good fit for this patient', unknown: 'Not enough on the label to judge' }[worst];
    if (worst === 'unjudged') worst = 'unknown';
    lastNF = { worst: worst, title: title, reasons: reasons, amount: au === 'g' ? fmt(amt, 1) + ' g' : fmt(amt, 1) + ' serving' + (amt === 1 ? '' : 's'),
      rows: [['sodium', 'Sodium'], ['potassium', 'Potassium'], ['phosphorus', 'Phosphorus']].map(function (x) {
        var bud = b[x[0]], v = e[x[0]], r = bud ? N.rate(v, bud) : null;
        return { name: x[1], value: v, budget: bud, level: r ? r.level : (v === null ? 'unknown' : 'info'), pct: r && r.pct !== null ? Math.round(r.pct) : null };
      }) };
    var html = '<div class="cn-verdict ' + worst + '" role="status"><span class="cn-dot" aria-hidden="true"></span><div><h4>' + title + '</h4>' +
      '<p>For the amount eaten (' + (au === 'g' ? fmt(amt, 1) + ' g' : fmt(amt, 1) + ' serving' + (amt === 1 ? '' : 's')) + '), ' + esc(t.stageLabel) + (p.weight ? ', ' + fmt(p.weight, 1) + ' kg' : '') + '.</p>' +
      (reasons.length ? '<ul>' + reasons.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>' : '') + '</div></div>';
    var missK = 'Not on the label. Most Philippine labels do not list potassium; that does not mean zero.';
    var missP = 'Not on the label. Most labels do not list phosphorus; that does not mean zero.';
    html += '<h4 class="cnc-sub cx-only">Sodium, potassium and phosphorus <small>amount eaten vs. the patient\'s targets for one meal</small></h4><div class="cn-tiles">' +
      U.tile({ name: 'Sodium', value: e.sodium, unit: 'mg', budget: b.sodium, extra: addNa.length ? 'Also contains: ' + esc(addNa.map(function (a) { return a.text; }).join(', ')) : '' }) +
      U.tile({ name: 'Potassium', value: e.potassium, unit: 'mg', budget: b.potassium, noBudget: e.potassium === null ? missK : t.potassium.src,
        extra: e.potassium === null && b.potassium ? esc(missK) : (addK.length ? 'Potassium additive: ' + esc(addK.map(function (a) { return a.text; }).join(', ')) : '') }) +
      U.tile({ name: 'Phosphorus', value: e.phosphorus, unit: 'mg', budget: b.phosphorus, noBudget: e.phosphorus === null ? missP : t.phosphorus.src,
        extra: (e.phosphorus === null && b.phosphorus ? esc(missP) + ' ' : '') + (addP.length ? 'Phosphate additive: ' + esc(addP.map(function (a) { return a.text; }).join(', ')) : '') }) +
      '</div>' + coll('cnl-more-nums', 'Protein, energy and carbohydrate', '<div class="cn-tiles">' +
      (N.STAGES[t.stage].dialysis
        ? U.tile({ name: 'Protein', value: e.protein, unit: 'g', budget: null, noBudget: b.proteinLo ? 'Dialysis goal: at least ' + fmt(b.proteinLo) + ' g per meal, from all foods together' : 'Enter weight for a protein goal' })
        : U.tile({ name: 'Protein', value: e.protein, unit: 'g', budget: b.proteinHi, budgetLabel: 'upper meal target', noBudget: 'Enter weight for a protein target' })) +
      U.tile({ name: 'Energy', value: e.kcal, unit: 'kcal', budget: null, noBudget: b.energyLo ? 'Meal share of 25–35 kcal/kg/day: ' + fmt(b.energyLo) + '–' + fmt(b.energyHi) + ' kcal' : 'Enter weight for an energy range' }) +
      U.tile({ name: 'Carbohydrate', value: e.carb, unit: 'g', budget: null, noBudget: e.sugar !== null ? 'Sugars ' + fmt(e.sugar, 1) + ' g' + (p.diabetes ? ' (diabetes: count these carbs)' : '') : (p.diabetes ? 'Diabetes: count these carbs' : 'For information') }) +
      '</div>');
    if (notes.length) html += '<p class="cn-note">' + esc(notes.join('. ')) + '.</p>';
    out.innerHTML = html;
  }

  // ── Ingredients check ──
  var IARC_MEANING = { '1': 'Group 1: carcinogenic to humans', '2A': 'Group 2A: probably carcinogenic to humans', '2B': 'Group 2B: possibly carcinogenic to humans' };
  function refList(keys) {
    return '<ol>' + keys.map(function (k) { var r = IG.REFS[k]; return r ? '<li>' + esc(r.c) + (r.u ? ' <a href="' + esc(r.u) + '" target="_blank" rel="noopener">' + esc(r.u.replace(/^https?:\/\//, '').replace(/\/$/, '')) + '</a>' : '') + '</li>' : ''; }).join('') + '</ol>';
  }
  function itemHtml(it, ctxLabel) {
    var e = it.e, found = it.matches.slice(0, 6).join(', ') + (it.pos !== null && it.pos < 3 ? ' · among the first three ingredients' : '');
    var head = '<span class="cni-lv ' + it.level + '">' + esc(it.levelName) + '</span><b>' + esc(e.name) + '</b>' +
      (it.iarc ? '<span class="cni-tag">IARC ' + esc(it.iarc) + '</span>' : '') + (e.reg && /revoked|banned|removed|not permitted/i.test(e.reg) ? '<span class="cni-tag">Restricted abroad</span>' : '') +
      '<span class="cni-found">Found: ' + esc(found) + (e.short ? ' · ' + esc(e.short) : '') + '</span>';
    var body = '<div class="cni-body">' +
      '<p><b>Why it matters.</b> ' + esc(e.why) + '</p>' +
      (it.ctxNote ? '<p><b>' + esc(e.cat === 'kidney' ? 'For ' + ctxLabel.toLowerCase().replace(/^ckd/, 'CKD') : 'For kidney patients') + '.</b> ' + esc(it.ctxNote) + '</p>' : '') +
      (it.iarc ? '<p><b>Cancer classification.</b> IARC ' + esc(IARC_MEANING[it.iarc]) + '. IARC rates how sure we are that something can cause cancer, not how much risk a normal serving carries.</p>' : '') +
      (e.reg ? '<p><b>Regulators.</b> ' + esc(e.reg) + '</p>' : '') +
      (e.names ? '<p><b>Names on labels.</b> ' + esc(e.names) + '</p>' : '') +
      (e.src && e.src.length ? '<p style="margin:8px 0 0"><b>Sources</b></p>' + refList(e.src) : '') + '</div>';
    // Screen: folded <details>. Print: a plain copy, because Safari (iPhone, iPad, Mac) never prints the inside of a
    // closed <details> and may not fire beforeprint, so the flags were missing from printed and saved pages.
    return '<details class="cni-item cni-scr ' + it.level + '"><summary>' + head + '</summary>' + body + '</details>' +
      '<div class="cni-item cni-prt ' + it.level + '"><div class="cni-psum">' + head + '</div>' + body + '</div>';
  }
  function renderIng() {
    var box = $('cnl-ingout'), txt = $('cnl-ing').value;
    if (!IG) { box.innerHTML = ''; lastIng = null; return; }
    if (!txt.trim()) { lastIng = null; box.innerHTML = '<p class="cn-sub" style="margin:4px 0 0">Paste or type an ingredient list, or read a label photo or PDF above. Flags appear here.</p>'; return; }
    var p = profile.get();
    if (!p) { lastIng = null; box.innerHTML = U.needProfile('The ingredient list is kept. The kidney cautions depend on the stage and potassium of the patient.'); return; }
    var hyperK = N.potassiumPolicy(p).band === 'high';   // the serum value counts, not only the history box
    var r = IG.scan(/ingredients?\s*[:;.]|sangkap/i.test(txt) ? txt : 'Ingredients: ' + txt, { stage: p.stage, hyperkalemia: hyperK });
    var cnt = { avoid: 0, limit: 0, note: 0 }; r.items.forEach(function (i) { cnt[i.level]++; });
    lastIng = { cnt: cnt, ctx: r.ctxLabel, avoid: r.items.filter(function (i) { return i.level === 'avoid'; }).map(function (i) { return i.e.name; }),
      limit: r.items.filter(function (i) { return i.level === 'limit'; }).map(function (i) { return i.e.name; }) };
    var html = '<p class="cn-sub" style="margin:0 0 6px">Judged for: <b>' + esc(r.ctxLabel) + '</b>' + (hyperK ? ', with high potassium' : '') + ' (change it in the profile at the top).</p>';
    if (!r.items.length) {
      html += '<div class="cn-verdict ok"><span class="cn-dot" aria-hidden="true"></span><div><h4>Nothing on the watch list was recognized</h4><p>No phosphate, potassium or sodium additives, flagged herbs or classified additives were found in the list as read. OCR can miss words: compare with the pack. The amounts of sodium, potassium and phosphorus still matter (see the values above).</p></div></div>';
    } else {
      html += '<div class="cni-sum">' + ['avoid', 'limit', 'note'].filter(function (l) { return cnt[l]; }).map(function (l) { return '<span class="' + l + '">' + cnt[l] + ' ' + IG.LEVEL_NAME[l] + '</span>'; }).join('') + '</div>';
      var GH = { kidney: '<h4 class="cni-h">Kidney cautions<small>From kidney physiology, by stage: phosphate, potassium, sodium, aluminum, herbs.</small></h4>',
        general: '<h4 class="cni-h">General health and cancer flags<small>For everyone. A classification describes the strength of evidence, not the size of the risk.</small></h4>' };
      var main = '', more = '';
      ['kidney', 'general'].forEach(function (g) {
        var big = r[g].filter(function (i) { return i.level !== 'note'; }), small = r[g].filter(function (i) { return i.level === 'note'; });
        if (big.length) main += GH[g] + big.map(function (i) { return itemHtml(i, r.ctxLabel); }).join('');
        if (small.length) more += GH[g] + small.map(function (i) { return itemHtml(i, r.ctxLabel); }).join('');
      });
      html += main + (more ? coll('cni-more', cnt.note + ' more ' + (cnt.note === 1 ? 'thing' : 'things') + ' good to know', more, !main) : '');
    }
    html += coll('cni-about', 'What this check can and cannot see', '<p class="cni-foot">An ingredient list shows what was added, in order by weight, not how much. It cannot show contaminants such as aflatoxin, acrylamide or heavy metals. Matching is by word and INS/E code, so check the pack itself. This is education to support a conversation with your nephrologist and renal dietitian, not individual advice.</p>', false, 'cx-quiet');
    box.innerHTML = html;
  }

  // ── Barcode Check: number read on this device; the online lookup only if the reader allows it ──
  var CAM = window.RCMLabelCam, PREF_KEY = 'rcm-label-checks', OFF = 'https://world.openfoodfacts.org';
  var pref = (function () {
    var d = { order: ['barcode', 'ing', 'nf'], off: {}, lookup: 'ask' };
    try { var x = JSON.parse(localStorage.getItem(PREF_KEY) || 'null'); if (x && x.order && x.order.length === 3) { d.order = x.order; d.off = x.off || {}; d.lookup = /^(ask|yes|no)$/.test(x.lookup) ? x.lookup : 'ask'; } } catch (e) {}
    return d;
  })();
  function savePref() { try { localStorage.setItem(PREF_KEY, JSON.stringify(pref)); } catch (e) {} }
  var lookups = [];   // times of recent lookups: Open Food Facts allows 15 product reads a minute per address; stay under 10
  var cache = {};
  function g2mg(x) { return x == null || x === '' || !isFinite(+x) ? null : Math.round(+x * 1000); }
  function num(x) { return x == null || x === '' || !isFinite(+x) ? null : Math.round(+x * 10) / 10; }
  // 'en:e102' -> 'E102', 'en:flavour-enhancer' -> 'flavour enhancer'
  // pack photos are hotlinked from Open Food Facts (CC BY-SA), only after the reader allowed lookups; https only
  function imgUrl(u) { u = String(u || ''); return /^https:\/\/(images|static)\.openfoodfacts\.org\/[\w\/.\-]+\.(jpe?g|png|webp)$/i.test(u) ? u : ''; }
  var PHOTO_CREDIT = 'Pack photos © Open Food Facts contributors, <a href="https://creativecommons.org/licenses/by-sa/3.0/deed.en" target="_blank" rel="noopener">CC BY-SA 3.0</a>.';
  function tagName(t) { t = String(t || '').replace(/^[a-z]{2}:/, ''); return /^e\d/.test(t) ? t.toUpperCase() : t.replace(/-/g, ' ').replace(/flavour/g, 'flavor').replace(/colour/g, 'color'); }
  // General food scores from Open Food Facts (Nutri-Score, NOVA, Green-Score): shown beside, never inside, the kidney verdict
  var NOVA_NAME = { 1: 'unprocessed or minimally processed', 2: 'processed culinary ingredient', 3: 'processed food', 4: 'ultra-processed food' };
  function scoresHtml(pr) {
    if (!pr.ns && !pr.nova && !pr.gs) return '<p class="cn-sub">No Nutri-Score, NOVA group or Green-Score on Open Food Facts for this product yet.</p>';
    function tile(cls, val, name, what) { return '<div class="cnb-sc ' + cls + '"><span class="cnb-gr">' + esc(val) + '</span><b>' + name + '</b><small>' + what + '</small></div>'; }
    var h = '<div class="cnb-scores" role="group" aria-label="General food scores">' +
      (pr.ns ? tile('ns ns-' + pr.ns.toLowerCase(), pr.ns, 'Nutri-Score', 'Overall nutrition, A best to E worst') : '') +
      (pr.nova ? tile('nova nova-' + pr.nova, pr.nova, 'NOVA', NOVA_NAME[pr.nova]) : '') +
      (pr.gs ? tile('gs gs-' + pr.gs.replace('+', 'p').toLowerCase(), pr.gs, 'Green-Score', 'Environmental impact, A+ best to F worst') : '') + '</div>';
    if (pr.nova) h += coll('cnb-nova', 'What is NOVA?', novaHtml(pr.nova), false, 'cx-nova-coll');
    if (pr.nova === 4 && pr.upf.length) h += '<p class="cn-sub" style="margin:6px 0 0"><b>Ultra-processing markers:</b> ' + esc(pr.upf.slice(0, 8).join(', ')) + '.</p>';
    else if (pr.adds.length) h += '<p class="cn-sub" style="margin:6px 0 0"><b>Additives listed:</b> ' + esc(pr.adds.slice(0, 10).join(', ')) + '.</p>';
    h += '<p class="cn-sub" style="margin:6px 0 0">These scores are for the general public and come from the database. They do not count potassium or phosphorus, so a product with a good Nutri-Score can still be wrong for kidney disease. The kidney verdict is in the Nutrition Facts Check, and the Ingredients Check names each additive.</p>';
    return '<div class="cnb-gen"><h4 class="cnc-sub">General food scores <small>Open Food Facts</small></h4>' + h + '</div>';
  }
  function fromOff(pr) {
    var n = pr.nutriments || {}, sq = num(pr.serving_quantity);
    var per = n['energy-kcal_serving'] != null || n.sodium_serving != null ? (sq ? 'serving' : null) : null;
    var k = per ? '_serving' : '_100g';
    var v = {
      kcal: num(n['energy-kcal' + k]), protein: num(n['proteins' + k]), carb: num(n['carbohydrates' + k]), sugar: num(n['sugars' + k]), fat: num(n['fat' + k]),
      sodium: g2mg(n['sodium' + k]), potassium: g2mg(n['potassium' + k]), phosphorus: g2mg(n['phosphorus' + k])
    };
    // a database 0 for potassium or phosphorus is almost always a blank someone filled with 0 (e.g. noodles with
    // sodium polyphosphate listed at 0 mg phosphorus): treat it as unknown, never as zero
    var zeroed = [];
    ['potassium', 'phosphorus'].forEach(function (x) { if (v[x] === 0) { v[x] = null; zeroed.push(x); } });
    if (v.kcal == null && n['energy' + k] != null && (n['energy_unit'] === 'kJ' || !n['energy-kcal' + k])) v.kcal = Math.round(+n['energy' + k] / 4.184);
    var ing = (pr.ingredients_text_en || pr.ingredients_text || '').trim();
    return {
      name: (pr.product_name_en || pr.product_name || pr.generic_name || '').trim(), brand: String(pr.brands || '').split(',')[0].trim(),
      qty: pr.quantity || '', serving: pr.serving_size || '', per100: !per, servingG: sq, vals: v, ing: ing,
      zeroed: zeroed, ns: /^[a-e]$/i.test(pr.nutriscore_grade || '') ? pr.nutriscore_grade.toUpperCase() : null, nova: /^[1-4]$/.test(String(pr.nova_group || '')) ? +pr.nova_group : null,
      gs: (function (g) { return /^(a\+|[a-f])$/i.test(g || '') ? g.toUpperCase() : null; })(pr.environmental_score_grade || pr.ecoscore_grade),
      upf: (function (m) { m = m && m['4']; return Array.isArray(m) ? m.map(function (x) { return tagName(x && x[1]); }).filter(Boolean).filter(function (v, i, a) { return a.indexOf(v) === i; }) : []; })(pr.nova_groups_markers),
      adds: (pr.additives_tags || []).map(tagName).filter(Boolean), img: imgUrl(pr.image_front_small_url), imgBig: imgUrl(pr.image_front_url),
      nVals: FIELDS.filter(function (f) { return v[f[0]] != null; }).length, edited: pr.last_modified_t ? new Date(pr.last_modified_t * 1000) : null
    };
  }
  function lookup(code) {
    if (cache[code]) return Promise.resolve(cache[code]);
    var now = Date.now(); lookups = lookups.filter(function (t) { return now - t < 60000; });
    if (lookups.length >= 10) return Promise.reject(new Error('Many lookups in the last minute. Wait a moment and try again (Open Food Facts limits how often each phone can ask).'));
    if (navigator.onLine === false) return Promise.reject(new Error('You are offline, so the barcode could not be looked up. Go on with the photo checks; they work offline.'));
    lookups.push(now);
    var ctl = window.AbortController ? new AbortController() : null, t = setTimeout(function () { if (ctl) ctl.abort(); }, 9000);
    var fields = 'code,product_name,product_name_en,generic_name,brands,quantity,serving_size,serving_quantity,ingredients_text,ingredients_text_en,nutriments,nutriscore_grade,nova_group,nova_groups_markers,environmental_score_grade,ecoscore_grade,additives_tags,image_front_small_url,image_front_url,last_modified_t';
    // only the barcode number leaves the device (no profile, no photo); the app name lets Open Food Facts see who is asking
    return fetch(OFF + '/api/v2/product/' + code + '.json?fields=' + fields + '&app_name=Cibus&app_version=1', { signal: ctl && ctl.signal, credentials: 'omit', referrerPolicy: 'no-referrer' })
      .then(function (r) { clearTimeout(t); if (r.status === 404) return { status: 0 }; if (!r.ok) throw new Error('Open Food Facts did not answer (' + r.status + '). Go on with the photo checks.'); return r.json(); })
      .then(function (j) { var out = j && j.status === 1 && j.product ? fromOff(j.product) : null; cache[code] = { p: out }; return cache[code]; })
      .catch(function (e) { clearTimeout(t); throw e.name === 'AbortError' ? new Error('Open Food Facts took too long to answer. Go on with the photo checks.') : e; });
  }
  function gotCode(code, how) {
    code = String(code || '').replace(/\D/g, '');
    $('cnb-code').value = code;
    if (!CAM || !CAM.validCode(code)) { msgFor('barcode', 'That number does not look like a product barcode (8, 12 or 13 digits with a valid last digit). Check it against the pack.'); return; }
    var note = newProduct(code); $('cnb-code').value = code;
    $('cnb-res').querySelectorAll('.cnb-pick').forEach(function (x) { var y = x.dataset.code === code; x.classList.toggle('on', y); x.setAttribute('aria-pressed', y ? 'true' : 'false'); });
    st.barcode = { src: how || 'typed', code: code, product: null, state: 'read' };
    msgFor('barcode', note);
    paint();
    if (pref.lookup !== 'no' && navigator.onLine === false) { st.barcode.state = 'error'; bOut('<p class="cn-sub" style="margin:0">Barcode <b>' + esc(code) + '</b> read. You are offline, so it was not looked up. Go on with the photo checks; they work offline.</p>'); paint(); nextUp('barcode', true); return; }
    if (pref.lookup === 'yes') return doLookup(code);
    if (pref.lookup === 'no') { bOut('<p class="cn-sub" style="margin:0">Barcode <b>' + esc(code) + '</b> read. Online lookup is off, so nothing was sent. You can turn it on under <b>Choose your checks</b>.</p>'); nextUp('barcode'); return; }
    bOut('<div class="cnb-ask" role="group" aria-label="Look up this barcode online?"><p><b>Look up barcode ' + esc(code) + '?</b> Only the barcode number is sent, to the Cibus database and Open Food Facts. Your profile, photos and results stay on this device.</p>' +
      '<div class="cn-row"><button type="button" class="cn-btn" data-lk="once">Look it up</button><button type="button" class="cn-btn cn-ghost" data-lk="yes">Always look up</button><button type="button" class="cn-btn cn-ghost" data-lk="no">Don\'t look up</button></div></div>');
    $('cnb-out').querySelectorAll('[data-lk]').forEach(function (bt) {
      bt.addEventListener('click', function () {
        var k = bt.dataset.lk;
        if (k !== 'once') { pref.lookup = k; savePref(); syncPrefUI(); }
        if (k === 'no') { bOut('<p class="cn-sub" style="margin:0">Nothing was sent. Go on with the photo checks.</p>'); nextUp('barcode'); }
        else doLookup(code);
      });
    });
  }
  function bOut(h) { $('cnb-out').innerHTML = h; }
  // the shared Cibus database (labels readers shared and Dr. Rivero approved): same origin, barcode number only
  function ownLabel(code) {
    if (navigator.onLine === false || !window.fetch) return Promise.resolve(null);
    var ctl = window.AbortController ? new AbortController() : null, t = setTimeout(function () { if (ctl) ctl.abort(); }, 6000);
    return fetch('/api/cibus?code=' + code, { signal: ctl && ctl.signal, credentials: 'omit' })
      .then(function (r) { clearTimeout(t); return r.ok ? r.json() : null; })
      .then(function (j) { return j && j.found && j.label ? j.label : null; }, function () { clearTimeout(t); return null; });
  }
  function fillFromDb(pr, src, msg) {   // was a second fillFrom(), which replaced the text one: samples, Type values and Re-read failed
    var used = [], nV = FIELDS.filter(function (f) { return pr.vals[f[0]] != null; }).length;
    if (pr.ing && !st.ing.src) { setIng(pr.ing, src); used.push('Ingredients Check'); }
    if (nV && !st.nf.src) {
      fillParsed({ notes: [], per100: pr.per100, servingG: pr.servingG, kcal: pr.vals.kcal, protein: pr.vals.protein, sodium: pr.vals.sodium, potassium: pr.vals.potassium,
        phosphorus: pr.vals.phosphorus, carb: pr.vals.carb, sugar: pr.vals.sugar, fat: pr.vals.fat }, msg, true, src);
      used.push('Nutrition Facts Check');
    }
    return used;
  }
  var product = 0, lookupNo = 0;   // both only go up: an answer for an earlier product or an earlier lookup is dropped
  function doLookup(code) {
    var mine = product, no = ++lookupNo;
    bOut('<p class="cn-sub" style="margin:0">Looking up ' + esc(code) + '…</p>');
    Promise.all([ownLabel(code), lookup(code).then(function (r) { return r; }, function (e) { return { err: e }; })]).then(function (res) {
      if (mine !== product || no !== lookupNo) return;
      var own = res[0], r = res[1], pr = r.p || null, html = '', urgent = false;
      if (own) {
        var nV = FIELDS.filter(function (f) { return own.vals[f[0]] != null; }).length;
        var used = fillFromDb(own, 'rcm', 'From the Cibus database (a label shared by a reader and reviewed by Renal Care Matters), not checked against this pack. Take a photo of the panel to confirm.');
        html += '<div class="cnb-prod cnb-own"><span class="cnb-db own">Cibus database · reviewed ' + esc(own.reviewed) + '</span><h4>' + esc(own.name || 'Unnamed product') + '</h4>' +
          '<p class="cn-sub" style="margin:0">' + esc([own.brand, own.qty].filter(Boolean).join(' · ')) + '</p>' +
          '<ul class="cnb-has"><li class="' + (own.ing ? 'y' : 'n') + '">Ingredient list ' + (own.ing ? 'found' : 'missing') + '</li><li class="' + (nV >= 3 ? 'y' : 'n') + '">Nutrition values: ' + nV + ' of 8' + (own.vals.potassium == null ? ' (no potassium)' : '') + (own.vals.phosphorus == null ? ' (no phosphorus)' : '') + '</li></ul>' +
          (used.length ? '<p class="cn-sub">Filled in: ' + esc(used.join(' and ')) + '. A reader read this from the pack and Renal Care Matters reviewed it, but packs change: confirm with a photo.</p>' : '<p class="cn-sub">Your own photo readings are kept.</p>') + '</div>';
      }
      if (r.err && !own) { st.barcode.state = 'error'; bOut('<p class="cn-sub" style="margin:0">' + esc(r.err.message || String(r.err)) + '</p>'); paint(); nextUp('barcode'); return; }
      st.barcode.product = pr && own ? Object.assign({}, pr, { name: own.name || pr.name, brand: own.brand || pr.brand, qty: own.qty || pr.qty }) : pr || (own ? { name: own.name, brand: own.brand, qty: own.qty, ns: null, nova: null, gs: null } : null);
      st.barcode.state = st.barcode.product ? 'found' : 'missing';
      var link = OFF + '/product/' + code, attrib = '<p class="cnb-attrib">Product data © Open Food Facts contributors, under the <a href="https://opendatacommons.org/licenses/odbl/1-0/" target="_blank" rel="noopener">Open Database License</a>. <a href="' + link + '" target="_blank" rel="noopener">See this product on Open Food Facts</a>.</p>';
      if (pr && pr.img) attrib = attrib.replace('</p>', ' ' + PHOTO_CREDIT + ' Compare the photo with your pack: it may show an older design.</p>');
      if (!pr && !own) {
        bOut('<p class="cn-sub" style="margin:0"><b>Not in the Cibus database or Open Food Facts yet.</b> Many products sold in the Philippines, local and imported, are missing. Go on with the Ingredients Check and Nutrition Facts Check using photos of the pack. Afterwards you can share the label from the summary so the next person finds it.</p>');
        paint(); nextUp('barcode', true); showAnswer(); return;
      }
      if (pr) {
        var hasIng = !!pr.ing, hasNf = pr.nVals >= 3;
        var used2 = fillFromDb(pr, 'db', 'From Open Food Facts, not checked against this pack. Take a photo of the panel to confirm.');
        var miss = [];
        if (!hasIng) miss.push('no ingredient list'); if (!hasNf) miss.push(pr.nVals ? 'only ' + pr.nVals + ' of 8 nutrition values' : 'no nutrition values');
        urgent = !own && !!miss.length;
        html += '<div class="cnb-prod">' + (pr.img ? '<a class="cnb-photo" href="' + esc(pr.imgBig || pr.img) + '" target="_blank" rel="noopener"><img src="' + esc(pr.img) + '" alt="Front of the pack as photographed by an Open Food Facts contributor" loading="lazy" referrerpolicy="no-referrer" onerror="this.parentNode.remove()"></a>' : '') +
          '<span class="cnb-db">Open Food Facts · not checked against this pack</span><h4>' + esc(pr.name || 'Unnamed product') + '</h4>' +
          '<p class="cn-sub" style="margin:0">' + esc([pr.brand, pr.qty].filter(Boolean).join(' · ')) + (pr.serving ? ' · serving ' + esc(pr.serving) : '') + '</p>' +
          '<ul class="cnb-has"><li class="' + (hasIng ? 'y' : 'n') + '">Ingredient list ' + (hasIng ? 'found' : 'missing') + '</li><li class="' + (hasNf ? 'y' : 'n') + '">Nutrition values: ' + pr.nVals + ' of 8' + (pr.vals.potassium == null ? ' (no potassium)' : '') + (pr.vals.phosphorus == null ? ' (no phosphorus)' : '') + '</li></ul>' +
          (used2.length ? '<p class="cn-sub">Filled in: ' + esc(used2.join(' and ')) + '. Packs change and entries have mistakes, so confirm each with a photo of the pack.</p>' : (own ? '<p class="cn-sub">The Cibus database values are used; this entry is shown for its scores and photo.</p>' : '<p class="cn-sub">Your own photo readings are kept; the database did not replace them.</p>')) +
          (pr.zeroed.length ? '<p class="cn-sub">The database lists ' + esc(pr.zeroed.join(' and ')) + ' as 0, which usually means nobody entered it. It is treated as unknown, not zero.</p>' : '') +
          (miss.length && !own ? '<p class="cn-sub"><b>Incomplete entry</b> (' + esc(miss.join(', ')) + '): photograph the pack for the missing part.</p>' : '') + scoresHtml(pr) + attrib + '</div>';
      } else if (r.err) html += '<p class="cn-sub">' + esc(r.err.message || String(r.err)) + '</p>';
      bOut(html); paint(); nextUp('barcode', urgent); showAnswer();
    });
  }
  // ── Share a label with the Cibus database: only what the reader read from the pack, only with consent, reviewed before use ──
  var shared = {};
  function shareable() {
    var c = st.barcode.code, okS = /^(photo|pdf|typed)$/;
    return !!c && (okS.test(st.ing.src || '') || okS.test(st.nf.src || '')) && !shared[c];
  }
  function shareUI() {
    var box = $('cnl-share'); if (!box) return;
    if (!shareable()) { if (!shared[st.barcode.code]) box.innerHTML = ''; return; }
    if (box.dataset.code === st.barcode.code && box.innerHTML) return;
    box.dataset.code = st.barcode.code;
    box.innerHTML = '<button type="button" class="cn-btn cn-ghost" id="cnl-sharebtn">Share this label with the Cibus database</button>';
    $('cnl-sharebtn').addEventListener('click', openShare);
  }
  function openShare() {
    var box = $('cnl-share'), pr = st.barcode.product || {}, okS = /^(photo|pdf|typed)$/;
    var sendIng = okS.test(st.ing.src || ''), sendNf = okS.test(st.nf.src || '');
    box.innerHTML = '<form class="cnl-shareform" id="cnl-shareform"><h4 class="cnc-sub">Share this label</h4>' +
      '<p class="cn-sub">Help the next person who scans barcode <b>' + esc(st.barcode.code) + '</b>. Renal Care Matters checks each label before anyone else sees it.</p>' +
      '<div class="cn-grid"><div class="cn-field"><label for="cs-name">Product name</label><input id="cs-name" maxlength="120" required value="' + esc(pr.name || '') + '" placeholder="e.g. Beef na Beef instant mami"></div>' +
      '<div class="cn-field"><label for="cs-brand">Brand</label><input id="cs-brand" maxlength="80" value="' + esc(pr.brand || '') + '"></div>' +
      '<div class="cn-field"><label for="cs-qty">Pack size</label><input id="cs-qty" maxlength="40" value="' + esc(pr.qty || '') + '" placeholder="e.g. 55 g"></div></div>' +
      '<p class="cn-sub" style="margin:8px 0 4px">What is sent: the barcode, these names, ' + [sendIng ? 'the ingredient list' : '', sendNf ? 'the Nutrition Facts values' : ''].filter(Boolean).join(' and ') + ', as they now read on this page. Correct anything misread first. No photo, profile or patient detail is sent.</p>' +
      '<label class="cnb-ph"><input type="checkbox" id="cs-ok"> I read these from the pack myself and agree to share them</label>' +
      '<label class="cnb-ph"><input type="checkbox" id="cs-off"> Also add it to Open Food Facts, the free public food database, after review (it becomes public there under their open license)</label>' +
      '<input type="text" name="website" id="cs-hp" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">' +
      '<div class="cn-row"><button type="submit" class="cn-btn">Send for review</button><button type="button" class="cn-btn cn-ghost" id="cs-cancel">Cancel</button></div><div id="cs-msg" aria-live="polite"></div></form>';
    var t0 = Date.now();
    $('cs-cancel').addEventListener('click', function () { box.innerHTML = ''; box.dataset.code = ''; shareUI(); });
    $('cnl-shareform').addEventListener('submit', function (e) {
      e.preventDefault();
      var m = $('cs-msg');
      if (!$('cs-ok').checked) { m.innerHTML = '<p class="cn-sub">Tick the box to agree first.</p>'; return; }
      if (navigator.onLine === false) { m.innerHTML = '<p class="cn-sub">You are offline. Share it when you are back online.</p>'; return; }
      if (sendNf && !$('cnl-basis').value) { m.innerHTML = '<p class="cn-sub">First choose what the label values are for: per serving, or per 100 g or 100 mL.</p>'; return; }
      var v = vals(), body = { code: st.barcode.code, name: $('cs-name').value.trim(), brand: $('cs-brand').value.trim(), qty: $('cs-qty').value.trim(),
        consent: true, off_ok: $('cs-off').checked, website: $('cs-hp').value, elapsed: Date.now() - t0,
        src_ing: sendIng ? st.ing.src : null, ingredients: sendIng ? $('cnl-ing').value.trim() : '',
        src_nf: sendNf ? st.nf.src : null, per100: $('cnl-basis').value === '100g', serving_g: $('cnl-sg').value === '' ? null : +$('cnl-sg').value, vals: {} };
      if (sendNf) FIELDS.forEach(function (f) { body.vals[f[0]] = v[f[0]]; });
      var btn = e.submitter || $('cnl-shareform').querySelector('[type=submit]'); btn.disabled = true;
      fetch('/api/cibus', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body), credentials: 'omit' })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { s: r.status, j: j }; }); })
        .then(function (r) {
          if (r.j.ok) { shared[st.barcode.code] = 1; box.innerHTML = '<p class="cn-sub cnl-shared">Thank you. The label was sent for review. Once approved, anyone who scans this barcode gets it.</p>'; return; }
          btn.disabled = false;
          var why = { name: 'Type the product name.', empty: 'There is not enough to share yet: read the ingredient list or at least three nutrition values.', value: 'One of the values looks wrong (' + (r.j.field || '') + '). Check it against the pack.', limit: 'You have shared many labels today. Please try again tomorrow.', queue_full: 'Many labels are waiting for review. Please try again in a few days.', too_fast: 'Please try again.', not_configured: 'Sharing is not available yet.' }[r.j.error];
          m.innerHTML = '<p class="cn-sub">' + esc(why || 'It could not be sent. Please try again later.') + '</p>';
        }, function () { btn.disabled = false; m.innerHTML = '<p class="cn-sub">It could not be sent. Check the connection and try again.</p>'; });
    });
  }
  // ── Search by name: the typed words go to Open Food Facts (Search-a-licious, through our /api/cibus/search;
  // the old /cgi/search.pl now needs an OFF login). Their limit is 10 searches a minute per address and no search-as-you-type,
  // so a search runs only on submit and Cibus stays at 6 a minute. Picking a result reads that product by its number.
  var searches = [], scache = {}, SRCH = 'https://search.openfoodfacts.org/search';
  var SFIELDS = 'code,product_name,product_name_en,brands,quantity,countries_tags,ingredients_text,ingredients_text_en,nutriments,image_front_thumb_url,image_front_small_url';
  function hitOf(h) {
    var n = h.nutriments, ing = h.ingredients_text_en || h.ingredients_text;
    var name = h.product_name_en || h.product_name; if (name && typeof name === 'object') name = name.en || name.main || Object.keys(name).map(function (k) { return name[k]; })[0];
    var br = h.brands; if (Array.isArray(br)) br = br.join(', ');
    var info = n ? { ing: !!(ing && String(ing).trim()), k: n.potassium_100g > 0 || n.potassium_serving > 0, p: n.phosphorus_100g > 0 || n.phosphorus_serving > 0, na: n.sodium_100g != null || n.sodium_serving != null } : null;
    return { code: String(h.code || ''), name: String(name || '').trim(), brand: String(br || '').split(',')[0].trim(), qty: String(h.quantity || ''),
      ph: (h.countries_tags || []).indexOf('en:philippines') >= 0, info: info, img: imgUrl(h.image_front_small_url || h.image_front_thumb_url) };
  }
  function searchOff(q, ph) {
    var key = (ph ? 'ph:' : 'all:') + q.toLowerCase();
    if (scache[key]) return Promise.resolve(scache[key]);
    var now = Date.now(); searches = searches.filter(function (t) { return now - t < 60000; });
    if (searches.length >= 6) return Promise.reject(new Error('Many searches in the last minute. Wait a moment and try again (Open Food Facts limits how often each phone can search).'));
    if (navigator.onLine === false) return Promise.reject(new Error('You are offline, so search is not available. The barcode and photo checks still work.'));
    searches.push(now);
    function get(url, ms) {
      var ctl = window.AbortController ? new AbortController() : null, t = setTimeout(function () { if (ctl) ctl.abort(); }, ms || 10000);
      return fetch(url, { signal: ctl && ctl.signal, credentials: 'omit', referrerPolicy: 'no-referrer' })
        .then(function (r) { clearTimeout(t); if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); }, function (e) { clearTimeout(t); throw e; });
    }
    var sq = q.replace(/["\\:()]/g, ' ').trim();
    var a = SRCH + '?q=' + encodeURIComponent(sq + (ph ? ' countries:"en:philippines"' : '')) + '&langs=en&page_size=20&fields=' + SFIELDS;  // field is 'countries' (countries_tags -> 400)
    // our server first (proper User-Agent, cached, no CORS trouble), then Open Food Facts directly
    return get('/api/cibus/search?q=' + encodeURIComponent(sq) + (ph ? '&ph=1' : ''), 22000).then(function (j) { if (!j || !Array.isArray(j.list)) throw new Error('bad'); return { list: j.list, n: j.n }; })
      .catch(function () { return get(a).then(function (j) { if (!j || !Array.isArray(j.hits)) throw new Error('bad'); return { list: j.hits, n: j.count }; }); })
      .then(function (r) {
        var seen = {}, hits = r.list.map(hitOf).filter(function (h) { if (!/^\d{8,14}$/.test(h.code) || seen[h.code]) return false; seen[h.code] = 1; return true; });
        // entries with more kidney data first (the database often holds several copies of one product)
        function sc(h) { return h.info ? (h.info.ing ? 2 : 0) + (h.info.p ? 2 : 0) + (h.info.k ? 2 : 0) + (h.info.na ? 1 : 0) : 0; }
        hits = hits.map(function (h, i) { return [h, i]; }).sort(function (x, y) { return sc(y[0]) - sc(x[0]) || x[1] - y[1]; }).map(function (x) { return x[0]; });
        scache[key] = { hits: hits, n: r.n || hits.length }; return scache[key];
      }, function (e) { throw new Error(e && e.name === 'AbortError' ? 'Open Food Facts took too long to answer. Try again, or use the barcode or photos.' : 'Open Food Facts search did not answer. Try again later, or use the barcode or photos.'); });
  }
  function doSearch() {
    var q = $('cnb-q').value.trim(), ph = $('cnb-ph').checked, box = $('cnb-res');
    if (q.length < 3) { box.innerHTML = '<p class="cn-sub" style="margin:6px 0 0">Type at least 3 letters, e.g. a brand and product: <i>lucky me beef</i>.</p>'; return; }
    if (pref.lookup === 'no') { box.innerHTML = '<p class="cn-sub" style="margin:6px 0 0">Online lookup is off, so nothing was sent. Turn it on under <b>Choose your checks</b> to search Open Food Facts.</p>'; return; }
    box.innerHTML = '<p class="cn-sub" style="margin:6px 0 0">Searching Open Food Facts for “' + esc(q) + '”…</p>';
    searchOff(q, ph).then(function (r) {
      if (!r.hits.length) { box.innerHTML = '<p class="cn-sub" style="margin:6px 0 0">No match' + (ph ? ' among products sold in the Philippines' : '') + '. ' + (ph ? 'Untick <b>Sold in the Philippines</b> to search other countries too, or try' : 'Try') + ' fewer words, or scan the barcode.</p>'; return; }
      var anyInfo = r.hits.some(function (h) { return h.info; });
      box.innerHTML = '<p class="cn-sub" style="margin:6px 0 4px">' + r.hits.length + (r.n > r.hits.length ? ' of ' + r.n : '') + ' products. Pick the one that matches your pack' + (anyInfo ? ' (entries with more kidney data are listed first)' : '') + '.</p>' +
        '<ul class="cnb-res">' + r.hits.map(function (h) {
          var tags = h.info ? '<span class="cnb-tags">' + [['ing', 'ingredients'], ['na', 'sodium'], ['k', 'potassium'], ['p', 'phosphorus']].map(function (t) { return '<i class="' + (h.info[t[0]] ? 'y' : 'n') + '">' + t[1] + '</i>'; }).join('') + '</span>' : '';
          // the pack photo sits inside the pick button, so tapping the photo loads the product like the rest of the tile
          return '<li><button type="button" class="cnb-pick" aria-pressed="false" data-code="' + esc(h.code) + '">' + (h.img ? '<img class="cnb-thumb" src="' + esc(h.img) + '" alt="" loading="lazy" draggable="false" referrerpolicy="no-referrer" onerror="this.remove()">' : '') +
            '<span class="cnb-txt"><b>' + esc(h.name || 'Unnamed product') + '</b><span class="cnb-meta">' + esc([h.brand, h.qty, h.code].filter(Boolean).join(' · ')) + '</span>' + tags + '</span></button>' +
            '<a class="cnb-open" href="' + OFF + '/product/' + esc(h.code) + '" target="_blank" rel="noopener" aria-label="Open ' + esc(h.name || h.code) + ' on Open Food Facts">Open page ↗</a></li>';
        }).join('') + '</ul><p class="cnb-attrib">Search results © Open Food Facts contributors, under the <a href="https://opendatacommons.org/licenses/odbl/1-0/" target="_blank" rel="noopener">Open Database License</a>.' + (r.hits.some(function (h) { return h.img; }) ? ' ' + PHOTO_CREDIT : '') + '</p>';
      box.querySelectorAll('.cnb-pick').forEach(function (bt) {
        bt.addEventListener('click', function () {
          var code = bt.dataset.code, note = newProduct(code); $('cnb-code').value = code;
          box.querySelectorAll('.cnb-pick').forEach(function (x) { x.classList.toggle('on', x === bt); x.setAttribute('aria-pressed', x === bt ? 'true' : 'false'); });
          st.barcode = { src: 'search', code: code, product: null, state: 'read' }; msgFor('barcode', note); paint();
          doLookup(code);
          $('cnb-out').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        });
      });
    }).catch(function (e) { box.innerHTML = '<p class="cn-sub" style="margin:6px 0 0">' + esc(e.message || String(e)) + '</p>'; });
  }
  function readBarcodeFile(file) {
    msgFor('barcode', ''); bOut('<p class="cn-sub" style="margin:0">Reading the barcode…</p>');
    canvasFrom(file).then(function (c) {
      var tries = [c, rotate(c, 90)];
      function t(i) { return i >= tries.length ? Promise.resolve(null) : CAM.detectIn(tries[i]).then(function (x) { return x || t(i + 1); }); }
      return t(0);
    }).then(function (code) {
      if (code) gotCode(code, 'photo');
      else { bOut(''); msgFor('barcode', 'No barcode was found in this picture. Fill the frame with the barcode, keep it sharp, or type the number under the bars.'); }
    }).catch(function (e) { bOut(''); msgFor('barcode', e.message || String(e)); });
  }

  // ── the three checks: order, on/off, status, summary ──
  function stateOf(k) {
    if (pref.off[k]) return 'off';
    if (k === 'barcode') return st.barcode.code ? (st.barcode.state === 'found' ? 'done' : 'part') : 'todo';
    var src = st[k].src; return !src ? 'todo' : (isDb(src) ? 'db' : 'done');
  }
  function stateText(k) {
    var s = stateOf(k);
    if (s === 'off') return 'Turned off';
    if (s === 'todo') return 'Not done';
    if (k === 'barcode') {
      var b = st.barcode, pr = b.product;
      if (b.state === 'found') return 'Found: ' + (pr.name || 'product') + (pr.brand ? ' (' + pr.brand + ')' : '') + ([pr.ns ? 'Nutri-Score ' + pr.ns : '', pr.nova ? 'NOVA ' + pr.nova : '', pr.gs ? 'Green-Score ' + pr.gs : ''].filter(Boolean).length ? '; ' + [pr.ns ? 'Nutri-Score ' + pr.ns : '', pr.nova ? 'NOVA ' + pr.nova : '', pr.gs ? 'Green-Score ' + pr.gs : ''].filter(Boolean).join(', ') : '');
      if (b.state === 'missing') return 'Barcode ' + b.code + ': not in the Cibus database or Open Food Facts';
      return 'Barcode ' + b.code + (pref.lookup === 'no' ? ' read (lookup off)' : ' read');
    }
    return 'Done, ' + SRC_NAME[st[k].src];
  }
  function on() { return pref.order.filter(function (k) { return !pref.off[k]; }); }
  function go(k, opened) { if (!opened && $('cnc-' + k)) { foldU[k] = true; folds(); } var c = $('cnc-' + k); if (c) { c.scrollIntoView({ behavior: 'smooth', block: 'start' }); var h = c.querySelector('h3'); if (h) h.focus({ preventScroll: true }); } }
  // after a check finishes, point to the next one that is still open (the fallback after a barcode miss)
  function nextUp(k, urgent) {
    var list = on(), i = list.indexOf(k), nxt = list.slice(i + 1).concat(list.slice(0, i)).filter(function (x) { return x !== 'barcode' && stateOf(x) !== 'done'; })[0];
    var box = $('cnc-' + k).querySelector('.cnc-next');
    if (!nxt) { box.innerHTML = '<button type="button" class="cn-btn cn-ghost" data-go="sum">See the summary</button>'; }
    else box.innerHTML = '<button type="button" class="cn-btn' + (urgent ? '' : ' cn-ghost') + '" data-go="' + nxt + '">Next: ' + CHECK_NAME[nxt] + (stateOf(nxt) === 'db' ? ' (confirm with a photo)' : '') + '</button>';
    box.querySelector('[data-go]').addEventListener('click', function (e) { var g = e.currentTarget.dataset.go; if (g === 'sum') $('cnl-sum').scrollIntoView({ behavior: 'smooth' }); else go(g); });
  }
  function paint() {
    var list = on(), wrap = $('cnc-list');
    if (!wrap) return;
    pref.order.forEach(function (k) { var c = $('cnc-' + k); c.hidden = !!pref.off[k]; wrap.appendChild(c); });
    list.forEach(function (k, i) { $('cnc-' + k).querySelector('.cnc-n').textContent = i + 1; });
    $('cnc-nav').innerHTML = list.map(function (k, i) {
      var s = stateOf(k);
      return '<button type="button" class="cnc-pill ' + s + '" data-go="' + k + '"><span class="cnc-n">' + (i + 1) + '</span>' + CHECK_NAME[k] +
        '<span class="cnc-st">' + ({ done: 'Done', db: 'Database', part: 'Read', todo: '' }[s] || '') + '</span></button>';
    }).join('');
    $('cnc-nav').querySelectorAll('[data-go]').forEach(function (b) { b.addEventListener('click', function () { go(b.dataset.go); }); });
    // summary: which checks were done, and how
    var v = $('cnl-out').querySelector('.cn-verdict h4'), ig = $('cnl-ingout').querySelector('.cni-sum'), igOk = $('cnl-ingout').querySelector('.cn-verdict.ok');
    var rows = pref.order.map(function (k) {
      var s = stateOf(k), res = '';
      if (k === 'nf' && s !== 'todo' && s !== 'off' && v) res = v.textContent;
      if (k === 'ing' && s !== 'todo' && s !== 'off') res = ig ? ig.textContent.replace(/(\d)/g, ' $1').replace(/^\s+/, '').replace(/([a-z])(\s\d)/g, '$1 ·$2') : (igOk ? 'Nothing on the watch list' : '');
      return '<li class="' + s + '"><b>' + CHECK_NAME[k] + '</b><span>' + esc(stateText(k)) + '</span>' + (res ? '<em>' + esc(res) + '</em>' : '') + '</li>';
    });
    var anyDb = isDb(st.ing.src) || isDb(st.nf.src);
    $('cnl-sumlist').innerHTML = rows.join('');
    $('cnl-sumnote').textContent = anyDb ? 'Some results come from a database (Open Food Facts or the Cibus database) and were not checked against this pack. Photograph the pack to confirm them.' : '';
    shareUI(); folds(); answer();
    try { document.dispatchEvent(new CustomEvent('rcm-label-change', { detail: { barcode: st.barcode.code || null, product: st.barcode.product ? st.barcode.product.name : null, ing: st.ing.src, nf: st.nf.src } })); } catch (e) {}
  }
  function syncPrefUI() {
    var box = $('cnc-prefs'); if (!box) return;
    box.querySelector('#cnc-lookup').value = pref.lookup;
    box.querySelector('ol').innerHTML = pref.order.map(function (k, i) {
      return '<li><label><input type="checkbox" data-on="' + k + '"' + (pref.off[k] ? '' : ' checked') + '> ' + CHECK_NAME[k] + '</label>' +
        '<span><button type="button" class="cn-chip" data-mv="' + k + '" data-d="-1"' + (i ? '' : ' disabled') + ' aria-label="Move ' + CHECK_NAME[k] + ' up">↑</button>' +
        '<button type="button" class="cn-chip" data-mv="' + k + '" data-d="1"' + (i < 2 ? '' : ' disabled') + ' aria-label="Move ' + CHECK_NAME[k] + ' down">↓</button></span></li>';
    }).join('');
    box.querySelectorAll('[data-on]').forEach(function (c) {
      c.addEventListener('change', function () {
        if (!c.checked && on().length <= 1) { c.checked = true; return; }
        if (c.checked) delete pref.off[c.dataset.on]; else pref.off[c.dataset.on] = 1;
        savePref(); syncPrefUI(); paint();
      });
    });
    box.querySelectorAll('[data-mv]').forEach(function (b) {
      b.addEventListener('click', function () {
        var i = pref.order.indexOf(b.dataset.mv), j = i + +b.dataset.d; if (j < 0 || j > 2) return;
        pref.order.splice(j, 0, pref.order.splice(i, 1)[0]); savePref(); syncPrefUI(); paint();
        var again = box.querySelector('[data-mv="' + b.dataset.mv + '"][data-d="' + b.dataset.d + '"]'); if (again && !again.disabled) again.focus();
      });
    });
  }

  // ── Simple layout (Dec 12 2026, Dr. Rivero: "very straightforward" on phone and desktop) ──
  // One answer card first (verdict, why in three short groups, one next step); each check folds to one line once it
  // has a result; long notes sit in labeled folds. Folds are buttons, not <details>, so they always print.
  function coll(id, label, body, open, cls) {
    return '<div class="cx-coll' + (cls ? ' ' + cls : '') + '"><button type="button" class="cx-coll-t" aria-expanded="' + (open ? 'true' : 'false') + '" aria-controls="' + id + '">' + label + '</button>' +
      '<div class="cx-coll-b" id="' + id + '"' + (open ? '' : ' hidden') + '>' + body + '</div></div>';
  }
  // NOVA (Monteiro et al., University of São Paulo) explained for Filipino readers: processing, not nutrients
  var NOVA = [
    [1, 'Fresh or simply prepared', 'Food as it comes from the plant or animal, or only cleaned, dried, frozen, boiled or ground.', 'Rice, fresh fish such as bangus and galunggong, chicken, eggs, kangkong, malunggay, saba, monggo, fresh fruit, plain milk.'],
    [2, 'Cooking ingredients', 'Used in the kitchen to cook group 1 foods; not eaten on their own.', 'Cooking oil, sugar, salt, vinegar (suka), butter, lard.'],
    [3, 'Processed', 'Group 1 foods with salt, sugar, oil or vinegar added so they keep longer or taste better.', 'Tuyo, daing, salted egg (itlog na maalat), canned sardines, freshly baked pandesal, kesong puti, atchara.'],
    [4, 'Ultra-processed', 'Made in factories from refined parts of foods plus additives you would not use at home, such as flavor enhancers, colors, emulsifiers and preservatives.', 'Instant noodles, hotdog, luncheon meat, canned corned beef, chichirya (chips), 3-in-1 coffee, powdered juice, soft drinks, packaged snack cakes.']
  ];
  function novaHtml(g) {
    return '<div class="cx-nova"><p class="cx-nova-lead"><b>NOVA</b> sorts foods into four groups by <b>how much they are processed</b>, from 1 (fresh) to 4 (ultra-processed). It does not measure sodium, potassium or phosphorus.</p>' +
      '<ol class="cx-nova-scale">' + NOVA.map(function (n) {
        return '<li class="nv' + n[0] + (n[0] === g ? ' on' : '') + '"' + (n[0] === g ? ' aria-current="true"' : '') + '><span class="cx-nova-n" aria-hidden="true">' + n[0] + '</span><div><b>Group ' + n[0] + ': ' + n[1] + (n[0] === g ? ' <em>this product</em>' : '') + '</b>' +
          '<p>' + n[2] + '</p><p class="cx-nova-eg">Examples: ' + n[3] + '</p></div></li>';
      }).join('') + '</ol>' +
      '<p class="cx-nova-kid"><b>For the kidneys:</b> NOVA is separate from the kidney verdict. A group 1 food can still be high in potassium (saba, monggo, buko juice). Group 4 foods are often salty, and many carry phosphate additives, which the body absorbs far more than the phosphorus in fresh food. Eating fewer ultra-processed foods is a good habit for everyone.</p></div>';
  }
  var LV_ICON = { ok: '✓', caution: '!', high: '✕', unknown: '?' };
  function firstOpen() { return on().filter(function (k) { var s = stateOf(k); return s === 'todo' || (k === 'barcode' && st.barcode.code && st.barcode.state === 'read'); })[0]; }
  function anyData() { return on().some(function (k) { var s = stateOf(k); return s !== 'todo' && s !== 'off'; }); }
  function isOpen(k) {
    if (k in foldU) return foldU[k];
    var s = stateOf(k);
    if (!anyData()) return k === on()[0];
    if (k === 'barcode') return !!st.barcode.code && st.barcode.state === 'read';
    if (s === 'todo') return k === firstOpen();
    return s === 'done' && /^(photo|pdf|typed|sample)$/.test(st[k].src || '');
  }
  function folds() {
    ['barcode', 'ing', 'nf'].forEach(function (k) {
      var c = $('cnc-' + k); if (!c) return;
      var open = isOpen(k), s = stateOf(k), t = c.querySelector('.cnc-tog'), line = c.querySelector('.cnc-line');
      c.classList.toggle('cx-folded', !open); c.setAttribute('data-st', s);
      if (t) { t.setAttribute('aria-expanded', open ? 'true' : 'false'); t.textContent = open ? 'Hide' : (s === 'todo' ? 'Start' : 'Open'); }
      if (line) line.textContent = s === 'todo' ? '' : stateText(k);
    });
  }
  function openCheck(k, focus) {
    foldU[k] = true; folds();
    if (focus !== false) go(k, true);
  }
  function nextAction() {
    if (pref.off.nf !== 1 && isDb(st.nf.src)) return { k: 'nf', t: 'Check the pack: photograph the Nutrition Facts panel' };
    if (pref.off.ing !== 1 && isDb(st.ing.src)) return { k: 'ing', t: 'Check the pack: photograph the ingredient list' };
    var k = on().filter(function (x) { return stateOf(x) === 'todo'; })[0];
    if (k) return { k: k, t: { barcode: 'Next: scan the barcode', ing: 'Next: check the ingredient list', nf: 'Next: check the Nutrition Facts panel' }[k] };
    return { k: 'save', t: 'Save to my scans' };
  }
  function answer() {
    var box = $('cnl-answer'); if (!box) return;
    var has = anyData(); root.querySelector('.cx').classList.toggle('cx-has', has);
    if (!has) { box.innerHTML = '<div class="cx-wait"><b>Your answer appears here</b><p>Start with any check below. The verdict, the reasons and what to do next show here.</p></div>'; box.className = 'cx-ans cx-empty'; return; }
    var p = profile.get(), pr = st.barcode.product, bs = st.barcode.state;
    if (!p) {
      box.className = 'cx-ans cx-empty';
      box.innerHTML = (pr && pr.name ? '<div class="cx-prod"><div><b>' + esc(pr.name) + '</b></div></div>' : '') + U.needProfile('This food is not judged until you confirm whose targets to use.');
      return;
    }
    var t = N.targets(p);
    var rank = { ok: 0, info: 0, unknown: 1, caution: 1, low: 1, high: 2 };
    // verdict: the Nutrition Facts verdict; an ingredient to avoid or limit can only make it stricter
    var lv = 'unknown', title = '', sub = '';
    if (lastNF) { lv = lastNF.worst === 'info' ? 'ok' : lastNF.worst; title = lastNF.title; }
    if (lastIng) {
      var il = lastIng.cnt.avoid ? 'high' : (lastIng.cnt.limit ? 'caution' : null);
      if (!lastNF) {
        lv = il || 'unknown';
        title = lastIng.cnt.avoid ? 'Has an ingredient to avoid' : lastIng.cnt.limit ? 'Has ingredients to limit' : 'No flagged ingredients';
        sub = 'Sodium, potassium and phosphorus amounts are not checked yet.';
      } else if (il && (rank[il] > rank[lv] || lv === 'unknown')) { lv = il; title = il === 'high' ? 'Not a good fit: an ingredient to avoid' : 'Use with care: ingredients to limit'; }
    }
    if (!lastNF && !lastIng) {
      if (bs === 'found') { title = 'Product found'; sub = 'This entry has no label values yet. Run the other checks with photos of the pack.'; }
      else if (bs === 'missing') { title = 'Not in any database yet'; sub = 'Photograph the pack: the ingredient list and the Nutrition Facts panel.'; }
      else { title = 'Barcode read'; sub = 'Look it up, or go on with the photo checks.'; }
    }
    var dbUsed = isDb(st.ing.src) || isDb(st.nf.src);
    var who = esc(t.stageLabel) + (p.weight ? ' · ' + fmt(p.weight, 1) + ' kg' : '') + (lastNF ? ' · ' + esc(lastNF.amount) : '');
    var h = '';
    if (pr && pr.name) h += '<div class="cx-prod">' + (pr.img ? '<img src="' + esc(pr.img) + '" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">' : '') +
      '<div><b>' + esc(pr.name) + '</b><small>' + esc([pr.brand, pr.serving ? 'serving ' + pr.serving : pr.qty].filter(Boolean).join(' · ')) + '</small></div></div>';
    h += '<div class="cx-verdict" role="status"><span class="cx-ico" aria-hidden="true">' + LV_ICON[lv] + '</span><div><p class="cx-k">For ' + who + '</p><p class="cx-h" role="heading" aria-level="3">' + esc(title) + '</p>' + (sub ? '<p class="cx-sub">' + esc(sub) + '</p>' : '') + '</div></div>';
    if (dbUsed) h += '<p class="cx-db">From a database, not checked against this pack. Confirm with a photo.</p>';
    // why, in three short groups
    var g1, g2, g3;
    if (lastNF) {
      var worst1 = lastNF.rows.reduce(function (a, r) { return rank[r.level] > rank[a] ? r.level : a; }, 'ok');
      g1 = { lv: worst1, body: '<div class="cx-chips">' + lastNF.rows.map(function (r) {
        var txt = r.value === null ? 'not on label' : (r.budget ? r.pct + '% of target' : fmt(r.value) + ' mg');
        return '<span class="cx-chip ' + (r.budget || r.value === null ? r.level : 'info') + '"><b>' + r.name + '</b> ' + txt + '</span>';
      }).join('') + '</div><p class="cx-note">' + (lastNF.rows.some(function (r) { return r.value === null; }) ? 'Not on the label means unknown, never zero. ' : '') + 'Target = this patient\'s limit for one meal.</p>' };
    } else g1 = { lv: 'todo', body: '<p class="cx-note">Not checked yet. The Nutrition Facts Check compares them with the patient\'s targets for one meal.</p>' };
    if (lastIng) {
      var c = lastIng.cnt, parts = [];
      if (lastIng.avoid.length) parts.push('<b>Avoid:</b> ' + esc(lastIng.avoid.join(', ')));
      if (lastIng.limit.length) parts.push('<b>Limit:</b> ' + esc(lastIng.limit.join(', ')));
      g2 = { lv: c.avoid ? 'high' : c.limit ? 'caution' : 'ok', body: (c.avoid + c.limit + c.note ? '<div class="cx-chips">' + (c.avoid ? '<span class="cx-chip high">' + c.avoid + ' Avoid</span>' : '') + (c.limit ? '<span class="cx-chip caution">' + c.limit + ' Limit</span>' : '') + (c.note ? '<span class="cx-chip info">' + c.note + ' Good to know</span>' : '') + '</div>' : '') +
        '<p class="cx-note">' + (parts.length ? parts.join('. ') + '.' : 'Nothing on the watch list was recognized.') + '</p>' };
    } else g2 = { lv: 'todo', body: '<p class="cx-note">Not checked yet. The Ingredients Check flags phosphate, potassium and sodium additives.</p>' };
    var nova = pr && pr.nova;
    g3 = { lv: nova ? 'nv' + nova : 'todo', body: (nova ? '<div class="cx-chips"><span class="cx-chip nova nv' + nova + '"><b>NOVA ' + nova + '</b> ' + NOVA[nova - 1][1].toLowerCase() + '</span></div>'
      : '<p class="cx-note">' + (bs === 'found' ? 'No NOVA group listed for this product yet.' : 'Known when the barcode finds the product in a database.') + '</p>') +
      coll('cx-nova-a', 'What is NOVA?', novaHtml(nova || 0), false, 'cx-nova-coll') };
    h += '<ul class="cx-why" aria-label="Why">' +
      '<li class="cx-g lv-' + g1.lv + '"><div class="cx-gh"><span>Kidney numbers</span><button type="button" class="cn-linkbtn cn-noprint" data-cx="nf">' + (lastNF ? 'Details' : 'Check') + '</button></div>' + g1.body + '</li>' +
      '<li class="cx-g lv-' + g2.lv + '"><div class="cx-gh"><span>Ingredients</span><button type="button" class="cn-linkbtn cn-noprint" data-cx="ing">' + (lastIng ? 'Details' : 'Check') + '</button></div>' + g2.body + '</li>' +
      '<li class="cx-g lv-' + g3.lv + '"><div class="cx-gh"><span>Processing</span></div>' + g3.body + '</li></ul>';
    var nx = nextAction();
    h += '<div class="cx-next cn-noprint"><button type="button" class="cn-btn" data-cx="' + nx.k + '">' + esc(nx.t) + '</button></div>';
    box.className = 'cx-ans lv-' + lv; box.innerHTML = h;
  }
  function showAnswer() {
    var a = $('cnl-answer'); if (!a || !anyData()) return;
    var r = a.getBoundingClientRect();
    if (r.top < 60 || r.top > innerHeight * 0.6) a.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  // ── UI ──
  function numField(id, label, unit) {
    return '<div class="cn-field"><label for="cnl-' + id + '">' + label + ' <span class="cn-hint">(' + unit + ')</span></label><input id="cnl-' + id + '" type="number" inputmode="decimal" min="0" step="any" placeholder="Not on label"></div>';
  }
  function head(k, title, sub) { return '<div class="cnc-head"><span class="cnc-n" aria-hidden="true"></span><div class="cnc-ht"><h3 tabindex="-1">' + title + '</h3><p class="cnc-line"></p><p class="cn-sub cnc-desc">' + sub + '</p></div>' +
    '<button type="button" class="cnc-tog cn-noprint" data-tog="' + k + '" aria-expanded="true" aria-controls="cnc-body-' + k + '">Hide</button></div><div class="cnc-body" id="cnc-body-' + k + '">'; }
  var camBtn = CAM && CAM.supported();
  root.innerHTML =
    '<div class="cn-tool cx"><div class="cx-grid">' +
    '<div class="cn-card cx-prof" id="cnl-prof"></div>' +
    '<aside class="cx-side" aria-label="Answer"><div id="cnl-answer" class="cx-ans" aria-live="polite"></div>' +
    '<div class="cn-card cnc-sum" id="cnl-sum"><h3>Save, share or print</h3><ul class="cnc-sumlist" id="cnl-sumlist"></ul><p class="cn-note" id="cnl-sumnote"></p>' +
    '<div id="cnl-share" class="cn-noprint"></div><div class="cn-row cn-noprint"><button type="button" class="cn-btn cn-ghost" id="cnl-print">Print</button><button type="button" class="cn-btn cn-ghost" id="cnl-clear">Start a new product</button></div></div></aside>' +
    '<div class="cn-card cnc-top"><h3>The three checks</h3><p class="cn-sub">One photo per check: the barcode, the ingredient list, the Nutrition Facts panel. Do them in any order; skip what you don\'t need.</p>' +
    '<nav class="cnc-nav" id="cnc-nav" aria-label="Checks" hidden></nav>' +
    '<details class="cn-fold" id="cnc-prefs"><summary>Choose your checks</summary><p class="cn-sub" style="margin:8px 0">Turn checks on or off and set their order. Saved on this device.</p><ol class="cnc-order"></ol>' +
    '<div class="cn-field" style="max-width:420px"><label for="cnc-lookup">Online lookup and search (Open Food Facts)</label><select id="cnc-lookup"><option value="ask">Ask me each time</option><option value="yes">Always look up</option><option value="no">Never look up</option></select>' +
    '<p class="cn-hint" style="margin:6px 0 0">Only the barcode number, or the words you search, are sent. Your profile, photos and results never leave this device.</p></div></details></div>' +
    '<div id="cnc-list">' +
    // Barcode Check
    '<div class="cn-card cnc-check" id="cnc-barcode">' + head('barcode', 'Barcode Check', 'Reads the barcode on this device, or finds the product by name. If you allow it, Cibus looks the product up in Open Food Facts.') +
    '<div class="cn-row cx-main-act">' + (camBtn ? '<button type="button" class="cn-btn" id="cnb-scan">Scan barcode</button>' : '<label class="cn-btn" for="cnb-file">Photo of the barcode</label>') + '</div>' +
    coll('cnb-more', 'Type the number' + (camBtn ? ' or use a photo' : ''), (camBtn ? '<div class="cn-row"><label class="cn-btn cn-ghost" for="cnb-file">Photo of the barcode</label></div>' : '') +
      '<form class="cn-row cnb-type" id="cnb-form"><label class="cn-lab" for="cnb-code">Barcode number</label><input id="cnb-code" inputmode="numeric" autocomplete="off" maxlength="14" placeholder="e.g. 4800016644344"><button type="submit" class="cn-btn cn-ghost">Use</button></form>', false, 'cx-np') +
    '<input id="cnb-file" type="file" accept="image/*"' + (camBtn ? '' : ' capture="environment"') + ' hidden>' +
    coll('cnb-name', 'No barcode? Search by name', '<form class="cnb-find" id="cnb-find" role="search"><label class="cn-lab" for="cnb-q">Product name</label><div class="cn-row" style="margin:6px 0 0"><input id="cnb-q" type="search" autocomplete="off" enterkeyhint="search" placeholder="e.g. lucky me beef"><button type="submit" class="cn-btn cn-ghost">Search</button></div>' +
    '<label class="cnb-ph"><input type="checkbox" id="cnb-ph" checked> Sold in the Philippines (local and imported)</label><p class="cn-hint" style="margin:4px 0 0">The words you type are sent to Open Food Facts; nothing else.</p></form>', false, 'cx-np') + '<div id="cnb-res" aria-live="polite"></div>' +
    '<div id="cnb-msg"></div><div id="cnb-out" aria-live="polite"></div><div class="cnc-next cn-noprint"></div></div></div>' +
    // Ingredients Check
    '<div class="cn-card cnc-check" id="cnc-ing"><div id="ingredients">' + head('ing', 'Ingredients Check', 'Flags phosphate, potassium and sodium additives, kidney-harming herbs, and additives with a cancer classification or regulator warning. Photograph only the ingredient list, or paste it (Filipino names such as toyo, patis, bagoong and vetsin are recognized).') +
    '<div class="cn-row">' + (camBtn ? '<button type="button" class="cn-btn" id="cni-snap">Photograph the list</button>' : '<label class="cn-btn" for="cni-cam">Photograph the list</label>') +
    '<label class="cn-btn cn-ghost" for="cni-file">Choose photo or PDF</label>' +
    '<input id="cni-cam" type="file" accept="image/*" capture="environment" hidden><input id="cni-file" type="file" accept="image/*,application/pdf,.pdf" hidden></div>' +
    '<div class="cn-progress" id="cni-status" hidden role="status"><span></span><div class="cn-bar"><i></i></div></div><div id="cni-msg"></div>' +
    coll('cni-list', 'See, type or paste the ingredient list', '<div class="cn-field"><label for="cnl-ing">Ingredient list</label><textarea id="cnl-ing" class="cni-ta" rows="4" spellcheck="false" placeholder="e.g. Pork, water, salt, sodium phosphate, sodium nitrite (250), potassium lactate"></textarea></div>') +
    '<div id="cnl-ingout" aria-live="polite"></div><div class="cnc-next cn-noprint"></div></div></div></div>' +
    // Nutrition Facts Check
    '<div class="cn-card cnc-check" id="cnc-nf">' + head('nf', 'Nutrition Facts Check', 'Reads the Nutrition Facts panel and judges the amount eaten against this patient\'s own targets for one meal. Photograph only the panel, flat and close, or choose a PDF. The text is read on this device; nothing is uploaded.') +
    '<div class="cn-drop" id="cnl-drop" tabindex="0" role="button" aria-label="Choose or drop a Nutrition Facts photo or PDF"><b>Drop a Nutrition Facts photo or PDF here</b><span>or</span>' +
    '<div class="cn-row" style="justify-content:center;margin:0">' + (camBtn ? '<button type="button" class="cn-btn" id="cnl-snap">Photograph the panel</button>' : '<label class="cn-btn" for="cnl-cam">Photograph the panel</label>') + '<label class="cn-btn cn-ghost" for="cnl-file">Choose photo or PDF</label></div>' +
    '<input id="cnl-cam" type="file" accept="image/*" capture="environment" hidden><input id="cnl-file" type="file" accept="image/*,application/pdf,.pdf" hidden></div>' +
    '<div class="cn-progress" id="cnl-status" hidden role="status"><span></span><div class="cn-bar"><i></i></div></div>' +
    '<div class="cn-row cx-alt"><button type="button" class="cn-linkbtn" id="cnl-manual">Type the values instead</button></div>' +
    coll('cnl-samples', 'Try a sample label', '<div class="cn-row" role="group" aria-label="Samples">' + Object.keys(SAMPLES).map(function (k) { return '<button type="button" class="cn-chip" data-sample="' + k + '">' + esc(SAMPLES[k][0].replace(' (sample)', '')) + '</button>'; }).join('') + '</div>', false, 'cx-quiet cx-np') +
    '<div id="cnl-msg"></div>' +
    '<details id="cnl-textbox" class="cn-fold"><summary>Text read from the label (edit and re-read)</summary><textarea id="cnl-text" spellcheck="false" rows="7"></textarea>' +
    '<div class="cn-row"><button type="button" class="cn-btn cn-ghost" id="cnl-reparse">Re-read this text</button></div></details>' +
    '<div id="cnl-fields" hidden><div class="cx-coll cx-vals"><button type="button" class="cx-coll-t" aria-expanded="true" aria-controls="cnl-fieldbody">Check the values against the pack</button><div class="cx-coll-b" id="cnl-fieldbody"><p class="cn-sub">Leave a box empty when the label does not list it. Empty means unknown, never zero.</p>' +
    '<div class="cn-grid">' +
    '<div class="cn-field"><label for="cnl-basis">Label values are</label><select id="cnl-basis"><option value="">Choose from the label…</option><option value="serving">Per serving</option><option value="100g">Per 100 g or 100 mL</option></select></div>' +
    '<div class="cn-field"><label for="cnl-sg">Serving size <span class="cn-hint">(g or mL)</span></label><input id="cnl-sg" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 55"></div>' +
    '<div class="cn-field"><label for="cnl-amt">Amount eaten</label><input id="cnl-amt" type="number" inputmode="decimal" min="0" step="any" value="1"></div>' +
    '<div class="cn-field"><label for="cnl-amtu">Unit</label><select id="cnl-amtu"><option value="serving">Servings</option><option value="g">Grams or mL</option></select></div>' +
    '</div><div class="cn-grid" style="margin-top:12px">' + FIELDS.map(function (f) { return numField(f[0], f[1], f[2]); }).join('') + '</div></div></div></div>' +
    '<div id="cnl-out" aria-live="polite"></div><div class="cnc-next cn-noprint"></div></div></div>' +
    '</div>' +
    '</div>' +
    '<p class="cn-disclaimer">An educational check for clinicians, dietitians and patients, not a prescription or individual advice. Photo reading can misread numbers, and database entries can be out of date: compare every value with the pack. Confirm the plan with the nephrologist and renal dietitian.</p>' +
    '</div>';

  root.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('[data-cn-ask]')) profile.ask(); });
  profile = U.profileCard($('cnl-prof'), function () { render(); renderIng(); paint(); }, { compact: true });
  // folds, fold toggles and the answer card's buttons (one listener for the whole tool)
  function setColl(id, open) { var b = root.querySelector('[aria-controls="' + id + '"]'), x = $(id); if (!b || !x) return; b.setAttribute('aria-expanded', open ? 'true' : 'false'); x.hidden = !open; }
  root.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('.cx-coll-t, .cnc-tog, [data-cx], .cx-folded .cnc-head');
    if (!t || !root.contains(t)) return;
    if (t.classList.contains('cx-coll-t')) { setColl(t.getAttribute('aria-controls'), t.getAttribute('aria-expanded') !== 'true'); return; }
    if (t.classList.contains('cnc-tog') || t.classList.contains('cnc-head')) {
      var k = t.getAttribute('data-tog') || t.closest('.cnc-check').id.replace('cnc-', ''); foldU[k] = !isOpen(k); folds();
      if (foldU[k]) go(k, true); return;
    }
    var g = t.getAttribute('data-cx');
    if (g === 'save') { var sv = $('cibus-save'), s2 = $('cnl-sum'); (sv || s2).scrollIntoView({ behavior: 'smooth', block: 'center' }); var inp = sv && sv.querySelector('input'); if (inp) inp.focus({ preventScroll: true }); }
    else openCheck(g);
  });
  function pick(input, m) { input.addEventListener('change', function () { if (input.files && input.files[0]) readImage(input.files[0], m); input.value = ''; }); }
  pick($('cnl-cam'), 'nf'); pick($('cnl-file'), 'nf'); pick($('cni-cam'), 'ing'); pick($('cni-file'), 'ing');
  $('cnb-file').addEventListener('change', function () { var f = this.files && this.files[0]; if (f) readBarcodeFile(f); this.value = ''; });
  $('cnb-form').addEventListener('submit', function (e) { e.preventDefault(); gotCode($('cnb-code').value, 'typed'); });
  // Search starts from the button, Enter/Return, or the phone keyboard's Go/Search key; one run per press.
  var lastFind = { q: '', t: 0 };
  function startFind(e) {
    if (e) e.preventDefault();
    var q = $('cnb-q').value.trim() + '|' + $('cnb-ph').checked, now = Date.now();
    if (q === lastFind.q && now - lastFind.t < 800) return;
    lastFind = { q: q, t: now };
    if (window.matchMedia && matchMedia('(pointer: coarse)').matches) $('cnb-q').blur();
    doSearch();
  }
  $('cnb-find').addEventListener('submit', startFind);
  $('cnb-q').addEventListener('keydown', function (e) {
    if ((e.key === 'Enter' || e.keyCode === 13) && !e.isComposing) startFind(e);
  });
  function shoot(m, btn) {
    CAM.open({ mode: m, returnFocus: btn,
      onCode: function (code) { gotCode(code, 'scan'); },
      onPhoto: function (c) { mode = m; status('Reading…', 0.05); ocrCanvas(prep(c), null, 'photo'); },
      onError: function (t) { msgFor(m, t); },
      onFallback: function () { $(m === 'barcode' ? 'cnb-file' : m === 'ing' ? 'cni-file' : 'cnl-file').click(); } });
  }
  if ($('cnb-scan')) $('cnb-scan').addEventListener('click', function () { shoot('barcode', this); });
  if ($('cni-snap')) $('cni-snap').addEventListener('click', function () { shoot('ing', this); });
  if ($('cnl-snap')) $('cnl-snap').addEventListener('click', function () { shoot('nf', this); });
  var drop = $('cnl-drop');
  ['dragenter', 'dragover'].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add('over'); }); });
  ['dragleave', 'drop'].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.remove('over'); }); });
  drop.addEventListener('drop', function (e) { var f = e.dataTransfer && e.dataTransfer.files[0]; if (f) readImage(f, 'nf'); });
  drop.addEventListener('keydown', function (e) { if (e.target === drop && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); $('cnl-file').click(); } });
  // a pasted picture goes to the check the reader is working in (the one nearest the top of the screen)
  document.addEventListener('paste', function (e) {
    var it = e.clipboardData && [].slice.call(e.clipboardData.items || []).filter(function (x) { return /^image\//.test(x.type); })[0];
    if (!it || /input|textarea|select/i.test((document.activeElement || {}).tagName || '')) return;
    var k = on().filter(function (x) { var r = $('cnc-' + x).getBoundingClientRect(); return r.bottom > 80; })[0] || 'nf';
    var f = it.getAsFile(); if (k === 'barcode') readBarcodeFile(f); else readImage(f, k);
  });
  root.querySelectorAll('[data-sample]').forEach(function (bt) {
    bt.addEventListener('click', function () {
      $('cnl-text').value = SAMPLES[bt.dataset.sample][1]; $('cnl-textbox').open = true;
      fillFrom($('cnl-text').value, 'Sample label: the product and its values are made up for practice.', false, 'sample');
    });
  });
  $('cnl-manual').addEventListener('click', function () {
    $('cnl-text').value = ''; fillFrom('', ' ', true); showMsg('');
    $('cnl-fields').scrollIntoView({ behavior: 'smooth', block: 'start' }); $('cnl-sg').focus({ preventScroll: true });
  });
  $('cnl-reparse').addEventListener('click', function () { fillFrom($('cnl-text').value, undefined, true, 'typed'); });
  function edited() { if (anyVal()) { if (!st.nf.src) st.nf.src = 'typed'; } else st.nf.src = null; render(); paint(); }
  $('cnl-fields').addEventListener('input', edited);
  $('cnl-fields').addEventListener('change', edited);
  $('cnl-ing').addEventListener('input', function () { var t = this.value.trim(); if (!t) st.ing.src = null; else if (!st.ing.src) st.ing.src = 'typed'; render(); renderIng(); paint(); });
  $('cnc-lookup').addEventListener('change', function () { pref.lookup = this.value; savePref(); });
  window.addEventListener('beforeprint', function () { root.querySelectorAll('details.cni-item').forEach(function (d) { d.setAttribute('data-was', d.open ? '1' : ''); d.open = true; }); });
  window.addEventListener('afterprint', function () { root.querySelectorAll('details.cni-item').forEach(function (d) { d.open = d.getAttribute('data-was') === '1'; }); });
  syncPrefUI(); renderIng(); paint();
  if (/^#ingredients?$/.test(location.hash)) setTimeout(function () { openCheck('ing', false); setColl('cni-list', true); $('cnc-ing').scrollIntoView({ block: 'start' }); $('cnl-ing').focus({ preventScroll: true }); }, 300);
  $('cnl-print').addEventListener('click', function () { window.print(); });
  // Clear the current product. keepSearch leaves the name-search box and its results, so a reader can pick another one.
  function clearProduct(keepSearch) {
    product++;
    $('cnl-text').value = ''; $('cnl-ing').value = ''; $('cnb-code').value = ''; if (!keepSearch) { $('cnb-q').value = ''; $('cnb-res').innerHTML = ''; } bOut(''); msgFor('barcode', ''); msgFor('ing', '');
    $('cnl-fields').querySelectorAll('input,textarea').forEach(function (x) { x.value = ''; });
    $('cnl-amt').value = 1; $('cnl-amtu').value = 'serving'; $('cnl-basis').value = 'serving'; $('cnl-fields').hidden = true; $('cnl-out').innerHTML = ''; showMsg('');
    st = { barcode: { src: null }, ing: { src: null }, nf: { src: null } }; foldU = {};
    root.querySelectorAll('.cnc-next').forEach(function (x) { x.innerHTML = ''; });
    renderIng(); paint();
  }
  $('cnl-clear').addEventListener('click', function () { clearProduct(false); go(on()[0]); });
  // A different product (another search pick or barcode) starts fresh, as if "Start a new product" was pressed.
  // Returns a short note when values the reader typed by hand were cleared, else ''.
  newProduct = function (code) {
    if (!st.barcode.code && !st.ing.src && !st.nf.src) return '';
    if (code && st.barcode.code === code) return '';
    var typed = st.nf.src === 'typed' || st.ing.src === 'typed';
    clearProduct(true);
    return typed ? 'The values you typed for the previous product were cleared.' : '';
  };
  // for the Cibus app (assets/cibus-app.js): refill a saved scan, read the current one
  window.RCMLabelState = { get: function () { return { barcode: st.barcode.code || null, product: st.barcode.product ? { name: st.barcode.product.name, brand: st.barcode.product.brand } : null, ing: st.ing.src, nf: st.nf.src, order: on() }; },
    set: function (o) { if (!o) return; product++; if (o.barcode) { st.barcode = { src: 'saved', code: o.barcode, product: o.product || null, state: o.product ? 'found' : 'read' }; $('cnb-code').value = o.barcode; }
      if (o.ing) st.ing.src = o.ing; if (o.nf) st.nf.src = o.nf; paint(); },
    who: function () { return profile.who(); }, first: function () { return on()[0]; }, go: go };
})();

/* Print-only site logo (Dec 11 2026, Dr. Rivero: every printed or saved PDF shows the current kidney-in-hand logo).
   A browser print of this page starts with the primary lockup from brand/care-loop-v2; hidden on screen. */
(function () {
  var d = document;
  function add() {
    if (!d.body || d.querySelector('.rcm-pbrand')) return;
    var st = d.createElement('style'); st.id = 'rcm-pbrand-css';
    st.textContent = '.rcm-pbrand{display:none}@media print{.rcm-pbrand{display:flex!important;align-items:flex-end;justify-content:space-between;gap:12px;' +
      'margin:0 0 10px;padding:0 0 6px;border-bottom:2px solid #1a6b72;break-inside:avoid;-webkit-print-color-adjust:exact;print-color-adjust:exact}' +
      '.rcm-pbrand img{height:36px!important;width:auto!important;max-width:none!important;display:block}' +
      '.rcm-pbrand span{font:600 10px/1.3 Manrope,Inter,Arial,sans-serif;color:#4b5a6e!important}}';
    var el = d.createElement('div'); el.className = 'rcm-pbrand'; el.setAttribute('aria-hidden', 'true');
    el.innerHTML = '<img src="/brand/care-loop-v2/master/rcm-primary-color.svg" alt="Renal Care Matters"><span>renalcarematters.com</span>';
    d.head.appendChild(st); d.body.insertBefore(el, d.body.firstChild);
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', add); else add();
})();
