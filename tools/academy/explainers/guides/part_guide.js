/* ---------- the narrator: Dr. Rivero's cartoon avatar in a lab coat (raster), mouth follows the voice ---------- */
var AV = new Image(), JAW = new Image(); window.imgsReady = 0;
AV.onload = JAW.onload = function () { window.imgsReady++; };
AV.src = 'avatar.png'; JAW.src = 'jaw.png';
function guide(T, amp, mode, lt) {
  if (window.imgsReady < 2) return;
  var s = 0.74, aw = AV.width * s, ah = AV.height * s;
  var X0 = -40, Y0 = H - ah + 6 + Math.sin(T * 2.2) * 2.5 + (1 - Math.min(1, amp * 2)) * 0;   // bottom edge stays below the frame
  // a soft spotlight behind
  var g = x.createRadialGradient(X0 + aw * .5, Y0 + ah * .45, 20, X0 + aw * .5, Y0 + ah * .45, 300);
  g.addColorStop(0, 'rgba(26,107,114,.14)'); g.addColorStop(1, 'rgba(26,107,114,0)'); x.fillStyle = g; x.fillRect(X0 - 80, Y0 - 120, aw + 160, ah + 160);
  x.save();
  x.translate(X0, Y0); x.scale(s, s);
  x.drawImage(AV, 0, 0);
  var open = Math.min(1, amp * 1.3), d = open * 11;
  if (d > 0.6) {
    // the opening follows the smile: a lens from corner to corner, deeper in the middle as the jaw drops
    x.fillStyle = '#3b1416'; x.beginPath(); x.moveTo(266, 309); x.quadraticCurveTo(300, 318, 334, 309);
    x.quadraticCurveTo(300, 322 + d * 1.6, 266, 309); x.closePath(); x.fill();
    x.fillStyle = 'rgba(176,70,72,.9)'; x.beginPath(); x.ellipse(300, 318 + d * .9, 15, 1.5 + d * .35, 0, 0, Math.PI); x.fill();
    x.drawImage(JAW, 230, 306 + d);
  }
  x.restore();
}
