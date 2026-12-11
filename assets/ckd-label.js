/* CKD Nutrition Label Scanner (guides/ckd-label-scanner.html). Edit this file.
   Reads a Nutrition Facts panel with on-device OCR (self-hosted Tesseract), lets the reader correct every value,
   and judges the amount eaten against one patient's per-meal budget. Values missing from the label stay unknown. */
(function () {
  'use strict';
  var N = window.RCMNutri, U = window.RCMNutriUI;
  var root = document.getElementById('cn-label');
  if (!root || !N || !U) return;
  var esc = U.esc, fmt = U.fmt;
  var $ = function (id) { return document.getElementById(id); };
  var T = location.origin + '/assets/vendor/tesseract-6.0.1';

  // Fictional sample labels (typical of Philippine packs; not real products).
  var SAMPLES = {
    noodles: ['Instant noodles, chicken flavor (sample)', 'Nutrition Facts\nServing size 1 pack (55 g)\nServings per container 1\nAmount per serving\nEnergy 250 kcal\nTotal Fat 10 g\nTotal Carbohydrate 35 g\nSugars 2 g\nProtein 5 g\nSodium 1,380 mg\nINGREDIENTS: Noodles (wheat flour, palm oil, salt, potassium carbonate, sodium carbonate, sodium tripolyphosphate), seasoning (salt, monosodium glutamate, sugar, chicken powder, disodium inosinate, disodium guanylate, garlic, pepper).'],
    corned: ['Corned beef, canned (sample)', 'Nutrition Facts\nServing size 3 tbsp (50 g)\nServings per container about 3\nAmount per serving\nCalories 110\nTotal Fat 7 g\nTotal Carbohydrate 2 g\nProtein 9 g\nSodium 420 mg\nINGREDIENTS: Beef, water, salt, textured soy protein, sugar, sodium phosphate, sodium nitrite, flavorings.'],
    crackers: ['Crackers, unsalted tops (sample)', 'Nutrition Facts\nServing size 4 pieces (25 g)\nServings per pack 8\nEnergy 120 kcal\nTotal fat 4 g\nCarbohydrates 19 g\nSugar 2 g\nProtein 2 g\nSodium 95 mg\nIngredients: Wheat flour, vegetable shortening, sugar, yeast, salt, ammonium bicarbonate.'],
    juice: ['Orange juice drink, low sugar (sample)', 'Nutrition Information\nServing size 250 mL\nPer serving\nEnergy 90 kcal\nProtein 1 g\nCarbohydrates 21 g\nSodium 30 mg\nPotassium 450 mg\nIngredients: Water, orange juice concentrate, citric acid, potassium citrate, vitamin C.']
  };

  window.RCMLabelSamples = SAMPLES;   // read by the landing hero (assets/ckd-nutri-landing.js)

  var FIELDS = [
    ['kcal', 'Energy', 'kcal'], ['protein', 'Protein', 'g'], ['sodium', 'Sodium', 'mg'], ['potassium', 'Potassium', 'mg'],
    ['phosphorus', 'Phosphorus', 'mg'], ['carb', 'Carbohydrate', 'g'], ['sugar', 'Sugars', 'g'], ['fat', 'Total fat', 'g']
  ];

  var profile, worker = null, workerP = null, notes = [];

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
    return src.then(function (img) {
      var w = img.width, h = img.height, long = Math.max(w, h);
      function draw(max, min) {
        var k = long > max ? max / long : (long < min ? min / long : 1);
        var c = document.createElement('canvas'); c.width = Math.round(w * k); c.height = Math.round(h * k);
        var g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height);
        g.filter = 'grayscale(1) contrast(1.25)';
        g.drawImage(img, 0, 0, c.width, c.height);
        return c;
      }
      // a working copy for the first read, and a full-detail copy for the close-up of the panel
      var c = draw(2400, 1600); c.full = long > 2400 ? draw(4200, 1600) : c;
      if (img.close) img.close();
      return c;
    });
  }
  function rotate(c, deg) {
    var r = document.createElement('canvas'), q = deg % 180 !== 0;
    r.width = q ? c.height : c.width; r.height = q ? c.width : c.height;
    var g = r.getContext('2d'); g.translate(r.width / 2, r.height / 2); g.rotate(deg * Math.PI / 180); g.drawImage(c, -c.width / 2, -c.height / 2);
    return r;
  }
  function found(p) { return ['kcal', 'protein', 'sodium', 'carb', 'fat', 'potassium', 'phosphorus'].filter(function (k) { return p[k] !== null; }).length + (p.servingG ? 1 : 0); }
  function status(msg, pct) {
    var s = $('cnl-status'); s.hidden = !msg; s.querySelector('span').textContent = msg || '';
    var bar = s.querySelector('i'); bar.style.width = (pct == null ? 0 : Math.round(pct * 100)) + '%';
  }
  function readImage(file) {
    if (!/^image\//.test(file.type || '') && !/\.(jpe?g|png|webp|heic)$/i.test(file.name || '')) { status('That file is not a photo. Use a JPEG, PNG or WebP picture of the label.'); return; }
    status('Opening the photo…', 0.02);
    var cv;
    canvasFrom(file).then(function (c) {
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
          if (!best || n > best.n) best = { text: text, n: n, p: p, img: img, words: wordsOf(r.data) };
          return n >= 3 ? best : next(i + 1);
        });
      }
      return next(0).then(function (b) {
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
      });
    }).then(function (best) {
      if (cv.full) cv.full.width = cv.full.height = 0;
      cv.width = cv.height = 0;
      status('');
      $('cnl-text').value = best ? best.text : '';
      $('cnl-textbox').open = true;
      var msg = best && best.n < 3 ? 'The photo was hard to read. Check every value below against the pack, or retake the photo flat, close and in good light.'
        : 'Read from a photo: check each value against the pack before relying on it.';
      if (best && best.merged) fillParsed(best.merged, msg); else fillFrom($('cnl-text').value, msg);
    }).catch(function (e) { status(''); showMsg(e.message || String(e), 'warn'); });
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
  function showMsg(m, kind) { $('cnl-msg').innerHTML = m ? '<div class="cn-alert ' + (kind || '') + '">' + esc(m) + '</div>' : ''; }
  function fillFrom(text, msg) { fillParsed(N.parseLabel(text), msg); }
  function fillParsed(p, msg) {
    notes = p.notes.slice();
    $('cnl-basis').value = p.per100 ? '100g' : 'serving';
    $('cnl-sg').value = p.servingG == null ? '' : p.servingG;
    FIELDS.forEach(function (f) { $('cnl-' + f[0]).value = p[f[0]] == null ? '' : Math.round(p[f[0]] * 10) / 10; });
    $('cnl-ing').value = p.ingredients || '';
    $('cnl-amt').value = p.per100 && p.servingG ? p.servingG : (p.per100 ? 100 : 1);
    $('cnl-amtu').value = p.per100 ? 'g' : 'serving';
    $('cnl-fields').hidden = false;
    showMsg(msg || (found(p) ? '' : 'No nutrient values were found in that text. Type them from the pack below.'), 'warn');
    render();
  }
  function val(id) { var v = $(id).value.trim().replace(',', ''); if (v === '') return null; v = +v; return isFinite(v) && v >= 0 ? v : null; }

  function render() {
    var out = $('cnl-out');
    var p = profile.get(), t = N.targets(p), b = N.mealBudget(t);
    var basis = $('cnl-basis').value, sg = val('cnl-sg'), amt = val('cnl-amt'), au = $('cnl-amtu').value;
    var vals = {}; FIELDS.forEach(function (f) { vals[f[0]] = val('cnl-' + f[0]); });
    var any = FIELDS.some(function (f) { return vals[f[0]] !== null; });
    if (!any) { out.innerHTML = ''; return; }
    // factor from label basis to the amount eaten
    var factor = null, why = '';
    if (amt === null) amt = au === 'g' ? (sg || 100) : 1;
    if (basis === 'serving') {
      if (au === 'serving') factor = amt;
      else if (sg) factor = amt / sg;
      else why = 'Enter the serving size in grams to convert grams eaten.';
    } else {
      if (au === 'g') factor = amt / 100;
      else if (sg) factor = amt * sg / 100;
      else why = 'Enter the serving size in grams, or the grams eaten.';
    }
    if (factor === null) { out.innerHTML = '<div class="cn-alert warn">' + esc(why) + '</div>'; return; }
    var e = {}; FIELDS.forEach(function (f) { e[f[0]] = vals[f[0]] === null ? null : vals[f[0]] * factor; });
    var adds = N.scanIngredients($('cnl-ing').value);
    var addP = adds.filter(function (a) { return a.kind === 'phosphorus'; }), addK = adds.filter(function (a) { return a.kind === 'potassium'; }), addNa = adds.filter(function (a) { return a.kind === 'sodium'; });
    var hasIng = !!$('cnl-ing').value.trim();

    var reasons = [], worst = 'ok', rank = { ok: 0, info: 0, caution: 1, unknown: 1, high: 2, low: 1 };
    function bump(l) { if (rank[l] > rank[worst]) worst = l; }
    [['sodium', 'Sodium', b.sodium], ['potassium', 'Potassium', b.potassium], ['phosphorus', 'Phosphorus', b.phosphorus]].forEach(function (x) {
      if (!x[2]) return;
      var lv = N.rate(e[x[0]], x[2]).level;
      if (lv === 'high') reasons.push(x[1] + ' is ' + Math.round(e[x[0]] / x[2] * 100) + '% of this patient\'s meal budget');
      else if (lv === 'caution') reasons.push(x[1] + ' is above the meal budget (' + Math.round(e[x[0]] / x[2] * 100) + '%)');
      else if (lv === 'unknown') reasons.push(x[1] + ' is not on the label, so it cannot be judged');
      bump(lv);
    });
    if (addP.length && b.phosphorus) { reasons.push('Phosphate additive in the ingredients: absorbed far more than natural phosphorus'); bump(e.phosphorus === null ? 'high' : 'caution'); }
    if (addK.length && b.potassium && addK.some(function (a) { return /chloride|508|kcl/i.test(a.text); })) { reasons.push('Contains potassium chloride (salt substitute)'); bump('high'); }
    else if (addK.length && b.potassium) { reasons.push('Potassium additive in the ingredients'); bump('caution'); }
    var title = { ok: 'Fits this patient\'s meal budget', caution: 'Use with care: smaller amount or less often', high: 'Not a good fit for this patient', unknown: 'Not enough on the label to judge' }[worst];
    var html = '<div class="cn-verdict ' + worst + '" role="status"><span class="cn-dot" aria-hidden="true"></span><div><h4>' + title + '</h4>' +
      '<p>For the amount eaten (' + (au === 'g' ? fmt(amt, 1) + ' g' : fmt(amt, 1) + ' serving' + (amt === 1 ? '' : 's')) + '), ' + esc(t.stageLabel) + (p.weight ? ', ' + fmt(p.weight, 1) + ' kg' : '') + '.</p>' +
      (reasons.length ? '<ul>' + reasons.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>' : '') + '</div></div>';
    var missK = 'Not on the label. Most Philippine labels do not list potassium; that does not mean zero.';
    var missP = 'Not on the label. Most labels do not list phosphorus; that does not mean zero.';
    html += '<div class="cn-tiles">' +
      U.tile({ name: 'Sodium', value: e.sodium, unit: 'mg', budget: b.sodium, extra: addNa.length ? 'Also contains: ' + esc(addNa.map(function (a) { return a.text; }).join(', ')) : '' }) +
      U.tile({ name: 'Potassium', value: e.potassium, unit: 'mg', budget: b.potassium, noBudget: e.potassium === null ? missK : t.potassium.src,
        extra: e.potassium === null && b.potassium ? esc(missK) : (addK.length ? 'Potassium additive: ' + esc(addK.map(function (a) { return a.text; }).join(', ')) : '') }) +
      U.tile({ name: 'Phosphorus', value: e.phosphorus, unit: 'mg', budget: b.phosphorus, noBudget: e.phosphorus === null ? missP : t.phosphorus.src,
        extra: (e.phosphorus === null && b.phosphorus ? esc(missP) + ' ' : '') + (addP.length ? 'Phosphate additive: ' + esc(addP.map(function (a) { return a.text; }).join(', ')) : '') }) +
      (N.STAGES[t.stage].dialysis
        ? U.tile({ name: 'Protein', value: e.protein, unit: 'g', budget: null, noBudget: b.proteinLo ? 'Dialysis goal: at least ' + fmt(b.proteinLo) + ' g per meal, from all foods together' : 'Enter weight for a protein goal' })
        : U.tile({ name: 'Protein', value: e.protein, unit: 'g', budget: b.proteinHi, budgetLabel: 'upper meal target', noBudget: 'Enter weight for a protein target' })) +
      U.tile({ name: 'Energy', value: e.kcal, unit: 'kcal', budget: null, noBudget: b.energyLo ? 'Meal share of 25–35 kcal/kg/day: ' + fmt(b.energyLo) + '–' + fmt(b.energyHi) + ' kcal' : 'Enter weight for an energy range' }) +
      U.tile({ name: 'Carbohydrate', value: e.carb, unit: 'g', budget: null, noBudget: e.sugar !== null ? 'Sugars ' + fmt(e.sugar, 1) + ' g' + (p.diabetes ? ' (diabetes: count these carbs)' : '') : (p.diabetes ? 'Diabetes: count these carbs' : 'For information') }) +
      '</div>';
    // additives card
    if (hasIng) {
      html += '<div class="cn-card"><h3>Ingredient list check</h3>' + (adds.length
        ? '<div class="cn-adds">' + adds.map(function (a) { return '<span class="cn-add ' + a.kind + '"><b>' + esc(a.text) + '</b> · ' + esc(a.label) + '</span>'; }).join('') + '</div>' +
          '<p class="cn-sub" style="margin-top:8px">' + (addP.length ? 'Phosphate additives are absorbed almost completely (natural phosphorus in food only about 40–60%), so they matter even when the label shows no phosphorus. ' : '') +
          (addK.length ? 'Potassium additives raise potassium that the label rarely shows. ' : '') + 'Reading is by word match on the ingredient list; check the pack itself.</p>'
        : '<p class="cn-sub">No phosphate, potassium or extra sodium additives were recognized in the ingredient list as read. OCR can miss words; check the pack.</p>') + '</div>';
    } else {
      html += '<div class="cn-alert">No ingredient list was read. Phosphate and potassium additives are listed there (for example "sodium phosphate", "INS 451", "potassium chloride"): type or photograph it to check.</div>';
    }
    if (notes.length) html += '<p class="cn-note">' + esc(notes.join('. ')) + '.</p>';
    out.innerHTML = html;
  }

  // ── UI ──
  function numField(id, label, unit) {
    return '<div class="cn-field"><label for="cnl-' + id + '">' + label + ' <span class="cn-hint">(' + unit + ')</span></label><input id="cnl-' + id + '" type="number" inputmode="decimal" min="0" step="any" placeholder="Not on label"></div>';
  }
  root.innerHTML =
    '<div class="cn-tool">' +
    '<div class="cn-card" id="cnl-prof"></div>' +
    '<div class="cn-card"><h3>Read the label</h3><p class="cn-sub">Photograph the Nutrition Facts panel and the ingredient list, flat and close. The text is read on this device; the photo is never uploaded.</p>' +
    '<div class="cn-drop" id="cnl-drop" tabindex="0" role="button" aria-label="Choose or drop a label photo"><b>Drop a label photo here</b><span>or</span>' +
    '<div class="cn-row" style="justify-content:center;margin:0"><label class="cn-btn" for="cnl-cam">Take photo</label><label class="cn-btn cn-ghost" for="cnl-file">Choose photo</label></div>' +
    '<input id="cnl-cam" type="file" accept="image/*" capture="environment" hidden><input id="cnl-file" type="file" accept="image/*" hidden></div>' +
    '<div class="cn-progress" id="cnl-status" hidden role="status"><span></span><div class="cn-bar"><i></i></div></div>' +
    '<div class="cn-row" role="group" aria-label="Samples"><span class="cn-lab">Try a sample:</span>' + Object.keys(SAMPLES).map(function (k) { return '<button type="button" class="cn-chip" data-sample="' + k + '">' + esc(SAMPLES[k][0].replace(' (sample)', '')) + '</button>'; }).join('') +
    '<button type="button" class="cn-chip" id="cnl-manual">Type values instead</button></div>' +
    '<div id="cnl-msg"></div>' +
    '<details id="cnl-textbox" class="cn-fold"><summary>Text read from the label (edit and re-read)</summary><textarea id="cnl-text" spellcheck="false" rows="7"></textarea>' +
    '<div class="cn-row"><button type="button" class="cn-btn cn-ghost" id="cnl-reparse">Re-read this text</button></div></details>' +
    '</div>' +
    '<div class="cn-card" id="cnl-fields" hidden><h3>Check the values against the pack</h3><p class="cn-sub">Leave a box empty when the label does not list it. Empty means unknown, never zero.</p>' +
    '<div class="cn-grid">' +
    '<div class="cn-field"><label for="cnl-basis">Label values are</label><select id="cnl-basis"><option value="serving">Per serving</option><option value="100g">Per 100 g or 100 mL</option></select></div>' +
    '<div class="cn-field"><label for="cnl-sg">Serving size <span class="cn-hint">(g or mL)</span></label><input id="cnl-sg" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 55"></div>' +
    '<div class="cn-field"><label for="cnl-amt">Amount eaten</label><input id="cnl-amt" type="number" inputmode="decimal" min="0" step="any" value="1"></div>' +
    '<div class="cn-field"><label for="cnl-amtu">Unit</label><select id="cnl-amtu"><option value="serving">Servings</option><option value="g">Grams or mL</option></select></div>' +
    '</div><div class="cn-grid" style="margin-top:12px">' + FIELDS.map(function (f) { return numField(f[0], f[1], f[2]); }).join('') + '</div>' +
    '<div class="cn-field" style="margin-top:12px"><label for="cnl-ing">Ingredient list</label><textarea id="cnl-ing" rows="3" spellcheck="false" placeholder="Type or paste the ingredients to check for phosphate and potassium additives"></textarea></div>' +
    '<div class="cn-row cn-noprint"><button type="button" class="cn-btn cn-ghost" id="cnl-print">Print</button><button type="button" class="cn-btn cn-ghost" id="cnl-clear">Clear</button></div></div>' +
    '<div id="cnl-out" aria-live="polite"></div>' +
    '<p class="cn-disclaimer">An educational check for clinicians, dietitians and patients, not a prescription. OCR can misread numbers: compare every value with the pack. Confirm the plan with the nephrologist and renal dietitian.</p>' +
    '</div>';

  profile = U.profileCard($('cnl-prof'), render);
  function pick(input) { input.addEventListener('change', function () { if (input.files && input.files[0]) readImage(input.files[0]); input.value = ''; }); }
  pick($('cnl-cam')); pick($('cnl-file'));
  var drop = $('cnl-drop');
  ['dragenter', 'dragover'].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add('over'); }); });
  ['dragleave', 'drop'].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.remove('over'); }); });
  drop.addEventListener('drop', function (e) { var f = e.dataTransfer && e.dataTransfer.files[0]; if (f) readImage(f); });
  drop.addEventListener('keydown', function (e) { if (e.target === drop && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); $('cnl-file').click(); } });
  document.addEventListener('paste', function (e) {
    var it = e.clipboardData && [].slice.call(e.clipboardData.items || []).filter(function (x) { return /^image\//.test(x.type); })[0];
    if (it && !/input|textarea|select/i.test((document.activeElement || {}).tagName || '')) readImage(it.getAsFile());
  });
  root.querySelectorAll('[data-sample]').forEach(function (bt) {
    bt.addEventListener('click', function () {
      $('cnl-text').value = SAMPLES[bt.dataset.sample][1]; $('cnl-textbox').open = true;
      fillFrom($('cnl-text').value, 'Sample label: the product and its values are made up for practice.');
    });
  });
  $('cnl-manual').addEventListener('click', function () {
    $('cnl-text').value = ''; fillFrom('', ' '); showMsg('');
    $('cnl-fields').scrollIntoView({ behavior: 'smooth', block: 'start' }); $('cnl-sg').focus({ preventScroll: true });
  });
  $('cnl-reparse').addEventListener('click', function () { fillFrom($('cnl-text').value); });
  $('cnl-fields').addEventListener('input', render);
  $('cnl-fields').addEventListener('change', render);
  $('cnl-print').addEventListener('click', function () { window.print(); });
  $('cnl-clear').addEventListener('click', function () {
    $('cnl-text').value = ''; $('cnl-fields').querySelectorAll('input,textarea').forEach(function (x) { x.value = ''; });
    $('cnl-amt').value = 1; $('cnl-amtu').value = 'serving'; $('cnl-basis').value = 'serving'; $('cnl-fields').hidden = true; $('cnl-out').innerHTML = ''; showMsg('');
  });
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
