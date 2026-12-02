(function () {
  'use strict';
  var section = document.getElementById('voices'), wall = document.getElementById('site-quotes');
  if (!section || !wall) return;
  // Empty, failed and unconfigured responses leave no visible section or reserved space.
  fetch('/api/reviews?featured=1').then(function (r) { if (!r.ok) throw new Error(); return r.json(); }).then(function (j) {
    var quotes = Array.isArray(j.quotes) ? j.quotes : [];
    quotes.forEach(function (q) {
      if (typeof q.text !== 'string' || !q.text.trim()) return;
      var card = document.createElement('figure'); card.className = 'voice-card';
      var body = document.createElement('blockquote'); body.className = 'voice-body';
      var text = document.createElement('p'); text.textContent = q.text; text.style.whiteSpace = 'pre-line'; body.appendChild(text);
      var name = document.createElement('figcaption'); name.className = 'voice-name voice-attrib'; name.textContent = q.quote_name || 'Anonymous reader';
      card.appendChild(body); card.appendChild(name); wall.appendChild(card);
    });
    if (wall.childElementCount) section.hidden = false;
  }).catch(function () {});
})();
