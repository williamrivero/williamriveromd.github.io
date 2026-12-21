<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>html,body{margin:0;background:#000;}canvas{display:block;}</style></head>
<body><canvas id="c"></canvas>
<script>
/* Kidney Kitchen explainer (Dec 21 2026). One page renders three cuts: 16:9 (1920x1080) with the drawn guide; #reel = the
   9:16 Reel with the guide (1080x1920); #reel2 = the 9:16 Reel without a presenter (screens, captions, voice, music).
   Drawing is in logical units (1280x720 or 720x1280) scaled 1.5x. */
var REEL2 = /reel2/.test(location.hash), REEL = /reel/.test(location.hash), VARIANT = REEL2 ? 'reel2' : REEL ? 'reel' : 'main';
var TL = null;
var c = document.getElementById('c'), x = c.getContext('2d');
var W = REEL ? 720 : 1280, H = REEL ? 1280 : 720, PX = 1.5;
c.width = W * PX; c.height = H * PX;
var TEAL = '#1a6b72', DTEAL = '#0e4a50', NAVY = '#1f3864', GOLD = '#b8860b', INK = '#1e2a38';
var F = 'Inter, system-ui, sans-serif';
function rr(X, Y, w, h, r) { x.beginPath(); x.moveTo(X + r, Y); x.arcTo(X + w, Y, X + w, Y + h, r); x.arcTo(X + w, Y + h, X, Y + h, r); x.arcTo(X, Y + h, X, Y, r); x.arcTo(X, Y, X + w, Y, r); x.closePath(); }
function box(X, Y, w, h, r, fill, stroke, lw) { rr(X, Y, w, h, r); if (fill) { x.fillStyle = fill; x.fill(); } if (stroke) { x.strokeStyle = stroke; x.lineWidth = lw || 2; x.stroke(); } }
function txt(s, X, Y, size, color, weight, align) { x.font = (weight || 600) + ' ' + size + 'px ' + F; x.fillStyle = color; x.textAlign = align || 'left'; x.textBaseline = 'middle'; x.fillText(s, X, Y); }
function ease(u) { u = Math.max(0, Math.min(1, u)); return u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2; }
function pop(u) { u = Math.max(0, Math.min(1, u)); var c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(u - 1, 3) + c1 * Math.pow(u - 1, 2); }
function fadeIn(lt, at, d) { return Math.max(0, Math.min(1, (lt - at) / (d || .4))); }
