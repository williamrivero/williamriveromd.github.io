/* ---------- Normal Kidney Physiology explainer scenes (Nov 30 2026, Dr. Rivero: "help readers and learners navigate
   through the content and features"; female guide, Lessac voice). Mock screens follow the live course home and module pages. ---------- */
var NAV2 = '#1f3864', INDIGO = '#3b4fb8', AMB = '#c2410c', MINT = '#e3f1ef', LAV = '#eef0fb', CREAM = '#fbf3e6', KPT = '#14213d';
var TILES = ['kidney-physiology-tile', 'normal-kidney-physiology-01-balance-tile', 'normal-kidney-physiology-02-blood-and-filtrate-tile', 'normal-kidney-physiology-03-four-processes-tile',
  'normal-kidney-physiology-04-filtration-and-feedback-tile', 'normal-kidney-physiology-05-sodium-and-volume-tile', 'normal-kidney-physiology-06-water-and-concentration-tile',
  'normal-kidney-physiology-07-potassium-tile', 'normal-kidney-physiology-08-acid-base-and-metabolism-tile', 'normal-kidney-physiology-09-minerals-and-hormones-tile',
  'normal-kidney-physiology-10-nutrients-and-wastes-tile', 'normal-kidney-physiology-11-tests-tile', 'normal-kidney-physiology-12-integrate-tile'];
var IMG_LIST = TILES.concat(['normal-kidney-physiology-04-filtration-and-feedback-vignette-hero', 'normal-kidney-physiology-04-filtration-and-feedback-starling',
  'normal-kidney-physiology-04-filtration-and-feedback-autoregulation', 'normal-kidney-physiology-06-water-and-concentration-countercurrent']);
var IMGS = {}; window.plates = 0; window.NIMG = IMG_LIST.length;
IMG_LIST.forEach(function (n) { var im = new Image(); im.onload = function () { window.plates++; }; im.src = 'img/' + n + '.jpg'; IMGS[n] = im; });
function pic(n, X, Y, w, h, r) { var im = IMGS[n]; x.save(); rr(X, Y, w, h, r || 10); x.clip(); x.fillStyle = '#e2e8f0'; x.fillRect(X, Y, w, h);
  if (im && im.width) { var sc = Math.max(w / im.width, h / im.height), iw = im.width * sc, ih = im.height * sc; x.drawImage(im, X + (w - iw) / 2, Y + (h - ih) / 2, iw, ih); } x.restore(); }
function fitPic(n, X, Y, w, h) { var im = IMGS[n]; if (!im || !im.width) return; var sc = Math.min(w / im.width, h / im.height), iw = im.width * sc, ih = im.height * sc; x.drawImage(im, X + (w - iw) / 2, Y + (h - ih) / 2, iw, ih); }
function hl(lt, a, b, X, Y, w, h, col) { var u = fadeIn(lt, a, .25) * (1 - fadeIn(lt, b, .3)); if (u <= 0) return; x.save(); x.globalAlpha = u; box(X - 4, Y - 4, w + 8, h + 8, 12, null, col || ORANGE, 3.5); x.restore(); }
function btn(X, Y, label, w, act, col) { col = col || NAV2; box(X, Y, w, 32, 16, act ? col : '#fff', act ? col : '#cbd5e1', 1.5); txt(label, X + w / 2, Y + 16, 12.5, act ? '#fff' : NAVY, 800, 'center'); }
function grad(X, Y, w, h, r) { x.save(); rr(X, Y, w, h, r || 0); x.clip(); var g = x.createLinearGradient(X, Y, X + w, Y + h); g.addColorStop(0, MINT); g.addColorStop(.46, LAV); g.addColorStop(1, CREAM); x.fillStyle = g; x.fillRect(X, Y, w, h); x.restore(); }
function pills(X, Y, labels, act) { var cx = X; labels.forEach(function (l, i) { x.font = '600 12px ' + F; var w = x.measureText(l).width + 20; if (i === act) box(cx, Y - 13, w, 26, 13, 'rgba(26,107,114,.12)');
  txt(l, cx + w / 2, Y, 12, i === act ? TEAL : '#475569', i === act ? 800 : 600, 'center'); cx += w + 4; }); return cx; }
function cbar(X, Y, w, cur, done) { box(X, Y, w, 34, 10, '#fff', '#dfe6f0', 1.5); txt('⌂', X + 16, Y + 17, 14, TEAL, 800); txt('Normal Kidney Physiology', X + 30, Y + 17, 11.5, NAVY, 800);
  txt('Module ' + cur + ' of 12', X + 200, Y + 17, 11.5, '#475569', 700); var sx = X + 290, sw = (w - 300) / 13;
  for (var i = 0; i < 13; i++) box(sx + i * sw, Y + 14, sw - 5, 6, 3, i === cur ? ORANGE : (done && done.indexOf(i) >= 0 ? GREEN : '#e2e8f0')); }
var MAPP = [[70, 120], [160, 118], [250, 150], [300, 230], [320, 330], [370, 420], [440, 430], [480, 350], [500, 250], [560, 180], [650, 190], [740, 250], [800, 360]];
var MAPL = ['Introduction', 'Balance', 'Circulation & barrier', 'Clearance & transport', 'Filtration', 'Sodium', 'Water', 'Potassium', 'Acid–base', 'Minerals & hormones', 'Nutrients & wastes', 'Tests', 'Integrate'];
var MAPO = [[0, 44, 'center'], [0, -26, 'center'], [24, 5, 'left'], [24, 5, 'left'], [24, 5, 'left'], [-24, 5, 'right'], [0, 40, 'center'], [-24, 5, 'right'], [-24, 5, 'right'], [-14, -24, 'right'], [10, -26, 'center'], [24, 5, 'left'], [24, 5, 'left']];
function nmap(X, Y, s, lt, t0, lit) {
  function P(i) { return [X + MAPP[i][0] * s, Y + (MAPP[i][1] - 60) * s]; }
  var u = Math.max(0, Math.min(1, (lt - t0) / 2.2)), nseg = 12 * ease(u);
  x.save(); x.lineCap = 'round'; x.lineJoin = 'round'; x.strokeStyle = 'rgba(201,162,39,.38)'; x.lineWidth = 22 * s; x.beginPath();
  for (var i = 0; i <= 12; i++) { if (i > nseg + 1) break; var p = P(i); if (i > nseg) { var q = P(i - 1), f = nseg - (i - 1); p = [q[0] + (p[0] - q[0]) * f, q[1] + (p[1] - q[1]) * f]; } i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1]); }
  x.stroke(); x.restore();
  var g = P(0); x.save(); x.fillStyle = 'rgba(185,28,28,.12)'; x.strokeStyle = '#b91c1c'; x.setLineDash([3, 5]); x.lineWidth = 2; x.beginPath(); x.arc(g[0], g[1], 44 * s, 0, Math.PI * 2); x.fill(); x.stroke(); x.restore();
  for (var k = 0; k < 13; k++) { if (k > nseg + .6) break; var p2 = P(k), on2 = lit === k, a = popIn; (function (k, p2) {
      popIn(lt, t0 + k * 2.2 / 12, p2[0], p2[1], function () { x.fillStyle = on2 ? '#0e4a50' : '#fff'; x.strokeStyle = '#0e4a50'; x.lineWidth = 3; x.beginPath(); x.arc(p2[0], p2[1], 17 * s, 0, Math.PI * 2); x.fill(); x.stroke();
        txt(String(k), p2[0], p2[1] + 1, 13 * s + 1, on2 ? '#fff' : '#0e4a50', 800, 'center');
        var o = MAPO[k]; txt(MAPL[k], p2[0] + o[0] * s, p2[1] + o[1] * s - 4, 11, NAVY, 800, o[2]); }); })(k, p2); }
  return P; }

var scenes = [
  /* 1 · welcome */
  function welcome(lt, T) {
    popIn(lt, .4, R + 430, 110, function () { chip(R + 300, 46, 'COURSE · 13 MODULES · FREE', 'rgba(26,107,114,.1)', TEAL, 13, 28); txt('Normal Kidney', R + 430, 112, 50, KPT, 800, 'center'); txt('Physiology', R + 430, 166, 50, TEAL, 800, 'center'); });
    var t = tw('thirteen parts');
    for (var i = 0; i < 13; i++) (function (i) { var col = i % 7, row = Math.floor(i / 7), X = R + 52 + col * 116 + (row ? 58 : 0), Y = 236 + row * 128;
      popIn(lt, t + i * .12, X + 52, Y + 52, function () { box(X - 3, Y - 3, 110, 110, 12, '#fff', '#dfe6f0', 2); pic(TILES[i], X, Y, 104, 104, 10); chip(X + 6, Y + 76, String(i), 'rgba(14,74,80,.88)', '#fff', 12, 22); }); })(i);
    var c = tw('clinicians and students');
    popIn(lt, c, R + 340, 536, function () { chip(R + 270, 520, 'Clinicians', INDIGO, '#fff', 16, 34); });
    popIn(lt, c + .5, R + 500, 536, function () { chip(R + 440, 520, 'Students', SKY, '#fff', 16, 34); });
    fade(lt, tw('free course'), function () { chip(R + 590, 524, 'Free · no account', 'rgba(46,107,62,.12)', GREEN, 14, 28); });
  },
  /* 2 · course home: map, Module 0, cards */
  function home(lt, T) {
    var X = R + 10, Y = 40; screen(X, Y, 850, 560, 'renalcarematters.com · Normal Kidney Physiology');
    var tm = tw('course map'), ts = tw('tap a station'), t0 = tw('Module zero'), tc = tw('from its card');
    if (!on(lt, t0 + 1.6)) {
      grad(X + 2, Y + 34, 846, 92); txt('Normal Kidney ', X + 30, Y + 66, 24, KPT, 800); txt('Physiology', X + 214, Y + 66, 24, TEAL, 800);
      pills(X + 30, Y + 104, ['Start here', 'Course map', 'Modules', 'Then → now', 'Tools', 'How it is made'], on(lt, tm) ? 1 : -1);
      txt('Thirteen stops along one nephron', X + 30, Y + 150, 19, NAVY, 800);
      var P = nmap(X + 40, Y + 170, .82, lt, tm + .2, on(lt, ts + .5) ? 4 : -1);
      if (on(lt, ts)) { var p = P(4); tap(lt, ts + .2, p[0], p[1]); fade(lt, ts + .6, function () { box(p[0] + 30, p[1] - 70, 250, 54, 12, NAVY); txt('Module 4 · Filtration', p[0] + 46, p[1] - 52, 13, '#fff', 800); txt('Tap to open the module', p[0] + 46, p[1] - 32, 12, 'rgba(255,255,255,.8)', 600); }); }
      fade(lt, t0, function () { btn(X + 560, Y + 52, 'Start with Module 0', 170, true, '#0e4a50'); hl(lt, t0, t0 + 1.6, X + 560, Y + 52, 170, 32); });
    } else {
      fade(lt, t0 + 1.6, function () {
        txt('All modules', X + 30, Y + 66, 22, NAVY, 800);
        for (var i = 0; i < 8; i++) { var cx2 = X + 30 + (i % 4) * 202, cy2 = Y + 92 + Math.floor(i / 4) * 230, k = i + (on(lt, tc - .4) ? 3 : 0);
          (function (cx2, cy2, k, i) { popIn(lt, t0 + 1.7 + i * .1, cx2 + 92, cy2 + 100, function () { box(cx2, cy2, 186, 214, 12, '#fff', '#dfe6f0', 1.5); pic(TILES[k], cx2 + 1, cy2 + 1, 184, 118, 11);
            txt('MODULE ' + k, cx2 + 12, cy2 + 136, 10.5, '#475569', 800); wrapTxt(MAPL[k], cx2 + 12, cy2 + 158, 160, 14, NAVY, 800, 17); chip(cx2 + 10, cy2 + 178, k === 0 ? 'Guided tour' : 'Clinician review', '#fff', NAVY, 11, 22); }); })(cx2, cy2, k, i); }
        if (on(lt, tc)) { tap(lt, tc + .2, X + 30 + 202 + 92, Y + 92 + 60); hl(lt, tc, tc + 2, X + 30 + 202, Y + 92, 186, 214); }
      });
    }
  },
  /* 3 · Then and now, Balance Explorer */
  function nowtools(lt, T) {
    var tn = tw('Then and now'), tb = tw('Balance Explorer'), tt = tw('try the numbers');
    popIn(lt, tn, R + 220, 300, function () { box(R + 10, 70, 420, 470, 16, '#fff', '#dfe6f0', 2); txt('What we understand about', R + 34, 104, 17, NAVY, 800); txt('the normal kidney today', R + 34, 128, 17, NAVY, 800);
      [['The older picture', '#f1f5f9', '#475569'], ['What we understand now', 'rgba(26,107,114,.1)', TEAL]].forEach(function (r, i) { for (var k = 0; k < 2; k++) { var Y = 164 + k * 180 + i * 84; box(R + 34, Y, 372, 74, 10, r[1]); txt(r[0], R + 50, Y + 20, 12, r[2], 800); bars(R + 50, Y + 38, 320, 2, i ? 'rgba(26,107,114,.3)' : '#cbd5e1', 14); } });
      [0, 1].forEach(function (k) { txt('↓', R + 220, 247 + k * 180, 18, TEAL, 800, 'center'); }); });
    popIn(lt, tb, R + 650, 300, function () { box(R + 460, 70, 400, 470, 16, '#fff', '#dfe6f0', 2); x.save(); rr(R + 460, 70, 400, 470, 16); x.clip(); x.fillStyle = '#f2a36b'; x.fillRect(R + 460, 70, 400, 6); x.restore();
      txt('Balance Explorer', R + 484, 108, 20, NAVY, 800); txt('Try the numbers yourself', R + 484, 134, 13, '#475569', 600);
      ['GFR', 'Plasma concentration', 'Fraction excreted'].forEach(function (l, i) { var Y = 178 + i * 70, v = .3 + .4 * (.5 + .5 * Math.sin(T * 1.3 + i * 2)) * fadeIn(lt, tt, .6) + (1 - fadeIn(lt, tt, .6)) * (.4 + i * .1);
        txt(l, R + 484, Y, 13, NAVY, 700); box(R + 484, Y + 18, 350, 8, 4, '#e2e8f0'); box(R + 484, Y + 18, 350 * v, 8, 4, TEAL); x.fillStyle = '#fff'; x.strokeStyle = TEAL; x.lineWidth = 3; x.beginPath(); x.arc(R + 484 + 350 * v, Y + 22, 10, 0, Math.PI * 2); x.fill(); x.stroke(); });
      box(R + 484, 410, 350, 100, 12, 'rgba(26,107,114,.08)'); txt('Filtered load', R + 504, 440, 13, TEAL, 800); txt('Urine excretion', R + 504, 476, 13, TEAL, 800);
      bars(R + 640, 436, 170, 1, 'rgba(26,107,114,.35)'); bars(R + 640, 472, 120 + 40 * Math.sin(T * 1.3), 1, 'rgba(26,107,114,.35)'); });
    tap(lt, tt + .3, R + 484 + 350 * .55, 200);
  },
  /* 4 · module opening */
  function opening(lt, T) {
    var X = R + 10, Y = 40; screen(X, Y, 850, 560, 'Module 4 · Glomerular hemodynamics, autoregulation and GFR');
    var tq = tw('single question'), to = tw('learning objectives'), th = tw('how long'), tw2 = tw('on the wards');
    cbar(X + 24, Y + 50, 800, 4);
    popIn(lt, tq, X + 425, Y + 160, function () { box(X + 24, Y + 98, 800, 126, 14, '#eef3f7', '#cbd5e1', 1.5); txt('THE QUESTION FOR THIS MODULE', X + 44, Y + 120, 11, TEAL, 800);
      wrapTxt('What sets the glomerular filtration rate, and how does the kidney hold it steady when blood pressure and hormones change?', X + 44, Y + 152, 680, 21, KPT, 800, 28);
      txt('?', X + 770, Y + 165, 90, 'rgba(100,116,139,.18)', 800, 'center'); });
    fade(lt, to, function () { box(X + 24, Y + 240, 430, 300, 12, '#fff', '#dfe6f0', 1.5); txt('LEARNING OBJECTIVES', X + 42, Y + 264, 11, '#475569', 800);
      for (var i = 0; i < 5; i++) { box(X + 42, Y + 286 + i * 40, 14, 14, 3, '#fff', TEAL, 1.8); bars(X + 66, Y + 290 + i * 40, 360, 2, '#cbd5e1', 12); } });
    fade(lt, th, function () { chip(X + 42, Y + 498, 'Clinician review', '#fff', NAVY, 11, 24); chip(X + 160, Y + 498, 'About 26 minutes', '#fff', NAVY, 11, 24); chip(X + 290, Y + 498, '8 review questions', '#fff', NAVY, 11, 24);
      hl(lt, th, th + 1.8, X + 160, Y + 498, 120, 24); });
    fade(lt, tw2 - 1, function () { box(X + 472, Y + 240, 352, 300, 12, '#fff', '#dfe6f0', 1.5); txt('READ THIS MODULE FOR', X + 490, Y + 264, 11, '#475569', 800);
      wrapTxt('The hemodynamic logic behind the most common creatinine questions on the wards: why it rose after a drug was started, why it rose in sepsis, and when a rise is expected rather than harmful.', X + 490, Y + 296, 316, 15, INK, 600, 24); });
  },
  /* 5 · mental model, predict */
  function predict(lt, T) {
    var tm = tw('mental model'), tsp = tw('where that picture stops'), tp = tw('predict before'), tc = tw('choose an answer'), tk = tw('check your prediction');
    if (!on(lt, tp - .3)) {
      popIn(lt, tm, R + 430, 300, function () { box(R + 20, 70, 820, 470, 16, '#f4f2fd', '#c7c2f0', 2); txt('THE MENTAL MODEL', R + 50, 104, 12, '#4338ca', 800); txt('Two taps on one hose', R + 50, 136, 26, KPT, 800);
        // the hose
        x.save(); x.strokeStyle = '#16a34a'; x.lineWidth = 26; x.lineCap = 'round'; x.beginPath(); x.moveTo(R + 110, 330); x.lineTo(R + 750, 330); x.stroke(); x.restore();
        [R + 220, R + 640].forEach(function (tx, i) { box(tx - 16, 296, 32, 68, 6, '#94a3b8'); box(tx - 30, 280, 60, 16, 6, i ? '#b45309' : '#1d4ed8'); txt(i ? 'Downstream tap' : 'Upstream tap', tx, 400, 13, NAVY, 800, 'center'); });
        for (var k = 0; k < 9; k++) { var dx = R + 300 + k * 36, ph = (T * 1.6 + k * .37) % 1; x.fillStyle = 'rgba(14,116,144,' + (1 - ph) + ')'; x.beginPath(); x.arc(dx, 352 + ph * 60, 5, 0, Math.PI * 2); x.fill(); }
        txt('leaks', R + 430, 440, 13, SKY, 700, 'center'); });
      fade(lt, tsp, function () { box(R + 60, 470, 740, 50, 12, '#fff', '#c7c2f0', 1.5); txt('Where the picture stops: the hose wall is not passive, and both taps are adjusted automatically.', R + 80, 495, 14, '#4338ca', 700); });
    } else {
      fade(lt, tp - .3, function () { box(R + 20, 60, 820, 490, 16, '#fff', '#dfe6f0', 2); txt('PREDICT BEFORE YOU READ ON', R + 50, 96, 12, ORANGE, 800);
        wrapTxt('A patient with bilateral renal artery stenosis starts an ACE inhibitor. Predict what happens to glomerular capillary pressure and GFR within days.', R + 50, 130, 740, 18, KPT, 700, 26);
        var opts = ['Pressure rises; GFR rises', 'Pressure falls; GFR falls sharply', 'Unchanged, because autoregulation compensates', 'Pressure falls; GFR rises because plasma flow increases'];
        opts.forEach(function (o, i) { var Y = 200 + i * 56, sel = i === 1 && on(lt, tc + .4), ok = sel && on(lt, tk + .5);
          box(R + 50, Y, 760, 44, 10, ok ? 'rgba(46,107,62,.12)' : (sel ? 'rgba(26,107,114,.08)' : '#fff'), ok ? GREEN : (sel ? TEAL : '#cbd5e1'), sel ? 2.5 : 1.5);
          x.strokeStyle = sel ? TEAL : '#94a3b8'; x.lineWidth = 2; x.beginPath(); x.arc(R + 74, Y + 22, 8, 0, Math.PI * 2); x.stroke(); if (sel) { x.fillStyle = TEAL; x.beginPath(); x.arc(R + 74, Y + 22, 4.5, 0, Math.PI * 2); x.fill(); }
          txt(o, R + 94, Y + 22, 15, INK, 600); if (ok) check(R + 780, Y + 22, 1, GREEN); });
        tap(lt, tc + .2, R + 300, 278);
        btn(R + 50, 430, 'Check my prediction', 190, true, TEAL); tap(lt, tk + .2, R + 145, 446);
        fade(lt, tk + .6, function () { box(R + 260, 424, 550, 96, 10, 'rgba(46,107,62,.08)', 'rgba(46,107,62,.4)', 1.5); txt('Right.', R + 278, 448, 14, GREEN, 800); bars(R + 278, 468, 500, 3, 'rgba(46,107,62,.3)', 14); }); });
    }
  },
  /* 6 · sections, section bar, course bar */
  function sections(lt, T) {
    var X = R + 10, Y = 40; screen(X, Y, 850, 560, 'Module 4 · Glomerular hemodynamics, autoregulation and GFR');
    var te = tw('equations'), ta = tw('tables'), tf = tw('figures'), tb = tw('The bar under'), tc = tw('course bar');
    var labels = ['Starling forces', 'Arterioles', 'Autoregulation', 'Hormones & drugs', 'Hyperfiltration', 'At the bedside', 'How we know'], act = on(lt, tb + .8) ? 2 : (on(lt, tb) ? -1 : 0);
    box(X + 2, Y + 34, 846, 44, 0, '#fff'); x.fillStyle = '#e2e8f0'; x.fillRect(X + 2, Y + 78, 846, 1.5); pills(X + 24, Y + 56, labels, act);
    hl(lt, tb, tb + 2.6, X + 20, Y + 42, 760, 28); if (on(lt, tb)) tap(lt, tb + .6, X + 280, Y + 56);
    cbar(X + 24, Y + 92, 800, 4); hl(lt, tc, tc + 2.4, X + 24, Y + 92, 800, 34);
    var sec = act === 2 ? ['MODULE 4 · AUTOREGULATION', 'Autoregulation: myogenic tone and tubuloglomerular feedback'] : ['MODULE 4 · STARLING FORCES', 'The glomerular Starling equation'];
    txt(sec[0], X + 30, Y + 152, 11, TEAL, 800); txt(sec[1], X + 30, Y + 182, 22, KPT, 800); bars(X + 30, Y + 208, 780, 2, '#cbd5e1', 14);
    fade(lt, te, function () { box(X + 30, Y + 248, 380, 70, 12, '#f8fafc', '#cbd5e1', 1.5); txt('GFR = Kf × (P', X + 50, Y + 283, 20, NAVY, 800); txt('GC', X + 194, Y + 290, 11, NAVY, 800); txt('− P', X + 214, Y + 283, 20, NAVY, 800); txt('BS', X + 248, Y + 290, 11, NAVY, 800); txt('− π', X + 268, Y + 283, 20, NAVY, 800); txt('GC', X + 300, Y + 290, 11, NAVY, 800); txt(')', X + 322, Y + 283, 20, NAVY, 800); });
    fade(lt, ta, function () { box(X + 30, Y + 336, 380, 200, 10, '#fff', '#cbd5e1', 1.5); box(X + 30, Y + 336, 380, 34, 10, '#eef3f7');
      for (var r = 0; r < 4; r++) { x.fillStyle = '#e2e8f0'; x.fillRect(X + 30, Y + 370 + r * 40, 380, 1); bars(X + 44, Y + 386 + r * 40, 90, 1, '#cbd5e1'); bars(X + 160, Y + 386 + r * 40, 110, 1, '#cbd5e1'); bars(X + 290, Y + 386 + r * 40, 100, 1, '#cbd5e1'); } });
    popIn(lt, tf, X + 630, Y + 390, function () { box(X + 440, Y + 248, 380, 288, 12, '#fff', '#dfe6f0', 1.5); pic(act === 2 ? 'normal-kidney-physiology-04-filtration-and-feedback-autoregulation' : 'normal-kidney-physiology-04-filtration-and-feedback-starling', X + 448, Y + 256, 364, 230, 8); bars(X + 456, Y + 500, 330, 2, '#cbd5e1', 13); });
  },
  /* 7 · underlined terms, figure lightbox */
  function terms(lt, T) {
    var tu = tw('underlined term'), tm = tw('see what it means'), tf = tw('Tap a figure'), td = tw('plain description');
    if (!on(lt, tf - .2)) {
      box(R + 20, 80, 820, 440, 16, '#fff', '#dfe6f0', 2); txt('MODULE 4 · AUTOREGULATION', R + 50, 116, 11, TEAL, 800);
      var Y0 = 160; ['Renal blood flow and GFR stay nearly constant as renal perfusion pressure', 'varies across about 80–180 mmHg. This', 'has limits, and it shifts in chronic hypertension.'].forEach(function (l, i) { txt(l, R + 50, Y0 + i * 34, 19, INK, 500); });
      x.font = '500 19px ' + F; var w0 = x.measureText('varies across about 80–180 mmHg. This ').width, wa = x.measureText('autoregulation').width;
      txt('autoregulation', R + 50 + w0, Y0 + 34, 19, on(lt, tu) ? '#0e4a50' : INK, on(lt, tu) ? 700 : 500); if (on(lt, tu - .5)) dotted(R + 50 + w0, Y0 + 47, wa, TEAL);
      tap(lt, tu + .5, R + 50 + w0 + wa / 2, Y0 + 34);
      popIn(lt, tm, R + 50 + w0 + wa / 2, Y0 + 130, function () { var bx = R + 260, by = Y0 + 80; box(bx, by, 520, 170, 14, '#fff', TEAL, 2); txt('Autoregulation', bx + 24, by + 34, 18, NAVY, 800);
        wrapTxt('Intrinsic maintenance of renal blood flow and GFR despite changes in perfusion pressure.', bx + 24, by + 72, 470, 16, INK, 600, 24); btn(bx + 24, by + 120, 'See in glossary', 150, false); });
    } else {
      fade(lt, tf - .2, function () { box(R + 20, 80, 820, 440, 16, '#fff', '#dfe6f0', 2); pic('normal-kidney-physiology-04-filtration-and-feedback-autoregulation', R + 60, 120, 340, 250, 10); bars(R + 440, 130, 360, 9, '#cbd5e1', 22); });
      tap(lt, tf + .3, R + 230, 245);
      fade(lt, tf + .7, function (a) { x.fillStyle = 'rgba(15,23,42,' + (.86 * a) + ')'; x.fillRect(R - 10, 30, 880, 600);
        box(R + 150, 50, 560, 380, 8, '#fff'); fitPic('normal-kidney-physiology-04-filtration-and-feedback-autoregulation', R + 158, 58, 544, 364); txt('×', R + 820, 60, 26, '#fff', 700, 'center');
        fade(lt, td, function () { box(R + 110, 446, 640, 132, 12, 'rgba(255,255,255,.08)', 'rgba(255,255,255,.25)', 1);
          wrapTxt('A plain-language description of the figure, read from its caption.', R + 132, 476, 600, 15, '#fff', 600, 22);
          txt('ABBREVIATIONS', R + 132, 522, 11, '#7fd1d6', 800); txt('GFR  ·  TGF  ·  MAP', R + 132, 548, 14, 'rgba(255,255,255,.85)', 700); }); });
    }
  },
  /* 8 · how we know, numbers, high-yield and pitfalls */
  function review(lt, T) {
    var th = tw('How we know'), tn = tw('Numbers to know'), ty = tw('high-yield'), tp = tw('pitfalls');
    popIn(lt, th, R + 160, 250, function () { box(R + 10, 60, 290, 470, 14, '#fff', '#dfe6f0', 2); txt('How we know', R + 30, 92, 18, NAVY, 800);
      ['1896', '1924', '1930s', '1960s', '1971', '1982'].forEach(function (y, i) { var Y = 132 + i * 64; x.fillStyle = TEAL; x.beginPath(); x.arc(R + 40, Y, 6, 0, Math.PI * 2); x.fill(); if (i < 5) { x.fillStyle = 'rgba(26,107,114,.3)'; x.fillRect(R + 39, Y + 6, 2, 58); }
        txt(y, R + 56, Y, 14, TEAL, 800); bars(R + 56, Y + 18, 210, 2, '#cbd5e1', 12); }); });
    popIn(lt, tn, R + 460, 250, function () { box(R + 316, 60, 290, 470, 14, '#fff', '#dfe6f0', 2); txt('Numbers to know', R + 336, 92, 18, NAVY, 800);
      for (var r = 0; r < 7; r++) { var Y = 126 + r * 56; x.fillStyle = '#e2e8f0'; x.fillRect(R + 336, Y + 40, 250, 1); bars(R + 336, Y + 10, 110, 1, '#cbd5e1'); box(R + 460, Y + 2, 110, 18, 9, 'rgba(26,107,114,.12)'); bars(R + 336, Y + 30, 200, 1, '#e2e8f0'); } });
    popIn(lt, ty, R + 740, 170, function () { box(R + 622, 60, 240, 230, 14, 'rgba(46,107,62,.07)', 'rgba(46,107,62,.35)', 2); txt('High-yield', R + 642, 92, 17, GREEN, 800);
      for (var i = 0; i < 4; i++) { check(R + 650, 132 + i * 40, .7, GREEN); bars(R + 666, 128 + i * 40, 170, 2, 'rgba(46,107,62,.3)', 11); } });
    popIn(lt, tp, R + 740, 410, function () { box(R + 622, 300, 240, 230, 14, 'rgba(185,28,28,.06)', 'rgba(185,28,28,.35)', 2); txt('Pitfalls', R + 642, 332, 17, RED, 800);
      for (var i = 0; i < 4; i++) { txt('!', R + 650, 372 + i * 40, 16, RED, 800, 'center'); bars(R + 666, 368 + i * 40, 170, 2, 'rgba(185,28,28,.25)', 11); } });
  },
  /* 9 · what we understand now, test yourself */
  function quiz(lt, T) {
    var tn = tw('What we understand now'), tt = tw('test yourself'), te = tw('eight review'), tr = tw('check the reasoning');
    if (!on(lt, tt - .3)) {
      popIn(lt, tn, R + 430, 300, function () { box(R + 20, 120, 820, 300, 16, '#fff', '#dfe6f0', 2);
        box(R + 50, 160, 340, 220, 12, '#f1f5f9'); txt('The older picture', R + 70, 190, 14, '#475569', 800); bars(R + 70, 216, 290, 6, '#cbd5e1', 24);
        txt('→', R + 430, 270, 34, TEAL, 800, 'center');
        box(R + 470, 160, 340, 220, 12, 'rgba(26,107,114,.1)'); txt('What we understand now', R + 490, 190, 14, TEAL, 800); bars(R + 490, 216, 290, 6, 'rgba(26,107,114,.3)', 24); });
    } else {
      fade(lt, tt - .3, function () { box(R + 20, 60, 820, 480, 16, '#fff', '#dfe6f0', 2); txt('Test yourself', R + 50, 98, 22, NAVY, 800); txt('Answer, then check the reasoning', R + 50, 126, 13, '#475569', 600);
        fade(lt, te, function () { for (var q = 0; q < 8; q++) box(R + 560 + q * 32, 92, 24, 24, 12, q === 0 ? TEAL : '#e2e8f0'); txt('8 questions', R + 560, 128, 12, '#475569', 700); });
        wrapTxt('Which change would most increase filtration fraction?', R + 50, 170, 740, 18, KPT, 700, 26);
        var opts = ['Afferent arteriolar dilation', 'Moderate efferent arteriolar constriction', 'Efferent arteriolar dilation', "Raised Bowman's space pressure"];
        opts.forEach(function (o, i) { var Y = 200 + i * 52, sel = i === 1 && on(lt, tr - 1.4), ok = sel && on(lt, tr);
          box(R + 50, Y, 760, 42, 10, ok ? 'rgba(46,107,62,.12)' : '#fff', ok ? GREEN : (sel ? TEAL : '#cbd5e1'), sel ? 2.5 : 1.5); txt(o, R + 74, Y + 21, 15, INK, 600); if (ok) check(R + 780, Y + 21, 1, GREEN); });
        tap(lt, tr - 1.6, R + 300, 273); btn(R + 50, 418, 'Check answer', 150, true, TEAL); tap(lt, tr - .2, R + 125, 434);
        fade(lt, tr + .2, function () { box(R + 220, 412, 590, 108, 10, 'rgba(46,107,62,.08)', 'rgba(46,107,62,.4)', 1.5); txt('Why', R + 238, 436, 13, GREEN, 800);
          wrapTxt('Moderate efferent constriction lowers renal plasma flow while raising glomerular pressure, so filtration fraction increases.', R + 238, 462, 552, 14, INK, 600, 21); }); });
    }
  },
  /* 10 · teaching this module */
  function teaching(lt, T) {
    var tc = tw('chalk talk'), tm = tw('misconceptions'), tq = tw('questions to ask');
    popIn(lt, .4, R + 430, 90, function () { txt('Teaching this module', R + 430, 84, 30, NAVY, 800, 'center'); chip(R + 368, 108, 'For faculty', 'rgba(59,79,184,.1)', INDIGO, 13, 26); });
    popIn(lt, tc, R + 170, 360, function () { box(R + 20, 160, 300, 400, 16, '#1e3a34', '#5b4a2e', 8); txt('Chalk talk', R + 44, 196, 18, '#f8fafc', 800);
      for (var i = 0; i < 5; i++) { var a = fadeIn(lt, tc + .4 + i * .35, .3); x.save(); x.globalAlpha = a; txt((i + 1) + '.', R + 46, 240 + i * 60, 18, '#fde68a', 800); bars(R + 74, 236 + i * 60, 200, 2, 'rgba(248,250,252,.55)', 12); x.restore(); } });
    popIn(lt, tm, R + 480, 360, function () { box(R + 340, 160, 260, 400, 14, '#fff', '#dfe6f0', 2); txt('Misconceptions', R + 360, 194, 16, RED, 800); txt('to probe', R + 360, 216, 16, RED, 800);
      for (var i = 0; i < 4; i++) { txt('“', R + 362, 260 + i * 70, 26, 'rgba(185,28,28,.5)', 800); bars(R + 382, 256 + i * 70, 190, 2, '#cbd5e1', 12); } });
    popIn(lt, tq, R + 740, 360, function () { box(R + 616, 160, 250, 400, 14, '#fff', '#dfe6f0', 2); txt('Questions', R + 636, 194, 16, INDIGO, 800); txt('for rounds', R + 636, 216, 16, INDIGO, 800);
      for (var i = 0; i < 3; i++) { txt('?', R + 642, 268 + i * 90, 22, INDIGO, 800, 'center'); bars(R + 662, 262 + i * 90, 180, 3, '#cbd5e1', 13); } });
  },
  /* 11 · side rail */
  function rail(lt, T) {
    var X = R + 10, Y = 40; screen(X, Y, 850, 560, 'Module 4 · Glomerular hemodynamics, autoregulation and GFR');
    bars(X + 30, Y + 70, 560, 3, '#cbd5e1', 16); bars(X + 30, Y + 140, 560, 12, '#e2e8f0', 22);
    var tabs = [['Summary', tw('summary')], ['Figures', tw('the figures')], ['References', tw('the references')], ['Glossary', tw('the glossary')], ['Share', tw('sharing')]];
    var ts = tw('side rail'); box(X + 800, Y + 110, 42, 236, 12, '#fff', '#dfe6f0', 1.5); hl(lt, ts, ts + 1.6, X + 800, Y + 110, 42, 236);
    var cur = -1; tabs.forEach(function (t, i) { if (on(lt, t[1])) cur = i; });
    tabs.forEach(function (t, i) { var cy = Y + 134 + i * 46; box(X + 806, cy - 16, 30, 32, 8, i === cur ? 'rgba(26,107,114,.15)' : '#fff'); ['test', 'cards', 'book', 'book', 'map'][i] && ic(['test', 'cards', 'test', 'book', 'map'][i], X + 821, cy, .45, i === cur ? TEAL : '#475569'); });
    if (cur >= 0) { x.save(); rr(X, Y, 850, 560, 16); x.clip(); var dx = X + 800 - 360 * ease(fadeIn(lt, tabs[0][1], .4)); box(dx, Y + 36, 350, 520, 0, '#fff', '#dfe6f0', 1.5);
      var cx = dx + 14; tabs.forEach(function (t, i) { x.font = '700 11px ' + F; var w = x.measureText(t[0]).width + 14; box(cx, Y + 52, w, 24, 12, i === cur ? TEAL : '#f1f5f9'); txt(t[0], cx + w / 2, Y + 64, 11, i === cur ? '#fff' : '#475569', 700, 'center'); cx += w + 4; });
      var body = [function () { txt('Summary', dx + 20, Y + 106, 16, NAVY, 800); for (var k = 0; k < 3; k++) { txt(['Determinants.', 'Control.', 'Practice.'][k], dx + 20, Y + 140 + k * 90, 13, INK, 800); bars(dx + 20, Y + 160 + k * 90, 300, 3, '#cbd5e1', 15); } },
        function () { pic('normal-kidney-physiology-04-filtration-and-feedback-starling', dx + 20, Y + 100, 150, 110, 8); pic('normal-kidney-physiology-04-filtration-and-feedback-autoregulation', dx + 180, Y + 100, 150, 110, 8); bars(dx + 20, Y + 226, 310, 3, '#cbd5e1', 14); },
        function () { for (var k = 0; k < 5; k++) { txt((k + 1) + '.', dx + 20, Y + 110 + k * 70, 13, TEAL, 800); bars(dx + 40, Y + 106 + k * 70, 280, 3, '#cbd5e1', 13); } },
        function () { ['Autoregulation', 'Filtration equilibrium', 'Myogenic response', 'Renal functional reserve'].forEach(function (g, k) { txt(g, dx + 20, Y + 110 + k * 80, 14, NAVY, 800); bars(dx + 20, Y + 132 + k * 80, 300, 2, '#cbd5e1', 13); }); },
        function () { txt('Share this guide', dx + 20, Y + 106, 16, NAVY, 800); for (var k = 0; k < 8; k++) { x.fillStyle = ['#1877f2', '#111', '#0a66c2', '#1185fe', '#25d366', '#7360f2', '#64748b', '#475569'][k]; x.beginPath(); x.arc(dx + 40 + (k % 4) * 70, Y + 160 + Math.floor(k / 4) * 70, 22, 0, Math.PI * 2); x.fill(); } }][cur];
      body(); x.restore(); tap(lt, tabs[cur][1] + .1, X + 821, Y + 134 + cur * 46); }
    var tl2 = tw('losing your place'); fade(lt, tl2, function () { chip(X + 30, Y + 500, 'Your place on the page stays put', 'rgba(46,107,62,.12)', GREEN, 13, 28); });
  },
  /* 12 · listen, slideshow, focus, bookmark */
  function listen(lt, T) {
    var tl = tw('Prefer to listen'), tr = tw('reads the module aloud'), ts = tw('figure slideshow'), tf = tw('Focus mode'), tb = tw('bookmark');
    var X = R + 10, Y = 40, foc = on(lt, tf + .4);
    screen(X, Y, 850, 560, foc ? 'Focus mode' : 'Module 4 · Glomerular hemodynamics, autoregulation and GFR');
    if (!foc) { grad(X + 2, Y + 34, 846, 130); txt('Glomerular hemodynamics,', X + 30, Y + 70, 22, KPT, 800); txt('autoregulation and GFR', X + 30, Y + 98, 22, KPT, 800);
      btn(X + 30, Y + 118, '♪  Listen to this guide', 186, true, NAV2); btn(X + 226, Y + 118, 'Figure slideshow (2)', 176, false); hl(lt, tl, tr + .6, X + 30, Y + 118, 186, 32); hl(lt, ts, ts + 1.6, X + 226, Y + 118, 176, 32);
      tap(lt, tl + .8, X + 120, Y + 134); }
    else { box(X + 2, Y + 34, 846, 36, 0, '#f8fafc'); txt('Module 4 · Autoregulation', X + 24, Y + 52, 12, '#475569', 700); box(X + 560, Y + 48, 200, 6, 3, '#e2e8f0'); box(X + 560, Y + 48, 90, 6, 3, TEAL); txt('12 min left', X + 790, Y + 52, 11, '#475569', 700, 'right'); }
    var ty = foc ? Y + 110 : Y + 200;
    for (var i = 0; i < (foc ? 9 : 6); i++) { var cur = on(lt, tr) && !foc && i === Math.floor((lt - tr) / 1.2) % 4; if (cur) box(X + 26, ty + i * 40 - 10, foc ? 680 : 520, 30, 6, 'rgba(250,204,21,.3)'); bars(foc ? X + 110 : X + 90, ty + i * 40, foc ? 640 : 500, 1, '#cbd5e1'); }
    if (!foc) { popIn(lt, ts + .4, X + 700, Y + 330, function () { box(X + 580, Y + 200, 240, 200, 12, '#fff', '#dfe6f0', 1.5); pic(on(lt, ts + 2) ? 'normal-kidney-physiology-04-filtration-and-feedback-autoregulation' : 'normal-kidney-physiology-04-filtration-and-feedback-starling', X + 588, Y + 208, 224, 150, 8); txt('Figure ' + (on(lt, ts + 2) ? 2 : 1) + ' of 2', X + 700, Y + 380, 12, '#475569', 700, 'center'); }); }
    if (on(lt, tr) && !foc) { box(X + 120, Y + 480, 610, 56, 28, NAV2); ic('prev', X + 170, Y + 508, .6, '#fff'); ic('pause', X + 220, Y + 508, .7, '#fff'); ic('next', X + 270, Y + 508, .6, '#fff');
      box(X + 310, Y + 504, 300, 8, 4, 'rgba(255,255,255,.25)'); box(X + 310, Y + 504, 300 * Math.min(1, (lt - tr) / 6), 8, 4, '#7fd1d6'); txt('1.0×', X + 650, Y + 508, 13, '#fff', 800); }
    // left floating stack: focus and bookmark
    var fx = X + 44; [['focus', tf], ['ribbon', tb]].forEach(function (b, i) { var by = Y + 400 + i * 56; box(fx - 24, by - 24, 48, 48, 24, i ? ORANGE : TEAL); ic(b[0], fx, by, i ? .55 : .5, '#fff'); hl(lt, b[1], b[1] + 1.6, fx - 24, by - 24, 48, 48); });
    tap(lt, tf + .1, fx, Y + 400); tap(lt, tb + .3, fx, Y + 456);
    fade(lt, tb + .5, function () { box(X + 600, Y + 90, 220, 46, 12, '#fff', ORANGE, 2); ic('ribbon', X + 626, Y + 113, .45, ORANGE); txt('Section bookmarked', X + 646, Y + 113, 13, NAVY, 800); });
  },
  /* 13 · mark complete, next module */
  function finish(lt, T) {
    var tc = tw('mark the module complete'), tn = tw('Next module'), tp = tw('progress stays'), done = on(lt, tc + .6);
    box(R + 20, 70, 820, 470, 16, '#fff', '#dfe6f0', 2);
    txt('Finished this module?', R + 50, 112, 22, NAVY, 800); txt('Your progress is kept on this device only.', R + 50, 142, 14, '#475569', 600);
    box(R + 50, 168, 300, 46, 23, done ? 'rgba(46,107,62,.12)' : TEAL, done ? GREEN : TEAL, 2); if (done) { check(R + 78, 191, .9, GREEN); txt('Completed on this device', R + 96, 191, 14, GREEN, 800); } else txt('Mark this module complete', R + 200, 191, 14, '#fff', 800, 'center');
    tap(lt, tc + .3, R + 200, 191);
    [['Previous module', '03', 'Clearance, filtered load and segmental transport', 3], ['Next module', '05', 'Sodium balance and extracellular volume', 5]].forEach(function (p, i) { var X = R + 50 + i * 390, Y = 250;
      box(X, Y, 370, 150, 14, '#fff', i && on(lt, tn) ? ORANGE : '#dfe6f0', i && on(lt, tn) ? 3 : 1.5); pic(TILES[p[3]], X + 12, Y + 12, 110, 126, 10);
      txt(p[0].toUpperCase(), X + 138, Y + 32, 11, i ? ORANGE : '#475569', 800); txt(p[1], X + 138, Y + 66, 30, i ? ORANGE : '#94a3b8', 800); wrapTxt(p[2], X + 190, Y + 62, 160, 13, NAVY, 800, 17); });
    tap(lt, tn + .4, R + 630, 325);
    fade(lt, tp, function () { cbar(R + 50, 440, 760, 5, [0, 1, 2, 3, 4]); box(R + 300, 490, 270, 34, 17, 'rgba(46,107,62,.1)'); ic('device', R + 322, 507, .45, GREEN); txt('Saved on this device', R + 342, 507, 13, GREEN, 800); });
  },
  /* 14 · close: the menu path */
  function close(lt, T) {
    var tl = tw('Learn'), tp = tw('then Physiology'), tr = tw('Renal Care Matters');
    popIn(lt, .4, R + 430, 110, function () { box(R + 90, 70, 680, 96, 16, '#fff', '#dfe6f0', 2); txt('This course teaches physiology.', R + 430, 102, 20, NAVY, 800, 'center'); txt('It supports, but never replaces, clinical judgment.', R + 430, 134, 16, '#475569', 600, 'center'); });
    fade(lt, tl - .4, function () { box(R + 90, 196, 680, 46, 10, '#1f3864'); txt('HOME', R + 114, 219, 13, '#fff', 800); ['LEARN ▾', 'BROADEN ▾', 'REVIEW ▾', 'CONNECT ▾'].forEach(function (m, i) { txt(m, R + 380 + i * 100, 219, 12.5, i === 0 && on(lt, tl) ? GOLDL2 : '#fff', 800); });
      if (on(lt, tl)) tap(lt, tl + .1, R + 410, 219); });
    fade(lt, tl + .5, function () { box(R + 300, 250, 470, 300, 14, '#fff', '#dfe6f0', 2); var Y = 264;
      ['Academy', 'Physiology', 'Atlas', 'Emergency Readiness'].forEach(function (c, i) { var act = i === 1 && on(lt, tp);
        box(R + 316, Y, 438, 46, 10, act ? 'rgba(184,134,11,.1)' : '#f8fafc', act ? GOLD : '#e2e8f0', act ? 2.5 : 1); txt(c, R + 336, Y + 23, 15, NAVY, 800);
        if (act) txt('YOU ARE HERE', R + 740, Y + 23, 10.5, GOLD, 800, 'right');
        Y += 54;
        if (i === 1 && on(lt, tp + .4)) { ['Course map', 'Guided tour', '12 modules', 'Balance Explorer'].forEach(function (p, k) { var px = R + 316 + (k % 2) * 222, py = Y + Math.floor(k / 2) * 36;
            popIn(lt, tp + .4 + k * .15, px + 108, py + 15, function () { box(px, py, 216, 30, 9, '#f8fafc', '#e2e8f0', 1); x.fillStyle = k === 3 ? '#f2a36b' : '#5ec2c6'; x.beginPath(); x.arc(px + 16, py + 15, 4.5, 0, Math.PI * 2); x.fill(); txt(p, px + 30, py + 15, 12.5, NAVY, 800); }); });
          Y += 76; } });
      tap(lt, tp + .2, R + 380, 341); });
    fade(lt, tr - .3, function () { chip(R + 300, 566, 'renalcarematters.com', NAVY, '#fff', 18, 38); });
  }
];
var GOLDL2 = '#f5c542';
