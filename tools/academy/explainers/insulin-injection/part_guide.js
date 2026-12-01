/* ---------- the narrator: the cartoon guide in teal scrubs (Nov 30 2026, Dr. Rivero: "use the female talking head we used
   previously"), the same character as the study-tools, emergency-readiness and disaster-drills explainers (Lessac voice).
   Copied from ../study-tools/head.js; the Ryan-voiced avatar version is in git history. ---------- */
window.imgsReady = 2;   // render.py waits for imgsReady === 2 (the avatar version loaded two pictures)
function mouthOpen(frame) { return (TL.amp && TL.amp[frame]) || 0; }
function guide(T, amp, mode, lt) {
  var bx = 210, by = 620 + Math.sin(T * 2.2) * 3;     // feet line
  x.save();
  // shadow
  x.fillStyle = 'rgba(15,30,46,.12)'; x.beginPath(); x.ellipse(bx, 640, 120, 16, 0, 0, Math.PI * 2); x.fill();
  // body (scrubs)
  x.fillStyle = TEAL; rr(bx - 95, by - 250, 190, 250, 70); x.fill();
  x.fillStyle = '#15595f'; x.beginPath(); x.moveTo(bx - 34, by - 245); x.lineTo(bx, by - 200); x.lineTo(bx + 34, by - 245); x.closePath(); x.fill();   // V-neck
  // badge
  box(bx + 30, by - 185, 42, 26, 5, '#fff'); x.fillStyle = TEAL; x.fillRect(bx + 36, by - 177, 30, 4); x.fillRect(bx + 36, by - 169, 20, 4);
  // stethoscope
  x.strokeStyle = '#334155'; x.lineWidth = 6; x.lineCap = 'round'; x.beginPath(); x.moveTo(bx - 50, by - 238); x.quadraticCurveTo(bx - 60, by - 150, bx - 20, by - 140); x.stroke();
  x.fillStyle = '#94a3b8'; x.beginPath(); x.arc(bx - 16, by - 138, 10, 0, Math.PI * 2); x.fill();
  // arms
  var skin = '#c98a5b';
  x.strokeStyle = TEAL; x.lineWidth = 34;
  x.beginPath(); x.moveTo(bx - 80, by - 210); x.quadraticCurveTo(bx - 120, by - 120, bx - 95, by - 70); x.stroke();       // left arm down
  x.fillStyle = skin; x.beginPath(); x.arc(bx - 93, by - 62, 17, 0, Math.PI * 2); x.fill();
  var ang;   // right arm: wave in the intro, point toward the content otherwise
  if (mode === 'wave') ang = -0.95 + Math.sin(T * 7) * 0.22; else ang = -0.55 + Math.sin(T * 1.6) * 0.06;
  var sx = bx + 80, sy = by - 210, ex = sx + Math.cos(ang) * 70, ey = sy + Math.sin(ang) * 70 + 40, hx = ex + Math.cos(ang - 0.2) * 70, hy = ey + Math.sin(ang - 0.2) * 70;
  x.strokeStyle = TEAL; x.beginPath(); x.moveTo(sx, sy); x.lineTo(ex, ey); x.stroke();
  x.strokeStyle = skin; x.lineWidth = 26; x.beginPath(); x.moveTo(ex, ey); x.lineTo(hx, hy); x.stroke();
  x.fillStyle = skin; x.beginPath(); x.arc(hx, hy, 18, 0, Math.PI * 2); x.fill();
  // neck + head
  x.fillStyle = skin; x.fillRect(bx - 20, by - 280, 40, 40);
  var hy0 = by - 350 + Math.sin(T * 2.2 + .6) * 2, tilt = Math.sin(T * 1.3) * 0.04 + amp * 0.03;
  x.translate(bx, hy0); x.rotate(tilt);
  // hair back
  x.fillStyle = '#1f1611'; x.beginPath(); x.arc(0, -8, 86, Math.PI, 0); x.lineTo(86, 30); x.lineTo(-86, 30); x.closePath(); x.fill();
  x.beginPath(); x.arc(0, -96, 30, 0, Math.PI * 2); x.fill();   // bun
  // face
  x.fillStyle = skin; x.beginPath(); x.ellipse(0, 10, 76, 84, 0, 0, Math.PI * 2); x.fill();
  // ears
  x.beginPath(); x.ellipse(-76, 16, 12, 18, 0, 0, Math.PI * 2); x.ellipse(76, 16, 12, 18, 0, 0, Math.PI * 2); x.fill();
  // fringe
  x.fillStyle = '#1f1611'; x.beginPath(); x.moveTo(-78, -6); x.quadraticCurveTo(-60, -80, 10, -76); x.quadraticCurveTo(70, -72, 80, -6); x.quadraticCurveTo(40, -40, -10, -38); x.quadraticCurveTo(-50, -36, -78, -6); x.fill();
  // eyes (blink every ~3.7 s)
  var blink = ((T % 3.7) < 0.13) ? 0.12 : 1;
  x.fillStyle = '#1e1b18';
  [-30, 30].forEach(function (ex2) { x.beginPath(); x.ellipse(ex2, 8, 10, 13 * blink, 0, 0, Math.PI * 2); x.fill(); });
  x.fillStyle = '#fff'; if (blink > .5) [-27, 33].forEach(function (ex2) { x.beginPath(); x.arc(ex2, 3, 3.5, 0, Math.PI * 2); x.fill(); });
  // brows lift a little when speaking
  x.strokeStyle = '#1f1611'; x.lineWidth = 5; x.lineCap = 'round';
  [-1, 1].forEach(function (s) { x.beginPath(); x.moveTo(s * 18, -16 - amp * 4); x.quadraticCurveTo(s * 30, -24 - amp * 5, s * 44, -17 - amp * 4); x.stroke(); });
  // cheeks
  x.fillStyle = 'rgba(232,110,110,.35)'; x.beginPath(); x.ellipse(-46, 36, 13, 8, 0, 0, Math.PI * 2); x.ellipse(46, 36, 13, 8, 0, 0, Math.PI * 2); x.fill();
  // mouth: smile when quiet, opens with the voice
  var open = Math.min(1, amp * 1.25);
  if (open < 0.08) { x.strokeStyle = '#6b2b2b'; x.lineWidth = 5; x.beginPath(); x.arc(0, 40, 20, 0.2 * Math.PI, 0.8 * Math.PI); x.stroke(); }
  else {
    x.fillStyle = '#5a1f22'; x.beginPath(); x.ellipse(0, 50, 14 + open * 8, 4 + open * 15, 0, 0, Math.PI * 2); x.fill();
    x.fillStyle = '#e57373'; x.beginPath(); x.ellipse(0, 56 + open * 6, 9 + open * 4, 3 + open * 4, 0, 0, Math.PI); x.fill();
    x.fillStyle = '#fff'; x.fillRect(-10 - open * 4, 50 - (4 + open * 15) + 1, 20 + open * 8, 4);
  }
  x.restore();
}
