/*!
 * Universal Share first component — option C, approved Dec 5, 2026.
 * One native Share primary, Copy link, four app shortcuts and expandable More;
 * without native sharing: Copy link and all seven apps. Shared across pages,
 * contextual links, generated app copies, and rail drawers. Never fixed-position.
 * Source only: patch_share_buttons.py fingerprints and installs this file.
 * Network icon paths: Simple Icons (CC0).
 */
(function () {
  'use strict';
  if (window.__rcmShare) return;
  window.__rcmShare = true;

  var ICON = {
    facebook: 'M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z',
    x: 'M14.234 10.162 22.977 0h-2.072l-7.591 8.824L7.251 0H.258l9.168 13.343L.258 24H2.33l8.016-9.318L16.749 24h6.993zm-2.837 3.299-.929-1.329L3.076 1.56h3.182l5.965 8.532.929 1.329 7.754 11.09h-3.182z',
    linkedin: 'M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z',
    bluesky: 'M5.202 2.857C7.954 4.922 10.913 9.11 12 11.358c1.087-2.247 4.046-6.436 6.798-8.501C20.783 1.366 24 .213 24 3.883c0 .732-.42 6.156-.667 7.037-.856 3.061-3.978 3.842-6.755 3.37 4.854.826 6.089 3.562 3.422 6.299-5.065 5.196-7.28-1.304-7.847-2.97-.104-.305-.152-.448-.153-.327 0-.121-.05.022-.153.327-.568 1.666-2.782 8.166-7.847 2.97-2.667-2.737-1.432-5.473 3.422-6.3-2.777.473-5.899-.308-6.755-3.369C.42 10.04 0 4.615 0 3.883c0-3.67 3.217-2.517 5.202-1.026',
    whatsapp: 'M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z',
    viber: 'M11.4 0C9.473.028 5.333.344 3.02 2.467 1.302 4.187.696 6.7.633 9.817.57 12.933.488 18.776 6.12 20.36h.003l-.004 2.416s-.037.977.61 1.177c.777.242 1.234-.5 1.98-1.302.407-.44.972-1.084 1.397-1.58 3.85.326 6.812-.416 7.15-.525.776-.252 5.176-.816 5.892-6.657.74-6.02-.36-9.83-2.34-11.546-.596-.55-3.006-2.3-8.375-2.323 0 0-.395-.025-1.037-.017zm.058 1.693c.545-.004.88.017.88.017 4.542.02 6.717 1.388 7.222 1.846 1.675 1.435 2.53 4.868 1.906 9.897v.002c-.604 4.878-4.174 5.184-4.832 5.395-.28.09-2.882.737-6.153.524 0 0-2.436 2.94-3.197 3.704-.12.12-.26.167-.352.144-.13-.033-.166-.188-.165-.414l.02-4.018c-4.762-1.32-4.485-6.292-4.43-8.895.054-2.604.543-4.738 1.996-6.173 1.96-1.773 5.474-2.018 7.11-2.03zm.38 2.602c-.167 0-.303.135-.304.302 0 .167.133.303.3.305 1.624.01 2.946.537 4.028 1.592 1.073 1.046 1.62 2.468 1.633 4.334.002.167.14.3.307.3.166-.002.3-.138.3-.304-.014-1.984-.618-3.596-1.816-4.764-1.19-1.16-2.692-1.753-4.447-1.765zm-3.96.695c-.19-.032-.4.005-.616.117l-.01.002c-.43.247-.816.562-1.146.932-.002.004-.006.004-.008.008-.267.323-.42.638-.46.948-.008.046-.01.093-.007.14 0 .136.022.27.065.4l.013.01c.135.48.473 1.276 1.205 2.604.42.768.903 1.5 1.446 2.186.27.344.56.673.87.984l.132.132c.31.308.64.6.984.87.686.543 1.418 1.027 2.186 1.447 1.328.733 2.126 1.07 2.604 1.206l.01.014c.13.042.265.064.402.063.046.002.092 0 .138-.008.31-.036.627-.19.948-.46.004 0 .003-.002.008-.005.37-.33.683-.72.93-1.148l.003-.01c.225-.432.15-.842-.18-1.12-.004 0-.698-.58-1.037-.83-.36-.255-.73-.492-1.113-.71-.51-.285-1.032-.106-1.248.174l-.447.564c-.23.283-.657.246-.657.246-3.12-.796-3.955-3.955-3.955-3.955s-.037-.426.248-.656l.563-.448c.277-.215.456-.737.17-1.248-.217-.383-.454-.756-.71-1.115-.25-.34-.826-1.033-.83-1.035-.137-.165-.31-.265-.502-.297zm4.49.88c-.158.002-.29.124-.3.282-.01.167.115.312.282.324 1.16.085 2.017.466 2.645 1.15.63.688.93 1.524.906 2.57-.002.168.13.306.3.31.166.003.305-.13.31-.297.025-1.175-.334-2.193-1.067-2.994-.74-.81-1.777-1.253-3.05-1.346h-.024zm.463 1.63c-.16.002-.29.127-.3.287-.008.167.12.31.288.32.523.028.875.175 1.113.422.24.245.388.62.416 1.164.01.167.15.295.318.287.167-.008.295-.15.287-.317-.03-.644-.215-1.178-.58-1.557-.367-.378-.893-.574-1.52-.607h-.018z'
  };
  var svg = function (d, stroke) {
    return stroke
      ? '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' + d + '</svg>'
      : '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor"><path d="' + d + '"/></svg>';
  };
  var MAIL = svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>', true);
  var LINK = svg('<path d="M10 13a5 5 0 0 0 7.1 0l3-3a5 5 0 0 0-7.1-7.1l-1.2 1.2"/><path d="M14 11a5 5 0 0 0-7.1 0l-3 3a5 5 0 0 0 7.1 7.1l1.2-1.2"/>', true);
  var MORE = svg('<path d="M12 3v12"/><path d="m7 8 5-5 5 5"/><path d="M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/>', true);
  var FLAG = svg('<path d="M4 22V4"/><path d="M4 4h13l-2 4 2 4H4"/>', true);
  var CHECK = svg('<path d="m5 12 5 5 9-10"/>', true);


  var DOTS = svg('<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>', true);
  function meta(sel) { var m = document.querySelector(sel); return m ? (m.getAttribute('content') || m.getAttribute('href') || '') : ''; }
  var url = meta('link[rel="canonical"]') || new URL(location.pathname, 'https://renalcarematters.com/').href;
  var title = (meta('meta[property="og:title"]') || document.title || '').replace(/\s+/g, ' ').trim();
  var text = meta('meta[name="description"]') || title;
  var nativeShare = typeof navigator.share === 'function';
  var touch = window.matchMedia && window.matchMedia('(pointer: coarse)').matches;
  var serial = 0;
  function escapeHTML(value) { return String(value || '').replace(/[&<>"']/g, function(c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); }
  function payload(options) {
    var value = typeof options === 'function' ? options() : options;
    if (!value && /\/custom-curriculum(?:\.html)?$/.test(location.pathname) && location.hash) {
      var heading = document.querySelector('#cc-app h1');
      value = {url:location.href,title:heading ? heading.textContent : title};
    }
    if (!value && /\/drugs\/interactions(?:\.html)?$/.test(location.pathname) && /[?&](?:d|k)=/.test(location.search)) value = {url:location.href};
    value = value || {};
    return { title: value.title || title, text: value.text || value.title || text, url: value.url ? new URL(value.url, url).href : url };
  }
  function networks(data) {
    var eu = encodeURIComponent(data.url), et = encodeURIComponent(data.title), both = encodeURIComponent(data.title + ' ' + data.url);
    return [
      {k:'facebook',n:'Facebook',c:'#1565D8',h:'https://www.facebook.com/sharer/sharer.php?u='+eu},
      {k:'whatsapp',n:'WhatsApp',c:'#157A3E',h:'https://wa.me/?text='+both},
      {k:'viber',n:'Viber',c:'#5E4BD8',h:'viber://forward?text='+both,app:true},
      {k:'email',n:'Email',c:'#1F3864',h:'mailto:?subject='+et+'&body='+encodeURIComponent(data.title+'\n\n'+data.url),app:true,icon:MAIL},
      {k:'x',n:'X',c:'#000000',h:'https://x.com/intent/post?url='+eu+'&text='+et},
      {k:'linkedin',n:'LinkedIn',c:'#0A66C2',h:'https://www.linkedin.com/sharing/share-offsite/?url='+eu},
      {k:'bluesky',n:'Bluesky',c:'#0066CC',h:'https://bsky.app/intent/compose?text='+both}
    ];
  }
  var CSS = [
    '.rcm-share,.rcm-share-panel,.rcm-share-grid,.rcm-share-mount{box-sizing:border-box;min-width:0;}',
    '.rcm-share{display:block;margin:12px 0 0;}',
    '.rcm-share-grid{display:grid;grid-template-columns:minmax(0,1fr)!important;gap:8px;width:100%;font-family:Manrope,Inter,system-ui,sans-serif;}',
    '.rcm-share-grid [hidden]{display:none!important;}',
    '.rcm-share-grid .rcm-share-lbl{display:block;font:700 11px/14px Inter,Manrope,system-ui,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:inherit;opacity:.75;margin:0 0 4px;}',
    '.rcm-share-grid .rcm-share-primary,.rcm-share-grid .rcm-share-copy{box-sizing:border-box;display:flex;align-items:center;justify-content:center;gap:8px;width:100%;min-height:44px;margin:0;padding:10px 14px;border:1px solid var(--border,#d8dee8);border-radius:6px;background:var(--card,var(--soft,var(--white,#f4f6f9)));color:var(--text,#1e2a38);font:700 14px/22px Manrope,Inter,system-ui,sans-serif;letter-spacing:normal;text-transform:none;cursor:pointer;}',
    '.rcm-share-grid .rcm-share-primary{background:var(--teal,#1a6b72);border-color:var(--teal,#1a6b72);color:var(--rcm-share-on-teal,#fff);}',
    '.rcm-share-grid .rcm-share-copy svg{color:var(--teal,#1a6b72);}',
    '.rcm-share-grid .rcm-share-primary svg,.rcm-share-grid .rcm-share-copy svg{width:18px;height:18px;flex:none;}',
    '.rcm-share-grid .rcm-share-or{font:500 12px/16px Manrope,Inter,system-ui,sans-serif;color:inherit;opacity:.75;margin:4px 0 0;}',
    '.rcm-share-row{display:flex;flex-wrap:wrap;align-items:center;gap:8px;min-width:0;}',
    '.rcm-share-row .rcm-share-btn,.rcm-share-row .rcm-share-btn:visited{box-sizing:border-box;position:relative;display:inline-flex;flex:none;align-items:center;justify-content:center;width:44px;height:44px;min-width:44px;min-height:44px;margin:0;padding:4px;border:0;border-radius:50%;background:transparent;color:var(--text-muted,var(--muted,#5b6678))!important;text-decoration:none!important;cursor:pointer;box-shadow:none;}',
    '.rcm-share-btn::before{content:"";position:absolute;inset:4px;border:1px solid var(--border,#d8dee8);border-radius:50%;background:var(--card,var(--soft,var(--white,#f4f6f9)));transition:border-color .15s;}',
    '.rcm-share-btn svg{position:relative;width:16px;height:16px;flex:none;}',
    '.rcm-share-row .rcm-share-btn:hover,.rcm-share-row .rcm-share-btn:focus-visible{color:var(--rcm-c,var(--teal,#1a6b72))!important;}',
    '.rcm-share-btn:hover::before,.rcm-share-btn:focus-visible::before{border-color:var(--rcm-c,var(--teal,#1a6b72));}',
    '.rcm-share-grid :is(button,a):focus-visible{outline:2px solid var(--teal,#1a6b72);outline-offset:2px;}',
    '.rcm-share-btn[data-tip]::after{content:attr(data-tip);position:absolute;z-index:5;top:calc(100% + 4px);left:50%;transform:translateX(-50%);padding:5px 7px;border-radius:5px;background:var(--text,#1e2a38);color:var(--bg,#fff);font:600 12px/16px Manrope,system-ui,sans-serif;white-space:nowrap;pointer-events:none;visibility:hidden;}',
    '.rcm-share-btn:hover::after,.rcm-share-btn:focus-visible::after{visibility:visible;}',
    '.rcm-share-row .rcm-share-extra{display:contents;}',
    '.rcm-share-sr{position:absolute;width:1px;height:1px;padding:0;overflow:hidden;clip-path:inset(50%);white-space:nowrap;}',
    '.rcm-share-panel{max-width:860px;margin:28px auto 8px;padding:0 20px;}',
    '.rcm-share-mount{display:block;flex:1 0 100%;width:100%;margin:8px 0;}',
    'html[data-theme="dark"] .rcm-share-grid,body.dark-mode .rcm-share-grid{--rcm-share-surface:var(--card,var(--soft,#1b2636));}',
    'html[data-theme="dark"] .rcm-share-btn::before,body.dark-mode .rcm-share-btn::before{background:var(--rcm-share-surface);border-color:var(--border,#3b485c);}',
    'html[data-theme="dark"] .rcm-share-btn[data-net="x"],body.dark-mode .rcm-share-btn[data-net="x"]{--rcm-c:#f2f5fa!important;}',
    'html[data-theme="dark"] .rcm-share-primary,body.dark-mode .rcm-share-primary{color:#0b1220;}',
    'html[data-theme="dark"] .rcm-share-copy,body.dark-mode .rcm-share-copy{background:var(--rcm-share-surface);color:var(--text,#e6ecf5);}',
    '#vid-lb .rcm-share-grid{color:var(--text,#e6ecf5);--card:#1b2636;--text:#e6ecf5;--text-muted:#bbc6d6;--border:#3b485c;--teal:#8fd3d8;--bg:#111827;--rcm-share-on-teal:#0b1220;}',
    '@media(prefers-reduced-motion:reduce){.rcm-share-btn::before{transition:none;}}',
    'html[data-shade="epaper"] .rcm-share-btn::before{transition:none;}',
    '.rcm-report{display:flex;align-items:center;flex-wrap:wrap;gap:4px 8px;margin:12px 0 0;font:500 .9rem/1.45 Manrope,Inter,system-ui,sans-serif;color:var(--text-mid,#3c4a5e);}',
    '.rcm-report svg{width:16px;height:16px;flex:none;color:#b45309;}',
    '.rcm-report a{color:#1a5a8a;font-weight:700;text-decoration:underline;text-underline-offset:2px;}',
    'html[data-theme="dark"] .rcm-report,body.dark-mode .rcm-report{color:#c9d3e1;}',
    'html[data-theme="dark"] .rcm-report a,body.dark-mode .rcm-report a{color:#9cc8f0;}',
    '@media print{.rcm-report,.rcm-share,.rcm-share-panel,.rcm-share-mount,.rcm-share-grid{display:none!important;}}'
  ].join('\n');
  function langSpans(map) {
    // Mirror the guide's 4-language pattern; show whichever language is active now.
    var active = 'en';
    var vis = document.querySelector('[data-lang]:not(.lang-hidden)');
    if (vis) active = vis.getAttribute('data-lang') || 'en';
    if (!document.querySelector('[data-lang="tl"]')) return map.en;
    return ['en', 'tl', 'ceb', 'kap'].map(function (l) {
      return '<span data-lang="' + l + '"' + (l === active ? '' : ' class="lang-hidden"') + '>' + map[l] + '</span>';
    }).join('');
  }

  function popup(href) {
    var w = 620, h = 560;
    var left = (window.screenX || 0) + Math.max(0, (window.outerWidth - w) / 2);
    var top = (window.screenY || 0) + Math.max(0, (window.outerHeight - h) / 3);
    var win = window.open(href, 'rcmshare', 'noopener,noreferrer,width=' + w + ',height=' + h + ',left=' + left + ',top=' + top);
    if (!win) window.open(href, '_blank', 'noopener');
  }


  function announce(root, message) { var live = root.querySelector('[aria-live]'); if (live) live.textContent = message; }
  function copy(btn, data, message) {
    var root = btn.closest('.rcm-share-grid');
    var done = function() {
      announce(root, message || 'Link copied');
      if (!btn.classList.contains('rcm-share-copy')) return;
      clearTimeout(btn._copyTimer); btn.innerHTML = CHECK + langSpans({en:'Copied',tl:'Nakopya',ceb:'Nakopya',kap:'Mekopya'});
      btn._copyTimer = setTimeout(function() { btn.innerHTML = LINK + langSpans({en:'Copy link',tl:'Kopyahin ang link',ceb:'Kopyaha ang link',kap:'Kopyan ing link'}); announce(root, ''); }, 2000);
    };
    function fallback() {
      var focused = document.activeElement, ta = document.createElement('textarea'); ta.value = data.url; ta.readOnly = true;
      ta.style.cssText = 'position:fixed;top:-1000px;opacity:0;'; document.body.appendChild(ta); ta.select();
      var ok = false; try { ok = document.execCommand('copy'); } catch(e) {}
      ta.remove(); if (focused) focused.focus({preventScroll:true});
      if (ok) done(); else { announce(root, 'Copy the link in the dialog.'); window.prompt('Copy this link:', data.url); }
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(data.url).then(done, fallback); else fallback();
  }
  function share(data, root) {
    try { Promise.resolve(navigator.share(data)).catch(function(error) { if (!error || error.name !== 'AbortError') announce(root, 'Sharing is unavailable. Use Copy link or an app below.'); }); }
    catch(e) { announce(root, 'Sharing is unavailable. Use Copy link or an app below.'); }
  }
  function item(n) {
    return '<a class="rcm-share-btn" data-net="'+n.k+'" href="'+escapeHTML(n.h)+'"'+(n.app?'':' target="_blank" rel="noopener noreferrer"')+' style="--rcm-c:'+n.c+'" aria-label="'+(n.k==='email'?'Share by email':'Share on '+n.n)+'" data-tip="'+n.n+'">'+(n.icon||svg(ICON[n.k]))+'</a>';
  }
  function grid(options, label) {
    var g = document.createElement('div'); g.className = 'rcm-share-grid'; g._rcmShareBound = true;
    g.dataset.shareMode = options ? 'custom' : 'page'; g.dataset.shareLabel = label === false ? '0' : '1';
    var initial = payload(options); g.dataset.shareUrl = initial.url; g.dataset.shareTitle = initial.title; g.dataset.shareText = initial.text;
    var nets = networks(initial), extraId = 'rcm-share-extra-'+(++serial);
    g.innerHTML = (label === false ? '' : '<p class="rcm-share-lbl">'+langSpans({en:'Share this page',tl:'Ibahagi ang pahinang ito',ceb:'Ipaambit kini nga panid',kap:'Ibahagi me ing pahinang iti'})+'</p>')+
      (nativeShare?'<button type="button" class="rcm-share-primary" data-net="native">'+MORE+langSpans({en:'Share',tl:'Ibahagi',ceb:'Ipaambit',kap:'Ibahagi'})+'</button>':'')+
      '<button type="button" class="rcm-share-copy" data-net="copy">'+LINK+langSpans({en:'Copy link',tl:'Kopyahin ang link',ceb:'Kopyaha ang link',kap:'Kopyan ing link'})+'</button>'+
      '<p class="rcm-share-or">'+langSpans({en:'Or share to',tl:'O ibahagi sa',ceb:'O ipaambit sa',kap:'O ibahagi king'})+'</p><div class="rcm-share-row">'+nets.slice(0,4).map(item).join('')+
      (nativeShare?'<button type="button" class="rcm-share-btn" data-net="more" data-tip="More" aria-label="More sharing apps" aria-expanded="false" aria-controls="'+extraId+'">'+DOTS+'</button>':'')+
      '<span class="rcm-share-extra" id="'+extraId+'"'+(nativeShare?' hidden':'')+'>'+nets.slice(4).map(item).join('')+'</span></div><span class="rcm-share-sr" role="status" aria-live="polite" aria-atomic="true"></span>';
    function sync() { var current = payload(options); g.dataset.shareUrl = current.url; g.dataset.shareTitle = current.title; g.dataset.shareText = current.text; var n = networks(current); g.querySelectorAll('a[data-net]').forEach(function(a) { var match=n.filter(function(x){return x.k===a.dataset.net;})[0]; if(match)a.href=match.h; }); }
    g.addEventListener('focusin', sync); g.addEventListener('pointerover', sync);
    g.addEventListener('click', function(e) {
      var b = e.target.closest('[data-net]'); if (!b || !g.contains(b)) return;
      sync(); var k=b.dataset.net, data=payload(options);
      g.dispatchEvent(new CustomEvent('rcm:share',{bubbles:true,detail:{target:k,url:data.url}}));
      if (k==='copy') { e.preventDefault(); copy(b,data); }
      else if(k==='native') { e.preventDefault(); share(data,g); }
      else if(k==='more') { e.preventDefault(); var expanded=b.getAttribute('aria-expanded')==='true'; b.setAttribute('aria-expanded',String(!expanded)); g.querySelector('.rcm-share-extra').hidden=expanded; b.dataset.tip=expanded?'More':'Fewer apps'; }
      else if(k==='viber'&&!touch) copy(b,data,'Link copied · paste in Viber');
      else { var n=networks(data).filter(function(x){return x.k===k;})[0]; if(n&&!n.app){e.preventDefault();popup(n.h);} }
    });
    return g;
  }
  // "Report a correction": an email to the site with the page prefilled.
  // The address is assembled here (not written out) to keep it from scrapers.
  function report() {
    var to = ['admin', 'renalcarematters.com'].join('@');
    var href = 'mailto:' + to + '?subject=' + encodeURIComponent('Correction: ' + title) +
      '&body=' + encodeURIComponent('Page: ' + url + '\n\nWhat looks wrong:\n\n\nWhat it should say (and a source, if you have one):\n\n');
    var p = document.createElement('p'); p.className = 'rcm-report';
    p.innerHTML = FLAG + '<span>' + langSpans({ en: 'Spotted an error or out-of-date advice?', tl: 'May nakita kang mali o lumang payo?',
        ceb: 'Nakakita kag sayop o daan nang tambag?', kap: 'Atin kang akit a mali o lumang advice?' }) + '</span>' +
      '<a href="' + href.replace(/"/g, '&quot;') + '">' + langSpans({ en: 'Report a correction', tl: 'Iulat ang mali',
        ceb: 'I-report ang sayop', kap: 'I-report ing mali' }) + '</a>';
    return p;
  }


  function mount(container, options) {
    var g=grid(options, !container.querySelector('.rcm-pane-title'));
    container.appendChild(g); return g;
  }
  function legacyPayload(button) {
    var card = button.closest('.xpl'), thumb = card && card.querySelector('.xpl-thumb');
    var player = document.getElementById('wp');
    return {
      url: button.id==='dd-ix-share'||button.matches('.dv-btn[data-act=share]')?location.href:button.getAttribute('data-share-url') || button.getAttribute('data-url') || button.getAttribute('data-path') || (thumb && thumb.getAttribute('href')) || (button.id==='w-share-link'&&player&&player.dataset.url) || url,
      title: button.getAttribute('data-share-title') || button.getAttribute('data-title') || (thumb&&thumb.getAttribute('data-xpl-title')) || (button.id==='w-share-link'&&player&&player.dataset.title) || title
    };
  }
  var LEGACY = '.xpl-share,.vi-share,.vlb-share,#w-share-link,#dd-ix-share,[data-rcm-share],.dv-btn[data-act="share"]';
  function migrateLegacy() {
    // cloneNode/innerHTML do not retain listeners. Restore cloned blocks with fresh unique IDs.
    document.querySelectorAll('.rcm-share-grid').forEach(function(old) {
      if(old._rcmShareBound)return;
      var data = old.dataset.shareMode === 'page' ? undefined : {url:old.dataset.shareUrl||url,title:old.dataset.shareTitle||title,text:old.dataset.shareText||text};
      old.replaceWith(grid(data,old.dataset.shareLabel !== '0'));
    });
    document.querySelectorAll(LEGACY).forEach(function(b) {
      if (b.closest('.rcm-share-grid') || b.dataset.rcmMigrated) return;
      b.dataset.rcmMigrated='true';
      var host=document.createElement('div'); host.className='rcm-share-mount'; host.dataset.shareOrigin=b.id||b.className||'declarative';
      // Retain the detached legacy element for dynamic video-lightbox data-path updates.
      var initial=legacyPayload(b); b.replaceWith(host); mount(host,function(){return {url:b.id==='dd-ix-share'||b.matches('.dv-btn[data-act=share]')?location.href:b.getAttribute('data-path')||b.getAttribute('data-url')||b.getAttribute('data-share-url')||initial.url,title:b.classList.contains('vlb-share')?(document.querySelector('#vid-lb .vlb-t')||{}).textContent||initial.title:b.getAttribute('data-title')||initial.title,text:initial.text};});
    });
  }
  function init() {
    var st=document.createElement('style');st.id='rcm-share-css';st.textContent=CSS;document.head.appendChild(st);
    window.rcmShare={renderGrid:function(container,options){var g=mount(container,options);container.appendChild(report());return g;},mount:mount,share:share};
    function ensureHero() {
      if(document.getElementById("lc-app"))return; // Finder shares within its facility panel, outside the fixed map canvas.
      var slots=document.querySelectorAll('.rcm-share-slot:not(.rcm-share)');
      if(!document.querySelector('.rcm-share-slot')) {
        var anchor=document.querySelector('.hero-meta')||document.querySelector('h1');
        if(anchor){var next=anchor.nextElementSibling;if(next&&next.classList.contains('hero-tagline'))anchor=next;var slot=document.createElement('div');slot.className='rcm-share-slot';anchor.after(slot);slots=[slot];}
      }
      Array.prototype.forEach.call(slots,function(slot){slot.classList.add('rcm-share');slot.removeAttribute('aria-hidden');slot.innerHTML='';mount(slot);});
    }
    ensureHero();
    var sig=document.querySelector('.glossary-acc,.ref-acc,.dr-card-wrap');
    if(sig){var panel=document.createElement('section');panel.className='rcm-share-panel';panel.setAttribute('aria-label','Share this page');mount(panel);panel.appendChild(report());sig.before(panel);}
    function startMigration() {
    ensureHero();migrateLegacy();
    var queued=false;
    function needsMigration(n) {
      if(n.nodeType!==1)return false;
      if(n.matches('.rcm-share-grid'))return !n._rcmShareBound;
      if(n.closest('.rcm-share-grid'))return false;
      return n.matches(LEGACY+',h1') || !!n.querySelector(LEGACY+',h1') ||
        Array.prototype.some.call(n.querySelectorAll('.rcm-share-grid'),function(g){return !g._rcmShareBound;});
    }
    new MutationObserver(function(records){
      if(queued||!records.some(function(r){return Array.prototype.some.call(r.addedNodes,needsMigration);}))return;
      queued=true;queueMicrotask(function(){queued=false;ensureHero();migrateLegacy();});
    }).observe(document.body,{childList:true,subtree:true});
    }
    if(document.readyState==='complete')startMigration();
    else document.addEventListener('DOMContentLoaded',function(){setTimeout(startMigration,0);},{once:true});
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
