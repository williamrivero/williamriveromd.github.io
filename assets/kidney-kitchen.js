/* Kidney Kitchen: recipe pages, profile, labels and grocery list on the shared RCMNutri engine
   (assets/ckd-nutrition-core.js) and food table (assets/ckd-foods.js). Unknown values stay unknown, never 0. */
(function () {
  'use strict';
  var N = window.RCMNutri, FOODS = (window.RCM_CKD_FOODS || []).concat(window.RCM_FILIPINO_FOODS || []), D = window.RCMKitchenData || { recipes: {}, prices: {} };
  if (!N) return;
  var FOOD = {}; FOODS.forEach(function (f) { FOOD[f.id] = f; });
  // Renal shakes live in the Kitchen data (not the shared food tables): per 100 mL, from the makers' published tables.
  (D.onsSwaps || []).forEach(function (S) { FOOD[S.food] = { id: S.food, name: S.name, per100: S.per100, src: S.src, group: 'drink' }; });
  var NUTS = ['kcal', 'protein', 'fat', 'carb', 'sodium', 'potassium', 'phosphorus'];
  // Extra label rows (Dec 20 2026): USDA SR Legacy saturated fat, fiber, sugars, cholesterol (MEXT 2020 for sea grapes).
  // An ingredient with no reported value makes a range: low end counts it as 0, high end counts all of its
  // fat (saturated fat) or all of its carbohydrate (fiber, sugars). Cholesterol has no such cap, so it shows "at least".
  var XNUTS = ['satfat', 'fiber', 'sugar', 'chol'], XCAP = { satfat: 'fat', fiber: 'carb', sugar: 'carb' };
  var XOVR = { rcm3498: { chol: 0, fiber: 1.0, satfat: 0.01 } };   // patola (PhilFCT 3498): plant food, no cholesterol; fiber + sat fat from MEXT 06265 sponge gourd, raw
  var LIST_KEY = 'rcm-kitchen-list';
  // Ingredients that have their own CKD food page (EN guides; Tagalog pages link from there)
  var FOODPAGE = { ampalaya: ['ampalaya-ckd', 'Ampalaya'], bangus: ['bangus-ckd', 'Bangus'], bihon: ['bihon-ckd', 'Bihon'], galunggong: ['galunggong-ckd', 'Galunggong'],
    kangkong: ['kangkong-ckd', 'Kangkong'], labanos: ['labanos-ckd', 'Labanos'], monggo_dry: ['monggo-ckd', 'Monggo'], pandesal: ['pandesal-ckd', 'Pandesal'],
    patola: ['patola-ckd', 'Patola'], rcm3498: ['patola-ckd', 'Patola'], pechay: ['pechay-ckd', 'Pechay'], rice_ck: ['rice-ckd', 'Rice'], rice_raw: ['rice-ckd', 'Rice'],
    malagkit: ['rice-ckd', 'Rice'], sayote: ['sayote-ckd', 'Sayote'], sitaw: ['sitaw-ckd', 'Sitaw'], upo: ['upo-ckd', 'Upo'], crackers: ['skyflakes-ckd', 'Crackers'], 'rcmskyflakes-sg': ['skyflakes-ckd', 'Crackers'] };

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function r0(x) { return Math.round(x); }
  // Eggs by count beside grams. USDA SR Legacy weights for one LARGE egg without the shell: whole 50 g, white 33 g, yolk 17 g.
  // Display only: nutrient and cost math still runs on the grams.
  var EGG_G = { egg: 50, egg_white: 33, egg_yolk: 17 }, EGG_W = { egg: ['egg', 'eggs'], egg_white: ['egg white', 'egg whites'], egg_yolk: ['egg yolk', 'egg yolks'] };
  function qfrac(n) { var w = Math.floor(n + 1e-9), f = Math.round((n - w) * 4); if (f === 4) { w++; f = 0; } return (w || !f ? String(w || (f ? '' : '0')) : '') + ['', '¼', '½', '¾'][f]; }
  function eggCount(food, g) { // '2 eggs', '½ egg', 'about ¾ egg'; null when the food is not an egg
    var each = EGG_G[food]; if (!each || !(g > 0)) return null;
    var n = g / each, q = Math.round(n * 4) / 4; if (q === 0) q = 0.25;
    return (Math.abs(n - q) > 0.03 ? 'about ' : '') + qfrac(q) + ' ' + EGG_W[food][q > 1 ? 1 : 0];
  }
  function isCountOnly(h) { return !h || /^(about\s+)?[\d½¼¾⅓⅔\s\/.]+(large\s+|medium\s+)?(eggs?|egg whites?|whites?|egg yolks?|yolks?)?$/i.test(String(h).trim()); }
  function fmt(n) { return r0(n).toLocaleString('en-US'); }
  function fmtDate(d) { if (!d) return ''; var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(d); return m ? ['January','February','March','April','May','June','July','August','September','October','November','December'][+m[2] - 1] + ' ' + (+m[3]) + ', ' + m[1] : d; }
  function peso(x) { return '₱' + (Math.round(x * 100) / 100).toFixed(2); }

  // ── Profile ──
  function profile() { var s = N.loadProfile(); return s && s.p ? s.p : null; }
  var EXAMPLES = {
    nd: { stage: 'g4', weight: 60, height: 158, sex: 'F', age: 58, serumK: 5.6, serumP: 5.0, label: 'Example: CKD G4, 60 kg, potassium 5.6, phosphorus 5.0' },
    hd: { stage: 'hd', weight: 60, height: 158, sex: 'F', age: 58, serumK: 5.6, serumP: 5.8, urineOutput: 200, label: 'Example: hemodialysis, 60 kg, potassium 5.6, phosphorus 5.8, urine 200 mL/day' }
  };
  // ── Allergies, eating style, dislikes. Kept inside the shared profile (p.allergies, p.diet, p.dislikes)
  // and mirrored in rcm-kitchen-diet, because the Nutrition Calculator rewrites the profile without these keys.
  var DIET_KEY = 'rcm-kitchen-diet';
  var TAGNAME = { shellfish: 'shellfish', fish: 'fish', egg: 'egg', peanut: 'peanut', tree_nut: 'tree nuts', soy: 'soy', wheat: 'wheat (gluten)', dairy: 'milk', sesame: 'sesame', pork: 'pork', poultry: 'chicken', beef: 'beef', goat: 'goat', gelatin: 'gelatin (animal)', alcohol: 'alcohol' };
  var DIETS = { vegetarian: ['pork', 'poultry', 'beef', 'goat', 'gelatin', 'fish', 'shellfish'], vegan: ['pork', 'poultry', 'beef', 'goat', 'gelatin', 'fish', 'shellfish', 'egg', 'dairy'],
    pescatarian: ['pork', 'poultry', 'beef', 'goat', 'gelatin'], halal: ['pork', 'alcohol'], nopork: ['pork'] };
  var DIETNAME = { vegetarian: 'vegetarian', vegan: 'vegan', pescatarian: 'pescatarian', halal: 'halal', nopork: 'no pork' };
  // Pause switch for the allergy filter and allergy swaps. Turned back on by William, Dec 23 2026, after every printed and
  // suggested swap passed test_allergy_filter.cjs against every allergy combination. To pause: set true, and hide
  // .kk-swaps [data-swap="<allergen>"] in kidney-kitchen.css. "Contains" warnings show either way.
  var ALLERGY_PAUSED = false;
  var ISTL = /^\/tl\//.test(location.pathname);
  // Tagalog food names for the "Your choices" panel (the page dictionary cannot match every combination).
  var TAGTL = { shellfish: 'hipon, alimango at iba pang shellfish', fish: 'isda', egg: 'itlog', peanut: 'mani', tree_nut: 'tree nuts (kasoy, almond)', soy: 'soya', wheat: 'trigo (gluten)', dairy: 'gatas', sesame: 'linga', pork: 'baboy', poultry: 'manok', beef: 'baka', goat: 'kambing', gelatin: 'gelatin (mula sa hayop)', alcohol: 'alak' };
  function tagName(t) { return (ISTL && TAGTL[t]) || TAGNAME[t]; }
  var NO = ISTL ? 'walang ' : 'no ';
  function prefs() { return rawPrefs(); }
  function rawPrefs() {
    var p = profile() || {}, m = null;
    try { m = JSON.parse(localStorage.getItem(DIET_KEY) || 'null'); } catch (e) {}
    var has = function (o) { return o && (o.allergies || o.diet || o.dislikes || o.conditions || o.texture); };
    var src = has(p) ? p : (m || {});
    return { allergies: src.allergies || [], diet: src.diet || '', dislikes: src.dislikes || '', conditions: src.conditions || {}, texture: src.texture || 'regular' };
  }
  function savePrefs(x) {
    try { localStorage.setItem(DIET_KEY, JSON.stringify(x)); } catch (e) {}
    var s = N.loadProfile(); if (s && s.p) { ['allergies', 'diet', 'dislikes', 'conditions', 'texture'].forEach(function (k) { s.p[k] = x[k]; }); N.saveProfile(s.p); }
  }
  function words(x) { return String(x || '').toLowerCase().split(',').map(function (w) { return w.trim(); }).filter(Boolean); }
  // For one recipe: which tags conflict with the person's choices, whether the recipe has a swap for each, and disliked ingredients.
  // Every allergen and diet tag the reader excludes. A swap is offered only when it brings in none of them
  // (Dec 20 2026: the egg swap for tortang talong offered wheat flour to a reader who had selected Egg and Wheat).
  function banned(x) {
    var b = {}; (x.allergies || []).forEach(function (a) { b[a] = 1; }); (DIETS[x.diet] || []).forEach(function (t) { b[t] = 1; });
    return b;
  }
  function swapOk(r, key, b) {
    var sw = r.swaps_for || {}; if (!sw[key]) return false;
    var has = (r.swap_has || {})[key];
    if (!has) return false; // no record of what the swap contains: do not offer it
    return !has.some(function (t) { return b[t]; });
  }
  function dietCheck(r, x) {
    var tags = r.tags || [], sw = r.swaps_for || {}, out = [], seen = {}, B = banned(x);
    function pick(keys) { if (ALLERGY_PAUSED && (x.allergies || []).length) return null; for (var i = 0; i < keys.length; i++) if (keys[i] && swapOk(r, keys[i], B)) return sw[keys[i]]; return null; }
    function hit(t, why) {
      if (seen[t] || tags.indexOf(t) < 0) return; seen[t] = 1;
      var meat = /pork|poultry|beef/.test(t), swap = null;
      if (!why) swap = pick([t]);
      else if (why === 'vegetarian' || why === 'vegan') swap = meat ? pick(['vegetarian', t === 'poultry' ? 'poultry' : null]) : /fish|shellfish/.test(t) ? pick(['vegetarian', 'poultry']) : (/egg|dairy/.test(t) ? ((why === 'vegan' && pick(['vegan'])) || (B[t] && (x.allergies || []).indexOf(t) >= 0 ? null : 'Leave it out of the plate.')) : pick([t]));
      else if (why === 'pescatarian') swap = pick(['pescatarian']);
      else swap = pick([t, 'halal']);
      out.push({ tag: t, why: why, swap: swap, src: srcOf(r, t) });
    }
    (x.allergies || []).forEach(function (a) { hit(a, null); });
    (DIETS[x.diet] || []).forEach(function (t) { hit(t, x.diet); });
    var items = r.ingredients.concat(((r.plate_extra || {}).hd) || []), dis = [];
    words(x.dislikes).forEach(function (w) { items.forEach(function (i) { if (i.label && i.label.toLowerCase().indexOf(w) >= 0 && dis.indexOf(i.label) < 0) dis.push(i.label); }); });
    var tex = x.texture && x.texture !== 'regular' ? x.texture : null, texOk = tex && tex !== 'liquid' ? !!(r.texture || {})[tex] && !((r.texture_has || {})[tex] || []).some(function (t) { return B[t]; }) : false;
    if (tex) out.push({ tag: 'texture', why: tex, swap: texOk ? (r.texture || {})[tex] : null, src: [] });
    var halalNote = x.diet === 'halal' && tags.some(function (t) { return t === 'poultry' || t === 'beef' || t === 'goat' || t === 'gelatin'; });
    // allergen: the recipe as written holds something the reader is allergic to (filtered out of "fits my choices")
    var allergen = out.some(function (h) { return !h.why && h.tag !== 'texture'; });
    return { hits: out, blocked: out.some(function (h) { return !h.swap; }), allergen: allergen, dislikes: dis, halal: halalNote };
  }
  function srcOf(r, t) {
    var T = D.tags || {}, items = r.ingredients.concat(((r.plate_extra || {}).hd) || []);
    return items.filter(function (i) { return (T[i.food] || []).indexOf(t) >= 0; }).map(function (i) { return i.label.split(',')[0]; });
  }
  var TEXN = { soft: 'soft and bite-sized', minced: 'minced and moist', pureed: 'pureed', liquid: 'liquids only' };
  function hitName(h) { return h.tag === 'texture' ? (h.swap ? 'Can be made ' : 'Not suited to ') + TEXN[h.why] : (h.swap ? 'Swap needed: ' : 'Contains ') + TAGNAME[h.tag]; }
  function active(x) { return x.allergies.length || x.diet || x.dislikes || (x.texture && x.texture !== 'regular'); }
  // Condition notes per plate, from computed nutrients only. Gout uses food categories (ACR 2020), not purine numbers.
  var GOUT = ['organ', 'shellfish', 'pork', 'beef', 'alcohol'];
  // Diabetes flags (Dec 22 2026, William): shown only when Diabetes is ticked; the Kidney-fit Score is not changed.
  // Added sugar = WHO "free sugars": table sugar, brown sugar, honey, juice, and the sugar of sweetened or syrup-packed foods
  // (counted whole, because the food table does not split added from natural). Limit: 10% of this meal's energy (WHO 2015).
  // Carbohydrate: 60 g a meal (Johns Hopkins: about 45-60 g for most women, 60-75 g for most men); 30 g a snack or dessert is an RCM choice.
  var FREE_SUGAR = ['sugar', 'brown_sugar', 'honey', 'orange_juice', 'pineapple_canned', 'fruit_cocktail', 'cranberries_dried', 'ketchup', 'relish', 'biscuit_plain'];
  var CARB_MEAL = 60, CARB_SNACK = 30;
  // Diabetes works on its own (Dec 24 2026): before kidney status and weight are filled there is no saved profile, so the
  // tick is kept with the other conditions (conditions.dm). A saved profile's own answer wins.
  function hasDm(p) { return p && !p.label ? !!p.diabetes : !!rawPrefs().conditions.dm; }
  function dmCheck(r, p, plate, rice) {
    var c = compute(r, plate, rice), b = fitPlan(r, p, plate, rice).b, sug = 0;
    function add(i, g) { var f = FOOD[i.food]; if (FREE_SUGAR.indexOf(i.food) >= 0 && f && f.per100.sugar) sug += f.per100.sugar * g / 100; }
    r.ingredients.forEach(function (i) { add(i, plateGrams(r, i, plate)); });
    ((r.plate_extra || {})[c.base] || []).forEach(function (i) { add(i, i.g); });
    var snack = /^(Merienda|Dessert)/i.test(r.meal), share = b.share || 0.3;
    var kcal = b.energyLo && b.energyHi ? (b.energyLo + b.energyHi) / 2 : 2000 * share;
    var d = { snack: snack, sugar: Math.round(sug * 10) / 10, sugarMax: Math.round(kcal * 0.1 / 4 * 10) / 10, carb: Math.round(c.t.carb), carbMax: snack ? CARB_SNACK : CARB_MEAL, atLeast: c.unk.carb.length > 0 };
    d.highSugar = d.sugar > d.sugarMax; d.highCarb = d.carb > d.carbMax; d.high = d.highSugar || d.highCarb;
    d.riceCarb = rice && r.side ? Math.round(c.t.carb - compute(r, plate, false).t.carb) : 0;
    return d;
  }
  function dmNotes(d) {
    var out = [], of = d.snack ? 'snack' : 'meal', al = d.atLeast ? 'at least ' : '';
    if (d.highSugar) out.push({ cls: 'swap', txt: 'High added sugar: ' + d.sugar + ' g per plate (limit ' + d.sugarMax + ' g for this ' + of + ')' });
    if (d.highCarb) out.push({ cls: 'swap', txt: 'High carbohydrate: ' + al + d.carb + ' g per plate (limit ' + d.carbMax + ' g for this ' + of + ')' });
    else out.push({ cls: '', txt: 'Carbohydrate ' + al + d.carb + ' g per plate' });
    return out;
  }
  function dmPanel(r, p, plate, rice) {
    if (!hasDm(p)) return '';
    var d = dmCheck(r, p, plate, rice), of = d.snack ? 'snack' : 'meal';
    var bar = function (name, v, max, hi) { return '<div class="kk-bar ' + (hi ? 'caution' : 'ok') + '"><div class="t"><span>' + name + '</span><span>' + v + ' g of ' + max + ' g</span></div><div class="b"><i style="width:' + Math.min(100, r0(v / max * 100)) + '%"></i></div></div>'; };
    var h = '<div class="kk-dm"><h3>For your diabetes</h3>' + dmNotes(d).filter(function (n) { return n.cls; }).map(function (n) { return '<div class="kk-dflag swap">' + esc(n.txt) + '</div>'; }).join('') +
      (d.high ? '' : '<div class="kk-dflag ok">Within the sugar and carbohydrate limits for this ' + of + '</div>') +
      bar('Added sugar', d.sugar, d.sugarMax, d.highSugar) + bar('Carbohydrate', d.carb, d.carbMax, d.highCarb);
    if (d.highCarb && d.riceCarb >= 10) h += '<p class="kk-small">The rice gives ' + d.riceCarb + ' g of this. Half the rice brings the plate to about ' + Math.round(d.carb - d.riceCarb / 2) + ' g. If you are losing weight or eating poorly, ask your care team before you cut rice.</p>';
    if (d.highSugar) h += '<p class="kk-small">Have a smaller portion, or keep this for an occasional treat.</p>';
    return h + '<p class="kk-small">These limits do not apply when you are treating low blood sugar. If you match insulin to carbohydrate, or your care team gave you a carbohydrate goal, follow that plan.</p>' +
      '<details class="kk-small"><summary>Where these limits come from</summary><p>Added sugar: under 10% of the calories in this ' + of + ' (<a href="https://www.who.int/tools/elena/interventions/free-sugars-adults-ncds" target="_blank" rel="noopener">WHO limit on free sugars</a>, written for the general public). Fruit canned in syrup is counted in full. Small amounts in bread and bottled sauces are not counted.</p>' +
      '<p>Carbohydrate: 60 g at a meal (<a href="https://www.hopkinsmedicine.org/health/wellness-and-prevention/carbs-count-when-managing-diabetes" target="_blank" rel="noopener">Johns Hopkins</a> suggests about 45 to 60 g for most women and 60 to 75 g for most men). The 30 g limit for snacks and desserts is our own choice. My Kidney-fit Score does not include these limits.</p></details></div>';
  }
  function condNotes(r, x, p) {
    var C = x.conditions || {}, plate = plateFor(p), c = compute(r, plate, true), t = c.t, out = [];
    var al = function (n) { return c.unk[n].length ? 'at least ' : ''; };
    if (C.htn || C.hf) out.push({ k: 'na', cls: '', txt: 'Sodium ' + al('sodium') + fmt(t.sodium) + ' mg per plate' });
    if (C.hf) out.push({ cls: '', txt: 'Fluid served ' + fmt(c.fluid) + ' mL' });
    if (hasDm(p)) { var sv = selectedServing(r, p, PLATE); out = out.concat(dmNotes(dmCheck(r, p, sv.plate, sv.rice))); }
    if (C.pew) out.push({ cls: '', txt: fmt(t.kcal) + ' kcal and ' + fmt(t.protein) + ' g protein per plate' });
    if (C.gout) { var g = (r.tags || []).filter(function (tg) { return GOUT.indexOf(tg) >= 0; }); out.push(g.length ? { cls: 'swap', txt: 'Gout: has ' + g.map(function (tg) { return TAGNAME[tg] || tg; }).join(', ') + ', foods to limit' } : { cls: 'ok', txt: 'Gout: no organ meat, shellfish, red meat or alcohol' }); }
    if (C.stones) out.push({ cls: '', txt: 'Oxalate: not known for this recipe' });
    return { notes: out, sodium: t.sodium };
  }
  function dietBadge(r, x, p) {
    var cn = condNotes(r, x, p), red = (r.tags || []).filter(function (t) { return t === 'pork' || t === 'beef'; });
    if (red.length) { var cc = compute(r, plateFor(p), true); cn.notes.unshift({ cls: 'swap', txt: 'Occasional: ' + red.map(function (t) { return TAGNAME[t]; }).join(', ') + ' (red meat). Phosphorus ' + (cc.unk.phosphorus.length ? 'at least ' : '') + fmt(cc.t.phosphorus) + ' mg per plate' }); }
    var extra = cn.notes.map(function (n) { return '<div class="kk-dflag ' + (n.cls || 'info') + '">' + esc(n.txt) + '</div>'; }).join('');
    if (!active(x)) return extra;
    var c = dietCheck(r, x), bits = [];
    c.hits.forEach(function (h) { bits.push(hitName(h)); });
    if (c.dislikes.length) bits.push('Has ' + c.dislikes.map(function (d) { return d.split(',')[0]; }).join(', '));
    if (!bits.length) return '<div class="kk-dflag ok">Fits your food choices' + (c.halal ? ' (use halal meat)' : '') + '</div>' + extra;
    return '<div class="kk-dflag ' + (c.blocked ? 'no' : 'swap') + '">' + esc(bits.join(' · ')) + '</div>' + extra;
  }
  // Printed swap rows (allergy and diet swaps, kidney swaps, English and Tagalog) carry data-has: the allergens and diet
  // foods the swap brings in (build_kitchen.py, allergen_scan.py). Hide a row that holds anything this reader avoids.
  var AL9 = ['shellfish', 'fish', 'egg', 'peanut', 'tree_nut', 'soy', 'wheat', 'dairy', 'sesame'];
  function guardSwaps(root, x) {
    var B = banned(x), al = (x.allergies || []).length;
    $$('.kk-swapnote', root).forEach(function (n) { n.remove(); });
    $$('.kk-swaps', root).forEach(function (box) {
      var n = 0;
      $$('[data-has]', box).forEach(function (el) {
        var k = el.getAttribute('data-swap'), bad = el.getAttribute('data-has').split(' ').some(function (t) { return t && B[t]; });
        if (ALLERGY_PAUSED && k && (al || AL9.indexOf(k) >= 0)) { el.hidden = true; return; }
        el.hidden = bad; if (bad) n++;
      });
      if (n) box.insertAdjacentHTML('afterend', '<p class="kk-small kk-swapnote">' + (ISTL ? 'May pamalit na hindi ipinakita dahil may sangkap itong iniiwasan ninyo.' : 'Swaps that contain a food you avoid are not shown.') + '</p>');
    });
    if (ALLERGY_PAUSED) {
      var d = $('#kk-diet', root);
      if (d && !$('.kk-allergy-paused', d)) d.insertAdjacentHTML('beforeend', '<p class="kk-dflag swap kk-allergy-paused">' + (ISTL ?
        '<b>Pansamantalang nakahinto ang mga pamalit para sa allergy.</b> Sinusuri namin muli ang bawat pamalit laban sa lahat ng allergy. Nasa itaas pa rin ang listahan ng allergen ng resipeng ito. Kung may allergy kayo sa pagkain, basahin ang label ng bawat pakete at magtanong sa inyong doktor o dietitian bago magluto.' :
        '<b>Allergy swaps are paused.</b> We are rechecking every swap against every allergy. The Contains line above still lists the allergens in this recipe. If you have a food allergy, check every package label and ask your doctor or dietitian before cooking it.') + '</p>');
    }
  }
  function dietPanel(r, x) {
    var c = dietCheck(r, x), sw = r.swaps_for || {};
    if (!active(x)) return null;
    var h = '<div class="kk-dpanel"><p><b>Your choices:</b> ' + esc([].concat(x.allergies.map(function (a) { return NO + tagName(a); }), x.diet ? [DIETNAME[x.diet]] : [], words(x.dislikes).map(function (w) { return NO + w; }), x.texture && x.texture !== 'regular' ? [TEXN[x.texture]] : []).join(', ')) + '.</p>';
    if (!c.hits.length && !c.dislikes.length) h += '<p class="kk-dflag ok">This recipe fits your food choices as written' + (c.halal ? '. Use halal-certified meat.' : '.') + '</p>';
    c.hits.forEach(function (x2) {
      if (x2.tag === 'texture') { h += '<div class="kk-dflag ' + (x2.swap ? 'swap' : 'no') + '"><b>' + esc(hitName(x2)) + '.</b> ' + (x2.swap ? esc(x2.swap) : 'Choose another recipe.') + '</div>'; return; }
      h += '<div class="kk-dflag ' + (x2.swap ? 'swap' : 'no') + '"><b>' + esc(tagName(x2.tag).charAt(0).toUpperCase() + tagName(x2.tag).slice(1)) + (ISTL ? ':</b> ' : '</b> in ') + esc(x2.src.join(', ') || (ISTL ? 'resipeng ito' : 'this recipe')) + '. ' + (x2.swap ? esc(x2.swap) : ISTL ? 'Wala pang nasubok na pamalit; pumili ng ibang resipe.' : 'No tested swap yet; choose another recipe.') + '</div>';
    });
    if (c.dislikes.length) h += '<div class="kk-dflag swap">You said you do not eat: ' + esc(c.dislikes.join('; ')) + '. Leave it out or swap it; the label above still counts it.</div>';
    return h + '<p class="kk-small">Swaps change the Nutrition Facts label. Recipes cannot rule out cross-contact; check every package label.</p></div>';
  }

  var PLATE = null; // landing-page choice: 'nd' or 'hd' overrides the profile
  function plateFor(p) { if (PLATE) return PLATE; return ownPlate(p); }
  function ownPlate(p) { if (!p) return 'nd'; var s = N.stageKey(p.stage); return s === 'hd' || s === 'pd' ? 'hd' : (s && s !== 'none' && s !== 'tx') ? 'nd' : 'family'; }

  // ── Nutrients per plate ──
  var MINE = {}; // slug -> { base: 'nd'|'hd'|'family', f: factor } for the "My targets" plate
  function baseOf(r, plate) { return plate === 'mine' && MINE[r.slug] ? MINE[r.slug].base : plate; }
  function plateGrams(r, i, plate) {
    if (!i.plate) return i.g / r.servings;
    if (plate === 'mine' && MINE[r.slug]) return Math.round(i.plate[MINE[r.slug].base] * MINE[r.slug].f / 5) * 5;
    return i.plate[plate === 'family' ? 'family' : plate];
  }
  // Size the protein foods so one plate meets the protein for one meal (using its allocation) from the profile:
  // dialysis = the per-meal minimum, before dialysis = 90% of the per-meal ceiling. Kept between half and 1.6 times the set plate.
  function fitMine(r, p, rice) {
    if (!p || !r.ingredients.some(function (i) { return i.plate; })) { delete MINE[r.slug]; return null; }
    var base = ownPlate(p), plan = fitPlan(r, p, base, rice), t = plan.t, b = plan.b, dial = t.stage === 'hd' || t.stage === 'pd';
    var goal = dial ? b.proteinLo : (b.proteinHi ? b.proteinHi * 0.9 : null); if (!goal) { delete MINE[r.slug]; return null; }
    MINE[r.slug] = { base: base, f: 1 };
    var all = compute(r, 'mine', rice).t.protein;
    var protOnly = r.ingredients.filter(function (i) { return i.plate; }).reduce(function (a, i) { var f = FOOD[i.food]; return a + (f && f.per100.protein ? f.per100.protein * i.plate[base] / 100 : 0); }, 0);
    if (!protOnly) { delete MINE[r.slug]; return null; }
    var f = (goal - (all - protOnly)) / protOnly; f = Math.max(0.5, Math.min(1.6, f));
    MINE[r.slug] = { base: base, f: f, goal: goal, dial: dial };
    return MINE[r.slug];
  }
  // Rice swaps (Dec 20 2026): rice === true is the recipe's own rice; a swap key ('brown', 'adlai', ...) replaces it.
  // Cooked swaps use the same weight as the rice; dry grains use the dry weight of rice in that cup (raw_per_cooked).
  var SWAP_KEY = 'rcm-kitchen-riceswap';
  function swapOf(r, rice) {
    var S = (D.riceSwaps || []).filter(function (x) { return x.key === rice; })[0];
    if (!S || S.key === 'white' || !FOOD[S.food]) return { food: r.side.food, g: r.side.g, label: r.side.label, key: 'white', name: 'white rice' };
    // A mix-in (chia) keeps the white rice and adds a measured amount of a second food.
    if (S.basis === 'mix') return { food: r.side.food, g: r.side.g, extra: { food: S.food, g: S.add_g, label: S.buy }, label: S.name + ' (' + r.side.g + ' g cooked + ' + S.add_g + ' g chia)', key: S.key, name: S.name.toLowerCase(), S: S, step: '1 cup cooked white rice with 1 tbsp soaked chia' };
    var g = S.basis === 'dry' ? Math.round(r.side.g * (r.side.raw_per_cooked || 0.3562)) : r.side.g;
    return { food: S.food, g: g, label: S.name.charAt(0) + S.name.slice(1) + (S.basis === 'dry' ? ' (' + g + ' g dry)' : ' (' + g + ' g cooked)'), key: S.key, name: S.name.toLowerCase(), S: S,
      step: S.basis === 'dry' ? S.name.toLowerCase().replace(/ \(.*\)$/, '') + ' cooked from ' + g + ' g dry' : '1 cup cooked ' + S.name.toLowerCase().replace(/ \(.*\)$/, '') };
  }
  // Renal shake swap (Dec 20 2026). Off by default; the type follows the plate (dialysis plate: dialysis type;
  // pre-dialysis plate: not-on-dialysis type; family plate: none). The shake replaces the milk volume for volume, and
  // r.ons.water mL of cooking water is held back, so the dish keeps the same liquid and the same fluid count.
  var ONS_KEY = 'rcm-kitchen-ons', ONSR = {};
  function onsOf(key) { return (D.onsSwaps || []).filter(function (S) { return S.key === key; })[0] || null; }
  function onsRecipe(r, key) {
    var S = onsOf(key), o = r.ons; if (!S || !o) return r;
    var id = r.slug + '|' + key; if (ONSR[id]) return ONSR[id];
    var left = {}; (o.repl || []).forEach(function (x) { left[x[0]] = (left[x[0]] || 0) + x[1]; });
    var water = o.water || 0, ings = [];
    r.ingredients.forEach(function (i) {
      if (!i.plate && left[i.food] > 0) { var take = Math.min(left[i.food], i.g); left[i.food] -= take; if (i.g - take > 1) ings.push(Object.assign({}, i, { g: i.g - take })); return; }
      if (water > 0 && i.food === 'water' && !i.plate && i.g > water) { ings.push(Object.assign({}, i, { g: i.g - water, label: i.label + ' (' + water + ' mL less, for the shake)' })); water = 0; return; }
      ings.push(i);
    });
    ings.push({ food: S.food, g: o.ml, ml: true, ons: S.key, label: S.label + (o.ml >= 237 ? ', 1 pack (237 mL)' : ', ' + o.ml + ' mL'), buy_label: S.buy, section: 'Bigas at pantry', per_piece: 237,
      price_note: 'the renal shake is priced from ' + (D.onsPriceSrc || 'a pharmacy listing'), household: '' });
    return (ONSR[id] = Object.assign({}, r, { ingredients: ings, onsKey: S.key }));
  }
  // Porridge base (Dec 22 2026, William: lugaw and arroz caldo with rolled oats, or half and half). The same dry weight of oats replaces all or half of the rice.
  var BASE_KEY = 'rcm-kitchen-porridge', BASER = {};
  function baseRecipe(r, key) {
    var o = r.porridge && r.porridge.opts[key], id = r.slug + ':' + key; if (!o) return r;
    if (BASER[id]) return BASER[id];
    return (BASER[id] = Object.assign({}, r, { baseKey: key, ingredients: r.ingredients.reduce(function (a, i) {
      return a.concat(i.food === r.porridge.from ? o.ings : i.food === 'water' ? [Object.assign({}, i, { g: o.water, household: o.water_h })] : [i]); }, []) }));
  }
  function onsPlateKey(r, plate) { var b = baseOf(r, plate); return b === 'hd' ? 'hd' : b === 'nd' ? 'nd' : null; }
  function onsBlock(x) {
    // Why the shake cannot be offered to this reader (allergy, diet), or null.
    var B = banned(x), hit = ['dairy', 'soy'].filter(function (t) { return B[t]; });
    if (hit.length) return 'Not for you: both renal shakes contain ' + hit.map(function (t) { return TAGNAME[t]; }).join(' and ') + '.';
    if (x.diet === 'halal') return 'Off for a halal diet: we could not confirm a halal mark on these packs.';
    return null;
  }
  function curSwap() { try { return localStorage.getItem(SWAP_KEY) || 'white'; } catch (e) { return 'white'; } }
  function compute(r, plate, rice) {
    var t = {}, unk = {}, items = [];
    var hi = {};
    NUTS.concat(XNUTS).forEach(function (n) { t[n] = 0; unk[n] = []; hi[n] = 0; });
    function add(fid, g, name) {
      var f = FOOD[fid]; if (!f) { NUTS.concat(XNUTS).forEach(function (n) { unk[n].push(name); hi[n] = Infinity; }); return; }
      items.push({ f: f, g: g });
      NUTS.forEach(function (n) { var v = f.per100[n]; if (v === null || v === undefined) unk[n].push(name); else t[n] += v * g / 100; });
      XNUTS.forEach(function (n) {
        var v = f.per100[n]; if ((v === null || v === undefined) && XOVR[fid]) v = XOVR[fid][n];
        if (v !== null && v !== undefined) { t[n] += v * g / 100; hi[n] += v * g / 100; return; }
        unk[n].push(name);
        var cap = XCAP[n] ? f.per100[XCAP[n]] : null;
        hi[n] += (cap === null || cap === undefined) ? Infinity : cap * g / 100;
      });
    }
    r.ingredients.forEach(function (i) { add(i.food, plateGrams(r, i, plate), i.label); });
    ((r.plate_extra || {})[baseOf(r, plate)] || []).forEach(function (i) { add(i.food, i.g, i.label); });
    if (rice && r.side) { var sw = swapOf(r, rice); add(sw.food, sw.g, sw.label); if (sw.extra) add(sw.extra.food, sw.extra.g, sw.extra.label); }
    var grams = items.reduce(function (a, x) { return a + (x.f.liquid ? 0 : x.g); }, 0);
    var fluid = (r.fluid && r.fluid[baseOf(r, plate)]) || 0;
    var xs = items.filter(function (x, i) { return (x.f.xsrc || XOVR[x.f.id]) && items.findIndex(function (y) { return y.f === x.f; }) === i; })
      .map(function (x) { return x.f.xsrc ? x.f.name + ': ' + x.f.xsrc : 'patola: MEXT 06265 sponge gourd, raw (fiber, saturated fat)'; });
    var mx = items.filter(function (x, i) { return x.f.id !== 'lato' && /MEXT/.test(x.f.src || '') && items.findIndex(function (y) { return y.f === x.f; }) === i; }).map(function (x) { return x.f.name; });
    return { base:baseOf(r, plate), t: t, unk: unk, hi: hi, xs: xs, mx: mx, grams: grams, fluid: fluid };
  }

  // ── Nutrition Facts (Panel A) ──
  // Label format: Philippines (FDA PH Circular 2023-009, % REI/RNI from PDRI 2015) or International (US FDA 2016 format, % Daily Value).
  // US DVs for fat (78 g), saturated fat (20 g), cholesterol (300 mg), carbohydrate (275 g) and fiber (28 g) are from 21 CFR 101.9(c), 2016 rule; the rest come from the shared LABEL_REFS.dv.
  var NF_KEY = 'rcm-kitchen-labelfmt', NFMT = 'ph';
  try { NFMT = localStorage.getItem(NF_KEY) === 'intl' ? 'intl' : 'ph'; } catch (e) {}
  var DV16 = { kcal: 2000, protein: 50, sodium: 2300, potassium: 4700, phosphorus: 1250, fat: 78, carb: 275, satfat: 20, chol: 300, fiber: 28 };
  for (var dk in N.LABEL_REFS.dv.values) DV16[dk] = N.LABEL_REFS.dv.values[dk];
  var REF = N.LABEL_REFS.pdri;
  function setFmt(f) { NFMT = f; REF = f === 'intl' ? { values: DV16 } : N.LABEL_REFS.pdri; try { localStorage.setItem(NF_KEY, f); } catch (e) {} }
  setFmt(NFMT);
  function nfRow(lab, n, unit, c, cls, refKey) {
    var known = c.unk[n].length === 0, v = c.t[n];
    var amt = known ? (unit === 'mg' ? fmt(v) : (v < 10 ? (Math.round(v * 10) / 10) : fmt(v))) + ' ' + unit
      : (v > 0 ? 'at least ' + (unit === 'mg' ? fmt(v) : r0(v)) + ' ' + unit + '*' : 'not known*');
    var pct = refKey && known && REF.values[refKey] ? r0(v / REF.values[refKey] * 100) + '%' : '';
    return '<div class="r' + (cls ? ' ' + cls : '') + '"><span><b>' + lab + '</b> ' + amt + '</span><span class="pct">' + pct + '</span></div>';
  }
  function xAmt(v, unit) { return unit === 'mg' ? fmt(v) : (v < 10 ? String(Math.round(v * 10) / 10) : fmt(v)); }
  function nfXRow(lab, n, unit, c, refKey) {
    var lo = c.t[n], hi = c.hi[n], amt, exact = !c.unk[n].length;
    if (exact) amt = xAmt(lo, unit) + ' ' + unit;
    else if (hi === Infinity) amt = lo > 0 ? 'at least ' + xAmt(lo, unit) + ' ' + unit + '*' : 'not known*';
    else if (xAmt(lo, unit) === xAmt(hi, unit)) { amt = xAmt(lo, unit) + ' ' + unit; exact = true; }
    else amt = xAmt(lo, unit) + ' to ' + xAmt(hi, unit) + ' ' + unit + '*';
    var pct = refKey && exact && REF.values[refKey] ? r0(lo / REF.values[refKey] * 100) + '%' : '';
    return '<div class="r sub"><span>' + lab + ' ' + amt + '</span><span class="pct">' + pct + '</span></div>';
  }
  function xNote(c) {
    var names = { satfat: 'saturated fat', fiber: 'fiber', sugar: 'sugars', chol: 'cholesterol' }, parts = [];
    XNUTS.forEach(function (n) {
      if (!c.unk[n].length) return;
      if (c.hi[n] !== Infinity && xAmt(c.t[n], n === 'chol' ? 'mg' : 'g') === xAmt(c.hi[n], n === 'chol' ? 'mg' : 'g')) return;
      parts.push(names[n] + ' (' + c.unk[n].filter(function (x, i, a) { return a.indexOf(x) === i; }).join(', ') + ')');
    });
    var pre = c.xs && c.xs.length ? ' Where USDA leaves saturated fat, fiber or sugars blank, the value comes from the source named here: ' + esc(c.xs.join('; ')) + '.' : '';
    if (c.mx && c.mx.length) pre += ' All values for ' + esc(c.mx.join(', ')) + ' come from the Japan food tables (MEXT 2020).';
    return pre + (parts.length ? ' *No reported value for ' + esc(parts.join('; ')) + ': the range counts each of these from zero up to all of its fat (saturated fat) or all of its carbohydrate (fiber, sugars).' : '');
  }
  function nfPanel(r, c, plate, rice) {
    var pl = { nd: 'pre-dialysis plate', hd: 'dialysis plate', family: 'family plate', mine: 'plate sized to my targets' }[plate];
    var missing = [], intl = NFMT === 'intl';
    NUTS.forEach(function (n) { c.unk[n].forEach(function (x) { if (missing.indexOf(x) < 0) missing.push(x); }); });
    var unkRow = function (lab) { return '<div class="r sub"><span>' + lab + ' <span class="unk">not in our food table yet</span></span><span></span></div>'; };
    var tog = '<div class="kk-nftog kk-noprint" role="group" aria-label="Label format"><button type="button" data-nffmt="ph" aria-pressed="' + !intl + '">Philippines</button><button type="button" data-nffmt="intl" aria-pressed="' + intl + '">International</button></div>';
    var head = '<h3>Nutrition Facts</h3>' +
      '<div style="font-size:13px">1 ' + pl + (rice ? (rice === true || rice === 'white' || !r.side ? ' with 1 cup rice' : ' with ' + esc(swapOf(r, rice).label.replace(/^[A-Z][a-z]/, function (m) { return m.toLowerCase(); }))) : ', dish only') + ' · recipe makes ' + r.servings + ' plates</div>' +
      '<div class="r thick"><span><b>Serving size</b></span><span><b>about ' + r0(c.grams / 5) * 5 + ' g</b> food' + (c.fluid ? ' + ' + c.fluid + ' mL broth/sauce' : '') + '</span></div>';
    var cal = intl ? '<div class="cal"><span>Calories</span><span>' + (c.unk.kcal.length ? 'at least ' : '') + fmt(c.t.kcal) + '</span></div>'
      : '<div class="cal"><span>Energy</span><span>' + (c.unk.kcal.length ? 'at least ' : '') + fmt(c.t.kcal) + ' kcal</span></div>';
    var rows = intl
      ? '<div class="r med" style="justify-content:flex-end;font-size:11.5px"><b>% Daily Value*</b></div>' +
        nfRow('Total fat', 'fat', 'g', c, '', 'fat') + nfXRow('Saturated fat', 'satfat', 'g', c, 'satfat') + unkRow('Trans fat') + nfXRow('<b>Cholesterol</b>', 'chol', 'mg', c, 'chol').replace('r sub', 'r') +
        nfRow('Sodium', 'sodium', 'mg', c, '', 'sodium') +
        nfRow('Total carbohydrate', 'carb', 'g', c, '', 'carb') + nfXRow('Dietary fiber', 'fiber', 'g', c, 'fiber') + nfXRow('Total sugars', 'sugar', 'g', c) +
        nfRow('Protein', 'protein', 'g', c, 'thick', 'protein') +
        nfRow('Potassium', 'potassium', 'mg', c, '', 'potassium') +
        nfRow('Phosphorus', 'phosphorus', 'mg', c, '', 'phosphorus')
      : '<div class="r med" style="justify-content:flex-end;font-size:11.5px"><b>% REI/RNI*</b></div>' +
        nfRow('Total fat', 'fat', 'g', c) + nfXRow('Saturated fat', 'satfat', 'g', c) +
        nfRow('Total carbohydrate', 'carb', 'g', c) + nfXRow('Dietary fiber', 'fiber', 'g', c) + nfXRow('Sugars', 'sugar', 'g', c) +
        nfRow('Protein', 'protein', 'g', c, '', 'protein') +
        nfRow('Sodium', 'sodium', 'mg', c, 'thick', 'sodium') +
        nfRow('Potassium', 'potassium', 'mg', c, '', 'potassium') +
        nfRow('Phosphorus', 'phosphorus', 'mg', c, '', 'phosphorus');
    var refTxt = intl
      ? '*The % Daily Value (DV) tells you how much a nutrient in one serving adds to a daily diet; 2,000 calories a day is used for general advice (US FDA format, 2016 rule: fat 78 g, saturated fat 20 g, cholesterol 300 mg, carbohydrate 275 g, fiber 28 g, protein 50 g, sodium 2,300 mg, potassium 4,700 mg, phosphorus 1,250 mg). These DVs are for healthy adults, not kidney limits: use the For your kidneys panel for that.'
      : '*Percent of the Philippine Recommended Energy and Nutrient Intakes (PDRI 2015, men 19–29 years: 2,530 kcal, protein 71 g, sodium 2,000 mg, potassium 2,000 mg, phosphorus 700 mg), the reference on Philippine food labels (FDA Circular 2023-009).';
    return '<div class="kk-nf" role="region" aria-label="Nutrition Facts">' + tog + head + cal + rows +
      '<div class="r"><span><b>Fluid served</b> ' + (c.fluid || 0) + ' mL</span><span></span></div>' +
      '<div class="foot">' + refTxt + ' Computed from USDA FoodData Central SR Legacy values (DOST-FNRI PhilFCT values for patola and pako, Japan MEXT 2020 for sea grapes) for the raw ingredients; cooking losses are not counted' + (r.ingredients.some(function (i) { return i.food === 'potato_leached'; }) ? ', except that the leached potato counts half its raw potassium' : '') + '. Trans fat is not in the site\'s food table yet, so it is shown as not known rather than guessed.' + xNote(c) +
      (missing.length ? ' *Not known for: ' + esc(missing.join(', ')) + '.' : '') + (r.ingredients.some(function (i) { return i.proxy; }) ? ' ' + esc(r.ingredients.filter(function (i) { return i.proxy; }).map(function (i) { return i.proxy.replace(/\.$/, ''); }).join('. ')) + '.' : '') + '</div></div>';
  }

  // ── For your kidneys (Panel B) ──
  function kidPanel(r, c, p, plate, rice) {
    var ex = !p, prof = p || EXAMPLES[plate === 'hd' ? 'hd' : 'nd'];
    var plan = fitPlan(r, p, plate, rice), t = plan.t, b = plan.b;
    var dial = t.stage === 'hd' || t.stage === 'pd';
    var rows = [
      ['Potassium', c.t.potassium, c.unk.potassium.length, b.potassium, 'mg', t.potassium.src],
      ['Phosphorus', c.t.phosphorus, c.unk.phosphorus.length, b.phosphorus, 'mg', t.phosphorus.src],
      ['Sodium', c.t.sodium, c.unk.sodium.length, b.sodium, 'mg', t.sodium.src],
      ['Protein', c.t.protein, c.unk.protein.length, dial ? b.proteinLo : b.proteinHi, 'g', dial ? 'Dialysis: at least this much per meal (' + t.protein.src + ')' : t.protein.src, dial],
      ['Fluid', c.fluid, 0, b.fluid, 'mL', t.fluid.src]
    ];
    var html = rows.map(function (row) {
      var v = row[1], unknown = row[2] > 0, bud = row[3], isMin = row[6];
      var rt = unknown ? { level: 'unknown', pct: null } : N.rate(v, bud, isMin);
      var lv = rt.level === 'low' ? 'caution' : rt.level;
      var pct = rt.pct === null ? null : Math.min(rt.pct, 100);
      var right = unknown ? 'at least ' + fmt(v) + ' ' + row[4] : fmt(v) + ' ' + row[4] + (bud ? ' of ' + fmt(bud) + (isMin ? ' goal' : '') : '');
      return '<div class="kk-bar ' + lv + '"><div class="t"><span>' + row[0] + '</span><span>' + right + (rt.pct !== null ? ' · ' + r0(rt.pct) + '%' : '') + '</span></div>' +
        '<div class="b"><i style="width:' + (pct === null ? 0 : pct) + '%"></i></div>' + (bud ? '' : '<div class="s">' + (row[0] === 'Fluid' && !dial ? 'No routine fluid limit before dialysis' : 'No limit set for this nutrient at these lab values') + '</div>') + '</div>';
    }).join('');
    var badge = fitView(r, c, plan, p, true);
    return '<div class="kk-kid" aria-live="polite"><h3>For your kidneys</h3><div class="who">' + (ex ? esc(prof.label) + '. <a href="/kidney-kitchen/#profile">Add your own profile</a> to see your limits.' : 'Your profile: ' + esc(t.stageLabel) + ', ' + (t.weightBasis.kg || '?') + ' kg' + (/^Adjusted/.test(t.weightBasis.note || '') ? ' adjusted body weight (from ' + N.weightKg(prof.weight) + ' kg, BMI ' + t.weightBasis.bmi.toFixed(1) + ')' : '') + '. Bars are this plate against one meal (' + plan.share + '% of your day).') + '</div>' +
      badge + html + dmPanel(r, p, plate, rice) + '<div class="s kk-small" style="margin-top:6px">Targets from KDOQI 2020 and KDIGO 2024 as used by the <a href="/guides/calc-ckd-nutrition-rx">Nutrition Calculator</a>. Education, not a prescription: check with your care team.</div></div>';
  }
  // "Told I have high phosphorus" (Kitchen condition hp) counts like a high serum P: the shared targets only restrict
  // phosphorus when the entered serum P is above 4.5 mg/dL, which left a ticked box with no limit to grade against.
  function hpTargets(t, p) {
    var C = p && !p.label ? (p.conditions || rawPrefs().conditions || {}) : {};
    if (!C.hp || !t || (t.phosphorus && t.phosphorus.restrict)) return t;
    var ph = p.serumP != null && String(p.serumP).trim() !== '' ? N.phosMgdl(p.serumP, p.serumPUnit) : null;
    t.phosphorus = { max: 1000, restrict: true, told: true, unit: 'mg/day',
      src: 'Told you have high phosphorus: 800–1,000 mg/day starting point; avoid phosphate additives' +
        (ph != null ? '. Your entered phosphorus, ' + ph + ' mg/dL, is in range: ask your care team if you still need this limit' : '') };
    return t;
  }
  function kTargets(p) { return hpTargets(N.targets(p), p); }
  // My Kidney-fit Score v1. Local educational heuristic, independent of target generation.
  function fitPlan(r, p, plate, rice) {
    var snack = /^(Merienda|Dessert)/i.test(r.meal);
    var partial = snack || /^Side/i.test(r.meal) || (r.side && !rice);
    var share = snack ? .15 : /^Breakfast/i.test(r.meal) ? .25 : .30;
    var t = kTargets(p || EXAMPLES[plate === 'hd' ? 'hd' : 'nd']);
    var b = N.mealBudget(t, share);
    var mid = Math.round((b.energyLo + b.energyHi) / (2 * share)) * share;
    if (p && p.activity === 'active') b.energyLo = mid;
    if (p && p.activity === 'sedentary') b.energyHi = mid;
    return { t:t, b:b, partial:!!partial, share:Math.round(100 * share) };
  }

  function gradePlate(r, c, plan, x) {
    var t = plan.t, b = plan.b, dial = t.stage === 'hd' || t.stage === 'pd';
    var w = t.stage === 'hd' ? [20,25,20,15,10,10] :
      t.stage === 'pd' ? [20,25,15,15,15,10] : [25,25,15,15,15,5];
    var rows = [], missing = [], total = 0, points = 0, cap = 0, cause = [];
    var conflict = dietCheck(r, x).hits.some(function (h) { return !h.why; });
    if (conflict) return { error:'Allergy conflict · check ingredients' };
    if (x.texture && x.texture !== 'regular') return { error:'Review texture requirements first' };
    if (!(b.proteinHi > 0 && b.energyLo > 0 && b.sodium > 0)) return { error:'Complete your kidney profile' };
    if (x.conditions && x.conditions.hp && !b.phosphorus) missing.push('phosphorus target');
    function add(key, name, unit, weight, lo, hi) {
      if (!lo && !hi) return;
      var v = key === 'fluid' ? c.fluid : c.t[key];
      if (v == null || !Number.isFinite(v) || (c.unk[key] || []).length ||
          (key === 'fluid' && (!r.fluid || r.fluid[c.base] == null))) {
        missing.push(name); return;
      }
      var ratio = hi ? Math.round(v / hi * 1e10) / 1e10 : 0;
      var score = lo && v < lo ? 100 * v / lo : Math.max(0, 100 * (2 - Math.max(1, ratio)));
      var limit = ratio > 2 ? 4 : ratio > 1.5 ? 3 : ratio > 1.25 ? 2 : ratio > 1 ? 1 : 0;
      if (limit > cap) { cap = limit; cause = []; }
      if (limit && limit === cap) cause.push(name);
      total += weight; points += weight * score;
      rows.push({ name:name, unit:unit, v:v, lo:lo, hi:hi, weight:weight, score:score });
    }
    add('sodium','Sodium','mg',w[0],0,b.sodium);
    add('protein','Protein','g',w[1],plan.partial ? 0 : b.proteinLo,dial ? 0 : b.proteinHi);
    add('potassium','Potassium','mg',w[2],0,b.potassium);
    add('phosphorus','Phosphorus','mg',w[3],0,b.phosphorus);
    if (!plan.partial) add('kcal','Energy','kcal',w[4],b.energyLo,b.energyHi);
    add('fluid','Fluid','mL',w[5],0,b.fluid);
    if (missing.length) return { error:'Incomplete · check ' + missing.join(', ') };
    var raw = points / total;
    var band = raw >= 90 ? 0 : raw >= 80 ? 1 : raw >= 70 ? 2 : raw >= 60 ? 3 : 4;
    return { rows:rows, total:total, raw:raw, cap:cap, cause:cause, band:Math.max(cap, band) };
  }

  function fitView(r, c, plan, p, detail) {
    var g = gradePlate(r, c, plan, prefs()), letters = 'ABCDE';
    var cls = g.error ? 'unknown' : ['ok','ok','caution','high','high'][g.band];
    var label = 'My Kidney-fit Score';
    if (g.error) return '<span class="kk-fit unknown"><strong>' + label + ': ' + esc(g.error) + '</strong></span>';
    var qualifier = plan.partial ? ' partial meal' : '';
    var badge = '<span class="kk-fit ' + cls + ' mkf" role="img" aria-label="' + label + ' grade ' + letters[g.band] + qualifier + '">' +
      '<span class="mkf-title">' + label + ':' + qualifier + '</span><span class="mkf-track" aria-hidden="true">' +
      letters.split('').map(function (letter, i) {
        return '<span' + (i === g.band ? ' class="is-grade"' : '') + '>' + letter + '</span>';
      }).join('') + '</span></span>';
    if (!p) badge += '<div class="kk-small mkf-sample">Based on a sample profile. Complete your kidney profile to personalize your score.</div>';
    var note = g.cap ? g.cause.join(' and ') + ' above budget · grade capped at ' + letters[g.cap] :
      plan.partial ? 'Within upper limits' : ['Excellent fit','Good fit','Consider adjustments','Review portions','Poor fit'][g.band];
    badge += '<div class="kk-small">' + note + (plan.partial ? '. Calories and minimum protein aren’t graded.' : '') + '</div>';
    if (!detail) return badge;
    function num(n) { return String(+n.toFixed(2)); }
    return badge + '<details data-fit-math style="margin-block:12px"><summary style="cursor:pointer"><b>How this grade is calculated</b></summary>' +
      '<p>Each target uses ' + plan.share + '% of the daily estimate. ' +
      (plan.partial ? 'This snack, side or dish without rice is checked against upper limits only. A high grade does not mean a complete meal.' : 'Protein and energy also count toward meeting your needs.') +
      ' Nutrients without a target are excluded.</p>' +
      g.rows.map(function (a) {
        var target = a.lo && a.hi ? (a.lo === a.hi ? num(a.lo) : num(a.lo) + '–' + num(a.hi)) :
          a.lo ? 'at least ' + num(a.lo) : 'up to ' + num(a.hi);
        return '<div style="padding-block:8px;border-bottom:1px solid currentColor"><b>' + a.name + '</b> · ' +
          num(a.v) + ' ' + a.unit + ' / ' + target + ' ' + a.unit +
          '<br>' + num(a.score) + ' points × ' + a.weight + '/' + g.total + ' weight = <b>' +
          num(a.score * a.weight / g.total) + '</b></div>';
      }).join('') +
      '<p><b>Weighted total ' + num(g.raw) + '/100</b> · final grade ' + letters[g.band] +
      '. Calculations use unrounded values.</p><p>Start at 100 per nutrient. Below a minimum, use the percentage reached. Above a maximum, subtract one point per percentage point over, down to zero. Multiply each score by its share of the active weights and add the results.</p>' +
      '<p>Grade starts at A for 90+, B for 80+, C for 70+, D for 60+, otherwise E. The largest excess sets a ceiling. Above 100% allows at most B, above 125% C, above 150% D and above 200% E.</p>' +
      '<p>RCM My Kidney-fit Score v1 is an unvalidated meal planning estimate. Weights vary by dialysis type. Check targets with your kidney care team.</p></details>';
  }

  // Keep portion selections in this tab only. An explicit plate filter wins.
  function selectedServing(r, p, override) {
    var saved;
    try { saved = JSON.parse(sessionStorage.getItem('kk-serving-' + r.slug)); } catch (e) {}
    var rice = !!r.side && (!saved || saved.rice !== false);
    var plate = override || (saved && /^(nd|family|hd|mine)$/.test(saved.plate) && saved.plate) || plateFor(p);
    if (plate === 'mine' && !fitMine(r, p, rice)) plate = plateFor(p);
    return { plate:plate, rice:rice, servings:r.servings };
  }
  function cardBadge(r, p) {
    var choice = selectedServing(r, p, PLATE), plate = choice.plate, c = compute(r, plate, choice.rice);
    return fitView(r, c, fitPlan(r, p, plate, choice.rice), p, false) +
      '<div class="kk-small">' + ({ nd:'Pre-dialysis', hd:'Dialysis', family:'Family', mine:'Personalized' }[plate]) +
      ' plate' + (r.side ? (choice.rice ? ' with rice' : ' without rice') : '') + ' · See calculation in recipe</div>';
  }

  // ── Prices ──
  // Price region: NCR uses DA daily NCR prices (PSA monthly NCR for items DA does not list). Other regions use PSA monthly
  // regional prices, with Metro Manila prices for items the region has none for. Only the region code is saved, never coordinates.
  var REGION_KEY = 'rcm-kitchen-region', REG_ORDER = ['NCR', 'CAR', 'I', 'II', 'III', 'IVA', 'MIMAROPA', 'V', 'VI', 'NIR', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'BARMM'];
  var PT_CACHE = null, onRegion = [], onProfile = [];
  function profileChanged() { onProfile.forEach(function (f) { try { f(); } catch (e) {} }); }
  function ls(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function region() { var c = ls(REGION_KEY); return c && D.psa && D.psa.regions[c] ? c : 'NCR'; }
  function regionName(c) { return D.psa && D.psa.regions[c] ? D.psa.regions[c].name : 'Metro Manila (NCR)'; }
  function priceTable() {
    var c = region(); if (PT_CACHE && PT_CACHE.c === c) return PT_CACHE;
    var R = (D.psa && D.psa.regions[c] || {}).prices || {}, P = {}, src = {}, k, NAT = (D.psa && D.psa.national) || {};
    for (k in NAT) { P[k] = NAT[k]; src[k] = 'ph'; }
    if (c === 'NCR') { for (k in R) { P[k] = R[k]; src[k] = 'psa'; } for (k in D.prices) { P[k] = D.prices[k]; src[k] = 'da'; } }
    else { var N = (D.psa.regions.NCR || {}).prices || {}; for (k in N) { P[k] = N[k]; src[k] = 'ncr'; } for (k in D.prices) { P[k] = D.prices[k]; src[k] = 'ncr'; } for (k in R) { P[k] = R[k]; src[k] = 'psa'; } }
    PT_CACHE = { c: c, P: P, src: src }; return PT_CACHE;
  }
  function setRegion(c, how) { if (!D.psa || !D.psa.regions[c]) return; lsSet(REGION_KEY, c); lsSet(REGION_KEY + '-how', how || 'picked'); PT_CACHE = null; onRegion.forEach(function (fn) { fn(); }); }
  function regionPicker() {
    var c = region(), how = ls(REGION_KEY + '-how');
    return '<div class="kk-region"><label for="kk-reg-' + (++REG_N) + '">Prices for</label> <select id="kk-reg-' + REG_N + '" data-kk-region>' + REG_ORDER.filter(function (x) { return D.psa && D.psa.regions[x]; }).map(function (x) { return '<option value="' + x + '"' + (x === c ? ' selected' : '') + '>' + esc(regionName(x)) + '</option>'; }).join('') + '</select> <button type="button" class="kk-btn alt sm" data-kk-locate>Use my location</button>' + (how === 'location' ? ' <span class="kk-small">(set from your location)</span>' : '') + '<span class="kk-small kk-locmsg" role="status" aria-live="polite"></span></div>';
  }
  var REG_N = 0;
  function priceNote(fromNcr) {
    var c = region(), ps = D.psa || {};
    var ph = fromNcr && fromNcr.ph && fromNcr.ph.length ? ' No ' + (c === 'NCR' ? 'Metro Manila' : 'regional or Metro Manila') + ' price for ' + esc(fromNcr.ph.join(', ')) + ', so the PSA Philippine national average for ' + esc(ps.month || '') + ' is used.' : '';
    if (c === 'NCR') return 'DA NCR wet market prices, ' + esc(D.priceWeek) + ', with PSA NCR averages for ' + esc(ps.month || '') + ' for items the DA list leaves out.' + ph;
    return 'PSA average retail prices for ' + esc(regionName(c)) + ', ' + esc(ps.month || '') + '.' + (fromNcr && fromNcr.length ? ' No ' + esc(regionName(c)) + ' price for ' + esc(fromNcr.join(', ')) + ', so the Metro Manila price is used.' : '') + ph;
  }
  function locate(btn) {
    var box = btn.parentNode, msg = box.querySelector('.kk-locmsg');
    function say(t) { if (msg) msg.textContent = ' ' + t; }
    if (!navigator.geolocation) { say('Location is not available in this browser. Pick your region from the list.'); return; }
    say('Finding your region…');
    function withGrid(fn) { if (window.RCMKitchenRegions) return fn(); var sc = document.createElement('script'); sc.src = '/assets/kidney-kitchen-regions.js?v=' + (D.v || '1'); sc.onload = fn; sc.onerror = function () { say('Could not load the region map. Pick your region from the list.'); }; document.head.appendChild(sc); }
    navigator.geolocation.getCurrentPosition(function (pos) {
      var la = pos.coords.latitude, lo = pos.coords.longitude;
      withGrid(function () {
        var G = window.RCMKitchenRegions, y = Math.round(la * 10), x = Math.round(lo * 10), best = null, bd = 1e9;
        for (var dy = -6; dy <= 6; dy++) for (var dx = -6; dx <= 6; dx++) { var v = G[(y + dy) + ',' + (x + dx)]; if (v) { var d = dy * dy + dx * dx; if (d < bd) { bd = d; best = v; } } }
        la = lo = null;
        if (!best) { say('Your location does not match a Philippine region. Pick one from the list.'); return; }
        setRegion(best, 'location');
      });
    }, function () { say('Location was not shared. Pick your region from the list.'); }, { enableHighAccuracy: false, timeout: 15000, maximumAge: 3600000 });
  }
  document.addEventListener('change', function (e) { var t = e.target; if (t && t.hasAttribute && t.hasAttribute('data-kk-region')) setRegion(t.value, 'picked'); });
  document.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('[data-kk-locate]'); if (b) locate(b); });
  function priceOf(key, g, perPiece, fromNcr, label) {
    var T = priceTable(), P = T.P[key]; if (P == null) return null;
    if (fromNcr && T.src[key] === 'ncr' && label && fromNcr.indexOf(label) < 0) fromNcr.push(label);
    if (fromNcr && T.src[key] === 'ph' && label) { fromNcr.ph = fromNcr.ph || []; if (fromNcr.ph.indexOf(label) < 0) fromNcr.ph.push(label); }
    if (/_per_L$/.test(key)) return P * (g / 0.92) / 1000;
    if (/_pc$/.test(key)) return P * g / (perPiece || 50);
    return P * g / 1000;
  }
  function potList(r, servings, hdPlates) {
    var k = servings / r.servings, out = [];
    r.ingredients.forEach(function (i) {
      if (i.liquid) return;
      var g = i.plate ? i.plate.family * servings : i.g * k;
      out.push({ i: i, g: g, bought: g * (i.buy_factor || 1) / (1 - (i.refuse || 0)) });
    });
    ((r.plate_extra || {}).hd || []).forEach(function (i) { var g = i.g * hdPlates; out.push({ i: i, g: g, bought: g }); });
    if (r.side) {
      var cooked = r.side.g * servings, raw = cooked * r.side.raw_per_cooked, sw = swapOf(r, curSwap());
      if (sw.key === 'white' || sw.extra) out.push({ i: { food: 'rice_raw', buy_label: 'Rice, uncooked (well-milled)', price: r.side.price, section: 'Bigas at pantry' }, g: raw, bought: raw, rice: cooked });
      if (sw.extra) out.push({ i: { food: sw.extra.food, buy_label: sw.S.buy, price: null, section: 'Bigas at pantry' }, g: sw.extra.g * servings, bought: sw.extra.g * servings, rice: cooked });
      else if (sw.key !== 'white') out.push({ i: { food: sw.food, buy_label: sw.S.buy, price: r.side.price, section: 'Bigas at pantry', price_note: 'priced as white rice: no price yet for ' + sw.name, makes_cooked: sw.S.basis === 'dry' ? 0 : 1 / r.side.raw_per_cooked, swap: sw.key }, g: raw, bought: raw, rice: cooked });
    }
    return out;
  }
  function landersOf(i, g) {
    var L = D.landers || {}, e = (i.price && (L.by_price || {})[i.price]) || (L.by_label || {})[i.buy_label]; if (!e) return null;
    if (e.unit === 'pc') return e.per * g / (i.per_piece || 50);
    return e.per * (i.price === 'palm_oil_per_L' ? g / 0.92 : g) / 1000;
  }
  function shopTrip(r, servings, hdPlates) {
    // What a household pays at the store for this recipe: each ingredient rounded up to whole packs (retail pack sizes),
    // or the exact weight when there is no pack size (market items sold loose by weight). Pantry staples kept apart.
    var L = potList(r, servings || r.servings, hdPlates || 0), G = {}, order = [], Ld = D.landers || {};
    L.forEach(function (x) { var k = x.i.buy_label; if (!k) return; if (!G[k]) { G[k] = { i: x.i, g: 0 }; order.push(k); } G[k].g += x.bought; });
    var out = { buy: 0, pantry: 0, items: [], loose: [] };
    order.forEach(function (k) {
      var a = G[k], i = a.i, e = (i.price && (Ld.by_price || {})[i.price]) || (Ld.by_label || {})[k], packG = null, c = null, packs = 0, pname = '';
      if (e) { packG = e.unit === 'pc' ? e.qty * (i.per_piece || 50) : e.unit === 'L' ? e.qty * 1000 * (i.price === 'palm_oil_per_L' ? 0.92 : 1) : e.qty * 1000; }
      if (e && packG) { packs = Math.max(1, Math.ceil(a.g / packG - 0.02)); c = packs * e.price; pname = e.name; }
      else if (i.price) { c = priceOf(i.price, a.g, i.per_piece, null, k); if (c !== null) out.loose.push(k); }
      var pantry = i.section === 'Pantry';
      out.items.push({ label: k, g: a.g, packs: packs, pack: pname, cost: c, pantry: pantry });
      if (c !== null) { if (pantry) out.pantry += c; else out.buy += c; }
    });
    return out;
  }
  function costPerPlate(r, plate, mode, rice) {
    // One plate of the chosen size (protein as served on that plate; dialysis plates include their extra egg whites).
    var selected = plate === 'mine' && MINE[r.slug] ? plate : null;
    plate = baseOf(r, plate);
    plate = plate === 'nd' || plate === 'hd' ? plate : 'family';
    var L = potList(r, r.servings, plate === 'hd' ? r.servings : 0), tot = 0, unpriced = [], major = [];
    if (rice === false) L = L.filter(function (x) { return !x.rice; });
    L.forEach(function (x) { if (x.i.plate) { x.g = plateGrams(r, x.i, selected || plate) * r.servings; x.bought = x.g * (x.i.buy_factor || 1) / (1 - (x.i.refuse || 0)); } });
    var fromNcr = [], gAll = 0, gMaj = 0, protMiss = false, whole = 0, shelf = [];
    L.forEach(function (x) {
      if (!x.bought) return;
      var i = x.i, label = i.buy_label;
      gAll += x.bought;
      var market = i.price ? priceOf(i.price, x.bought, i.per_piece, fromNcr, label) : null;
      var store = mode ? landersOf(i, x.bought) : null;
      var c = market === null ? store : store === null ? market :
        mode === 'high' ? Math.max(market, store) : Math.min(market, store);
      if (market === null && store !== null && shelf.indexOf(label) < 0) shelf.push(label);
      if (c === null) {
        unpriced.push(label);
        if (x.bought >= 40 && i.section !== 'Pantry') {
          major.push(label);
          gMaj += x.bought;
          if (i.role === 'protein') protMiss = true;
        }
        return;
      }
      tot += c;
      // Round eggs up for the whole recipe at the same unit price as this end of the range.
      var pieces = /_pc$/.test(i.price) ? x.bought / (i.per_piece || 50) : 1;
      whole += c * Math.ceil(pieces - 1e-9) / pieces;
    });
    return { per: tot / r.servings, whole: whole, shelf: shelf, unpriced: unpriced, major: major, fromNcr: fromNcr, thin: protMiss || gMaj > gAll * 0.15 };
  }

  // ── Recipe page ──
  function initRecipe(root) {
    var R0 = D.recipes[root.getAttribute('data-kk-recipe')], r = R0; if (!r) return;
    var qp = /[?&]plate=(nd|hd|family|mine)/.exec(location.search);
    var p = profile(), state = selectedServing(r, p, qp && qp[1]); state.swap = 'white';
    function rememberServing() {
      try { sessionStorage.setItem('kk-serving-' + r.slug, JSON.stringify({plate:state.plate, rice:state.rice})); } catch (e) {}
      render();
    }
    try { var sv = localStorage.getItem(SWAP_KEY); if (sv && (D.riceSwaps || []).some(function (x) { return x.key === sv; })) state.swap = sv; } catch (e) {}
    var swSel = $('#kk-swap', root);
    if (swSel) { swSel.value = state.swap; swSel.addEventListener('change', function () { state.swap = swSel.value; try { localStorage.setItem(SWAP_KEY, state.swap); } catch (e) {} render(); }); }
    if (swSel) { var B0 = banned(prefs()); $$('option', swSel).forEach(function (o) {
      var S = (D.riceSwaps || []).filter(function (x) { return x.key === o.value; })[0];
      if (S && (D.tags[S.food] || []).some(function (t) { return B0[t]; })) { o.disabled = true; o.textContent += ' (not for your allergies)'; if (state.swap === o.value) { state.swap = 'white'; swSel.value = 'white'; } }
    }); }
    var dbox = $('#kk-diet', root);
    function dietUI() { if (!dbox) return; var o = $('.kk-dyn', dbox); if (o) o.remove(); var dp = dietPanel(r, prefs()); if (dp) dbox.insertAdjacentHTML('afterbegin', '<div class="kk-dyn">' + dp + '</div>'); guardSwaps(root, prefs()); }
    dietUI();
    if (!r.side) { var rc = $('.kk-seg [data-rice]', root); if (rc) rc.closest('.kk-ctl').hidden = true; state.rice = false; }
    var mb = $('.kk-seg [data-plate=mine]', root); if (mb) mb.hidden = !(p && fitMine(r, p, true)); if (state.plate === 'mine' && (!mb || mb.hidden)) state.plate = plateFor(p);
    $('#kk-label', root).addEventListener('click', function (e) { var b = e.target.closest('[data-nffmt]'); if (!b) return; setFmt(b.getAttribute('data-nffmt')); render(); var nb = $('#kk-label [data-nffmt="' + NFMT + '"]', root); if (nb) nb.focus(); });
    var lastProfile = JSON.stringify([p, prefs()]);
    function refreshPlate() {
      var next = profile();
      if (lastProfile === JSON.stringify([next, prefs()])) return;
      lastProfile = JSON.stringify([next, prefs()]);
      dietUI();
      if (!qp && state.plate === ownPlate(p)) state.plate = selectedServing(r, next).plate;
      p = next;
      if (mb) mb.hidden = !(p && fitMine(r, p, state.rice));
      if (state.plate === 'mine' && (!mb || mb.hidden)) state.plate = plateFor(p);
      render();
    }
    window.addEventListener('storage', refreshPlate); onProfile.push(refreshPlate);
    window.addEventListener('pageshow', refreshPlate);
    var onsBox = $('#kk-ons', root);
    state.ons = false; try { state.ons = !!(R0.ons && localStorage.getItem(ONS_KEY) === '1'); } catch (e) {}
    if (onsBox) onsBox.addEventListener('change', function () { state.ons = onsBox.checked; try { localStorage.setItem(ONS_KEY, state.ons ? '1' : '0'); } catch (e) {} render(); });
    var baseRow = $('#kk-baserow', root);
    state.base = 'rice'; try { if (R0.porridge && R0.porridge.opts[localStorage.getItem(BASE_KEY)]) state.base = localStorage.getItem(BASE_KEY); } catch (e) {}
    function baseUI() {
      // Lugaw and arroz caldo: white rice or rolled oats. Runs before the label is drawn; sets r.
      if (!baseRow || !R0.porridge) return;
      var noOats = (D.tags.oats || []).some(function (t) { return banned(prefs())[t]; });
      // William, Dec 22 2026: on dialysis recommend white rice only for these dishes (dialysis plate, or a dialysis profile on any plate).
      var own = profile(), dialysis = baseOf(R0, state.plate) === 'hd' || !!own && ownPlate(own) === 'hd', off = noOats || dialysis;
      var cur = off ? 'rice' : state.base, on = cur !== 'rice', note = $('#kk-basenote', root), more = ' <a href="#with-oats">Compare one bowl</a>';
      r = baseRecipe(R0, cur);
      $$('[data-base]', baseRow).forEach(function (b) { var k = b.getAttribute('data-base'); b.setAttribute('aria-pressed', String(k === cur)); if (k !== 'rice') b.disabled = off; });
      $$('[data-kkbase]', root).forEach(function (el) { el.hidden = el.getAttribute('data-kkbase').split(' ').indexOf(cur) < 0; });
      if (dialysis) { note.innerHTML = 'On dialysis, we recommend white rice only for this dish. Oats add potassium and phosphorus.' + more; return; }
      if (noOats) { note.innerHTML = 'Rolled oats are off because you avoid wheat or gluten. Oats labeled gluten-free are the exception.' + more; return; }
      if (!on) { note.innerHTML = 'Rolled oats add fiber and protein, and also potassium and phosphorus.' + more; return; }
      var a = compute(R0, state.plate, false).t, b = compute(r, state.plate, false).t, d = function (n) { return b[n] - a[n]; };
      note.innerHTML = 'Compared with white rice, this bowl has ' + d('fiber').toFixed(1) + ' g more fiber, ' + d('protein').toFixed(1) + ' g more protein, ' + r0(d('potassium')) + ' mg more potassium and ' + r0(d('phosphorus')) + ' mg more phosphorus. If your potassium or phosphorus runs high, ask first' + (cur === 'oats' ? ' or choose Half and half' : '') + '. If anyone sharing the pot is on dialysis, use white rice.' + more;
    }
    function onsUI() {
      // Decide which recipe version to show and fill in the switch. Returns nothing; sets r.
      if (!R0.ons || !onsBox) { r = R0; return; }
      var why = onsBlock(prefs()), key = onsPlateKey(R0, state.plate), S = key && onsOf(key);
      var on = state.ons && !why && !!S;
      onsBox.disabled = !!why || !S; onsBox.checked = on;
      $('#kk-onstype', root).textContent = S ? '(' + S.short + ', for your ' + (key === 'hd' ? 'dialysis' : 'pre-dialysis') + ' plate)' : '';
      var note = $('#kk-onsnote', root);
      if (why) note.innerHTML = esc(why);
      else if (!S) note.innerHTML = 'Pick the <b>Pre-dialysis</b> or <b>Dialysis</b> plate to see the matching type. Not sure which fits you, or had a kidney transplant? Ask your care team first.';
      else if (on) note.innerHTML = esc(R0.ons.how) + ' Each plate has ' + esc(R0.ons.share) + ', and it counts toward your shakes for the day. <a href="#renal-shake">Safety notes and sources</a>';
      else note.innerHTML = 'Only if your doctor or dietitian has prescribed a renal shake. This plate would use the ' + esc(S.short) + '. <a href="#renal-shake">Read the safety notes</a>';
      r = on ? onsRecipe(R0, key) : R0;
    }
    function render() {
      onsUI(); baseUI();
      $$('.kk-seg [data-plate]', root).forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-plate') === state.plate)); });
      $$('.kk-seg [data-rice]', root).forEach(function (b) { b.setAttribute('aria-pressed', String((b.getAttribute('data-rice') === '1') === state.rice)); });
      $('#kk-serv', root).value = state.servings; $('#kk-serv', root).textContent = state.servings;
      if (state.plate === 'mine') fitMine(r, p, state.rice);
      var riceArg = state.rice ? (state.swap === 'white' ? true : state.swap) : false;
      if (swSel) { swSel.closest('.kk-swapw').hidden = !state.rice; var swn = $('#kk-swapnote', root); if (swn) { var so = state.rice && r.side ? swapOf(r, riceArg) : null; swn.hidden = !so || so.key === 'white'; if (so && so.S) swn.innerHTML = esc(so.S.note) + ' <a href="/kidney-kitchen/rice-swaps">Compare all swaps</a>'; } }
      var c = compute(r, state.plate, riceArg);
      var mn = $('#kk-minenote', root); if (mn) { var M = MINE[r.slug]; mn.hidden = state.plate !== 'mine' || !M; if (M && state.plate === 'mine') mn.innerHTML = 'Protein foods sized for your profile: about ' + r0(M.goal) + ' g protein for this meal (' + (M.dial ? 'the dialysis minimum per meal' : '90% of your per-meal limit') + '), ' + (M.f >= 1 ? r0((M.f - 1) * 100) + '% more' : r0((1 - M.f) * 100) + '% less') + ' than the ' + { nd: 'pre-dialysis', hd: 'dialysis', family: 'family' }[M.base] + ' plate' + (M.f === 0.5 || M.f === 1.6 ? ' (kept within half to 1.6 times the set plate)' : '') + '. Check the phosphorus and potassium bars too.'; }
      var expanded = $('[data-fit-math][open]', root);
      $('#kk-label', root).innerHTML = nfPanel(r, c, state.plate, riceArg) + kidPanel(r, c, p, state.plate, riceArg) + costBox();
      var math = $('[data-fit-math]', root);
      if (expanded && math) math.open = true;
      var k = state.servings / r.servings, same = k === 1;
      $('#kk-ing', root).innerHTML = r.ingredients.map(function (i) {
        var g = i.plate ? i.plate.family * state.servings : i.g * k, q;
        if (i.plate) q = r0(g / (1 - (i.refuse || 0)) / 10) * 10 + ' g' + (i.refuse ? ' as bought' : '');
        else if (i.liquid || i.ml) q = r0(g) + ' mL';
        else q = (g < 20 ? Math.round(g * 10) / 10 : r0(g)) + ' g';
        var ec = EGG_G[i.food] ? (g > 0 ? eggCount(i.food, g) : 'per plate') : null, eg = function (x) { return x ? eggCount(i.food, x) + ' (' + r0(x) + ' g)' : 'none'; };
        var sub = ec && i.plate ? (g > 0 ? r0(g) + ' g without the shell: ' : '') + (i.plate.family === i.plate.hd ? eg(i.plate.hd) + ' on a dialysis or family plate, ' : eg(i.plate.family) + ' on a family plate, ' + eg(i.plate.hd) + ' on a dialysis plate, ') + eg(i.plate.nd) + ' on a pre-dialysis plate' + (state.plate === 'mine' && MINE[r.slug] ? ', ' + eg(plateGrams(r, i, 'mine')) + ' on your plate' : '') + '. Counted as medium to large eggs (USDA large-egg weights)'
          : ec ? (same && i.household && !isCountOnly(i.household) ? i.household + '. ' : '') + q + ' without the shell, counted from medium to large eggs (USDA large: ' + EGG_G[i.food] + ' g each)'
          : i.plate ? 'Edible weight ' + r0(g) + ' g: ' + (i.plate.family === i.plate.hd ? i.plate.hd + ' g on a dialysis or family plate, ' : i.plate.family + ' g on a family plate, ' + i.plate.hd + ' g on a dialysis plate, ') + i.plate.nd + ' g on a pre-dialysis plate' + (state.plate === 'mine' && MINE[r.slug] ? ', ' + plateGrams(r, i, 'mine') + ' g on your plate' : '') + (i.refuse ? '. Bone is about ' + r0(i.refuse * 100) + '% of the weight (' + esc(i.refuse_src) + ')' : '') : (same && i.household ? i.household : '');
        if (ec) q = ec.replace(/^about /, '~');
        var hv = i.buy_label && i.buy_label !== 'None' ? i.buy_label : '', on = hv && !!pantry()[hv];
        return '<li' + (hv ? ' class="hv' + (on ? ' have' : '') + '"' : '') + '>' + (hv ? '<input type="checkbox" class="kk-have" data-have="' + esc(hv) + '"' + (on ? ' checked' : '') + ' aria-label="I have ' + esc(hv) + ' at home">' : '') + '<span class="q">' + q + '</span><span class="n">' + esc(i.label) + (sub ? '<small>' + sub + '</small>' : '') + (i.proxy ? '<small>Label note: ' + esc(i.proxy) + '</small>' : '') + (FOODPAGE[i.food] ? '<small><a class="kk-fp" href="/guides/' + FOODPAGE[i.food][0] + '">' + FOODPAGE[i.food][1] + ' in CKD: potassium, phosphorus, how much</a></small>' : '') + '</span></li>';
      }).join('') + ((r.plate_extra || {}).hd || []).map(function (i) { return '<li><span class="q">per dialysis plate</span><span class="n">' + esc(i.label) + '</span></li>'; }).join('') +
        (r.side ? (function () { var so = swapOf(r, state.rice ? state.swap : 'white'); if (!state.rice) return '<li><span class="q">per plate</span><span class="n">No rice: dish only<small>Switch Rice to "With 1 cup" to add it back.</small></span></li>'; if (so.key === 'white') return '<li><span class="q">per plate</span><span class="n">' + esc(r.side.label) + ' to serve</span></li>'; if (so.extra) return '<li class="kk-swapli"><span class="q">+ ' + so.extra.g + ' g chia</span><span class="n">White rice with chia per plate: 1 cup cooked white rice and 1 tbsp chia<small>' + esc(so.S.cook || '') + '</small></span></li>'; return '<li class="kk-swapli"><span class="q">' + so.g + ' g ' + (so.S.basis === 'dry' ? 'dry' : 'cooked') + '</span><span class="n">' + esc(so.S.name) + ' per plate, instead of 1 cup white rice<small>' + esc(so.S.cook || '') + '</small></span></li>'; })() : '');
      $$('.kk-rice', root).forEach(function (el) { if (!el.hasAttribute('data-o')) el.setAttribute('data-o', el.textContent); var so = state.rice && r.side ? swapOf(r, state.swap) : null; el.textContent = so && so.key !== 'white' ? so.step : el.getAttribute('data-o'); el.classList.toggle('is-swapped', !!(so && so.key !== 'white')); });
      haveCountNote(root);
    }
    function rng(lo, hi) { return Math.abs(hi - lo) < 0.5 ? peso(lo) : peso(Math.min(lo, hi)) + ' to ' + peso(Math.max(lo, hi)); }
    function costBox() {
      var pl = state.plate;
      var lo = costPerPlate(r, pl, 'low', state.rice), hi = costPerPlate(r, pl, 'high', state.rice), who = { mine: 'personalized', nd: 'pre-dialysis', hd: 'dialysis', family: 'family-size' }[pl];
      var wl = costPerPlate(r, 'family', 'low'), wh = costPerPlate(r, 'family', 'high');
      var notes = []; r.ingredients.forEach(function (i) { if (i.refuse && notes.indexOf('bone') < 0) notes.push('bone'); if (i.price_note && notes.indexOf(i.price_note) < 0) notes.push(i.price_note); });
      var extra = notes.map(function (n) { return n === 'bone' ? 'Purchase weights include bones or shells.' : n.charAt(0).toUpperCase() + n.slice(1) + '.'; }).join(' ');
      var head = r.side && state.rice ? 'Estimated ingredient cost per ' + who + ' plate, with ' + (state.swap !== 'white' ? esc(swapOf(r, state.swap).name) + ' ' + (swapOf(r, state.swap).extra ? '(no price yet for the chia)' : '(priced as white rice: no price yet for your rice swap)') : '1 cup rice') : 'Estimated ingredient cost per ' + (r.meal && /merienda|dessert/i.test(r.meal) && !/lunch|dinner/i.test(r.meal) ? 'serving' : who + ' serving');
      var basis = 'The range combines the lowest and highest available prices for each item. Produce costs allow for trimming. <b>Market:</b> ' + priceNote(lo.fromNcr) + ' These are retail prices in public markets, not farm-gate prices. <b>Supermarket:</b> Landers member prices and selected listings from Shop Suki, Healthy Options, Nishikiken, Pacific Bay and GMA Regional TV, checked ' + esc(fmtDate((D.landers || {}).checked)) + '.' + (lo.shelf.length ? ' No matching market price for ' + esc(lo.shelf.join(', ')) + ', so the shelf price is used at both ends.' : '');
      var left = lo.unpriced.length ? ' Not counted, no price found: ' + esc(lo.unpriced.join(', ')) + '.' : '';
      var body;
      if (lo.thin) body = '<b class="big" style="font-size:18px">Not enough prices to estimate</b><span class="kk-chip">' + esc(r.tier) + '</span> <span class="kk-small">No market or supermarket price was found for ' + esc(lo.major.join(', ')) + ', a main part of this dish, so a total would mislead. ' + basis + '</span>';
      else {
        var al = lo.major.length ? 'At least ' : '';
        body = '<b class="big">' + al + rng(lo.per, hi.per) + '</b><span class="kk-chip">' + esc(r.tier) + '</span>' +
          (wl.thin ? '' : '<span class="kk-whole">Whole recipe as written, ' + r.servings + ' family-size servings' + (r.side ? ' with rice' : '') + ': <b>' + (wl.major.length ? 'at least ' : '') + rng(wl.whole, wh.whole) + '</b></span>') +
          ' <span class="kk-small">Ingredients only, at the amounts the recipe uses, from market to supermarket prices. Not a carinderia or restaurant price; cooking gas or electricity is not included, and neither is what stays in the packs you buy. ' + basis + ' ' + esc(extra) + left + '</span>';
      }
      return '<div class="kk-cost"><span class="kk-small">' + head + '</span>' + body + regionPicker() + '</div>';
    }
    root.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      if (b.hasAttribute('data-plate')) { state.plate = b.getAttribute('data-plate'); rememberServing(); }
      else if (b.hasAttribute('data-rice')) { state.rice = b.getAttribute('data-rice') === '1'; rememberServing(); }
      else if (b.hasAttribute('data-base')) { state.base = b.getAttribute('data-base'); try { localStorage.setItem(BASE_KEY, state.base); } catch (e) {} render(); }
      else if (b.id === 'kk-minus') { state.servings = Math.max(1, state.servings - 1); render(); }
      else if (b.id === 'kk-plus') { state.servings = Math.min(16, state.servings + 1); render(); }
      else if (b.id === 'kk-add') { addToList(r.slug, state.servings, state.plate === 'hd' || (state.plate === 'mine' && MINE[r.slug] && MINE[r.slug].base === 'hd') ? 1 : 0, r.onsKey, r.baseKey); b.textContent = 'Added ✓ · open list'; b.onclick = function () { location.href = '/kidney-kitchen/grocery-list'; }; }
      else if (b.id === 'kk-print') { window.print(); }
    });
    render(); onRegion.push(render);
    initHave(root); recipeBox(root, r);
  }


  // ── My recipe box (favorites, stars, recently viewed), cook mode, week plan, pantry ──
  var ME_KEY = 'rcm-kitchen-me', PLAN_KEY = 'rcm-kitchen-plan', PANTRY_KEY = 'rcm-kitchen-pantry';
  function jget(k, d) { try { var x = JSON.parse(localStorage.getItem(k) || 'null'); return x && typeof x === 'object' ? x : d; } catch (e) { return d; } }
  function jset(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function me() { var m = jget(ME_KEY, {}); m.fav = m.fav || {}; m.stars = m.stars || {}; m.seen = m.seen || {}; return m; }
  function starsHtml(n) { var s = ''; for (var i = 1; i <= 5; i++) s += i <= n ? '★' : '☆'; return s; }
  var DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
  function getPlan() { var p = jget(PLAN_KEY, null); if (!p || !Array.isArray(p.days) || p.days.length !== 7) p = { days: [[], [], [], [], [], [], []], people: 2, hd: 0 }; return p; }
  function addToWeek(slug) {
    var p = getPlan(), d = -1;
    for (var i = 0; i < 7 && d < 0; i++) if (p.days[i].length < 2) d = i;
    if (d < 0) d = 0; p.days[d].push(slug); savePlan(p); return DAYS[d];
  }
  // ── Week plan everywhere (Dec 20 2026): card buttons, jump-bar counts, floating "My week" tray, calendar file ──
  var planHooks = [];
  function savePlan(p) { jset(PLAN_KEY, p); planChanged(); }
  function planChanged() { planHooks.forEach(function (f) { try { f(); } catch (e) {} }); }
  function planCount(P) { P = P || getPlan(); return P.days.reduce(function (n, l) { return n + l.filter(function (s) { return D.recipes[s]; }).length; }, 0); }
  function dayOf(slug, P) { P = P || getPlan(); for (var i = 0; i < 7; i++) if (P.days[i].indexOf(slug) >= 0) return i; return -1; }
  function weekToGrocery() {
    var P = getPlan(), n = {}; P.days.forEach(function (l) { l.forEach(function (s) { if (D.recipes[s]) n[s] = (n[s] || 0) + 1; }); });
    var L = []; Object.keys(n).forEach(function (s) { L.push({ slug: s, servings: Math.min(16, n[s] * P.people), hd: Math.min(16, n[s] * P.hd) }); });
    if (!L.length) return false; setList(L); location.href = '/kidney-kitchen/grocery-list'; return true;
  }
  function syncWeekUI() {
    var P = getPlan(), n = planCount(P), L = getList() || [];
    $$('[data-kk-weekn]').forEach(function (b) { b.hidden = !n; b.innerHTML = n + '<span class="kk-vh">' + (n === 1 ? ' dish' : ' dishes') + ' planned</span>'; });
    $$('[data-kk-listn]').forEach(function (b) { b.hidden = !L.length; b.innerHTML = L.length + '<span class="kk-vh">' + (L.length === 1 ? ' recipe' : ' recipes') + ' on the list</span>'; });
    $$('[data-kk-addweek]').forEach(function (b) {
      var slug = b.getAttribute('data-kk-addweek'), r = D.recipes[slug], d = dayOf(slug, P), on = d >= 0;
      b.classList.toggle('on', on);
      b.innerHTML = on ? '<span aria-hidden="true">✓</span> In my week · ' + DAYS[d] : '<span aria-hidden="true">+</span> Add to my week';
      if (r) b.setAttribute('aria-label', on ? esc(r.title) + ' is in my week on ' + DAYS[d] + '. Open my week' : 'Add ' + esc(r.title) + ' to my week');
    });
    var rb = $('#kk-week.kk-btn'); if (rb) { var rs = (rb.closest('[data-kk-recipe]') || {}).getAttribute && rb.closest('[data-kk-recipe]').getAttribute('data-kk-recipe'), rd = rs ? dayOf(rs, P) : -1; rb.textContent = rd >= 0 ? '✓ In my week (' + DAYS[rd] + ') · open' : 'Add to my week'; }
    var t = $('.kk-tray'); if (t) { $('.kk-tn', t).textContent = n + (n === 1 ? ' dish' : ' dishes'); t.classList.toggle('empty', !n); }
  }
  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function nextMonday() { var d = new Date(); d.setHours(0, 0, 0, 0); var w = d.getDay(); d.setDate(d.getDate() + (w === 1 ? 0 : (8 - w) % 7)); return d; }
  function isoDay(d) { return d.getFullYear() + '-' + pad2(d.getMonth() + 1) + '-' + pad2(d.getDate()); }
  var MEALS = { 1: [[18, 0, 'dinner']], 2: [[12, 0, 'lunch'], [18, 0, 'dinner']], 3: [[7, 30, 'breakfast'], [12, 0, 'lunch'], [18, 0, 'dinner']] };
  function makeIcs(start) {
    var P = getPlan(), out = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Renal Care Matters//Kidney Kitchen//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'X-WR-CALNAME:Kidney Kitchen week'], n = 0;
    var ic = function (t) { return String(t).replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\r?\n/g, '\\n'); };
    var dt = function (d) { return d.getFullYear() + pad2(d.getMonth() + 1) + pad2(d.getDate()) + 'T' + pad2(d.getHours()) + pad2(d.getMinutes()) + '00'; };
    var now = new Date(), stamp = now.getUTCFullYear() + pad2(now.getUTCMonth() + 1) + pad2(now.getUTCDate()) + 'T' + pad2(now.getUTCHours()) + pad2(now.getUTCMinutes()) + pad2(now.getUTCSeconds()) + 'Z';
    P.days.forEach(function (list, d) {
      var l = list.filter(function (s) { return D.recipes[s]; }), slots = MEALS[Math.min(3, l.length)] || [];
      l.slice(0, 3).forEach(function (slug, j) {
        var r = D.recipes[slug], m = slots[j], mins = Math.max(15, (r.time.prep || 0) + (r.time.cook || 0));
        var end = new Date(start); end.setDate(end.getDate() + d); end.setHours(m[0], m[1], 0, 0);
        var beg = new Date(end.getTime() - mins * 60000), url = 'https://renalcarematters.com/kidney-kitchen/' + slug;
        out.push('BEGIN:VEVENT', 'UID:kk-' + slug + '-' + isoDay(end) + '-' + j + '@renalcarematters.com', 'DTSTAMP:' + stamp, 'DTSTART:' + dt(beg), 'DTEND:' + dt(end),
          'SUMMARY:' + ic('Cook: ' + r.title), 'DESCRIPTION:' + ic('Ready by ' + (m[0] > 12 ? m[0] - 12 : m[0]) + ':' + pad2(m[1]) + (m[0] >= 12 ? ' PM' : ' AM') + ' for ' + m[2] + '. ' + mins + ' minutes, ' + P.people + (P.people === 1 ? ' plate' : ' plates') + (P.hd ? ', ' + P.hd + ' on dialysis' : '') + '.\nRecipe and your kidney check: ' + url + '\nKidney Kitchen, renalcarematters.com'), 'URL:' + url, 'END:VEVENT');
        n++;
      });
    });
    out.push('END:VCALENDAR');
    var enc = window.TextEncoder ? new TextEncoder() : null, folded = [];
    out.forEach(function (line) { // fold at 75 octets (RFC 5545)
      if (!enc || enc.encode(line).length <= 75) { folded.push(line); return; }
      var cur = '', first = true;
      Array.from(line).forEach(function (ch) { if (enc.encode(cur + ch).length > (first ? 75 : 74)) { folded.push((first ? '' : ' ') + cur); cur = ch; first = false; } else cur += ch; });
      folded.push((first ? '' : ' ') + cur);
    });
    return { text: folded.join('\r\n') + '\r\n', n: n };
  }
  function icsBox(btn) {
    var host = btn.parentNode, box = host.nextElementSibling && host.nextElementSibling.classList.contains('kk-icsbox') ? host.nextElementSibling : null;
    if (box) { box.remove(); btn.setAttribute('aria-expanded', 'false'); return; }
    var id = 'kk-icsd-' + Math.random().toString(36).slice(2, 7);
    box = document.createElement('div'); box.className = 'kk-icsbox';
    box.innerHTML = '<label for="' + id + '"><b>Week starting (Monday)</b></label><input type="date" id="' + id + '" value="' + isoDay(nextMonday()) + '">'
      + '<p class="kk-small">Each dish becomes a cooking reminder that ends at mealtime: one dish a day at 6 PM dinner, two at 12 noon and 6 PM, three adds a 7:30 AM breakfast. Each event links to its recipe. Move any of them in your calendar after.</p>'
      + '<button type="button" class="kk-btn" data-kk-icsgo>Download calendar file (.ics)</button><p class="kk-small" role="status" aria-live="polite"></p>'
      + '<p class="kk-small">iPhone: tap <b>Add All</b>. Android: open the downloaded file with Google Calendar or your calendar app. Nothing is sent anywhere; the file is made on this device.</p>';
    host.parentNode.insertBefore(box, host.nextSibling); btn.setAttribute('aria-expanded', 'true'); $('input', box).focus();
    $('[data-kk-icsgo]', box).addEventListener('click', function () {
      var v = $('input', box).value.split('-'), st = $('[role=status]', box);
      if (v.length !== 3) { st.textContent = 'Pick a date first.'; return; }
      var start = new Date(+v[0], +v[1] - 1, +v[2]); start.setDate(start.getDate() - ((start.getDay() + 6) % 7));
      var c = makeIcs(start); if (!c.n) { st.textContent = 'Your week has no dishes yet.'; return; }
      var name = 'kidney-kitchen-week-' + isoDay(start) + '.ics', ios = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
      if (ios) location.href = 'data:text/calendar;charset=utf-8,' + encodeURIComponent(c.text);
      else { var a = document.createElement('a'), u = URL.createObjectURL(new Blob([c.text], { type: 'text/calendar;charset=utf-8' })); a.href = u; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(u); }, 4000); }
      st.textContent = c.n + (c.n === 1 ? ' cooking reminder' : ' cooking reminders') + ' for the week of ' + start.toLocaleDateString('en-US', { month: 'long', day: 'numeric' }) + ' saved as ' + name + '.';
    });
  }
  // Small dish photo for the week lists (240 px wide, about 6 KB; decorative, the link text names the dish)
  function wthumb(r) { return r.image ? '<img class="kk-wthumb" src="/images/kitchen/' + r.image + '-240.webp" alt="" width="240" height="160" loading="lazy" decoding="async">' : '<span class="kk-wthumb kk-wthumb-none" aria-hidden="true"></span>'; }
  function wtitle(r) { return '<span class="kk-wtt">' + (r.no ? '<small>' + num(r) + '</small>' : '') + '<span>' + esc(r.title) + '</span></span>'; }
  function weekSheet(trigger) {
    var old = $('.kk-sheet'); if (old) return;
    var back = document.createElement('div'); back.className = 'kk-sback';
    var sh = document.createElement('div'); sh.className = 'kk kk-sheet kk-noprint'; sh.setAttribute('role', 'dialog'); sh.setAttribute('aria-modal', 'true'); sh.setAttribute('aria-labelledby', 'kk-sht');
    var onLanding = !!$('[data-kk-landing] #kk-week');
    function render() {
      var P = getPlan(), n = planCount(P);
      var days = P.days.map(function (l, d) {
        var rows = l.map(function (s, j) { var r = D.recipes[s]; return r ? '<li><a href="/kidney-kitchen/' + r.slug + '">' + wthumb(r) + wtitle(r) + '</a><button type="button" class="kk-x" data-sdel="' + d + ':' + j + '" aria-label="Remove ' + esc(r.title) + ' from ' + DAYS[d] + '">✕</button></li>' : ''; }).join('');
        return rows ? '<div class="kk-sday"><h3>' + DAYS[d] + '</h3><ul>' + rows + '</ul></div>' : '';
      }).join('');
      sh.innerHTML = '<div class="kk-shead"><div><h2 id="kk-sht">My week</h2><span class="kk-small">' + n + (n === 1 ? ' dish' : ' dishes') + ' · cooking for ' + P.people + (P.hd ? ', ' + P.hd + ' on dialysis' : '') + '</span></div><button type="button" class="kk-dclose" data-sclose aria-label="Close my week">×</button></div>'
        + '<div class="kk-sbody">' + (days || '<p class="kk-lead">No dishes yet. Tap <b>Add to my week</b> on any recipe card or recipe page.</p>') + '</div>'
        + '<div class="kk-sact"><a class="kk-btn" href="/kidney-kitchen/#week" data-sweek>' + (onLanding ? 'Open the full planner' : 'Open the full planner and day totals') + '</a>'
        + (n ? '<button type="button" class="kk-btn alt" data-slist>Make my grocery list</button><button type="button" class="kk-btn alt" data-kk-ics aria-expanded="false">Add to my calendar</button>' : '') + '</div>';
    }
    function close() { planHooks.splice(planHooks.indexOf(render), 1); sh.remove(); back.remove(); document.removeEventListener('keydown', key); document.documentElement.classList.remove('kk-sopen'); if (trigger && trigger.focus) trigger.focus({ preventScroll: true }); }
    function key(e) {
      if (e.key === 'Escape') { close(); return; }
      if (e.key !== 'Tab') return; var f = $$('a[href],button,input', sh).filter(function (x) { return !x.disabled && x.offsetParent !== null; }); if (!f.length) return;
      if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    }
    sh.addEventListener('click', function (e) {
      var b = e.target.closest('a,button'); if (!b) return;
      if (b.hasAttribute('data-sclose')) close();
      else if (b.hasAttribute('data-sdel')) { var a = b.getAttribute('data-sdel').split(':'), P = getPlan(); P.days[+a[0]].splice(+a[1], 1); savePlan(P); var nx = $('[data-sdel]', sh) || $('[data-sclose]', sh); nx.focus(); }
      else if (b.hasAttribute('data-slist')) weekToGrocery();
      else if (b.hasAttribute('data-kk-ics')) icsBox(b);
      else if (b.hasAttribute('data-sweek') && onLanding) { e.preventDefault(); close(); var w = $('#week'); if (w) w.scrollIntoView({ behavior: 'smooth' }); }
    });
    back.addEventListener('click', close);
    render(); planHooks.push(render);
    document.body.appendChild(back); document.body.appendChild(sh); document.documentElement.classList.add('kk-sopen');
    document.addEventListener('keydown', key); $('[data-sclose]', sh).focus();
  }
  function initWeekUI() {
    if (!$('[data-kk-landing], [data-kk-recipe], [data-kk-grocery]')) return;
    var t = document.createElement('button'); t.type = 'button'; t.className = 'kk kk-tray kk-noprint empty'; t.setAttribute('aria-haspopup', 'dialog');
    t.innerHTML = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><path d="M4 6h16v14H4zM4 10h16M8 3v5M16 3v5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span>My week</span><b class="kk-tn"></b>';
    document.body.appendChild(t); t.addEventListener('click', function () { weekSheet(t); });
    var wk = $('[data-kk-landing] #week');
    if (wk && window.IntersectionObserver) new IntersectionObserver(function (es) { t.classList.toggle('away', es[0].isIntersecting); }).observe(wk);
    document.addEventListener('click', function (e) {
      var b = e.target.closest('[data-kk-addweek], #kk-week.kk-btn, [data-kk-ics]'); if (!b || b.closest('.kk-sheet')) return;
      if (b.hasAttribute('data-kk-ics')) { icsBox(b); return; }
      var slug = b.getAttribute('data-kk-addweek') || (b.closest('[data-kk-recipe]') || {}).getAttribute && b.closest('[data-kk-recipe]').getAttribute('data-kk-recipe');
      if (!slug || !D.recipes[slug]) return; e.preventDefault();
      if (dayOf(slug) >= 0) { weekSheet(b); return; }
      addToWeek(slug); t.classList.remove('pulse'); void t.offsetWidth; t.classList.add('pulse');
    });
    var lastY = window.scrollY, tk = false; // phones: slide away while scrolling down, back on scrolling up, like the site's bottom dock
    window.addEventListener('scroll', function () { if (tk) return; tk = true; requestAnimationFrame(function () { tk = false; var y = window.scrollY, dy = y - lastY; if (Math.abs(dy) < 8) return; t.classList.toggle('down', dy > 0 && y > 200 && window.innerWidth <= 640); lastY = y; }); }, { passive: true });
    window.addEventListener('storage', function (e) { if (e.key === PLAN_KEY || e.key === LIST_KEY) planChanged(); });
    planHooks.push(syncWeekUI); syncWeekUI();
  }
  function pantry() { return jget(PANTRY_KEY, {}); }
  function haveCountNote(root) {
    var el = $('#kk-havehint', root); if (!el) return;
    var c = $$('#kk-ing .kk-have', root), h = c.filter(function (x) { return x.checked; }).length;
    el.innerHTML = 'Tick what you already have at home. Unticked items go on your grocery list when you tap <b>Add to grocery list</b>.' + (h ? ' <span class="kk-hvn">You have ' + h + ' of ' + c.length + '; ' + (c.length - h) + ' to buy.</span>' : '');
  }
  function initHave(root) {
    var ul = $('#kk-ing', root); if (!ul) return;
    ul.addEventListener('change', function (e) {
      var k = e.target.getAttribute && e.target.getAttribute('data-have'); if (k === null || k === undefined) return;
      var p = pantry(); if (e.target.checked) p[k] = 1; else delete p[k]; jset(PANTRY_KEY, p);
      $$('#kk-ing .kk-have', root).forEach(function (x) { if (x.getAttribute('data-have') === k) { x.checked = e.target.checked; x.closest('li').classList.toggle('have', x.checked); } });
      haveCountNote(root);
    });
  }
  var LOC = { 'Karne at isda': 'Freezer', 'Gulay': 'Fridge', 'Prutas': 'Fridge', 'Bigas at pantry': 'Shelf', 'Pantry': 'Shelf' };
  var LOC_FIX = { 'Fresh milk': 'Fridge', 'Plain yogurt': 'Fridge', 'Firm tofu (tokwa)': 'Fridge', 'Eggs': 'Fridge', 'Eggs (for whites)': 'Fridge', 'Green peas (frozen)': 'Freezer', 'Coconut milk': 'Shelf', 'Grated coconut': 'Fridge', 'Garlic': 'Shelf', 'Red onion': 'Shelf' };
  function locOf(i) { return LOC_FIX[i.buy_label] || LOC[i.section || 'Pantry'] || 'Shelf'; }
  function mainItems(r) { // what you would have to buy for one batch: 40 g or more and not a seasoning
    var seen = {}, out = [];
    potList(r, r.servings, 0).forEach(function (x) { var k = x.i.buy_label; if (k && !seen[k] && x.bought >= 40 && x.i.section && x.i.section !== 'Pantry' && !x.i.liquid) { seen[k] = 1; out.push(k); } });
    return out;
  }
  function haveCount(r, pt) { var m = mainItems(r); return { have: m.filter(function (k) { return pt[k]; }).length, of: m.length, missing: m.filter(function (k) { return !pt[k]; }) }; }

  // Cook mode pictures: drawings for the steps (assets/kidney-kitchen-cook.js, built by tools/kitchen/build_cook_pics.py).
  // Fetched only when Cook mode is about to open, never with the page. Cook mode opens at once and works without them.
  var PICV = '20261223f', PICS = 0; // PICS: 0 not asked for, 1 loading, 2 ready, 3 failed
  function cookPics(done) {
    if (PICS > 1) return done && done();
    if (done) document.addEventListener('kk-cook-pics', done, { once: true });
    if (PICS) return;
    PICS = 1; var s = document.createElement('script'), end = function (n) { PICS = n; document.dispatchEvent(new Event('kk-cook-pics')); };
    s.src = '/assets/kidney-kitchen-cook.js?v=' + PICV; s.onload = function () { end(window.RCMCookPics ? 2 : 3); }; s.onerror = function () { end(3); };
    document.head.appendChild(s);
    var c = document.createElement('style');
    c.textContent = '.kk-cook-body .kk-cp{aspect-ratio:320/172;width:100%;max-width:460px;margin:0 auto 18px;border-radius:14px;background:#eef4f1;overflow:hidden}.kk-cp svg{display:block;width:100%;height:100%}' +
      '.kk-cook-body .kk-cp-s{float:right;width:112px;margin:0 0 6px 14px;border-radius:10px}.kk-cook-body ol>li:has(>.kk-cp-s){display:flow-root list-item}' +
      '@media (min-width:900px){.kk-cook-body.kk-cp-side{padding-left:max(20px,calc((100vw - 1080px)/2));padding-right:max(20px,calc((100vw - 1080px)/2))}.kk-cp-side>.kk-cp{float:left;width:440px;margin:6px 0 0}.kk-cp-side>:not(.kk-cp){margin-left:484px}}' +
      'html[data-theme="dark"] .kk-cp{background:#c9d5d0}';
    document.head.appendChild(c);
  }
  function cookMode(root, r) {
    var at = function (sel) { var all = $$(sel, root); return function (li) { return all.indexOf(li); }; }; // place among all steps, hidden variants included
    var sIx = $$('.kk-steps > li:not([hidden])', root).map(at('.kk-steps > li')), mIx = $$('.kk-mise li:not([hidden])', root).map(at('.kk-mise > li'));
    var steps = $$('.kk-steps > li:not([hidden])', root).map(function (li) { return li.innerHTML; });
    var first = '<h3>Before you start</h3><ul class="kk-ckl">' + $$('#kk-ing li', root).map(function (li) { return '<li>' + li.innerHTML.replace(/<input[^>]*>/, '') + '</li>'; }).join('') + '</ul><ol>' + $$('.kk-mise li:not([hidden])', root).map(function (li) { return '<li>' + li.innerHTML + '</li>'; }).join('') + '</ol>';
    var m = me(), last = '<h3>Plate it and enjoy</h3><p>' + esc(r.chef_note) + '</p><p><b>How did it turn out?</b></p><div class="kk-stars" role="group" aria-label="Rate this recipe">' + [1, 2, 3, 4, 5].map(function (n) { return '<button type="button" data-star="' + n + '" aria-label="' + n + ' star' + (n > 1 ? 's' : '') + '" aria-pressed="' + ((m.stars[r.slug] || 0) >= n) + '">' + ((m.stars[r.slug] || 0) >= n ? '★' : '☆') + '</button>'; }).join('') + '</div>';
    var pages = [first].concat(steps, [last]), ix = 0, lock = null, prevFocus = document.activeElement;
    var ov = document.createElement('div'); ov.className = 'kk-cook'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true'); ov.setAttribute('aria-label', 'Cook mode: ' + r.title);
    ov.innerHTML = '<div class="kk-cook-top"><span class="kk-cook-t">' + esc(ntitle(r)) + '</span><span class="kk-cook-n" aria-live="polite"></span><button type="button" class="kk-cook-x" aria-label="Close cook mode">✕</button></div><div class="kk-cook-bar"><i></i></div><div class="kk-cook-body" tabindex="-1"></div><div class="kk-cook-nav"><button type="button" class="kk-btn alt" data-go="-1">← Back</button><button type="button" class="kk-btn" data-go="1">Next step →</button></div>';
    document.body.appendChild(ov); document.documentElement.classList.add('kk-cooking');
    function pics() { // fill (or take away) the picture boxes of the page on screen
      if (!ov.isConnected || PICS < 2) return;
      var P = PICS === 2 && window.RCMCookPics, k = (P && P.steps.r[r.slug]) || [[], []], body = $('.kk-cook-body', ov);
      var draw = function (n) { var key = P && P.steps.k[n]; return key ? P.draw(key) : ''; };
      if (ix === 0) return $$('ol > li', body).forEach(function (li, i) { var s = draw(k[1][mIx[i]]); if (s && !$('.kk-cp', li)) li.insertAdjacentHTML('afterbegin', '<div class="kk-cp kk-cp-s" aria-hidden="true">' + s + '</div>'); });
      var box = $('.kk-cp', body), svg = box && draw(k[0][sIx[ix - 1]]); if (!box) return;
      if (svg) box.innerHTML = svg; else { box.remove(); body.classList.remove('kk-cp-side'); }
    }
    function show() {
      var step = ix > 0 && ix < pages.length - 1 && PICS !== 3;
      $('.kk-cook-body', ov).innerHTML = (step ? '<div class="kk-cp" aria-hidden="true"></div>' : '') + pages[ix]; $('.kk-cook-body', ov).scrollTop = 0;
      $('.kk-cook-body', ov).classList.toggle('kk-cp-side', step); pics();
      $('.kk-cook-n', ov).textContent = ix === 0 ? 'Get ready' : ix === pages.length - 1 ? 'Done' : 'Step ' + ix + ' of ' + steps.length;
      $('.kk-cook-bar i', ov).style.width = (ix / (pages.length - 1) * 100) + '%';
      $('[data-go="-1"]', ov).disabled = ix === 0;
      $('[data-go="1"]', ov).textContent = ix === pages.length - 1 ? 'Close' : ix === 0 ? 'Start cooking →' : 'Next step →';
      $('.kk-cook-body', ov).focus();
    }
    function close() {
      if (lock) { try { lock.release(); } catch (e) {} } document.removeEventListener('keydown', key); document.removeEventListener('visibilitychange', relock);
      ov.remove(); document.documentElement.classList.remove('kk-cooking'); if (prevFocus && prevFocus.focus) prevFocus.focus();
    }
    function go(d) { if (ix + d >= pages.length) return close(); ix = Math.max(0, Math.min(pages.length - 1, ix + d)); show(); }
    function key(e) { if (e.key === 'Escape') close(); else if (e.key === 'ArrowRight') go(1); else if (e.key === 'ArrowLeft') go(-1); else if (e.key === 'Tab') { var f = $$('button:not([disabled])', ov); if (!f.length) return; var a = f[0], z = f[f.length - 1]; if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); } } }
    function relock() { if (document.visibilityState === 'visible' && navigator.wakeLock) navigator.wakeLock.request('screen').then(function (l) { lock = l; }).catch(function () {}); }
    ov.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      if (b.classList.contains('kk-cook-x')) close();
      else if (b.hasAttribute('data-go')) go(+b.getAttribute('data-go'));
      else if (b.hasAttribute('data-star')) { setStars(r.slug, +b.getAttribute('data-star')); $$('[data-star]', ov).forEach(function (s) { var on = +s.getAttribute('data-star') <= (me().stars[r.slug] || 0); s.textContent = on ? '★' : '☆'; s.setAttribute('aria-pressed', String(on)); }); pages[pages.length - 1] = $('.kk-cook-body', ov).innerHTML; syncBox(root, r); }
    });
    var sx = null; ov.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
    ov.addEventListener('touchend', function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 70) go(dx < 0 ? 1 : -1); sx = null; });
    document.addEventListener('keydown', key); document.addEventListener('visibilitychange', relock); relock();
    show(); cookPics(pics);
  }
  function setStars(slug, n) { var m = me(); if (m.stars[slug] === n) delete m.stars[slug]; else m.stars[slug] = n; jset(ME_KEY, m); }
  function syncBox(root, r) {
    var m = me(), fb = $('#kk-fav', root), n = m.stars[r.slug] || 0;
    if (fb) { fb.setAttribute('aria-pressed', String(!!m.fav[r.slug])); fb.textContent = m.fav[r.slug] ? '♥ Saved' : '♡ Save'; }
    $$('#kk-stars [data-star]', root).forEach(function (s) { var on = +s.getAttribute('data-star') <= n; s.textContent = on ? '★' : '☆'; s.setAttribute('aria-pressed', String(on)); });
  }
  function recipeBox(root, r) {
    var m = me(); m.seen[r.slug] = Date.now(); jset(ME_KEY, m); syncBox(root, r);
    ['pointerover', 'pointerdown', 'focusin'].forEach(function (n) { root.addEventListener(n, function (e) { if (!PICS && e.target.closest && e.target.closest('#kk-cook')) cookPics(); }, { passive: true }); });
    root.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      if (b.id === 'kk-cook') cookMode(root, r);
      else if (b.id === 'kk-fav') { var m2 = me(); if (m2.fav[r.slug]) delete m2.fav[r.slug]; else m2.fav[r.slug] = Date.now(); jset(ME_KEY, m2); syncBox(root, r); }
      else if (b.hasAttribute('data-star') && b.closest('#kk-stars')) { setStars(r.slug, +b.getAttribute('data-star')); syncBox(root, r); }
    });
  }

  // Landing: search bar stays pinned under the site header and page menu while the recipes scroll
  function stickSearch(root) {
    var bar = $('#kk-searchbar', root); if (!bar) return;
    var tick = false;
    function clear(c) { return !c || c === 'transparent' || c === 'rgba(0, 0, 0, 0)'; }
    function paint() {
      var c = getComputedStyle(document.body).backgroundColor;
      if (clear(c)) c = getComputedStyle(document.documentElement).backgroundColor;
      bar.style.backgroundColor = clear(c) ? '#fff' : c;
    }
    function place() {
      tick = false; var top = 0;
      $$('.site-header, .nav-strip').forEach(function (e) {
        var p = getComputedStyle(e).position; if (p !== 'sticky' && p !== 'fixed') return;
        var b = e.getBoundingClientRect(); if (b.height && b.bottom > top && b.top < 140) top = b.bottom;
      });
      top = Math.max(0, Math.round(top));
      bar.style.top = top + 'px';
      var r = bar.getBoundingClientRect(); bar.classList.toggle('is-stuck', r.top <= top + 1 && window.scrollY > 0);
    }
    function req() { if (!tick) { tick = true; requestAnimationFrame(place); } }
    window.addEventListener('scroll', req, { passive: true }); window.addEventListener('resize', req);
    new MutationObserver(function () { paint(); setTimeout(paint, 300); req(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme', 'data-shade', 'class'] });
    paint(); setTimeout(paint, 600); place();
  }

  // Landing: smart lists, combined search and pantry rules
  function num(r) { return r && r.no ? 'No. ' + ('00' + r.no).slice(-3) : ''; }
  function ntitle(r) { return (r.no ? num(r) + ' · ' : '') + r.title; }
  function extrasOk(r, fl) {
    var g = function (n) { var e = $('[name=' + n + ']', fl) || $('#kk-searchbar [name=' + n + ']'); return e ? e.value : ''; };
    var list = g('list'), q = g('q').trim().toLowerCase(), m = me();
    if (list === 'fav' && !m.fav[r.slug]) return false;
    if (list === 'top' && !m.stars[r.slug]) return false;
    if (list === 'recent' && !m.seen[r.slug]) return false;
    if (list === 'pantry') { var h = haveCount(r, pantry()), miss = h.of - h.have; if (!h.have || miss > 2 || miss > h.have) return false; }
    var qn = q.match(/^(?:no\.?\s*|#)?0*(\d{1,4})$/);
    if (qn) return +qn[1] === r.no;
    if (q) {
      var hay = [r.title, r.title_tl, r.kicker, r.cuisine, r.style, (r.flavor || {}).name].concat(r.ingredients.map(function (i) { return i.label; })).join(' ').toLowerCase();
      if (!q.split(/\s+/).every(function (w) { return hay.indexOf(w) >= 0; })) return false;
    }
    var c = null, lim = function (n, k) { var v = +g(n); if (!v) return true; c = c || compute(r, plateFor(profile()), true); return !c.unk[k].length && c.t[k] <= v; };
    if (!lim('kmax', 'potassium') || !lim('pmax', 'phosphorus') || !lim('namax', 'sodium')) return false;
    var tm = +g('tmax'); if (tm && r.time.prep + r.time.cook > tm) return false;
    return true;
  }
  function smartSort(fl, root) {
    var list = ($('[name=list]', fl) || {}).value, m = me(), wrap = $('.kk-cards', root); if (!wrap || !list || list === 'pantry') return;
    var key = list === 'fav' ? function (s) { return -(m.fav[s] || 0); } : list === 'top' ? function (s) { return -(m.stars[s] || 0); } : function (s) { return -(m.seen[s] || 0); };
    $$('[data-kk-card]', wrap).sort(function (a, b) { return key(a.getAttribute('data-kk-card')) - key(b.getAttribute('data-kk-card')); }).forEach(function (el) { wrap.appendChild(el); });
  }
  function cardBox(r) {
    var m = me(), bits = [];
    if (m.fav[r.slug]) bits.push('<span class="kk-heart" aria-label="Saved">♥</span>');
    if (m.stars[r.slug]) bits.push('<span class="kk-cstars" aria-label="Your rating: ' + m.stars[r.slug] + ' of 5">' + starsHtml(m.stars[r.slug]) + '</span>');
    var pt = pantry(); if (Object.keys(pt).length) { var h = haveCount(r, pt); bits.push('<span class="kk-small">At home: ' + h.have + ' of ' + h.of + ' main ingredients</span>'); }
    return bits.length ? '<div class="kk-mybox">' + bits.join(' ') + '</div>' : '';
  }

  // Landing: week plan
  function initWeek(root) {
    var box = $('#kk-week', root); if (!box || box.tagName !== 'DIV') return;
    var opts = '<option value="">+ Add a dish…</option>' + Object.keys(D.recipes).map(function (s) { return D.recipes[s]; }).sort(function (a, b) { return (a.no || 0) - (b.no || 0); }).map(function (r) { return '<option value="' + r.slug + '">' + esc(ntitle(r)) + '</option>'; }).join('');
    function render() {
      var P = getPlan(), p = profile(), plate = plateFor(p), prof = (p && ownPlate(p) === plate) ? p : EXAMPLES[plate === 'hd' ? 'hd' : 'nd'], t = kTargets(prof);
      var lim = { potassium: t.potassium && t.potassium.restrict ? t.potassium.max : null, phosphorus: t.phosphorus && t.phosphorus.restrict ? t.phosphorus.max : null, sodium: t.sodium ? t.sodium.max : null, protein: t.protein ? t.protein.hi : null };
      var html = P.days.map(function (list, d) {
        var tot = { potassium: 0, phosphorus: 0, sodium: 0, protein: 0 }, unk = false;
        var rows = list.map(function (slug, j) {
          var r = D.recipes[slug]; if (!r) return '';
          var c = compute(r, plate, true); Object.keys(tot).forEach(function (k) { tot[k] += c.t[k]; if (c.unk[k].length) unk = true; });
          return '<li><a href="/kidney-kitchen/' + r.slug + (PLATE ? '?plate=' + PLATE : '') + '">' + wthumb(r) + wtitle(r) + '</a><button type="button" class="kk-x" data-del="' + d + ':' + j + '" aria-label="Remove ' + esc(r.title) + ' from ' + DAYS[d] + '">✕</button></li>';
        }).join('');
        var meters = list.length ? '<div class="kk-wtot">' + [['potassium', 'K', 'mg'], ['phosphorus', 'P', 'mg'], ['sodium', 'Na', 'mg'], ['protein', 'Protein', 'g']].map(function (x) {
          var v = tot[x[0]], L = lim[x[0]], pct = L ? v / L : 0, cls = !L ? '' : pct > 0.85 ? 'high' : pct > 0.6 ? 'caution' : 'ok';
          return '<span class="kk-wm ' + cls + '" title="' + (L ? 'Daily target ' + fmt(L) + ' ' + x[2] : 'No set limit') + '"><b>' + x[1] + '</b> ' + (unk ? 'at least ' : '') + fmt(v) + (L ? ' / ' + fmt(L) : '') + ' ' + x[2] + '</span>';
        }).join('') + '</div>' : '<p class="kk-small">No dishes yet.</p>';
        return '<div class="kk-day"><h3>' + DAYS[d] + '</h3><ul>' + rows + '</ul>' + meters + (list.length < 3 ? '<select data-add="' + d + '" aria-label="Add a dish to ' + DAYS[d] + '">' + opts + '</select>' : '') + '</div>';
      }).join('');
      $('#kk-wgrid', box).innerHTML = html;
      $('#kk-wnote', box).innerHTML = 'Totals are for the dishes listed, one ' + { nd: 'pre-dialysis', hd: 'dialysis', family: 'family' }[plate] + ' plate each with 1 cup of rice, against ' + (prof === p ? 'your' : 'the example patient\'s') + ' daily targets. Breakfast, snacks and drinks add more, so leave room: amber means over 60% of the day, red over 85%.';
      $('#kk-wpeople', box).value = P.people; $('#kk-whd', box).value = P.hd;
    }
    box.addEventListener('change', function (e) {
      var s = e.target, P = getPlan();
      if (s.hasAttribute('data-add') && s.value) { P.days[+s.getAttribute('data-add')].push(s.value); }
      else if (s.id === 'kk-wpeople') P.people = Math.max(1, Math.min(16, +s.value || 1));
      else if (s.id === 'kk-whd') P.hd = Math.max(0, Math.min(P.people, +s.value || 0));
      else return;
      savePlan(P);
    });
    box.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return; var P = getPlan();
      if (b.hasAttribute('data-del')) { var a = b.getAttribute('data-del').split(':'); P.days[+a[0]].splice(+a[1], 1); savePlan(P); }
      else if (b.id === 'kk-wclear') savePlan({ days: [[], [], [], [], [], [], []], people: P.people, hd: P.hd });
      else if (b.id === 'kk-wlist') weekToGrocery();
    });
    planHooks.push(render); render();
    return render;
  }

  // Grocery page: pantry check
  function initPantry(root, after) {
    var box = $('#kk-pantry', root); if (!box) return;
    var all = {}; Object.keys(D.recipes).forEach(function (s) { D.recipes[s].ingredients.forEach(function (i) { if (i.buy_label && i.buy_label !== 'None' && !all[i.buy_label]) all[i.buy_label] = locOf(i); }); });
    var pt = pantry(), html = ['Fridge', 'Freezer', 'Shelf'].map(function (loc) {
      var ks = Object.keys(all).filter(function (k) { return all[k] === loc; }).sort();
      var have = ks.filter(function (k) { return pt[k]; }).length;
      return '<details' + (loc === 'Fridge' ? ' open' : '') + '><summary><b>' + { Fridge: 'Fridge', Freezer: 'Freezer', Shelf: 'Shelf and cupboard' }[loc] + '</b> <span class="kk-small">' + have + ' of ' + ks.length + ' at home</span></summary><div class="kk-checks">' + ks.map(function (k) { return '<label><input type="checkbox" data-pantry="' + esc(k) + '"' + (pt[k] ? ' checked' : '') + '> ' + esc(k) + '</label>'; }).join('') + '</div></details>';
    }).join('');
    $('#kk-pbody', box).innerHTML = html;
    box.addEventListener('change', function (e) {
      var k = e.target.getAttribute('data-pantry'); if (k === null) return; var p2 = pantry();
      if (e.target.checked) p2[k] = 1; else delete p2[k]; jset(PANTRY_KEY, p2);
      var d = e.target.closest('details'), c = $$('input', d), h = c.filter(function (x) { return x.checked; }).length; $('summary .kk-small', d).textContent = h + ' of ' + c.length + ' at home';
      if (after) after();
    });
  }

  // ── Grocery list ──
  function getList() { try { var x = JSON.parse(localStorage.getItem(LIST_KEY) || 'null'); return Array.isArray(x) ? x : null; } catch (e) { return null; } }
  function setList(x) { try { localStorage.setItem(LIST_KEY, JSON.stringify(x)); } catch (e) {} }
  function addToList(slug, servings, hd, ons, base) {
    var L = getList() || [], f = L.filter(function (x) { return x.slug === slug; })[0];
    if (f) { f.servings = servings; f.hd = hd; if (ons) f.ons = ons; else delete f.ons; } else { f = { slug: slug, servings: servings, hd: hd }; if (ons) f.ons = ons; L.push(f); }
    if (base) f.base = base; else delete f.base;
    setList(L);
  }
  var SAMPLE = [{ slug: 'tinolang-manok-sayote', servings: 4, hd: 1 }, { slug: 'thai-basil-chicken-green-beans', servings: 4, hd: 1 }];
  var SECTIONS = ['Karne at isda', 'Gulay', 'Prutas', 'Bigas at pantry', 'Pantry'];
  function eggNote(x) { // which of the eggs to buy go only to whites or only to yolks
    if (!x.eggs) return ''; var c = function (v) { return v > 0.05 ? Math.max(1, Math.ceil(v - 0.05)) : 0; }, n = c(x.eggs.n), w = c(x.eggs.w), y = c(x.eggs.y), p = [];
    if (w) p.push(w >= n ? 'whites only' : w + ' for whites only'); if (y) p.push(y >= n ? 'yolks only' : y + ' for yolks only');
    return ' · medium or large eggs' + (p.length ? ', ' + p.join(', ') : '');
  }
  function buyQty(x) {
    var g = x.bought, i = x.i;
    if (i.makes_cooked) return 'enough for ' + r0(g * i.makes_cooked) + ' g cooked';
    if (x.eggs) { var ne = Math.max(1, Math.ceil(x.eggs.n - 0.05)); return ne + (ne > 1 ? ' eggs' : ' egg'); }
    if (i.per_piece) { var n = Math.ceil(g / i.per_piece); return n + (n === 1 ? ' piece' : ' pieces'); }
    if (i.food === 'oil') return r0(g / 0.92) + ' mL (about ' + Math.max(1, Math.round(g / 13.6)) + ' tbsp)';
    var f = FOOD[i.food];
    if ((i.section || 'Pantry') === 'Pantry' && g < 40 && f && f.portions && f.portions.tsp) { var t = Math.max(0.25, Math.round(g / f.portions.tsp * 4) / 4); return 'about ' + String(t).replace('0.25', '¼').replace('0.5', '½').replace('0.75', '¾').replace(/^(\d+)\.25$/, '$1¼').replace(/^(\d+)\.5$/, '$1½').replace(/^(\d+)\.75$/, '$1¾') + ' tsp'; }
    if (g >= 950) return (Math.round(g / 100) / 10) + ' kg';
    if (g >= 100) return Math.ceil(g / 50) * 50 + ' g';
    if (g >= 20) return Math.ceil(g / 10) * 10 + ' g';
    return (Math.round(g * 10) / 10) + ' g';
  }
  function initGrocery(root) {
    var L = getList(), sample = !L || !L.length; if (sample) L = SAMPLE.slice();
    var checks = {}; try { checks = JSON.parse(localStorage.getItem(LIST_KEY + '-ticks') || '{}'); } catch (e) {}
    function render() {
      var agg = {}, order = [], plates = 0;
      $('#kk-plans', root).innerHTML = L.map(function (e, ix) {
        var r = D.recipes[e.slug]; if (!r) return '';
        plates += e.servings;
        return '<div class="kk-planrow"><a href="/kidney-kitchen/' + r.slug + '">' + esc(ntitle(r)) + '</a><span class="kk-step"><button type="button" data-ix="' + ix + '" data-d="-1" aria-label="Fewer plates">−</button><output>' + e.servings + '</output><button type="button" data-ix="' + ix + '" data-d="1" aria-label="More plates">+</button></span><span class="kk-small">plates, of which ' + e.hd + ' dialysis</span><span class="kk-step"><button type="button" data-ix="' + ix + '" data-h="-1" aria-label="Fewer dialysis plates">−</button><output>' + e.hd + '</output><button type="button" data-ix="' + ix + '" data-h="1" aria-label="More dialysis plates">+</button></span></div>';
      }).join('');
      L.forEach(function (e) {
        var r = D.recipes[e.slug]; if (!r) return;
        if (e.ons && r.ons) r = onsRecipe(r, e.ons);
        if (e.base && r.porridge && !e.hd) r = baseRecipe(r, e.base);
        potList(r, e.servings, e.hd).forEach(function (x) {
          var key = x.i.buy_label; if (!key) return;
          if (!agg[key]) { agg[key] = { i: x.i, g: 0, bought: 0, from: [] }; order.push(key); }
          agg[key].g += x.g; agg[key].bought += x.bought;
          if (EGG_G[x.i.food]) { var E = agg[key].eggs || (agg[key].eggs = { n: 0, w: 0, y: 0 }), pcs = x.bought / EGG_G[x.i.food]; E.n += pcs; if (x.i.food === 'egg_white') E.w += pcs; if (x.i.food === 'egg_yolk') E.y += pcs; } // one white or one yolk still means buying one egg
          if (agg[key].from.indexOf(ntitle(r)) < 0) agg[key].from.push(ntitle(r));
        });
      });
      order = order.filter(function (k) { return agg[k].bought > 0; }); // a plate-only extra (e.g. dialysis egg white) with no dialysis plates adds nothing to buy
      var total = 0, totalH = 0, unpriced = [], PT = pantry(), home = 0, gNcr = [], shelfG = []; var packT = 0, packP = 0, Ld = D.landers || {}; order.forEach(function (k) { if (PT[k]) return; var a = agg[k], i = a.i, e = (i.price && (Ld.by_price || {})[i.price]) || (Ld.by_label || {})[k], c = null; if (e) { var pg = e.unit === 'pc' ? e.qty * (i.per_piece || 50) : e.unit === 'L' ? e.qty * 1000 * (i.price === 'palm_oil_per_L' ? 0.92 : 1) : e.qty * 1000; c = Math.max(1, Math.ceil(a.bought / pg - 0.02)) * e.price; } else if (i.price) c = priceOf(i.price, a.bought, i.per_piece, null, k); if (c === null) return; if ((i.section || 'Pantry') === 'Pantry') packP += c; else packT += c; });
      var html = SECTIONS.map(function (sec) {
        var keys = order.filter(function (k) { return (agg[k].i.section || 'Pantry') === sec && !PT[k]; }); if (!keys.length) return '';
        return '<h3>' + sec + '</h3><ul>' + keys.map(function (k) {
          var a = agg[k], gv = a.i.price ? priceOf(a.i.price, a.bought, a.i.per_piece, gNcr, k) : null, ld = landersOf(a.i, a.bought), c = gv === null ? ld : ld === null ? gv : Math.min(gv, ld), ch = gv === null ? ld : ld === null ? gv : Math.max(gv, ld), ah = !!PT[k];
          if (gv === null && ld !== null && !ah) shelfG.push(k);
          if (ah) home++; else if (c === null) unpriced.push(k); else { total += c; totalH += ch; }
          var id = 'g-' + k.replace(/\W+/g, '-').toLowerCase(), on = !!checks[id] || ah;
          return '<li class="' + (on ? 'done' : '') + (ah ? ' home' : '') + '"><input type="checkbox" id="' + id + '"' + (on ? ' checked' : '') + ' aria-label="Got ' + esc(k) + '"><label class="gn" for="' + id + '">' + esc(k) + '<small>' + esc(a.from.join(' · ')) + (a.i.refuse ? ' · includes bones or shells' : '') + (a.i.price_note ? ' · ' + esc(a.i.price_note) : '') + esc(eggNote(a)) + '</small></label><span class="gq">' + buyQty(a) + '<small>' + (ah ? 'at home (pantry)' : c === null ? 'price not listed' : Math.abs(ch - c) < 0.5 ? '≈ ' + peso(c) : peso(c) + ' to ' + peso(ch)) + '</small></span></li>';
        }).join('') + '</ul>';
      }).join('');
      var hk = order.filter(function (k) { return PT[k]; }); home = hk.length;
      if (hk.length) html += '<details class="kk-athome"><summary>Already at home: ' + hk.length + (hk.length === 1 ? ' item' : ' items') + ', not on your list</summary><ul>' + hk.map(function (k) { return '<li class="home"><span class="gn">' + esc(k) + '<small>' + esc(agg[k].from.join(' · ')) + '</small></span><button type="button" class="kk-btn alt sm" data-unhave="' + esc(k) + '">I need to buy it</button></li>'; }).join('') + '</ul></details>';
      $('#kk-glist', root).innerHTML = html;
      $('#kk-gsum', root).innerHTML = '<div><small>Plates</small><b>' + plates + '</b></div><div><small>Ingredients used, market to supermarket</small><b>' + peso(total) + ' to ' + peso(totalH) + '</b></div><div><small>Per plate</small><b>' + peso(plates ? total / plates : 0) + ' to ' + peso(plates ? totalH / plates : 0) + '</b></div>' + '<div><small>If you buy whole supermarket packs</small><b>' + peso(packT) + '</b><small>retail pack sizes; you keep what is left. Pantry staples add ' + peso(packP) + ' if you have none.</small></div>' + (home ? '<div><small>Already at home</small><b>' + home + '</b><small>not counted in the cost</small></div>' : '');
      $('#kk-gnote', root).innerHTML = (sample ? '<b>Sample list:</b> both recipes for a household of 4 with one person on dialysis. Add recipes from their pages to make your own. ' : '') + 'Each item uses available market and shelf prices, including produce trimming. Market: ' + priceNote(gNcr) + ' These are retail prices in public markets, not farm-gate prices. Supermarket: Landers member prices and selected listings from Shop Suki, Healthy Options, Nishikiken, Pacific Bay and GMA Regional TV, checked ' + esc(fmtDate((D.landers || {}).checked)) + (shelfG.length ? '; Only shelf prices for ' + esc(shelfG.join(', ')) : '') + '. Sources: <a href="' + esc(D.priceUrl) + '" target="_blank" rel="noopener">DA daily NCR prices (PDF)</a>, <a href="' + esc(D.psa.url) + '" target="_blank" rel="noopener">PSA OpenSTAT retail prices</a>, <a href="https://www.landers.ph/" target="_blank" rel="noopener">Landers online store</a>. Prices change every week and month.' + (unpriced.length ? ' Not priced, no price found: ' + esc(unpriced.join(', ')) + '.' : '') + ' You may already have pantry items.' + regionPicker();
    }
    root.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      if (b.hasAttribute('data-ix')) {
        var x = L[+b.getAttribute('data-ix')];
        if (b.hasAttribute('data-d')) { x.servings = Math.max(1, Math.min(16, x.servings + +b.getAttribute('data-d'))); x.hd = Math.min(x.hd, x.servings); }
        if (b.hasAttribute('data-h')) x.hd = Math.max(0, Math.min(x.servings, x.hd + +b.getAttribute('data-h')));
        if (!sample) setList(L); render();
      } else if (b.hasAttribute('data-unhave')) { var uk = b.getAttribute('data-unhave'), pp = pantry(); delete pp[uk]; jset(PANTRY_KEY, pp); $$('#kk-pantry [data-pantry]', root).forEach(function (x) { if (x.getAttribute('data-pantry') === uk) x.checked = false; }); render();
      } else if (b.id === 'kk-gprint') window.print();
      else if (b.id === 'kk-gshare') shareList(b);
      else if (b.id === 'kk-gsend') { var gx = $('#kk-gexport', root), op = gx.hidden; gx.hidden = !op; b.setAttribute('aria-expanded', String(op)); if (op) $('[data-kk-copy]', gx).focus(); }
      else if (b.hasAttribute('data-kk-copy')) copyList(b.getAttribute('data-kk-copy'));
      else if (b.id === 'kk-gclear') { checks = {}; try { localStorage.removeItem(LIST_KEY + '-ticks'); } catch (e2) {} render(); }
    });
    root.addEventListener('change', function (e) {
      if (e.target.type !== 'checkbox' || !e.target.closest('#kk-glist')) return; checks[e.target.id] = e.target.checked; e.target.closest('li').classList.toggle('done', e.target.checked);
      try { localStorage.setItem(LIST_KEY + '-ticks', JSON.stringify(checks)); } catch (e2) {}
    });
    function listLines(notes) { // items still to buy (not ticked, not at home), one per line
      var out = []; if (notes) out.push('Kidney Kitchen grocery list');
      $$('.kk-glist > h3, .kk-glist > ul > li', root).forEach(function (el) {
        if (el.tagName === 'H3') { if (notes) out.push('', el.textContent); return; }
        if (el.classList.contains('done') || el.classList.contains('home')) return;
        out.push($('.gn', el).firstChild.textContent.trim() + ', ' + $('.gq', el).firstChild.textContent.trim());
      });
      return out.filter(function (x, i, a) { return !(notes && x === '' && (a[i + 1] === undefined || a[i + 1] === '')); });
    }
    function copyText(text) {
      if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
      return new Promise(function (ok, no) { var ta = document.createElement('textarea'); ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0'; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy') ? ok() : no(); } catch (e) { no(e); } ta.remove(); });
    }
    function copyList(kind) {
      var lines = listLines(kind === 'notes'), st = $('#kk-gxstat', root), items = lines.filter(function (x) { return /, /.test(x); }).length;
      if (!items) { st.textContent = 'Nothing left to buy: every item is ticked or at home.'; return; }
      copyText(lines.join('\n')).then(function () { st.textContent = 'Copied ' + items + (items === 1 ? ' item' : ' items') + '. ' + (kind === 'notes' ? 'Open Notes and paste.' : 'Open Reminders or Google Keep and paste.'); }, function () { st.textContent = 'Could not copy on this browser. Use Share on Viber or copy instead.'; });
    }
    function shareList(btn) {
      var lines = ['Kidney Kitchen grocery list'], dishes = L.map(function (e) { var r = D.recipes[e.slug]; return r ? ntitle(r) + ' (' + e.servings + ' plates)' : ''; }).filter(Boolean);
      if (dishes.length) lines.push('For: ' + dishes.join('; '));
      $$('.kk-glist h3, .kk-glist li:not(.home)', root).forEach(function (el) { if (el.tagName === 'H3') lines.push('', el.textContent.toUpperCase()); else lines.push('☐ ' + $('.gn', el).firstChild.textContent + ': ' + $('.gq', el).firstChild.textContent); });
      lines.push('', 'renalcarematters.com/kidney-kitchen/grocery-list');
      var text = lines.join('\n');
      if (navigator.share) navigator.share({ title: 'Grocery list', text: text }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(text).then(function () { btn.textContent = 'Copied ✓'; });
    }
    render(); onRegion.push(render);
    initPantry(root, render);
  }

  // ── Landing: profile form + cards ──
  function egfr(scr, age, sex) { // CKD-EPI 2021 race-free creatinine equation
    if (!scr || !age || !sex) return null; var f = sex === 'F', k = f ? 0.7 : 0.9, a = f ? -0.241 : -0.302;
    return 142 * Math.pow(Math.min(scr / k, 1), a) * Math.pow(Math.max(scr / k, 1), -1.2) * Math.pow(0.9938, age) * (f ? 1.012 : 1);
  }
  function stageFromEgfr(e) { return e >= 60 ? '2' : e >= 45 ? '3a' : e >= 30 ? '3b' : e >= 15 ? '4' : '5'; }
  var MAP = { healthy: 'none', '1': 'g1', '2': 'g1', '3a': 'g3a', '3b': 'g3b', '4': 'g4', '5': 'g5', HD: 'hd', PD: 'pd' }, BACK = { g1: '2', g3a: '3a', g3b: '3b', g4: '4', g5: '5', hd: 'HD', pd: 'PD', none: 'healthy' };
  var UO = { high: 800, low: 400, anuric: 100 };
  // Related guides: keep the best match first, rotate the rest once a day.
  function rotateRel() {
    $$('[data-kk-rotate]').forEach(function (ul) {
      var n = +ul.getAttribute('data-kk-rotate') || 3, li = $$('li', ul); if (li.length <= n) return;
      var keep = ul.closest('[data-kk-landing]') ? 0 : 1, pool = li.slice(keep), day = Math.floor(Date.now() / 864e5);
      var h = 0, ps = location.pathname; for (var j = 0; j < ps.length; j++) h = (h * 31 + ps.charCodeAt(j)) >>> 0;
      var seed = (day + h) % pool.length, pick = li.slice(0, keep);
      for (var i = 0; pick.length < n && i < pool.length; i++) pick.push(pool[(seed + i) % pool.length]);
      li.forEach(function (x) { x.hidden = pick.indexOf(x) < 0; });
    });
  }
  function psum(p) {
    var el = $('#kk-psumtxt'); if (!el) return;
    if (!p) { el.textContent = 'No profile yet. Recipe cards use an example patient with stage 4 CKD.'; return; }
    var t = null; try { t = N.targets(p); } catch (e) {}
    var x = prefs(), bits = [];
    if (t && t.stageLabel) bits.push(t.stageLabel);
    if (p.weight) bits.push(p.weight + ' kg');
    if (x.allergies && x.allergies.length) bits.push('allergic to ' + x.allergies.join(', ').replace(/_/g, ' '));
    if (x.diet) bits.push(x.diet);
    el.textContent = 'Saved on this device: ' + bits.join(' · ') + '. Recipe cards are checked against it.';
  }
  function initDrawer(root) {
    var d = $('#profile', root), bk = $('#kk-dback', root); if (!d || !d.classList.contains('kk-drawer')) return;
    var last = null, tabs = $$('[data-kk-drawer]', document);
    function open(e) {
      if (e) e.preventDefault(); if (d.classList.contains('open')) return;
      last = document.activeElement; d.classList.add('open'); d.setAttribute('aria-hidden', 'false'); bk.hidden = false;
      document.documentElement.classList.add('kk-dopen'); tabs.forEach(function (t) { t.setAttribute('aria-expanded', 'true'); });
      setTimeout(function () { var f = $('#p-stage', d) || d; f.focus({ preventScroll: true }); }, 60);
    }
    function close(e, keepFocus) {
      if (!d.classList.contains('open')) return;
      d.classList.remove('open'); d.setAttribute('aria-hidden', 'true'); bk.hidden = true;
      document.documentElement.classList.remove('kk-dopen'); tabs.forEach(function (t) { t.setAttribute('aria-expanded', 'false'); });
      if (location.hash === '#profile') history.replaceState(null, '', location.pathname + location.search);
      if (!keepFocus && last && last.focus) last.focus({ preventScroll: true });
    }
    tabs.forEach(function (t) { t.addEventListener('click', open); });
    $$('a[href="#profile"], a[href="/kidney-kitchen/#profile"]').forEach(function (a) { if (!d.contains(a)) a.addEventListener('click', open); });
    $$('[data-kk-dclose]', d).forEach(function (b) { b.addEventListener('click', function (e) { var a = b.getAttribute('href'); close(e, !!a); if (a) { e.preventDefault(); var t = $(a); if (t) { var h = 0; $$('.site-header').forEach(function (x) { var r = x.getBoundingClientRect(); if (r.bottom > h && r.top < 5) h = r.bottom; }); window.scrollTo({ top: t.getBoundingClientRect().top + window.scrollY - h - 12, behavior: 'smooth' }); } } }); });
    bk.addEventListener('click', close);
    document.addEventListener('keydown', function (e) {
      if (!d.classList.contains('open')) return;
      if (e.key === 'Escape') { close(); return; }
      if (e.key === 'Tab') {
        var f = $$('a[href],button,input,select,textarea', d).filter(function (x) { return !x.disabled && x.offsetParent !== null; });
        if (!f.length) return; var a = f[0], z = f[f.length - 1];
        if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
        else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
      }
    });
    if (location.hash === '#profile') open();
    window.addEventListener('hashchange', function () { if (location.hash === '#profile') open(); });
  }
  function initLanding(root) {
    var f = $('#kk-pform', root); if (!f) return;
    var v = function (id) { var e = $('#' + id, f); return e ? e.value : ''; };
    var s = profile();
    if (s) {
      var set = function (id, val) { var e = $('#' + id, f); if (e && val != null && val !== '') e.value = val; };
      set('p-stage', BACK[N.stageKey(s.stage)]); set('p-wt', s.weight); set('p-ht', s.height); set('p-sex', s.sex); set('p-age', s.age); set('p-sk', s.serumK); set('p-sp', s.serumP); set('p-scr', s.creatinine); set('p-act', s.activity); set('p-pstrat', s.proteinStrategy);
      if (s.urineOutput) set('p-uo', s.urineOutput >= 800 ? 'high' : s.urineOutput >= 200 ? 'low' : 'anuric');
      $('#p-dm', f).checked = !!s.diabetes; $('#p-hk', f).checked = !!s.hyperkalemia;
    }
    function read() {
      var st = v('p-stage');
      return { stage: MAP[st], weight: N.num(v('p-wt')) || undefined, height: N.num(v('p-ht')) || undefined, sex: v('p-sex') || undefined, age: N.num(v('p-age')) || undefined,
        serumK: v('p-sk') || undefined, serumP: v('p-sp') || undefined, creatinine: v('p-scr') || undefined, activity: v('p-act'),
        urineOutput: st === 'HD' ? UO[v('p-uo')] : undefined, proteinStrategy: /^(3a|3b|4|5)$/.test(st) ? v('p-pstrat') : undefined,
        diabetes: $('#p-dm', f).checked, hyperkalemia: $('#p-hk', f).checked || undefined };
    }
    function show() {
      var p = read(), st = v('p-stage');
      $('#p-uo-row', f).hidden = st !== 'HD'; $('#p-pstrat-row', f).hidden = !/^(3a|3b|4|5)$/.test(st);
      var d = [], ht = N.heightCm(p.height), wt = N.weightKg(p.weight);
      if (ht && wt) d.push('BMI ' + (wt / Math.pow(ht / 100, 2)).toFixed(1) + ' kg/m²');
      var e = egfr(N.num(p.creatinine), p.age, N.sexKey(p.sex));
      if (e) d.push('eGFR ' + r0(e) + ' mL/min/1.73 m² (CKD-EPI 2021)' + (st && !/HD|PD|healthy/.test(st) && stageFromEgfr(e) !== st && !(st === '1' && e >= 90) ? ': matches stage ' + stageFromEgfr(e) + ', you chose ' + st : ''));
      $('#p-derived', f).innerHTML = d.map(function (x) { return '<span>' + esc(x) + '</span>'; }).join('');
      if (!p.stage || !p.weight) { $('#p-targets', root).innerHTML = '<p class="kk-small">Choose your kidney status and weight to see your daily targets.</p>'; return; }
      var hpc = $('input[name=cond][value=hp]', f), t = hpTargets(N.targets(p), Object.assign({}, p, { conditions: { hp: hpc ? hpc.checked : !!rawPrefs().conditions.hp } })), act = v('p-act'), ek = t.energy;
      var en = ek ? (act === 'sedentary' ? ek.lo + '–' + r0((ek.lo + ek.hi) / 2) : act === 'active' ? r0((ek.lo + ek.hi) / 2) + '–' + ek.hi : ek.lo + '–' + ek.hi) : '?';
      var box = function (lab, val, sub) { return '<div><small>' + lab + '</small><b>' + val + '</b><small>' + esc(sub || '') + '</small></div>'; };
      $('#p-targets', root).innerHTML = '<div class="kk-targets">' +
        box('Energy', en + ' kcal', ek ? 'KDOQI 2020, 25–35 kcal/kg; activity moves you within the range' : '') +
        box('Protein', (t.protein.lo === t.protein.hi ? t.protein.lo : t.protein.lo + '–' + t.protein.hi) + ' g', t.protein.src) +
        box('Sodium', 'under ' + fmt(t.sodium.max) + ' mg', t.sodium.src) +
        box('Potassium', t.potassium.max ? 'about ' + fmt(t.potassium.max) + ' mg' : 'no set limit', t.potassium.src) +
        box('Phosphorus', t.phosphorus.max ? 'about ' + fmt(t.phosphorus.max) + ' mg' : 'no set limit', t.phosphorus.src) +
        box('Fluid', t.fluid.max ? fmt(t.fluid.max) + ' mL' : 'no routine limit', t.fluid.src) + '</div>';
    }
    // Dec 20 2026: the profile saves itself as soon as kidney status and weight are filled, so My Kidney-fit Score,
    // the cards and every recipe page follow each edit without a Save press (William: the score kept an old profile).
    function persist(msg) {
      var p = read(); if (!p.stage || !p.weight) return false;
      var px = rawPrefs(); ['allergies', 'diet', 'dislikes', 'conditions', 'texture'].forEach(function (k) { p[k] = px[k]; });
      p.save = true; N.saveProfile(p); $('#p-saved', f).textContent = msg; filter(); cards(); profileChanged(); return true;
    }
    var saveT = null;
    function autosave() { clearTimeout(saveT); saveT = setTimeout(function () { persist('Saved automatically on this device. Every recipe and the Nutrition Calculator use it.'); }, 350); }
    f.addEventListener('input', function () { show(); autosave(); }); f.addEventListener('change', function () { show(); autosave(); });
    f.addEventListener('submit', function (e) {
      e.preventDefault(); clearTimeout(saveT); if (!persist('Saved on this device. The Nutrition Calculator will use it too.')) show();
    });
    $('#p-clear', f).addEventListener('click', function () { N.clearProfile(); try { localStorage.removeItem(DIET_KEY); } catch (e) {} f.reset(); $('#p-saved', f).textContent = 'Cleared.'; show(); filter(); profileChanged(); });
    show();
    var df = $('#p-diet', f);
    if (df) {
      var x0 = prefs();
      $$('input[name=allergy]', df).forEach(function (c) { c.checked = x0.allergies.indexOf(c.value) >= 0; });
      $('#p-dietsel', df).value = x0.diet; $('#p-dislike', df).value = x0.dislikes;
      var onDiet = function () {
        savePrefs({ allergies: $$('input[name=allergy]', df).filter(function (c) { return c.checked; }).map(function (c) { return c.value; }), diet: $('#p-dietsel', df).value, dislikes: $('#p-dislike', df).value.trim() });
        cards(); filter();
      };
      $$('input[name=cond]', f).forEach(function (c) { c.checked = !!x0.conditions[c.value]; });
      if (!s) { $('#p-dm', f).checked = !!x0.conditions.dm; $('#p-hk', f).checked = !!x0.conditions.hk; }
      show();
      if ($('#p-texture', f)) $('#p-texture', f).value = x0.texture;
      var collect = function () {
        var cd = {}; $$('input[name=cond]', f).forEach(function (c) { if (c.checked) cd[c.value] = true; }); if ($('#p-dm', f).checked) cd.dm = true; if ($('#p-hk', f).checked) cd.hk = true;
        return { allergies: $$('input[name=allergy]', df).filter(function (c) { return c.checked; }).map(function (c) { return c.value; }), diet: $('#p-dietsel', df).value, dislikes: $('#p-dislike', df).value.trim(), conditions: cd, texture: $('#p-texture', f) ? $('#p-texture', f).value : 'regular' };
      };
      onDiet = function () { savePrefs(collect()); cards(); filter(); profileChanged(); };
      df.addEventListener('change', onDiet); $('#p-dislike', df).addEventListener('input', onDiet);
      $$('input[name=cond]', f).forEach(function (c) { c.addEventListener('change', onDiet); });
      if ($('#p-texture', f)) $('#p-texture', f).addEventListener('change', onDiet);
      // High potassium (conditions.hk) is kept the same way until the profile is complete. The example patient already has
      // potassium 5.6, so example scores do not move; the message says so.
      $('#p-hk', f).addEventListener('change', function () { var s0 = N.loadProfile(); if (s0 && s0.p) { s0.p.hyperkalemia = $('#p-hk', f).checked || undefined; N.saveProfile(s0.p); }
        onDiet();
        if (!s0) $('#p-saved', f).textContent = !$('#p-hk', f).checked ? '' : ISTL ? 'Naka-save. Ang sample score ay para na sa may mataas na potassium. Ilagay ang lagay ng bato at timbang ninyo para maging personal ang score.' : 'Saved. The sample scores already assume high potassium. Add your kidney status and weight to personalize the score.';
      });
      $('#p-dm', f).addEventListener('change', function () { var s0 = N.loadProfile(); if (s0 && s0.p) { s0.p.diabetes = $('#p-dm', f).checked; N.saveProfile(s0.p); }
        onDiet();
        if (!s0) $('#p-saved', f).textContent = !$('#p-dm', f).checked ? '' : ISTL ? 'Naka-save. Ipinapakita na ng mga resipe ang asukal at carbohydrate. Ilagay ang lagay ng bato at timbang ninyo para maging personal ang score.' : 'Saved. Recipes now show sugar and carbohydrate flags. Add your kidney status and weight to personalize the score.';
      });
    }
    function cards() {
      var p = profile(), x = prefs();
      psum(p);
      rank(p, x);
      $$('[data-kk-card]', root).forEach(function (el) { var r = D.recipes[el.getAttribute('data-kk-card')]; if (!r) return; var serving = selectedServing(r, p, PLATE); $('.kk-fitbox', el).innerHTML = cardBadge(r, p) + dietBadge(r, x, p) + cardBox(r) + (function (c, h) { return '<div class="kk-small" style="margin-top:4px">' + (c.thin ? 'Cost: no price found for ' + esc(c.major.join(', ')) : (c.major.length ? 'At least ' : '') + peso(c.per) + (Math.abs(h.per - c.per) < 0.5 ? '' : ' to ' + peso(h.per)) + (r.side ? ' per ' + ({ nd: 'pre-dialysis', hd: 'dialysis', family: 'family-size', mine: 'personalized' }[serving.plate] || '') + (serving.rice ? ' plate with rice' : ' plate without rice') : ' per serving')) + (c.major.length && !c.thin ? ' (no price for ' + esc(c.major.join(', ')) + ')' : '') + (function () { var wl = costPerPlate(r, 'family', 'low'), wh = costPerPlate(r, 'family', 'high'); return c.thin || wl.thin ? '' : ' · whole pot ' + (wl.major.length ? 'at least ' : '') + peso(wl.whole) + (Math.abs(wh.whole - wl.whole) < 0.5 ? '' : ' to ' + peso(wh.whole)) + ' (' + r.servings + ' plates)'; })() + (region() !== 'NCR' ? ' · ' + esc(regionName(region())) : '') + '</div>'; })(costPerPlate(r, serving.plate, 'low', serving.rice), costPerPlate(r, serving.plate, 'high', serving.rice)); });
    }
    cards(); onRegion.push(cards);
    window.addEventListener('storage', function (e) {
      if (!e.key || e.key === DIET_KEY || e.key === 'rcm-ckd-nutri-profile') filter();
    });
    window.addEventListener('pageshow', function (e) { if (e.persisted) filter(); });
    var rgb = $('#kk-regbox', root); if (rgb) { rgb.innerHTML = regionPicker(); onRegion.push(function () { rgb.innerHTML = regionPicker(); }); }
    // Recommended order: recipes you can make first, then better fit for one meal, then lower sodium when blood pressure or heart failure is ticked.
    function rank(p, x) {
      var wrap = $('.kk-cards', root); if (!wrap) return;
      var C = x.conditions || {}, dm = hasDm(p), lv = { ok: 0, unknown: 1, caution: 2, high: 3 };
      var els = $$('[data-kk-card]', wrap).map(function (el, i) {
        var r = D.recipes[el.getAttribute('data-kk-card')], k = [1, 1, 9, 0, 0, i];
        if (r) { var b = cardBadge(r, p), m = /kk-fit (\w+)/.exec(b); k = [(function (d) { return d.blocked || d.allergen ? 1 : 0; })(dietCheck(r, x)), (r.tags || []).some(function (t) { return t === 'pork' || t === 'beef'; }) ? 1 : 0, m ? lv[m[1]] : 1, dm ? (function (s) { return dmCheck(r, p, s.plate, s.rice).high ? 1 : 0; })(selectedServing(r, p, PLATE)) : 0, (C.htn || C.hf) ? condNotes(r, x, p).sodium : 0, i]; }
        return { el: el, k: k };
      });
      els.sort(function (a, b) { for (var j = 0; j < 6; j++) if (a.k[j] !== b.k[j]) return a.k[j] - b.k[j]; return 0; });
      els.forEach(function (o) { wrap.appendChild(o.el); });
    }
    var fl = $('#kk-filters', root), week = null;
    function filter() {
      if (!fl) return;
      var sel = {}; $$('select', fl).forEach(function (s) { if (s.name !== 'plate' && !s.hasAttribute('data-x')) sel[s.name] = s.value; });
      var pv = $('select[name=plate]', fl) ? $('select[name=plate]', fl).value : '';
      PLATE = pv || null; var who = PLATE || ownPlate(profile());
      if (who !== 'family') sel['for'] = who;
      $$('[data-kk-card]', root).forEach(function (el) { var a = $('.kk-clink', el) || el; a.href = a.href.split('?')[0] + (PLATE ? '?plate=' + PLATE : ''); });
      cards();
      var x = prefs(), fo = $('#kk-fitonly', fl), shown = 0, noFit = ALLERGY_PAUSED && x.allergies.length > 0;
      if (fo) { if (noFit) fo.checked = false; fo.disabled = noFit; }
      var pn = $('.kk-allergy-paused', fl.parentNode);
      if (noFit && !pn) fl.insertAdjacentHTML('afterend', '<p class="kk-dflag swap kk-allergy-paused">' + (ISTL ?
        '<b>Pansamantalang nakahinto ang pagsala ayon sa allergy.</b> Kasama pa rin sa listahan ang mga resipeng may allergen ninyo. Nakasulat sa bawat card kung may sangkap itong pinili ninyo. Basahin ang label ng bawat pakete at magtanong sa inyong doktor o dietitian.' :
        '<b>Allergy filtering is paused.</b> Recipes that contain your allergens are still in this list. Each card says when a recipe contains one you ticked. Check every package label and ask your doctor or dietitian.') + '</p>');
      else if (!noFit && pn) pn.remove();
      var fit = fo && fo.checked;
      var hal = $('#kk-halal', fl) && $('#kk-halal', fl).checked, xh = { allergies: [], diet: 'halal', dislikes: '', texture: 'regular' };
      $$('[data-kk-card]', root).forEach(function (el) {
        var ok = Object.keys(sel).every(function (k) { return !sel[k] || (el.getAttribute('data-' + k) || '').split('|').indexOf(sel[k]) >= 0; });
        var r = D.recipes[el.getAttribute('data-kk-card')];
        if (ok && fit && r) { var dc = dietCheck(r, x); if (dc.blocked || dc.allergen) ok = false; }
        if (ok && hal && r && dietCheck(r, xh).blocked) ok = false;
        if (ok && r && !extrasOk(r, fl)) ok = false;
        el.hidden = !ok; if (ok) shown++;
      });
      smartSort(fl, root); if (week) week();
      var lv = ($('[name=list]', fl) || {}).value, emp = { fav: 'No saved recipes yet. Tap ♡ Save on a recipe page.', top: 'No rated recipes yet. Rate a dish after you cook it.', recent: 'No recipes viewed yet on this device.', pantry: 'Tick what you have at home on the grocery list page (Pantry check) first.' };
      $('#kk-count', root).textContent = shown ? shown + (shown === 1 ? ' recipe' : ' recipes') : (lv && emp[lv] && !Object.keys(lv === 'pantry' ? pantry() : me()[{ fav: 'fav', top: 'stars', recent: 'seen' }[lv]] || {}).length ? emp[lv] : 'No recipes match. Loosen a rule.');
    }
    week = initWeek(root);
    if (fl) { fl.addEventListener('change', filter); var qq = $('#kk-searchbar [name=q]', root), qt; stickSearch(root); if (qq) qq.addEventListener('input', function () { clearTimeout(qt); qt = setTimeout(function () { filter(); var sb = $('#kk-searchbar', root); if (sb && fl.getBoundingClientRect().top < sb.getBoundingClientRect().bottom) { var y = fl.getBoundingClientRect().top + window.scrollY - sb.getBoundingClientRect().height - (parseInt(sb.style.top, 10) || 0) - 8; window.scrollTo(0, Math.max(0, y)); } }, 200); }); filter(); }
  }

  // Landing folds: open the fold a link points into; open all for printing.
  function initFolds() {
    var folds = $$('details.kk-more');
    if (!folds.length) return;
    function show() {
      var id = decodeURIComponent(location.hash.slice(1)); if (!id) return;
      var el = document.getElementById(id); if (!el) return;
      var d = el.closest('details.kk-more') || (id === 'rice-swaps' ? $('details.kk-more', el) : null);
      if (d && !d.open) { d.open = true; el.scrollIntoView(); }
    }
    show(); window.addEventListener('hashchange', show);
    window.addEventListener('beforeprint', function () { folds.forEach(function (d) { d.dataset.wasOpen = d.open ? '1' : ''; d.open = true; }); });
    window.addEventListener('afterprint', function () { folds.forEach(function (d) { d.open = d.dataset.wasOpen === '1'; }); });
  }
  function boot() {
    var rr = $('[data-kk-recipe]'); if (rr) initRecipe(rr);
    var gg = $('[data-kk-grocery]'); if (gg) initGrocery(gg);
    var ll = $('[data-kk-landing]'); if (ll) { initLanding(ll); initDrawer(ll); initFolds(); }
    else {
      var sm = $('main.kk');
      var go = function () { if (!$('#kk-pform', sm)) { if (!window.RCMKitchenDrawer) return; sm.insertAdjacentHTML('afterbegin', window.RCMKitchenDrawer); } initLanding(sm); initDrawer(sm); };
      // Pages from other builders (Learn to cook, Sample week, Before you start) get the same drawer from a small file.
      if (sm && ($('#kk-pform', sm) || window.RCMKitchenDrawer)) go();
      else if (sm) { var me = $('script[src*="/assets/kidney-kitchen.js"]'), v = me ? (/[?&]v=([^&]+)/.exec(me.getAttribute('src')) || ['', ''])[1].replace(/-fit1$/, '') : '';
        var sc = document.createElement('script'); sc.src = '/assets/kidney-kitchen-profile.js' + (v ? '?v=' + v : ''); sc.onload = go; document.head.appendChild(sc); }
    }
    rotateRel();
    initWeekUI();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
  window.RCMKitchen = { targets: kTargets, compute: compute, costPerPlate: costPerPlate, shopTrip: shopTrip, potList: potList, dietCheck: dietCheck, guardSwaps: guardSwaps };
})();
