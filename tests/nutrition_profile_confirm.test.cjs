#!/usr/bin/env node
/* Browser test: one potassium policy in every nutrition tool, and no food verdict for a patient nobody confirmed.
   Fictional patients only. Needs Playwright and a static server at the repo root:
     npx http-server -p 8123 -e html . &   node tests/nutrition_profile_confirm.test.cjs http://localhost:8123 [screenshot folder] */
'use strict';
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const BASE = process.argv[2] || 'http://localhost:8123', SHOTS = process.argv[3];
let pass = 0, fail = 0;
const ok = (c, m) => { if (c) pass++; else { fail++; console.log('FAIL: ' + m); } };
const KEY = 'rcm-ckd-nutri-profile';
const A = { stage: 'g3a', weight: 80, height: 170, sex: 'M', serumK: '4.2', serumP: 3.5 };
const B = { stage: 'g4', weight: 60, height: 160, sex: 'F', serumK: '5.9', serumP: 4, hyperkalemia: true };
const VERDICT = /Fits this|Not a good fit|Use with|Above target|of target/;
(async () => {
  const br = await chromium.launch(), errors = [];
  const ctx = async o => { const c = await br.newContext(Object.assign({ viewport: { width: 1280, height: 1000 }, serviceWorkers: 'block' }, o)); c.setDefaultTimeout(8000); c.on('page', p => p.on('pageerror', e => errors.push(p.url() + ' ' + e))); return c; };
  const save = (pg, p) => pg.evaluate(([k, p]) => p ? localStorage.setItem(k, JSON.stringify({ v: 1, at: Date.now(), p })) : localStorage.removeItem(k), [KEY, p]);
  const shot = async (pg, name, sel) => { if (SHOTS) { if (sel) await pg.locator(sel).scrollIntoViewIfNeeded().catch(() => {}); await pg.waitForTimeout(300); await pg.screenshot({ path: SHOTS + '/' + name + '.png' }); } };
  const text = async (pg, s) => (await pg.textContent(s)).replace(/\s+/g, ' ');
  const c = await ctx();

  // 1. The calculator and the engine give the same potassium limit, everywhere it is printed.
  const calc = await c.newPage();
  await calc.goto(BASE + '/guides/calc-ckd-nutrition-rx.html', { waitUntil: 'load' });
  await calc.waitForFunction(() => window.RCMNutri && window.RCMMealPlan);
  const rx = (st, k, hk) => calc.evaluate(([st, k, hk]) => {
    localStorage.clear();
    const s = (i, v) => { const e = document.getElementById(i); e.value = v; e.dispatchEvent(new Event('change', { bubbles: true })); };
    s('f-wt', '60'); s('f-ht', '160'); s('f-age', '58'); s('f-sex', 'F'); s('f-stage', st); s('f-sk', k); s('f-sp', '4.0'); document.getElementById('c-hk').checked = !!hk;
    window._mp = null; window.runCalc();
    const row = [...document.querySelectorAll('#results-panel tr')].find(x => /^\s*potassium/i.test(x.textContent));
    const cell = [...document.querySelectorAll('#rx-grid .rx-cell')].find(x => /Potassium/.test(x.textContent));
    return { cap: window._mp.prof.potassiumMax, eng: RCMNutri.targets(RCMNutri.loadProfile().p).potassium, row: row.textContent.replace(/\s+/g, ' ').trim(), cell: cell.textContent.replace(/\s+/g, ' ').trim(),
      notes: [...document.querySelectorAll('#rx-notes li')].map(x => x.textContent).filter(x => /^Potassium/.test(x)).join('|'), all: document.getElementById('results-panel').innerText };
  }, [st, k, hk]);
  for (const st of ['1', '3a', '3b', '4', '5', 'HD', 'PD', 'healthy']) for (const k of ['', '3.2', '4.6', '5.0', '5.1', '5.4', '5.5', '6.1']) for (const hk of [0, 1]) {
    const r = await rx(st, k, hk), id = [st, k || 'no K', hk ? 'hk' : ''].join(' ');
    ok(r.cap === r.eng.max, id + ': meal plan cap ' + r.cap + ' = engine ' + r.eng.max);
    ok(/3,500–4,700/.test(r.row) ? st === 'healthy' && !r.eng.restrict : r.row.includes(r.eng.target), id + ': table shows the policy target: ' + r.row.slice(0, 90));
    if (r.eng.restrict) ok(r.row.includes(r.eng.max.toLocaleString('en-US')) && /2,000/.test(r.cell), id + ': limit in table and summary');
    else ok(!/Potassium[^.|]{0,40}\b[23],000/.test(r.row + '|' + r.cell + '|' + r.notes), id + ': no potassium limit printed when the policy sets none: ' + r.cell);
    if (r.eng.max === 2000) ok(!/2,000–3,000 mg/.test(r.row + r.notes), id + ': no 2,000–3,000 beside 2,000');
  }
  const k55 = await rx('4', '5.5', 0); console.log('G4 K 5.5 calculator:', k55.cell, '|', k55.notes);
  await shot(calc, 'calculator-g4-k55', '#rx-grid');

  // 2. A fictional sample never replaces the saved patient; a saved patient fills only an untouched form, with a notice.
  const open = async () => { await calc.goto('about:blank'); await calc.goto(BASE + '/guides/calc-ckd-nutrition-rx.html', { waitUntil: 'load' }); await calc.waitForFunction(() => window.RCMMealPlan); await calc.waitForTimeout(300); };
  await save(calc, B); await open();
  ok(/CKD G4.*60 kg.*K 5.9.*high potassium/.test(await text(calc, '#cnr-filled')) && await calc.isVisible('#cnr-filled'), 'calculator says whose profile filled the form');
  ok(await calc.isChecked('#c-hk'), 'hyperkalemia history comes back with the saved profile');
  await shot(calc, 'calculator-filled-notice', '#cnr-filled');
  const before = await calc.evaluate(k => localStorage.getItem(k), KEY);
  await calc.locator('.cs-fill').first().click(); await calc.waitForTimeout(500);
  ok(before === await calc.evaluate(k => localStorage.getItem(k), KEY), 'running the sample leaves the saved patient alone');
  await open(); await calc.click('#cnr-filled button');
  ok(await calc.inputValue('#f-sk') === '' && !(await calc.isChecked('#c-hk')) && await calc.evaluate(k => localStorage.getItem(k), KEY) === null, 'Clear empties the form and the saved profile');

  // 3. Cibus and the Recipe Analyzer
  const cib = await c.newPage(), rec = await c.newPage();
  await cib.goto(BASE + '/guides/ckd-label-scanner.html', { waitUntil: 'load', timeout: 30000 }); await rec.goto(BASE + '/guides/ckd-recipe-analyzer.html', { waitUntil: 'load' });
  await cib.waitForSelector('#cnp-stage'); await rec.waitForSelector('#cnp-stage');
  const food = async () => { await cib.evaluate(() => { document.getElementById('cnl-manual').click(); const f = (i, v) => { const e = document.getElementById(i); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); }; f('cnl-sg', '55'); f('cnl-sodium', '200'); f('cnl-potassium', '1200'); f('cnl-phosphorus', '90'); f('cnl-ing', 'Potato, salt, potassium chloride'); }); await rec.click('[data-ex=monggo]'); };
  const none = async m => {
    const a = await text(cib, '#cnl-answer'), o = await text(cib, '#cnl-out') + await text(cib, '#cnl-ingout') + await text(cib, '#cnl-sumlist'), r = await text(rec, '#cnr-out');
    ok(/No verdict yet/.test(a) && !VERDICT.test(a) && !VERDICT.test(o), m + ': Cibus shows no verdict: ' + a.slice(0, 90)); ok(/No verdict yet/.test(r) && !VERDICT.test(r), m + ': Recipe Analyzer shows no verdict: ' + r.slice(0, 90)); };
  await food(); await none('first visit, nothing entered');
  await shot(cib, 'cibus-first-visit');
  await cib.click('#cnp-apply'); ok(/Choose the stage/.test(await text(cib, '#cnp-need')), 'stage is required'); await none('no stage chosen');
  await save(calc, A); await cib.reload(); await rec.reload(); await cib.waitForSelector('#cnp-yes'); await rec.waitForSelector('#cnp-yes');
  await food(); await none('saved patient, not confirmed');
  await shot(cib, 'cibus-ask', '#cnl-prof'); await shot(rec, 'recipe-ask', '#cnr-prof');
  await cib.click('#cnp-yes'); await rec.click('#cnp-yes');
  ok(/Fits this patient/.test(await text(cib, '#cnl-out')), 'patient A confirmed: verdict shows'); ok(!/No verdict/.test(await text(rec, '#cnr-out')) && /CKD G3a/.test(await text(rec, '#cnr-out')), 'recipe verdict for A');
  await shot(cib, 'cibus-confirmed');
  // another tab saves patient B
  await save(calc, B); await cib.waitForTimeout(400); await none('another tab saved patient B');
  ok(/changed in another tab/.test(await text(cib, '#cnl-prof')) && /G4.*K 5.9/.test(await text(cib, '#cnl-prof')), 'Cibus says why and offers B');
  await shot(cib, 'cibus-changed', '#cnl-prof');
  await cib.click('#cnp-yes'); await rec.click('#cnp-yes');
  ok(/Not a good fit/.test(await text(cib, '#cnl-answer')) && /CKD G4/.test(await text(cib, '#cnl-answer')), 'B confirmed: judged for B');
  // non-clinical autosave (Kidney Kitchen) must not interrupt
  await save(calc, Object.assign({}, B, { dislikes: ['okra'] })); await cib.waitForTimeout(300); ok(/CKD G4/.test(await text(cib, '#cnl-answer')), 'a change to dislikes alone does not ask again');
  // same tab, no storage event: the next edit must catch it
  await cib.evaluate(([k, p]) => localStorage.setItem(k, JSON.stringify({ v: 1, at: 1, p })), [KEY, A]);
  await cib.evaluate(() => { const e = document.getElementById('cnl-potassium'); e.value = '1201'; e.dispatchEvent(new Event('input', { bubbles: true })); }); await cib.waitForTimeout(100);
  ok(/No verdict yet/.test(await text(cib, '#cnl-answer')) && /No verdict yet/.test(await text(cib, '#cnl-ingout')), 'missed event: the next read of the profile still notices');
  await cib.waitForTimeout(200); await save(calc, B); await cib.waitForTimeout(300); await cib.click('#cnp-yes'); await rec.waitForTimeout(200); if (await rec.isVisible('#cnp-yes')) await rec.click('#cnp-yes');
  // Forget in Cibus
  await cib.evaluate(() => document.getElementById('cnp-clear').click()); await rec.waitForTimeout(400); await none('after Forget');
  ok(await cib.inputValue('#cnp-k') === '' && await cib.inputValue('#cnp-wt') === '' && await cib.inputValue('#cnp-stage') === '' && !(await cib.isChecked('#cnp-hk')), 'Forget blanks the form');
  ok(await cib.evaluate(k => localStorage.getItem(k), KEY) === null, 'Forget removes the stored profile');
  await shot(cib, 'cibus-after-forget', '#cnl-prof');
  // different patient: no hidden carry-over
  await save(calc, Object.assign({}, B, { allergies: ['egg'] })); await cib.waitForTimeout(300); await cib.waitForSelector('#cnp-stage'); await cib.reload(); await cib.waitForSelector('#cnp-new'); await food();
  await cib.click('#cnp-new'); ok(await cib.inputValue('#cnp-k') === '' && !(await cib.isChecked('#cnp-hk')), 'Different patient starts blank');
  await cib.selectOption('#cnp-stage', 'g3a'); await cib.fill('#cnp-k', '4.4'); await cib.click('#cnp-apply');
  const np = await cib.evaluate(k => JSON.parse(localStorage.getItem(k)).p, KEY); ok(!np.hyperkalemia && !np.allergies && np.serumK === 4.4, 'new patient saved without the old flag or allergies ' + JSON.stringify(np));
  // no serum K in G5: potassium must not read as a fit
  await cib.evaluate(() => { const e = document.getElementById('cnl-ing'); e.value = ''; e.dispatchEvent(new Event('input', { bubbles: true })); });
  await cib.click('#cnp-edit'); ok(/No verdict yet/.test(await text(cib, '#cnl-answer')), 'Change withholds the verdict'); await cib.selectOption('#cnp-stage', 'g5'); await cib.fill('#cnp-k', ''); await cib.fill('#cnp-p', '4'); await cib.click('#cnp-apply');
  ok(/Potassium not judged/.test(await text(cib, '#cnl-answer')) && !/Fits this/.test(await text(cib, '#cnl-answer')), 'G5, no serum K: potassium not judged ' + (await text(cib, '#cnl-answer')).slice(0, 120));
  // serum K 5.8 with no history box counts for ingredients too
  await cib.click('#cnp-edit'); await cib.fill('#cnp-k', '5.8'); await cib.uncheck('#cnp-hk'); await cib.click('#cnp-apply');
  await cib.evaluate(() => { const e = document.getElementById('cnl-ing'); e.value = 'Potato, potassium lactate'; e.dispatchEvent(new Event('input', { bubbles: true })); });
  ok(/with high potassium/.test(await text(cib, '#cnl-ingout')), 'ingredient check follows serum K 5.8');
  // saved scan names the patient's targets
  await cib.waitForSelector('#cibus-save', { state: 'attached' }); await cib.evaluate(() => document.querySelector('#cibus-save .cb-btn').click());
  const hist = await cib.evaluate(() => JSON.stringify(localStorage)); ok(/CKD G5[^"]*K 5\.8/.test(hist), 'saved scan records whom it was judged for');
  // 12 hours later
  await cib.evaluate(() => { const n = Date.now; Date.now = () => n() + 13 * 3600e3; window.dispatchEvent(new Event('focus')); }); ok(/more than 12 hours/.test(await text(cib, '#cnl-prof')) && /No verdict yet/.test(await text(cib, '#cnl-answer')), 'confirmation expires');
  // recipe PDF needs a confirmed patient
  await save(calc, B); await rec.reload(); await rec.waitForSelector('#cnp-yes'); await rec.click('[data-ex=monggo]'); let dl = false; rec.on('download', () => { dl = true; }); await rec.click('#cnr-print'); await rec.waitForTimeout(2500); ok(!dl, 'no recipe PDF before confirmation');
  await rec.click('#cnp-yes'); const [d] = await Promise.all([rec.waitForEvent('download', { timeout: 30000 }), rec.click('#cnr-print')]); ok(/Recipe/.test(d.suggestedFilename()), 'recipe PDF after confirmation');

  // 4. phone width: no sideways scroll, big enough buttons
  const m = await ctx({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }), ph = await m.newPage();
  for (const [n, u] of [['cibus', 'ckd-label-scanner'], ['recipe', 'ckd-recipe-analyzer'], ['calculator', 'calc-ckd-nutrition-rx']]) {
    await ph.goto(BASE + '/guides/' + u + '.html', { waitUntil: 'load' }); await save(ph, B); await ph.reload({ waitUntil: 'load' });
    const sel = n === 'calculator' ? '#cnr-filled' : '#cnp-yes'; await ph.waitForSelector(sel, { state: 'visible' });
    ok(await ph.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), n + ': no sideways scroll on a phone');
    await ph.evaluate(s => document.querySelector(s).scrollIntoView({ block: 'center' }), sel); await shot(ph, 'phone-' + n);
  }
  ok(!errors.length, 'no page errors ' + errors.slice(0, 3).join(' | '));
  await br.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
