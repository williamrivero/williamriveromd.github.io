/* ---------- The narrator: a renal nutritionist-dietitian (Dec 13 2026, William: "use a different looking talking head
   (nutritionist)"). Deliberately unlike the teal-scrubs nurse (black bun) and the male guide: white coat over a coral
   blouse, shoulder-length wavy chestnut hair with a side part, round tortoiseshell glasses, gold studs, a green apple
   in one hand and a food-plate badge. Drawn in local units with the feet line at (0,0); guide(T, amp, mode, X, Y, s). ---------- */
var CORAL = '#e8775f', COAT = '#fbfcfd', COATS = '#dde4ec', HAIR = '#5b3423', HAIRH = '#7a4a31', SKIN2 = '#e2ab85', SKIND = '#cf946d';
function mouthOpen(frame) { return (TL.amp && TL.amp[frame]) || 0; }
function guide(T, amp, mode, X, Y, s) {
  x.save(); x.translate(X, Y + Math.sin(T * 2.1) * 2.5 * s); x.scale(s, s);
  x.fillStyle = 'rgba(15,30,46,.12)'; x.beginPath(); x.ellipse(0, 18, 125, 15, 0, 0, Math.PI * 2); x.fill();
  // hair behind the shoulders (long, wavy)
  var hy = -352 + Math.sin(T * 2.1 + .6) * 2, tilt = Math.sin(T * 1.25) * 0.035 + amp * 0.025;
  x.save(); x.translate(0, hy); x.rotate(tilt); x.fillStyle = HAIR;
  x.beginPath(); x.moveTo(-92, -10); x.bezierCurveTo(-112, 60, -96, 120, -116, 150); x.bezierCurveTo(-80, 168, -40, 150, -20, 130);
  x.lineTo(20, 130); x.bezierCurveTo(40, 150, 84, 168, 116, 150); x.bezierCurveTo(96, 120, 112, 60, 92, -10); x.closePath(); x.fill(); x.restore();
  // coral blouse (torso), white coat over it
  x.fillStyle = CORAL; rr(-90, -255, 180, 255, 66); x.fill();
  x.fillStyle = COAT; x.strokeStyle = COATS; x.lineWidth = 3;
  x.beginPath(); x.moveTo(-98, -205); x.quadraticCurveTo(-100, -258, -40, -262); x.lineTo(-14, -150); x.lineTo(-20, 0); x.lineTo(-104, 0); x.quadraticCurveTo(-112, -100, -98, -205); x.closePath(); x.fill(); x.stroke();
  x.beginPath(); x.moveTo(98, -205); x.quadraticCurveTo(100, -258, 40, -262); x.lineTo(14, -150); x.lineTo(20, 0); x.lineTo(104, 0); x.quadraticCurveTo(112, -100, 98, -205); x.closePath(); x.fill(); x.stroke();
  // lapels
  x.fillStyle = '#eef2f6'; x.beginPath(); x.moveTo(-40, -262); x.lineTo(-14, -150); x.lineTo(-48, -196); x.closePath(); x.fill(); x.stroke();
  x.beginPath(); x.moveTo(40, -262); x.lineTo(14, -150); x.lineTo(48, -196); x.closePath(); x.fill(); x.stroke();
  // blouse neckline + small necklace
  x.strokeStyle = '#c9614b'; x.lineWidth = 3; x.beginPath(); x.moveTo(-24, -250); x.quadraticCurveTo(0, -226, 24, -250); x.stroke();
  x.strokeStyle = '#d4a017'; x.lineWidth = 2; x.beginPath(); x.moveTo(-20, -254); x.quadraticCurveTo(0, -232, 20, -254); x.stroke();
  x.fillStyle = '#d4a017'; x.beginPath(); x.arc(0, -236, 4, 0, Math.PI * 2); x.fill();
  // coat pocket with a pen, and a badge with a plate icon
  x.strokeStyle = COATS; x.lineWidth = 3; x.beginPath(); x.moveTo(-88, -120); x.lineTo(-40, -120); x.stroke();
  x.fillStyle = '#2563eb'; x.fillRect(-78, -138, 5, 20);
  box(40, -196, 46, 30, 6, '#fff', '#9fb3c8', 2);
  x.fillStyle = '#1f7a5a'; x.beginPath(); x.arc(56, -181, 8, 0, Math.PI * 2); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.arc(56, -181, 4.5, 0, Math.PI * 2); x.fill();
  x.fillStyle = '#94a3b8'; x.fillRect(68, -186, 12, 3); x.fillRect(68, -179, 9, 3);
  // left arm down, holding a green apple
  x.lineCap = 'round'; x.strokeStyle = COAT; x.lineWidth = 36; x.beginPath(); x.moveTo(-84, -215); x.quadraticCurveTo(-122, -130, -100, -78); x.stroke();
  x.strokeStyle = COATS; x.lineWidth = 2; x.beginPath(); x.moveTo(-114, -92); x.lineTo(-88, -80); x.stroke();
  x.fillStyle = '#7cc04b'; x.beginPath(); x.arc(-96, -52, 24, 0, Math.PI * 2); x.fill();
  x.fillStyle = 'rgba(255,255,255,.35)'; x.beginPath(); x.ellipse(-104, -60, 6, 9, -.5, 0, Math.PI * 2); x.fill();
  x.strokeStyle = '#6b4226'; x.lineWidth = 4; x.beginPath(); x.moveTo(-96, -74); x.lineTo(-92, -86); x.stroke();
  x.fillStyle = '#3f8f3a'; x.beginPath(); x.ellipse(-84, -84, 9, 4.5, -.5, 0, Math.PI * 2); x.fill();
  x.fillStyle = SKIN2; x.beginPath(); x.arc(-102, -66, 14, 0, Math.PI * 2); x.fill();
  // right arm: wave in the intro and outro, point toward the screen otherwise
  var ang = mode === 'wave' ? -1.0 + Math.sin(T * 7) * 0.24 : -0.5 + Math.sin(T * 1.5) * 0.06;
  var sx = 84, sy = -215, ex = sx + Math.cos(ang) * 72, ey = sy + Math.sin(ang) * 72 + 40, hx = ex + Math.cos(ang - 0.2) * 66, hy2 = ey + Math.sin(ang - 0.2) * 66;
  x.strokeStyle = COAT; x.lineWidth = 36; x.beginPath(); x.moveTo(sx, sy); x.lineTo(ex, ey); x.stroke();
  x.strokeStyle = COATS; x.lineWidth = 2; x.beginPath(); x.arc(ex, ey, 18, 0, Math.PI * 2); x.stroke();
  x.strokeStyle = SKIN2; x.lineWidth = 24; x.beginPath(); x.moveTo(ex, ey); x.lineTo(hx, hy2); x.stroke();
  x.fillStyle = SKIN2; x.beginPath(); x.arc(hx, hy2, 17, 0, Math.PI * 2); x.fill();
  // neck + head
  x.fillStyle = SKIND; x.fillRect(-19, -286, 38, 40);
  x.translate(0, hy); x.rotate(tilt);
  // face
  x.fillStyle = SKIN2; x.beginPath(); x.ellipse(0, 12, 72, 82, 0, 0, Math.PI * 2); x.fill();
  x.beginPath(); x.ellipse(-72, 18, 11, 17, 0, 0, Math.PI * 2); x.ellipse(72, 18, 11, 17, 0, 0, Math.PI * 2); x.fill();
  x.fillStyle = '#e0b43a'; x.beginPath(); x.arc(-73, 36, 4.5, 0, Math.PI * 2); x.arc(73, 36, 4.5, 0, Math.PI * 2); x.fill();   // gold studs
  // hair top: side part, sweeping fringe, wavy sides framing the face
  x.fillStyle = HAIR;
  x.beginPath(); x.moveTo(-84, 40); x.bezierCurveTo(-98, -40, -60, -96, 10, -92); x.bezierCurveTo(70, -90, 100, -40, 86, 40);
  x.bezierCurveTo(80, 0, 70, -26, 52, -40); x.bezierCurveTo(20, -30, -20, -44, -36, -62);
  x.bezierCurveTo(-46, -30, -66, -10, -84, 40); x.closePath(); x.fill();
  x.beginPath(); x.moveTo(-84, 20); x.bezierCurveTo(-96, 70, -80, 100, -92, 128); x.lineTo(-76, 120); x.bezierCurveTo(-70, 90, -82, 60, -70, 20); x.closePath(); x.fill();
  x.beginPath(); x.moveTo(84, 20); x.bezierCurveTo(96, 70, 80, 100, 92, 128); x.lineTo(76, 120); x.bezierCurveTo(70, 90, 82, 60, 70, 20); x.closePath(); x.fill();
  x.strokeStyle = HAIRH; x.lineWidth = 4; x.lineCap = 'round';
  x.beginPath(); x.moveTo(-30, -70); x.quadraticCurveTo(10, -78, 50, -58); x.stroke();
  x.beginPath(); x.moveTo(-60, -40); x.quadraticCurveTo(-40, -70, -10, -80); x.stroke();
  // eyes + round tortoiseshell glasses
  var blink = ((T % 4.1) < 0.13) ? 0.12 : 1;
  x.fillStyle = '#2a1d16';
  [-28, 28].forEach(function (e) { x.beginPath(); x.ellipse(e, 12, 8.5, 11 * blink, 0, 0, Math.PI * 2); x.fill(); });
  x.fillStyle = '#fff'; if (blink > .5) [-25, 31].forEach(function (e) { x.beginPath(); x.arc(e, 7, 3, 0, Math.PI * 2); x.fill(); });
  x.strokeStyle = '#7a4b23'; x.lineWidth = 5;
  [-28, 28].forEach(function (e) { x.beginPath(); x.arc(e, 12, 22, 0, Math.PI * 2); x.stroke(); });
  x.beginPath(); x.moveTo(-6, 8); x.quadraticCurveTo(0, 3, 6, 8); x.stroke();
  x.beginPath(); x.moveTo(-50, 8); x.lineTo(-70, 4); x.moveTo(50, 8); x.lineTo(70, 4); x.stroke();
  x.fillStyle = 'rgba(255,255,255,.18)'; [-28, 28].forEach(function (e) { x.beginPath(); x.arc(e, 12, 19, 0, Math.PI * 2); x.fill(); });
  // brows
  x.strokeStyle = HAIR; x.lineWidth = 4.5;
  [-1, 1].forEach(function (sd) { x.beginPath(); x.moveTo(sd * 14, -20 - amp * 4); x.quadraticCurveTo(sd * 28, -28 - amp * 5, sd * 44, -22 - amp * 4); x.stroke(); });
  // nose, cheeks
  x.strokeStyle = SKIND; x.lineWidth = 3.5; x.beginPath(); x.moveTo(-2, 30); x.quadraticCurveTo(4, 40, -4, 44); x.stroke();
  x.fillStyle = 'rgba(232,110,110,.32)'; x.beginPath(); x.ellipse(-44, 44, 12, 7, 0, 0, Math.PI * 2); x.ellipse(44, 44, 12, 7, 0, 0, Math.PI * 2); x.fill();
  // mouth (rose lips): smile when quiet, opens with the voice
  var open = Math.min(1, amp * 1.25);
  if (open < 0.08) { x.strokeStyle = '#b4475a'; x.lineWidth = 5; x.beginPath(); x.arc(0, 50, 17, 0.2 * Math.PI, 0.8 * Math.PI); x.stroke(); }
  else {
    x.fillStyle = '#5a1f22'; x.beginPath(); x.ellipse(0, 60, 12 + open * 7, 3.5 + open * 13, 0, 0, Math.PI * 2); x.fill();
    x.fillStyle = '#e57373'; x.beginPath(); x.ellipse(0, 65 + open * 5, 8 + open * 3, 2.5 + open * 3.5, 0, 0, Math.PI); x.fill();
    x.fillStyle = '#fff'; x.fillRect(-9 - open * 3, 60 - (3.5 + open * 13) + 1, 18 + open * 6, 3.5);
    x.strokeStyle = '#b4475a'; x.lineWidth = 3; x.beginPath(); x.ellipse(0, 60, 13 + open * 7, 4.5 + open * 13, 0, 0, Math.PI * 2); x.stroke();
  }
  x.restore();
}
