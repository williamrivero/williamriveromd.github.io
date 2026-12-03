/* Optional browser-local clinician profile. Never stores patient or medication data. */
(function () {
  'use strict';
  var remember = document.getElementById('ms-remember-clinician');
  if (!remember) return;
  var key = 'wgmr-ms-clinician', names = ['clinician', 'clinic', 'contact'];
  var status = document.getElementById('ms-clinician-storage-status');
  function field(name) { return document.getElementById('ms-' + name); }
  function save() {
    var profile = { version: 1 };
    names.forEach(function (name) { profile[name] = field(name).value.slice(0, 160); });
    try {
      localStorage.setItem(key, JSON.stringify(profile));
      localStorage.removeItem('rcm-hp-remember');
      localStorage.removeItem('rcm-hp-clinician');
      status.textContent = 'Clinician details saved on this browser.';
    } catch (error) {
      remember.checked = false;
      status.textContent = 'This browser could not save clinician details. Your entries are still available for this visit.';
    }
  }
  function forget(clearFields) {
    try {
      localStorage.removeItem(key);
      localStorage.removeItem('rcm-hp-remember');
      localStorage.removeItem('rcm-hp-clinician');
      remember.checked = false;
      if (clearFields) names.forEach(function (name) {
        field(name).value = '';
        field(name).dispatchEvent(new Event('input', { bubbles: true }));
      });
      status.textContent = 'Saved clinician details removed from this browser.';
    } catch (error) {
      status.textContent = 'This browser could not remove saved details. Clear this site’s data in browser settings to remove them.';
    }
  }
  try {
    var profile = JSON.parse(localStorage.getItem(key) || 'null');
    if (profile && profile.version === 1 && names.every(function (name) { return typeof profile[name] === 'string'; })) {
      names.forEach(function (name) { field(name).value = profile[name].slice(0, 160); });
      remember.checked = true;
      status.textContent = 'Saved clinician details restored from this browser.';
    }
  } catch (error) { /* Storage may be disabled; the form still works. */ }
  remember.addEventListener('change', function () {
    if (remember.checked) save(); else forget(false);
  });
  names.forEach(function (name) {
    field(name).addEventListener('input', function () { if (remember.checked) save(); });
  });
  document.getElementById('ms-forget-clinician').addEventListener('click', function () { forget(true); });
})();
