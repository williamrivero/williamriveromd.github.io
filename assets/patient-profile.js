/* Explicitly opted-in demographics only. Clinical calculator inputs stay separate. */
(function () {
  'use strict';
  if (document.getElementById('rcm-remember-patient')) return;
  var key = 'rcm-patient-profile', fields = {}, mode, anchor;
  function byId(id) { return document.getElementById(id); }
  if (byId('ms-patient')) {
    mode = 'scheduler'; fields = { name: byId('ms-patient'), dob: byId('ms-dob'), patientId: byId('ms-patient-id'), sex: byId('ms-sex') };
    anchor = byId('ms-remember-clinician').closest('label');
  } else if (byId('hp-n-patient')) {
    mode = 'handout'; fields.name = byId('hp-n-patient'); anchor = fields.name.nextElementSibling;
  } else {
    mode = 'calculator';
    fields.age = document.querySelector('input[id$="-age"]');
    fields.sex = document.querySelector('select[id$="-sex"]');
    anchor = document.querySelector('.calc-wrap, .calculator, main');
    if ((!fields.age && !fields.sex) || !anchor) return;
  }
  Object.keys(fields).forEach(function (k) { if (!fields[k]) delete fields[k]; });
  var box = document.createElement('div'); box.className = 'no-print';
  box.style.cssText = 'margin:12px 0;font-size:14px;line-height:1.5';
  box.innerHTML = '<label style="display:flex;align-items:center;gap:8px"><input type="checkbox" id="rcm-remember-patient"> Remember patient demographics on this browser</label>' +
    '<p style="margin:6px 0">Shares compatible name, date of birth, patient ID, age and sex fields across Med Scheduler, handouts and calculators. Use only on a trusted browser; anyone using this browser profile can see saved details. Labs, measurements, medicines and instructions are not saved in this profile.</p>' +
    '<button type="button" id="rcm-forget-patient">Forget saved patient</button><p id="rcm-patient-profile-status" role="status" style="margin:6px 0"></p>';
  if (mode === 'calculator') anchor.insertBefore(box, anchor.firstChild);
  else anchor.parentNode.insertBefore(box, anchor);
  var remember = byId('rcm-remember-patient'), status = byId('rcm-patient-profile-status');
  function read() {
    try {
      var p = JSON.parse(localStorage.getItem(key) || 'null');
      if (!p || p.version !== 1) return null;
      var clean = { version: 1 };
      ['name','dob','patientId','age','sex'].forEach(function (k) { clean[k] = typeof p[k] === 'string' ? p[k].slice(0,160) : ''; });
      return clean;
    } catch (error) { return null; }
  }
  function ageOf(dob) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(dob || '')) return '';
    var birth = new Date(dob+'T12:00:00'), now = new Date();
    if (!Number.isFinite(birth.getTime()) || birth > now) return '';
    return String(now.getFullYear()-birth.getFullYear()-((now.getMonth()<birth.getMonth() || (now.getMonth()===birth.getMonth() && now.getDate()<birth.getDate()))?1:0));
  }
  function sex(v) { v=String(v||'').toLowerCase();return /^(m|male)$/.test(v)?'male':/^(f|female)$/.test(v)?'female':''; }
  function sample(el) { return window.__rcmSampleActive || (el && el.hasAttribute('data-rcm-sample')); }
  function forget() {
    localStorage.removeItem(key);
    // Remove older calculator demographic copies while preserving its clinical measurements.
    try {
      var legacy = JSON.parse(localStorage.getItem('wgmr-rx-patient') || 'null');
      if (legacy && typeof legacy === 'object' && !Array.isArray(legacy)) {
        delete legacy.age; delete legacy.sex;
        localStorage.setItem('wgmr-rx-patient', JSON.stringify(legacy));
      }
    } catch (error) { /* The shared profile has already been removed. */ }
  }
  function save(changedKey) {
    if (sample()) return;
    var old = read(), p = old || { version:1, name:'',dob:'',patientId:'',age:'',sex:'' };
    if (fields.name && old && fields.name.value.trim() !== old.name.trim()) p = { version:1,name:'',dob:'',patientId:'',age:'',sex:'' };
    Object.keys(fields).forEach(function (k) { if ((!changedKey || changedKey === k) && !sample(fields[k])) p[k] = fields[k].value.slice(0,160); });
    p.sex = sex(p.sex);
    if (fields.dob) p.age = ageOf(p.dob);
    else if (fields.age && p.dob && p.age !== ageOf(p.dob)) p.dob = '';
    try { localStorage.setItem(key, JSON.stringify(p));status.textContent = 'Patient demographics saved on this browser.'; }
    catch (error) { remember.checked = false;status.textContent = 'This browser could not save patient details. Current form entries are kept.'; }
  }
  var p = read(), conflict = p && fields.name && fields.name.value.trim() && fields.name.value.trim() !== p.name.trim();
  if (p && !conflict) {
    remember.checked = true;
    Object.keys(fields).forEach(function (k) {
      var el = fields[k], value = k === 'age' && p.dob ? ageOf(p.dob) : p[k];
      if (!value || el.value.trim() || sample(el)) return;
      if (k === 'sex' && el.tagName === 'SELECT') {
        var option = Array.from(el.options).find(function (o) { return sex(o.value) === sex(value) && sex(value); });
        if (!option) return; value = option.value;
      }
      if (k === 'age' && (!Number.isFinite(+value) || (el.min && +value<+el.min) || (el.max && +value>+el.max))) return;
      el.value = value; el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}));
    });
    status.textContent = 'Saved patient demographics available'+(p.name?': '+p.name:'.');
  } else if (conflict) status.textContent = 'This form already names a different patient. Existing entries were kept; remembering is off for this form.';
  remember.addEventListener('change',function () {
    if (remember.checked) save();
    else { try {forget();status.textContent='Saved patient profile removed. Current form entries are kept.';}catch(error){status.textContent='Could not remove the saved patient. Clear this site’s browser data to remove it.';} }
  });
  Object.keys(fields).forEach(function (k) { ['input','change'].forEach(function (event) {
    fields[k].addEventListener(event,function () { if(remember.checked&&!sample(fields[k]))save(k); });
  }); });
  byId('rcm-forget-patient').addEventListener('click',function () {
    try {forget();remember.checked=false;status.textContent='Saved patient profile removed. Current form entries are kept.';}
    catch(error){status.textContent='Could not remove the saved patient. Clear this site’s browser data to remove it.';}
  });
})();
