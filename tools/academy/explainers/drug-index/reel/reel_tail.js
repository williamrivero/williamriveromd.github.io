/* 9:16 Reel: the same scenes, re-framed: header, scene panel, big caption, guide */
var MAP = [0, 2, 5, 6, 7, 8, 9, 10], RW = 1080, RH = 1920;
c.width = RW; c.height = RH;
function rbg(T) { var g = x.createLinearGradient(0, 0, 0, RH); g.addColorStop(0, '#eef7f6'); g.addColorStop(1, '#ffffff'); x.fillStyle = g; x.fillRect(0, 0, RW, RH);
  x.fillStyle = 'rgba(26,107,114,.06)'; for (var k = 0; k < 6; k++) { x.beginPath(); x.arc(900 - k * 40 + Math.sin(T * .3 + k) * 10, 1250 + k * 30, 80 + k * 22, 0, Math.PI * 2); x.fill(); } }
function rcap(sc, lt) {
  var s = (sc.text.match(/[^.!?:]+[.!?:]+/g) || [sc.text]), L = s.reduce(function (a, b) { return a + b.length; }, 0);
  var u = (lt - sc.lead) / sc.speech, acc = 0, cur = s[s.length - 1];
  for (var i = 0; i < s.length; i++) { acc += s[i].length / L; if (u < acc) { cur = s[i]; break; } }
  if (lt < sc.lead * 0.6) return; cur = cur.trim().replace('Renal Care Matters dot com', 'renalcarematters.com');
  var size = 44; x.font = '800 ' + size + 'px ' + F; var wds = cur.split(' '), lines = [], line = '';
  wds.forEach(function (w) { var t = line ? line + ' ' + w : w; if (x.measureText(t).width > 960 && line) { lines.push(line); line = w; } else line = t; }); if (line) lines.push(line);
  var hh = lines.length * 58 + 36, top = 1000;
  box(40, top, 1000, hh, 24, 'rgba(15,23,42,.86)');
  lines.forEach(function (l, i) { txt(l, RW / 2, top + 18 + 29 + i * 58, size, '#fff', 800, 'center'); });
}
window.render = function (frame) {
  var fps = TL.fps, T = frame / fps, i = 0, start = 0;
  while (i < TL.scenes.length - 1 && frame >= start + TL.scenes[i].frames) { start += TL.scenes[i].frames; i++; }
  var sc = TL.scenes[i], lt = (frame - start) / fps; SC = sc;
  x.setTransform(1, 0, 0, 1, 0, 0); rbg(T);
  // header
  x.save(); x.translate(110, 250); dosisIcon(0, 0, .9); x.restore();
  txt('Dosis', 190, 222, 56, TEAL, 800); txt('the free Drug Reference app', 192, 280, 30, GOLD, 800);
  // scene panel: content area of the 16:9 scene (x 400..1270, y 60..610) scaled to the width
  var s = 1040 / 870; x.save(); rr(20, 330, 1040, 550 * s * 0.98, 28); x.fillStyle = 'rgba(255,255,255,.55)'; x.fill(); x.clip();
  x.translate(20 - 400 * s, 330 - 60 * s); x.scale(s, s);
  scenes[MAP[i]](lt, T);
  var d = sc.frames / fps, f = Math.max(0, 1 - lt / .3, 1 - (d - lt) / .3);
  if (f > 0) { x.globalAlpha = f; x.fillStyle = '#f4f8f8'; x.fillRect(400, 0, 900, 720); x.globalAlpha = 1; }
  x.restore();
  rcap(sc, lt);
  // guide, bottom left
  x.save(); x.translate(-10, 1180); x.scale(1.05, 1.05); x.translate(0, -60); guide(T, TL.amp[frame] || 0, i === 0 && lt < 3.5 ? 'wave' : 'point', lt); x.restore();
  txt('renalcarematters.com/drugs', 700, 1560, 34, NAVY, 800, 'center');
  txt('\u00a9 renalcarematters.com', RW - 30, 60, 22, '#64748b', 700, 'right');
  if (frame < 12) { x.fillStyle = 'rgba(255,255,255,' + (1 - frame / 12) + ')'; x.fillRect(0, 0, RW, RH); }
};
</script></body></html>
