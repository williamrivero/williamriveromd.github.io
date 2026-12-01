/* drug-avail.js — renalcarematters.com (Dec 2026, Dr. Rivero)
 * FDA Philippines registration chips beside the medicines named in a guide.
 *
 * patch_drug_chips.py wraps the first mention of each medicine per section in
 *   <span class="rx" data-rx="<slug>">furosemide</span>        registered (slug = /drugs/<slug>)
 *   <span class="rx" data-rx-nr="<name>">roxadustat</span>     not found in our FDA Philippines registry data
 * Our registry data is a crawl of the FDA Philippines verification portal and may be incomplete, so a name we cannot find
 * gets a neutral "? PH" chip worded "Not found in FDA Philippines registry data (as of <date>)", never "not registered";
 * a regulated dangerous drug (Dangerous Drugs Board list, data/drugs/controlled.json) gets its own wording. A status
 * checked by hand (tools/drugdb/guide_drug_overrides.json: "v" reg/nr) is shown as checked, with its source and date.
 * This script puts a small "PH" button at the end of each marker (its box is reserved from first paint by <style id="rx-css">,
 * so nothing moves) and, on tap / click / Enter, shows a card (a bottom sheet on phones) with the facts from
 * /drugs/availability.json (tools/drugdb/build_drug_availability.py), fetched once, lazily, when the browser is idle.
 * Wording follows the page language (the active #glb-* chip: EN/TL/CEB/KAP). Listen skips the chips (buttons), Notes
 * ignores them (.rcn-ui), the glossary never wraps them (buttons), print hides them. Edit this file, then run
 * patch_drug_chips.py (fingerprints it to assets/drug-avail.<hash>.js). */
(function () {
  'use strict';
  if (window.__rxaOn) return;
  window.__rxaOn = true;
  var marks = document.querySelectorAll('span.rx[data-rx], span.rx[data-rx-nr]');
  if (!marks.length) return;

  var SRC = (document.currentScript && document.currentScript.src) || '';
  var DATA_URL = SRC ? new URL('../drugs/availability.json', SRC).href : '/drugs/availability.json';
  var DRUGS = SRC ? new URL('../drugs/', SRC).href : '/drugs/';

  var T = {
    en: {
      nf: 'Not found in FDA Philippines registry data', tipNf: 'Not found in our FDA Philippines registry data: tap for details',
      nfBody: function (d) { return 'We could not find this medicine in our FDA Philippines registry data (as of ' + d + '). Our data may be incomplete; check the FDA Philippines verification portal or ask your pharmacist.'; },
      ddNf: 'Regulated dangerous drug (PDEA / Dangerous Drugs Board)',
      ddBody: function (d, dd) { return 'This is a regulated dangerous drug in the Philippines (on the Dangerous Drugs Board list' + (dd ? ' as of ' + dd : '') + '; PDEA licensing applies). It is not in our FDA Philippines registry data (as of ' + d + '), but that does not mean it is unavailable: our data may be incomplete. Check the FDA Philippines verification portal or ask your pharmacist.'; },
      vReg: 'Registered with FDA Philippines (checked by hand)', vNr: 'Not registered with FDA Philippines (checked by hand)',
      checked: function (d, src) { return 'Checked on ' + d + ': ' + src + '.'; }, regNo: 'Registration number: ',
      reg: 'Registered with FDA Philippines',
      tipReg: 'Registered with FDA Philippines: tap for details',
      prod: function (p, b) { return p + (p === 1 ? ' registered product' : ' registered products') + (b ? ' from ' + b + (b === 1 ? ' brand' : ' brands') : ''); },
      forms: 'Comes as', rx: 'Needs a doctor’s prescription', otc: 'Available without a prescription',
      mixed: 'Some products need a prescription; some do not', dd: 'Controlled medicine (S2): needs a special prescription',
      pnf: 'Listed in the Philippine National Formulary',
      price: 'Government reference price (DOH Drug Price Reference Index, 2021): ', priceNote: 'Not a pharmacy price.',
      stock: 'Registration does not mean it is in stock at every pharmacy; ask your pharmacist.',
      index: 'See in the Drug Index', ix: 'Check interactions', verify: 'Check the FDA verification portal',
      asof: function (d) { return 'FDA Philippines data as of ' + d + '.'; }, close: 'Close', load: 'Loading…',
      fail: 'The details could not be loaded. Check your connection and try again.'
    },
    tl: {
      nf: 'Hindi nakita sa datos ng rehistro ng FDA Philippines', tipNf: 'Hindi nakita sa aming datos ng rehistro ng FDA Philippines: pindutin para sa detalye',
      nfBody: function (d) { return 'Hindi namin nakita ang gamot na ito sa aming datos ng rehistro ng FDA Philippines (hanggang ' + d + '). Maaaring kulang ang aming datos; suriin sa FDA Philippines verification portal o magtanong sa inyong pharmacist.'; },
      ddNf: 'Reguladong dangerous drug (PDEA / Dangerous Drugs Board)',
      ddBody: function (d, dd) { return 'Ang gamot na ito ay reguladong dangerous drug sa Pilipinas (nasa listahan ng Dangerous Drugs Board' + (dd ? ' hanggang ' + dd : '') + '; kailangan ang lisensya ng PDEA). Wala ito sa aming datos ng rehistro ng FDA Philippines (hanggang ' + d + '), pero hindi ito nangangahulugang hindi ito mabibili: maaaring kulang ang aming datos. Suriin sa FDA Philippines verification portal o magtanong sa inyong pharmacist.'; },
      vReg: 'Rehistrado sa FDA Philippines (sinuri namin)', vNr: 'Hindi rehistrado sa FDA Philippines (sinuri namin)',
      checked: function (d, src) { return 'Sinuri noong ' + d + ': ' + src + '.'; }, regNo: 'Numero ng rehistro: ',
      reg: 'Rehistrado sa FDA Philippines',
      tipReg: 'Rehistrado sa FDA Philippines: pindutin para sa detalye',
      prod: function (p, b) { return p + ' rehistradong produkto' + (b ? ' mula sa ' + b + ' brand' : ''); },
      forms: 'Mga anyo', rx: 'Kailangan ng reseta ng doktor', otc: 'Nabibili kahit walang reseta',
      mixed: 'May mga produktong kailangan ng reseta, may hindi', dd: 'Kontroladong gamot (S2): kailangan ng espesyal na reseta',
      pnf: 'Kasama sa Philippine National Formulary',
      price: 'Presyong sanggunian ng gobyerno (DOH Drug Price Reference Index, 2021): ', priceNote: 'Hindi ito presyo sa botika.',
      stock: 'Ang pagiging rehistrado ay hindi nangangahulugang may stock nito sa bawat botika; magtanong sa inyong pharmacist.',
      index: 'Tingnan sa Drug Index', ix: 'Suriin ang interaksyon ng mga gamot', verify: 'Suriin sa FDA verification portal',
      asof: function (d) { return 'Datos ng FDA Philippines hanggang ' + d + '.'; }, close: 'Isara', load: 'Naglo-load…',
      fail: 'Hindi ma-load ang detalye. Suriin ang inyong koneksyon at subukang muli.'
    },
    ceb: {
      nf: 'Wala makit-i sa datos sa rehistro sa FDA Philippines', tipNf: 'Wala makit-i sa among datos sa rehistro sa FDA Philippines: pindota para sa detalye',
      nfBody: function (d) { return 'Wala namo makit-i kining tambal sa among datos sa rehistro sa FDA Philippines (hangtod ' + d + '). Basin kulang ang among datos; susiha sa FDA Philippines verification portal o pangutan-a ang inyong pharmacist.'; },
      ddNf: 'Regulado nga dangerous drug (PDEA / Dangerous Drugs Board)',
      ddBody: function (d, dd) { return 'Kini nga tambal usa ka regulado nga dangerous drug sa Pilipinas (anaa sa lista sa Dangerous Drugs Board' + (dd ? ' hangtod ' + dd : '') + '; kinahanglan ang lisensya sa PDEA). Wala kini sa among datos sa rehistro sa FDA Philippines (hangtod ' + d + '), apan wala kini magpasabot nga dili kini makuha: basin kulang ang among datos. Susiha sa FDA Philippines verification portal o pangutan-a ang inyong pharmacist.'; },
      vReg: 'Rehistrado sa FDA Philippines (gisusi namo)', vNr: 'Dili rehistrado sa FDA Philippines (gisusi namo)',
      checked: function (d, src) { return 'Gisusi niadtong ' + d + ': ' + src + '.'; }, regNo: 'Numero sa rehistro: ',
      reg: 'Rehistrado sa FDA Philippines',
      tipReg: 'Rehistrado sa FDA Philippines: pindota para sa detalye',
      prod: function (p, b) { return p + ' ka rehistradong produkto' + (b ? ' gikan sa ' + b + ' ka brand' : ''); },
      forms: 'Mga porma', rx: 'Kinahanglan ang reseta sa doktor', otc: 'Mapalit bisan walay reseta',
      mixed: 'Ang ubang produkto nagkinahanglan og reseta, ang uban dili', dd: 'Kontroladong tambal (S2): kinahanglan ang espesyal nga reseta',
      pnf: 'Apil sa Philippine National Formulary',
      price: 'Presyo nga reperensiya sa gobyerno (DOH Drug Price Reference Index, 2021): ', priceNote: 'Dili kini presyo sa botika.',
      stock: 'Ang pagkarehistrado wala magpasabot nga anaay stock niini sa matag botika; pangutan-a ang inyong pharmacist.',
      index: 'Tan-awa sa Drug Index', ix: 'Susiha ang interaksyon sa mga tambal', verify: 'Susiha sa FDA verification portal',
      asof: function (d) { return 'Datos sa FDA Philippines hangtod ' + d + '.'; }, close: 'Isira', load: 'Nag-load…',
      fail: 'Dili ma-load ang detalye. Susiha ang inyong koneksyon ug sulayi pag-usab.'
    },
    kap: {
      nf: 'Ali ya asabsab king data ning rehistru ning FDA Philippines', tipNf: 'Ali ya asabsab king kekaming data ning rehistru ning FDA Philippines: pindutan para king detalye',
      nfBody: function (d) { return 'Ali mi asabsab ing gamut a iti king kekaming data ning rehistru ning FDA Philippines (anggang ' + d + '). Malyaring kulang ing kekaming data; suriin ye king FDA Philippines verification portal o kutnan yu ing pharmacist yu.'; },
      ddNf: 'Reguladung dangerous drug (PDEA / Dangerous Drugs Board)',
      ddBody: function (d, dd) { return 'Ing gamut a iti reguladung dangerous drug king Pilipinas (atiu king listahan ning Dangerous Drugs Board' + (dd ? ' anggang ' + dd : '') + '; kailangan ing lisensya ning PDEA). Ala ya king kekaming data ning rehistru ning FDA Philippines (anggang ' + d + '), oneng e na buri sabyan a ala yang makuang: malyaring kulang ing kekaming data. Suriin ye king FDA Philippines verification portal o kutnan yu ing pharmacist yu.'; },
      vReg: 'Rehistradu king FDA Philippines (sinuri mi)', vNr: 'Ali rehistradu king FDA Philippines (sinuri mi)',
      checked: function (d, src) { return 'Sinuri king ' + d + ': ' + src + '.'; }, regNo: 'Numeru ning rehistru: ',
      reg: 'Rehistradu king FDA Philippines',
      tipReg: 'Rehistradu king FDA Philippines: pindutan para king detalye',
      prod: function (p, b) { return p + ' a rehistradung produktu' + (b ? ' manibat king ' + b + ' a brand' : ''); },
      forms: 'Deng anyu', rx: 'Kailangan ing reseta ning doktor', otc: 'Malyari yang saliwan uli man ala yang reseta',
      mixed: 'Atin produktung mangailangan reseta, atin ali', dd: 'Kontroladung gamut (S2): kailangan ing espesyal a reseta',
      pnf: 'Kayabe king Philippine National Formulary',
      price: 'Presyung sanggunian ning gobyernu (DOH Drug Price Reference Index, 2021): ', priceNote: 'E ini presyu king botika.',
      stock: 'Ing pamagrehistru e na buri sabyan a atin stock king balang botika; kutnan yu ing pharmacist yu.',
      index: 'Lawan king Drug Index', ix: 'Suriin ing interaction da reng gamut', verify: 'Suriin king FDA verification portal',
      asof: function (d) { return 'Data ning FDA Philippines anggang ' + d + '.'; }, close: 'Isara', load: 'Loading…',
      fail: 'E malyari ing detalye. Suriin ye ing koneksyun yu at subukan pasibayu.'
    }
  };

  function lang() {
    var a = document.querySelector('[id^="glb-"].active');
    var l = a ? a.id.slice(4) : 'en';
    return T[l] ? l : 'en';
  }
  function t() { return T[lang()]; }

  var ICON_OK = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M3.2 8.4l3 3 6.6-6.8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var ICON_Q = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><circle cx="8" cy="8" r="6" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M6.1 6.3a1.95 1.95 0 1 1 2.7 1.8c-.5.2-.8.6-.8 1.1v.4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><circle cx="8" cy="11.6" r=".95" fill="currentColor"/></svg>';
  var ICON_NO = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><circle cx="8" cy="8" r="5.6" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4.2 11.8l7.6-7.6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';

  var CSS = '' +
    '.rxa-chip{all:unset;box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;gap:.18em;' +
    'font:700 .72em/1 Inter,Manrope,system-ui,sans-serif;letter-spacing:.02em;width:3.6em;height:1.55em;margin-left:.4em;' +
    'padding:0 .2em;border-radius:999px;vertical-align:.12em;cursor:pointer;-webkit-user-select:none;user-select:none;text-indent:0;text-align:center;white-space:nowrap;' +
    'background:#e3f3e8;color:#17602f;box-shadow:inset 0 0 0 1px #b7dcc3}' +
    '.rxa-chip svg{width:1.05em;height:1.05em;flex:none}' +
    '.rxa-chip.rxa-nf{background:#eef1f5;color:#3f4b5c;box-shadow:inset 0 0 0 1px #cdd5df}' +
    '.rxa-chip.rxa-vnr{background:#fbeedd;color:#7f4407;box-shadow:inset 0 0 0 1px #ecc995}' +
    '.rxa-chip:hover{filter:brightness(.96)}' +
    '.rxa-chip:focus-visible{outline:2px solid #0e5b62;outline-offset:2px}' +
    '[data-theme~="dark"] .rxa-chip{background:#173a25;color:#9be3b3;box-shadow:inset 0 0 0 1px #2f6b45}' +
    '[data-theme~="dark"] .rxa-chip.rxa-nf{background:#2a3546;color:#d3dbe6;box-shadow:inset 0 0 0 1px #4a5a70}' +
    '[data-theme~="dark"] .rxa-chip.rxa-vnr{background:#3b2a12;color:#f3c37e;box-shadow:inset 0 0 0 1px #6e5122}' +
    '[data-theme~="dark"] .rxa-chip:focus-visible{outline-color:#7fd4dc}' +
    '.rxa-card{position:fixed;z-index:100005;box-sizing:border-box;width:min(360px,calc(100vw - 24px));max-height:min(70vh,560px);' +
    'overflow:auto;background:#fff;color:#1e2a38;border-radius:14px;box-shadow:0 12px 40px rgba(16,24,40,.22),0 0 0 1px rgba(16,24,40,.08);' +
    'padding:16px 18px 14px;font:400 15px/1.5 Manrope,system-ui,sans-serif;text-align:left;hyphens:manual;' +
    'opacity:0;transform:translateY(6px);transition:opacity .16s ease,transform .16s ease;visibility:hidden}' +
    '.rxa-card.rxa-open{opacity:1;transform:none;visibility:visible}' +
    '.rxa-card h3{margin:0 34px 2px 0;font:800 17px/1.3 Inter,system-ui,sans-serif;color:#1e2a38}' +
    '.rxa-card .rxa-st{display:flex;align-items:center;gap:6px;margin:0 0 10px;font:700 13.5px/1.35 Inter,system-ui,sans-serif;color:#17602f}' +
    '.rxa-card .rxa-st svg{width:16px;height:16px;flex:none}' +
    '.rxa-card.rxa-isnf .rxa-st{color:#3f4b5c}' +
    '.rxa-card.rxa-isvnr .rxa-st{color:#7f4407}' +
    '.rxa-card ul{margin:0 0 10px;padding:0;list-style:none}' +
    '.rxa-card li{margin:0 0 6px;padding-left:14px;position:relative}' +
    '.rxa-card li::before{content:"";position:absolute;left:2px;top:.62em;width:5px;height:5px;border-radius:50%;background:#5b6b80}' +
    '.rxa-card p{margin:0 0 10px}' +
    '.rxa-card .rxa-note{font-size:13.5px;color:#3f4b5c;background:#f3f6f9;border-radius:10px;padding:8px 10px}' +
    '.rxa-card .rxa-src{font-size:12.5px;color:#4a5568;margin:8px 0 0}' +
    '.rxa-card .rxa-links{display:flex;flex-wrap:wrap;gap:8px;margin-top:4px}' +
    '.rxa-card .rxa-links a{display:inline-flex;align-items:center;min-height:36px;padding:0 12px;border-radius:999px;' +
    'font:700 13.5px/1 Inter,system-ui,sans-serif;text-decoration:none;color:#fff;background:#0e5b62}' +
    '.rxa-card .rxa-links a.rxa-sec{background:transparent;color:#0e5b62;box-shadow:inset 0 0 0 1.5px #0e5b62}' +
    '.rxa-card .rxa-links a:focus-visible,.rxa-card .rxa-x:focus-visible{outline:2px solid #1f3864;outline-offset:2px}' +
    '.rxa-card .rxa-x{all:unset;box-sizing:border-box;position:absolute;top:8px;right:8px;width:36px;height:36px;border-radius:50%;' +
    'display:flex;align-items:center;justify-content:center;cursor:pointer;color:#3f4b5c}' +
    '.rxa-card .rxa-x:hover{background:#eef2f6}' +
    '.rxa-card .rxa-x svg{width:18px;height:18px}' +
    '[data-theme~="dark"] .rxa-card{background:#1a2535;color:#e8edf4;box-shadow:0 12px 40px rgba(0,0,0,.5),0 0 0 1px rgba(255,255,255,.1)}' +
    '[data-theme~="dark"] .rxa-card h3{color:#f2f5f9}' +
    '[data-theme~="dark"] .rxa-card .rxa-st{color:#9be3b3}' +
    '[data-theme~="dark"] .rxa-card.rxa-isnf .rxa-st{color:#d3dbe6}' +
    '[data-theme~="dark"] .rxa-card.rxa-isvnr .rxa-st{color:#f3c37e}' +
    '[data-theme~="dark"] .rxa-card li::before{background:#9ba6b8}' +
    '[data-theme~="dark"] .rxa-card .rxa-note{background:#223047;color:#d3dbe6}' +
    '[data-theme~="dark"] .rxa-card .rxa-src{color:#b8c2d0}' +
    '[data-theme~="dark"] .rxa-card .rxa-links a{background:#7fd4dc;color:#0b2a2e}' +
    '[data-theme~="dark"] .rxa-card .rxa-links a.rxa-sec{background:transparent;color:#7fd4dc;box-shadow:inset 0 0 0 1.5px #7fd4dc}' +
    '[data-theme~="dark"] .rxa-card .rxa-x{color:#d3dbe6}' +
    '[data-theme~="dark"] .rxa-card .rxa-x:hover{background:#223047}' +
    '[data-theme~="dark"] .rxa-card .rxa-links a:focus-visible,[data-theme~="dark"] .rxa-card .rxa-x:focus-visible{outline-color:#f2f5f9}' +
    '@media (max-width:640px){.rxa-card{left:0!important;right:0;top:auto!important;bottom:0;width:100%;max-height:75vh;' +
    'border-radius:16px 16px 0 0;padding:18px 18px calc(16px + env(safe-area-inset-bottom));transform:translateY(16px)}' +
    '.rxa-card.rxa-open{transform:none}}' +
    '@media (prefers-reduced-motion:reduce){.rxa-card{transition:none;transform:none}}' +
    '@media print{.rxa-chip,.rxa-card{display:none!important}}';

  var st = document.createElement('style');
  st.id = 'rxa-css';
  st.textContent = CSS;
  document.head.appendChild(st);

  // Chip state: 'ok' registered (or checked by hand as registered), 'nf' not found in our registry data (neutral),
  // 'vnr' checked by hand as not registered. Not-found markers start as 'nf'; restate() applies hand-checked statuses
  // once the data has loaded (the chip keeps its width, so nothing moves).
  function state(btn) { return btn.getAttribute('data-st'); }
  function setState(btn, st) {
    btn.setAttribute('data-st', st);
    btn.classList.toggle('rxa-nf', st === 'nf');
    btn.classList.toggle('rxa-vnr', st === 'vnr');
    btn.innerHTML = (st === 'ok' ? ICON_OK : st === 'vnr' ? ICON_NO : ICON_Q) + '<span aria-hidden="true">PH</span>';
    label(btn);
  }
  function tip(btn) {
    var L = t(), st = state(btn);
    return st === 'ok' ? (btn.classList.contains('rxa-nr') ? L.vReg : L.tipReg) : st === 'vnr' ? L.vNr : L.tipNf;
  }
  function label(btn) {
    var name = btn.getAttribute('data-name');
    btn.setAttribute('aria-label', name + ': ' + tip(btn));
    btn.title = tip(btn);
  }
  function entry(btn, d) {
    var k = btn.getAttribute('data-k');
    if (!d) return null;
    var e = btn.classList.contains('rxa-nr') ? d.nr && d.nr[k] : d.r && d.r[k];
    return typeof e === 'string' ? { n: e } : e;
  }
  function restate(d) {
    chips.forEach(function (b) {
      var e = entry(b, d) || {};
      var st = e.v === 'reg' ? 'ok' : e.v === 'nr' ? 'vnr' : (b.classList.contains('rxa-nr') ? 'nf' : 'ok');
      if (st !== state(b)) setState(b, st);
    });
  }

  // Draw every chip in one pass (the head style already reserves each box), then drop the reservation.
  var chips = [];
  for (var i = 0; i < marks.length; i++) {
    var m = marks[i];
    if (m.querySelector('.rxa-chip')) continue;
    var nr = m.hasAttribute('data-rx-nr');
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'rxa-chip rcn-ui no-print' + (nr ? ' rxa-nr' : '');   // rxa-nr = the marker kind (not-found name)
    b.setAttribute('data-k', nr ? m.getAttribute('data-rx-nr') : m.getAttribute('data-rx'));
    b.setAttribute('data-name', (m.textContent || '').trim());
    b.setAttribute('aria-haspopup', 'dialog');
    setState(b, nr ? 'nf' : 'ok');
    m.appendChild(b);   // inside the marker: .rx is nowrap, so the chip never wraps away from its name
    chips.push(b);
  }
  document.documentElement.classList.add('rxa-on');

  // Language changes: the header chips (clicked directly or by the floating switch) flip their "active" class.
  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('[id^="glb-"]')) setTimeout(function () {
      chips.forEach(label);
      if (openBtn) render(openBtn);
    }, 0);
  }, true);

  // ── data ──
  var data = null, loading = null, failed = false;
  function load() {
    if (data) return Promise.resolve(data);
    if (!loading) loading = fetch(DATA_URL, { credentials: 'omit' }).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.json();
    }).then(function (j) { data = j; failed = false; restate(j); return j; }, function (err) { loading = null; failed = true; throw err; });
    return loading;
  }
  var idle = window.requestIdleCallback || function (f) { return setTimeout(f, 1500); };
  idle(function () { load().catch(function () {}); }, { timeout: 4000 });

  var MONTHS = {
    en: ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
    fil: ['Enero', 'Pebrero', 'Marso', 'Abril', 'Mayo', 'Hunyo', 'Hulyo', 'Agosto', 'Setyembre', 'Oktubre', 'Nobyembre', 'Disyembre']
  };
  function usDate(iso) {          // "November 16, 2026" (the Filipino month names in TL / CEB / KAP)
    if (!iso) return '';
    var p = iso.split('-');
    var M = MONTHS[lang() === 'en' ? 'en' : 'fil'];
    return M[+p[1] - 1] + ' ' + (+p[2]) + ', ' + p[0];
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  // ── card ──
  var card = document.createElement('div');
  card.className = 'rxa-card rcn-ui no-print';
  card.setAttribute('role', 'dialog');
  card.setAttribute('aria-modal', 'false');
  card.setAttribute('aria-labelledby', 'rxa-h');
  card.tabIndex = -1;
  document.body.appendChild(card);
  var openBtn = null;
  var X = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>';

  function render(btn) {
    var L = t(), nr = btn.classList.contains('rxa-nr'), k = btn.getAttribute('data-k');
    var name = btn.getAttribute('data-name');
    var h = '<button type="button" class="rxa-x" aria-label="' + esc(L.close) + '">' + X + '</button>';
    card.classList.remove('rxa-isnf', 'rxa-isvnr');
    if (!data) {
      card.innerHTML = h + '<h3 id="rxa-h">' + esc(name) + '</h3><p>' + esc(failed ? L.fail : L.load) + '</p>';
      return;
    }
    var date = usDate(data.asOf);
    var e = entry(btn, data) || { n: name };
    var verifyLink = '<a href="https://verification.fda.gov.ph/" target="_blank" rel="noopener">' + esc(L.verify) + '</a>';
    var checked = e.v ? '<p class="rxa-src">' + esc(L.checked(usDate(e.vd), e.vs)) +
      (e.vu ? ' <a href="' + esc(e.vu) + '" target="_blank" rel="noopener">' + esc(e.vu.replace(/^https?:\/\//, '')) + '</a>' : '') + '</p>' : '';
    var vlines = (e.vr ? '<li>' + esc(L.regNo + e.vr) + '</li>' : '') + (e.vn ? '<li>' + esc(e.vn) + '</li>' : '');
    if (nr || e.v === 'nr') {
      var head = h + '<h3 id="rxa-h">' + esc(e.n || name) + '</h3>';
      if (e.v === 'reg') {
        card.innerHTML = head + '<div class="rxa-st">' + ICON_OK + '<span>' + esc(L.vReg) + '</span></div>' +
          (vlines ? '<ul>' + vlines + '</ul>' : '') + '<p class="rxa-note">' + esc(L.stock) + '</p>' +
          '<div class="rxa-links">' + verifyLink + '</div>' + checked;
      } else if (e.v === 'nr') {
        card.classList.add('rxa-isvnr');
        card.innerHTML = head + '<div class="rxa-st">' + ICON_NO + '<span>' + esc(L.vNr) + '</span></div>' +
          (vlines ? '<ul>' + vlines + '</ul>' : '') + '<div class="rxa-links">' + verifyLink + '</div>' + checked;
      } else {
        card.classList.add('rxa-isnf');
        card.innerHTML = head + '<div class="rxa-st">' + ICON_Q + '<span>' + esc(e.dd ? L.ddNf : L.nf) + '</span></div>' +
          '<p>' + esc(e.dd ? L.ddBody(date, usDate(data.ddAsOf)) : L.nfBody(date)) + '</p>' +
          '<div class="rxa-links">' + verifyLink + '</div>';
      }
      return;
    }
    var d = e;
    var items = [];
    if (d.p) items.push(L.prod(d.p, d.b || 0));
    if (d.f && d.f.length) items.push(L.forms + ': ' + d.f.join(', '));
    if (d.dd) items.push(L.dd); else if (d.d && L[d.d]) items.push(L[d.d]);
    if (d.pnf) items.push(L.pnf);
    if (d.pr) items.push(L.price + d.pr + '. ' + L.priceNote);
    card.innerHTML = h + '<h3 id="rxa-h">' + esc(d.n || name) + '</h3>' +
      '<div class="rxa-st">' + ICON_OK + '<span>' + esc(L.reg) + '</span></div>' +
      '<ul>' + items.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + vlines + '</ul>' +
      '<p class="rxa-note">' + esc(L.stock) + '</p>' +
      '<div class="rxa-links"><a href="' + esc(DRUGS + k) + '">' + esc(L.index) + '</a>' +
      '<a class="rxa-sec" href="' + esc(DRUGS + 'interactions?d=' + encodeURIComponent(k)) + '">' + esc(L.ix) + '</a></div>' +
      '<p class="rxa-src">' + esc(L.asof(date)) + '</p>' + checked;
  }

  function place(btn) {
    if (window.matchMedia('(max-width:640px)').matches) { card.style.left = ''; card.style.top = ''; card.style.maxHeight = ''; return; }
    var r = btn.getBoundingClientRect(), vw = document.documentElement.clientWidth, vh = window.innerHeight;
    var below = vh - r.bottom - 20, above = r.top - 20;
    card.style.maxHeight = '';
    var hh = card.offsetHeight;
    var down = hh <= below || below >= above;               // never cover the chip: shrink (scroll) the card instead
    if (hh > (down ? below : above)) { card.style.maxHeight = Math.max(160, down ? below : above) + 'px'; hh = card.offsetHeight; }
    var w = card.offsetWidth;
    card.style.left = Math.min(Math.max(12, r.left + r.width / 2 - w / 2), vw - w - 12) + 'px';
    card.style.top = (down ? r.bottom + 8 : r.top - hh - 8) + 'px';
  }

  function open(btn) {
    if (openBtn === btn) return close(true);
    if (openBtn) openBtn.setAttribute('aria-expanded', 'false');
    openBtn = btn;
    btn.setAttribute('aria-expanded', 'true');
    render(btn);
    place(btn);
    card.classList.add('rxa-open');
    card.focus({ preventScroll: true });
    if (!data) load().then(function () { if (openBtn === btn) { render(btn); place(btn); } },
      function () { if (openBtn === btn) { render(btn); place(btn); } });
  }
  function close(refocus) {
    if (!openBtn) return;
    var b = openBtn;
    openBtn = null;
    b.setAttribute('aria-expanded', 'false');
    card.classList.remove('rxa-open');
    if (refocus) b.focus({ preventScroll: true });
  }

  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.rxa-chip');
    if (b) { e.preventDefault(); e.stopPropagation(); open(b); return; }
    if (e.target.closest && e.target.closest('.rxa-x')) { close(true); return; }
    if (openBtn && !card.contains(e.target)) close(false);
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && openBtn) close(true); });
  var raf = 0;
  function follow() {
    if (!openBtn || raf) return;
    raf = requestAnimationFrame(function () {
      raf = 0;
      if (!openBtn) return;
      var r = openBtn.getBoundingClientRect();
      if (r.bottom < 0 || r.top > window.innerHeight || !r.width) close(false); else place(openBtn);
    });
  }
  window.addEventListener('scroll', follow, { passive: true });
  window.addEventListener('resize', follow);
})();
