/* CKD Recipe Nutrition Analyzer (guides/ckd-recipe-analyzer.html). Edit this file.
   Engine: assets/ckd-nutrition-core.js; food table: assets/ckd-foods.js (USDA SR Legacy). */
(function () {
  'use strict';
  var N = window.RCMNutri, U = window.RCMNutriUI, F = window.RCM_CKD_FOODS;
  var root = document.getElementById('cn-recipe');
  if (!root || !N || !U || !F) return;
  // Keep source-specific records separate from generic aliases and proxy foods.
  var catalog = window.RCM_FILIPINO_FOODS || [];
  F = F.concat(catalog);
  var esc = U.esc, fmt = U.fmt;
  var $ = function (id) { return document.getElementById(id); };

  var EXAMPLES = {
    tinola: ['Chicken tinola', 4, '300 g chicken thighs, bone-in\n1 medium sayote, cubed\n1 cup malunggay leaves\n1 tbsp patis (fish sauce)\n3 cloves garlic, minced\n1 medium onion, sliced\n1 thumb ginger, julienned\n1 tbsp vegetable oil\n4 cups water'],
    sinigang: ['Sinigang na baboy', 6, '500 g pork belly, cut\n2 medium tomatoes, quartered\n1 medium onion\n1 medium labanos, sliced\n2 pcs talong, sliced\n1 cup sitaw, cut\n2 cups kangkong\n1 pack sinigang mix (22 g)\n2 pcs siling haba\n8 cups water\n1 tbsp patis'],
    monggo: ['Ginisang monggo', 6, '1 cup monggo (dry)\n150 g pork, cubed\n1 cup malunggay leaves\n1 medium tomato\n1 medium onion\n4 cloves garlic\n1 tbsp patis\n1 tbsp oil\n6 cups water'],
    adobo: ['Chicken adobo', 4, '1 kilo chicken, cut up\n1/2 cup soy sauce\n1/3 cup vinegar\n1 head garlic, crushed\n3 bay leaves\n1 tsp peppercorns\n1 cup water\n1 tbsp oil'],
    bihon: ['Pancit bihon', 6, '250 g bihon\n200 g chicken breast, sliced\n1 cup cabbage, shredded\n1 medium carrot, julienned\n1/2 cup baguio beans, sliced\n1 medium onion\n4 cloves garlic\n3 tbsp soy sauce\n1 chicken cube\n3 cups water\n2 tbsp oil\n4 pcs calamansi'],
    arroz: ['Arroz caldo', 6, '1 cup malagkit\n300 g chicken, cut up, bone-in\n1 thumb ginger\n1 medium onion\n4 cloves garlic\n2 tbsp patis\n8 cups water\n2 stalks green onion\n2 hard boiled eggs\n1 tbsp oil']
  };

  window.RCMRecipeExamples = EXAMPLES;   // read by the landing hero (assets/ckd-nutri-landing.js)

  var overrides = {}, profile, last = null, view = null;

  function foodOptions(sel) {
    var groups = {};
    F.forEach(function (f) { (groups[f.group] = groups[f.group] || []).push(f); });
    var names = { filipino: 'Filipino food database (weighed portions)', starch: 'Rice, noodles, bread', vegetable: 'Vegetables', legume: 'Beans, nuts, tofu', fruit: 'Fruit', protein: 'Meat, fish, egg', processed: 'Processed and canned', dairy: 'Milk and cheese', fat: 'Fats and coconut', seasoning: 'Sauces and seasonings', drink: 'Drinks and water' };
    var h = '<option value="">Not matched: choose a food…</option><option value="__skip"' + (sel === '__skip' ? ' selected' : '') + '>Leave out of the totals</option>';
    Object.keys(names).forEach(function (g) {
      if (!groups[g]) return;
      h += '<optgroup label="' + names[g] + '">' + groups[g].slice().sort(function (a, b) { return a.name.localeCompare(b.name); })
        .map(function (f) { return '<option value="' + f.id + '"' + (f.id === sel ? ' selected' : '') + '>' + esc(f.name) + '</option>'; }).join('') + '</optgroup>';
    });
    return h;
  }

  var FLAG_TEXT = {
    'assumed-amount': ['Amount assumed (a pinch)', 'w'], 'assumed-one': ['No quantity: counted as 1', 'w'], 'range-midpoint': ['Range: midpoint used', ''],
    'edible-portion': ['Bones removed from weight', ''], 'infusion': ['Mostly removed before eating', ''], 'portion-guess': ['Piece size estimated', 'w'],
    'no-portion': ['Enter grams', 'x'], 'volume-as-water': ['Volume counted as water weight', 'w'], 'edited': ['Edited', ''], 'stated-weight': ['Weight read from the recipe', ''], 'juice-of': ['Juice of one fruit estimated', ''],
    'serve-only': ['For serving or lining: enter grams if eaten', 'w'], 'inch-piece': ['Piece size estimated', 'w'],
    'run-on': ['Several ingredients on one line: put each on its own line', 'x'], 'bulk-salt': ['Large salt amount: if it is for brine, pasta water or a crust, untick it or enter what stays in the food', 'x'],
    'dish': ['Cooked dish: list its ingredients (raw amounts) instead, or pick a food', 'x']
  };

  function analyze() {
    var text = $('cnr-ing').value;
    var servings = N.num($('cnr-serv').value) || 1;
    var opts = { leach: $('cnr-leach').checked, sabawShare: +document.querySelector('[name=cnr-sabaw]:checked').value, overrides: overrides };
    var r = N.analyzeRecipe(text, servings, F, opts);
    last = r;
    render(r);
  }

  function render(r) {
    var p = profile.get(), ps = r.perServing, out = $('cnr-out');
    view = null;   // the PDF reads this: never leave an earlier patient's result behind
    if (!r.lines.length) { out.innerHTML = '<div class="cn-alert warn">Type or paste the ingredients, one per line, with amounts (for example "2 cups kangkong").</div>'; return; }
    var unk = function (n) { var u = r.unknown[n]; return u.length ? 'Not counted: ' + u.slice(0, 3).join('; ') + (u.length > 3 ? ' and ' + (u.length - 3) + ' more' : '') : ''; };
    var known = function (n) { return r.unknown[n].length === r.lines.filter(function (l) { return !l.skip; }).length ? null : ps[n]; };
    var avoid = r.lines.filter(function (l) { return l.food && l.food.avoid && !l.skip; });
    var warn = avoid.map(function (l) { return '<div class="cn-alert"><b>' + esc(l.food.name) + ':</b> ' + esc(l.food.avoid) + '</div>'; }).join('');   // star fruit and the like: shown for everyone
    var html = warn + (p ? judged(p, r, unk, known, avoid) : U.needProfile('The amounts below are per serving. Confirm whose targets to use, then the verdict appears here.') +
      '<div class="cn-tiles">' + [['Sodium', 'sodium', 'mg'], ['Potassium', 'potassium', 'mg'], ['Phosphorus', 'phosphorus', 'mg'], ['Protein', 'protein', 'g'], ['Energy', 'kcal', 'kcal']].map(function (x) {
        return U.tile({ name: x[0], value: known(x[1]), unit: x[2], budget: null, unknownNote: unk(x[1]), noBudget: 'Not compared: no patient confirmed' });
      }).join('') + '</div>');
    // ── match table ──
    html += '<div class="cn-card"><h3>Check each ingredient</h3><p class="cn-sub">The analyzer matched each line to a food in its USDA-based table. Fix a wrong match or amount here and the totals update. Values are for the whole recipe line, per serving.</p>' +
      '<div class="cn-table-wrap"><table class="cn-table"><thead><tr><th>You wrote</th><th>Matched food</th><th class="num">Grams</th><th class="num">Na mg</th><th class="num">K mg</th><th class="num">P mg</th><th class="num">Protein g</th></tr></thead><tbody>' +
      r.lines.map(function (l, i) {
        var nut = l.nut || {}, per = function (v, d) { return v === null || v === undefined ? '<span title="Not reported for this food">?</span>' : fmt(v / r.servings, d); };
        var fl = (l.flags || []).filter(function (f) { return FLAG_TEXT[f]; }).map(function (f) { return '<span class="' + FLAG_TEXT[f][1] + '">' + FLAG_TEXT[f][0] + '</span>'; });
        if (l.food && l.food.proxy) fl.push('<span title="' + esc(l.food.proxy) + '">Stand-in: ' + esc(l.food.proxy.split(';')[0]) + '</span>');
        if (l.food && l.food.srcType === 'label' && (l.food.per100.potassium === null || l.food.per100.phosphorus === null)) fl.push('<span class="w" title="' + esc(l.food.src) + '">Label values; K and P not listed</span>');
        if ($('cnr-leach').checked && l.food && l.food.leach) fl.push('<span>Leached: potassium −' + Math.round(l.food.leach * 100) + '%</span>');
        var sel = l.skip ? '__skip' : (l.food ? l.food.id : '');
        return '<tr class="' + (!l.food && !l.skip ? 'cn-unm' : '') + '"><td>' + esc(l.raw) + (fl.length ? '<div class="cn-flags">' + fl.join('') + '</div>' : '') + '</td>' +
          '<td><select data-i="' + i + '" class="cnr-food" aria-label="Food for: ' + esc(l.raw) + '">' + foodOptions(sel) + '</select>' + (l.food ? '<div class="cn-hint" style="margin-top:3px">' + esc(l.food.src.replace(/^USDA SR Legacy (\d+): /, 'USDA $1 · ')) + '</div>' : '') + '</td>' +
          '<td class="num"><input type="number" min="0" step="1" class="cnr-g" data-i="' + i + '" value="' + (l.grams === null ? '' : Math.round(l.grams)) + '" aria-label="Grams for: ' + esc(l.raw) + '"></td>' +
          '<td class="num">' + per(nut.sodium) + '</td><td class="num">' + per(nut.potassium) + '</td><td class="num">' + per(nut.phosphorus) + '</td><td class="num">' + per(nut.protein, 1) + '</td></tr>';
      }).join('') + '</tbody></table></div>' +
      '<p class="cn-src">Food values: USDA FoodData Central, SR Legacy (April 2018), per 100 g edible portion. "?" means USDA or the label does not report that nutrient; it is left out of the total, never counted as zero. Philippine processed foods vary by brand: check the package.</p></div>';
    out.innerHTML = html;
    out.querySelectorAll('.cnr-food').forEach(function (s) { s.addEventListener('change', function () { var i = +s.dataset.i; overrides[i] = overrides[i] || {}; if (s.value === '__skip') overrides[i] = { skip: true }; else { overrides[i].skip = false; overrides[i].foodId = s.value; } analyze(); }); });
    out.querySelectorAll('.cnr-g').forEach(function (s) { s.addEventListener('change', function () { var i = +s.dataset.i; overrides[i] = overrides[i] || {}; overrides[i].grams = N.num(s.value); analyze(); }); });
  }

  // Verdict, tiles and tips against one confirmed patient's targets for a meal.
  function judged(p, r, unk, known, avoid) {
    var t = N.targets(p), b = N.mealBudget(t);
    var rows = [
      ['sodium', 'Sodium', b.sodium], ['potassium', 'Potassium', b.potassium], ['phosphorus', 'Phosphorus', b.phosphorus]
    ];
    var reasons = [], worst = 'ok';
    var rank = { ok: 0, info: 0, caution: 1, unknown: 1, high: 2, low: 1 };
    rows.forEach(function (x) {
      var v = known(x[0]); if (!x[2]) return;
      var lv = N.rate(v, x[2]).level;
      if (lv === 'high') reasons.push(x[1] + ' is ' + Math.round(v / x[2] * 100) + '% of this patient\'s meal budget');
      else if (lv === 'caution') reasons.push(x[1] + ' is above the meal budget (' + Math.round(v / x[2] * 100) + '%)');
      if (rank[lv] > rank[worst]) worst = lv;
      if (r.unknown[x[0]].length && lv === 'ok') { reasons.push(x[1] + ' may be higher: some ingredients have no value'); if (rank.caution > rank[worst]) worst = 'caution'; }
    });
    if (b.fluid && r.fluidPerServing > b.fluid) { reasons.push('Fluid from the sabaw is about ' + fmt(r.fluidPerServing) + ' mL per serving'); if (worst === 'ok') worst = 'caution'; }
    if (avoid.some(function (l) { return /Avoid it|Do not use/.test(l.food.avoid); })) worst = 'high';
    if (r.unmatched.length && worst === 'ok') worst = 'unknown';
    var missing = rows.filter(function (x) { return r.unknown[x[0]].length; });
    if (missing.length && !r.unmatched.length) {
      if (worst === 'ok') worst = 'unknown';
      reasons.push('Incomplete nutrient data for ' + missing.map(function (x) { return x[1]; }).join(', ') + '. Check the ingredient details before relying on the totals.');
    }
    var kOpen = t.potassium.assumed && !t.potassium.restrict && N.STAGES[t.stage].late;   // potassium compared with nothing: not a fit
    if (kOpen) reasons.push('Potassium was not judged: no serum potassium entered for this patient');
    var title = kOpen && worst === 'ok' ? 'Potassium not judged: enter the serum potassium' : { ok: 'Fits this patient\'s meal budget', caution: 'Use with changes', high: 'Not a good fit as written', unknown: r.unmatched.length ? 'Check the unmatched ingredients first' : 'Some nutrient values are unknown' }[worst];
    if (kOpen && worst === 'ok') worst = 'unknown';
    view = { r: r, p: p, t: t, b: b, worst: worst, title: title, reasons: reasons, avoid: avoid, tips: [] };
    var html = '<div class="cn-verdict ' + worst + '" role="status"><span class="cn-dot" aria-hidden="true"></span><div><h4>' + title + '</h4>' +
      '<p>Per serving (1 of ' + r.servings + '), for ' + esc(t.stageLabel) + (p.weight ? ', ' + fmt(p.weight, 1) + ' kg' : '') + '.</p>' +
      (reasons.length ? '<ul>' + reasons.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>' : '') + '</div></div>';
    // ── tiles ──
    html += '<div class="cn-tiles">' +
      U.tile({ name: 'Sodium', value: known('sodium'), unit: 'mg', budget: b.sodium, unknownNote: unk('sodium') }) +
      U.tile({ name: 'Potassium', value: known('potassium'), unit: 'mg', budget: b.potassium, unknownNote: unk('potassium'), noBudget: t.potassium.src }) +
      U.tile({ name: 'Phosphorus', value: known('phosphorus'), unit: 'mg', budget: b.phosphorus, unknownNote: unk('phosphorus'), noBudget: t.phosphorus.src,
        extra: r.hasAdditiveFoods ? 'Processed ingredients here often carry phosphate additives, which are absorbed far more than natural phosphorus and are not fully counted.' : '' }) +
      (N.STAGES[t.stage].dialysis ? U.tile({ name: 'Protein', value: known('protein'), unit: 'g', budget: b.proteinLo, isMin: true, unknownNote: unk('protein'), budgetLabel: 'dialysis meal goal', noBudget: 'Enter weight for a protein goal' }) : U.tile({ name: 'Protein', value: known('protein'), unit: 'g', budget: b.proteinHi, unknownNote: unk('protein'), budgetLabel: 'upper meal target', noBudget: 'Enter weight for a protein target' })) +
      U.tile({ name: 'Energy', value: known('kcal'), unit: 'kcal', budget: null, unknownNote: unk('kcal'), noBudget: b.energyLo ? 'Meal share of 25–35 kcal/kg/day: ' + fmt(b.energyLo) + '–' + fmt(b.energyHi) + ' kcal' : 'Enter weight for an energy range' }) +
      U.tile({ name: 'Fluid (sabaw, drinks)', value: r.fluidUnknown ? null : r.fluidPerServing, unit: 'mL', budget: b.fluid, noBudget: t.fluid.src }) +
      '</div>';
    // ── tips ──
    html += tips(r, b, t);
    return html;
  }

  // Rule-based, ingredient-specific suggestions. Each names the line and the number it changes.
  function tips(r, b, t) {
    var L = r.lines.filter(function (l) { return l.food && !l.skip && l.nut; }), s = r.servings, out = [];
    var top = function (n) { return L.filter(function (l) { return l.nut[n] !== null; }).sort(function (a, c) { return c.nut[n] - a.nut[n]; }); };
    var naTop = top('sodium').filter(function (l) { return l.nut.sodium / s > 80; }).slice(0, 2);
    naTop.forEach(function (l) {
      var per = l.nut.sodium / s;
      if (l.food.group === 'seasoning' || l.food.id === 'broth_canned') out.push('<b>' + esc(l.raw) + '</b> adds about ' + fmt(per) + ' mg sodium per serving. Halving it saves about ' + fmt(per / 2) + ' mg; add calamansi, vinegar, garlic, ginger, onion or black pepper for flavor instead of more patis, toyo or seasoning.');
      else if (l.food.group === 'processed') out.push('<b>' + esc(l.raw) + '</b> adds about ' + fmt(per) + ' mg sodium per serving. Use fresh meat or fish in its place, or use half the amount.');
    });
    if (b.potassium) {
      top('potassium').filter(function (l) { return l.nut.potassium / s > 120; }).slice(0, 2).forEach(function (l) {
        var per = l.nut.potassium / s;
        if (l.food.leach && !$('cnr-leach').checked) out.push('<b>' + esc(l.raw) + '</b> adds about ' + fmt(per) + ' mg potassium per serving. Cut it small, boil it in plenty of water, and throw the water away before adding it to the dish (tick "Vegetables are leached" to see the effect).');
        else if (l.food.group === 'vegetable' || l.food.group === 'fruit' || l.food.group === 'legume') out.push('<b>' + esc(l.raw) + '</b> adds about ' + fmt(per) + ' mg potassium per serving. Use less, or swap part of it for lower-potassium vegetables such as sayote, upo, repolyo, pipino or togue.');
      });
    }
    if (b.phosphorus && L.some(function (l) { return l.food.additive; })) out.push('Processed ingredients (' + L.filter(function (l) { return l.food.additive; }).map(function (l) { return esc(l.food.name.split(' (')[0]); }).slice(0, 3).join(', ') + ') often contain phosphate additives. Choose fresh meat, fish and eggs, and take the phosphate binder with this meal if one is prescribed.');
    if (b.fluid && r.fluidPerServing > 150) out.push('Each serving carries about ' + fmt(r.fluidPerServing) + ' mL of liquid. On dialysis, eat the solids and take only a few spoonfuls of sabaw, or set "Sabaw eaten" to see the difference.');
    if (t.protein.hi && r.perServing.protein > b.proteinHi * 1.3 && !N.STAGES[t.stage].dialysis) out.push('Protein is about ' + fmt(r.perServing.protein, 1) + ' g per serving, above the meal target of ' + fmt(b.proteinHi, 1) + ' g. A smaller meat or fish portion with more rice or vegetables brings it down.');
    if (t.protein.lo && N.STAGES[t.stage].dialysis && r.perServing.protein < b.proteinLo * 0.7) out.push('Protein is only about ' + fmt(r.perServing.protein, 1) + ' g per serving. On dialysis, add an egg, fish or chicken to reach about ' + fmt(b.proteinLo) + ' g per meal.');
    if (view) view.tips = out.slice();
    if (!out.length) return '';
    return '<div class="cn-card"><h3>Changes that would help</h3><ul class="cn-tips">' + out.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul></div>';
  }

  // ── PDF (assets/rcm-pdf-kit.js): two pages for a typical recipe ──
  function exportPDF() {
    var v = view, r = v.r, p = v.p, t = v.t, b = v.b, ps = r.perServing, C = RCMPdf.C;
    var dish = $('cnr-name').value.trim() || 'Recipe', dateStr = new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });
    var sabaw = { '1': 'All', '0.5': 'Half', '0': 'Solids only' }[document.querySelector('[name=cnr-sabaw]:checked').value];
    var K = RCMPdf.create({ kicker: 'Recipe analysis', title: 'Recipe Nutrient Analysis', subtitle: dish + ' · per serving, against one meal’s budget',
      label: 'Recipe Nutrient Analysis', patient: dish, date: dateStr,
      disclaimer: 'Educational estimate, not a prescription. Amounts and brands change the result. Confirm the plan with the nephrologist and renal dietitian.' });
    K.header();
    var dial = N.STAGES[t.stage].dialysis;
    K.fields([
      ['Dish', dish], ['Servings', r.servings + (r.servings === 1 ? ' serving' : ' servings')], ['Kidney status', t.stageLabel],
      ['Weight / height', [p.weight ? fmt(p.weight, 1) + ' kg' : '', p.height ? fmt(p.height) + ' cm' : ''].filter(Boolean).join(' · ') || 'Not entered'],
      ['Latest labs', [p.serumK ? 'K ' + p.serumK + ' mmol/L' : '', p.serumP ? 'P ' + p.serumP + ' mg/dL' : ''].filter(Boolean).join(' · ') || 'Not entered'],
      ['Cooking', ($('cnr-leach').checked ? 'Vegetables leached' : 'Not leached') + ' · sabaw: ' + sabaw],
      ['Diabetes', p.diabetes ? 'Yes' : 'No'], ['Date', dateStr]
    ], 4);

    // verdict
    var tone = { ok: 'ok', caution: 'warn', high: 'danger', unknown: 'warn' }[v.worst];
    K.callout({ tone: tone, title: v.title, text: 'Per serving (1 of ' + r.servings + '), for ' + t.stageLabel + (p.weight ? ', ' + fmt(p.weight, 1) + ' kg' : '') + '.', items: v.reasons.concat(v.avoid.map(function (l) { return l.food.name + ': ' + l.food.avoid; })) });

    // per-serving vs meal budget
    var unk = function (n) { return r.unknown[n].length; };
    var known = function (n) { return r.unknown[n].length === r.lines.filter(function (l) { return !l.skip; }).length ? null : ps[n]; };
    var LV = { ok: ['Within budget', 'ok'], caution: ['Above budget', 'warn'], high: ['Well above', 'danger'], low: ['Low', 'warn'], unknown: ['Not known', 'neutral'], info: ['For information', 'neutral'] };
    function row(name, n, unit, budget, isMin, budgetText, d) {
      var val = n === 'fluid' ? (r.fluidUnknown ? null : r.fluidPerServing) : known(n);
      var rt = N.rate(val, budget, isMin), lv = LV[rt.level] || LV.info, partial = n !== 'fluid' && val !== null && unk(n);
      if (isMin) lv = { ok: ['Meets goal', 'ok'], caution: ['Below goal', 'warn'], low: ['Well below goal', 'danger'] }[rt.level] || lv;
      if (!budget) lv = ['No limit set', 'neutral'];
      if (partial && rt.level === 'ok') lv = ['At least', 'warn'];
      return [{ t: name, b: true }, { t: val === null ? 'Not known' : (partial ? '≥ ' : '') + fmt(val, unit === 'g' ? 1 : 0) + ' ' + unit, b: true, color: C.navy },
        { t: budget ? (isMin ? '≥ ' : '≤ ') + fmt(budget, unit === 'g' ? 1 : 0) + ' ' + unit : budgetText, color: budget ? C.ink : C.muted },
        { t: budget && rt.pct !== null ? Math.round(rt.pct) + '%' : '—' }, { tag: { t: lv[0], tone: lv[1] } },
        { t: partial ? 'Missing for ' + r.unknown[n].length + ' ingredient' + (r.unknown[n].length > 1 ? 's' : '') : '', color: C.muted }];
    }
    K.section('Per serving against one meal', 1, 50);
    K.table([{ h: 'Nutrient', w: 36 }, { h: 'Per serving', w: 26 }, { h: 'Meal budget', w: 30 }, { h: 'Share', w: 16, align: 'r' }, { h: 'Status', w: 27 }, { h: 'Note' }], [
      row('Sodium', 'sodium', 'mg', b.sodium),
      row('Potassium', 'potassium', 'mg', b.potassium, false, 'Not restricted'),
      row('Phosphorus', 'phosphorus', 'mg', b.phosphorus, false, 'Not restricted'),
      dial ? row('Protein', 'protein', 'g', b.proteinLo, true, 'Enter weight') : row('Protein', 'protein', 'g', b.proteinHi, false, 'Enter weight'),
      row('Energy', 'kcal', 'kcal', null, false, b.energyLo ? fmt(b.energyLo) + '–' + fmt(b.energyHi) + ' kcal' : 'Enter weight'),
      row('Fluid (sabaw, drinks)', 'fluid', 'mL', b.fluid, false, 'Not restricted')
    ], { size: 7.6, after: 2 });
    K.para('One meal = 30% of the day (three meals and a snack). Sodium: ' + t.sodium.src + '. Potassium: ' + t.potassium.src + '. Phosphorus: ' + t.phosphorus.src + '. Protein: ' + t.protein.src + '.' +
      (r.hasAdditiveFoods ? ' Processed ingredients often carry phosphate additives, which are absorbed far more than natural phosphorus and are not fully counted.' : ''), { size: 6.8, color: C.muted, after: 4 });

    if (v.tips.length) { K.section('Changes that would help', 2, 20); K.list(v.tips, { size: 7.8 }); }

    // ingredients
    var rows = r.lines.map(function (l) {
      var nut = l.nut || {}, per = function (x, d) { return x === null || x === undefined ? '?' : fmt(x / r.servings, d); };
      var fl = (l.flags || []).filter(function (f) { return FLAG_TEXT[f]; }).map(function (f) { return FLAG_TEXT[f][0]; });
      if (l.food && l.food.proxy) fl.push('Stand-in: ' + l.food.proxy.split(';')[0]);
      if ($('cnr-leach').checked && l.food && l.food.leach) fl.push('Leached: potassium −' + Math.round(l.food.leach * 100) + '%');
      var food = l.skip ? 'Left out of the totals' : l.food ? l.food.name : 'Not matched';
      var src = l.food ? l.food.src.replace(/^USDA SR Legacy (\d+): .*/, 'USDA SR Legacy $1') : '';
      if (src.length > 80) src = src.slice(0, 80).replace(/\s+\S*$/, '') + '…';
      var out = [{ t: l.raw, sub: fl.join(' · ') }, { t: food, b: !!l.food, color: l.food ? C.ink : C.red, sub: src },
        { t: l.grams === null ? '—' : fmt(l.grams) }, { t: per(nut.sodium) }, { t: per(nut.potassium) }, { t: per(nut.phosphorus) }, { t: per(nut.protein, 1) }];
      if (!l.food && !l.skip) out._tone = 'warn';
      return out;
    });
    rows.push([{ t: 'Total per serving', b: true }, '', { t: '' }, { t: fmt(ps.sodium), b: true }, { t: fmt(ps.potassium), b: true }, { t: fmt(ps.phosphorus), b: true }, { t: fmt(ps.protein, 1), b: true }]);
    K.section('Ingredients as matched', v.tips.length ? 3 : 2, 30);
    K.table([{ h: 'As written', w: 52 }, { h: 'Matched food (source)' }, { h: 'Grams', w: 14, align: 'r' }, { h: 'Na mg', w: 14, align: 'r' }, { h: 'K mg', w: 14, align: 'r' }, { h: 'P mg', w: 14, align: 'r' }, { h: 'Prot g', w: 14, align: 'r' }],
      rows, { size: 7, after: 2 });
    K.para('Nutrients are per serving; grams are for the whole recipe line. "?" means USDA or the label does not report that nutrient: it is left out of the total, never counted as zero. Philippine processed foods vary by brand; check the package.', { size: 6.8, color: C.muted, after: 4 });

    K.signature([{ label: 'Reviewed by (name and signature)' }, { label: 'Date' }]);
    K.references([
      'Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. (2024). KDIGO 2024 clinical practice guideline for the evaluation and management of chronic kidney disease. Kidney International, 105(4S), S117–S314. https://doi.org/10.1016/j.kint.2023.10.018',
      'Ikizler, T. A., Burrowes, J. D., Byham-Gray, L. D., et al. (2020). KDOQI clinical practice guideline for nutrition in CKD: 2020 update. American Journal of Kidney Diseases, 76(3 Suppl 1), S1–S107. https://doi.org/10.1053/j.ajkd.2020.05.006',
      'U.S. Department of Agriculture, Agricultural Research Service. (2018). FoodData Central: SR Legacy. https://fdc.nal.usda.gov/'
    ], 'Sources');
    K.finish(new Date().toISOString().slice(0, 10) + '-Recipe-' + (dish.replace(/\s+/g, '-').replace(/[^A-Za-z0-9\-]/g, '') || 'Analysis') + '.pdf');
  }

  // ── wire up ──
  root.innerHTML =
    '<div class="cn-tool">' +
    '<div class="cn-card" id="cnr-prof"></div>' +
    '<div class="cn-card"><h3>Recipe</h3><p class="cn-sub">One ingredient per line, with the amount: "300 g chicken", "2 cups kangkong", "1 tbsp patis", "1 pack sinigang mix". Filipino and English names both work.</p>' +
    '<p class="cn-sub">Choose a weighed ingredient from the <a href="/guides/filipino-kidney-foods">Filipino food database</a> · <a href="/tl/pagkain-sa-bato" lang="tl">Tagalog</a>. Keep the source number with the food name. Missing nutrients are excluded from totals.</p>' +
    '<div class="cn-grid"><div class="cn-field"><label for="cnr-name">Dish (optional)</label><input id="cnr-name" type="text" placeholder="e.g. Chicken tinola"></div>' +
    '<div class="cn-field"><label for="cnr-serv">Number of servings</label><input id="cnr-serv" type="number" min="1" max="60" value="4" inputmode="numeric"></div></div>' +
    '<div class="cn-field" style="margin-top:12px"><label for="cnr-ing">Ingredients</label><textarea id="cnr-ing" spellcheck="false" placeholder="300 g chicken thighs, bone-in&#10;1 medium sayote&#10;1 cup malunggay leaves&#10;1 tbsp patis&#10;4 cups water"></textarea></div>' +
    '<div class="cn-row" role="group" aria-label="Examples"><span class="cn-lab">Examples:</span>' + Object.keys(EXAMPLES).map(function (k) { return '<button type="button" class="cn-chip" data-ex="' + k + '">' + EXAMPLES[k][0] + '</button>'; }).join('') + '</div>' +
    '<div class="cn-row"><label class="cn-check"><input type="checkbox" id="cnr-leach"> Vegetables are leached (cut small, boiled in plenty of water, water thrown away)</label></div>' +
    '<div class="cn-row" role="radiogroup" aria-label="Sabaw eaten"><span class="cn-lab">Sabaw (soup) eaten:</span>' +
    '<label class="cn-check"><input type="radio" name="cnr-sabaw" value="1" checked> All</label><label class="cn-check"><input type="radio" name="cnr-sabaw" value="0.5"> Half</label><label class="cn-check"><input type="radio" name="cnr-sabaw" value="0"> Solids only</label></div>' +
    '<div class="cn-row cn-noprint"><button type="button" class="cn-btn" id="cnr-go">Analyze recipe</button><button type="button" class="cn-btn cn-ghost" id="cnr-print">Download PDF</button></div></div>' +
    '<div id="cnr-out" aria-live="polite"></div>' +
    '<p class="cn-disclaimer">An educational estimate for clinicians, dietitians and patients, not a prescription. Amounts and brands change the result; potassium and phosphorus are often missing for Philippine processed foods. Confirm the plan with the nephrologist and renal dietitian.</p>' +
    '</div>';
  root.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('[data-cn-ask]')) profile.ask(); });
  profile = U.profileCard($('cnr-prof'), function () { if (last) analyze(); });
  var query = new URLSearchParams(location.search);
  var entry = catalog.find(function (food) { return food.id === 'rcm' + query.get('record'); });
  var weight = Number(query.get('grams'));
  if (entry && weight >= 0.5 && weight <= 1000 && Number.isInteger(weight * 2) && !$('cnr-ing').value) {
    $('cnr-ing').value = weight + ' g ' + entry.name;
    $('cnr-serv').value = 1;
  }
  $('cnr-go').addEventListener('click', function () { overrides = {}; analyze(); $('cnr-out').scrollIntoView({ behavior: 'smooth', block: 'start' }); });
  $('cnr-print').addEventListener('click', function () {
    if (!last) analyze();
    if (!last || !last.lines.length) return;
    render(last);   // checks the patient again right before the PDF
    if (!view) { profile.ask(); return; }
    var bt = $('cnr-print'), label = bt.textContent;
    if (!window.RCMPdf) { window.print(); return; }
    bt.disabled = true; bt.textContent = 'Preparing PDF…';
    RCMPdf.load(function (err) {
      try { if (err) throw err; if (profile.get() && view) exportPDF(); } catch (e) { alert('PDF export error: ' + e.message); }
      bt.disabled = false; bt.textContent = label;
    });
  });
  $('cnr-leach').addEventListener('change', function () { if (last) analyze(); });
  root.querySelectorAll('[name=cnr-sabaw]').forEach(function (x) { x.addEventListener('change', function () { if (last) analyze(); }); });
  $('cnr-ing').addEventListener('input', function () { overrides = {}; });
  root.querySelectorAll('[data-ex]').forEach(function (bt) {
    bt.addEventListener('click', function () {
      var e = EXAMPLES[bt.dataset.ex]; $('cnr-name').value = e[0]; $('cnr-serv').value = e[1]; $('cnr-ing').value = e[2];
      root.querySelectorAll('[data-ex]').forEach(function (x) { x.setAttribute('aria-pressed', x === bt ? 'true' : 'false'); });
      overrides = {}; analyze();
    });
  });
})();
