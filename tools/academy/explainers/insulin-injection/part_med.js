/* ---------- Medicines-at-home drawing kit (Dec 1 2026): generic devices only, no brands, no doses.
   Shared by epo-injection/ and insulin-injection/ (keep the two copies identical). ---------- */
window.plates = 0; window.NIMG = 0;
var SLATE = '#475569', LINE = '#dfe6f0', SKIN = '#e9b48a', SKIN2 = '#d99a6c';
function hl(lt, a, b, X, Y, w, h, col) { var u = fadeIn(lt, a, .25) * (1 - fadeIn(lt, b, .3)); if (u <= 0) return;
  x.save(); x.globalAlpha = u; box(X - 6, Y - 6, w + 12, h + 12, 14, null, col || ORANGE, 4); x.restore(); }
function tag(X, Y, label, fg, bg, sz) { sz = sz || 13; x.font = '800 ' + sz + 'px ' + F; var w = x.measureText(label).width + 22;
  box(X, Y, w, sz + 14, (sz + 14) / 2, bg); txt(label, X + w / 2, Y + (sz + 14) / 2, sz, fg, 800, 'center'); return w; }
/* a step card: number + title, content area drawn by fn */
function panel(X, Y, w, h, n, title, col) { col = col || TEAL; box(X, Y, w, h, 20, '#fff', LINE, 2);
  x.save(); rr(X, Y, w, h, 20); x.clip(); x.fillStyle = col; x.fillRect(X, Y, w, 7); x.restore();
  if (n) { x.fillStyle = col; x.beginPath(); x.arc(X + 34, Y + 42, 17, 0, Math.PI * 2); x.fill(); txt(String(n), X + 34, Y + 43, 17, '#fff', 800, 'center'); }
  txt(title, X + (n ? 62 : 28), Y + 43, 22, NAVY, 800); }
/* rule line with a check or a cross */
function rule(X, Y, s, ok, lt, at, w) { fade(lt, at, function () { x.save(); x.fillStyle = ok ? '#dcfce7' : '#fee2e2'; x.beginPath(); x.arc(X + 14, Y, 14, 0, Math.PI * 2); x.fill();
  if (ok) check(X + 14, Y, 1, GREEN); else { x.strokeStyle = RED; x.lineWidth = 4; x.lineCap = 'round'; x.beginPath(); x.moveTo(X + 8, Y - 6); x.lineTo(X + 20, Y + 6); x.moveTo(X + 20, Y - 6); x.lineTo(X + 8, Y + 6); x.stroke(); }
  x.restore(); wrapTxt(s, X + 38, Y, w || 560, 18, INK, 650, 24); }); }

/* prefilled syringe, drawn horizontally from (X,Y) = needle tip, pointing left, then rotated by ang.
   pl = plunger travel 0..1 (1 = pushed in), guard = needle guard 0..1, cap = needle cap on */
function syringe(X, Y, ang, s, pl, guard, cap, liquid) {
  x.save(); x.translate(X, Y); x.rotate(ang || 0); x.scale(s || 1, s || 1);
  // needle
  x.strokeStyle = '#94a3b8'; x.lineWidth = 3; x.beginPath(); x.moveTo(0, 0); x.lineTo(46, 0); x.stroke();
  if (cap) box(-6, -8, 56, 16, 6, '#cbd5e1', '#94a3b8', 1.5);
  // hub
  box(44, -9, 16, 18, 4, '#e2e8f0', '#94a3b8', 1.5);
  // barrel
  var bx = 60, bw = 170; box(bx, -17, bw, 34, 8, 'rgba(226,240,247,.85)', '#94a3b8', 2);
  var fill = (1 - (pl || 0)) * (bw - 40); if (fill > 2) { x.fillStyle = liquid || 'rgba(186,230,253,.9)'; rr(bx + 6, -11, fill, 22, 5); x.fill(); }
  x.strokeStyle = '#94a3b8'; x.lineWidth = 1.5; for (var k = 1; k < 8; k++) { x.beginPath(); x.moveTo(bx + k * 18, -17); x.lineTo(bx + k * 18, -8); x.stroke(); }
  // plunger stopper + rod
  var px = bx + 6 + fill; box(px, -13, 12, 26, 3, '#334155');
  x.fillStyle = '#e2e8f0'; x.fillRect(px + 12, -5, bw + 60 - (px - bx) - 12, 10);
  box(bx + bw + 60 - 6 - (pl || 0) * 0, -20, 12, 40, 4, '#e2e8f0', '#94a3b8', 1.5);
  // finger flange
  box(bx + bw - 6, -30, 12, 60, 4, '#e2e8f0', '#94a3b8', 1.5);
  // needle guard sliding over the needle
  if (guard > 0) { x.globalAlpha = .9; box(60 - guard * 64, -12, 64, 24, 6, 'rgba(148,163,184,.55)', '#64748b', 1.5); x.globalAlpha = 1; }
  x.restore();
}
/* an insulin pen, needle tip at (X,Y) pointing left, rotated by ang. dial = number shown in the window */
function pen(X, Y, ang, s, dial, needle, cloudy, press) {
  x.save(); x.translate(X, Y); x.rotate(ang || 0); x.scale(s || 1, s || 1);
  if (needle) { x.strokeStyle = '#94a3b8'; x.lineWidth = 2.5; x.beginPath(); x.moveTo(0, 0); x.lineTo(22, 0); x.stroke(); box(20, -9, 16, 18, 4, '#e2e8f0', '#94a3b8', 1.5); }
  var o = needle ? 34 : 14;
  box(o, -20, 130, 40, 12, '#f1f5f9', '#94a3b8', 2);                       // cartridge holder
  box(o + 16, -11, 96, 22, 6, cloudy ? '#e5e7eb' : 'rgba(186,230,253,.85)', '#94a3b8', 1);   // window with insulin
  if (cloudy) { x.fillStyle = 'rgba(255,255,255,.7)'; for (var k = 0; k < 9; k++) { x.beginPath(); x.arc(o + 26 + k * 10, -2 + (k % 3) * 4, 3, 0, Math.PI * 2); x.fill(); } }
  box(o + 128, -23, 170, 46, 14, TEAL, DTEAL, 2);                          // body
  box(o + 190, -14, 48, 28, 6, '#fff', DTEAL, 2);                          // dose window
  txt(dial == null ? '0' : String(dial), o + 214, 1, 18, NAVY, 800, 'center');
  box(o + 298, -20, 34, 40, 8, '#0e4a50');                                 // dial
  for (var r = 0; r < 4; r++) { x.fillStyle = 'rgba(255,255,255,.25)'; x.fillRect(o + 304 + r * 7, -18, 3, 36); }
  box(o + 332 - (press || 0) * 10, -12, 26, 24, 8, '#155e63', DTEAL, 2);   // push button
  x.restore();
}
function vial(X, Y, s, cloudy, upside) {
  x.save(); x.translate(X, Y); x.scale(s || 1, s || 1); if (upside) x.rotate(Math.PI);
  box(-40, -50, 80, 110, 14, 'rgba(226,240,247,.9)', '#94a3b8', 2.5);
  x.fillStyle = cloudy ? '#e5e7eb' : 'rgba(186,230,253,.9)'; rr(-34, -10, 68, 64, 10); x.fill();
  box(-24, -68, 48, 20, 5, '#cbd5e1', '#94a3b8', 2); box(-30, -84, 60, 18, 6, '#94a3b8');
  box(-30, 8, 60, 30, 4, '#fff', '#cbd5e1', 1); x.fillStyle = TEAL; x.fillRect(-22, 16, 44, 5); x.fillRect(-22, 26, 30, 4);
  x.restore();
}
/* front-view body outline with numbered dots at sites (keys: abd, thigh, arm, butt) */
function bodyFront(X, Y, s, sites, lt, at) {
  x.save(); x.translate(X, Y); x.scale(s, s);
  x.fillStyle = '#f2dccb'; x.strokeStyle = '#c9a58a'; x.lineWidth = 3;
  x.beginPath(); x.arc(0, -210, 34, 0, Math.PI * 2); x.fill(); x.stroke();
  rr(-62, -170, 124, 190, 40); x.fill(); x.stroke();
  rr(-98, -160, 30, 160, 15); x.fill(); x.stroke(); rr(68, -160, 30, 160, 15); x.fill(); x.stroke();
  rr(-58, 12, 52, 210, 24); x.fill(); x.stroke(); rr(6, 12, 52, 210, 24); x.fill(); x.stroke();
  x.fillStyle = '#c9a58a'; x.beginPath(); x.arc(0, -30, 4, 0, Math.PI * 2); x.fill();     // navel
  x.restore();
  var P = { abd: [[-34, -40], [34, -40], [-30, -6], [30, -6]], thigh: [[-32, 90], [32, 90]], arm: [[-83, -110], [83, -110]], butt: [[-40, 30], [40, 30]] };
  var col = { abd: TEAL, thigh: '#7c3aed', arm: '#c2410c', butt: '#0e7490' };
  sites.forEach(function (k, i) { (P[k] || []).forEach(function (p) {
    popIn(lt, (at && at[i]) || 0, X + p[0] * s, Y + p[1] * s, function () { x.fillStyle = col[k]; x.globalAlpha *= .85; x.beginPath(); x.arc(X + p[0] * s, Y + p[1] * s, 13 * s + 4, 0, Math.PI * 2); x.fill(); }); }); });
}
/* skin cross-section with a needle entering at angle (deg from the surface) to depth u 0..1 */
function skinX(X, Y, w, ang, u, fold) {
  box(X, Y, w, 40, 0, '#f2c9a8'); box(X, Y + 40, w, 90, 0, '#fde68a'); box(X, Y + 130, w, 70, 0, '#e8a0a0');
  if (fold) { x.fillStyle = '#f2c9a8'; x.beginPath(); x.moveTo(X + w / 2 - 110, Y); x.quadraticCurveTo(X + w / 2, Y - 90, X + w / 2 + 110, Y); x.fill(); x.fillStyle = '#fde68a'; x.beginPath(); x.moveTo(X + w / 2 - 80, Y + 40); x.quadraticCurveTo(X + w / 2, Y - 50, X + w / 2 + 80, Y + 40); x.fill(); }
  txt('skin', X + 12, Y + 20, 13, '#7c4a2d', 700); txt('fat (under the skin)', X + 12, Y + 85, 13, '#854d0e', 700); txt('muscle', X + 12, Y + 165, 13, '#7f1d1d', 700);
  var a = ang * Math.PI / 180, L = 120, tx = X + w / 2, ty = Y + (fold ? -30 : 0) + 55 * u;
  x.save(); x.translate(tx, ty); x.rotate(-Math.PI / 2 - (Math.PI / 2 - a) * (ang < 90 ? 1 : 0));
  x.strokeStyle = '#64748b'; x.lineWidth = 3; x.beginPath(); x.moveTo(0, 0); x.lineTo(L * .45, 0); x.stroke(); box(L * .45, -12, L, 24, 6, '#e2e8f0', '#94a3b8', 2); x.restore();
}
function fridge(X, Y, s) { x.save(); x.translate(X, Y); x.scale(s || 1, s || 1);
  box(0, 0, 150, 240, 16, '#f8fafc', '#94a3b8', 3); x.strokeStyle = '#94a3b8'; x.lineWidth = 3; x.beginPath(); x.moveTo(0, 80); x.lineTo(150, 80); x.stroke();
  box(128, 24, 8, 40, 4, '#94a3b8'); box(128, 100, 8, 60, 4, '#94a3b8'); x.restore(); }
function thermo(X, Y, label, col) { col = col || SKY; box(X, Y, 150, 54, 27, '#fff', col, 2.5);
  x.fillStyle = col; rr(X + 18, Y + 12, 10, 28, 5); x.fill(); x.beginPath(); x.arc(X + 23, Y + 40, 8, 0, Math.PI * 2); x.fill(); txt(label, X + 88, Y + 28, 19, col, 800, 'center'); }
function carton(X, Y, w, h) { box(X, Y, w, h, 8, '#fff', '#94a3b8', 2.5); x.fillStyle = TEAL; x.fillRect(X, Y + 16, w, 10); bars(X + 16, Y + 44, w - 32, 3, '#cbd5e1'); }
function sharps(X, Y, s) { x.save(); x.translate(X, Y); x.scale(s || 1, s || 1);
  box(-60, -10, 120, 150, 18, '#f8fafc', '#475569', 3); box(-34, -34, 68, 28, 8, '#475569');
  box(-48, 40, 96, 34, 6, '#fde68a', '#b45309', 2); txt('SHARPS', 0, 57, 17, '#92400e', 800, 'center'); x.restore(); }
function bpMon(X, Y, val, ok) { box(X, Y, 220, 150, 18, '#fff', '#94a3b8', 2.5); box(X + 16, Y + 16, 188, 78, 10, '#ecfeff', '#94a3b8', 1.5);
  txt(val, X + 110, Y + 55, 32, ok === false ? RED : NAVY, 800, 'center'); box(X + 70, Y + 108, 80, 26, 13, TEAL); txt('START', X + 110, Y + 121, 12, '#fff', 800, 'center'); }
function clockFace(X, Y, r, u) { x.save(); x.fillStyle = '#fff'; x.strokeStyle = NAVY; x.lineWidth = 5; x.beginPath(); x.arc(X, Y, r, 0, Math.PI * 2); x.fill(); x.stroke();
  x.fillStyle = 'rgba(26,107,114,.18)'; x.beginPath(); x.moveTo(X, Y); x.arc(X, Y, r - 6, -Math.PI / 2, -Math.PI / 2 + Math.PI * u); x.closePath(); x.fill();
  x.strokeStyle = NAVY; x.beginPath(); x.moveTo(X, Y); x.lineTo(X + Math.cos(-Math.PI / 2 + Math.PI * u) * (r - 16), Y + Math.sin(-Math.PI / 2 + Math.PI * u) * (r - 16)); x.stroke(); x.restore(); }
function noSign(X, Y, r) { x.save(); x.strokeStyle = RED; x.lineWidth = 7; x.beginPath(); x.arc(X, Y, r, 0, Math.PI * 2); x.stroke(); x.beginPath(); x.moveTo(X - r * .7, Y - r * .7); x.lineTo(X + r * .7, Y + r * .7); x.stroke(); x.restore(); }
function drop(X, Y, s, col) { x.save(); x.translate(X, Y); x.scale(s, s); x.fillStyle = col || '#38bdf8'; x.beginPath(); x.moveTo(0, -14); x.bezierCurveTo(10, 0, 10, 10, 0, 12); x.bezierCurveTo(-10, 10, -10, 0, 0, -14); x.fill(); x.restore(); }
function hands(X, Y, T) { x.save(); x.fillStyle = SKIN; x.strokeStyle = SKIN2; x.lineWidth = 3;
  [-1, 1].forEach(function (d) { x.save(); x.translate(X + d * 30 + Math.sin(T * 8) * 6 * d, Y); x.rotate(d * .35); rr(-30, -60, 60, 110, 28); x.fill(); x.stroke(); x.restore(); });
  for (var k = 0; k < 7; k++) drop(X - 70 + k * 23, Y - 90 + ((T * 140 + k * 37) % 160), .9);
  x.fillStyle = 'rgba(255,255,255,.85)'; for (k = 0; k < 6; k++) { x.beginPath(); x.arc(X - 40 + k * 16, Y - 40 + Math.sin(T * 3 + k) * 20, 8, 0, Math.PI * 2); x.fill(); } x.restore(); }
function logSheet(X, Y, w, cols) { box(X, Y, w, 190, 12, '#fff', '#94a3b8', 2); var cw = w / cols.length;
  cols.forEach(function (c, i) { txt(c, X + i * cw + 12, Y + 24, 13, NAVY, 800); }); x.strokeStyle = '#e2e8f0'; x.lineWidth = 1.5;
  for (var r = 0; r < 4; r++) { x.beginPath(); x.moveTo(X + 8, Y + 48 + r * 34); x.lineTo(X + w - 8, Y + 48 + r * 34); x.stroke(); } }
function erSign(X, Y) { box(X, Y, 200, 70, 12, RED); txt('EMERGENCY', X + 100, Y + 36, 22, '#fff', 800, 'center'); }
