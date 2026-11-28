/* ---------- Academy study tools scenes ---------- */
var R = 400, AMBER = '#b45309', RED = '#b91c1c', GREEN = '#2e6b3e', GRAY = '#64748b', PURPLE = '#6b46c1', SKY = '#0e7490', ORANGE = '#ea580c', ROSE = '#9d174d';
var SC = null;
/* when is a phrase spoken in the current scene (seconds from scene start), from its place in the line */
function tw(p) { var s = SC.text, k = s.indexOf(p); if (k < 0) k = 0; return SC.lead + SC.speech * k / s.length; }
function chip(X, Y, label, bg, fg, sz, h) { sz = sz || 15; h = h || 30; x.font = '700 ' + sz + 'px ' + F; var w = x.measureText(label).width + 24; box(X, Y, w, h, h / 2, bg); txt(label, X + w / 2, Y + h / 2, sz, fg, 700, 'center'); return w; }
function wrapTxt(s, X, Y, maxW, size, color, weight, lh) { x.font = (weight || 600) + ' ' + size + 'px ' + F; var words = s.split(' '), line = '', yy = Y;
  for (var i = 0; i < words.length; i++) { var t = line ? line + ' ' + words[i] : words[i]; if (x.measureText(t).width > maxW && line) { txt(line, X, yy, size, color, weight); line = words[i]; yy += lh; } else line = t; }
  if (line) txt(line, X, yy, size, color, weight); return yy; }
function bars(X, Y, w, n, col, gap) { gap = gap || 14; for (var i = 0; i < n; i++) box(X, Y + i * gap, w * (i === n - 1 ? .6 : (i % 3 === 1 ? .9 : 1)), 7, 3.5, col || '#e2e8f0'); }
function popIn(lt, at, X, Y, fn) { var u = pop(fadeIn(lt, at, .45)); if (u <= 0) return; x.save(); x.globalAlpha = Math.min(1, u); x.translate(X, Y); x.scale(u, u); x.translate(-X, -Y); fn(); x.restore(); }
function fade(lt, at, fn, d) { var a = fadeIn(lt, at, d || .4); if (a <= 0) return; x.save(); x.globalAlpha = a; fn(a); x.restore(); }
function check(X, Y, s, col) { x.save(); x.strokeStyle = col; x.lineWidth = 4 * (s || 1); x.lineCap = 'round'; x.lineJoin = 'round'; x.beginPath(); x.moveTo(X - 7 * s, Y); x.lineTo(X - 2 * s, Y + 6 * s); x.lineTo(X + 8 * s, Y - 7 * s); x.stroke(); x.restore(); }
/* a finger tap: ripple + dot */
function tap(lt, at, X, Y) { var u = (lt - at) / .7; if (u < -.25 || u > 1.1) return; x.save();
  var a = u < 0 ? 1 + u * 4 : 1 - Math.max(0, u - .6) / .5; x.globalAlpha = Math.max(0, a);
  x.fillStyle = 'rgba(234,88,12,.85)'; x.beginPath(); x.arc(X, Y, 11, 0, Math.PI * 2); x.fill();
  if (u > 0) { x.strokeStyle = 'rgba(234,88,12,' + (1 - u) + ')'; x.lineWidth = 3; x.beginPath(); x.arc(X, Y, 11 + u * 26, 0, Math.PI * 2); x.stroke(); }
  x.restore(); }
function on(lt, at) { return lt >= at; }
/* a browser-like screen */
function screen(X, Y, w, h, title) { box(X, Y, w, h, 16, '#fff', '#d5dde8', 2); x.save(); rr(X, Y, w, h, 16); x.clip(); x.fillStyle = NAVY; x.fillRect(X, Y, w, 34);
  ['#f87171', '#fbbf24', '#4ade80'].forEach(function (c, i) { x.fillStyle = c; x.beginPath(); x.arc(X + 18 + i * 16, Y + 17, 5, 0, Math.PI * 2); x.fill(); });
  if (title) txt(title, X + 80, Y + 17, 13, 'rgba(255,255,255,.85)', 700); x.restore(); }
function phone(X, Y, w, h) { box(X - 8, Y - 8, w + 16, h + 16, 30, '#1e293b'); box(X, Y, w, h, 22, '#fff'); box(X + w / 2 - 30, Y + 6, 60, 8, 4, '#1e293b'); }
/* small icons */
function ic(kind, X, Y, s, col) { x.save(); x.translate(X, Y); x.scale(s, s); x.strokeStyle = col; x.fillStyle = col; x.lineWidth = 5; x.lineCap = 'round'; x.lineJoin = 'round';
  if (kind === 'headphones') { x.beginPath(); x.arc(0, 4, 20, Math.PI, 0); x.stroke(); box(-25, 2, 12, 20, 5, col); box(13, 2, 12, 20, 5, col); }
  else if (kind === 'pen') { x.rotate(-0.8); box(-6, -24, 12, 36, 3, col); x.beginPath(); x.moveTo(-6, 12); x.lineTo(0, 24); x.lineTo(6, 12); x.closePath(); x.fill(); }
  else if (kind === 'ribbon') { x.beginPath(); x.moveTo(-13, -22); x.lineTo(13, -22); x.lineTo(13, 22); x.lineTo(0, 11); x.lineTo(-13, 22); x.closePath(); x.fill(); }
  else if (kind === 'ribbonO') { x.beginPath(); x.moveTo(-13, -22); x.lineTo(13, -22); x.lineTo(13, 22); x.lineTo(0, 11); x.lineTo(-13, 22); x.closePath(); x.stroke(); }
  else if (kind === 'book') { x.beginPath(); x.moveTo(0, -12); x.quadraticCurveTo(-14, -20, -26, -16); x.lineTo(-26, 18); x.quadraticCurveTo(-14, 14, 0, 22); x.quadraticCurveTo(14, 14, 26, 18); x.lineTo(26, -16); x.quadraticCurveTo(14, -20, 0, -12); x.lineTo(0, 22); x.stroke(); }
  else if (kind === 'ecg') { x.beginPath(); x.moveTo(-26, 4); x.lineTo(-12, 4); x.lineTo(-6, -16); x.lineTo(2, 20); x.lineTo(8, -2); x.lineTo(13, 4); x.lineTo(26, 4); x.stroke(); }
  else if (kind === 'cards') { box(-18, -20, 32, 38, 5, null, col, 4); box(-10, -12, 32, 38, 5, '#fff', col, 4); x.lineWidth = 3.5; x.beginPath(); x.moveTo(-3, 0); x.lineTo(15, 0); x.moveTo(-3, 9); x.lineTo(10, 9); x.stroke(); }
  else if (kind === 'seal') { x.beginPath(); x.moveTo(-10, 8); x.lineTo(-16, 28); x.lineTo(-6, 22); x.lineTo(0, 30); x.lineTo(2, 12); x.moveTo(10, 8); x.lineTo(16, 28); x.lineTo(6, 22); x.stroke(); x.beginPath(); x.arc(0, -4, 17, 0, Math.PI * 2); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 3; check(0, -4, .9, '#fff'); }
  else if (kind === 'offline') { x.beginPath(); x.moveTo(0, -24); x.lineTo(0, 6); x.moveTo(-11, -6); x.lineTo(0, 6); x.lineTo(11, -6); x.stroke(); x.beginPath(); x.moveTo(-22, 8); x.lineTo(-22, 22); x.lineTo(22, 22); x.lineTo(22, 8); x.stroke(); }
  else if (kind === 'search') { x.beginPath(); x.arc(-4, -4, 14, 0, Math.PI * 2); x.stroke(); x.beginPath(); x.moveTo(6, 6); x.lineTo(20, 20); x.stroke(); }
  else if (kind === 'map') { x.beginPath(); x.moveTo(-24, -14); x.lineTo(-8, -20); x.lineTo(8, -14); x.lineTo(24, -20); x.lineTo(24, 16); x.lineTo(8, 22); x.lineTo(-8, 16); x.lineTo(-24, 22); x.closePath(); x.stroke(); x.beginPath(); x.moveTo(-8, -20); x.lineTo(-8, 16); x.moveTo(8, -14); x.lineTo(8, 22); x.stroke(); }
  else if (kind === 'lock') { box(-16, -4, 32, 26, 5, col); x.beginPath(); x.arc(0, -4, 11, Math.PI, 0); x.stroke(); }
  else if (kind === 'device') { box(-14, -24, 28, 48, 6, null, col, 5); x.beginPath(); x.arc(0, 16, 2.5, 0, Math.PI * 2); x.fill(); }
  else if (kind === 'noperson') { x.beginPath(); x.arc(0, -10, 9, 0, Math.PI * 2); x.stroke(); x.beginPath(); x.arc(0, 20, 16, Math.PI * 1.1, Math.PI * 1.9); x.stroke(); x.strokeStyle = RED; x.beginPath(); x.moveTo(-22, -22); x.lineTo(22, 22); x.stroke(); }
  else if (kind === 'play') { x.beginPath(); x.moveTo(-8, -12); x.lineTo(12, 0); x.lineTo(-8, 12); x.closePath(); x.fill(); }
  else if (kind === 'pause') { x.fillRect(-9, -12, 6, 24); x.fillRect(3, -12, 6, 24); }
  else if (kind === 'prev') { x.beginPath(); x.moveTo(10, -11); x.lineTo(-4, 0); x.lineTo(10, 11); x.closePath(); x.fill(); x.fillRect(-10, -11, 4, 22); }
  else if (kind === 'next') { x.beginPath(); x.moveTo(-10, -11); x.lineTo(4, 0); x.lineTo(-10, 11); x.closePath(); x.fill(); x.fillRect(6, -11, 4, 22); }
  else if (kind === 'clock') { x.beginPath(); x.arc(0, 0, 20, 0, Math.PI * 2); x.stroke(); x.beginPath(); x.moveTo(0, 0); x.lineTo(0, -12); x.moveTo(0, 0); x.lineTo(9, 5); x.stroke(); }
  else if (kind === 'focus') { x.beginPath(); x.moveTo(-18, -6); x.lineTo(-18, -18); x.lineTo(-6, -18); x.moveTo(18, -6); x.lineTo(18, -18); x.lineTo(6, -18); x.moveTo(-18, 6); x.lineTo(-18, 18); x.lineTo(-6, 18); x.moveTo(18, 6); x.lineTo(18, 18); x.lineTo(6, 18); x.stroke(); }
  else if (kind === 'close') { x.beginPath(); x.moveTo(-12, -12); x.lineTo(12, 12); x.moveTo(12, -12); x.lineTo(-12, 12); x.stroke(); }
  else if (kind === 'test') { box(-18, -24, 36, 48, 4, null, col, 4.5); x.lineWidth = 3.5; for (var r = 0; r < 3; r++) { x.beginPath(); x.arc(-8, -11 + r * 12, 3, 0, Math.PI * 2); x.stroke(); x.beginPath(); x.moveTo(-1, -11 + r * 12); x.lineTo(11, -11 + r * 12); x.stroke(); } }
  x.restore(); }
/* a dotted underline under text */
function dotted(X, Y, w, col) { x.save(); x.strokeStyle = col; x.lineWidth = 2.5; x.setLineDash([2.5, 4]); x.beginPath(); x.moveTo(X, Y); x.lineTo(X + w, Y); x.stroke(); x.restore(); }

var scenes = [
  /* 0 · welcome */
  function title(lt, T) {
    var a = pop(fadeIn(lt, .2, .7)); x.save(); x.globalAlpha = Math.min(1, a); x.translate(0, (1 - a) * 30);
    box(R + 10, 62, 470, 52, 26, 'rgba(26,107,114,.12)'); txt('RENAL CARE ACADEMY  ·  STUDY TOOLS', R + 36, 88, 17, TEAL, 800);
    txt('Study tools', R + 30, 176, 78, NAVY, 800); txt('in every module', R + 32, 240, 40, NAVY, 700);
    txt('How to move through a module, and use each tool', R + 34, 294, 24, GOLD, 800); x.restore();
    var tiles = [['map', 'Navigate', NAVY], ['headphones', 'Listen', TEAL], ['pen', 'Notes', ORANGE], ['book', 'Glossary', PURPLE],
                 ['ecg', 'Cases', RED], ['cards', 'Review deck', SKY], ['seal', 'Certificate', GOLD], ['offline', 'Offline', GREEN]];
    tiles.forEach(function (t, i) { var X = R + 30 + (i % 4) * 206, Y = 340 + Math.floor(i / 4) * 132;
      popIn(lt, 1.6 + i * .32, X + 95, Y + 58, function () { box(X, Y, 190, 116, 18, '#fff', '#dfe6f0', 2); box(X, Y, 190, 7, 4, t[2]);
        ic(t[0], X + 95, Y + 50, .95, t[2]); txt(t[1], X + 95, Y + 96, 18, INK, 800, 'center'); }); });
  },
  /* 1 · open a track, placement pre-test */
  function track(lt, T) {
    screen(R + 10, 60, 420, 500, 'Track · Hemodialysis Technician');
    txt('Modules', R + 36, 124, 22, NAVY, 800);
    var mods = ['Orientation to the unit', 'Infection prevention', 'Treatment options', 'Vascular access care', 'Machine setup', 'Monitoring a session'];
    var tp = tw('tap a module');
    mods.forEach(function (m, i) { var Y = 150 + i * 62, act = i === 2 && on(lt, tp + .2);
      box(R + 30, Y, 380, 52, 12, act ? '#e6f4f2' : '#f8fafc', act ? TEAL : '#e2e8f0', act ? 2.5 : 1.5);
      box(R + 42, Y + 12, 28, 28, 8, TEAL); txt(String(i + 1), R + 56, Y + 26, 15, '#fff', 800, 'center');
      txt(m, R + 84, Y + 26, 17, INK, 700); });
    tap(lt, tp, R + 300, 150 + 2 * 62 + 26);
    var pt = tw('placement');
    fade(lt, pt, function () { card2(R + 460, 60, 400, 500); txt('Placement pre-test', R + 486, 104, 24, NAVY, 800);
      txt('Five questions per module', R + 486, 136, 15, GRAY, 700); ic('test', R + 820, 106, .8, NAVY); });
    var res = [['Orientation to the unit', 'Required', NAVY, 'required'], ['Infection prevention', 'Required', NAVY, 'required'], ['Treatment options', 'Optional', GREEN, 'optional'],
               ['Vascular access care', 'Study', AMBER, 'to study'], ['Machine setup', 'Optional', GREEN, 'optional'], ['Monitoring a session', 'Study', AMBER, 'to study']];
    res.forEach(function (r, i) { var Y = 166 + i * 62; fade(lt, pt + .5 + i * .15, function () { box(R + 480, Y, 360, 52, 12, '#f8fafc', '#e2e8f0', 1.5); txt(r[0], R + 498, Y + 26, 16, INK, 700); });
      popIn(lt, tw(r[3]) + i * .12, R + 790, Y + 26, function () { x.font = '800 14px ' + F; var w = x.measureText(r[1]).width + 22; box(R + 828 - w, Y + 12, w, 28, 14, r[2]); txt(r[1], R + 828 - w / 2, Y + 26, 14, '#fff', 800, 'center'); }); });
  },
  /* 2 · the module path */
  function path(lt, T) {
    txt('Every module follows the same path', R + 20, 92, 34, NAVY, 800);
    var st = [['Learning objectives', 'objectives', NAVY], ['The big picture', 'big picture', NAVY], ['Opening case', 'opening case', AMBER],
              ['Lessons', 'the lessons', TEAL], ['Real situations', 'real situations', TEAL], ['Skills checklist', 'skills checklist', PURPLE], ['Self-assessment', 'self-assessment', RED]];
    var pts = []; st.forEach(function (s, i) { var row = i < 4 ? 0 : 1, col = row ? 6 - i : i; pts.push([R + 110 + col * 215, 210 + row * 230]); });
    // path line, drawn up to the latest step reached
    var last = -1; st.forEach(function (s, i) { if (on(lt, tw(s[1]))) last = i; });
    x.save(); x.lineWidth = 8; x.lineCap = 'round'; x.strokeStyle = '#e2e8f0'; x.beginPath(); pts.forEach(function (p, i) { if (i) { if (i === 4) { x.lineTo(pts[3][0] + 70, pts[3][1]); x.lineTo(pts[3][0] + 70, p[1]); } x.lineTo(p[0], p[1]); } else x.moveTo(p[0], p[1]); }); x.stroke();
    if (last > 0) { x.strokeStyle = TEAL; x.beginPath(); for (var i = 0; i <= last; i++) { var p = pts[i]; if (i) { if (i === 4) { x.lineTo(pts[3][0] + 70, pts[3][1]); x.lineTo(pts[3][0] + 70, p[1]); } x.lineTo(p[0], p[1]); } else x.moveTo(p[0], p[1]); } x.stroke(); }
    x.restore();
    st.forEach(function (s, i) { var p = pts[i], t0 = tw(s[1]);
      popIn(lt, t0, p[0], p[1], function () { x.beginPath(); x.arc(p[0], p[1], 34, 0, Math.PI * 2); x.fillStyle = s[2]; x.fill(); txt(String(i + 1), p[0], p[1], 24, '#fff', 800, 'center');
        x.font = '800 17px ' + F; var w = x.measureText(s[0]).width + 26; box(p[0] - w / 2, p[1] + 48, w, 36, 18, '#fff', '#dfe6f0', 2); txt(s[0], p[0], p[1] + 66, 17, INK, 800, 'center'); }); });
  },
  /* 3 · the section bar and Search */
  function sectionbar(lt, T) {
    screen(R + 10, 60, 850, 500, 'Module 3 · Treatment options');
    var pills = ['Search', 'Objectives', 'Big picture', 'Case', 'Part 1', 'Part 2', 'Skills', 'Self-assessment'], px = R + 30, pos = [];
    var tp = tw('Tap a pill') + .4, ts = tw('The first pill');
    box(R + 12, 96, 846, 50, 0, '#f1f5f9');
    pills.forEach(function (p, i) { x.font = '700 14px ' + F; var w = x.measureText(p).width + (i ? 26 : 44), act = (i === 5 && on(lt, tp + .2) && !on(lt, ts)) || (i === 0 && on(lt, ts + .3));
      var pulse = (i === 0 && lt < tw('takes you')) || false; box(px, 106, w, 30, 15, act ? TEAL : '#fff', act ? TEAL : '#cbd5e1', 1.5);
      if (i === 0) { ic('search', px + 16, 121, .4, act ? '#fff' : TEAL); txt(p, px + 28, 121, 14, act ? '#fff' : TEAL, 800); } else txt(p, px + w / 2, 121, 14, act ? '#fff' : NAVY, 700, 'center');
      pos.push([px + w / 2, 121]); px += w + 8; });
    var hl = ease(fadeIn(lt, tw('takes you'), .5)) * (1 - fadeIn(lt, tp - .3, .3)); if (hl > 0) { x.save(); x.globalAlpha = hl; box(R + 14, 98, 842, 46, 10, null, ORANGE, 3); x.restore(); }
    tap(lt, tp, pos[5][0], pos[5][1]);
    // the page under the bar: objectives, then part 2 after the tap
    var moved = ease(fadeIn(lt, tp + .2, .6));
    x.save(); rr(R + 12, 148, 846, 410, 0); x.clip();
    var off = -moved * 420;
    [['LEARNING OBJECTIVES', 'What you will be able to do'], ['LESSON · PART 2', 'Home dialysis']].forEach(function (s, j) { var Y = 190 + j * 420 + off;
      txt(s[0], R + 40, Y, 13, TEAL, 800); txt(s[1], R + 40, Y + 36, 28, NAVY, 800); bars(R + 40, Y + 76, 760, 6, '#e2e8f0', 22); box(R + 40, Y + 220, 360, 120, 12, '#f8fafc', '#e2e8f0'); box(R + 420, Y + 220, 380, 120, 12, '#f8fafc', '#e2e8f0'); });
    x.restore();
    tap(lt, ts + .1, pos[0][0], pos[0][1]);
    // search panel
    popIn(lt, ts + .5, R + 435, 330, function () { box(R + 150, 170, 570, 340, 18, '#fff', '#cbd5e1', 2); x.save(); x.shadowColor = 'rgba(0,0,0,.12)'; x.restore();
      box(R + 176, 194, 518, 48, 24, '#f1f5f9', TEAL, 2); ic('search', R + 204, 218, .5, TEAL);
      var q = 'hyperkalemia', n = Math.max(0, Math.min(q.length, Math.floor((lt - ts - .9) * 9))); txt(q.slice(0, n) + (n < q.length && (T * 2 % 1) < .5 ? '|' : ''), R + 226, 218, 18, INK, 700);
      [['Module', 'Recognizing high potassium', 'Nephrology Nursing'], ['Emergency card', 'Hyperkalemia on dialysis', 'Emergency Readiness'], ['Module', 'Lab values the technician sees', 'Hemodialysis Technician']].forEach(function (r, i) {
        fade(lt, ts + 2.4 + i * .3, function () { var Y = 262 + i * 76; box(R + 176, Y, 518, 64, 12, '#f8fafc', '#e2e8f0'); chip(R + 190, Y + 10, r[0], 'rgba(26,107,114,.12)', TEAL, 12, 22); txt(r[1], R + 190, Y + 46, 17, NAVY, 800); txt(r[2], R + 680, Y + 21, 13, GRAY, 700, 'right'); }); }); });
  },
  /* 3b · Focus mode */
  function focusmode(lt, T) {
    var tf = tw('tap Focus'), tb = tw('a slim bar'), ts = tw('Make the text larger'), tsf = tw('switch to a serif'), td = tw('dim everything'), tx = tw('Tap X');
    var on1 = ease(fadeIn(lt, tf + .5, .7)), off = ease(fadeIn(lt, tx + .6, .6)), f = on1 * (1 - off);
    screen(R + 10, 60, 850, 520, 'Module 3 · Treatment options');
    // normal page chrome: section pills + hero picture (fade out in Focus)
    x.save(); x.globalAlpha = 1 - f;
    box(R + 12, 96, 846, 50, 0, '#f1f5f9');
    var px = R + 30; ['Search', 'Objectives', 'Big picture', 'Case', 'Part 1', 'Part 2'].forEach(function (p) { x.font = '700 14px ' + F; var w = x.measureText(p).width + 26; box(px, 106, w, 30, 15, '#fff', '#cbd5e1', 1.5); txt(p, px + w / 2, 121, 14, NAVY, 700, 'center'); px += w + 8; });
    x.font = '700 14px ' + F; var fw = x.measureText('Focus').width + 46; box(R + 838 - fw, 106, fw, 30, 15, on(lt, tf + .2) ? TEAL : '#fff', TEAL, 2);
    ic('focus', R + 838 - fw + 18, 121, .42, on(lt, tf + .2) ? '#fff' : TEAL); txt('Focus', R + 838 - fw + 32, 121, 14, on(lt, tf + .2) ? '#fff' : TEAL, 800);
    box(R + 600, 170, 230, 150, 12, '#e6f4f2'); bean(R + 680, 245, .45, TEAL); bean(R + 750, 245, -.45, TEAL);
    x.restore();
    tap(lt, tf + .1, R + 838 - fw / 2, 121);
    // the text column: wide → narrow and centered in Focus; size and serif follow the settings
    var big = ease(fadeIn(lt, ts + .4, .5)) * (1 - off), serif = on(lt, tsf + .3) && !on(lt, tx + .6), dim = ease(fadeIn(lt, td + .5, .5)) * (1 - off);
    var colX = R + 40 + f * 100, colW = 540 - f * 0 + (1 - f) * 0, sz = 17 + big * 3, lh = 30 + big * 4, fam = serif ? 'Georgia, "Times New Roman", serif' : F;
    var top = 170 + f * 10;
    txt('Home dialysis', colX, top - 10 + (1 - f) * 0, 26 + big * 2, NAVY, 800);
    var paras = [['Peritoneal dialysis can be done at home,', 'often overnight, while the patient sleeps.'],
                 ['The lining of the abdomen works as the', 'filter, and fluid is changed through a soft tube.'],
                 ['Patients learn each step with the home', 'dialysis nurse before they go home.']];
    var y = top + 34;
    paras.forEach(function (p, i) { var a = i === 1 ? 1 : 1 - .68 * dim; x.save(); x.globalAlpha = a;
      if (i === 1 && dim > 0) box(colX - 12, y - 18, 560, lh * 2 + 6, 8, 'rgba(26,107,114,' + (.07 * dim) + ')');
      p.forEach(function (l, j) { x.font = '500 ' + sz + 'px ' + fam; x.fillStyle = INK; x.textAlign = 'left'; x.textBaseline = 'middle'; x.fillText(l, colX, y + j * lh); });
      x.restore(); y += lh * 2 + 18; });
    // slim Focus bar
    if (f > 0) { x.save(); x.globalAlpha = f; box(R + 12, 94, 846, 52, 0, '#0f2a44');
      txt('Module 3 · Treatment options', R + 34, 112, 13, 'rgba(255,255,255,.7)', 700); txt('Home dialysis', R + 34, 132, 16, '#fff', 800);
      var pr = Math.min(.62, .2 + Math.max(0, lt - tb) * .04); box(R + 12, 143, 846, 3, 0, 'rgba(255,255,255,.15)'); box(R + 12, 143, 846 * pr, 3, 0, '#f59e0b');
      txt(Math.max(3, Math.round(9 - pr * 8)) + ' min left', R + 700, 121, 14, '#fde68a', 800, 'right');
      box(R + 730, 104, 60, 34, 17, 'rgba(255,255,255,.14)'); txt('Aa', R + 760, 121, 15, '#fff', 800, 'center');
      box(R + 802, 104, 34, 34, 17, 'rgba(255,255,255,.14)'); ic('close', R + 819, 121, .42, '#fff');
      x.restore(); }
    // settings panel
    var sp = ease(fadeIn(lt, ts - .1, .4)) * (1 - ease(fadeIn(lt, tx - .2, .3)));
    tap(lt, ts - .3, R + 760, 121);
    if (sp > 0) { x.save(); x.globalAlpha = sp; var X = R + 586, Y = 158; box(X, Y, 262, 214, 14, '#fff', '#cbd5e1', 2);
      txt('Reading settings', X + 18, Y + 26, 15, NAVY, 800);
      txt('Text size', X + 18, Y + 60, 13, GRAY, 700); ['A−', 'A', 'A+'].forEach(function (a, i) { var act = (i === 2 && big > .5) || (i === 1 && big <= .5); box(X + 100 + i * 52, Y + 46, 46, 28, 14, act ? TEAL : '#f1f5f9', act ? TEAL : '#cbd5e1'); txt(a, X + 123 + i * 52, Y + 60, 14, act ? '#fff' : NAVY, 800, 'center'); });
      txt('Font', X + 18, Y + 104, 13, GRAY, 700); [['Sans', !serif], ['Serif', serif]].forEach(function (a, i) { box(X + 100 + i * 76, Y + 90, 70, 28, 14, a[1] ? TEAL : '#f1f5f9', a[1] ? TEAL : '#cbd5e1'); txt(a[0], X + 135 + i * 76, Y + 104, 14, a[1] ? '#fff' : NAVY, 800, 'center'); });
      txt('Paragraph focus', X + 18, Y + 148, 13, GRAY, 700); box(X + 190, Y + 134, 52, 28, 14, dim > .5 ? TEAL : '#cbd5e1'); x.beginPath(); x.arc(X + (dim > .5 ? 228 : 204), Y + 148, 11, 0, Math.PI * 2); x.fillStyle = '#fff'; x.fill();
      txt('Theme follows the site button', X + 18, Y + 188, 12.5, GRAY, 600);
      x.restore(); tap(lt, ts + .3, R + 790, 218); tap(lt, tsf + .2, R + 797, 262); tap(lt, td + .3, R + 802, 306); }
    tap(lt, tx + .3, R + 819, 121);
  },
  /* 4 · Listen */
  function listen(lt, T) {
    screen(R + 10, 60, 850, 520, 'Module 3 · Treatment options');
    txt('Treatment options', R + 40, 122, 32, NAVY, 800); txt('Living with kidney failure', R + 40, 158, 18, GRAY, 700);
    var tl = tw('tap Listen');
    var btn = 1 + 0.06 * Math.max(0, Math.sin((lt - tl) * 9)) * (lt > tl && lt < tl + 1.2 ? 1 : 0);
    x.save(); x.translate(R + 150, 204); x.scale(btn, btn); box(-110, -20, 220, 40, 20, TEAL); ic('headphones', -84, 0, .45, '#fff'); txt('Listen to this module', -62, 0, 15, '#fff', 800); x.restore();
    box(R + 280, 184, 180, 40, 20, '#fff', '#cbd5e1', 1.5); txt('Figure slideshow', R + 370, 204, 15, NAVY, 700, 'center');
    tap(lt, tl + .1, R + 150, 204);
    // paragraph with a moving sentence highlight
    var sentences = [[R + 40, 250, 780], [R + 40, 282, 520], [R + 580, 282, 240], [R + 40, 314, 700], [R + 40, 346, 460]];
    var lu = tw('lights up'), k = on(lt, tl + .6) ? Math.min(4, Math.floor((lt - tl - .6) / 1.6)) : -1;
    sentences.forEach(function (s, i) { if (i === k) box(s[0] - 6, s[1] - 13, s[2] + 12, 26, 6, 'rgba(250,204,21,.45)'); box(s[0], s[1] - 4, s[2], 9, 4.5, i === k ? '#a16207' : '#cbd5e1'); });
    // player bar
    var pb = ease(fadeIn(lt, tl + .5, .5)); if (pb > 0) { var Y = 600 - pb * 100;
      x.save(); rr(R + 12, 380, 846, 198, 0); x.clip(); box(R + 30, Y, 810, 74, 16, '#0f2a44');
      var playing = on(lt, tl + .6);
      [['prev', R + 80], [playing ? 'pause' : 'play', R + 140], ['next', R + 200]].forEach(function (b, i) { x.beginPath(); x.arc(b[1], Y + 37, 23, 0, Math.PI * 2); x.fillStyle = i === 1 ? '#ffffff' : 'rgba(255,255,255,.14)'; x.fill(); ic(b[0], b[1], Y + 37, .72, i === 1 ? '#0f2a44' : '#fff'); });
      box(R + 250, Y + 20, 70, 34, 17, 'rgba(255,255,255,.14)'); txt(on(lt, tw('change the speed') + .4) ? '1.25×' : '1.0×', R + 285, Y + 37, 15, '#fff', 800, 'center');
      box(R + 336, Y + 20, 210, 34, 17, 'rgba(255,255,255,.14)'); txt('Natural voice · Lessac', R + 441, Y + 37, 14, '#fff', 700, 'center');
      txt('Section 2 of 9', R + 820, Y + 37, 14, 'rgba(255,255,255,.75)', 700, 'right'); x.restore();
      var cs = [['skip a section', R + 200, 'Skip'], ['change the speed', R + 285, 'Speed'], ['choose the voice', R + 441, 'Voice']], tend = tw('Figures');
      cs.forEach(function (c) { var t0 = tw(c[0]); if (lt > t0 && lt < tend) { var a = Math.min(1, (lt - t0) * 4, (tend - lt) * 4); x.save(); x.globalAlpha = a;
        x.font = '800 14px ' + F; var cw = x.measureText(c[2]).width + 24; box(c[1] - cw / 2, Y - 46, cw, 32, 10, ORANGE); txt(c[2], c[1], Y - 30, 14, '#fff', 800, 'center'); x.fillStyle = ORANGE; x.beginPath(); x.moveTo(c[1] - 8, Y - 14); x.lineTo(c[1] + 8, Y - 14); x.lineTo(c[1], Y - 4); x.fill(); x.restore(); tap(lt, t0 + .2, c[1], Y + 37); } }); }
    // a figure opens while its description is read
    var tf = tw('Figures');
    popIn(lt, tf, R + 435, 300, function () { box(R + 10, 60, 850, 520, 16, 'rgba(10,16,28,.88)');
      box(R + 200, 100, 470, 300, 14, '#e6f4f2'); bean(R + 360, 255, 1, TEAL); bean(R + 510, 255, -1, TEAL); x.save(); x.strokeStyle = '#7c2d12'; x.lineWidth = 5; x.beginPath(); x.moveTo(R + 385, 262); x.quadraticCurveTo(R + 410, 330, R + 435, 372); x.moveTo(R + 485, 262); x.quadraticCurveTo(R + 460, 330, R + 435, 372); x.stroke(); x.restore(); box(R + 410, 366, 50, 26, 12, '#fde68a', '#b45309', 2);
      txt('Figure 2', R + 435, 128, 15, NAVY, 800, 'center');
      wrapTxt('A plain-language description is read aloud while the figure is on screen.', R + 200, 432, 470, 17, '#fff', 700, 26); });
  },
  /* 5 · highlights, notes, bookmarks, the orange pen */
  function notes(lt, T) {
    screen(R + 10, 60, 850, 520, 'Module 3 · Treatment options');
    var tr = tw('Tap the ribbon');
    txt('Home dialysis', R + 40, 120, 28, NAVY, 800); ic(on(lt, tr + .2) ? 'ribbon' : 'ribbonO', R + 270, 118, .6, on(lt, tr + .2) ? ORANGE : '#94a3b8'); tap(lt, tr, R + 270, 118);
    var lines = ['Peritoneal dialysis can be done at home, often overnight,', 'using the lining of the abdomen as the filter. Patients', 'learn the steps with the home dialysis nurse before they', 'go home, and the unit stays their point of contact.'];
    lines.forEach(function (l, i) { txt(l, R + 40, 172 + i * 34, 19, INK, 600); });
    // selection sweeps across line 2, then turns yellow
    var ts = tw('select the text'), sw = ease(fadeIn(lt, ts, .7)); x.font = '600 19px ' + F; var lw = x.measureText(lines[1]).width;
    if (sw > 0) { x.save(); x.globalCompositeOperation = 'multiply'; box(R + 38, 190, lw * sw + 4, 30, 4, on(lt, tw('pick a highlight') + .5) ? 'rgba(250,204,21,.6)' : 'rgba(59,130,246,.28)'); x.restore(); }
    // the highlight toolbar
    popIn(lt, ts + .8, R + 260, 250, function () { box(R + 120, 232, 330, 48, 24, '#0f2a44'); ['#facc15', '#4ade80', '#60a5fa', '#f472b6'].forEach(function (c, i) { x.beginPath(); x.arc(R + 150 + i * 42, 256, 13, 0, Math.PI * 2); x.fillStyle = c; x.fill(); });
      box(R + 326, 240, 110, 32, 16, 'rgba(255,255,255,.16)'); ic('pen', R + 346, 256, .4, '#fff'); txt('Note', R + 362, 256, 15, '#fff', 800); });
    tap(lt, tw('pick a highlight') + .4, R + 150, 256); tap(lt, tw('Note to write'), R + 380, 256);
    popIn(lt, tw('Note to write') + .5, R + 690, 360, function () { box(R + 540, 300, 300, 120, 14, '#fff7ed', '#fdba74', 2); txt('My note', R + 558, 326, 14, ORANGE, 800);
      wrapTxt('Ask the PD nurse which patients start training this month.', R + 558, 356, 266, 16, INK, 600, 24); });
    // the orange pen and its drawer
    var tp = tw('The orange pen');
    var pulse = lt > tp && lt < tp + 1.5 ? 1 + .1 * Math.sin((lt - tp) * 12) : 1;
    x.save(); x.translate(R + 60, 528); x.scale(pulse, pulse); x.beginPath(); x.arc(0, 0, 28, 0, Math.PI * 2); x.fillStyle = ORANGE; x.fill(); ic('pen', 0, 0, .6, '#fff'); x.restore();
    tap(lt, tp + .6, R + 60, 528);
    var dr = ease(fadeIn(lt, tp + .9, .5)); if (dr > 0) { x.save(); rr(R + 12, 94, 846, 484, 0); x.clip(); var X = R + 860 - dr * 380;
      box(X, 94, 380, 484, 0, '#fff', '#e2e8f0', 2); txt('My notes & bookmarks', X + 24, 128, 20, NAVY, 800);
      [['ribbon', ORANGE, 'Bookmark · Home dialysis'], ['hl', '#facc15', 'Highlight · “using the lining of…”'], ['pen', ORANGE, 'Note · Ask the PD nurse…']].forEach(function (r, i) { var Y = 160 + i * 64;
        box(X + 20, Y, 340, 52, 10, '#f8fafc', '#e2e8f0'); if (r[0] === 'hl') box(X + 34, Y + 16, 20, 20, 5, r[1]); else ic(r[0], X + 44, Y + 26, .45, r[1]); txt(r[2], X + 68, Y + 26, 15, INK, 700); });
      ['Export', 'Print', 'Back up'].forEach(function (b, i) { var bx2 = X + 20 + i * 116; popIn(lt, tw('ready to export') + i * .35, bx2 + 52, 400, function () { box(bx2, 380, 104, 40, 20, i === 0 ? TEAL : '#fff', TEAL, 2); txt(b, bx2 + 52, 400, 15, i === 0 ? '#fff' : TEAL, 800, 'center'); }); });
      x.restore(); }
  },
  /* 6 · glossary lookup */
  function glossary(lt, T) {
    screen(R + 10, 60, 850, 520, 'Module 5 · Machine setup');
    txt('Before the session starts', R + 40, 122, 26, NAVY, 800);
    var a = 'Set the ', b = 'ultrafiltration', c = ' rate the nephrologist ordered,';
    x.font = '600 21px ' + F; var wa = x.measureText(a).width, wb = x.measureText(b).width;
    var lit = ease(fadeIn(lt, tw('dotted underline'), .4));
    if (lit > 0) { x.save(); x.globalAlpha = lit; box(R + 36 + wa, 158, wb + 8, 32, 6, 'rgba(26,107,114,.12)'); x.restore(); }
    txt(a, R + 40, 174, 21, INK, 600); txt(b, R + 40 + wa, 174, 21, lit > .5 ? TEAL : INK, lit > .5 ? 700 : 600); txt(c, R + 40 + wa + wb, 174, 21, INK, 600);
    dotted(R + 40 + wa, 190, wb, TEAL);
    txt('and check it against the order before you start.', R + 40, 212, 21, INK, 600); bars(R + 40, 252, 760, 4, '#e2e8f0', 22);
    var tt = tw('Tap it'); tap(lt, tt, R + 40 + wa + wb / 2, 174);
    popIn(lt, tt + .4, R + 260, 320, function () { box(R + 60, 240, 440, 190, 16, '#fff', TEAL, 2.5);
      txt('Ultrafiltration (UF)', R + 84, 274, 20, NAVY, 800); wrapTxt('Removing extra fluid from the blood through the dialyzer membrane.', R + 84, 310, 390, 17, INK, 600, 26);
      box(R + 84, 368, 170, 40, 20, TEAL); txt('See in glossary', R + 169, 388, 15, '#fff', 800, 'center'); });
    var tg = tw('See in glossary'); tap(lt, tg + .2, R + 169, 388);
    var dr = ease(fadeIn(lt, tg + .6, .5)); if (dr > 0) { x.save(); rr(R + 12, 94, 846, 484, 0); x.clip(); var X = R + 860 - dr * 340;
      box(X, 94, 340, 484, 0, '#fff', '#e2e8f0', 2); txt('Glossary & abbreviations', X + 22, 128, 18, NAVY, 800);
      [['TMP', 'Transmembrane pressure'], ['UF', 'Ultrafiltration'], ['UFR', 'Ultrafiltration rate'], ['Dialyzer', 'The artificial kidney'], ['Dry weight', 'Weight with no extra fluid']].forEach(function (g, i) { var Y = 160 + i * 64, me = i === 1;
        box(X + 18, Y, 304, 54, 10, me ? 'rgba(250,204,21,.35)' : '#f8fafc', me ? '#eab308' : '#e2e8f0', me ? 2 : 1); txt(g[0], X + 34, Y + 18, 15, NAVY, 800); txt(g[1], X + 34, Y + 39, 14, GRAY, 600); });
      x.restore(); }
  },
  /* 7 · an interactive case */
  function icase(lt, T) {
    var tc = tw('Choose your next step'), tr = tw('watch the bedside monitor'), tt = tw('Try another option');
    chip(R + 20, 62, 'INTERACTIVE CASE · FICTIONAL', 'rgba(185,28,28,.10)', RED, 14, 30);
    // monitor
    var X = R + 20, Y = 108, w = 380, h = 250, rec = ease(fadeIn(lt, tr + .3, 2.2));
    box(X, Y, w, h, 18, '#0b0f17', '#2b3444', 3);
    if (rec < .5) { box(X + 14, Y + 12, w - 28, 28, 8, '#c1121f'); txt('LOW BLOOD PRESSURE', X + w / 2, Y + 26, 14, '#fff', 800, 'center'); }
    box(X + 14, Y + 50, w - 28, 86, 8, '#0f1724'); trace(X + 14, Y + 50, w - 28, 86, T, function (t) { return ecgAt('s', t, 96 - rec * 12); }, '#5ee08a', 44);
    var sys = Math.round(84 + rec * 20), dia = Math.round(48 + rec * 14), hr = Math.round(96 - rec * 12);
    box(X + 14, Y + 146, 168, 92, 8, '#0f1724'); txt('HR', X + 26, Y + 164, 13, '#4ade80', 700); txt(String(hr), X + 26, Y + 206, 40, '#4ade80', 800);
    box(X + 192, Y + 146, 174, 92, 8, '#0f1724'); txt('NIBP', X + 204, Y + 164, 13, rec < .5 ? '#f87171' : '#e2e8f0', 700); txt(sys + '/' + dia, X + 204, Y + 206, 34, rec < .5 ? '#f87171' : '#e2e8f0', 800);
    // decision card
    box(R + 420, 100, 440, 120, 16, '#fff', '#dfe6f0', 2); txt('Decision 2 of 5', R + 442, 128, 14, GRAY, 800);
    wrapTxt('Mid-session, the blood pressure falls and the patient feels dizzy. What do you do first?', R + 442, 160, 396, 18, NAVY, 800, 26);
    var opts = [['Pause ultrafiltration and assess the patient', GREEN, 'Best choice'], ['Raise the ultrafiltration rate to stay on time', RED, 'Harmful']];
    opts.forEach(function (o, i) { var Y2 = 240 + i * 74, picked = i === 0 ? on(lt, tc + .4) : on(lt, tt + .7);
      box(R + 420, Y2, 440, 62, 14, picked ? (i ? '#fef2f2' : '#ecfdf5') : '#fff', picked ? o[1] : '#cbd5e1', picked ? 2.5 : 1.5);
      box(R + 436, Y2 + 17, 28, 28, 14, picked ? o[1] : '#fff', picked ? o[1] : '#94a3b8', 2); if (picked) check(R + 450, Y2 + 31, .8, '#fff');
      txt(o[0], R + 476, Y2 + 31, 16, INK, 700); });
    tap(lt, tc + .2, R + 450, 271);
    popIn(lt, tc + .9, R + 640, 420, function () { box(R + 420, 392, 440, 64, 14, '#ecfdf5', '#86efac', 2); txt('Best choice', R + 440, 412, 15, GREEN, 800);
      txt('Stopping fluid removal lets the blood volume recover.', R + 440, 436, 15, INK, 600); });
    popIn(lt, tt - .2, R + 560, 492, function () { box(R + 420, 472, 280, 40, 20, '#fff', NAVY, 2); txt('Try another option', R + 560, 492, 15, NAVY, 800, 'center'); });
    tap(lt, tt + .3, R + 560, 492); tap(lt, tt + .6, R + 450, 345);
    popIn(lt, tt + 1.1, R + 640, 420, function () { box(R + 420, 392, 440, 64, 14, '#fef2f2', '#fca5a5', 2); txt('Harmful', R + 440, 412, 15, RED, 800);
      txt('More fluid removal would drop the pressure further.', R + 440, 436, 15, INK, 600); });
  },
  /* 8 · preceptor sign-off */
  function preceptor(lt, T) {
    var th = tw('hand your phone'), ts = tw('Preceptor: start'), ti = tw('enter their initials'), tr = tw('rate each step');
    var mv = ease(fadeIn(lt, th, 1.1)), PX = R + 60 + mv * 300;
    // learner and preceptor
    person(R + 80, 470, TEAL, 2.2); txt('Learner', R + 80, 560, 15, TEAL, 800, 'center');
    person(R + 760, 470, PURPLE, 2.2); txt('Preceptor', R + 760, 560, 15, PURPLE, 800, 'center');
    phone(PX + 60, 70, 300, 420);
    var Xp = PX + 60;
    txt('Skills checklist', Xp + 20, 116, 20, NAVY, 800);
    box(Xp + 20, 136, 260, 38, 19, on(lt, ts + .4) ? PURPLE : '#fff', PURPLE, 2); txt(on(lt, ts + .4) ? 'Preceptor mode' : 'Preceptor: start sign-off', Xp + 150, 155, 14, on(lt, ts + .4) ? '#fff' : PURPLE, 800, 'center');
    tap(lt, ts + .1, Xp + 150, 155);
    fade(lt, ti, function () { box(Xp + 20, 186, 120, 36, 8, '#f8fafc', '#cbd5e1'); var s = 'JM'.slice(0, Math.max(0, Math.min(2, Math.floor((lt - ti) * 3)))); txt('Initials ' + s, Xp + 32, 204, 14, INK, 700);
      box(Xp + 148, 186, 132, 36, 8, '#f8fafc', '#cbd5e1'); txt('Nov 29, 2026', Xp + 160, 204, 14, INK, 700); });
    ['Hand hygiene before contact', 'Check the dialysis order', 'Test the alarms', 'Prime the lines'].forEach(function (s, i) { var Y = 236 + i * 60, ok = on(lt, ti + 1.1 + i * .35);
      box(Xp + 20, Y, 260, 50, 10, ok ? '#ecfdf5' : '#f8fafc', ok ? '#86efac' : '#e2e8f0', 1.5); txt(s, Xp + 32, Y + 17, 13, INK, 700);
      if (ok) { txt('Satisfactory · JM · 11/29', Xp + 32, Y + 36, 12, GREEN, 800); check(Xp + 262, Y + 25, .7, GREEN); } else txt('Not rated', Xp + 32, Y + 36, 12, GRAY, 700);
      tap(lt, ti + 1.0 + i * .35, Xp + 230, Y + 25); });
  },
  /* 9 · self-assessment and review deck */
  function quiz(lt, T) {
    var tc = tw('tap Check answers'), te = tw('Eighty percent'), tr = tw('review deck'), tb = tw('comes back');
    card2(R + 10, 60, 440, 500); txt('Self-assessment', R + 34, 98, 24, NAVY, 800); txt('10 questions · pass mark 80%', R + 34, 128, 15, GRAY, 700);
    ['Question 1', 'Question 2', 'Question 3'].forEach(function (q, i) { var Y = 150 + i * 92; txt(q, R + 34, Y + 14, 15, NAVY, 800);
      for (var o = 0; o < 3; o++) { var sel = o === (i + 1) % 3 && on(lt, .6 + i * .6 + .25); x.beginPath(); x.arc(R + 46, Y + 40 + o * 18, 6, 0, Math.PI * 2); x.strokeStyle = sel ? TEAL : '#94a3b8'; x.lineWidth = 2; x.stroke(); if (sel) { x.beginPath(); x.arc(R + 46, Y + 40 + o * 18, 3, 0, Math.PI * 2); x.fillStyle = TEAL; x.fill(); }
        box(R + 60, Y + 36 + o * 18, 220 - o * 40, 8, 4, '#e2e8f0'); }
      tap(lt, .6 + i * .6, R + 46, Y + 40 + ((i + 1) % 3) * 18); });
    box(R + 34, 440, 180, 44, 22, TEAL); txt('Check answers', R + 124, 462, 16, '#fff', 800, 'center'); tap(lt, tc + .2, R + 124, 462);
    popIn(lt, te - .2, R + 340, 462, function () { box(R + 236, 436, 196, 52, 14, '#ecfdf5', '#86efac', 2); txt('9 / 10 · 90%', R + 334, 454, 16, GREEN, 800, 'center'); txt('Passed', R + 334, 476, 14, GREEN, 800, 'center'); });
    // review deck boxes
    fade(lt, tr - .3, function () { txt('Review deck', R + 480, 98, 24, NAVY, 800); txt('A missed question comes back after', R + 480, 128, 15, GRAY, 700);
      ['1 day', '3 days', '7 days', '14 days', '30 days'].forEach(function (b, i) { var X = R + 480 + i * 76; box(X, 300, 68, 110, 12, '#f8fafc', '#cbd5e1', 2); txt(b, X + 34, 426, 13, NAVY, 800, 'center');
        if (on(lt, tb + .2 + i * .45)) { x.save(); x.globalAlpha = .9; x.restore(); } }); });
    // the missed card flies from the quiz to box 1, then hops along
    var f = ease(fadeIn(lt, tr, .8)); if (f > 0) { var hops = Math.max(0, Math.min(4, (lt - tb - .2) / .45)), hi = Math.floor(hops), hf = ease(hops - hi);
      var bx0 = R + 480 + hi * 76 + 10, bx1 = R + 480 + Math.min(4, hi + 1) * 76 + 10, tx = f < 1 ? R + 300 + (R + 490 - (R + 300)) * f : bx0 + (bx1 - bx0) * hf, ty = f < 1 ? 280 - Math.sin(f * Math.PI) * 120 + (340 - 280) * f : 340 - Math.sin(hf * Math.PI) * 60;
      box(tx, ty, 48, 60, 8, '#fff', SKY, 2.5); txt('Q7', tx + 24, ty + 30, 15, SKY, 800, 'center'); }
    fade(lt, tb + 2.6, function () { box(R + 480, 460, 380, 48, 24, 'rgba(14,116,144,.10)'); txt('Shift drill: 5 questions, about 3 minutes', R + 670, 484, 15, SKY, 800, 'center'); });
  },
  /* 10 · the module bar and Continue */
  function pager(lt, T) {
    var tb = tw('the module bar'), tc = tw('Tap Continue');
    var slide = ease(fadeIn(lt, tc + .5, .7));
    x.save(); x.beginPath(); x.rect(R, 0, W - R, H); x.clip(); x.save(); x.translate(-slide * 900, 0);
    screen(R + 10, 60, 850, 500, 'Module 4 · Vascular access care');
    bars(R + 40, 120, 760, 5, '#e2e8f0', 22);
    fade(lt, tb - .3, function () { var X = R + 40, Y = 270, n = 12, gw = (770 - 11 * 6) / 12;
      for (var i = 0; i < n; i++) box(X + i * (gw + 6), Y, gw, 12, 6, i < 3 ? TEAL : i === 3 ? ORANGE : '#e2e8f0');
      txt('Module 4 of 12', X, Y + 40, 17, NAVY, 800); txt('8 modules to go', X + 770, Y + 40, 15, GRAY, 700, 'right');
      box(X, Y + 66, 770, 3, 1.5, NAVY);
      txt('‹ Previous', X, Y + 110, 16, GRAY, 700); txt('Module 3 · Treatment options', X, Y + 134, 14, GRAY, 600);
      txt('5', X + 560, Y + 128, 70, TEAL, 800, 'right');
      txt('Next', X + 578, Y + 100, 14, GRAY, 800); txt('Machine setup', X + 578, Y + 126, 20, NAVY, 800); txt('Continue', X + 578, Y + 156, 16, ORANGE, 800);
      if (on(lt, tc)) box(X + 578, Y + 168, 74, 3, 1.5, ORANGE); });
    tap(lt, tc + .1, R + 660, 432);
    x.restore();
    if (slide > 0) { x.save(); x.translate((1 - slide) * 900, 0); screen(R + 10, 60, 850, 500, 'Module 5 · Machine setup');
      txt('MODULE 5', R + 40, 130, 14, TEAL, 800); txt('Machine setup', R + 40, 170, 40, NAVY, 800); bars(R + 40, 230, 760, 8, '#e2e8f0', 24); x.restore(); }
    x.restore();
  },
  /* 11 · pick up where you left off */
  function resume(lt, T) {
    var tr = tw('Reopen it'), tp = tw('Pick up where'), tl2 = tw('On the landing page');
    screen(R + 10, 60, 410, 500, 'Module 4 · Vascular access care');
    bars(R + 36, 110, 350, 14, '#e2e8f0', 24);
    // scroll position marker
    box(R + 404, 100, 8, 440, 4, '#f1f5f9'); box(R + 404, 100 + 440 * .45, 8, 60, 4, TEAL);
    popIn(lt, tr + .3, R + 215, 330, function () { box(R + 36, 270, 360, 130, 16, '#fff', TEAL, 2.5); txt('Pick up where you left off', R + 58, 304, 18, NAVY, 800);
      txt('You were 45% through: Cannulation', R + 58, 334, 14, GRAY, 700); box(R + 58, 352, 150, 36, 18, TEAL); txt('Pick up', R + 133, 370, 15, '#fff', 800, 'center'); });
    tap(lt, tp + .8, R + 133, 370);
    fade(lt, tl2 - .3, function () { screen(R + 450, 60, 410, 500, 'Renal Care Academy'); txt('Renal Care Academy', R + 476, 126, 24, NAVY, 800); bars(R + 476, 160, 340, 3, '#e2e8f0', 22);
      popIn(lt, tl2 + .2, R + 655, 290, function () { box(R + 476, 230, 360, 120, 16, '#fff7ed', '#fdba74', 2); txt('Continue', R + 498, 262, 15, ORANGE, 800);
        txt('Module 4 · Vascular access care', R + 498, 294, 17, NAVY, 800); txt('Hemodialysis Technician', R + 498, 322, 14, GRAY, 700); }); });
    tap(lt, tl2 + 1.3, R + 655, 290);
  },
  /* 12 · certificate */
  function cert(lt, T) {
    var tq = tw('Pass every module quiz'), tf = tw('the timed final'), tc = tw('certificate of completion'), tr = tw('QR code');
    card2(R + 10, 60, 330, 500); txt('Certificate checklist', R + 32, 96, 20, NAVY, 800);
    for (var i = 0; i < 12; i++) { var Y = 120 + i * 28, ok = on(lt, tq + .2 + i * .12); txt('Module ' + (i + 1) + ' quiz', R + 64, Y + 12, 14, INK, 700); x.beginPath(); x.arc(R + 44, Y + 12, 10, 0, Math.PI * 2); x.fillStyle = ok ? GREEN : '#e2e8f0'; x.fill(); if (ok) check(R + 44, Y + 12, .55, '#fff'); }
    fade(lt, tf, function () { box(R + 30, 470, 290, 64, 14, '#fff7ed', '#fdba74', 2); ic('clock', R + 64, 502, .7, ORANGE); txt('Final examination', R + 96, 492, 16, NAVY, 800); txt(on(lt, tf + 1.6) ? 'Passed · 36/40' : 'Timed · 1 minute a question', R + 96, 514, 13, on(lt, tf + 1.6) ? GREEN : GRAY, 800); });
    popIn(lt, tc, R + 610, 300, function () { box(R + 370, 90, 490, 340, 10, '#fffdf7', GOLD, 3); box(R + 382, 102, 466, 316, 6, null, 'rgba(184,134,11,.45)', 1.5);
      txt('CERTIFICATE OF COMPLETION', R + 615, 140, 18, GOLD, 800, 'center'); txt('Your name here', R + 615, 196, 30, NAVY, 800, 'center');
      txt('Hemodialysis Technician · 12 modules', R + 615, 236, 15, GRAY, 700, 'center'); box(R + 470, 262, 290, 2, 1, 'rgba(184,134,11,.5)');
      x.beginPath(); x.arc(R + 450, 350, 38, 0, Math.PI * 2); x.fillStyle = GOLD; x.fill(); check(R + 450, 350, 1.4, '#fff');
      // QR
      var qx = R + 730, qy = 304; box(qx, qy, 92, 92, 4, '#fff', '#334155', 1.5); for (var a = 0; a < 9; a++) for (var b = 0; b < 9; b++) if (((a * 7 + b * 13 + a * b) % 5) < 2 || (a < 3 && b < 3) || (a > 5 && b < 3) || (a < 3 && b > 5)) { x.fillStyle = '#1e293b'; x.fillRect(qx + 6 + a * 9, qy + 6 + b * 9, 8, 8); } });
    // confetti
    if (lt > tc && lt < tc + 3) for (var k = 0; k < 40; k++) { var u = (lt - tc) / 3, cx2 = R + 615 + Math.sin(k * 12.9) * 260 * u, cy2 = 90 + (k % 7) * 8 + u * 420 * (0.6 + (k % 5) * .1);
      x.save(); x.globalAlpha = 1 - u; x.fillStyle = ['#b8860b', '#1a6b72', '#b91c1c', '#6b46c1'][k % 4]; x.translate(cx2, cy2); x.rotate(k + u * 6); x.fillRect(-5, -2, 10, 4); x.restore(); }
    popIn(lt, tr + .8, R + 745, 480, function () { box(R + 640, 452, 210, 58, 14, '#ecfdf5', '#86efac', 2); check(R + 670, 481, .9, GREEN); txt('Verified online', R + 692, 481, 16, GREEN, 800); });
  },
  /* 13 · Schola and privacy */
  function schola(lt, T) {
    var to = tw('open the Schola tab'), ti = tw('Install the app'), tsv = tw('save one track'), te = tw('Everything stays');
    screen(R + 10, 60, 850, 500, 'Renal Care Academy');
    txt('Renal Care Academy', R + 110, 126, 26, NAVY, 800); bars(R + 110, 160, 600, 3, '#e2e8f0', 22);
    // the left-edge tab
    var dr = ease(fadeIn(lt, to + .6, .5));
    x.save(); rr(R + 12, 94, 846, 464, 0); x.clip();
    var DX = R + 12 - 400 + dr * 400;
    box(DX, 94, 400, 464, 0, '#fff', '#e2e8f0', 2);
    x.save(); x.translate(DX + 400 + 18, 250); x.rotate(-Math.PI / 2); box(-60, -18, 120, 36, 10, NAVY); txt('Schola', 0, 0, 16, '#fff', 800, 'center'); x.restore();
    if (dr > 0) { txt('Schola', DX + 24, 130, 26, NAVY, 800); txt('The Academy as an app', DX + 24, 160, 15, GRAY, 700);
      box(DX + 24, 182, 160, 40, 20, NAVY); txt('Install', DX + 104, 202, 16, '#fff', 800, 'center');
      ['Hemodialysis Technician', 'Nephrology Nursing', 'Water Treatment'].forEach(function (t, i) { var Y = 244 + i * 70;
        box(DX + 24, Y, 352, 58, 12, '#f8fafc', '#e2e8f0'); txt(t, DX + 40, Y + 20, 15, NAVY, 800);
        if (i === 0) { var p = Math.max(0, Math.min(1, (lt - tsv - .4) / 2.4)); box(DX + 40, Y + 36, 220, 8, 4, '#e2e8f0'); if (p > 0) box(DX + 40, Y + 36, 220 * p, 8, 4, TEAL);
          if (p >= 1) { check(DX + 344, Y + 29, .8, GREEN); txt('Saved', DX + 322, Y + 29, 13, GREEN, 800, 'right'); } else { box(DX + 284, Y + 15, 76, 28, 14, '#fff', TEAL, 2); txt(p > 0 ? Math.round(p * 100) + '%' : 'Save', DX + 322, Y + 29, 13, TEAL, 800, 'center'); } }
        else { box(DX + 284, Y + 15, 76, 28, 14, '#fff', TEAL, 2); txt('Save', DX + 322, Y + 29, 13, TEAL, 800, 'center'); } });
      box(DX + 24, 462, 352, 44, 22, TEAL); txt('Download all', DX + 200, 484, 16, '#fff', 800, 'center'); }
    x.restore();
    tap(lt, to + .2, R + 30, 250); tap(lt, ti + .1, R + 116, 202); tap(lt, tsv + .2, R + 334, 273);
    // privacy badges
    [['device', 'On your device'], ['noperson', 'No account'], ['lock', 'Nothing sent']].forEach(function (b, i) {
      popIn(lt, te + i * .5, R + 560 + i * 0, 260 + i * 92, function () { var Y = 220 + i * 92; box(R + 470, Y, 360, 76, 16, '#fff', '#dfe6f0', 2); ic(b[0], R + 512, Y + 38, .8, i === 1 ? NAVY : GREEN); txt(b[1], R + 550, Y + 38, 22, NAVY, 800); }); });
    fade(lt, te + 2.4, function () { txt('renalcarematters.com/academy', R + 650, 520, 18, TEAL, 800, 'center'); });
  },
  /* closing · thank you */
  function thanks(lt, T) {
    var a = pop(fadeIn(lt, .3, .8)); x.save(); x.globalAlpha = Math.min(1, a); x.translate(0, (1 - a) * 30);
    txt('Thank you', R + 430, 200, 92, NAVY, 800, 'center');
    txt('for learning with the Renal Care Academy', R + 430, 270, 28, TEAL, 800, 'center'); x.restore();
    var t2 = tw('Keep going');
    popIn(lt, tw('Every module you finish'), R + 430, 360, function () { box(R + 150, 320, 560, 76, 38, '#fff7ed', '#fdba74', 2);
      txt('Safer care · more confident teams', R + 430, 358, 22, ORANGE, 800, 'center'); });
    // a path of module steps lighting up, one at a time
    for (var i = 0; i < 8; i++) { var X = R + 150 + i * 80, on2 = lt > t2 + i * .25, Y = 460;
      if (i) { box(X - 58, Y - 3, 38, 6, 3, on2 ? TEAL : '#e2e8f0'); }
      x.beginPath(); x.arc(X, Y, 18, 0, Math.PI * 2); x.fillStyle = on2 ? TEAL : '#fff'; x.fill(); x.strokeStyle = on2 ? TEAL : '#cbd5e1'; x.lineWidth = 3; x.stroke();
      if (on2) check(X, Y, .9, '#fff'); }
    popIn(lt, tw('You can do this'), R + 430, 540, function () { box(R + 255, 516, 350, 50, 25, NAVY); txt('You can do this', R + 430, 541, 22, '#fff', 800, 'center'); });
    if (lt > tw('You can do this')) for (var k = 0; k < 46; k++) { var u = Math.min(1, (lt - tw('You can do this')) / 3.2), cx2 = R + 430 + Math.sin(k * 12.9) * 330 * u, cy2 = 120 + (k % 7) * 10 + u * 440 * (0.6 + (k % 5) * .1);
      x.save(); x.globalAlpha = Math.max(0, 1 - u); x.fillStyle = ['#b8860b', '#1a6b72', '#ea580c', '#6b46c1'][k % 4]; x.translate(cx2, cy2); x.rotate(k + u * 6); x.fillRect(-5, -2, 10, 4); x.restore(); }
    fade(lt, SC.lead + SC.speech - .6, function () { txt('renalcarematters.com/academy', R + 430, 600, 18, TEAL, 800, 'center'); });
  }
];
function card2(X, Y, w, h) { box(X, Y, w, h, 16, '#fff', '#dfe6f0', 2); x.save(); rr(X, Y, w, h, 16); x.clip(); x.fillStyle = TEAL; x.fillRect(X, Y, w, 6); x.restore(); }
function person(X, Y, col, s) { x.save(); x.translate(X, Y); x.scale(s || 1, s || 1); x.fillStyle = col; x.beginPath(); x.arc(0, -18, 11, 0, Math.PI * 2); x.fill(); rr(-16, -4, 32, 30, 14); x.fill(); x.restore(); }
function bean(X, Y, d, col) { x.save(); x.translate(X, Y); x.scale(d, 1); x.fillStyle = '#c2410c'; x.strokeStyle = col; x.lineWidth = 4;
  x.beginPath(); x.moveTo(10, -70); x.bezierCurveTo(-60, -80, -70, 70, 5, 72); x.bezierCurveTo(40, 74, 50, 40, 30, 20); x.bezierCurveTo(18, 8, 18, -8, 30, -20); x.bezierCurveTo(50, -40, 45, -66, 10, -70); x.closePath(); x.fill(); x.stroke();
  x.fillStyle = 'rgba(255,255,255,.25)'; x.beginPath(); x.ellipse(-22, -10, 14, 34, 0, 0, Math.PI * 2); x.fill(); x.restore(); }
