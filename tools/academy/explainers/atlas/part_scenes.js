/* ---------- Atlas explainer scenes (Dr. Rivero, Nov 29 2026) ---------- */
var PLUM = '#3b1f4a', NAV2 = '#1f3864', TEAL_L = '#7fd1d6';
var IMGS = {}, IMG_LIST = ['kidney-gross-anatomy-2d', 'nephron-anatomy-functional-2d', 'atn-ischemic-vs-nephrotoxic-pathology', 'av-fistula-creation-maturation-v2',
  'ckd-progression-map-kdigo-heatmap', 'landmark-sglt2-revolution-empa-canvas-credence-dapa-empakidney', 'dialysis-code-blue-acls-algorithm',
  'urinary-system-anatomy-physiology-overview-hybrid', 'peritoneal-dialysis-fluid-exchange-v2', 'nephrotic-vs-nephritic-comparison',
  'hyperkalemia-management-algorithm', 'embryo-stage4-branching-morphogenesis', 'urinary-system-ct-coronal-labeled', 'urinary-tract-male-female-normal-anatomy-hybrid', 'nephron-anatomy-3d', 'glomerular-filtration-barrier-2d', 'glomerular-barrier-3d', 'kidney-gross-anatomy-3d', 'fistulogram-declotting-hybrid-v2'];
window.plates = 0;
IMG_LIST.forEach(function (n) { var im = new Image(); im.onload = function () { window.plates++; }; im.src = 'img/' + n + '.jpg'; IMGS[n] = im; });
function pic(n, X, Y, w, h, r) { var im = IMGS[n]; x.save(); rr(X, Y, w, h, r || 10); x.clip(); x.fillStyle = '#e2e8f0'; x.fillRect(X, Y, w, h);
  if (im && im.width) { var sc = Math.max(w / im.width, h / im.height), iw = im.width * sc, ih = im.height * sc; x.drawImage(im, X + (w - iw) / 2, Y + (h - ih) / 2, iw, ih); } x.restore(); }
function picFit(n, X, Y, w, h) { var im = IMGS[n]; if (!im || !im.width) return; var sc = Math.min(w / im.width, h / im.height), iw = im.width * sc, ih = im.height * sc; x.drawImage(im, X + (w - iw) / 2, Y + (h - ih) / 2, iw, ih); }
function plateCard(n, X, Y, w, h, num, title, badge) { box(X, Y, w, h, 12, '#fff', '#dfe6f0', 1.5); pic(n, X + 6, Y + 6, w - 12, h - 52, 8);
  chip(X + 12, Y + h - 40, num, NAV2, '#fff', 11, 20); if (badge) chip(X + w - 64, Y + h - 40, badge, 'rgba(26,107,114,.14)', TEAL, 11, 20);
  x.save(); rr(X, Y, w, h, 12); x.clip(); txt(title, X + 12, Y + h - 12, 12.5, NAVY, 800); x.restore(); }
function key(X, Y, label, w, pressed) { box(X, Y + (pressed ? 3 : 0), w || 46, 40, 8, pressed ? '#cbd5e1' : '#fff', '#94a3b8', 2); if (!pressed) box(X, Y + 36, w || 46, 6, 4, '#94a3b8'); txt(label, X + (w || 46) / 2, Y + 20 + (pressed ? 3 : 0), 16, NAVY, 800, 'center'); }
var CATS = [['Anatomy & Physiology', 39], ['Pathology', 31], ['Interventions', 24], ['Embryology', 8], ['Algorithms & Maps', 12], ['Landmark Trials', 11], ['Resuscitation & Emergencies', 14]];
var CATW = ['anatomy and physiology', 'pathology', 'interventions', 'embryology', 'algorithms and maps', 'landmark trials', 'resuscitation and emergencies'];

var scenes = [
  /* 1 · welcome */
  function welcome(lt, T) {
    popIn(lt, .4, R + 430, 140, function () { chip(R + 300, 70, 'RENAL CARE MATTERS', 'rgba(59,31,74,.1)', PLUM, 14, 30); txt('Nephrology Visual Atlas', R + 430, 140, 50, NAVY, 800, 'center'); });
    fade(lt, tw('One hundred thirty-nine'), function () { txt('139 illustrated plates', R + 430, 198, 26, TEAL, 800, 'center'); });
    var ps = ['kidney-gross-anatomy-2d', 'nephron-anatomy-functional-2d', 'atn-ischemic-vs-nephrotoxic-pathology', 'av-fistula-creation-maturation-v2', 'ckd-progression-map-kdigo-heatmap'];
    var cues = ['anatomy', 'anatomy', 'disease', 'procedures', 'decision pathways'];
    ps.forEach(function (n, i) { popIn(lt, tw(cues[i]) + (i === 1 ? .25 : 0), R + 125 + i * 160, 350, function () { var X = R + 55 + i * 160, Y = 246 + (i % 2) * 26; box(X - 4, Y - 4, 148, 208, 12, '#fff', '#dfe6f0', 2); pic(n, X, Y, 140, 200, 9); }); });
    [['Patients', '#2e6b3e', 'patients'], ['Students', '#0e7490', 'students'], ['Clinicians', '#3b4fb8', 'clinicians']].forEach(function (p, i) {
      popIn(lt, tw(p[2]), R + 290 + i * 150, 520, function () { chip(R + 230 + i * 150, 505, p[0], p[1], '#fff', 16, 34); }); });
  },
  /* 2 · seven categories, desktop and phone */
  function cats(lt, T) {
    var tp = tw('On a phone');
    var desk = 1 - ease(fadeIn(lt, tp - .2, .5));
    if (desk > 0) { x.save(); x.globalAlpha = desk;
      screen(R + 10, 50, 850, 540, 'Nephrology Visual Atlas');
      box(R + 30, 100, 270, 470, 12, '#fff', '#dfe6f0', 1.5); box(R + 44, 114, 242, 34, 8, '#f8fafc', '#dfe6f0'); ic('search', R + 62, 131, .34, GRAY); txt('Search illustrations…', R + 80, 131, 13, GRAY, 600);
      txt('CATEGORIES', R + 50, 168, 11, GRAY, 800);
      var k = 0; CATW.forEach(function (w, i) { if (on(lt, tw(w))) k = i; });
      CATS.forEach(function (c, i) { var Y = 184 + i * 52, act = i === k; box(R + 42, Y, 246, 42, 8, act ? NAV2 : '#fff', act ? NAV2 : '#fff'); txt(c[0], R + 56, Y + 21, 13.5, act ? '#fff' : GRAY, 700);
        box(R + 250, Y + 11, 30, 20, 10, act ? 'rgba(15,124,132,.35)' : '#f1f5f9'); txt(String(c[1]), R + 265, Y + 21, 11, act ? TEAL_L : GRAY, 800, 'center'); });
      var tl = tw('run down the left'); var hl = fadeIn(lt, tl, .3) * (1 - fadeIn(lt, tp - .4, .3)); if (hl > 0) { x.save(); x.globalAlpha = hl; box(R + 34, 176, 262, 376, 12, null, ORANGE, 3); x.restore(); }
      var grid = [['kidney-gross-anatomy-2d', '01'], ['urinary-system-anatomy-physiology-overview-hybrid', '11'], ['nephron-anatomy-functional-2d', '05'], ['kidney-gross-anatomy-3d', '02']];
      grid.forEach(function (g, i) { plateCard(g[0], R + 320 + (i % 2) * 262, 100 + Math.floor(i / 2) * 236, 248, 222, g[1], '', null); });
      x.restore(); }
    var ph = ease(fadeIn(lt, tp, .5));
    if (ph > 0) { x.save(); x.globalAlpha = ph; var PX = R + 300, PY = 60; phone(PX, PY, 270, 520);
      box(PX, PY + 22, 270, 40, 0, NAV2); txt('ATLAS', PX + 135, PY + 42, 14, '#fde68a', 800, 'center');
      x.save(); rr(PX + 6, PY + 70, 258, 44, 0); x.clip(); var sw = Math.max(0, Math.min(1, (lt - tw('swipe') - .2) / 1.6)), off = -ease(sw) * 420, cx = PX + 12 + off;
      CATS.forEach(function (c, i) { x.font = '700 13px ' + F; var w = x.measureText(c[0]).width + 26; box(cx, PY + 78, w, 30, 15, i === 2 && sw > .5 ? NAV2 : '#fff', i === 2 && sw > .5 ? NAV2 : '#cbd5e1', 1.5); txt(c[0], cx + w / 2, PY + 93, 13, i === 2 && sw > .5 ? '#fff' : NAVY, 700, 'center'); cx += w + 6; });
      x.restore();
      var gx = PX + 220 - ease(sw) * 150; if (lt > tw('swipe') && sw < 1) { x.save(); x.fillStyle = 'rgba(234,88,12,.85)'; x.beginPath(); x.arc(gx, PY + 93, 12, 0, Math.PI * 2); x.fill(); x.restore(); }
      plateCard('av-fistula-creation-maturation-v2', PX + 14, PY + 126, 242, 190, 'P10', '', null); plateCard('peritoneal-dialysis-fluid-exchange-v2', PX + 14, PY + 326, 242, 180, 'P7', '', null);
      x.restore(); }
  },
  /* 3 · filter chips, grid / list, counter */
  function filters(lt, T) {
    screen(R + 10, 50, 850, 540, 'Nephrology Visual Atlas · Anatomy & Physiology');
    var tf = tw('filter chips'), tv = tw('list view'), tc = tw('the counter');
    var chips = ['All', 'Gross &', 'Nephron &', 'Urogenital anatomy', 'Renal physiology', 'Renal imaging'], px = R + 30, pos = [];
    var sel = on(lt, tf + .5) ? 2 : 0;
    chips.forEach(function (c, i) { x.font = '700 13px ' + F; var w = x.measureText(c).width + 26; box(px, 96, w, 30, 15, i === sel ? NAV2 : '#fff', i === sel ? NAV2 : '#cbd5e1', 1.5); txt(c, px + w / 2, 111, 13, i === sel ? '#fff' : NAVY, 700, 'center'); pos.push(px + w / 2); px += w + 7; });
    tap(lt, tf + .3, pos[2], 111);
    var list = on(lt, tv + .2);
    [['grid', 0], ['list', 1]].forEach(function (b, i) { var X = R + 740 + i * 40, act = (i === 1) === list; box(X, 94, 38, 34, 6, act ? NAV2 : '#fff', '#cbd5e1', 1.5);
      x.save(); x.fillStyle = act ? TEAL_L : GRAY; if (i === 0) { for (var a = 0; a < 4; a++) x.fillRect(X + 11 + (a % 2) * 9, 103 + Math.floor(a / 2) * 9, 7, 7); } else { for (var b2 = 0; b2 < 3; b2++) x.fillRect(X + 10, 103 + b2 * 6, 18, 3.5); } x.restore(); });
    tap(lt, tv, R + 799, 111);
    var n = sel === 2 ? 5 : 39; var cl = fadeIn(lt, tc, .2); txt(n + ' illustrations', R + 730, 148, 14, cl > 0 && lt < tc + 2.5 ? ORANGE : GRAY, 800, 'right');
    var items = sel === 2 ? [['nephron-anatomy-functional-2d', '05', 'Complete Nephron'], ['nephron-anatomy-3d', '06', 'Juxtamedullary Nephron'], ['glomerular-filtration-barrier-2d', '07', 'Filtration Barrier'], ['glomerular-barrier-3d', '08', 'Podocyte & Slit Diaphragm']]
      : [['kidney-gross-anatomy-2d', '01', 'Gross Kidney Anatomy'], ['urinary-system-anatomy-physiology-overview-hybrid', '11', 'Urinary System'], ['nephron-anatomy-functional-2d', '05', 'Complete Nephron'], ['kidney-gross-anatomy-3d', '02', 'External 3D Render']];
    if (!list) items.forEach(function (g, i) { plateCard(g[0], R + 30 + i * 205, 170, 192, 250, g[1], g[2], null); });
    else items.forEach(function (g, i) { var Y = 170 + i * 92; box(R + 30, Y, 800, 80, 12, '#fff', '#dfe6f0', 1.5); pic(g[0], R + 40, Y + 8, 110, 64, 8); chip(R + 166, Y + 14, g[1], NAV2, '#fff', 11, 20); txt(g[2], R + 166, Y + 54, 16, NAVY, 800); });
  },
  /* 4 · search, within the category */
  function search(lt, T) {
    screen(R + 10, 50, 850, 540, 'Nephrology Visual Atlas · Interventions');
    var ts = tw('Type in the search'), tcat = tw('in the category');
    box(R + 30, 96, 300, 40, 9, '#f8fafc', TEAL, 2); ic('search', R + 52, 116, .38, TEAL);
    var q = 'fistula', n = Math.max(0, Math.min(q.length, Math.floor((lt - ts - .3) * 8))); txt(n ? q.slice(0, n) + (n < q.length && (T * 2 % 1) < .5 ? '|' : '') : 'Search illustrations, topics, tags…', R + 72, 116, 15, n ? INK : GRAY, n ? 700 : 600);
    box(R + 360, 96, 240, 40, 20, NAV2); txt('Interventions', R + 480, 116, 15, '#fff', 800, 'center');
    var hl = fadeIn(lt, tcat, .3); if (hl > 0) { x.save(); x.globalAlpha = hl; box(R + 354, 90, 252, 52, 24, null, ORANGE, 3); box(R + 620, 92, 220, 48, 10, '#fff7ed', '#fdba74', 2); wrapTxt('Search covers the category you are in', R + 634, 108, 200, 13, '#9a3412', 800, 18); x.restore(); }
    [['av-fistula-creation-maturation-v2', 'P10', 'AV Fistula — Creation, Maturation & Cannulation'], ['fistulogram-declotting-hybrid-v2', 'P12', 'Fistulogram & Percutaneous Declotting']].forEach(function (r, i) {
      fade(lt, ts + 1.4 + i * .3, function () { var Y = 170 + i * 120; box(R + 30, Y, 800, 104, 12, '#fff', '#dfe6f0', 1.5); pic(r[0], R + 42, Y + 10, 150, 84, 8); chip(R + 210, Y + 18, r[1], NAV2, '#fff', 12, 22); txt(r[2], R + 210, Y + 66, 17, NAVY, 800); }); });
    var w = ['titles', 'plate numbers', 'descriptions', 'tags'];
    w.forEach(function (s, i) { popIn(lt, tw(s), R + 120 + i * 170, 470, function () { chip(R + 40 + i * 190, 455, s.charAt(0).toUpperCase() + s.slice(1), 'rgba(26,107,114,.12)', TEAL, 15, 32); }); });
  },
  /* 5 · a plate, opened */
  function plate(lt, T) {
    screen(R + 10, 50, 850, 540, 'Plate 11 · Urinary System');
    var to = tw('Tap a plate'), op = ease(fadeIn(lt, to + .5, .5));
    if (op < 1) { x.save(); x.globalAlpha = 1 - op; [['kidney-gross-anatomy-2d', '01'], ['urinary-system-anatomy-physiology-overview-hybrid', '11'], ['nephron-anatomy-functional-2d', '05']].forEach(function (g, i) { plateCard(g[0], R + 40 + i * 270, 120, 250, 300, g[1], '', null); }); x.restore(); tap(lt, to + .2, R + 435, 260); }
    if (op > 0) { x.save(); x.globalAlpha = op;
      box(R + 30, 92, 420, 470, 12, '#f8fafc', '#dfe6f0'); picFit('urinary-system-anatomy-physiology-overview-hybrid', R + 40, 102, 400, 450);
      var X = R + 470;
      fade(lt, tw('plate number'), function () { chip(X, 96, 'Plate 11', NAV2, '#fff', 13, 26); });
      fade(lt, tw('drawing style'), function () { chip(X + 96, 96, 'Hybrid', 'rgba(26,107,114,.14)', TEAL, 13, 26); });
      fade(lt, tw('the title'), function () { wrapTxt('Urinary System — Full Anatomy & Physiology Overview', X, 150, 370, 20, NAVY, 800, 26); });
      fade(lt, tw('short description'), function () { wrapTxt('Comprehensive hybrid diagram of the complete urinary system: bilateral kidneys, ureters with three physiologic narrowings, bladder, and urethra.', X, 222, 370, 14.5, INK, 600, 21); });
      fade(lt, tw('numbered teaching points'), function () { txt('Teaching points', X, 330, 13, GRAY, 800); [0, 1, 2].forEach(function (i) { box(X, 346 + i * 30, 22, 22, 11, TEAL); txt(String(i + 1), X + 11, 357 + i * 30, 12, '#fff', 800, 'center'); bars(X + 32, 354 + i * 30, 320, 1, '#e2e8f0'); }); });
      fade(lt, tw('topic tags'), function () { var tx = X, ty = 456; [['GFR Reference', TEAL], ['Three Narrowings', '#b45309'], ['T12–L3 Position', NAV2], ['1–2 L/day Urine', GREEN]].forEach(function (t, i) { if (i === 2) { tx = X; ty += 36; } tx += chip(tx, ty, t[0], 'rgba(0,0,0,.05)', t[1], 12.5, 28) + 8; }); });
      x.restore(); }
  },
  /* 6 · navigating plates */
  function nav(lt, T) {
    screen(R + 10, 50, 850, 540, 'Nephrology Visual Atlas');
    var tn = tw('Previous and Next'), tk = tw('arrow keys'), tb = tw('Back to gallery'), te = tw('Escape'), td = tw('Double-tap');
    var step = on(lt, tn + .6) ? 1 : 0; step += on(lt, tk + .9) ? 1 : 0;
    var plates = [['urinary-system-anatomy-physiology-overview-hybrid', 'Plate 11'], ['urinary-system-ct-coronal-labeled', 'Plate 12'], ['urinary-tract-male-female-normal-anatomy-hybrid', 'Plate 13']];
    var back = on(lt, tb + .3) && !on(lt, td - .4);
    box(R + 30, 92, 150, 34, 17, '#fff', back || on(lt, te + .2) && !on(lt, td - .4) ? ORANGE : '#cbd5e1', 2); txt('‹ Back to gallery', R + 105, 109, 13, NAVY, 800, 'center');
    box(R + 560, 92, 280, 34, 17, '#f1f5f9'); txt('‹ Previous', R + 620, 109, 13, NAVY, 800, 'center'); txt((7 + step) + ' of 39', R + 700, 109, 13, GRAY, 800, 'center'); txt('Next ›', R + 785, 109, 13, NAVY, 800, 'center');
    tap(lt, tn + .4, R + 785, 109);
    if (!back || on(lt, td - .4)) { picFit(plates[step][0], R + 200, 140, 470, 400); chip(R + 40, 150, plates[step][1], NAV2, '#fff', 13, 26); }
    else { [['kidney-gross-anatomy-2d', '01'], ['urinary-system-anatomy-physiology-overview-hybrid', '11'], ['nephron-anatomy-functional-2d', '05']].forEach(function (g, i) { plateCard(g[0], R + 40 + i * 270, 150, 250, 300, g[1], '', null); }); }
    var kb = fadeIn(lt, tk - .2, .3) * (1 - fadeIn(lt, td - .5, .3)); if (kb > 0) { x.save(); x.globalAlpha = kb; box(R + 40, 440, 300, 120, 14, '#fff', '#cbd5e1', 2); key(R + 60, 472, '←', 46, false); key(R + 120, 472, '→', 46, on(lt, tk + .8) && lt < tk + 1.3); key(R + 200, 472, 'Esc', 64, on(lt, te + .2) && lt < te + .7); txt('Keyboard', R + 60, 458, 12, GRAY, 800); x.restore(); }
    tap(lt, td + .1, R + 435, 340); tap(lt, td + .35, R + 435, 340);
    var nt = ease(fadeIn(lt, td + .6, .5)); if (nt > 0) { x.save(); x.globalAlpha = nt; box(R + 120, 70, 700, 500, 14, '#fff', '#94a3b8', 2); box(R + 120, 70, 700, 34, 0, '#e2e8f0'); txt('urinary-tract-male-female-normal-anatomy-hybrid.webp', R + 140, 87, 12, GRAY, 700);
      var z = 1 + Math.max(0, lt - td - 1.2) * .25; x.save(); rr(R + 122, 106, 696, 462, 0); x.clip(); x.translate(R + 470, 337); x.scale(Math.min(z, 1.8), Math.min(z, 1.8)); picFit(plates[step][0], -340, -225, 680, 450); x.restore();
      chip(R + 680, 520, 'Pinch to zoom', 'rgba(15,23,42,.8)', '#fff', 13, 30); x.restore(); }
  },
  /* 7 · for patients and families */
  function patients(lt, T) {
    txt('For patients & families', R + 430, 84, 30, GREEN, 800, 'center');
    popIn(lt, tw('anatomy and physiology'), R + 220, 260, function () { box(R + 30, 120, 380, 300, 16, '#fff', '#c7e6d4', 2); pic('kidney-gross-anatomy-2d', R + 42, 132, 356, 230, 10); txt('Where the kidneys sit, how they filter', R + 48, 392, 15, NAVY, 800); });
    popIn(lt, tw('interventions'), R + 650, 260, function () { box(R + 450, 120, 380, 300, 16, '#fff', '#c7e6d4', 2); pic('av-fistula-creation-maturation-v2', R + 462, 132, 356, 230, 10); txt('A fistula, a catheter, dialysis', R + 468, 392, 15, NAVY, 800); });
    popIn(lt, tw('Bring a plate'), R + 430, 500, function () { box(R + 150, 452, 560, 80, 18, '#2e6b3e'); ic('device', R + 196, 492, .7, '#fff'); wrapTxt('Bring a plate to your next visit: “What does this mean for me?”', R + 236, 478, 450, 17, '#fff', 800, 24); });
  },
  /* 8 · for clinicians */
  function clinicians(lt, T) {
    txt('For clinicians', R + 430, 84, 30, '#3b4fb8', 800, 'center');
    [['ckd-progression-map-kdigo-heatmap', 'Algorithms & Maps', 'algorithms and maps'], ['landmark-sglt2-revolution-empa-canvas-credence-dapa-empakidney', 'Landmark Trials', 'landmark trials'], ['dialysis-code-blue-acls-algorithm', 'Resuscitation', 'resuscitation covers']].forEach(function (c, i) {
      popIn(lt, tw(c[2]), R + 160 + i * 275, 270, function () { var X = R + 30 + i * 275; box(X, 120, 260, 300, 16, '#fff', '#c7cff5', 2); pic(c[0], X + 10, 130, 240, 230, 10); txt(c[1], X + 16, 392, 16, '#3b4fb8', 800); }); });
    popIn(lt, tw('Use the plates to teach'), R + 430, 500, function () { box(R + 150, 452, 560, 80, 18, '#3b4fb8'); person(R + 200, 498, '#fff', 1); person(R + 236, 504, 'rgba(255,255,255,.7)', .8); person(R + 266, 504, 'rgba(255,255,255,.7)', .8);
      wrapTxt('Teach students and staff, or explain a plan at the bedside.', R + 300, 480, 390, 17, '#fff', 800, 24); });
  },
  /* 9 · closing */
  function close(lt, T) {
    popIn(lt, .3, R + 430, 200, function () { box(R + 110, 100, 640, 170, 22, '#fff', '#dfe6f0', 2); x.save(); rr(R + 110, 100, 640, 170, 22); x.clip(); x.fillStyle = PLUM; x.fillRect(R + 110, 100, 640, 8); x.restore();
      ic('book', R + 180, 185, .9, PLUM); wrapTxt('Illustrations for education: see it, understand it, ask about it.', R + 240, 168, 470, 22, NAVY, 800, 32); });
    fade(lt, tw('never replace'), function () { box(R + 110, 290, 640, 70, 16, '#fff7ed', '#fdba74', 2); wrapTxt('They support, but never replace, clinical judgment or your own doctor’s advice.', R + 140, 316, 590, 17, '#9a3412', 800, 24); });
    popIn(lt, tw('Find the Atlas'), R + 430, 430, function () { box(R + 130, 400, 600, 64, 32, NAVY); txt('renalcarematters.com  ›  Atlas', R + 430, 432, 24, '#fff', 800, 'center'); });
  }
];
