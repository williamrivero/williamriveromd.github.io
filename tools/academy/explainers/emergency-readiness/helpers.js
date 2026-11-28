/* ---------- Emergency Readiness orientation scenes ---------- */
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

function card2(X, Y, w, h) { box(X, Y, w, h, 16, '#fff', '#dfe6f0', 2); x.save(); rr(X, Y, w, h, 16); x.clip(); x.fillStyle = TEAL; x.fillRect(X, Y, w, 6); x.restore(); }
function person(X, Y, col, s) { x.save(); x.translate(X, Y); x.scale(s || 1, s || 1); x.fillStyle = col; x.beginPath(); x.arc(0, -18, 11, 0, Math.PI * 2); x.fill(); rr(-16, -4, 32, 30, 14); x.fill(); x.restore(); }
function bean(X, Y, d, col) { x.save(); x.translate(X, Y); x.scale(d, 1); x.fillStyle = '#c2410c'; x.strokeStyle = col; x.lineWidth = 4;
  x.beginPath(); x.moveTo(10, -70); x.bezierCurveTo(-60, -80, -70, 70, 5, 72); x.bezierCurveTo(40, 74, 50, 40, 30, 20); x.bezierCurveTo(18, 8, 18, -8, 30, -20); x.bezierCurveTo(50, -40, 45, -66, 10, -70); x.closePath(); x.fill(); x.stroke();
  x.fillStyle = 'rgba(255,255,255,.25)'; x.beginPath(); x.ellipse(-22, -10, 14, 34, 0, 0, Math.PI * 2); x.fill(); x.restore(); }
