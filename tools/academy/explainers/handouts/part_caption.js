/* ---------- caption ---------- */
function caption(sc, lt) {
  var s = (sc.text.replace(/U\.S\./g, 'U\u2024S\u2024').replace(/(\d)\.(\d)/g, '$1\u2024$2').match(/[^.!?]+[.!?]+/g) || [sc.text]).map(function (q) { return q.replace(/\u2024/g, '.'); }), L = s.reduce(function (a, b) { return a + b.length; }, 0);
  var u = (lt - sc.lead) / sc.speech, acc = 0, cur = s[s.length - 1];
  for (var i = 0; i < s.length; i++) { acc += s[i].length / L; if (u < acc) { cur = s[i]; break; } }
  if (lt < sc.lead * 0.6) return;
  cur = cur.trim(); x.font = '600 24px ' + F; var lines = [cur];
  if (x.measureText(cur).width > 1100) {   // two lines, split near the middle at a word
    var wds = cur.split(' '), best = 0, bd = 1e9;
    for (var j = 1; j < wds.length; j++) { var d = Math.abs(x.measureText(wds.slice(0, j).join(' ')).width - x.measureText(wds.slice(j).join(' ')).width); if (d < bd) { bd = d; best = j; } }
    lines = [wds.slice(0, best).join(' '), wds.slice(best).join(' ')];
  }
  var wdt = Math.max.apply(null, lines.map(function (l) { return x.measureText(l).width; })) + 48, hh = lines.length * 32 + 14, top = 700 - hh;
  box(W / 2 - wdt / 2, top, wdt, hh, 12, 'rgba(15,23,42,.82)');
  lines.forEach(function (l, j) { txt(l, W / 2, top + 23 + j * 32, 24, '#fff', 600, 'center'); });
}

