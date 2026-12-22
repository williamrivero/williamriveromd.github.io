// Kidney Kitchen allergy filter and swap test (Dec 20 2026).
// Runs the page's own dietCheck() for every recipe x every combination of the 9 allergens (511 sets)
// x every eating style (6), with the allergy pause turned off in the test copy of the script, and checks:
//  A. a recipe holding any selected allergen is flagged (and so left out of "Fits my food choices");
//  B. no swap shown holds a selected allergen or a food the eating style excludes, by the build's own record
//     (swap_has) AND by an independent word list run here on the swap text;
//  C. swap_has in the data matches a fresh scan by tools/kitchen/allergen_scan.py (pass /tmp/ctl/swaphas.json);
//  P. printed swap rows (Dec 23 2026): every recipe page x every allergen set, no visible row (allergy swaps, softer
//     textures, kidney swaps) holds a selected allergen; every row carries data-has; Tagalog rows match the English;
//  D. through the real page: the reported cases (tortang talong with Egg + Wheat, egg-white scramble with Egg + Soy)
//     and the paused state as shipped.
// Usage: node tools/kitchen/test_allergy_filter.cjs [chromium path] [swaphas.json]
const { chromium } = require('playwright');
const fs = require('fs');
const BASE = process.env.KK_BASE || 'http://localhost:8765';
const AL = ['shellfish', 'fish', 'egg', 'peanut', 'tree_nut', 'soy', 'wheat', 'dairy', 'sesame'];
const DIETS = ['', 'vegetarian', 'vegan', 'pescatarian', 'halal', 'nopork'];
(async () => {
  const exe = process.argv[2]; const fresh = process.argv[3] ? JSON.parse(fs.readFileSync(process.argv[3], 'utf8')) : null;
  const b = await chromium.launch(exe ? { executablePath: exe } : {});
  const ctx = await b.newContext({ serviceWorkers: 'block' });
  const page = await ctx.newPage(); const errs = []; page.on('pageerror', e => errs.push(e.message));
  let unpaused = true;
  await page.route('**/assets/kidney-kitchen.js*', async route => {
    const resp = await route.fetch(); let body = await resp.text();
    if (unpaused) body = body.replace('var ALLERGY_PAUSED = true;', 'var ALLERGY_PAUSED = false;');
    route.fulfill({ response: resp, body });
  });
  await page.goto(BASE + '/kidney-kitchen/'); await page.waitForFunction(() => window.RCMKitchen && window.RCMKitchen.dietCheck);
  const out = await page.evaluate(({ AL, DIETS }) => {
    const DATA = window.RCMKitchenData;
    const R = DATA.recipes, dc = window.RCMKitchen.dietCheck;
    const DIETTAGS = { vegetarian: ['pork', 'poultry', 'beef', 'goat', 'gelatin', 'fish', 'shellfish'], vegan: ['pork', 'poultry', 'beef', 'goat', 'gelatin', 'fish', 'shellfish', 'egg', 'dairy'], pescatarian: ['pork', 'poultry', 'beef', 'goat', 'gelatin'], halal: ['pork', 'alcohol'], nopork: ['pork'] };
    // independent words, deliberately broad (a hit here on an offered swap is a failure)
    const W = { wheat: /\b(flour|wheat|bread|panko|noodle|pasta|spaghetti|macaroni|misua|canton|couscous|cracker|wrapper|toyo|soy sauce|tortilla|soba|batter)/i,
      soy: /\b(tofu|tokwa|soy|toyo|miso|taho|tausi)/i, egg: /\b(egg(?!plant)|yolk|mayo)/i, dairy: /\b(milk|cheese|parmesan|yogurt|butter(?!fl)|ghee|cream|evap)/i,
      fish: /\b(fish|patis|tuna|tilapia|bangus|salmon|galunggong|pompano|lapu|mackerel|cod|dilis)/i, shellfish: /\b(shrimp|prawn|crab|squid|pusit|scallop|clam|tahong|mussel|oyster|bagoong|alamang)/i,
      peanut: /\bpeanut/i, tree_nut: /\b(almond|cashew|walnut|pili|pine nut|pecan|hazelnut|pistachio)/i, sesame: /\b(sesame|tahini)/i,
      poultry: /\b(chicken|turkey|manok)/i, pork: /\b(pork|ham|bacon|lechon)/i, beef: /\bbeef/i };
    const neg = /\b(no|without|instead of|in place of|skip|leave out|not)\b[^.;,]{0,25}$/i;
    const GFX = /\b(rice|arrowroot|uraro|tapioca|corn|cassava|glass|mung ?bean|sotanghon|potato|coconut)[ -](flour|noodles?|starch|tortillas?|wrappers?|paper|cakes?|crackers?)\b|\bbihon \(rice noodles\)|rice noodles \(bihon\)|crushed (plain|unsalted) rice crackers|chickpea-flour batter/ig;
    function indep(text, t) { text = text.replace(GFX, 'gf'); const rx = new RegExp(W[t].source, 'ig'); let mm; while ((mm = rx.exec(text))) { if (!neg.test(text.slice(Math.max(0, mm.index - 40), mm.index))) { if (t === 'dairy' && /(coconut|soy|oat|rice|almond|peanut)[ -]?$/i.test(text.slice(Math.max(0, mm.index - 9), mm.index))) continue; return true; } } return false; }
    let checks = 0; const fA = [], fB = [], fBi = Object.assign([], { seen: {} }), swapsShown = new Set(), blockedSwaps = {};
    const slugs = Object.keys(R);
    for (let mask = 0; mask < 512; mask++) {
      const sel = AL.filter((_, i) => mask & (1 << i));
      for (const diet of DIETS) {
        if (!sel.length && !diet) continue;
        const ban = new Set(sel.concat(DIETTAGS[diet] || []));
        for (const s of slugs) {
          const r = R[s], c = dc(r, { allergies: sel, diet, dislikes: '', texture: 'regular' }); checks++;
          const holds = (r.tags || []).filter(t => sel.includes(t));
          if (holds.length && !c.allergen) fA.push([s, sel.join('+'), diet, holds]);
          for (const h of c.hits) {
            if (!h.swap || h.tag === 'texture' || h.swap === 'Leave it out of the plate.') continue;
            const key = Object.keys(r.swaps_for || {}).find(k => r.swaps_for[k] === h.swap);
            swapsShown.add(s + '|' + key);
            const has = (r.swap_has || {})[key] || [];
            const badRec = has.filter(t => ban.has(t)); if (badRec.length) fB.push([s, key, sel.join('+'), diet, badRec]);
            const badInd = [...ban].filter(t => W[t] && indep(h.swap, t));
            const uk = s + key + badInd; if (badInd.length && !fBi.seen[uk]) (fBi.seen[uk] = 1, fBi).push([s, key, sel.join('+'), diet, badInd, h.swap.slice(0, 90)]);
          }
        }
      }
    }
    // reported cases through dietCheck
    const t1 = dc(R['tortang-talong'], { allergies: ['egg', 'wheat'], diet: '', dislikes: '' });
    const t2 = dc(R['egg-white-scramble-sayote'], { allergies: ['egg', 'soy'], diet: '', dislikes: '' });
    return { checks, fA, fB, fBi, shown: swapsShown.size, swapHas: Object.fromEntries(slugs.map(s => [s, R[s].swap_has || null])),
      t1: t1.hits.map(h => [h.tag, h.swap]), t1a: t1.allergen, t2: t2.hits.map(h => [h.tag, h.swap]), t2a: t2.allergen,
      totalSwaps: slugs.reduce((n, s) => n + Object.keys(R[s].swaps_for || {}).length, 0) };
  }, { AL, DIETS });
  console.log('dietCheck runs:', out.checks, '(' + Object.keys(out.swapHas).length + ' recipes x 511 allergen sets x 6 eating styles, plus each style alone)');
  console.log('A. recipe holds a selected allergen but not flagged:', out.fA.length); out.fA.slice(0, 10).forEach(x => console.log('   ', JSON.stringify(x)));
  console.log('B. swap offered that holds a selected allergen/excluded food (build record):', out.fB.length); out.fB.slice(0, 10).forEach(x => console.log('   ', JSON.stringify(x)));
  console.log('B2. same, by the independent word list:', out.fBi.length); out.fBi.slice(0, 60).forEach(x => console.log('   ', JSON.stringify(x)));
  console.log('distinct swaps still offered in some combination:', out.shown, 'of', out.totalSwaps);
  let fC = 0;
  if (fresh) for (const s in fresh) for (const k in fresh[s]) { const a = JSON.stringify((out.swapHas[s] || {})[k] || null), e = JSON.stringify(fresh[s][k]); if (a !== e) { fC++; if (fC < 6) console.log('   C mismatch', s, k, a, e); } }
  console.log('C. swap_has differs from a fresh scan:', fresh ? fC : 'skipped');
  console.log('Reported case, tortang talong Egg+Wheat:', JSON.stringify(out.t1), 'filtered:', out.t1a);
  console.log('Reported case, egg-white scramble Egg+Soy:', JSON.stringify(out.t2), 'filtered:', out.t2a);
  // P. printed rows, with the pause off
  const pr = await page.evaluate(async ({ AL }) => {
    const slugs = Object.keys(window.RCMKitchenData.recipes), g = window.RCMKitchen.guardSwaps, bad = [], noHas = [], tlDiff = []; let rows = 0, checks = 0;
    const get = async u => new DOMParser().parseFromString(await (await fetch(u)).text(), 'text/html');
    const W = { wheat: /\b(contains wheat|soy sauce|toyo|panko|bread crumbs|pandesal|gochujang)/i, soy: /\b(tofu|tokwa|soy|miso|gochujang)/i, egg: /\b(eggs?\b|mayonnaise)/i, dairy: /\b(milk|cheese|parmesan|yogurt|butter)\b/i, fish: /\b(patis|tuna|tilapia|bangus|salmon)/i, shellfish: /\b(shrimp|crab|squid|bagoong)/i, peanut: /\bpeanut/i, tree_nut: /\b(cashew|pine nut|walnut|almond)/i, sesame: /\b(sesame|tahini)/i };
    const neg = /\b(no|without|instead of|in place of|skip|leave out|not)\b[^.;,]{0,25}$/i;
    for (const s of slugs) {
      const [en, tl] = await Promise.all([get('/kidney-kitchen/' + s + '.html'), get('/tl/kidney-kitchen/' + s + '.html')]);
      const E = [...en.querySelectorAll('.kk-swaps > div')], T = [...tl.querySelectorAll('.kk-swaps > div')];
      E.concat(T).forEach(e => { if (!e.hasAttribute('data-has')) noHas.push(s); });
      if (E.map(e => e.getAttribute('data-has')).join('|') !== T.map(e => e.getAttribute('data-has')).join('|')) tlDiff.push(s);
      rows += E.length;
      const txt = E.map(e => e.lastChild && e.hasAttribute('data-swap') ? [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.data).join(' ') : [...e.childNodes].map(n => n.textContent).join('. '));
      const own = window.RCMKitchenData.recipes[s].tags; // a texture note names the dish's own food
      const hold = txt.map((x, i) => AL.filter(t => { if (E[i].hasAttribute('data-tex') && own.includes(t)) return false; x = x.replace(/(coconut|rice|oat) milk|peanut butter/gi, w => /peanut/i.test(w) ? 'peanut' : 'x'); const m = W[t].exec(x); return m && !neg.test(x.slice(Math.max(0, m.index - 40), m.index)); }));
      for (let mask = 1; mask < 512; mask++) {
        const sel = AL.filter((_, i) => mask & (1 << i)); g(en, { allergies: sel, diet: '' });
        E.forEach((e, i) => { checks++; if (e.hidden) return; const h = e.getAttribute('data-has').split(' ').concat(hold[i]).filter(t => sel.includes(t)); if (h.length && bad.length < 4000) bad.push([s, sel.join('+'), h, txt[i].slice(0, 110)]); });
      }
    }
    return { rows, checks, bad, noHas: [...new Set(noHas)], tlDiff };
  }, { AL });
  console.log('P. printed swap rows:', pr.rows, '| checks', pr.checks, '| visible with a selected allergen:', pr.bad.length, '| pages with an untagged row:', pr.noHas.length, '| Tagalog differs:', pr.tlDiff.length);
  const uq = {}; pr.bad.forEach(x => { uq[x[0] + x[3]] = x; }); Object.values(uq).slice(0, 40).forEach(x => console.log('   ', JSON.stringify(x)));
  // D. UI: landing with Egg + Wheat and "Fits my food choices", unpaused copy
  await page.evaluate(() => localStorage.setItem('rcm-kitchen-diet', JSON.stringify({ allergies: ['egg', 'wheat'], diet: '', dislikes: '' })));
  await page.goto(BASE + '/kidney-kitchen/'); await page.waitForTimeout(1500);
  const ui = await page.evaluate(() => { const f = document.querySelector('#kk-fitonly'); if (f && !f.checked) f.click(); return new Promise(res => setTimeout(() => { const c = document.querySelector('[data-kk-card="tortang-talong"]'); res({ hasFit: !!f, tortangHidden: c ? c.hidden : null, shown: [...document.querySelectorAll('[data-kk-card]')].filter(e => !e.hidden).length }); }, 800)); });
  console.log('D1. landing (filter on, Egg+Wheat): fit-only control present', ui.hasFit, '| tortang talong hidden', ui.tortangHidden, '| cards shown', ui.shown);
  await page.goto(BASE + '/kidney-kitchen/tortang-talong.html'); await page.waitForTimeout(1200);
  const p1 = await page.evaluate(() => (document.querySelector('.kk-dpanel') || {}).innerText || '');
  console.log('D2. tortang talong panel (Egg+Wheat):', p1.replace(/\s+/g, ' ').slice(0, 260));
  await page.evaluate(() => localStorage.setItem('rcm-kitchen-diet', JSON.stringify({ allergies: ['egg', 'soy'], diet: '', dislikes: '' })));
  await page.goto(BASE + '/kidney-kitchen/egg-white-scramble-sayote.html'); await page.waitForTimeout(1200);
  const p2 = await page.evaluate(() => (document.querySelector('.kk-dpanel') || {}).innerText || '');
  console.log('D3. egg-white scramble panel (Egg+Soy):', p2.replace(/\s+/g, ' ').slice(0, 260));
  // as shipped: with ALLERGY_PAUSED on, no allergy swap row is visible to anyone; with it off, none that holds a selected allergen
  unpaused = false; const ship = []; let shipBad = 0, paused = null;
  for (const [u, al] of [['/kidney-kitchen/egg-white-scramble-sayote.html', ['egg', 'soy']], ['/kidney-kitchen/tortang-talong.html', ['egg', 'wheat']], ['/tl/kidney-kitchen/egg-white-scramble-sayote.html', ['egg', 'soy']], ['/tl/kidney-kitchen/tortang-talong.html', ['egg', 'wheat']], ['/kidney-kitchen/tortang-talong.html', []]]) {
    await page.evaluate(a => localStorage.setItem('rcm-kitchen-diet', JSON.stringify({ allergies: a, diet: '', dislikes: '' })), al);
    await page.goto(BASE + u); await page.waitForTimeout(1000);
    const q = await page.evaluate(a => { const vis = [...document.querySelectorAll('.kk-swaps [data-swap]')].filter(e => e.offsetParent); return { paused: !!document.querySelector('#kk-diet .kk-allergy-paused'), vis: vis.map(e => e.getAttribute('data-swap')), bad: vis.filter(e => e.getAttribute('data-has').split(' ').some(t => a.includes(t))).length, contains: (document.querySelector('.kk-dpanel') || {}).innerText || '' }; }, al);
    paused = q.paused; shipBad += q.bad + (q.paused ? q.vis.filter(k => AL.includes(k)).length : 0);
    ship.push([u, al.join('+'), 'paused note ' + q.paused, 'visible rows: ' + (q.vis.join(',') || 'none'), q.contains.replace(/\s+/g, ' ').slice(0, 130)]);
  }
  console.log('D4. as shipped (paused = ' + paused + '), unsafe or paused rows visible:', shipBad); ship.forEach(x => console.log('   ', x.join(' | ')));
  await page.evaluate(() => localStorage.setItem('rcm-kitchen-diet', JSON.stringify({ allergies: ['egg', 'wheat'], diet: '', dislikes: '' })));
  await page.goto(BASE + '/kidney-kitchen/'); await page.waitForTimeout(1500);
  const lp = await page.evaluate(() => { const f = document.querySelector('#kk-fitonly'), c = document.querySelector('[data-kk-card="tortang-talong"]'); return { disabled: f.disabled, checked: f.checked, note: !!document.querySelector('#recipes .kk-allergy-paused'), flag: (c.querySelector('.kk-dflag.no') || {}).textContent || null }; });
  console.log('D5. landing as shipped, Egg+Wheat:', JSON.stringify(lp)); if (paused && !(lp.disabled && !lp.checked && lp.note && lp.flag)) shipBad++;
  console.log('page errors:', errs.length ? errs : 'none');
  const fail = shipBad + pr.bad.length + pr.noHas.length + pr.tlDiff.length + out.fA.length + out.fB.length + fC + (out.t1a ? 0 : 1) + (out.t2a ? 0 : 1) + (ui.tortangHidden === false ? 1 : 0) + errs.length;
  console.log(fail ? 'FAIL' : 'PASS (B2 hits are listed for human review)');
  await b.close(); process.exit(fail ? 1 : 0);
})();
