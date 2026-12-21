/* ---------- caption: the sentence being spoken. 16:9 = bottom band; Reel = a card beside the guide, wrapped. ---------- */
function sentences(t) { return (t.replace(/(\d)\.(\d)/g, '$1․$2').match(/[^.!?]+[.!?]+/g) || [t]).map(function (q) { return q.replace(/․/g, '.').trim(); }); }
function curSentence(sc, lt) { var s = sentences(sc.text), L = s.reduce(function (a, b) { return a + b.length; }, 0), u = (lt - sc.lead) / sc.speech, acc = 0;
  for (var i = 0; i < s.length; i++) { acc += s[i].length / L; if (u < acc) return s[i]; } return s[s.length - 1]; }
function wrapLines(s, maxW) { var w = s.split(' '), out = [], line = ''; w.forEach(function (t) { var tt = line ? line + ' ' + t : t; if (x.measureText(tt).width > maxW && line) { out.push(line); line = t; } else line = tt; }); if (line) out.push(line); return out; }
function caption(sc, lt) {
  if (lt < sc.lead * 0.6) return;
  var cur = curSentence(sc, lt).replace('Renal Care Matters dot com, slash Kidney Kitchen', 'renalcarematters.com/kidney-kitchen').replace('Renal Care Matters dot com', 'renalcarematters.com');
  if (!REEL) {
    x.font = '600 24px ' + F; var lines = [cur];
    if (x.measureText(cur).width > 1100) { var wds = cur.split(' '), best = 0, bd = 1e9;
      for (var j = 1; j < wds.length; j++) { var d = Math.abs(x.measureText(wds.slice(0, j).join(' ')).width - x.measureText(wds.slice(j).join(' ')).width); if (d < bd) { bd = d; best = j; } }
      lines = [wds.slice(0, best).join(' '), wds.slice(best).join(' ')];
      if (Math.max(x.measureText(lines[0]).width, x.measureText(lines[1]).width) > 1180) lines = wrapLines(cur, 1100); }
    var wdt = Math.max.apply(null, lines.map(function (l) { return x.measureText(l).width; })) + 48, hh = lines.length * 32 + 14, top = 704 - hh;
    box(W / 2 - wdt / 2, top, wdt, hh, 12, 'rgba(15,23,42,.84)');
    lines.forEach(function (l, j) { txt(l, W / 2, top + 23 + j * 32, 24, '#fff', 600, 'center'); });
  } else {
    var X0 = REEL2 ? 30 : 262, Wd = REEL2 ? 660 : 438, fs = REEL2 ? 32 : 27; x.font = '700 ' + fs + 'px ' + F; var ls = wrapLines(cur, Wd - 40);
    while (ls.length > 6 && fs > 20) { fs -= 2; x.font = '700 ' + fs + 'px ' + F; ls = wrapLines(cur, Wd - 40); }
    var lh = fs * 1.32, hh2 = ls.length * lh + 34, cy = REEL2 ? 1140 : 1088, top2 = cy - hh2 / 2;
    box(X0, top2, Wd, hh2, 18, 'rgba(15,23,42,.88)');
    if (!REEL2) { x.fillStyle = 'rgba(15,23,42,.88)'; x.beginPath(); x.moveTo(X0, cy - 14); x.lineTo(X0 - 16, cy); x.lineTo(X0, cy + 14); x.fill(); }
    ls.forEach(function (l, j) { txt(l, REEL2 ? W / 2 : X0 + 20, top2 + 17 + lh / 2 + j * lh, fs, '#fff', 700, REEL2 ? 'center' : 'left'); });
  }
}
