/* ---------- the narrator: Dr. Rivero's cartoon avatar in a lab coat (raster) ----------
   Mouth (refined Nov 29 2026, Dr. Rivero): the voice level is smoothed (quick to open, slower to close, a short
   average, a small gate so it rests closed between words); the opening is a smile-shaped lens that narrows a little
   as it opens, the upper teeth stay visible along its top edge, the tongue shows when it is wide, the lower jaw patch
   drops with it, and the head dips a touch on stressed syllables. */
var AV = new Image(), JAW = new Image(); window.imgsReady = 0;
AV.onload = JAW.onload = function () { window.imgsReady++; };
AV.src = 'avatar.png'; JAW.src = 'jaw.png';
var SAMP = null;
function smoothAmp(a) {
  var s = new Array(a.length), prev = 0;
  for (var i = 0; i < a.length; i++) { var v = Math.max(a[i] || 0, prev * 0.62); s[i] = v; prev = v; }
  var out = new Array(a.length);
  for (var j = 0; j < a.length; j++) { var m = (s[j] * 2 + (s[j - 1] || 0) + (s[j + 1] || 0)) / 4; out[j] = m < 0.09 ? 0 : Math.min(1, Math.pow(m, 0.85) * 1.12); }
  return out;
}
function mouthOpen(frame) { if (!SAMP) SAMP = smoothAmp(TL.amp); return SAMP[frame] || 0; }
function guide(T, open, mode, lt) {
  if (window.imgsReady < 2) return;
  var s = 0.74, aw = AV.width * s, ah = AV.height * s;
  var X0 = -40, Y0 = H - ah + 6 + Math.sin(T * 2.2) * 2.5 + open * 1.6;
  var g = x.createRadialGradient(X0 + aw * .5, Y0 + ah * .45, 20, X0 + aw * .5, Y0 + ah * .45, 300);
  g.addColorStop(0, 'rgba(26,107,114,.14)'); g.addColorStop(1, 'rgba(26,107,114,0)'); x.fillStyle = g; x.fillRect(X0 - 80, Y0 - 120, aw + 160, ah + 160);
  x.save(); x.translate(X0, Y0); x.scale(s, s);
  x.drawImage(AV, 0, 0);
  if (open > 0.02) {
    var d = open * 10, inset = open * 3.5, L = 267 + inset, Rr = 333 - inset, top = 309;
    x.save();
    x.beginPath(); x.moveTo(L, top); x.quadraticCurveTo(300, top + 7, Rr, top); x.quadraticCurveTo(300, top + 12 + d * 1.7, L, top); x.closePath();
    x.fillStyle = '#3a1316'; x.fill();
    x.clip();
    x.fillStyle = '#f3efe8'; x.beginPath(); x.moveTo(L, top - 2); x.quadraticCurveTo(300, top + 5, Rr, top - 2); x.lineTo(Rr, top + 2); x.quadraticCurveTo(300, top + 9.5, L, top + 2); x.closePath(); x.fill();   // upper teeth
    x.fillStyle = 'rgba(180,74,76,.95)'; x.beginPath(); x.ellipse(300, top + 13 + d * 1.45, 14 + open * 4, 2 + open * 4, 0, Math.PI, 0); x.fill();                   // tongue
    x.restore();
    x.drawImage(JAW, 230, 306 + d);
  }
  x.restore();
}
