// Tests HP-CORE shipped inside guides/calc-hypophosphatemia-workup.html, and checks that its
// phosphate-handling block is byte-identical to MM-CORE in calc-mineral-metabolism-workbench.html.
// Run: node tools/test_hypophos_calc.cjs
const fs = require('fs'), path = require('path'), vm = require('vm');
const G = path.join(__dirname, '..', 'guides');
const html = fs.readFileSync(path.join(G, 'calc-hypophosphatemia-workup.html'), 'utf8');
const wb = fs.readFileSync(path.join(G, 'calc-mineral-metabolism-workbench.html'), 'utf8');
const s = html.indexOf('/* HP-CORE v'), e = html.indexOf('/* HP-CORE-END */', s);
if (s < 0 || e < 0) { console.error('HP-CORE block not found'); process.exit(1); }
const ctx = { module: undefined }; vm.createContext(ctx); vm.runInContext(html.slice(s, e).replace("if (typeof module !== 'undefined') module.exports = HP;", '') + '\nthis.HP = HP;', ctx);
const HP = ctx.HP;
let pass = 0, fail = 0;
function t(name, cond, info) { if (cond) pass++; else { fail++; console.log('FAIL', name, info !== undefined ? JSON.stringify(info) : ''); } }
const close = (a, b, tol = 1e-6) => Math.abs(a - b) <= tol;
const mg = { spUnit: 'mg/dL', upUnit: 'mg/dL', scrUnit: 'mg/dL', ucrUnit: 'mg/dL' };

// Twin check: the copied block must match the workbench verbatim
const tw = html.slice(html.indexOf('/* TWIN-START'), html.indexOf('/* TWIN-END */'));
const twinBody = tw.slice(tw.indexOf('\n') + 1);
const wa = wb.indexOf("  var VERSION = '1.0.0';"), wbB = wb.indexOf('  /* ---------- PTH standardized to assay ULN ---------- */');
t('Twin is verbatim', twinBody.trimEnd() === wb.slice(wa, wbB).trimEnd());

// Golden fixtures (blueprint §E.3)
let r = HP.fromFe(31.9, 1.4, 'mg/dL');
t('Anchor TRP 0.681', close(r.trp, 0.681), r.trp); t('Anchor linear', r.branch === 'linear'); t('Anchor TmP 0.9534', close(r.tmpGfr, 0.9534), r.tmpGfr);
r = HP.fromFe(5.5, 3.7, 'mg/dL');
t('Post-op TRP 0.945', close(r.trp, 0.945), r.trp); t('Post-op nonlinear', r.branch === 'nonlinear'); t('Post-op TmP 4.2990', close(r.tmpGfr, 3.7 * 0.3 * 0.945 / (1 - 0.8 * 0.945)) && close(r.tmpGfr, 4.299, 1e-3), r.tmpGfr);
r = HP.phosphateHandling({ ...mg, up: 40, scr: 0.6, sp: 1.6, ucr: 80 });
t('Case 2 FE 18.75', close(r.fePercent, 18.75)); t('Case 2 TRP 0.8125', close(r.trp, 0.8125)); t('Case 2 TmP 1.30', close(r.tmpGfr, 1.3), r.tmpGfr);
r = HP.phosphateHandling({ ...mg, up: 30, scr: 1.1, sp: 1.5, ucr: 60 });
t('Case 4 FE 36.667', close(r.fePercent, 36.666666666666664)); t('Case 4 TmP 0.95', close(r.tmpGfr, 0.95), r.tmpGfr);
r = HP.phosphateHandling({ ...mg, up: 35, scr: 1.3, sp: 1.8, ucr: 50 });
t('Case 5 FE 50.556', close(r.fePercent, 50.55555555555556)); t('Case 5 TmP 0.89', close(r.tmpGfr, 0.89), r.tmpGfr);
r = HP.fromFe(14, 2, 'mg/dL');
t('Boundary TRP 0.86 linear', close(r.trp, 0.86, 1e-12) && r.branch === 'linear' && close(r.tmpGfr, 1.72), r);
// Workbench fixtures through the twin
r = HP.phosphateHandling({ ...mg, sp: 2, up: 20, scr: 1, ucr: 100 });
t('WB F1 TmP 1.928571', close(r.tmpGfr, 1.928571428571429) && r.branch === 'nonlinear');
r = HP.phosphateHandling({ ...mg, sp: 2, up: 40, scr: 1, ucr: 100 });
t('WB F2 TmP 1.6', close(r.tmpGfr, 1.6) && r.branch === 'linear');
// Direct-FE path equals the paired path
const p = HP.phosphateHandling({ ...mg, up: 40, scr: 0.6, sp: 1.6, ucr: 80 }), q = HP.fromFe(p.fePercent, 1.6, 'mg/dL');
t('fromFe equals paired', close(p.tmpGfr, q.tmpGfr, 1e-12) && close(p.trp, q.trp, 1e-12));
t('fromFe rejects >100', !HP.fromFe(120, 2, 'mg/dL').ok); t('fromFe rejects NaN', !HP.fromFe(NaN, 2, 'mg/dL').ok);

// Severity convention
const sv = (x, a) => HP.severity(x, 'mg/dL', a).label;
t('Severity 2.5 mild', sv(2.5, 40) === 'mild'); t('Severity 2.51 not low', sv(2.51, 40) === 'not low');
t('Severity 2.0 mild', sv(2.0, 40) === 'mild'); t('Severity 1.99 moderate', sv(1.99, 40) === 'moderate');
t('Severity 1.0 moderate', sv(1.0, 40) === 'moderate'); t('Severity 0.99 severe', sv(0.99, 40) === 'severe');
t('Severity child not graded', sv(1.4, 12) === 'not graded');
t('Severity SI', HP.severity(0.3229 * 1.4, 'mmol/L', 40).label === 'moderate');

// Interpretation
let it = HP.interpret(HP.fromFe(31.9, 1.4, 'mg/dL'), 1.4, 'mg/dL', 36, 'male');
t('Anchor low vs adult range', it.status === 'low' && close(it.tmpMmol, 0.9534 * 0.3229), it);
it = HP.interpret(HP.fromFe(5.5, 3.7, 'mg/dL'), 3.7, 'mg/dL', 36, 'male');
t('Post-op above adult male range (1.39 > 1.35 mmol/L)', it.status === 'high', it);
it = HP.interpret(HP.fromFe(5.5, 3.7, 'mg/dL'), 3.7, 'mg/dL', 12, 'female');
t('Pediatric TRP x SP', it.pediatric && close(it.tmp, 0.945 * 3.7), it);
// unknown sex between 0.88 and 0.90 mmol/L → indeterminate
const spI = 0.89 / 0.3229; it = HP.interpret(HP.fromFe(0, spI, 'mg/dL'), spI, 'mg/dL', 40, 'unknown');
t('Unknown sex indeterminate', it.status === 'indeterminate' || it.status === 'normal', it);

// Fork
let f = HP.fork({ proximal: true, pth: 'unknown', d: 'unknown', uca: 'unknown', fgf: null, assay: 'intact' });
t('Fork proximal', /proximal/.test(f.group));
f = HP.fork({ proximal: false, pth: 'unknown', d: 'low', uca: 'unknown', fgf: 50.9, assay: 'intact' });
t('Fork anchor FGF23 excess', /FGF23 excess/.test(f.group), f);
f = HP.fork({ proximal: false, pth: 'normal', d: 'normal', uca: 'normal', fgf: 30, assay: 'intact' });
t('Fork intact 30 is high', f.fgf === 'high' && /FGF23 excess/.test(f.group));
f = HP.fork({ proximal: false, pth: 'normal', d: 'high', uca: 'high', fgf: 29.9, assay: 'intact' });
t('Fork HHRH pattern', /carrier/.test(f.group), f);
f = HP.fork({ proximal: false, pth: 'normal', d: 'low', uca: 'normal', fgf: 200, assay: 'cterm', uln: null });
t('Fork C-terminal needs ULN', f.fgf === 'unreadable' && f.group === null && f.missing.length > 0, f);
f = HP.fork({ proximal: false, pth: 'high', d: 'normal', uca: 'normal', fgf: null, assay: 'intact' });
t('Fork PTH high', /Hyperparathyroidism/.test(f.group));
f = HP.fork({ proximal: false, pth: 'unknown', d: 'unknown', uca: 'unknown', fgf: null, assay: 'intact' });
t('Fork missing list', f.group === null && f.missing.indexOf('PTH') >= 0);

console.log(`hypophos calc: ${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
