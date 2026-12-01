/* ---------- Handouts explainer scenes (Dec 1 2026, Dr. Rivero: "How to use the Handouts", for the Handouts landing page
   /downloads/). Female guide in teal scrubs, Lessac voice. Mock screens follow the live landing page
   (tools/handouts/build_handouts_index.py) and the Prepare & print tool (assets/handout-prepare.js); placeholder bars stand
   in for prose. No handout count, no target value and no doctor's name is ever shown. ---------- */
window.plates = 0; window.NIMG = 0;
var GD = '#92710a', DGD = '#6b4a00', LGD = '#fff8e6', JCT = '#1a6b72', SLATE = '#475569', LINE = '#dfe6f0', BLUE = '#1d4ed8';

function hl(lt, a, b, X, Y, w, h, col) { var u = fadeIn(lt, a, .25) * (1 - fadeIn(lt, b, .3)); if (u <= 0) return;
  x.save(); x.globalAlpha = u; box(X - 4, Y - 4, w + 8, h + 8, 12, null, col || ORANGE, 3.5); x.restore(); }
function tag(X, Y, label, fg, bg, sz) { sz = sz || 12; x.font = '800 ' + sz + 'px ' + F; var w = x.measureText(label).width + 20;
  box(X, Y, w, sz + 12, (sz + 12) / 2, bg); txt(label, X + w / 2, Y + (sz + 12) / 2, sz, fg, 800, 'center'); return w; }
function pbtn(X, Y, label, w, main, h) { h = h || 34; box(X, Y, w, h, h / 2, main ? DGD : '#fff', main ? DGD : 'rgba(146,113,10,.5)', 2);
  txt(label, X + w / 2, Y + h / 2, 13, main ? '#fff' : '#5c3f00', 800, 'center'); }
function chipB(X, Y, label, on2) { x.font = '700 13px ' + F; var w = x.measureText(label).width + 26;
  box(X, Y, w, 32, 16, on2 ? DGD : '#fff', on2 ? DGD : '#cbd5e1', 1.5); txt(label, X + w / 2, Y + 16, 13, on2 ? '#fff' : SLATE, 700, 'center'); return w; }
/* a QR-like square (finder patterns + a fixed pseudo-random fill) */
function qr(X, Y, s) { var n = 21, c = s / n; box(X - 4, Y - 4, s + 8, s + 8, 4, '#fff');
  x.fillStyle = '#111';
  for (var i = 0; i < n; i++) for (var j = 0; j < n; j++) {
    var f = (i < 7 && j < 7) || (i > 13 && j < 7) || (i < 7 && j > 13);
    if (f) continue; if (((i * 7 + j * 13 + i * j) % 5) < 2) x.fillRect(X + i * c, Y + j * c, c + .3, c + .3); }
  [[0, 0], [14, 0], [0, 14]].forEach(function (p) { var a = X + p[0] * c, b = Y + p[1] * c;
    x.fillRect(a, b, 7 * c, 7 * c); x.fillStyle = '#fff'; x.fillRect(a + c, b + c, 5 * c, 5 * c); x.fillStyle = '#111'; x.fillRect(a + 2 * c, b + 2 * c, 3 * c, 3 * c); }); }
/* a mock A4 handout page: navy band, gold strip, a small table with tick boxes, a QR code and the credit line */
function page(X, Y, w, opts) { opts = opts || {}; var h = w * 1.414, s = w / 300;
  box(X, Y, w, h, 4 * s, '#fff', '#d5dde8', 1.5); x.save(); rr(X, Y, w, h, 4 * s); x.clip();
  x.fillStyle = NAVY; x.fillRect(X, Y, w, 62 * s); x.fillStyle = '#f2c94c'; x.fillRect(X, Y + 62 * s, w, 12 * s);
  box(X + 16 * s, Y + 16 * s, 150 * s, 11 * s, 5 * s, 'rgba(255,255,255,.9)'); box(X + 16 * s, Y + 36 * s, 100 * s, 8 * s, 4 * s, 'rgba(255,255,255,.55)');
  if (opts.title) txt(opts.title, X + 16 * s, Y + 22 * s, 13 * s, '#fff', 800);
  bars(X + 16 * s, Y + 90 * s, 260 * s, 3, '#e5eaf1', 13 * s);
  var ty = Y + 140 * s; for (var r = 0; r < 6; r++) { x.fillStyle = r === 0 ? '#e6eef7' : (r % 2 ? '#fff' : '#f8fafc'); x.fillRect(X + 16 * s, ty + r * 22 * s, 268 * s, 22 * s);
    if (r) { box(X + 24 * s, ty + r * 22 * s + 6 * s, 10 * s, 10 * s, 2 * s, '#fff', '#64748b', 1.2); box(X + 44 * s, ty + r * 22 * s + 8 * s, 90 * s, 6 * s, 3 * s, '#e2e8f0');
      box(X + 160 * s, ty + r * 22 * s + 4 * s, 110 * s, 14 * s, 2 * s, opts.fields ? 'rgba(219,234,254,.7)' : '#fff', opts.fields ? 'rgba(37,99,235,.45)' : '#cbd5e1', 1); } }
  bars(X + 16 * s, Y + 290 * s, 170 * s, 3, '#e5eaf1', 13 * s);
  if (opts.qr !== false) qr(X + 216 * s, Y + 300 * s, 62 * s);
  x.font = '600 ' + (8.5 * s) + 'px ' + F; txt('© renalcarematters.com', X + 16 * s, Y + h - 14 * s, 8.5 * s, '#64748b', 600);
  x.restore(); return h; }
function handHero(X, Y, w, h) { x.save(); rr(X, Y, w, h, 14); x.clip();
  var g = x.createLinearGradient(X, Y, X + w, Y + h); g.addColorStop(0, '#fdf1cf'); g.addColorStop(.4, '#fbe7c4'); g.addColorStop(.7, '#f7f0e2'); g.addColorStop(1, '#e6f3ee');
  x.fillStyle = g; x.fillRect(X, Y, w, h); x.fillStyle = 'rgba(146,113,10,.12)'; x.font = '800 15px ' + F;
  ['Print at 100%', 'A4', 'Fillable', 'QR code', 'Meal plan', 'Wallet card'].forEach(function (s, i) { x.fillText(s, X + 340 + (i % 3) * 150, Y + 34 + Math.floor(i / 3) * (h - 50)); });
  x.restore(); }
/* a mock landing-page card */
function hcard(X, Y, w, title, lt, cues) { cues = cues || {};
  box(X, Y, w, 190, 16, '#fff', LINE, 2);
  page(X + 16, Y + 16, 100, { qr: false }); x.save(); x.restore();
  txt(title, X + 134, Y + 34, 17, NAVY, 800);
  bars(X + 134, Y + 56, w - 160, 2, '#e8edf4');
  var bx = X + 134, by = Y + 88;
  [['2 pages', '#eef2f6', SLATE, 'number of pages'], ['Fillable', '#dcfce7', '#14532d', 'Fillable if'], ['EN · TL · CEB · KAP', '#e0e7ff', '#312e81', 'the languages'], ['Reviewed', '#eef2f6', SLATE, 'last reviewed']]
    .forEach(function (b) { var ww = tag(bx, by, b[0], b[2], b[1], 11.5); if (cues.on) hl(lt, tw(b[3]), tw(b[3]) + 1.6, bx, by, ww, 23.5, ORANGE); bx += ww + 6; });
  pbtn(X + 134, Y + 130, 'Download PDF', 140, true); pbtn(X + 282, Y + 130, 'Prepare & print', 150, false);
  txt('Open the guide · View online', X + 134, Y + 178, 12.5, JCT, 700); }

var scenes = [

/* 1 · welcome ------------------------------------------------------------- */
function (lt) {
  var X = 430, Y = 100, w = 790, h = 300;
  fade(lt, .3, function () { handHero(X, Y, w, h);
    tag(X + 26, Y + 26, 'HANDOUTS', '#6b4a00', 'rgba(146,113,10,.16)', 12);
    txt('Printable patient', X + 26, Y + 92, 42, NAVY, 800);
    txt('handouts', X + 26, Y + 138, 42, GD, 800);
    txt('Print, fill in and bring to every visit. Each one links', X + 26, Y + 184, 17, '#3d3426', 600);
    txt('back to its full guide on this site.', X + 26, Y + 208, 17, '#3d3426', 600); });
  var kinds = [['Food guides', 'food guides'], ['Logs & trackers', 'logs and trackers'], ['Emergency plans', 'emergency plans'], ['Medicine cards', 'medicine cards']];
  var cx = X + 26; kinds.forEach(function (k) { x.font = '700 14px ' + F; var ww = x.measureText(k[0]).width + 28, px = cx;
    popIn(lt, tw(k[1]), px + ww / 2, Y + 256, function () { box(px, Y + 238, ww, 36, 18, '#fff', 'rgba(146,113,10,.45)', 1.8); txt(k[0], px + ww / 2, Y + 256, 14, DGD, 800, 'center'); });
    cx += ww + 10; });
},

/* 2 · the menu ------------------------------------------------------------- */
function (lt) {
  var X = 430, Y = 90, w = 800, h = 330;
  screen(X, Y, w, h, 'renalcarematters.com');
  ['EXPLORE', 'LEARN', 'BROADEN', 'REVIEW', 'CONNECT'].forEach(function (l, i) {
    var on2 = l === 'REVIEW' && lt > tw('Review');
    txt(l, X + 40 + i * 120, Y + 58, 13, on2 ? GOLD : NAVY, 800); });
  tap(lt, tw('the menu'), X + 60, Y + 58);
  tap(lt, tw('Review'), X + 40 + 3 * 120 + 28, Y + 58);
  fade(lt, tw('Review') + .3, function () {
    box(X + 300, Y + 80, 440, 232, 14, '#fff', LINE, 2);
    [['Drug Index', 'Medicines, doses and the kidney'], ['Calculators', 'Clinical calculators'], ['Handouts', 'Printable, fillable patient handouts (PDF)']].forEach(function (c, i) {
      var by = Y + 96 + i * 70, isH = i === 2;
      box(X + 316, by, 408, 60, 10, isH ? LGD : '#fafbfc', isH ? GD : '#e6eaf0', isH ? 2.4 : 1.4);
      txt(c[0], X + 334, by + 22, 15, isH ? DGD : NAVY, 800); txt(c[1], X + 334, by + 42, 12, SLATE, 600); }); });
  tap(lt, tw('then Handouts'), X + 400, Y + 258);
  hl(lt, tw('then Handouts'), tw('beside'), X + 316, Y + 236, 408, 60, GD);
  hl(lt, tw('beside'), tw('beside') + 2.6, X + 316, Y + 96, 408, 130, ORANGE);
},

/* 3 · a handout card ------------------------------------------------------- */
function (lt) {
  var X = 445, Y = 115, w = 600;
  x.save(); x.translate(X, Y); x.scale(1.3, 1.3); x.translate(-X, -Y);
  fade(lt, .2, function () { hcard(X, Y, w, 'My blood pressure log', lt, { on: true }); });
  hl(lt, tw('a picture of its first page'), tw('a short description'), X + 16, Y + 16, 100, 141, ORANGE);
  hl(lt, tw('a short description'), tw('its details'), X + 130, Y + 18, w - 150, 50, ORANGE);
  x.restore();
},

/* 4 · search and filter chips -------------------------------------------- */
function (lt) {
  var X = 430, Y = 96, w = 800;
  box(X, Y, w, 320, 16, '#fff', LINE, 2);
  txt('Browse the handouts', X + 24, Y + 34, 20, NAVY, 800);
  box(X + 24, Y + 58, w - 48, 48, 12, '#f8fafc', '#cbd5e1', 1.5); ic('search', X + 50, Y + 82, .5, SLATE);
  var word = 'potassium', a = tw('potassium'), n = Math.max(0, Math.min(word.length, Math.floor((lt - a + .3) / .07)));
  if (lt < a - .3) txt('Search: potassium, fluid log, typhoon, PhilHealth…', X + 76, Y + 82, 14, '#94a3b8', 600);
  else txt(word.slice(0, n) + (n < word.length || Math.floor(lt * 2) % 2 ? '|' : ''), X + 76, Y + 82, 15, NAVY, 650);
  var r1 = [['Diet & nutrition', 'a category'], ['Dialysis & access', ''], ['Medicines & safety', ''], ['Logs & trackers', '']];
  var r2 = [['Patients & caregivers', 'who it is for'], ['Clinicians', ''], ['Fillable only', 'Fillable only'], ['Tagalog', 'or a language']];
  fade(lt, tw('tap a chip'), function () {
    txt('CATEGORY', X + 24, Y + 140, 11.5, '#94a3b8', 800); var cx = X + 110;
    r1.forEach(function (c) { var on2 = c[1] && lt > tw(c[1]); var ww = chipB(cx, Y + 124, c[0], on2); if (c[1]) tap(lt, tw(c[1]), cx + ww / 2, Y + 140); cx += ww + 8; });
    txt('FOR', X + 24, Y + 190, 11.5, '#94a3b8', 800); cx = X + 110;
    r2.forEach(function (c) { var on2 = c[1] && lt > tw(c[1]); var ww = chipB(cx, Y + 174, c[0], on2); if (c[1]) tap(lt, tw(c[1]), cx + ww / 2, Y + 190); cx += ww + 8; }); });
  fade(lt, tw('narrow the list'), function () {
    [0, 1, 2].forEach(function (i) { var bx = X + 24 + i * 256; box(bx, Y + 228, 240, 70, 12, '#fbfbfe', LINE, 1.5);
      box(bx + 12, Y + 238, 36, 50, 3, '#fff', '#d5dde8', 1.2); x.fillStyle = NAVY; x.fillRect(bx + 12, Y + 238, 36, 10);
      bars(bx + 60, Y + 246, 160, 3, '#e5eaf1'); }); });
},

/* 5 · print at 100% on A4 ------------------------------------------------- */
function (lt) {
  var X = 430, Y = 70;
  fade(lt, .2, function () { pbtn(X + 40, Y + 20, 'Download PDF', 150, true, 38); });
  tap(lt, tw('Tap Download PDF'), X + 115, Y + 39);
  fade(lt, tw('open the handout'), function () { page(X + 40, Y + 78, 210); });
  fade(lt, tw('Print it'), function () {
    var bx = X + 300, by = Y + 80; box(bx, by, 480, 290, 16, '#fff', LINE, 2);
    txt('Print', bx + 24, by + 34, 20, NAVY, 800);
    txt('Paper size', bx + 24, by + 80, 13.5, SLATE, 700); box(bx + 170, by + 64, 280, 34, 8, lt > tw('A4 paper') ? '#f0fdf4' : '#f8fafc', lt > tw('A4 paper') ? '#16a34a' : '#cbd5e1', 1.6);
    txt('A4', bx + 186, by + 81, 14, NAVY, 800); if (lt > tw('A4 paper')) check(bx + 428, by + 81, 1, '#16a34a');
    txt('Scale', bx + 24, by + 132, 13.5, SLATE, 700);
    var act = lt > tw('actual size');
    box(bx + 170, by + 116, 280, 34, 8, act ? '#f0fdf4' : '#f8fafc', act ? '#16a34a' : '#cbd5e1', 1.6); txt('Actual size (100%)', bx + 186, by + 133, 14, NAVY, 800);
    if (act) check(bx + 428, by + 133, 1, '#16a34a');
    box(bx + 170, by + 160, 280, 34, 8, '#fff', '#e2e8f0', 1.4); txt('Fit to page', bx + 186, by + 177, 14, '#94a3b8', 700);
    if (lt > tw('not Fit to page')) { x.save(); x.strokeStyle = RED; x.lineWidth = 3; x.beginPath(); x.moveTo(bx + 180, by + 177); x.lineTo(bx + 290, by + 177); x.stroke(); x.restore(); ic('close', bx + 428, by + 177, .55, RED); }
    fade(lt, tw('keep their size'), function () { txt('Tables, tick boxes and the QR code', bx + 24, by + 232, 14, DGD, 800); txt('keep their size.', bx + 24, by + 256, 14, DGD, 800); }); });
  hl(lt, tw('the tables'), tw('the tables') + 2.2, X + 40 + 210 * 16 / 300, Y + 78 + 210 * 140 / 300, 210 * 268 / 300, 210 * 132 / 300, ORANGE);
},

/* 6 · fill in on screen, save to your phone -------------------------------- */
function (lt) {
  var X = 430, Y = 70, s = 230 / 300;
  fade(lt, .2, function () { page(X + 30, Y + 20, 230, { fields: true });
    tag(X + 30, Y + 356, 'Fillable', '#14532d', '#dcfce7', 12); });
  var a = tw('type,'), entries = ['Mon  7:00 AM', 'Tue  7:00 AM', 'Wed  7:00 AM'];
  entries.forEach(function (e, i) { var t0 = a + i * .7, n = Math.max(0, Math.min(e.length, Math.floor((lt - t0) / .05)));
    if (n > 0) txt(e.slice(0, n), X + 30 + 162 * s, Y + 20 + (140 + (i + 1) * 22 + 11) * s, 10.5, '#111', 600); });
  tap(lt, tw('type,'), X + 30 + 210 * s, Y + 20 + 173 * s);
  fade(lt, tw('save,'), function () { pbtn(X + 300, Y + 40, 'Save', 90, true); pbtn(X + 400, Y + 40, 'Print', 90, false); pbtn(X + 500, Y + 40, 'Share', 90, false); });
  fade(lt, tw('Keep a copy'), function () {
    var px = X + 560, py = Y + 110; phone(px, py, 170, 290);
    txt('Files', px + 18, py + 42, 17, NAVY, 800); txt('Downloads', px + 18, py + 66, 12, SLATE, 700);
    [0, 1, 2].forEach(function (i) { var by = py + 86 + i * 56; box(px + 12, by, 146, 46, 8, i === 0 ? LGD : '#f8fafc', i === 0 ? GD : '#e2e8f0', 1.4);
      box(px + 20, by + 7, 24, 32, 3, '#fff', '#cbd5e1', 1); x.fillStyle = i === 0 ? RED : '#94a3b8'; x.fillRect(px + 20, by + 7, 24, 8);
      box(px + 52, by + 14, 90, 7, 3.5, '#cbd5e1'); box(px + 52, by + 27, 60, 6, 3, '#e2e8f0'); }); });
  fade(lt, tw('without a signal'), function () { var bx = X + 300, by = Y + 150; box(bx, by, 240, 150, 14, '#fff', LINE, 2);
    x.save(); x.strokeStyle = '#94a3b8'; x.lineWidth = 5; x.lineCap = 'round';
    [1, 2, 3].forEach(function (k) { x.beginPath(); x.arc(bx + 60, by + 80, k * 14, -2.4, -.74); x.stroke(); });
    x.strokeStyle = RED; x.beginPath(); x.moveTo(bx + 30, by + 30); x.lineTo(bx + 92, by + 92); x.stroke(); x.restore();
    txt('No signal?', bx + 112, by + 52, 15, NAVY, 800); txt('It still opens.', bx + 112, by + 76, 14, JCT, 800);
    fade(lt, tw('typhoon'), function () { txt('Even in a typhoon', bx + 112, by + 104, 12, SLATE, 700); }); });
},

/* 7 · QR code to the full guide ------------------------------------------ */
function (lt) {
  var X = 430, Y = 70;
  fade(lt, .2, function () { page(X + 30, Y + 20, 230); });
  var pS = 230 / 300, qx = X + 30 + 216 * pS, qy = Y + 20 + 300 * pS, qs = 62 * pS;
  hl(lt, tw('QR code'), tw('QR code') + 2.4, qx, qy, qs, qs, ORANGE);
  fade(lt, tw('Scan it'), function () { var px = X + 330, py = Y + 40; phone(px, py, 170, 300);
    box(px + 10, py + 30, 150, 240, 12, '#1e293b'); qr(px + 45, py + 100, 80);
    x.save(); x.strokeStyle = '#facc15'; x.lineWidth = 4; [[0, 0, 1, 1], [1, 0, -1, 1], [0, 1, 1, -1], [1, 1, -1, -1]].forEach(function (c) {
      var cx2 = px + 38 + c[0] * 94, cy2 = py + 93 + c[1] * 94; x.beginPath(); x.moveTo(cx2, cy2 + c[3] * 18); x.lineTo(cx2, cy2); x.lineTo(cx2 + c[2] * 18, cy2); x.stroke(); }); x.restore();
    var u = (lt - tw('Scan it')) % 1.6 / 1.6; x.fillStyle = 'rgba(250,204,21,.7)'; x.fillRect(px + 40, py + 98 + u * 84, 90, 3); });
  fade(lt, tw('read more'), function () { var bx = X + 540, by = Y + 60; screen(bx, by, 240, 290, 'Full guide');
    box(bx + 16, by + 50, 208, 60, 10, '#e6f3ee'); txt('The full guide', bx + 28, by + 80, 15, NAVY, 800);
    [['read more', 'Read more'], ['see the figures', 'Figures'], ['check the references', 'References']].forEach(function (r, i) {
      fade(lt, tw(r[0]), function () { var yy = by + 130 + i * 50; box(bx + 16, yy, 208, 40, 9, '#fff', LINE, 1.5);
        txt(r[1], bx + 30, yy + 20, 13.5, JCT, 800); check(bx + 200, yy + 20, .9, JCT); }); }); });
},

/* 8 · your own targets ---------------------------------------------------- */
function (lt) {
  var X = 450, Y = 90, w = 740;
  box(X, Y, w, 250, 16, '#fff', LINE, 2);
  txt('YOUR TARGETS', X + 26, Y + 34, 13, DGD, 800); txt('Write in what your care team tells you.', X + 180, Y + 34, 13, SLATE, 650);
  [['Blood pressure', 'blood pressure'], ['Weight', 'weight'], ['Fluid allowance', 'fluid allowance']].forEach(function (r, i) {
    var by = Y + 70 + i * 52; txt(r[0], X + 26, by + 18, 16, NAVY, 800);
    x.save(); x.strokeStyle = '#94a3b8'; x.lineWidth = 2; x.setLineDash([6, 5]); x.beginPath(); x.moveTo(X + 230, by + 28); x.lineTo(X + 520, by + 28); x.stroke(); x.restore();
    hl(lt, tw(r[1]), tw(r[1]) + 1.4, X + 18, by - 4, 520, 40, ORANGE); });
  fade(lt, tw('left blank on purpose'), function () { tag(X + 560, Y + 120, 'Left blank on purpose', DGD, LGD, 12.5); });
  fade(lt, tw('Ask your care team'), function () { person(X + 600, Y + 200, JCT, 1.1); person(X + 650, Y + 205, '#c2410c', 1); ic('pen', X + 700, Y + 196, .7, NAVY); });
  fade(lt, tw('If a handout and your doctor disagree'), function () { box(X, Y + 268, w, 56, 14, LGD, '#ecd08a', 2);
    txt('If a handout and your doctor disagree, follow your doctor.', X + 26, Y + 296, 17, '#5c3f00', 800); });
},

/* 9 · Prepare & print toolbar ---------------------------------------------- */
function (lt) {
  var X = 420, Y = 80, w = 810, h = 340;
  if (lt < tw('It opens') + .5) { x.save(); x.globalAlpha = 1 - fadeIn(lt, tw('It opens'), .4); hcard(X + 60, Y + 40, 640, 'Potassium food guide', lt, {}); x.restore(); }
  hl(lt, tw('Prepare and print'), tw('It opens'), X + 60 + 282, Y + 170, 150, 34, GD);
  tap(lt, tw('Prepare and print') + .6, X + 60 + 357, Y + 187);
  fade(lt, tw('It opens'), function () {
    screen(X, Y, w, h, 'renalcarematters.com/downloads/prepare');
    txt('Prepare a handout', X + 24, Y + 64, 19, NAVY, 800);
    box(X + 20, Y + 86, w - 40, 54, 14, '#fff', LINE, 1.6);
    var tools = [['Fill & select', 'Fill and select'], ['Note', 'Note,'], ['Text', 'Text,'], ['Highlight', 'Highlight,'], ['Pen', 'Pen,'], ['Eraser', 'Eraser,'], ['Stamp', 'and Stamp']];
    var cx = X + 30; tools.forEach(function (t) { x.font = '700 13px ' + F; var ww = x.measureText(t[0]).width + 26, px = cx;
      var u = fadeIn(lt, tw(t[1]) - .1, .25), lit = u * (1 - fadeIn(lt, tw(t[1]) + .8, .3));
      x.save(); x.globalAlpha = .35 + .65 * u; box(px, Y + 96, ww, 34, 10, lit > .05 ? DGD : '#f8fafc', lit > .05 ? DGD : '#e2e8f0', 1.2);
      txt(t[0], px + ww / 2, Y + 113, 13, lit > .05 ? '#fff' : NAVY, 700, 'center'); x.restore(); cx += ww + 6; });
    pbtn(X + w - 140, Y + 96, 'Print', 100, true);
    page(X + 230, Y + 156, 120, {}); bars(X + 400, Y + 170, 300, 4, '#eef2f6', 18);
    box(X + 30, Y + 156, 170, 160, 10, '#fff', LINE, 1.2); [0, 1].forEach(function (i) { page(X + 60 + i * 66, Y + 170, 50, {}); }); });
},

/* 10 · annotate ----------------------------------------------------------- */
function (lt) {
  var X = 430, Y = 60, pw = 260, s = pw / 300;
  page(X + 30, Y + 10, pw, { fields: true });
  var a = tw('Type in the form boxes'), word = 'Juan', n = Math.max(0, Math.min(word.length, Math.floor((lt - a - .3) / .1)));
  if (n) txt(word.slice(0, n), X + 30 + 164 * s, Y + 10 + (140 + 22 + 11) * s, 12, '#111', 600);
  tap(lt, a + .2, X + 30 + 210 * s, Y + 10 + 173 * s);
  var hA = tw('highlight the lines'), hu = Math.max(0, Math.min(1, (lt - hA) / .8));
  if (hu > 0) { x.save(); x.globalAlpha = .45; x.fillStyle = '#facc15'; x.fillRect(X + 30 + 40 * s, Y + 10 + 202 * s, 236 * s * hu, 18 * s);
    x.fillRect(X + 30 + 40 * s, Y + 10 + 246 * s, 236 * s * Math.max(0, Math.min(1, (lt - hA - .6) / .8)), 18 * s); x.restore(); }
  popIn(lt, tw('drop a sticky note'), X + 30 + 200 * s, Y + 10 + 100 * s, function () { x.save(); x.translate(X + 30 + 150 * s, Y + 10 + 78 * s); x.rotate(-.05);
    box(0, 0, 118, 76, 4, '#fef3a7', '#d4b106', 1.5); txt('Ask about', 10, 22, 12.5, '#3f3200', 700); txt('the sodium list', 10, 42, 12.5, '#3f3200', 700); x.restore(); });
  var st = [['FOR YOU', 'For you', '#1d4ed8'], ['IMPORTANT', 'Important,', RED], ['ASK US ABOUT THIS', 'Ask us about this', '#7c3aed']];
  fade(lt, tw('add a stamp'), function () { var bx = X + 350, by = Y + 40; box(bx, by, 400, 300, 16, '#fff', LINE, 2);
    txt('Stamp', bx + 22, by + 34, 15, NAVY, 800);
    st.forEach(function (sv, i) { popIn(lt, tw(sv[1]), bx + 200, by + 90 + i * 72, function () { x.save(); x.translate(bx + 200, by + 90 + i * 72); x.rotate(-.06);
      x.font = '900 22px ' + F; var ww = x.measureText(sv[0]).width + 34; box(-ww / 2, -24, ww, 48, 8, 'rgba(255,255,255,.6)', sv[2], 3.5);
      txt(sv[0], 0, 1, 22, sv[2], 900, 'center'); x.restore(); }); }); });
},

/* 11 · clinician notes page, pages, print -------------------------------- */
function (lt) {
  var X = 420, Y = 70;
  fade(lt, .2, function () { var bx = X + 20, by = Y; box(bx, by, 330, 350, 14, '#fff', LINE, 2);
    txt('Clinician notes page', bx + 18, by + 30, 15.5, NAVY, 800);
    var on2 = lt > tw('Tick Add'); box(bx + 18, by + 50, 18, 18, 4, on2 ? DGD : '#fff', on2 ? DGD : '#94a3b8', 1.6); if (on2) check(bx + 27, by + 59, .7, '#fff');
    txt('Add a Clinician notes page at the end', bx + 46, by + 59, 12.5, SLATE, 700);
    tap(lt, tw('Tick Add'), bx + 27, by + 59);
    var f = [["Patient's name", "patient's name"], ['Date', 'the date'], ['Your targets', 'their targets'], ['Medicines to note', 'medicines to note'], ['Next visit', 'next visit']];
    f.forEach(function (r, i) { var yy = by + 90 + i * 50; txt(r[0], bx + 18, yy, 12, SLATE, 800); box(bx + 18, yy + 10, 294, 28, 7, '#f8fafc', '#cbd5e1', 1.3);
      hl(lt, tw(r[1]), tw(r[1]) + 1.2, bx + 18, yy - 10, 294, 48, ORANGE); }); });
  fade(lt, tw('Untick any page'), function () { var bx = X + 380, by = Y; txt('Pages', bx, by + 14, 14, NAVY, 800);
    [0, 1, 2].forEach(function (i) { var px = bx + i * 130, off = i === 1 && lt > tw('Untick any page') + .6; x.save(); x.globalAlpha = off ? .35 : 1; page(px, by + 32, 110, { qr: i !== 2 }); x.restore();
      box(px + 40, by + 200, 20, 20, 4, off ? '#fff' : DGD, off ? '#94a3b8' : DGD, 1.6); if (!off) check(px + 50, by + 210, .7, '#fff');
      txt('Page ' + (i + 1), px + 66, by + 211, 12, SLATE, 700); });
    tap(lt, tw('Untick any page') + .5, bx + 180, by + 210); });
  fade(lt, tw('Then Print'), function () { var bx = X + 380, by = Y + 270;
    pbtn(bx, by, 'Print', 110, true, 40); pbtn(bx + 122, by, 'Save PDF', 120, false, 40); pbtn(bx + 254, by, 'Share', 100, false, 40);
    hl(lt, tw('Then Print'), tw('Save PDF'), bx, by, 110, 40, GD); hl(lt, tw('Save PDF'), tw('or Share'), bx + 122, by, 120, 40, GD); hl(lt, tw('or Share'), tw('or Share') + 1.4, bx + 254, by, 100, 40, GD); });
},

/* 12 · private by design -------------------------------------------------- */
function (lt) {
  var X = 450, Y = 90, w = 740;
  fade(lt, .2, function () { screen(X, Y, 360, 250, 'Your browser'); page(X + 40, Y + 60, 110, {});
    box(X + 180, Y + 80, 150, 50, 4, '#fef3a7', '#d4b106', 1.4); txt('Your notes', X + 196, Y + 105, 13, '#3f3200', 700);
    ic('lock', X + 255, Y + 180, .9, JCT); });
  fade(lt, tw('not uploaded'), function () { var cx = X + 560, cy = Y + 110;
    x.save(); x.fillStyle = '#e2e8f0'; x.beginPath(); x.arc(cx - 30, cy, 32, 0, Math.PI * 2); x.arc(cx + 14, cy - 16, 40, 0, Math.PI * 2); x.arc(cx + 52, cy + 4, 30, 0, Math.PI * 2); x.fill();
    x.fillRect(cx - 30, cy, 82, 32); x.strokeStyle = RED; x.lineWidth = 7; x.lineCap = 'round'; x.beginPath(); x.moveTo(cx - 64, cy - 54); x.lineTo(cx + 86, cy + 54); x.stroke(); x.restore();
    txt('Nothing is uploaded.', X + 470, Y + 196, 17, NAVY, 800); });
  fade(lt, tw('nothing is kept'), function () { box(X, Y + 270, w, 60, 14, '#fff', LINE, 2);
    box(X + 22, Y + 291, 18, 18, 4, '#fff', '#94a3b8', 1.6); txt('Keep this draft on this device', X + 52, Y + 300, 15, NAVY, 700);
    txt('(off unless you choose it)', X + 300, Y + 300, 13.5, SLATE, 650); });
},

/* 13 · close -------------------------------------------------------------- */
function (lt) {
  var X = 470, Y = 140;
  fade(lt, .3, function () { box(X, Y, 660, 230, 18, '#fff', GD, 2.5);
    txt('Handouts', X + 40, Y + 50, 28, DGD, 800);
    txt('Print, fill in, and bring to every visit.', X + 40, Y + 92, 17, NAVY, 700); });
  fade(lt, tw('in the menu under Review'), function () {
    var cx = X + 40; cx += tag(cx, Y + 122, 'Review', '#fff', DGD, 13) + 10;
    txt('›', cx, Y + 135, 16, SLATE, 800); cx += 18;
    tag(cx, Y + 122, 'Handouts', DGD, LGD, 13); });
  fade(lt, tw('dot com'), function () { txt('renalcarematters.com', X + 40, Y + 186, 16, JCT, 800); });
  fade(lt, tw('Thank you'), function () { txt('Thank you for watching!', X + 330, Y + 186, 16, DGD, 800); });
},
];
