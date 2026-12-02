(function () {
  'use strict';
  var form = document.getElementById('physician-feedback-form');
  if (!form) return;
  var started = Date.now(), widget = null, ready = false, configured = false;
  var message = document.getElementById('pf-message'), submit = form.querySelector('[type=submit]');
  var email = ['admin', 'renalcarematters.com'].join('@');
  var deletion = document.getElementById('pf-deletion');
  deletion.href = 'mailto:' + email; deletion.textContent = email;
  var today = new Date();
  form.elements.month.max = today.getFullYear() + '-' + String(today.getMonth() + 1).padStart(2, '0');
  document.getElementById('pf-reply').addEventListener('change', function () {
    var contact = document.getElementById('pf-contact'); contact.hidden = !this.checked; contact.disabled = !this.checked;
    if (!this.checked) { form.elements.name.value = ''; form.elements.contact.value = ''; }
  });
  function humanCheck(key) {
    window.rcmPhysicianTsReady = function () {
      widget = window.turnstile.render('#pf-turnstile', { sitekey: key });
    };
    var s = document.createElement('script');
    s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=rcmPhysicianTsReady';
    s.async = true; s.onerror = function () { message.textContent = 'The human check could not load. Please reload and try again.'; };
    document.head.appendChild(s);
  }
  form.closest('details').addEventListener('toggle', function () {
    if (!this.open || ready) return;
    ready = true; submit.disabled = true;
    fetch('/api/physician-feedback').then(function (r) { if (!r.ok) throw new Error(); return r.json(); }).then(function (j) {
      configured = true; submit.disabled = false; if (j.turnstile) humanCheck(j.turnstile);
    }).catch(function () { ready = false; message.textContent = 'Private feedback is unavailable right now. Please try again later.'; });
  });
  var errors = { too_fast: 'Please take a moment before sending.', fields: 'Choose where you were seen and who is answering.', ratings: 'Choose Overall care and use ratings from 1 to 5.', month: 'Choose a valid visit month that is not in the future.', length: 'Please keep your answers within the stated limits.', links: 'Please remove links from your answers.', contact: 'Enter an email address or mobile number, or leave it blank.', human_check: 'Please complete the human check and try again.', limit: 'Up to three submissions are allowed per connection each day. Please try again tomorrow.' };
  form.addEventListener('submit', function (e) {
    e.preventDefault(); if (!configured || submit.disabled || !form.reportValidity()) return;
    var b = Object.fromEntries(new FormData(form).entries());
    b.reply = form.elements.reply.checked; b.elapsed = Date.now() - started;
    if (widget != null && window.turnstile) b.turnstile = window.turnstile.getResponse(widget);
    submit.disabled = true; message.textContent = 'Sending privately…';
    fetch('/api/physician-feedback', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(b) }).then(function (r) { return r.json().then(function (j) { if (!r.ok || !j.ok) throw new Error(errors[j.error] || 'Could not send your feedback. Please try again.'); }); }).then(function () {
      form.reset(); document.getElementById('pf-contact').hidden = true; document.getElementById('pf-contact').disabled = true;
      message.textContent = 'Thank you. I received your feedback privately. It will never be posted.'; started = Date.now();
    }).catch(function (err) { message.textContent = err.message || 'Could not send. Please try again.'; }).finally(function () { submit.disabled = false; if (widget != null && window.turnstile) window.turnstile.reset(widget); });
  });
})();
