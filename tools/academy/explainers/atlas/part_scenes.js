/* ---------- Atlas explainer scenes (walkthrough, Nov 30 2026) ---------- */
var PLUM = '#3b1f4a', PLUM2 = '#5b2d6e', NAV2 = '#1f3864', TEAL_L = '#7fd1d6', GOLDL = '#f5c542';
var IMG_LIST = ['kidney-gross-anatomy-2d', 'nephron-anatomy-functional-2d', 'hydronephrosis-anatomy-hybrid', 'ckd-whole-body-effects-map', 'hyperkalemia-management-algorithm',
  'av-fistula-creation-maturation-v2', 'landmark-acei-arb-revolution-rein-renaal-idnt', 'acls-adult-cardiac-arrest-algorithm', 'embryo-stage3-ureteric-bud-induction',
  'adpkd-gross-architecture-3d', 'bph-upstream-obstructive-effects-hybrid', 'kidney-gross-anatomy-3d', 'glomerular-filtration-barrier-2d', 'percutaneous-kidney-biopsy-v2',
  'peritoneal-dialysis-fluid-exchange-v2', 'nephrotic-vs-nephritic-comparison', 'kidney-cyst-simple-vs-complex-hybrid', 'venous-congestion-vexus-hybrid',
  'us-hydro-moderate', 'us-hydro-doppler', 'us-hydro-end-stage', 'path-crescentic', '3d-kidney', '3d-nephron', '3d-transplant', '3d-hd', '3d-hydro', '3d-adpkd', '3d-biopsy'];
var IMGS = {}; window.plates = 0; window.NIMG = IMG_LIST.length;
IMG_LIST.forEach(function (n) { var im = new Image(); im.onload = function () { window.plates++; }; im.src = 'img/' + n + (n.indexOf('3d-') === 0 ? '.png' : '.jpg'); IMGS[n] = im; });
function pic(n, X, Y, w, h, r) { var im = IMGS[n]; x.save(); rr(X, Y, w, h, r || 10); x.clip(); x.fillStyle = '#e2e8f0'; x.fillRect(X, Y, w, h);
  if (im && im.width) { var sc = Math.max(w / im.width, h / im.height), iw = im.width * sc, ih = im.height * sc; x.drawImage(im, X + (w - iw) / 2, Y + (h - ih) / 2, iw, ih); } x.restore(); }
function picFit(n, X, Y, w, h) { var im = IMGS[n]; if (!im || !im.width) return [X, Y, 0, 0]; var sc = Math.min(w / im.width, h / im.height), iw = im.width * sc, ih = im.height * sc; x.drawImage(im, X + (w - iw) / 2, Y + (h - ih) / 2, iw, ih); return [X + (w - iw) / 2, Y + (h - ih) / 2, iw, ih]; }
function plateCard(n, X, Y, w, h, num, title, badge) { box(X, Y, w, h, 12, '#fff', '#dfe6f0', 1.5); pic(n, X + 6, Y + 6, w - 12, h - (title ? 62 : 40), 8);
  chip(X + 10, Y + h - (title ? 54 : 30), num, '#f1f5f9', GRAY, 11, 20);
  if (title) { x.save(); rr(X, Y, w, h, 12); x.clip(); wrapTxt(title, X + 12, Y + h - 22, w - 24, 12.5, NAVY, 800, 15); x.restore(); } }
function key(X, Y, label, w, pressed) { box(X, Y + (pressed ? 3 : 0), w || 46, 40, 8, pressed ? '#cbd5e1' : '#fff', '#94a3b8', 2); if (!pressed) box(X, Y + 36, w || 46, 6, 4, '#94a3b8'); txt(label, X + (w || 46) / 2, Y + 20 + (pressed ? 3 : 0), 16, NAVY, 800, 'center'); }
function hl(lt, a, b, X, Y, w, h, col) { var u = fadeIn(lt, a, .25) * (1 - fadeIn(lt, b, .3)); if (u <= 0) return; x.save(); x.globalAlpha = u; box(X - 4, Y - 4, w + 8, h + 8, 12, null, col || ORANGE, 3.5); x.restore(); }
function btn(X, Y, label, w, act, iconK) { box(X, Y, w, 32, 9, act ? NAV2 : '#fff', act ? NAV2 : '#cbd5e1', 1.5); txt(label, X + w / 2 + (iconK ? 9 : 0), Y + 16, 12.5, act ? '#fff' : NAVY, 800, 'center'); if (iconK) ic(iconK, X + 16, Y + 16, .3, act ? '#fff' : NAVY); }
function heroBand(X, Y, w, h) { x.save(); rr(X, Y, w, h, 0); x.clip(); var g = x.createLinearGradient(X, Y, X + w, Y + h); g.addColorStop(0, PLUM); g.addColorStop(1, PLUM2); x.fillStyle = g; x.fillRect(X, Y, w, h);
  x.fillStyle = 'rgba(255,255,255,.05)'; for (var k = 0; k < 5; k++) { x.beginPath(); x.arc(X + w - 80 - k * 70, Y + 40 + (k % 2) * 50, 30 + k * 6, 0, Math.PI * 2); x.fill(); } x.restore(); }
var CATS = [['Anatomy', 21, 'kidney-gross-anatomy-2d', '#0f766e'], ['Physiology', 19, 'nephron-anatomy-functional-2d', '#1d4ed8'], ['Pathology', 58, 'hydronephrosis-anatomy-hybrid', '#b91c1c'],
  ['Kidney & the Body', 25, 'ckd-whole-body-effects-map', '#7c3aed'], ['Algorithms & Maps', 15, 'hyperkalemia-management-algorithm', '#c2410c'], ['Interventions', 26, 'av-fistula-creation-maturation-v2', '#3b4fb8'],
  ['Landmark Trials', 26, 'landmark-acei-arb-revolution-rein-renaal-idnt', '#a16207'], ['Resuscitation & Emergencies', 14, 'acls-adult-cardiac-arrest-algorithm', '#be123c'], ['Embryology', 8, 'embryo-stage3-ureteric-bud-induction', '#15803d']];
var TEACH = [['Big idea', '#0f766e', '#ccfbf1'], ['Mechanism', '#475569', '#e2e8f0'], ['Why it matters', '#15803d', '#dcfce7'], ['At the bedside', '#c2410c', '#ffedd5'], ['Pitfall', '#b91c1c', '#fee2e2']];
/* the stage camera: smooth pan/zoom of the content */
function cam(z, cx, cy, fn) { x.save(); x.translate(cx, cy); x.scale(z, z); x.translate(-cx, -cy); fn(); x.restore(); }

var scenes = [
  /* 1 · welcome */
  function welcome(lt, T) {
    popIn(lt, .4, R + 430, 120, function () { chip(R + 318, 54, 'RENAL CARE MATTERS', 'rgba(59,31,74,.1)', PLUM, 14, 30); txt('Nephrology Visual Atlas', R + 430, 124, 50, NAVY, 800, 'center'); });
    var t2 = tw('two hundred twelve'); fade(lt, t2, function () { var n = Math.round(212 * ease(fadeIn(lt, t2, 1.4))); txt(n + ' illustrated plates', R + 430, 182, 28, TEAL, 800, 'center'); });
    var ps = ['kidney-gross-anatomy-2d', 'nephron-anatomy-functional-2d', 'hydronephrosis-anatomy-hybrid', 'av-fistula-creation-maturation-v2', 'landmark-acei-arb-revolution-rein-renaal-idnt'];
    var cues = [tw('from anatomy'), tw('from anatomy') + .35, tw('the kidney'), tw('to landmark') - .3, tw('landmark trials')];
    ps.forEach(function (n, i) { popIn(lt, cues[i], R + 125 + i * 160, 340, function () { var X = R + 55 + i * 160, Y = 232 + (i % 2) * 26, a = (i - 2) * .05; x.save(); x.translate(X + 70, Y + 100); x.rotate(a); x.translate(-X - 70, -Y - 100);
      box(X - 4, Y - 4, 148, 208, 12, '#fff', '#dfe6f0', 2); pic(n, X, Y, 140, 200, 9); x.restore(); }); });
    [['Patients', '#2e6b3e', 'patients'], ['Students', '#0e7490', 'students'], ['Clinicians', '#3b4fb8', 'clinicians']].forEach(function (p, i) {
      popIn(lt, tw(p[2]), R + 290 + i * 150, 522, function () { chip(R + 236 + i * 150, 506, p[0], p[1], '#fff', 16, 34); }); });
    fade(lt, tw('free for'), function () { chip(R + 380, 560, 'Free', 'rgba(46,107,62,.12)', GREEN, 15, 30); });
  },
  /* 2 · search the whole Atlas, or tap a topic */
  function search(lt, T) {
    var X = R + 10, Y = 50; screen(X, Y, 850, 540, 'renalcarematters.com · Nephrology Visual Atlas');
    heroBand(X + 2, Y + 34, 846, 210);
    txt('Nephrology', X + 36, Y + 78, 30, '#fff', 800); txt('Visual Atlas', X + 36, Y + 114, 30, GOLDL, 800);
    [['212', 'plates'], ['9', 'categories'], ['20', '3D models']].forEach(function (s, i) { box(X + 560 + i * 92, Y + 60, 84, 66, 10, 'rgba(255,255,255,.08)', 'rgba(255,255,255,.2)', 1); txt(s[0], X + 602 + i * 92, Y + 86, 22, GOLDL, 800, 'center'); txt(s[1], X + 602 + i * 92, Y + 110, 10.5, 'rgba(255,255,255,.75)', 700, 'center'); });
    var ts = tw('Type in'), tt = tw('tap one');
    var focus = on(lt, ts - .2);
    box(X + 36, Y + 144, 470, 44, 22, '#fff', focus ? GOLDL : '#e2e8f0', focus ? 3 : 1.5); ic('search', X + 62, Y + 166, .36, GRAY);
    var q = on(lt, tt + .5) ? 'AV fistula' : 'hydronephrosis', n = on(lt, tt + .5) ? q.length : Math.max(0, Math.min(q.length, Math.floor((lt - ts - .3) * 11)));
    txt(n ? q.slice(0, n) + (n < q.length ? '|' : '') : 'Search all 212 illustrations: a structure, disease, drug or trial', X + 84, Y + 166, n ? 16 : 13, n ? INK : GRAY, n ? 700 : 600);
    var chips = ['Glomerulus', 'Hyperkalemia', 'AV fistula', 'SGLT2 inhibitors', 'For patients'], cx = X + 70, pos = [];
    txt('TRY', X + 38, Y + 214, 10.5, 'rgba(255,255,255,.7)', 800);
    chips.forEach(function (c, i) { x.font = '700 12px ' + F; var w = x.measureText(c).width + 22, act = i === 2 && on(lt, tt + .4); box(cx, Y + 202, w, 26, 13, act ? GOLDL : 'rgba(255,255,255,.12)', 'rgba(255,255,255,.35)', 1); txt(c, cx + w / 2, Y + 215, 12, act ? PLUM : '#fff', 700, 'center'); pos.push([cx, w]); cx += w + 7; });
    hl(lt, tw('suggested topics') - .1, tt + .9, pos[0][0], Y + 202, pos[4][0] + pos[4][1] - pos[0][0], 26);
    tap(lt, tt + .2, pos[2][0] + pos[2][1] / 2, Y + 215);
    // results
    var res = on(lt, tt + .5) ? [['av-fistula-creation-maturation-v2', 'Interventions', 'AV Fistula: Creation, Maturation & Cannulation'], ['percutaneous-kidney-biopsy-v2', 'Interventions', 'Percutaneous Kidney Biopsy'], ['kidney-gross-anatomy-3d', 'Anatomy', 'Gross Kidney Anatomy, External 3D']]
      : [['hydronephrosis-anatomy-hybrid', 'Pathology', 'Hydronephrosis: Grading, Causes & Management'], ['bph-upstream-obstructive-effects-hybrid', 'Pathology', 'BPH: Bladder Outlet Obstruction'], ['kidney-cyst-simple-vs-complex-hybrid', 'Pathology', 'Simple vs Complex Kidney Cyst']];
    var ra = fadeIn(lt, ts + 1.4, .4);
    if (ra > 0) { x.save(); x.globalAlpha = ra; txt('Results from every category', X + 36, Y + 270, 13, GRAY, 800);
      res.forEach(function (r, i) { var cxx = X + 36 + i * 268; box(cxx, Y + 286, 252, 236, 12, '#fff', '#dfe6f0', 1.5); pic(r[0], cxx + 6, Y + 292, 240, 150, 8); txt(r[1].toUpperCase(), cxx + 14, Y + 460, 10.5, '#b91c1c', 800); wrapTxt(r[2], cxx + 14, Y + 482, 224, 13, NAVY, 800, 17); }); x.restore(); }
  },
  /* 3 · nine categories, newest plates */
  function cats(lt, T) {
    var X = R + 10, Y = 50; screen(X, Y, 850, 540, 'Nephrology Visual Atlas');
    var tn = tw('The newest'), sh = ease(fadeIn(lt, tn - .3, .8)) * 150;
    x.save(); rr(X + 2, Y + 36, 846, 502, 0); x.clip(); x.translate(0, -sh);
    txt('Explore by category', X + 30, Y + 66, 18, NAVY, 800); txt('9 categories · 212 illustrations', X + 820, Y + 66, 12, GRAY, 700, 'right');
    var words = ['anatomy', 'physiology', 'pathology', 'the kidney and the body', '', 'interventions', '', '', 'embryology'], act = -1;
    words.forEach(function (w, i) { if (w && on(lt, tw(w) - .1)) act = i; }); if (on(lt, tn - .4)) act = -1;
    CATS.forEach(function (c, i) { var cx = X + 30 + (i % 3) * 266, cy = Y + 88 + Math.floor(i / 3) * 96, a = popIn; 
      popIn(lt, tw('nine') + i * .09, cx + 125, cy + 40, function () { box(cx, cy, 252, 84, 12, '#fff', i === act ? c[3] : '#dfe6f0', i === act ? 3 : 1.5); x.save(); rr(cx, cy, 252, 84, 12); x.clip(); x.fillStyle = c[3]; x.fillRect(cx, cy, 5, 84); x.restore();
        pic(c[2], cx + 12, cy + 10, 88, 64, 6); wrapTxt(c[0], cx + 110, cy + 30, 108, 14, NAVY, 800, 17); box(cx + 214, cy + 32, 30, 22, 11, 'rgba(0,0,0,.05)'); txt(String(c[1]), cx + 229, cy + 43, 12, c[3], 800, 'center'); }); });
    if (act >= 0) tap(lt, tw(words[act]) + .15, X + 30 + (act % 3) * 266 + 60, Y + 88 + Math.floor(act / 3) * 96 + 42);
    fade(lt, tn - .3, function () { var ry = Y + 400; txt('Recently added', X + 30, ry, 18, NAVY, 800); chip(X + 190, ry - 13, 'NEW', '#fde68a', '#92400e', 11, 24);
      ['venous-congestion-vexus-hybrid', 'adpkd-gross-architecture-3d', 'nephrotic-vs-nephritic-comparison', 'peritoneal-dialysis-fluid-exchange-v2', 'glomerular-filtration-barrier-2d'].forEach(function (n, i) {
        popIn(lt, tn + .1 + i * .18, X + 110 + i * 162, ry + 110, function () { var cx = X + 30 + i * 162; box(cx, ry + 24, 150, 170, 12, '#fff', '#dfe6f0', 1.5); pic(n, cx + 6, ry + 30, 138, 110, 8); bars(cx + 12, ry + 158, 120, 2, '#cbd5e1'); }); }); });
    x.restore();
  },
  /* 4 · filter chips, grid / list, saved plates */
  function filters(lt, T) {
    var X = R + 10, Y = 50; screen(X, Y, 850, 540, 'Nephrology Visual Atlas · Anatomy');
    var tf = tw('filter chips'), tv = tw('the list'), tsv = tw('Saved plates');
    // sidebar
    box(X + 20, Y + 50, 200, 470, 12, '#f8fafc', '#e2e8f0'); txt('CATEGORIES', X + 36, Y + 72, 10.5, GRAY, 800);
    var saved = on(lt, tsv + .3) ? 1 : 0;
    CATS.slice(0, 9).forEach(function (c, i) { var cy = Y + 86 + i * 40, act = i === 0; box(X + 30, cy, 180, 32, 8, act ? NAV2 : 'rgba(0,0,0,0)'); txt(c[0].replace('Resuscitation & Emergencies', 'Resuscitation'), X + 44, cy + 16, 12.5, act ? '#fff' : INK, 700); txt(String(c[1]), X + 200, cy + 16, 11, act ? TEAL_L : GRAY, 800, 'right'); });
    var sy = Y + 86 + 9 * 40; box(X + 30, sy, 180, 32, 8, on(lt, tsv + .6) ? '#fef3c7' : 'rgba(0,0,0,0)'); x.save(); x.fillStyle = '#d97706'; star(X + 46, sy + 16, 7); x.restore(); txt('Saved plates', X + 60, sy + 16, 12.5, INK, 700); txt(String(saved), X + 200, sy + 16, 11, '#b45309', 800, 'right');
    hl(lt, tsv - .1, tsv + 2.2, X + 30, sy, 180, 32);
    // chips
    var chips = ['All', 'Gross & spatial', 'Nephron & filtration', 'Urogenital anatomy', 'Imaging'], px = X + 236, pos = [], sel = on(lt, tf + .5) ? 2 : 0;
    chips.forEach(function (c, i) { x.font = '700 12px ' + F; var w = x.measureText(c).width + 22; box(px, Y + 52, w, 28, 14, i === sel ? NAV2 : '#fff', i === sel ? NAV2 : '#cbd5e1', 1.5); txt(c, px + w / 2, Y + 66, 12, i === sel ? '#fff' : NAVY, 700, 'center'); pos.push(px + w / 2); px += w + 6; });
    hl(lt, tf - .2, tf + 1.2, X + 232, Y + 48, px - X - 236, 28);
    tap(lt, tf + .3, pos[2], Y + 66);
    var list = on(lt, tv + .2);
    [0, 1].forEach(function (i) { var bx = X + 762 + i * 36, act = (i === 1) === list; box(bx, Y + 50, 32, 32, 7, act ? NAV2 : '#fff', '#cbd5e1', 1.5); x.save(); x.fillStyle = act ? TEAL_L : GRAY;
      if (i === 0) { for (var a = 0; a < 4; a++) x.fillRect(bx + 9 + (a % 2) * 8, bx * 0 + Y + 59 + Math.floor(a / 2) * 8, 6, 6); } else { for (var b2 = 0; b2 < 3; b2++) x.fillRect(bx + 8, Y + 59 + b2 * 6, 16, 3.5); } x.restore(); });
    hl(lt, tw('grid') - .1, tv + 1.4, X + 758, Y + 46, 72, 40); tap(lt, tv, X + 814, Y + 66);
    var items = sel === 2 ? [['nephron-anatomy-functional-2d', '05', 'Complete Nephron'], ['glomerular-filtration-barrier-2d', '07', 'Filtration Barrier'], ['kidney-gross-anatomy-2d', '01', 'Gross Kidney Anatomy']]
      : [['kidney-gross-anatomy-2d', '01', 'Gross Kidney Anatomy'], ['kidney-gross-anatomy-3d', '02', 'External 3D Render'], ['nephron-anatomy-functional-2d', '05', 'Complete Nephron']];
    if (!list) items.forEach(function (g, i) { var cx = X + 236 + i * 200, cy = Y + 100; plateCard(g[0], cx, cy, 186, 250, g[1], g[2], null);
      if (i === 0) { var sv = on(lt, tsv + .3); x.save(); x.fillStyle = sv ? '#f59e0b' : 'rgba(255,255,255,.9)'; x.strokeStyle = '#b45309'; x.lineWidth = 2; star(cx + 164, cy + 22, 11, !sv); x.restore(); } });
    else items.forEach(function (g, i) { var cy = Y + 100 + i * 88; box(X + 236, cy, 590, 78, 12, '#fff', '#dfe6f0', 1.5); pic(g[0], X + 246, cy + 8, 104, 62, 8); chip(X + 364, cy + 12, g[1], '#f1f5f9', GRAY, 11, 20); txt(g[2], X + 364, cy + 52, 15, NAVY, 800);
      if (i === 0) { var sv2 = on(lt, tsv + .3); x.save(); x.fillStyle = sv2 ? '#f59e0b' : '#fff'; x.strokeStyle = '#b45309'; x.lineWidth = 2; star(X + 800, cy + 38, 11, !sv2); x.restore(); } });
    tap(lt, tsv + .1, list ? X + 800 : X + 400, list ? Y + 138 : Y + 122);
  },
  /* 5 · open a plate: title, description, teaching points */
  function plate(lt, T) {
    var X = R + 10, Y = 50; screen(X, Y, 850, 540, 'Plate 11 · Hydronephrosis');
    var to = tw('Tap a plate'), op = ease(fadeIn(lt, to + .5, .5));
    if (op < 1) { x.save(); x.globalAlpha = 1 - op; [['adpkd-gross-architecture-3d', '10'], ['hydronephrosis-anatomy-hybrid', '11'], ['bph-upstream-obstructive-effects-hybrid', '12']].forEach(function (g, i) { plateCard(g[0], X + 30 + i * 270, Y + 70, 250, 300, g[1], '', null); }); x.restore(); tap(lt, to + .2, X + 425, Y + 210); }
    if (op > 0) { x.save(); x.globalAlpha = op;
      box(X + 20, Y + 50, 360, 470, 12, '#f8fafc', '#dfe6f0'); picFit('hydronephrosis-anatomy-hybrid', X + 26, Y + 56, 348, 458);
      var cX = X + 400; fade(lt, to + .7, function () { ['Full screen', 'Share', 'Copy link', 'Save', 'Test yourself', 'Print'].forEach(function (b, i) { var w = [74, 50, 64, 44, 84, 46][i], bx = cX + [0, 78, 132, 200, 248, 336][i]; box(bx, Y + 52, w, 22, 6, '#fff', '#cbd5e1', 1); txt(b, bx + w / 2, Y + 63, 10, NAVY, 700, 'center'); }); });
      fade(lt, tw('its title'), function () { wrapTxt('Hydronephrosis: SFU Grading I–IV, Causes & Management', cX, Y + 100, 420, 19, NAVY, 800, 24); });
      hl(lt, tw('its title') - .1, tw('a short') - .2, cX, Y + 86, 420, 52);
      fade(lt, tw('a short description'), function () { bars(cX, Y + 156, 420, 3, '#cbd5e1', 13); });
      hl(lt, tw('a short description') - .1, tw('five teaching'), cX, Y + 150, 420, 36);
      fade(lt, tw('five teaching'), function () { box(cX, Y + 200, 430, 318, 12, '#fff', '#dfe6f0', 1.5); txt('TEACHING POINTS', cX + 16, Y + 222, 11, GRAY, 800); });
      var cue = [tw('the big idea'), tw('the mechanism'), tw('why it matters'), tw('what to do'), tw('a common pitfall')];
      TEACH.forEach(function (t, i) { popIn(lt, cue[i], cX + 60, Y + 256 + i * 54, function () { var ty = Y + 238 + i * 54; box(cX + 14, ty + 4, 106, 26, 13, t[2]); txt(t[0], cX + 67, ty + 17, 11.5, t[1], 800, 'center'); bars(cX + 134, ty + 10, 278, 2, '#e2e8f0', 13); }); });
      x.restore(); }
  },
  /* 6 · in plain words, real images, the guides */
  function more(lt, T) {
    var X = R + 10, Y = 50; screen(X, Y, 850, 540, 'Plate 11 · Hydronephrosis');
    var tp = tw('In plain words'), tr = tw('See it on real'), tg = tw('Read more');
    fade(lt, .2, function () { box(X + 30, Y + 50, 790, 40, 10, '#fff', '#dfe6f0', 1.5); txt('TEACHING POINTS  ·  Big idea  ·  Mechanism  ·  Why it matters  ·  At the bedside  ·  Pitfall', X + 46, Y + 70, 12, GRAY, 700); });
    fade(lt, tp - .2, function () { box(X + 30, Y + 104, 790, 82, 12, '#effaf3', '#86efac', 2); x.save(); x.fillStyle = '#15803d'; x.fillRect(X + 30, Y + 104, 6, 82); x.restore();
      txt('IN PLAIN WORDS', X + 52, Y + 126, 11, '#15803d', 800); wrapTxt('Hydronephrosis is swelling of the kidney when urine cannot drain. This shows its grades, causes and treatment.', X + 52, Y + 152, 750, 15.5, INK, 700, 21); });
    hl(lt, tp - .1, tr - .3, X + 30, Y + 104, 790, 82, '#16a34a');
    fade(lt, tr - .2, function () { txt('SEE IT ON REAL IMAGES', X + 30, Y + 212, 11, GRAY, 800);
      [['us-hydro-moderate', 'Moderate hydronephrosis'], ['us-hydro-doppler', 'Hydronephrosis versus vessels'], ['us-hydro-end-stage', 'End-stage hydronephrosis']].forEach(function (r, i) { var cx = X + 30 + i * 266; box(cx, Y + 226, 254, 70, 10, '#fff', '#dfe6f0', 1.5); pic(r[0], cx + 8, Y + 234, 80, 54, 6); txt('RADIOLOGY', cx + 98, Y + 246, 10, '#7c3aed', 800); wrapTxt(r[1], cx + 98, Y + 266, 150, 12.5, NAVY, 800, 15); }); });
    hl(lt, tr, tg - .2, X + 30, Y + 226, 254, 70); tap(lt, tr + .9, X + 70, Y + 262);
    var pv = fadeIn(lt, tr + 1.3, .3) * (1 - fadeIn(lt, tg - .5, .3)); if (pv > 0) { x.save(); x.globalAlpha = pv; box(X + 460, Y + 300, 360, 230, 14, '#0f172a', '#334155', 2); picFit('us-hydro-moderate', X + 470, Y + 310, 340, 210);
      var u = 44 / 100, v = 43 / 100, p = picFit('us-hydro-moderate', X + 470, Y + 310, 340, 210), mx = p[0] + p[2] * u, my = p[1] + p[3] * v; x.fillStyle = GOLDL; x.beginPath(); x.arc(mx, my, 7, 0, Math.PI * 2); x.fill(); chip(mx + 12, my - 12, 'Dilated calyx', '#fff', NAVY, 11, 22); x.restore(); }
    fade(lt, tg - .2, function () { txt('READ MORE IN THE GUIDES', X + 30, Y + 328, 11, GRAY, 800);
      ['Managing Kidney Stones', 'When Your Prostate Blocks the Flow: A Guide to BPH'].forEach(function (g, i) { var gy = Y + 342 + i * 56; box(X + 30, gy, 790, 46, 10, '#fff', '#dfe6f0', 1.5); txt(g, X + 48, gy + 23, 14, NAVY, 800); txt('›', X + 800, gy + 23, 20, NAVY, 800, 'right'); }); });
    hl(lt, tg, tg + 2.5, X + 30, Y + 342, 790, 46); tap(lt, tg + 1.1, X + 200, Y + 365);
  },
  /* 7 · the buttons above the title, Previous and Next */
  function buttons(lt, T) {
    var X = R + 10, Y = 50; screen(X, Y, 850, 540, 'Plate 11 · Hydronephrosis');
    var names = ['Full screen', 'Share', 'Copy link', 'Save', 'Test yourself', 'Print'], icons = ['focus', null, null, null, 'test', null];
    var cues = [tw('full screen'), tw('share or'), tw('copy its link'), tw('save it'), tw('test yourself'), tw('print it')];
    var tn = tw('Previous and Next'), stepN = on(lt, tn + 1.2) ? 1 : 0;
    var full = fadeIn(lt, cues[0] + .3, .3) * (1 - fadeIn(lt, cues[1] - .2, .3));
    // nav row
    box(X + 30, Y + 48, 790, 30, 8, '#f8fafc'); txt('‹ Previous', X + 80, Y + 63, 12.5, NAVY, 800, 'center'); txt((9 + stepN) + ' of 58', X + 425, Y + 63, 12.5, GRAY, 800, 'center'); txt('Next ›', X + 780, Y + 63, 12.5, NAVY, 800, 'center');
    hl(lt, tn - .1, tn + 2.4, X + 30, Y + 48, 790, 30); tap(lt, tn + .9, X + 780, Y + 63);
    var plateImg = stepN ? 'bph-upstream-obstructive-effects-hybrid' : 'hydronephrosis-anatomy-hybrid';
    box(X + 30, Y + 88, 790, 300, 12, '#f8fafc', '#dfe6f0'); picFit(plateImg, X + 36, Y + 94, 778, 288);
    var bx = X + 30, bpos = [];
    names.forEach(function (b, i) { x.font = '800 12.5px ' + F; var w = x.measureText(b).width + 30; var act = on(lt, cues[i] + .2) && (i === 3 ? true : lt < (cues[i + 1] || 99) - .2); btn(bx, Y + 398, b, w, i === 3 && on(lt, cues[3] + .2), null); bpos.push([bx, w]); bx += w + 8; });
    names.forEach(function (b, i) { hl(lt, cues[i] - .15, (cues[i + 1] || tn) - .25, bpos[i][0], Y + 398, bpos[i][1], 32); tap(lt, cues[i] + .05, bpos[i][0] + bpos[i][1] / 2, Y + 414); });
    fade(lt, stepN ? 99 : 0, function () { txt('Hydronephrosis: SFU Grading I–IV, Causes & Management', X + 30, Y + 456, 18, NAVY, 800); bars(X + 30, Y + 482, 700, 2, '#cbd5e1', 13); });
    if (stepN) { txt('BPH: Prostate Enlargement & Upstream Effects', X + 30, Y + 456, 18, NAVY, 800); bars(X + 30, Y + 482, 700, 2, '#cbd5e1', 13); }
    // consequences
    if (full > 0) { x.save(); x.globalAlpha = full; box(R - 10, 30, 900, 580, 16, '#0b1220'); picFit('hydronephrosis-anatomy-hybrid', R + 10, 50, 860, 540); chip(R + 700, 556, 'Pinch to zoom', 'rgba(255,255,255,.9)', NAVY, 12, 28); x.restore(); }
    fade(lt, cues[1] + .2, function (a) { if (lt > cues[2] + .1) return; box(X + 560, Y + 150, 230, 150, 14, '#fff', '#cbd5e1', 2); txt('Share', X + 580, Y + 174, 14, NAVY, 800); ['Messages', 'Mail', 'Viber', 'Facebook'].forEach(function (s, i) { box(X + 580 + (i % 2) * 104, Y + 194 + Math.floor(i / 2) * 46, 94, 36, 8, '#f1f5f9'); txt(s, X + 627 + (i % 2) * 104, Y + 212 + Math.floor(i / 2) * 46, 12, NAVY, 700, 'center'); }); });
    fade(lt, cues[2] + .3, function () { if (lt > cues[3] + .1) return; chip(X + 330, Y + 340, '✓ Link copied', NAV2, '#fff', 14, 34); });
    fade(lt, cues[4] + .3, function () { if (lt > cues[5] + .1) return; box(X + 200, Y + 120, 460, 220, 14, '#fff', '#cbd5e1', 2); txt('Test yourself · Plate 11', X + 220, Y + 146, 14, NAVY, 800); txt('Which statement is the big idea on this plate?', X + 220, Y + 176, 13.5, INK, 700); [0, 1, 2].forEach(function (i) { box(X + 220, Y + 196 + i * 44, 420, 36, 8, i === 1 && on(lt, cues[4] + 1) ? '#dcfce7' : '#f8fafc', i === 1 && on(lt, cues[4] + 1) ? '#16a34a' : '#e2e8f0', 1.5); bars(X + 236, Y + 212 + i * 44, 360, 1, '#cbd5e1'); }); if (on(lt, cues[4] + 1)) check(X + 620, Y + 258, 1, '#16a34a'); tap(lt, cues[4] + .7, X + 430, Y + 258); });
    fade(lt, cues[5] + .3, function () { if (lt > tn - .2) return; box(X + 330, Y + 110, 190, 260, 6, '#fff', '#94a3b8', 2); pic('hydronephrosis-anatomy-hybrid', X + 346, Y + 126, 158, 110, 4); bars(X + 346, Y + 254, 158, 7, '#cbd5e1', 13); chip(X + 372, Y + 380, 'One A4 page', NAV2, '#fff', 12, 26); });
  },
  /* 8 · quiz me */
  function quiz(lt, T) {
    var X = R + 10, Y = 50; screen(X, Y, 850, 540, 'Nephrology Visual Atlas · Anatomy');
    var tq = tw('Quiz me'), tt = tw('ten questions'), ts = tw('saved plates');
    box(X + 30, Y + 50, 120, 32, 16, '#fff', NAV2, 2); ic('test', X + 52, Y + 66, .3, NAV2); txt('Quiz me', X + 100, Y + 66, 13, NAV2, 800, 'center');
    hl(lt, tq - .2, tq + .8, X + 30, Y + 50, 120, 32); tap(lt, tq + .3, X + 90, Y + 66);
    var m = ease(fadeIn(lt, tq + .7, .4)); if (m <= 0) { [['kidney-gross-anatomy-2d', '01'], ['kidney-gross-anatomy-3d', '02'], ['nephron-anatomy-functional-2d', '05']].forEach(function (g, i) { plateCard(g[0], X + 30 + i * 270, Y + 100, 250, 300, g[1], '', null); }); return; }
    x.save(); x.globalAlpha = m; box(X + 140, Y + 46, 570, 482, 16, '#fff', '#cbd5e1', 2);
    txt('Quiz · Anatomy', X + 164, Y + 72, 15, NAVY, 800); var qn = on(lt, ts - .3) ? 2 : 1, right = on(lt, tt + 1.6) ? 1 : 0;
    txt('Question ' + qn + ' of 10 · ' + right + ' right', X + 164, Y + 94, 12, on(lt, tt) && lt < tt + 1.6 ? ORANGE : GRAY, 700);
    box(X + 164, Y + 110, 522, 190, 10, '#f8fafc', '#e2e8f0'); picFit(qn === 1 ? 'glomerular-filtration-barrier-2d' : 'nephron-anatomy-functional-2d', X + 170, Y + 140, 510, 156); box(X + 164, Y + 110, 522, 28, 0, PLUM); txt('TITLE HIDDEN', X + 425, Y + 124, 11, '#fde68a', 800, 'center');
    txt('Which plate is this?', X + 164, Y + 322, 15, NAVY, 800);
    var opts = qn === 1 ? ['Filtration Barrier: Trilaminar Cross-Section', 'Gross Kidney Anatomy: Coronal Cross-Section', 'Complete Nephron: Functional Diagram', 'CT Urogram: Phases & Protocol'] : ['Juxtamedullary Nephron in Renal Context', 'Complete Nephron: Functional Diagram', 'Renal Arterial Tree', 'Urinary System Overview'];
    opts.forEach(function (o, i) { var oy = Y + 340 + i * 44, good = qn === 1 && i === 0 && on(lt, tt + 1.1); box(X + 164, oy, 522, 36, 8, good ? '#dcfce7' : '#fff', good ? '#16a34a' : '#e2e8f0', 1.5); txt(o, X + 180, oy + 18, 13, INK, 700); if (good) check(X + 664, oy + 18, 1, '#16a34a'); });
    if (qn === 1) tap(lt, tt + .8, X + 400, Y + 358);
    fade(lt, ts - .2, function () { chip(X + 470, Y + 62, '★ Saved plates too', '#fef3c7', '#92400e', 12, 28); });
    x.restore();
  },
  /* 9 · 3D models */
  function three(lt, T) {
    var X = R + 10, Y = 50; box(X, Y, 850, 540, 16, '#0f172a', '#334155', 2);
    txt('Turn it in 3D', X + 30, Y + 34, 18, '#fff', 800); chip(X + 170, Y + 21, '20 models', 'rgba(255,255,255,.12)', '#fde68a', 12, 26);
    var seq = [['3d-kidney', tw('the kidney')], ['3d-nephron', tw('the nephron')], ['3d-transplant', tw('a transplant')], ['3d-biopsy', tw('a biopsy')], ['3d-hd', tw('the hemodialysis')]];
    var cur = 0; seq.forEach(function (s, i) { if (on(lt, s[1] - .1)) cur = i; });
    var tdr = tw('Drag to turn'), tp = tw('tap a numbered'), tf = tw('the flashcards'), tq = tw('the quiz');
    var t0 = seq[cur][1] - .1, a = cur === 0 ? 1 : ease(fadeIn(lt, t0, .4));
    if (cur > 0 && a < 1) { x.save(); x.globalAlpha = 1 - a; mdl(seq[cur - 1][0], X, Y, 1, 0); x.restore(); }
    var turn = on(lt, tdr) && !on(lt, tp) ? Math.sin((lt - tdr) * 2.6) : 0;
    x.save(); x.globalAlpha = a; mdl(seq[cur][0], X, Y, 1, turn); x.restore();
    if (on(lt, tdr) && !on(lt, tp)) { var hx = X + 430 + Math.sin((lt - tdr) * 2.6) * 120; x.save(); x.fillStyle = 'rgba(234,88,12,.9)'; x.beginPath(); x.arc(hx, Y + 470, 13, 0, Math.PI * 2); x.fill(); x.strokeStyle = 'rgba(234,88,12,.5)'; x.lineWidth = 3; x.beginPath(); x.moveTo(X + 300, Y + 470); x.lineTo(X + 560, Y + 470); x.stroke(); x.restore(); }
    // numbered parts on the circuit
    if (cur === 4 && on(lt, tp - .3)) { var dots = [[23.6, 55.6, 'Arterial needle'], [47.8, 65, 'Blood pump'], [66.7, 52.2, 'Dialyzer'], [54.4, 36.7, 'Venous drip chamber'], [47.8, 37.2, 'Air detector']];
      dots.forEach(function (d, i) { popIn(lt, tp - .2 + i * .12, 0, 0, function () { var p = mdlPt(X, Y, d[0], d[1]); box(p[0] - 12, p[1] - 12, 24, 24, 12, '#fff'); txt(String(i + 1), p[0], p[1], 12, NAVY, 800, 'center'); }); });
      tap(lt, tp + .9, mdlPt(X, Y, 47.8, 65)[0], mdlPt(X, Y, 47.8, 65)[1]);
      fade(lt, tp + 1.3, function () { var p = mdlPt(X, Y, 47.8, 65); box(p[0] + 18, p[1] - 44, 250, 56, 10, '#fff', ORANGE, 2); txt('2 · Blood pump', p[0] + 32, p[1] - 28, 13, NAVY, 800); txt('A roller pump on the arterial side.', p[0] + 32, p[1] - 8, 11.5, INK, 600); }); }
    // modes
    ['Explore', 'Flashcards', 'Quiz me'].forEach(function (mn, i) { var mx = X + 590 + i * 84, act = (i === 1 && on(lt, tf) && !on(lt, tq)) || (i === 2 && on(lt, tq)) || (i === 0 && !on(lt, tf));
      box(mx, Y + 18, 78, 30, 8, act ? '#fff' : 'rgba(255,255,255,.1)'); txt(mn, mx + 39, Y + 33, 12, act ? NAVY : '#fff', 800, 'center'); });
    tap(lt, tf + .1, X + 713, Y + 33); tap(lt, tq + .1, X + 797, Y + 33);
    if (on(lt, tf + .3)) { var fl = on(lt, tq + .2); box(X + 30, Y + 380, 270, 120, 14, '#fff', '#cbd5e1', 2); txt(fl ? 'Quiz: tap the dialyzer' : 'Flashcard · part 3', X + 50, Y + 410, 14, NAVY, 800); wrapTxt(fl ? 'Find it on the model, then check your score.' : 'The artificial kidney: blood inside the fibers, dialysate outside.', X + 50, Y + 440, 236, 12.5, INK, 600, 18); }
    txt('3D model · not to scale', X + 830, Y + 520, 11, 'rgba(255,255,255,.6)', 700, 'right');
  },
  /* 10 · radiology and biopsy cases */
  function cases(lt, T) {
    var te = tw('explore'), tf = tw('flashcards'), tq = tw('a quiz'), tr = tw('radiology'), tb = tw('biopsy');
    [['Radiology cases', 'us-hydro-moderate', [[44, 43, 'Dilated calyx']], '#7c3aed', tr], ['Kidney biopsy cases', 'path-crescentic', [[20, 42, 'Crescent'], [31, 35, 'Compressed tuft'], [70, 20, 'Crescent']], '#be123c', tb]].forEach(function (cs, k) {
      popIn(lt, cs[4] - .1, R + 220 + k * 430, 330, function () { var X = R + 10 + k * 430, Y = 60; box(X, Y, 418, 520, 16, '#fff', '#dfe6f0', 2); x.save(); rr(X, Y, 418, 520, 16); x.clip(); x.fillStyle = cs[3]; x.fillRect(X, Y, 418, 6); x.restore();
        txt(cs[0], X + 20, Y + 34, 17, NAVY, 800);
        ['Explore', 'Flashcards', 'Quiz me'].forEach(function (mn, i) { var act = (i === 0 && !on(lt, tf)) || (i === 1 && on(lt, tf) && !on(lt, tq)) || (i === 2 && on(lt, tq)); box(X + 20 + i * 94, Y + 54, 88, 28, 8, act ? NAV2 : '#f1f5f9'); txt(mn, X + 64 + i * 94, Y + 68, 12, act ? '#fff' : NAVY, 800, 'center'); });
        box(X + 20, Y + 96, 378, 280, 10, '#0f172a'); var p = picFit(cs[1], X + 24, Y + 100, 370, 272);
        cs[2].forEach(function (m, j) { var mx = p[0] + p[2] * m[0] / 100, my = p[1] + p[3] * m[1] / 100, show = on(lt, te + j * .25);
          if (!show) return; x.save(); x.fillStyle = GOLDL; x.strokeStyle = '#111'; x.lineWidth = 2; x.beginPath(); x.arc(mx, my, 8, 0, Math.PI * 2); x.fill(); x.stroke(); x.restore();
          var hidden = on(lt, tf) && !on(lt, tf + 1.6); if (!on(lt, tq) || j > 0) chip(mx + 12, my - 12, hidden ? '?' : m[2], '#fff', NAVY, 11, 22); });
        if (on(lt, tq)) { box(X + 20, Y + 392, 378, 44, 10, '#fff7ed', '#fdba74', 1.5); txt('Find it: ' + cs[2][0][2], X + 36, Y + 414, 14, '#9a3412', 800); var m0 = cs[2][0], mx0 = p[0] + p[2] * m0[0] / 100, my0 = p[1] + p[3] * m0[1] / 100; tap(lt, tq + .6, mx0, my0); if (on(lt, tq + 1)) check(X + 370, Y + 414, 1, '#16a34a'); }
        else { txt('Findings', X + 20, Y + 400, 13, GRAY, 800); bars(X + 20, Y + 420, 370, 3, '#e2e8f0', 13); }
        txt('Real, openly licensed image · credit shown', X + 20, Y + 494, 11.5, GRAY, 700); }); });
    // the Pointer (Nov 30 2026): a pill on the image, a red laser dot and ink that fades
    var tp = tw('Pointer');
    if (on(lt, tp - .4)) { var X0 = R + 10, Y0 = 60, pon = on(lt, tp + .4);
      box(X0 + 300, Y0 + 104, 90, 28, 14, pon ? RED : '#fff', pon ? RED : '#cbd5e1', 1.5); txt('Pointer', X0 + 352, Y0 + 118, 12, pon ? '#fff' : NAVY, 800, 'center');
      x.save(); x.fillStyle = pon ? '#fff' : NAVY; x.beginPath(); x.arc(X0 + 318, Y0 + 118, 5, 0, Math.PI * 2); x.fill(); x.restore();
      tap(lt, tp, X0 + 345, Y0 + 118);
      if (pon) { var u = Math.min(1, (lt - tp - .5) / 1.6), pts = [];
        for (var k = 0; k <= 40 * u; k++) { var a2 = k / 40 * Math.PI * 1.7; pts.push([X0 + 210 + Math.cos(a2) * 70, Y0 + 236 + Math.sin(a2) * 46]); }
        var fadeInk = Math.max(0, 1 - Math.max(0, lt - tp - 2.4) / 1.2);
        if (pts.length > 1 && fadeInk > 0) { x.save(); x.globalAlpha = fadeInk; x.strokeStyle = 'rgba(239,68,68,.9)'; x.lineWidth = 5; x.lineCap = 'round'; x.beginPath(); pts.forEach(function (q, i) { x[i ? 'lineTo' : 'moveTo'](q[0], q[1]); }); x.stroke(); x.restore(); }
        var last = pts[pts.length - 1] || [X0 + 280, Y0 + 236]; x.save(); x.fillStyle = 'rgba(239,68,68,.35)'; x.beginPath(); x.arc(last[0], last[1], 14, 0, Math.PI * 2); x.fill(); x.fillStyle = '#ef4444'; x.beginPath(); x.arc(last[0], last[1], 6, 0, Math.PI * 2); x.fill(); x.restore(); } }
  },
  /* 11 · Video lessons (Nov 30 2026) */
  function videos(lt, T) {
    var X = R + 10, Y = 50; screen(X, Y, 850, 540, 'renalcarematters.com · Video Lessons');
    var tn = tw('Video lessons'), tf = tw('Forty'), tp = tw('play right'), tq = tw('questions'), tt = tw('teaching points'), tc = tw('what has changed'), tr = tw('the transcript');
    popIn(lt, tn - .2, X + 70, Y + 62, function () { chip(X + 24, Y + 48, 'NEW', '#f1c780', '#2c1536', 12, 24); });
    fade(lt, tn, function () { txt('Video Lessons', X + 90, Y + 60, 20, NAVY, 800); });
    fade(lt, tf, function () { chip(X + 260, Y + 48, '40 videos · open licenses', '#e6f4f1', TEAL, 12, 24); });
    // the player
    var PX = X + 20, PY = Y + 88, PW = 470, PH = 270, play = on(lt, tp);
    box(PX, PY, PW, PH, 12, '#0f172a');
    x.save(); rr(PX, PY, PW, PH, 12); x.clip();
    var g = x.createLinearGradient(PX, PY, PX + PW, PY + PH); g.addColorStop(0, '#13304a'); g.addColorStop(1, '#0d4a50'); x.fillStyle = g; x.fillRect(PX, PY, PW, PH);
    var beat = play ? 1 + Math.sin(T * 5) * .04 : 1; bean(PX + 150, PY + 120, beat, '#fde68a');
    x.strokeStyle = 'rgba(253,230,138,.8)'; x.lineWidth = 4; x.setLineDash([10, 8]); x.lineDashOffset = play ? -T * 40 : 0; x.beginPath(); x.moveTo(PX + 200, PY + 70); x.lineTo(PX + 400, PY + 70); x.moveTo(PX + 200, PY + 170); x.lineTo(PX + 400, PY + 170); x.stroke(); x.setLineDash([]);
    txt('blood in', PX + 300, PY + 54, 13, '#fde68a', 700, 'center'); txt('urine out', PX + 300, PY + 154, 13, '#fde68a', 700, 'center');
    x.restore();
    if (!play) { x.save(); x.fillStyle = 'rgba(255,255,255,.92)'; x.beginPath(); x.arc(PX + PW / 2, PY + PH / 2, 34, 0, Math.PI * 2); x.fill(); x.fillStyle = TEAL; x.beginPath(); x.moveTo(PX + PW / 2 - 10, PY + PH / 2 - 16); x.lineTo(PX + PW / 2 - 10, PY + PH / 2 + 16); x.lineTo(PX + PW / 2 + 17, PY + PH / 2); x.closePath(); x.fill(); x.restore(); }
    tap(lt, tp - .2, PX + PW / 2, PY + PH / 2);
    if (play) { box(PX + 30, PY + PH - 60, PW - 60, 30, 6, 'rgba(0,0,0,.65)'); txt('Acute kidney injury, or AKI, is when the kidney isn’t…', PX + PW / 2, PY + PH - 45, 12.5, '#fff', 600, 'center'); }
    var pr = play ? Math.min(1, (lt - tp) / 14) : 0; box(PX + 14, PY + PH - 16, PW - 28, 6, 3, 'rgba(255,255,255,.25)'); box(PX + 14, PY + PH - 16, Math.max(6, (PW - 28) * pr), 6, 3, '#f1c780');
    txt('Video: Osmosis · Wikimedia Commons · CC BY-SA 4.0', PX, PY + PH + 18, 11.5, GRAY, 700);
    // the learning path
    ['How the kidney works', 'Acute kidney injury', 'Chronic kidney disease'].forEach(function (nm, i) { fade(lt, tf + i * .2, function () { var act = i === 1; box(PX, PY + PH + 38 + i * 42, PW, 34, 9, act ? '#e6f4f1' : '#fff', act ? TEAL : '#e2e8f0', 1.5); txt((i + 1) + ' · ' + nm, PX + 14, PY + PH + 55 + i * 42, 13, act ? TEAL : NAVY, 800); }); });
    // the card, beside the player
    var CX = X + 510, CY = Y + 88, CW = 320;
    fade(lt, tp, function () { box(CX, CY, CW, 430, 12, '#fff', '#dfe6f0', 1.5);
      txt('ACUTE KIDNEY INJURY', CX + 16, CY + 22, 10.5, TEAL, 800); txt('Prerenal acute kidney injury', CX + 16, CY + 46, 15.5, NAVY, 800); });
    var y = CY + 72;
    [[tq, 'While you watch, ask yourself', '#f1f5f9', NAVY, 2], [tt, 'Teaching points', '#f1f5f9', NAVY, 3], [tc, 'What has changed since this video', '#fff7ed', '#9a3412', 2]].forEach(function (sx) {
      var yy = y; fade(lt, sx[0], function () { txt(sx[1].toUpperCase(), CX + 16, yy + 10, 10.5, sx[3], 800); box(CX + 12, yy + 22, CW - 24, 16 + sx[4] * 13, 8, sx[2]); bars(CX + 22, yy + 32, CW - 50, sx[4], sx[3] === NAVY ? '#cbd5e1' : '#fdba74', 13); });
      hl(lt, sx[0], sx[0] + 1.6, CX + 12, yy + 2, CW - 24, 36 + sx[4] * 13, TEAL);
      y += 52 + sx[4] * 13; });
    var yt = y, open = on(lt, tr + .5);
    fade(lt, tr, function () { box(CX + 12, yt, CW - 24, open ? 96 : 34, 8, '#fff', '#cbd5e1', 1.5); txt((open ? '▾ ' : '▸ ') + 'Read the transcript', CX + 24, yt + 17, 13, TEAL, 800);
      if (open) { bars(CX + 24, yt + 38, CW - 60, 3, '#e2e8f0', 13); txt('Transcript: Osmosis subtitles, CC BY-SA 4.0', CX + 24, yt + 84, 10.5, GRAY, 700); } });
    tap(lt, tr + .3, CX + 80, yt + 17);
  },
  /* 12 · Imago */
  function imago(lt, T) {
    var PX = R + 300, PY = 50; phone(PX, PY, 280, 540);
    var ti = tw('Install Imago'), tk = tw('keep every'), ta = tw('Add the 3D');
    box(PX, PY + 22, 280, 40, 0, NAV2); txt('ATLAS', PX + 140, PY + 42, 14, '#fde68a', 800, 'center');
    [0, 1].forEach(function (i) { pic(['kidney-gross-anatomy-2d', 'hydronephrosis-anatomy-hybrid'][i], PX + 14, PY + 74 + i * 230, 252, 218, 10); });
    var tab = 1 - fadeIn(lt, ti + .5, .3); if (tab > 0) { x.save(); x.globalAlpha = tab; box(PX, PY + 250, 30, 90, 8, PLUM); x.save(); x.translate(PX + 15, PY + 295); x.rotate(-Math.PI / 2); txt('Imago', 0, 0, 12, '#fff', 800, 'center'); x.restore(); x.restore(); }
    hl(lt, ti - .2, ti + .5, PX, PY + 250, 30, 90); tap(lt, ti + .2, PX + 15, PY + 295);
    var d = ease(fadeIn(lt, ti + .5, .4)); if (d > 0) { x.save(); x.globalAlpha = Math.min(1, d * 1.5); x.fillStyle = 'rgba(15,23,42,.45)'; rr(PX, PY, 280, 540, 22); x.fill();
      var dx = PX - 250 + d * 250; box(dx, PY + 20, 250, 510, 14, '#fff', '#cbd5e1', 1.5); x.save(); rr(dx, PY + 20, 250, 510, 14); x.clip(); x.fillStyle = PLUM; x.fillRect(dx, PY + 20, 250, 64); x.restore();
      txt('Imago', dx + 20, PY + 46, 20, '#fff', 800); txt('every plate, with no signal', dx + 20, PY + 68, 11, 'rgba(255,255,255,.8)', 700);
      txt('1. Install', dx + 20, PY + 108, 13, NAVY, 800); btn(dx + 20, PY + 120, 'Install', 100, on(lt, ti + 1.2), null); tap(lt, ti + 1.1, dx + 70, PY + 136);
      txt('2. Download for use without signal', dx + 20, PY + 182, 12.5, NAVY, 800);
      var pr = Math.max(0, Math.min(1, (lt - tk - .5) / 3)); box(dx + 20, PY + 198, 210, 12, 6, '#e2e8f0'); box(dx + 20, PY + 198, Math.max(12, 210 * pr), 12, 6, '#7c3aed'); txt(pr >= 1 ? 'Saved ✓' : 'Saving ' + Math.round(pr * 100) + '%', dx + 20, PY + 226, 12, pr >= 1 ? GREEN : GRAY, 800);
      [['Include the 3D models', ta + .3], ['Include the radiology and biopsy cases', ta + 1.2]].forEach(function (c, i) { var cy = PY + 256 + i * 44, ok = on(lt, c[1]); box(dx + 20, cy, 22, 22, 5, ok ? '#7c3aed' : '#fff', '#7c3aed', 2); if (ok) check(dx + 31, cy + 11, .7, '#fff'); wrapTxt(c[0], dx + 52, cy + 7, 180, 12, INK, 700, 15); tap(lt, c[1] - .2, dx + 31, cy + 11); });
      fade(lt, tk + 1, function () { box(dx + 20, PY + 360, 210, 120, 12, '#f5f3ff', '#c4b5fd', 1.5); ic('offline', dx + 60, PY + 420, .9, '#6d28d9'); wrapTxt('Works without a signal, in the clinic or on the road.', dx + 96, PY + 400, 124, 12, '#4c1d95', 800, 16); });
      x.restore(); }
    fade(lt, tw('The videos stream'), function () { box(PX + 310, PY + 210, 230, 110, 14, '#ecfeff', '#67e8f9', 2); ic('play', PX + 350, PY + 265, .8, SKY); wrapTxt('Video lessons stream, so they need a signal.', PX + 382, PY + 248, 140, 13, '#155e75', 800, 18); });
  },
  /* 13 · closing */
  function close(lt, T) {
    popIn(lt, .3, R + 430, 200, function () { box(R + 110, 100, 640, 170, 22, '#fff', '#dfe6f0', 2); x.save(); rr(R + 110, 100, 640, 170, 22); x.clip(); x.fillStyle = PLUM; x.fillRect(R + 110, 100, 640, 8); x.restore();
      ic('book', R + 180, 185, .9, PLUM); wrapTxt('Illustrations for education: see it, understand it, ask about it.', R + 240, 168, 470, 22, NAVY, 800, 32); });
    fade(lt, tw('never replaces'), function () { box(R + 110, 290, 640, 70, 16, '#fff7ed', '#fdba74', 2); wrapTxt('It supports, but never replaces, clinical judgment or your own doctor’s advice.', R + 140, 316, 590, 17, '#9a3412', 800, 24); });
    popIn(lt, tw('Find it'), R + 430, 430, function () { box(R + 130, 400, 600, 64, 32, NAVY); txt('renalcarematters.com  ›  Atlas', R + 430, 432, 24, '#fff', 800, 'center'); });
  }
];
/* a 3D model still on the dark stage; turn = -1..1 squashes it to suggest rotation */
function mdlBox(X, Y) { return [X + 60, Y + 56, 740, 460]; }
var MZ = 1.45;
function mdl(n, X, Y, s, turn) { var b = mdlBox(X, Y), cx = b[0] + b[2] / 2, cy = b[1] + b[3] / 2; x.save(); rr(b[0], b[1], b[2], b[3], 18); x.clip();
  x.translate(cx, cy); x.scale((1 - Math.abs(turn) * .35) * MZ, MZ); x.translate(-cx, -cy); var sz = Math.min(b[2], b[3]); picFit(n, cx - sz / 2, cy - sz / 2, sz, sz); x.restore(); }
function mdlPt(X, Y, u, v) { var b = mdlBox(X, Y), cx = b[0] + b[2] / 2, cy = b[1] + b[3] / 2, sz = Math.min(b[2], b[3]) * MZ; return [cx - sz / 2 + sz * u / 100, cy - sz / 2 + sz * v / 100]; }
function star(cx, cy, r, outline) { x.beginPath(); for (var i = 0; i < 10; i++) { var a = -Math.PI / 2 + i * Math.PI / 5, rr2 = i % 2 ? r * .45 : r; x[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * rr2, cy + Math.sin(a) * rr2); } x.closePath(); x.fill(); if (outline) x.stroke(); }
