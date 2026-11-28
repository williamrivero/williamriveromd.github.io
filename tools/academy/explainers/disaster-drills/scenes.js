/* ---------- Disaster Drills scenes ---------- */
var R = 400, AMBER = '#b45309', RED = '#b91c1c', GREEN = '#2e6b3e', GRAY = '#64748b', PURPLE = '#6b46c1', SKY = '#0e7490';
function chip(X, Y, label, bg, fg, sz, h) { sz = sz || 15; h = h || 30; x.font = '700 ' + sz + 'px ' + F; var w = x.measureText(label).width + 24; box(X, Y, w, h, h / 2, bg); txt(label, X + w / 2, Y + h / 2, sz, fg, 700, 'center'); return w; }
function wrapTxt(s, X, Y, maxW, size, color, weight, lh) { x.font = (weight || 600) + ' ' + size + 'px ' + F; var words = s.split(' '), line = '', yy = Y;
  for (var i = 0; i < words.length; i++) { var t = line ? line + ' ' + words[i] : words[i]; if (x.measureText(t).width > maxW && line) { txt(line, X, yy, size, color, weight); line = words[i]; yy += lh; } else line = t; }
  if (line) txt(line, X, yy, size, color, weight); return yy; }
function bars(X, Y, w, n, col, gap) { gap = gap || 14; for (var i = 0; i < n; i++) box(X, Y + i * gap, w * (i === n - 1 ? .6 : (i % 3 === 1 ? .9 : 1)), 7, 3.5, col || '#e2e8f0'); }
function card(X, Y, w, h, title, col) { box(X, Y, w, h, 16, '#fff', '#dfe6f0', 2); x.save(); rr(X, Y, w, h, 16); x.clip(); x.fillStyle = col || TEAL; x.fillRect(X, Y, w, 6); x.restore(); if (title) txt(title, X + 22, Y + 36, 20, NAVY, 800); }
function popIn(lt, at, X, Y, fn) { var u = pop(fadeIn(lt, at, .45)); if (u <= 0) return; x.save(); x.globalAlpha = Math.min(1, u); x.translate(X, Y); x.scale(u, u); x.translate(-X, -Y); fn(); x.restore(); }
/* hazard and tool icons */
function hz(kind, X, Y, s, col, T) { x.save(); x.translate(X, Y); x.scale(s, s); x.strokeStyle = col; x.fillStyle = col; x.lineWidth = 6; x.lineCap = 'round'; x.lineJoin = 'round';
  if (kind === 'typhoon') { x.rotate((T || 0) * 1.4); for (var k = 0; k < 3; k++) { x.rotate(Math.PI * 2 / 3); x.beginPath(); x.arc(0, -14, 18, Math.PI * .9, Math.PI * 2.05); x.stroke(); } x.beginPath(); x.arc(0, 0, 7, 0, Math.PI * 2); x.fill(); }
  else if (kind === 'quake') { x.beginPath(); x.moveTo(-26, -2); x.lineTo(0, -26); x.lineTo(26, -2); x.stroke(); x.strokeRect(-19, -2, 38, 30); x.lineWidth = 4; x.beginPath(); x.moveTo(-4, -2); x.lineTo(4, 8); x.lineTo(-3, 16); x.lineTo(5, 27); x.stroke();
    x.lineWidth = 3.5; x.beginPath(); x.moveTo(-40, 36); for (var j = 0; j < 8; j++) x.lineTo(-40 + j * 11 + 5.5, 36 + (j % 2 ? 6 : -6)); x.stroke(); }
  else if (kind === 'fire') { x.beginPath(); x.moveTo(0, 30); x.bezierCurveTo(-28, 28, -30, 2, -14, -12); x.bezierCurveTo(-12, 0, -4, 2, -4, -6); x.bezierCurveTo(-6, -20, 2, -30, 8, -34); x.bezierCurveTo(6, -18, 28, -8, 24, 10); x.bezierCurveTo(22, 24, 12, 30, 0, 30); x.fill();
    x.fillStyle = '#fde68a'; x.beginPath(); x.moveTo(0, 26); x.bezierCurveTo(-12, 24, -12, 10, -4, 2); x.bezierCurveTo(-2, 10, 6, 8, 6, 0); x.bezierCurveTo(14, 10, 12, 24, 0, 26); x.fill(); }
  else if (kind === 'clock') { x.beginPath(); x.arc(0, 0, 22, 0, Math.PI * 2); x.stroke(); x.beginPath(); x.moveTo(0, 0); x.lineTo(0, -13); x.moveTo(0, 0); x.lineTo(10, 5); x.stroke(); }
  else if (kind === 'phone') { box(-14, -24, 28, 48, 6, null, col, 5); x.beginPath(); x.arc(0, 16, 2.5, 0, Math.PI * 2); x.fill(); }
  else if (kind === 'sheet') { box(-18, -24, 36, 48, 4, null, col, 5); x.lineWidth = 4; for (var r = 0; r < 3; r++) { x.beginPath(); x.moveTo(-10, -10 + r * 11); x.lineTo(10, -10 + r * 11); x.stroke(); } }
  else if (kind === 'branch') { x.beginPath(); x.moveTo(-20, 22); x.lineTo(-20, -4); x.lineTo(0, -22); x.moveTo(-20, -4); x.lineTo(16, -4); x.stroke(); x.beginPath(); x.arc(0, -22, 5, 0, Math.PI * 2); x.arc(16, -4, 5, 0, Math.PI * 2); x.fill(); x.beginPath(); x.arc(-20, 22, 5, 0, Math.PI * 2); x.fill(); }
  else if (kind === 'lock') { box(-16, -4, 32, 26, 5, col); x.beginPath(); x.arc(0, -4, 11, Math.PI, 0); x.stroke(); }
  else if (kind === 'eye') { x.beginPath(); x.moveTo(-26, 0); x.quadraticCurveTo(0, -24, 26, 0); x.quadraticCurveTo(0, 24, -26, 0); x.stroke(); x.beginPath(); x.arc(0, 0, 8, 0, Math.PI * 2); x.fill(); }
  else if (kind === 'shield') { x.beginPath(); x.moveTo(0, -24); x.lineTo(20, -16); x.quadraticCurveTo(20, 12, 0, 24); x.quadraticCurveTo(-20, 12, -20, -16); x.closePath(); x.fill();
    x.strokeStyle = '#fff'; x.lineWidth = 4.5; x.beginPath(); x.moveTo(-9, 0); x.lineTo(-2, 8); x.lineTo(10, -8); x.stroke(); }
  x.restore(); }
function person(X, Y, col, s) { x.save(); x.translate(X, Y); x.scale(s || 1, s || 1); x.fillStyle = col; x.beginPath(); x.arc(0, -18, 11, 0, Math.PI * 2); x.fill(); rr(-16, -4, 32, 30, 14); x.fill(); x.restore(); }
function bubble(X, Y, w, h, col) { box(X, Y, w, h, 12, '#fff', col, 2); x.fillStyle = '#fff'; x.strokeStyle = col; x.lineWidth = 2; x.beginPath(); x.moveTo(X + 18, Y + h); x.lineTo(X + 14, Y + h + 12); x.lineTo(X + 30, Y + h); x.fill(); }
function check(X, Y, s, col) { x.save(); x.strokeStyle = col; x.lineWidth = 4 * (s || 1); x.lineCap = 'round'; x.beginPath(); x.moveTo(X - 7 * s, Y); x.lineTo(X - 2 * s, Y + 6 * s); x.lineTo(X + 8 * s, Y - 7 * s); x.stroke(); x.restore(); }

var scenes = [
  function title(lt, T) {
    var a = pop(fadeIn(lt, .2, .7)); x.save(); x.globalAlpha = Math.min(1, a); x.translate(0, (1 - a) * 30);
    box(R + 10, 66, 560, 56, 28, 'rgba(185,28,28,.10)'); txt('EMERGENCY READINESS  ·  PRACTICE LAB', R + 38, 94, 17, RED, 800);
    txt('Disaster Drills', R + 30, 190, 80, NAVY, 800); txt('Rehearse before it happens', R + 32, 254, 32, GOLD, 800); x.restore();
    [['typhoon', SKY, 7.6, 'Typhoon'], ['quake', AMBER, 8.5, 'Earthquake'], ['fire', RED, 9.4, 'Fire']].forEach(function (h, i) {
      popIn(lt, h[2], R + 560 + i * 100, 360, function () { x.beginPath(); x.arc(R + 560 + i * 100, 340, 38, 0, Math.PI * 2); x.fillStyle = '#fff'; x.fill(); x.strokeStyle = h[1]; x.lineWidth = 3; x.stroke();
        hz(h[0], R + 560 + i * 100, 340, .85, h[1], T); txt(h[3], R + 560 + i * 100, 400, 14, h[1], 800, 'center'); }); });
    [['clock', 'Tabletop', 'simulator', NAVY], ['phone', 'Call-down', 'drill timer', TEAL], ['sheet', 'Evacuation', 'sheet', GREEN]].forEach(function (p, i) {
      popIn(lt, 5.2 + i * .45, R + 20 + i * 172 + 80, 520, function () { var X = R + 20 + i * 172, Y = 450;
        box(X, Y, 160, 150, 18, '#fff', '#dfe6f0', 2); box(X, Y, 160, 7, 4, p[3]); hz(p[0], X + 80, Y + 52, .9, p[3]);
        txt(p[1], X + 80, Y + 102, 19, INK, 800, 'center'); txt(p[2], X + 80, Y + 126, 14, '#64748b', 700, 'center'); }); });
  },
  function sample(lt, T) {
    var a = fadeIn(lt, .1, .5); x.save(); x.globalAlpha = a;
    chip(R + 20, 68, 'START HERE · A SAMPLE CASE', 'rgba(31,56,100,.10)', NAVY, 14, 30); txt('A sample typhoon week', R + 20, 136, 38, NAVY, 800); x.restore();
    var days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
    days.forEach(function (d, i) { var v = fadeIn(lt, .4 + i * .12, .3); if (v <= 0) return; x.save(); x.globalAlpha = v; var X = R + 20 + i * 120;
      box(X, 172, 110, 70, 12, i === 3 ? '#fff7ed' : '#fff', i === 3 ? '#fdba74' : '#e2e8f0', 2); txt(d, X + 55, 196, 16, i === 3 ? AMBER : NAVY, 800, 'center');
      if (i === 3) { hz('typhoon', X + 55, 222, .38, SKY, T); } else bars(X + 25, 218, 60, 1); x.restore(); });
    var btn = [['Load the worked exercise', NAVY, 2.4], ['Load the worked call-down', TEAL, 3.0], ['Show the worked sheet', GREEN, 3.6]];
    btn.forEach(function (b, i) { popIn(lt, b[2], R + 300, 300 + i * 70, function () { var Y = 274 + i * 70; box(R + 20, Y, 560, 54, 27, b[1]); txt('▶  ' + b[0], R + 52, Y + 27, 19, '#fff', 800); }); });
    var c = ease(fadeIn(lt, 6.2, .5)); if (c > 0) { x.save(); x.globalAlpha = c; box(R + 610, 274, 230, 54, 27, '#fff', '#cbd5e1', 2); txt('Clear', R + 725, 301, 19, GRAY, 800, 'center');
      box(R + 610, 344, 230, 194, 18, '#ecfdf5', '#86efac', 2); txt('Then run', R + 725, 400, 22, GREEN, 800, 'center'); txt('your own', R + 725, 432, 22, GREEN, 800, 'center');
      hz('clock', R + 725, 488, .9, GREEN); x.restore(); }
    var n = fadeIn(lt, 4.2, .5); if (n > 0) { x.save(); x.globalAlpha = n; txt('Every number in the samples is fictional.', R + 20, 504, 15, '#64748b', 700); x.restore(); }
  },
  function tabletop(lt, T) {
    card(R + 10, 66, 850, 300, '', NAVY);
    txt('1 · Tabletop simulator', R + 36, 102, 22, NAVY, 800);
    var sc = fadeIn(lt, 3.6, .4); if (sc > 0) { x.save(); x.globalAlpha = sc; chip(R + 36, 124, 'Typhoon: Signal No. 3 by Thursday', '#fff7ed', AMBER, 15, 32); x.restore(); }
    var running = lt > 4.6, el = running ? (lt - 4.6) * 37 : 0, mm = Math.floor(el / 60), ss = Math.floor(el % 60);
    box(R + 640, 84, 190, 64, 14, running ? '#0f172a' : '#e2e8f0'); txt((mm < 10 ? '0' : '') + mm + ':' + (ss < 10 ? '0' : '') + ss, R + 735, 116, 32, running ? '#86efac' : GRAY, 800, 'center');
    var inj = fadeIn(lt, 5.8, .5); if (inj > 0) { x.save(); x.globalAlpha = inj; x.translate(0, (1 - inj) * 20);
      box(R + 36, 176, 560, 166, 14, '#fefce8', '#facc15', 2); txt('INJECT 3 of 6', R + 58, 202, 15, '#a16207', 800); bars(R + 58, 228, 500, 4, '#e7d38a', 18);
      txt('Read aloud by the facilitator', R + 58, 318, 15, '#a16207', 700); x.restore(); }
    // three roles
    var roles = [['Facilitator', 'reads the inject', NAVY, 6.4], ['Team', 'decides out loud', TEAL, 8.6], ['Recorder', 'taps each action', PURPLE, 10.2]];
    roles.forEach(function (r, i) { popIn(lt, r[3], R + 120 + i * 285, 470, function () { var X = R + 20 + i * 285;
      box(X, 388, 268, 200, 18, '#fff', '#dfe6f0', 2); person(X + 60, 470, r[2], 1.5); txt(r[0], X + 112, 440, 20, r[2], 800); wrapTxt(r[1], X + 112, 470, 140, 15, '#475569', 700, 20);
      if (i === 1) { bubble(X + 112, 500, 130, 40, TEAL); txt('We…', X + 130, 520, 15, TEAL, 800); }
      if (i === 2) { var k = Math.max(0, Math.floor((lt - 10.8) / .7)); for (var j = 0; j < Math.min(3, k); j++) { box(X + 112, 496 + j * 26, 140, 22, 11, '#ede9fe'); check(X + 126, 507 + j * 26, .7, PURPLE); txt('Action ' + (j + 1), X + 140, 507 + j * 26, 13, PURPLE, 800); } } }); });
  },
  function timeline(lt, T) {
    var a = fadeIn(lt, .1, .5); x.save(); x.globalAlpha = a; txt('The timeline for the hot wash', R + 20, 96, 34, NAVY, 800); x.restore();
    box(R + 10, 130, 850, 330, 18, '#fff', '#dfe6f0', 2);
    var X0 = R + 80, X1 = R + 790, pr = ease(fadeIn(lt, .6, 4.2));
    box(X0, 236, (X1 - X0) * pr, 8, 4, NAVY);
    for (var i = 0; i < 6; i++) { var px = X0 + (X1 - X0) * (i / 5); if ((i / 5) > pr + .001) continue;
      x.fillStyle = NAVY; x.beginPath(); x.arc(px, 240, 15, 0, Math.PI * 2); x.fill(); txt(String(i + 1), px, 241, 14, '#fff', 800, 'center'); txt('Inject', px, 206, 13, '#64748b', 700, 'center');
      var acts = [2, 3, 1, 2, 2, 1][i]; for (var j = 0; j < acts; j++) { box(px - 44, 272 + j * 32, 88, 24, 12, '#ecfdf5'); txt([4, 2, 6, 3, 1, 5][(i + j) % 6] + ' min', px, 284 + j * 32, 13, GREEN, 800, 'center'); }
      if (i === 2 || i === 4) { box(px - 50, 272 + acts * 32, 100, 24, 12, '#fef2f2', '#fca5a5', 1.5); txt('not said', px, 284 + acts * 32, 13, RED, 800, 'center'); } }
    var l = fadeIn(lt, 4.8, .5); if (l > 0) { x.save(); x.globalAlpha = l; var xx = R + 40;
      [['actions recorded', '#ecfdf5', GREEN], ['actions nobody said', '#fef2f2', RED], ['against the teaching points', '#eff6ff', NAVY]].forEach(function (c) { xx += chip(xx, 410, c[0], c[1], c[2], 14, 30) + 10; }); x.restore(); }
    popIn(lt, 6.2, R + 230, 530, function () { box(R + 20, 488, 420, 84, 16, '#eff6ff', '#bfdbfe', 2); txt('Hot wash', R + 44, 518, 20, NAVY, 800); txt('and the after-action report (Module 12)', R + 44, 548, 15, '#475569', 700); });
    popIn(lt, 9.4, R + 660, 530, function () { box(R + 460, 488, 400, 84, 16, '#fff7ed', '#fdba74', 2); txt('No individual is scored', R + 660, 530, 21, AMBER, 800, 'center'); });
  },
  function calldown(lt, T) {
    card(R + 10, 66, 850, 520, '', TEAL); txt('2 · Call-down drill', R + 36, 102, 22, NAVY, 800);
    hz('phone', R + 60, 170, 1.1, TEAL); txt('58 people on the list', R + 92, 162, 20, INK, 800); txt('sample', R + 92, 188, 13, '#94a3b8', 700);
    var running = lt > 3.2, el = running ? (lt - 3.2) * 1500 : 0, hh = Math.floor(el / 3600), mm = Math.floor(el % 3600 / 60);
    box(R + 640, 84, 196, 60, 14, running ? '#0f172a' : '#e2e8f0'); txt((hh < 10 ? '0' : '') + hh + 'h ' + (mm < 10 ? '0' : '') + mm + 'm', R + 738, 114, 26, running ? '#86efac' : GRAY, 800, 'center');
    var outs = [['Reached', GREEN], ['Message left', TEAL], ['No answer', GRAY], ['Wrong number', RED], ['Not able to come', AMBER]], xx = R + 36;
    outs.forEach(function (o, i) { var v = fadeIn(lt, 5.4 + i * .2, .3); x.font = '800 15px ' + F; var w = x.measureText(o[0]).width + 30; if (v > 0) { x.save(); x.globalAlpha = v;
      var flash = lt > 5.6 && Math.floor((lt - 5.6) * 2.2) % 5 === i && lt < 8; box(xx, 222, w, 40, 20, flash ? o[1] : '#fff', o[1], 2); txt(o[0], xx + w / 2, 242, 15, flash ? '#fff' : o[1], 800, 'center'); x.restore(); } xx += w + 10; });
    var res = [['within 2 hours', 53, 8.0], ['within 6 hours', 76, 8.7], ['within 24 hours', 90, 9.6]];
    res.forEach(function (r, i) { var v = ease(fadeIn(lt, r[2], .8)); if (v <= 0) return; var Y = 300 + i * 62;
      txt('Reached ' + r[0], R + 36, Y + 16, 16, INK, 800); box(R + 260, Y, 460, 32, 16, '#f1f5f9'); box(R + 260, Y, 460 * r[1] / 100 * v, 32, 16, TEAL);
      txt(Math.round(r[1] * v) + '%', R + 740, Y + 17, 22, TEAL, 800); });
    popIn(lt, 11.0, R + 220, 520, function () { box(R + 36, 494, 380, 60, 14, '#fef2f2', '#fca5a5', 2); txt('3 wrong numbers to fix', R + 226, 524, 20, RED, 800, 'center'); });
    var p = fadeIn(lt, 11.6, .5); if (p > 0) { x.save(); x.globalAlpha = p; txt('Counts only: no names or phone numbers', R + 440, 524, 15, '#64748b', 700); x.restore(); }
  },
  function evac(lt, T) {
    var a = fadeIn(lt, .1, .5); x.save(); x.globalAlpha = a; txt('3 · Evacuation sheet', R + 20, 96, 34, NAVY, 800); x.restore();
    var s = ease(fadeIn(lt, 1.6, .6)); if (s <= 0) return; x.save(); x.globalAlpha = s; x.translate(0, (1 - s) * 30);
    box(R + 24, 128, 600, 470, 6, '#fff', '#cbd5e1', 2); x.fillStyle = 'rgba(15,30,51,.06)'; x.fillRect(R + 30, 598, 600, 6);
    txt('Evacuation and patient-accounting sheet', R + 44, 156, 16, NAVY, 800);
    var cols = [['Station', 60], ['Mobility', 150], ['Helper', 120], ['Time off', 100], ['At assembly', 110]], xx = R + 44;
    cols.forEach(function (c) { box(xx, 176, c[1] - 4, 30, 4, NAVY); txt(c[0], xx + 8, 191, 13, '#fff', 800); xx += c[1]; });
    var mob = ['walks alone', 'with help', 'wheelchair', 'stretcher', 'walks alone', 'with help', 'wheelchair', 'walks alone'];
    for (var r = 0; r < 8; r++) { var Y = 212 + r * 46; box(R + 44, Y, 536, 42, 3, r % 2 ? '#f8fafc' : '#fff', '#e2e8f0', 1);
      txt(String(r + 1), R + 70, Y + 21, 15, INK, 800);
      if (lt > 6.4 + r * .25) { txt(mob[r], R + 112, Y + 21, 14, ['walks alone', 'with help'].indexOf(mob[r]) >= 0 ? GREEN : AMBER, 800); }
      if (lt > 8.0 + r * .2) { box(R + 266, Y + 13, 70 + (r * 17) % 30, 9, 4.5, '#cbd5e1'); }
      if (lt > 9.0 + r * .15) txt((r < 4 ? '9:4' : '9:5') + (r % 4 + 1), R + 380, Y + 21, 14, INK, 700);
      if (lt > 10.2 + r * .2) check(R + 520, Y + 21, 1, GREEN); }
    x.restore();
    popIn(lt, 3.2, R + 745, 210, function () { box(R + 650, 140, 200, 140, 16, '#f0fdf4', '#86efac', 2); txt('From your', R + 750, 180, 17, GREEN, 800, 'center'); txt('chair count', R + 750, 204, 17, GREEN, 800, 'center'); txt('print it blank', R + 750, 244, 15, '#475569', 700, 'center'); txt('for every shift', R + 750, 266, 15, '#475569', 700, 'center'); });
    popIn(lt, 6.2, R + 745, 360, function () { box(R + 650, 300, 200, 120, 16, '#fff', '#dfe6f0', 2); person(R + 680, 366, TEAL, 1.0); txt('Charge nurse', R + 708, 346, 15, TEAL, 800); txt('mobility,', R + 708, 370, 14, '#475569', 700); txt('helper', R + 708, 390, 14, '#475569', 700); });
    popIn(lt, 10.0, R + 745, 500, function () { box(R + 650, 440, 200, 120, 16, '#fff', '#dfe6f0', 2); person(R + 680, 506, GREEN, 1.0); txt('Census nurse', R + 708, 486, 15, GREEN, 800); txt('checks off at', R + 708, 510, 14, '#475569', 700); txt('the assembly point', R + 708, 530, 13, '#475569', 700); });
  },
  function cases(lt, T) {
    var a = fadeIn(lt, .1, .5); x.save(); x.globalAlpha = a; txt('Ten branching cases', R + 20, 96, 34, NAVY, 800); chip(R + 390, 78, 'one in each module', 'rgba(31,56,100,.10)', NAVY, 14, 30); x.restore();
    var b = ease(fadeIn(lt, 3.6, .6)); if (b > 0) { x.save(); x.globalAlpha = b; box(R + 10, 128, 850, 140, 16, '#0f172a');
      txt('UNIT BOARD', R + 34, 152, 13, '#94a3b8', 800);
      var cells = [['Time', '4:20 PM'], ['Alert', 'Signal No. 2'], ['Power', 'Brownout'], ['Water', 'OK'], ['On machines', '18'], ['Staff', '6'], ['Roads', 'Flooded']];
      cells.forEach(function (c, i) { var X = R + 34 + i * 118; txt(c[0], X, 186, 12, '#94a3b8', 700); txt(c[1], X, 216, 16, ['Brownout', 'Flooded', 'Signal No. 2'].indexOf(c[1]) >= 0 ? '#fbbf24' : '#e2e8f0', 800); });
      txt('Sample board', R + 34, 248, 12, '#64748b', 700); x.restore(); }
    var q = fadeIn(lt, 5.6, .5); if (q > 0) { x.save(); x.globalAlpha = q; txt('What do you do first?', R + 20, 306, 22, INK, 800); x.restore(); }
    var ch = [['Choice A', GREEN, 'best'], ['Choice B', AMBER, 'weaker'], ['Choice C', RED, 'breaks a hard rule']];
    ch.forEach(function (c, i) { popIn(lt, 6.2 + i * .35, R + 230, 362 + i * 64, function () { var Y = 334 + i * 64; var hot = i === 2 && lt > 8.2;
      box(R + 20, Y, 470, 52, 12, hot ? '#fef2f2' : '#fff', hot ? RED : '#cbd5e1', hot ? 3 : 2); txt(c[0], R + 44, Y + 26, 17, INK, 800); bars(R + 140, Y + 22, 200, 1, '#e2e8f0');
      if (lt > 8.2) { x.font = '800 13px ' + F; var w = x.measureText(c[2]).width + 22; box(R + 478 - w, Y + 13, w, 26, 13, c[1]); txt(c[2], R + 478 - w / 2, Y + 26, 13, '#fff', 800, 'center'); } }); });
    popIn(lt, 9.0, R + 680, 430, function () { box(R + 520, 334, 340, 180, 16, '#fef2f2', '#fca5a5', 2); hz('branch', R + 560, 380, .9, RED); txt('Why the rule exists', R + 590, 380, 18, RED, 800);
      wrapTxt('You see what happens next, then try another option.', R + 544, 430, 290, 15, '#7f1d1d', 700, 22); });
  },
  function end(lt, T) {
    var rows = [['lock', 'Nothing you enter leaves your device', TEAL, .4], ['eye', 'Patients still dialyzing? Name a watcher who stays with them', AMBER, 3.6], ['shield', 'Your unit protocol and your attending nephrologist decide every real event', NAVY, 7.4]];
    rows.forEach(function (r, i) { popIn(lt, r[3], R + 435, 140 + i * 120, function () { var Y = 86 + i * 120; box(R + 10, Y, 850, 104, 18, '#fff', '#dfe6f0', 2); box(R + 10, Y, 8, 104, 4, r[2]);
      hz(r[0], R + 70, Y + 52, 1.1, r[2]); wrapTxt(r[1], R + 120, Y + (r[1].length > 44 ? 38 : 52), 700, 22, INK, 800, 30); }); });
    var u = fadeIn(lt, 10.0, .5); if (u > 0) { x.save(); x.globalAlpha = u; txt('renalcarematters.com', R + 20, 488, 30, TEAL, 800); txt('Academy › Emergency Readiness › Disaster Drills', R + 20, 526, 17, '#475569', 700); x.restore(); }
  }
];
