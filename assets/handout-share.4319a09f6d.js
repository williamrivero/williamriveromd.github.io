/* Handout sharing (Dec 11 2026, William): share the handout's own page, never the PDF, with a caption.
 * Source of assets/handout-share.<hash>.js, fingerprinted by tools/handouts/build_handouts_index.py (edit this file).
 * Used on /downloads/ (the Share button on each tile) and on every /handouts/<name> page.
 *   [data-share-url][data-share-title][data-share-text]  on a button: phone share sheet (title, caption and link);
 *        where the browser has no share sheet, a small menu with WhatsApp, Viber, Facebook, Email, Copy message.
 *   [data-hs-row]   (same data attributes) is filled with the full row of buttons.
 *   [data-hs-qr="<url>"] gets a QR code (needs /assets/vendor/qrcode-generator.js loaded first).
 * The message is always: title, new line, caption, new line, link. Nothing is sent anywhere by this script. */
(function () {
  'use strict';
  if (window.__rcmHandoutShare) return; window.__rcmHandoutShare = 1;
  var P = { facebook: 'M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z', whatsapp: 'M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z', viber: 'M11.4 0C9.473.028 5.333.344 3.02 2.467 1.302 4.187.696 6.7.633 9.817.57 12.933.488 18.776 6.12 20.36h.003l-.004 2.416s-.037.977.61 1.177c.777.242 1.234-.5 1.98-1.302.407-.44.972-1.084 1.397-1.58 3.85.326 6.812-.416 7.15-.525.776-.252 5.176-.816 5.892-6.657.74-6.02-.36-9.83-2.34-11.546-.596-.55-3.006-2.3-8.375-2.323 0 0-.395-.025-1.037-.017zm.058 1.693c.545-.004.88.017.88.017 4.542.02 6.717 1.388 7.222 1.846 1.675 1.435 2.53 4.868 1.906 9.897v.002c-.604 4.878-4.174 5.184-4.832 5.395-.28.09-2.882.737-6.153.524 0 0-2.436 2.94-3.197 3.704-.12.12-.26.167-.352.144-.13-.033-.166-.188-.165-.414l.02-4.018c-4.762-1.32-4.485-6.292-4.43-8.895.054-2.604.543-4.738 1.996-6.173 1.96-1.773 5.474-2.018 7.11-2.03zm.38 2.602c-.167 0-.303.135-.304.302 0 .167.133.303.3.305 1.624.01 2.946.537 4.028 1.592 1.073 1.046 1.62 2.468 1.633 4.334.002.167.14.3.307.3.166-.002.3-.138.3-.304-.014-1.984-.618-3.596-1.816-4.764-1.19-1.16-2.692-1.753-4.447-1.765zm-3.96.695c-.19-.032-.4.005-.616.117l-.01.002c-.43.247-.816.562-1.146.932-.002.004-.006.004-.008.008-.267.323-.42.638-.46.948-.008.046-.01.093-.007.14 0 .136.022.27.065.4l.013.01c.135.48.473 1.276 1.205 2.604.42.768.903 1.5 1.446 2.186.27.344.56.673.87.984l.132.132c.31.308.64.6.984.87.686.543 1.418 1.027 2.186 1.447 1.328.733 2.126 1.07 2.604 1.206l.01.014c.13.042.265.064.402.063.046.002.092 0 .138-.008.31-.036.627-.19.948-.46.004 0 .003-.002.008-.005.37-.33.683-.72.93-1.148l.003-.01c.225-.432.15-.842-.18-1.12-.004 0-.698-.58-1.037-.83-.36-.255-.73-.492-1.113-.71-.51-.285-1.032-.106-1.248.174l-.447.564c-.23.283-.657.246-.657.246-3.12-.796-3.955-3.955-3.955-3.955s-.037-.426.248-.656l.563-.448c.277-.215.456-.737.17-1.248-.217-.383-.454-.756-.71-1.115-.25-.34-.826-1.033-.83-1.035-.137-.165-.31-.265-.502-.297zm4.49.88c-.158.002-.29.124-.3.282-.01.167.115.312.282.324 1.16.085 2.017.466 2.645 1.15.63.688.93 1.524.906 2.57-.002.168.13.306.3.31.166.003.305-.13.31-.297.025-1.175-.334-2.193-1.067-2.994-.74-.81-1.777-1.253-3.05-1.346h-.024zm.463 1.63c-.16.002-.29.127-.3.287-.008.167.12.31.288.32.523.028.875.175 1.113.422.24.245.388.62.416 1.164.01.167.15.295.318.287.167-.008.295-.15.287-.317-.03-.644-.215-1.178-.58-1.557-.367-.378-.893-.574-1.52-.607h-.018z', messenger: 'M12 2C6.36 2 2 6.13 2 11.7c0 2.91 1.19 5.44 3.14 7.17.16.14.26.35.27.57l.05 1.78c.02.57.6.94 1.12.71l1.98-.87c.17-.08.36-.09.53-.04.91.25 1.88.38 2.91.38 5.64 0 10-4.13 10-9.7C22 6.13 17.64 2 12 2zm6 7.46-2.94 4.66c-.47.74-1.47.93-2.17.4l-2.34-1.75a.6.6 0 0 0-.72 0l-3.16 2.4c-.42.32-.97-.18-.69-.63l2.94-4.66c.47-.74 1.47-.93 2.17-.4l2.34 1.75a.6.6 0 0 0 .72 0l3.16-2.4c.42-.32.97.18.69.63z' };
  var MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>';
  var COPY = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg>';
  var LINK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>';
  var touch = matchMedia('(pointer: coarse)').matches || 'ontouchstart' in window;
  function ic(d) { return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + d + '"/></svg>'; }
  function info(el) {
    return { url: el.getAttribute('data-share-url'), title: el.getAttribute('data-share-title') || document.title,
             text: el.getAttribute('data-share-text') || '' };
  }
  function msg(d) { return d.title + '\n' + d.text + '\n' + d.url; }
  function toast(t) {
    var o = document.createElement('div'); o.className = 'hs-toast'; o.setAttribute('role', 'status'); o.textContent = t;
    document.body.appendChild(o); setTimeout(function () { o.remove(); }, 2600);
  }
  function copy(s, done) {
    function fb() {
      var ta = document.createElement('textarea'); ta.value = s; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); toast(done); } catch (e) { prompt('Copy this', s); } ta.remove();
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(s).then(function () { toast(done); }, fb); else fb();
  }
  function nets(d) {
    var eu = encodeURIComponent(d.url), em = encodeURIComponent(msg(d));
    var l = [
      { k: 'whatsapp', n: 'WhatsApp', c: '#157A3E', h: 'https://wa.me/?text=' + em, i: ic(P.whatsapp) },
      { k: 'viber', n: 'Viber', c: '#5E4BD8', h: 'viber://forward?text=' + em, i: ic(P.viber), app: true },
    ];
    if (touch) l.push({ k: 'messenger', n: 'Messenger', c: '#0866FF', h: 'fb-messenger://share/?link=' + eu, i: ic(P.messenger), app: true });
    l.push({ k: 'facebook', n: 'Facebook', c: '#1877F2', h: 'https://www.facebook.com/sharer/sharer.php?u=' + eu, i: ic(P.facebook) },
      { k: 'email', n: 'Email', c: '#1F3864', h: 'mailto:?subject=' + encodeURIComponent(d.title) + '&body=' + em, i: MAIL, o: 1, app: true },
      { k: 'copy', n: 'Copy message', c: '#475569', i: COPY, o: 1 },
      { k: 'link', n: 'Copy link', c: '#64748b', i: LINK, o: 1 });
    return l;
  }
  function row(host, d) {
    host.innerHTML = nets(d).map(function (n) {
      var a = n.h ? '<a href="' + n.h + '"' + (n.app ? '' : ' target="_blank" rel="noopener"') : '<button type="button"';
      return a + ' class="hs-b' + (n.o ? ' o' : '') + '" data-net="' + n.k + '" style="--hs-c:' + n.c + '">' + n.i + '<span>' + n.n + '</span>' + (n.h ? '</a>' : '</button>');
    }).join('');
    host.addEventListener('click', function (e) {
      var b = e.target.closest('[data-net]'); if (!b) return;
      var k = b.getAttribute('data-net');
      if (k === 'copy') { e.preventDefault(); copy(msg(d), 'Message copied: paste it in your chat'); }
      else if (k === 'link') { e.preventDefault(); copy(d.url, 'Link copied'); }
      else if (k === 'viber' && !touch) copy(msg(d), 'Message copied · paste it in Viber');
      var pop = b.closest('.hs-pop'); if (pop) setTimeout(function () { pop.remove(); }, 150);
    });
  }
  var CSS = '.hs-pop{position:absolute;z-index:900;background:var(--card,#fff);border:1px solid var(--border,#dde3ec);border-radius:14px;padding:12px;box-shadow:0 14px 34px rgba(15,30,46,.22);width:min(370px,calc(100vw - 24px));}' +
    '.hs-pop p{margin:0 0 10px;font:600 13.5px/1.45 Manrope,Inter,system-ui,sans-serif;color:var(--text-mid,#3d4a5c);white-space:pre-line;}.hs-pop p b{display:block;color:var(--text,#1e2a38);}' +
    '.hs-pop .hs-row{display:grid;grid-template-columns:1fr 1fr;gap:6px;}' +
    '.hs-b{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 13px;border:0;border-radius:10px;background:var(--hs-c,#475569);color:#fff!important;font:700 14px/1 Inter,system-ui,sans-serif;text-decoration:none;cursor:pointer;white-space:nowrap;}' +
    '.hs-b svg{width:18px;height:18px;fill:currentColor;flex:none;}.hs-b.o svg{fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}' +
    '.hs-toast{position:fixed;left:50%;bottom:90px;transform:translateX(-50%);background:#1e2a38;color:#fff;font:700 14px/1.3 Inter,system-ui,sans-serif;padding:11px 16px;border-radius:10px;z-index:1000;box-shadow:0 6px 18px rgba(0,0,0,.25);}';
  function css() { if (document.getElementById('hs-css')) return; var s = document.createElement('style'); s.id = 'hs-css'; s.textContent = CSS; document.head.appendChild(s); }
  function closePops() { document.querySelectorAll('.hs-pop').forEach(function (p) { p.remove(); }); }
  function pop(btn, d) {
    closePops(); css();
    var p = document.createElement('div'); p.className = 'hs-pop'; p.setAttribute('role', 'dialog'); p.setAttribute('aria-label', 'Share ' + d.title);
    var t = document.createElement('p'); var b = document.createElement('b'); b.textContent = d.title; t.appendChild(b); t.appendChild(document.createTextNode(d.text));
    var r = document.createElement('div'); r.className = 'hs-row';
    p.appendChild(t); p.appendChild(r); row(r, d); document.body.appendChild(p);
    var rc = btn.getBoundingClientRect(), w = p.offsetWidth;
    var left = Math.max(12, Math.min(rc.left + window.scrollX, window.scrollX + document.documentElement.clientWidth - w - 12));
    p.style.left = left + 'px'; p.style.top = (rc.bottom + window.scrollY + 8) + 'px';
    var f = p.querySelector('.hs-b'); if (f) f.focus();
  }
  document.addEventListener('click', function (e) {
    var btn = e.target.closest && e.target.closest('[data-share-url]:not([data-hs-row])');
    if (!btn) { if (!(e.target.closest && e.target.closest('.hs-pop'))) closePops(); return; }
    e.preventDefault(); e.stopPropagation();
    var d = info(btn);
    if (navigator.share && touch) {
      navigator.share({ title: d.title, text: d.title + '\n' + d.text, url: d.url }).catch(function () {});
      return;
    }
    pop(btn, d);
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closePops(); });
  function init() {
    document.querySelectorAll('[data-hs-row]').forEach(function (h) { css(); row(h, info(h)); });
    document.querySelectorAll('[data-hs-qr]').forEach(function (h) {
      if (typeof qrcode !== 'function') return;
      try { var q = qrcode(0, 'M'); q.addData(h.getAttribute('data-hs-qr')); q.make(); h.innerHTML = q.createSvgTag({ cellSize: 4, margin: 0, scalable: true }); } catch (err) {}
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
