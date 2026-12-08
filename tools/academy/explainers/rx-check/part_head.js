<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>html,body{margin:0;background:#000;}canvas{display:block;}</style></head>
<body><canvas id="c" width="1280" height="720"></canvas>
<script>
var TL = null; // set by the recorder: {scenes, amp, fps}
var c = document.getElementById('c'), x = c.getContext('2d');
var W = 1280, H = 720;
var TEAL = '#1a6b72', DTEAL = '#0e4a50', NAVY = '#1f3864', GOLD = '#b8860b', INK = '#1e2a38';
var F = 'Inter, system-ui, sans-serif';

function rr(X, Y, w, h, r) { x.beginPath(); x.moveTo(X + r, Y); x.arcTo(X + w, Y, X + w, Y + h, r); x.arcTo(X + w, Y + h, X, Y + h, r); x.arcTo(X, Y + h, X, Y, r); x.arcTo(X, Y, X + w, Y, r); x.closePath(); }
function box(X, Y, w, h, r, fill, stroke, lw) { rr(X, Y, w, h, r); if (fill) { x.fillStyle = fill; x.fill(); } if (stroke) { x.strokeStyle = stroke; x.lineWidth = lw || 2; x.stroke(); } }
function txt(s, X, Y, size, color, weight, align) { x.font = (weight || 600) + ' ' + size + 'px ' + F; x.fillStyle = color; x.textAlign = align || 'left'; x.textBaseline = 'middle'; x.fillText(s, X, Y); }
function ease(u) { u = Math.max(0, Math.min(1, u)); return u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2; }
function pop(u) { u = Math.max(0, Math.min(1, u)); var c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(u - 1, 3) + c1 * Math.pow(u - 1, 2); }
function fadeIn(lt, at, d) { return Math.max(0, Math.min(1, (lt - at) / (d || .4))); }

/* ---------- waveforms ---------- */
function sinus(u) {            // u = phase in a beat, 0..1
  var y = 0;
  y += 0.12 * Math.exp(-Math.pow((u - 0.12) / 0.03, 2));          // P
  y -= 0.12 * Math.exp(-Math.pow((u - 0.25) / 0.008, 2));         // Q
  y += 1.0 * Math.exp(-Math.pow((u - 0.27) / 0.012, 2));          // R
  y -= 0.25 * Math.exp(-Math.pow((u - 0.295) / 0.012, 2));        // S
  y += 0.25 * Math.exp(-Math.pow((u - 0.5) / 0.05, 2));           // T
  return y;
}
function vf(t) { return 0.45 * Math.sin(t * 2 * Math.PI * 4.6) * (0.7 + 0.3 * Math.sin(t * 1.3)) + 0.2 * Math.sin(t * 2 * Math.PI * 6.9 + 1) + 0.12 * Math.sin(t * 2 * Math.PI * 2.1); }
function ecgAt(kind, t, hr) { if (kind === 'vf') return vf(t); var p = 60 / (hr || 72); return sinus((t % p) / p); }
function capAt(t, rr, v) {     // capnogram, height 0..1 scaled by v (0..1)
  var p = 60 / rr, u = (t % p) / p, y;
  if (u < 0.38) y = 0; else if (u < 0.46) y = 0.93 * (1 - Math.pow(1 - (u - 0.38) / 0.08, 3)); else if (u < 0.9) y = 0.93 + 0.07 * (u - 0.46) / 0.44;
  else if (u < 0.95) { var f = (u - 0.9) / 0.05; y = 1 - f * f * (3 - 2 * f); } else y = 0;
  return y * v;
}
/* draw a sweeping trace: fn(time)->value, in box; the sweep head is at time T */
function trace(X, Y, w, h, T, fn, color, gain, span) {
  span = span || w / 110; var head = (T % span) / span * w;
  x.save(); rr(X, Y, w, h, 8); x.clip();
  x.strokeStyle = color; x.lineWidth = 2.4; x.lineJoin = 'round';
  x.beginPath(); var first = true;
  for (var px = 0; px <= w; px += 1) {
    if (px > head && px < head + 14) { first = true; continue; }   // eraser gap
    var tt = px <= head ? T - (head - px) / w * span : T - span + (px - head) / w * span, v = 0, dt = span / w;
    for (var k = 0; k < 5; k++) { var vv = fn(tt + dt * k / 5); if (Math.abs(vv) > Math.abs(v)) v = vv; }   // keep narrow spikes
    var y = Y + h * 0.6 - v * gain;
    if (first) { x.moveTo(X + px, y); first = false; } else x.lineTo(X + px, y);
  }
  x.stroke(); x.restore();
}
/* a small bedside monitor */
function monitor(X, Y, w, h, T, st) {
  box(X, Y, w, h, 18, '#0b0f17', '#2b3444', 3);
  var pad = 14, top = Y + 12;
  if (st.alarm) { box(X + pad, top, w - 2 * pad - 4, 30, 8, st.alarmColor || '#c1121f'); txt(st.alarm, X + w / 2, top + 15, 15, st.alarmColor === '#f2c200' ? '#111' : '#fff', 800, 'center'); }
  var gx = X + pad, gw = w * 0.66 - pad, gy = top + 40, rows = st.capno ? 3 : 2, gh = (h - 66) / rows - 6;
  box(gx, gy, gw, gh, 8, '#0f1724'); trace(gx, gy, gw, gh, T, function (t) { return ecgAt(st.rhythm, t, st.hr); }, '#5ee08a', gh * 0.55);
  box(gx, gy + gh + 6, gw, gh, 8, '#0f1724');
  if (st.rhythm === 'vf') { x.strokeStyle = '#22d3ee'; x.lineWidth = 2; x.beginPath(); x.moveTo(gx + 6, gy + gh + 6 + gh * 0.7); x.lineTo(gx + gw - 6, gy + gh + 6 + gh * 0.7); x.stroke(); }
  else trace(gx, gy + gh + 6, gw, gh, T, function (t) { var p = 60 / st.hr, u = ((t - 0.2) % p + p) % p / p; return u < 0.2 ? Math.sin(u / 0.2 * Math.PI / 2) : Math.exp(-(u - 0.2) * 4.5) * (1 + 0.15 * Math.exp(-Math.pow((u - 0.42) / 0.05, 2))); }, '#22d3ee', gh * 0.5);
  if (st.capno) { var cy = gy + 2 * (gh + 6); box(gx, cy, gw, gh, 8, '#0f1724'); trace(gx, cy, gw, gh, T, function (t) { return capAt(t, st.rr || 10, (st.co2fn ? st.co2fn(t) : st.co2) / 50); }, '#fbbf24', gh * 0.8); }
  // numbers
  var nx = X + w * 0.66 + 6, nw = w * 0.34 - pad - 6, items = [['HR', st.hrShown, '#4ade80'], ['SpO₂', st.spo2, '#22d3ee']];
  if (st.capno) items.push(['EtCO₂', st.co2Shown, '#fbbf24']);
  var ih = (h - 66) / items.length - 6;
  items.forEach(function (it, i) {
    var iy = gy + i * (ih + 6); box(nx, iy, nw, ih, 8, '#0f1724');
    txt(it[0], nx + 10, iy + 16, 13, it[2], 700); txt(it[1], nx + 10, iy + ih * 0.62, Math.min(44, ih * 0.5), it[2], 800);
  });
}

