(function () {
  'use strict';
  if (window.rcmHumanCheck) return;
  var loading;
  function api() {
    if (window.turnstile) return Promise.resolve(window.turnstile);
    if (!loading) loading = new Promise(function (resolve, reject) {
      window.rcmHumanReady = function () { resolve(window.turnstile); };
      var s = document.createElement('script');
      s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=rcmHumanReady';
      s.async = true; s.onerror = reject; document.head.appendChild(s);
    });
    return loading;
  }
  window.rcmHumanCheck = function (holder, key, message, noun) {
    var widget = null, token = null, error = null, timer, fallbackText;
    var hint = document.createElement('p'); hint.className = 'hint'; hint.hidden = true;
    hint.textContent = 'Opened from Viber or Messenger? Open this page in Chrome or Safari. Using an ad blocker or Private DNS? Pause it for this page.';
    holder.after(hint);
    function fail(code) {
      token = null; error = String(code || 'timeout').slice(0, 100); hint.hidden = false;
      if (message && message.isConnected) {
        message.classList.add('info'); message.hidden = false;
        fallbackText = "The quick human check couldn't load on this device. You can still send your " + (noun || 'rating') + '; it will be checked by hand.';
        message.textContent = fallbackText;
      }
    }
    function arm() { clearTimeout(timer); timer = setTimeout(function () { if (!current()) fail(error || 'timeout'); }, 12000); }
    function current() {
      try { if (widget != null && window.turnstile) return window.turnstile.getResponse(widget) || token; } catch (e) {}
      return token;
    }
    if (key) {
      arm();
      api().then(function (ts) {
        widget = ts.render(holder, { sitekey: key, size: 'flexible', appearance: 'interaction-only', 'refresh-expired': 'auto', theme: 'auto',
          callback: function (t) { token = t; error = null; clearTimeout(timer); hint.hidden = true;
            if (message && message.textContent === fallbackText) { message.textContent = ""; message.classList.remove("info"); message.hidden = true; } },
          'expired-callback': function () { token = null; arm(); },
          'error-callback': function (code) { fail(code); },
          'timeout-callback': function () { fail('timeout'); }
        });
      }).catch(function () { fail('load-error'); });
    }
    return {
      payload: function () { var t = current(); return { turnstile: t || null, ts_err: t ? null : error }; },
      reset: function () { token = null; error = null; if (key) arm(); try { if (widget != null) window.turnstile.reset(widget); } catch (e) { fail('reset-error'); } },
      move: function (target, msg) { target.appendChild(holder); target.appendChild(hint); message = msg; if (error) fail(error); }
    };
  };
})();
