/* Lazy facility details. No data or network requests at module evaluation. */
window.RCMLocatorCard = function(context) {
  var confirmationSerial = 0;
  function cardNextSteps(c) {
    var {services, esc} = context();
    var notes = {hospitals:"Ask about outpatient schedules, referrals and PhilHealth coverage.",laboratories:"Ask about the tests you need, preparation, sample requirements and fees.",blood:"Ask about the blood service you need, referral and requirements.",ambulance:"Call the provider to arrange transport. This directory does not dispatch an ambulance.",cancer:"Ask about the test or treatment, a doctor's request if needed, preparation, fees and PhilHealth coverage.",abtc:"Go the same day after an animal bite or scratch, after washing the wound with soap and running water. Bring any vaccine record you have and ask about the full vaccine schedule.",hiv:"Ask about clinic hours, what to bring and PhilHealth requirements. Your visit and results are confidential.",asc:"Ask about the procedure, referral, tests needed beforehand, fees and PhilHealth coverage.",tbdots:"Contact the center about TB screening, treatment and PhilHealth requirements before traveling.",hd:"Ask about the schedule and shift, hepatitis results, latest labs, your dialysis prescription, and PhilHealth or HMO requirements.",pd:"Ask about PD training, supplies, follow-up, and the documents needed for enrollment. Ask about the PhilHealth package and coverage.",kt:"TB checks are part of transplant evaluation. Ask about nearby TB-DOTS screening and treatment. Ask about referral and work-up documents and the PhilHealth contract. Ask for the transplant coordinator and the appointment process.",yakap:"Contact the clinic about registration steps and available services. Bring identification and ask which registration documents are required.",gamot:"Ask which medicines are in stock, and which ID and prescription to bring.","assist-local":"Ask about requirements and residency rules before traveling. Requirements: " + (c.requirements || c.req || "Not published. Ask the office which documents to bring.")};
    return '<section class="lc-grp lc-before"><h3><span aria-hidden="true">✓</span> Before you go</h3><ul>' + services(c).map(function(t) { return '<li>' + esc(notes[t]) + '</li>'; }).join("") + '</ul></section><div class="lc-tools" data-center="' + esc(c.id) + '"><button type="button" class="lc-linkbtn" data-act="connected">Connected help / Near this center</button></div>';
  }
  function shareCenter(c) {
    var {services, displayName, allowedTypes, state, copy} = context();
    var url = new URL(location.href); url.searchParams.set("c",c.id); url.searchParams.delete("card");
    url.searchParams.set("show",Array.from(new Set(allowedTypes().filter(function(t) { return state[t]; }).concat(services(c)))).join(","));
    var payload = {title:displayName(c),url:url.href};
    if (navigator.share) { try { Promise.resolve(navigator.share(payload)).catch(function(error) { if (error.name !== "AbortError") copy(payload.url,"Link copied"); }); } catch (e) { copy(payload.url,"Link copied"); } }
    else copy(payload.url,"Link copied");
  }
  function publicContactAllowed(c) {
    return !!(c.public_contact_source_url && c.public_contact_source_name && !/google|maps\.app|goo\.gl/i.test(c.public_contact_source_url + c.public_contact_source_name));
  }
  function publicContacts(c) {
    var {esc, safeLink} = context();
    var ov = c.ov_website && !c.public_website ? '<p class="lc-ovweb">Website: ' + safeLink(c.ov_website, c.ov_website.replace(/^https?:\/\/(www\.)?/i,"").replace(/\/$/,"")) + ' <span class="lc-prec">(from Overture Maps Places)</span></p>' : "";
    if (!publicContactAllowed(c)) return ov;
    return ov + '<div class="lc-public-contacts">' + (c.public_website ? safeLink(c.public_website,"Website or social page") : "") + (c.public_phone ? '<p>Additional phone: ' + (window.LocatorPhone ? window.LocatorPhone.splitPhoneNumbers(c.public_phone) : [c.public_phone]).map(function(raw) { return phoneHtml(phoneValue(raw,c)); }).join('<br>') + '</p>' : '') + (c.public_email ? '<p>Additional email: ' + esc(c.public_email) + '</p>' : '') + '<p>Contact source: ' + safeLink(c.public_contact_source_url,c.public_contact_source_name) + '</p></div>';
  }
  function listedDate(value) {
    var text = String(value || "").trim(), m, y, month, day;
    if ((m = /^(\d{4})-(\d{2})-(\d{2})(?:T.*)?$/.exec(text))) { y=+m[1]; month=+m[2]; day=+m[3]; }
    else if ((m = /^(\d{1,2})\/(\d{1,2})\/(\d{4})$/.exec(text))) { y=+m[3]; month=+m[1]; day=+m[2]; }
    else return null;
    var date = new Date(Date.UTC(y,month-1,day));
    return date.getUTCFullYear() === y && date.getUTCMonth() === month-1 && date.getUTCDate() === day ? date : null;
  }
  function listedStatus(expiry, today) {
    var end = listedDate(expiry), now = today || new Date();
    var current = typeof now === "string" ? listedDate(now) : new Date(Date.UTC(now.getFullYear(),now.getMonth(),now.getDate()));
    var days = end && current ? (end-current)/86400000 : null;
    return {date:end ? context().fmtDate(end.toISOString().slice(0,10)) : context().fmtDate(expiry || ""), expired:days !== null && days < 0, due:days !== null && days >= 0 && days <= 60};
  }
  function confirmationChip(c, label, expiry, doh, today) {
    // Quiet fact line (Dec 7 2026, William: repeated "Confirm" prompts lessened trust). Only an ended listing gets a caution.
    var {esc} = context();
    var status = listedStatus(expiry,today);
    var title = status.expired ? label + " · listed until " + status.date : label + (status.date ? " · " + (doh ? "valid until " : "until ") + status.date : "");
    return '<p class="lc-confirm-chip' + (status.expired ? ' lc-confirm-caution' : '') + '">' + esc(title) + '</p>';
  }
  function licenseHtml(c) {
    var {NHFR_TYPES, services, TYPE_NAMES, zLabel} = context();
    if (c._type === "assist-local") return "";
    // A merged card is licensed when any of its listings is the DOH-licensed record.
    var lic = [c].concat(c._optional || []).find(function(r) { return r.doh_licensed === true || r.license_label === "DOH-licensed (NHFR)"; }), licensed = !!lic;
    var covered = services(c).some(function(t) { return /^(hd|pd|kt|hospitals|laboratories|blood|ambulance)$/.test(t); });
    var doh = !covered ? "" : licensed ? confirmationChip(lic,"DOH-licensed (NHFR)",lic.license_validity,true) : '<p>DOH license: Not listed in this extract</p>';
    var records = [c].concat(c._optional || [], c._zRecord ? [c._zRecord] : []);
    var ph = services(c).filter(function(t) { return /^(hd|pd|kt|yakap|gamot|tbdots|abtc|hiv|asc|cancer)$/.test(t); }).map(function(t) {
      var record = records.find(function(r) { return r._type === t || !r._type && (t === 'hd' && !r.z || r.z && (t === 'pd' || t === 'kt')); });
      if (!record) return confirmationChip(Object.assign({},c,{source_date:'',accredited_until:''}), 'PhilHealth-accredited · ' + TYPE_NAMES[t], '', false);
      if (record.supplied_by && t === 'hd') return '<p>Accredited for hemodialysis · reported to Renal Care Matters, ' + context().fmtDate(record.supplied_date) + '.</p>';
      if (record.philhealth_accredited === false) return '<p>PhilHealth accreditation not listed · ' + TYPE_NAMES[t] + '</p>';
      return confirmationChip(record, 'PhilHealth-accredited · ' + TYPE_NAMES[t], record.accredited_until || (!record._type ? record.a : '') || '', false);
    }).join('');
    if (!ph && (c.philhealth_accredited === false || NHFR_TYPES.indexOf(c._type) >= 0)) ph = c._type === 'hospitals' ? '' : '<p>PhilHealth accreditation not listed</p>';
    return '<div class="lc-license">' + doh + ph + '</div>';
  }
  function optionalCard(c) {
    var {NHFR_TYPES, META, ZMETA, typeMeta, services, esc, safeLink, displayName, markerColors, markerSvg, badgesHtml, buildingPin, located, directionsAddress, approximateExplanation, precText, exactAddressRequest, zNote, TYPE_NAMES, PROGRAM_URLS, homeLookup, uniq, EVERY, zSourceLine, sourceLine, reportHref, allowedTypes, state, copy, address, zLabel, fmtDate, SITE, today, actionIcon} = context(); return editorialCard(c); }
  function sectionHtml(title, icon, body, cls) {
    return body ? '<section class="lc-grp ' + (cls || '') + '"><h3><span aria-hidden="true">' + icon + '</span> ' + title + '</h3>' + body + '</section>' : '';
  }
  function facilityType(c) {
    var {NHFR_TYPES, META, ZMETA, typeMeta, services, esc, safeLink, displayName, markerColors, markerSvg, badgesHtml, buildingPin, located, directionsAddress, approximateExplanation, precText, exactAddressRequest, zNote, TYPE_NAMES, PROGRAM_URLS, homeLookup, uniq, EVERY, zSourceLine, sourceLine, reportHref, allowedTypes, state, copy, address, zLabel, fmtDate, SITE, today, actionIcon} = context(); return c._type === "assist-local" ? c._sub || "assist-local" : context().markerType ? context().markerType(c) : services(c)[0] || "hd"; }
  function editorialHeader(c) {
    var {esc, displayName, formatAddress, markerColors, markerSvg, badgesHtml, favoriteButton} = context();
    var type = facilityType(c); if (type === "hd" && c.g === "G") type = "hd-public"; var color = "var(--lc-marker-" + (markerColors[type] ? type : "hd") + ")";
    return '<header class="lc-facility-header" style="--lc-type-color:' + color + '">' + markerSvg(type) + '<div><h2 class="lc-cn">' + esc(displayName(c)) + '</h2><p class="lc-locality">' + esc(formatAddress([c.m || c.c,c.r].filter(Boolean).join(' · '))) + '</p><div class="lc-badges">' + badgesHtml(c) + '</div>' + '</div>' + favoriteButton(c) + '</header>';
  }
  function editorialCard(c) {
    var {META, ZMETA, typeMeta, services, esc, safeLink, displayName, buildingPin, located, directionsAddress, approximateExplanation, precText, exactAddressRequest, zNote, TYPE_NAMES, PROGRAM_URLS, homeLookup, uniq, EVERY, zSourceLine, sourceLine, reportHref} = context();
    var data = contacts(c), meta = Object.assign({},typeMeta[c._type] || {},c._meta || {});
    var descriptions = {hd:'In-center hemodialysis treatment.',pd:'Peritoneal dialysis training, supplies and follow-up.',kt:'Kidney transplant evaluation and care.',yakap:'YAKAP: primary care consultations, covered tests and referrals.',gamot:'GAMOT: covered outpatient medicines.',tbdots:'TB-DOTS: tuberculosis screening and treatment.',cancer:'Cancer screening and care under PhilHealth.',abtc:'Animal bite treatment: wound care and rabies vaccine under the PhilHealth Animal Bite Package. After a bite or scratch, go the same day.',hiv:'HIV care hub: confidential testing, treatment and follow-up under the PhilHealth outpatient HIV package. Your health information is protected by law (Republic Act 11166).',asc:'Ambulatory surgical clinic: same-day procedures without an overnight stay. Some create dialysis access (AV fistula); ask whether they do vascular access surgery.',hospitals:'Hospital care.',laboratories:'Clinical laboratory testing.',blood:'Blood services.',ambulance:'Ambulance services; contact the provider to arrange transport.', 'assist-local':'Medical assistance.'};
    var precision = !located(c) ? 'Location not mapped' : buildingPin(c) ? 'Exact' : c.q === 'street' ? 'Street' : c.q === 'barangay' ? 'Barangay center' : 'Town center';
    var contact = data.phones.concat(data.unresolvedPhones).map(function(t) { return '<p>' + phoneHtml(t) + '</p>'; }).join('') + data.emails.map(function(value) { return '<p>' + esc(value) + '</p>'; }).join('');
    if (!data.phones.length && !data.unresolvedPhones.length && !c._pending) contact = '<p>Phone not published - use email or visit</p>' + contact;
    var facts = [['Ownership',c.ownership || (c.sector === 'P' || c.g === 'P' ? 'Private' : c.sector === 'G' || c.g === 'G' ? 'Government' : c.sector)],['Bed capacity (as published)',c.bed_capacity],['Hours',c.hours],['Facility category',c.category || c.facility_type]];
    var cancerRec = [c].concat(c._optional || []).find(function(r) { return r._type === 'cancer' || r.type === 'cancer'; });
    var programs = services(c).map(function(t) { if (t === 'cancer' && cancerRec) return (cancerRec.treatment ? '<p>Cancer treatment facility under the PhilHealth cancer package.</p>' : '') + ((cancerRec.tests || []).length ? '<p>PhilHealth-accredited cancer screening tests: ' + esc(cancerRec.tests.join(', ')) + '.</p>' : ''); return '<p>' + esc(descriptions[t] || TYPE_NAMES[t]) + '</p>'; }).join('') + facts.filter(function(f) { return f[1]; }).map(function(f) { return '<p>' + f[0] + ': ' + esc(f[1]) + '</p>'; }).join('');
    var sup = [c].concat(c._optional || []).find(function(r) { return r.supplied_by; });
    if (sup) programs += '<p><strong>' + esc(sup.unit || 'Hemodialysis unit') + (sup.stations ? ' · ' + esc(sup.stations) + ' hemodialysis stations' : '') + '.</strong></p>' + (sup.stations_note ? '<p>' + esc(sup.stations_note) + '.</p>' : '') + (sup.hep && sup.hep.length ? '<p><strong>Accepts patients with hepatitis ' + esc(sup.hep.join(' and ')) + '.</strong> Bring your latest hepatitis results and ask about the schedule for your shift.</p>' : '');
    var dohRec = [c].concat(c._optional || []).find(function(r) { return r.doh_2025; }), dk = dohRec && dohRec.doh_2025;
    // Hospital cards carry the hospital's own row in the DOH 2025 licensed-hospitals list and link the Finder dialysis listings at that hospital (Dec 14 2026).
    var inCard = [c].concat(c._optional || []).map(function(r) { return r.id; });
    var hosRec = [c].concat(c._optional || []).find(function(r) { return r.hospital_dialysis; }), hd2 = hosRec && hosRec.hospital_dialysis;
    var dohList = safeLink('https://drive.google.com/drive/folders/1q4Vya9yJ8r5hoNqMDNQqTJKiQ0mS4Xgn','DOH licensed-hospitals list') + ', license year 2025';
    var kinds = {philhealth:'PhilHealth-accredited hemodialysis center', nhfr:'DOH-licensed dialysis clinic (DOH health facility registry)', doh:'hospital dialysis service (DOH 2025 licensed-hospitals list)', reported:'hospital hemodialysis unit (reported to Renal Care Matters)'};
    var openLink = function(id, name) { return '<a href="' + esc(location.pathname + '?c=' + encodeURIComponent(id) + '&show=hd,hospitals') + '" data-open-card="' + esc(id) + '">' + esc(displayName({n:name})) + '</a>'; };
    var placeName = function(v) { return v ? ', ' + esc(context().formatAddress ? context().formatAddress(v) : v) : ''; };
    if (hd2) {
      programs += '<p><strong>Hemodialysis at this hospital</strong></p>' + (hd2.s.length === 1 ? '<p>' + esc(hd2.s[0]) + ' dialysis stations · ' + dohList + '.</p>' : hd2.s.length > 1 ? '<p>' + esc(hd2.s.join(' or ')) + ' dialysis stations: rows of the ' + dohList + ', differ. Ask the unit for its current number.</p>' : '<p>Dialysis is among this hospital\u2019s licensed add-on services in the ' + dohList + ' (no station count given).</p>');
      programs += (hd2.l || []).filter(function(l) { return inCard.indexOf(l[0]) < 0; }).map(function(l) { return '<p>Dialysis listing in the Finder: ' + openLink(l[0], l[1]) + placeName(l[2]) + ' · ' + esc(kinds[l[3]] || 'hemodialysis listing') + '.</p>'; }).join('');
      programs += (hd2.o || []).filter(function(l) { return inCard.indexOf(l[0]) < 0; }).map(function(l) { return '<p>Same name, other address: ' + openLink(l[0], l[1]) + placeName(l[2]) + ' · ' + esc(kinds[l[3]] || 'hemodialysis listing') + '. It has its own card.</p>'; }).join('');
      if (!dk) programs += '<p>Call the hospital to check that the dialysis unit is open, which shifts have room, the current number of stations, and whether PhilHealth covers your sessions there.</p>';
    }
    var hdHos = [c].concat(c._optional || []).map(function(r) { return r.dialysis_hospital; }).find(function(h) { return h && inCard.indexOf(h.id) < 0; });
    if (hdHos && !hd2) programs += hdHos.other ? '<p>Same name as a hospital at another address: ' + openLink(hdHos.id, hdHos.n) + placeName(hdHos.c) + '. This center has its own address and card; ask the hospital whether it runs this unit.</p>' : '<p>Hospital: ' + openLink(hdHos.id, hdHos.n) + ' · hospital level, emergency room and hospital contacts are on its card.</p>';
    if (dk) programs += (hd2 ? '' : '<p><strong>Hospital dialysis service' + (dk.stations ? ' · ' + esc(dk.stations) + ' dialysis stations' : '') + '.</strong></p>') + (dk.stations_note ? '<p>' + esc(dk.stations_note) + '.</p>' : '') + '<p><strong>Listed in the DOH 2025 licensed-hospitals list; confirm before visiting.</strong> Call the hospital to check that the dialysis unit is open, which shifts have room, and whether PhilHealth covers your sessions there.</p>' + (dk.provider && /dialys|renal|kidney|nephr|hemo|fresenius|braun|avitum/i.test(dk.provider) ? '<p>Dialysis provider named in the DOH list: ' + esc(dk.provider) + '</p>' : '');
    var dst = !dk && !sup && !hd2 && [c].concat(c._optional || []).find(function(r) { return r.doh_2025_stations; });
    if (dst) programs += '<p><strong>' + esc(dst.doh_2025_stations.stations) + ' dialysis stations</strong> (DOH 2025 licensed-hospitals list; ask the unit for its current number).</p>';
    if (services(c).indexOf("hospitals") >= 0 && services(c).indexOf("hd") < 0 && !hd2) {
      programs += '<p><strong>Ask the hospital about hemodialysis.</strong>' + (c.hospital_level === "Level 3" ? ' Level 3 hospitals provide dialysis: hemodialysis, peritoneal dialysis, or both.' : '') + '</p>';
    }
    if (c.hospital_level) programs += '<p>Hospital level: ' + esc(c.hospital_level) + ' · ' + safeLink('https://nhfr.doh.gov.ph/VActivefacilitiesList','DOH NHFR, December 3, 2026 export') + '</p>';
    // Nephrology fellowship training: hospitals named on PSN's public list (data/locator/nephrology-training.json).
    var training = context().trainingOf && context().trainingOf(c), trainingList = context().TRAINING;
    if (training) programs += '<p><strong>Nephrology fellowship training:</strong> ' + (training.length > 1 ? 'adult and pediatric' : training[0] === 'peds' ? 'pediatric' : 'adult') + ' · ' + safeLink(trainingList.source, 'PSN list of accredited institutions') + ', which shows accreditation dates only through ' + esc(trainingList.through.slice(0,4)) + '.</p>';
    // Emergency room: DOH AO 2012-0012 requires emergency services in every licensed Level 1, 2 and 3 hospital.
    if (/^Level [123]$/.test(c.hospital_level || '')) programs += '<p><strong>Emergency room:</strong> DOH licensing requires emergency services in every Level 1, 2 and 3 hospital (Administrative Order 2012-0012). What the ER can handle differs by level; Level 2 and 3 hospitals add intensive care. For a life-threatening emergency, call 911 or go to the nearest hospital.</p>';
    if (c.prc_categories) programs += '<p>PRC directory category: ' + esc(c.prc_categories.join('; ')) + '</p>';
    programs += services(c).filter(function(t) { return PROGRAM_URLS[t]; }).map(function(t) { return '<p>' + safeLink(PROGRAM_URLS[t], 'Program information · ' + TYPE_NAMES[t]) + '</p>'; }).join('');
    if (c.z) programs += '<p>' + esc(zNote(c)) + '</p>';
    if (c._type === 'assist-local') programs += '<p>' + esc(c.service_confirmed ? 'Published medical-assistance service.' : 'Office contact.') + '</p><p>Residency rules: ' + esc(c.eligibility || c.elig || 'Ask the office.') + '</p>';
    if (c._type === 'assist-local') {
      programs += '<p>Assistance programs may pause during election periods.</p>' + (c.service_url || c.svc_url || c.charter_url ? safeLink(c.service_url || c.svc_url || c.charter_url,'Service information') : '');
      var cities = homeLookup.length ? homeLookup.map(function(row) { return row.lgu; }) : uniq(EVERY.filter(function(v) { return v._type === 'assist-local'; }),'m');
      programs += '<label for="lc-home-city">Choose your city or municipality</label><select class="lc-sel" id="lc-home-city"><option value="">Choose your city or municipality</option>' + cities.map(function(city) { return '<option>' + esc(city) + '</option>'; }).join('') + '</select><div id="lc-home-results"></div>';
    }
    var source = sup ? "https://nhfr.doh.gov.ph/VActivefacilitiesList" : c.source_url || (c.source_kind === "nhfr" ? c.source : "") || meta.source_url || (c.z && ZMETA ? ZMETA.source : !c._type ? META.source : '');
    var dates = [meta.published || meta.export_date,meta.extracted || meta.export_date,c.checked].filter(Boolean).map(context().fmtDate).join(' · ');
    var dohSrc = dk ? safeLink('https://drive.google.com/drive/folders/1q4Vya9yJ8r5hoNqMDNQqTJKiQ0mS4Xgn','DOH licensed hospitals, 2025 (eFOI release)') + ' · license year 2025 (January 1 to December 31, 2025)<p>' + (dohRec.facility_id ? 'Address, phone and map point: ' + safeLink('https://nhfr.doh.gov.ph/VActivefacilitiesList','DOH NHFR hospital record') + ' · December 3, 2026' : 'No DOH NHFR hospital record matched, so this entry has no map pin') + '. Not in the PhilHealth freestanding-clinic list.</p>' : '';
    var provenance = dk && !sup ? dohSrc : sup ? safeLink(source,'DOH NHFR hospital record') + ' (address, phone, map point) · December 3, 2026<p>Unit details (accreditation, stations, hepatitis B and C): reported to Renal Care Matters, ' + esc(context().fmtDate(sup.supplied_date)) + '. Not in the PhilHealth freestanding-clinic list.</p>' : (source ? safeLink(source,meta.source_name || meta.source || (c._type ? 'Published facility list' : 'PhilHealth list')) : '') + (dates ? ' · ' + esc(dates) : !c._type ? esc(c.z ? zSourceLine() : sourceLine()) : '');
    if (hd2 && !dk) provenance += '<p>Dialysis stations: ' + safeLink('https://drive.google.com/drive/folders/1q4Vya9yJ8r5hoNqMDNQqTJKiQ0mS4Xgn','DOH licensed hospitals, 2025 (eFOI release)') + ' · license year 2025 (January 1 to December 31, 2025).</p>';
    provenance += [c.source_page ? 'Page: ' + c.source_page : '',c.source_record || c.source_number || c.source_row ? 'Entry: ' + (c.source_record || c.source_number || c.source_row) : ''].filter(Boolean).map(function(v) { return '<p>' + esc(v) + '</p>'; }).join('');
    if (c.prc_source_url) provenance += '<p>' + safeLink(c.prc_source_url,'Philippine Red Cross blood bank directory') + ' · Checked ' + esc(context().fmtDate(c.prc_checked)) + '</p>';
    return '<div class="lc-cardtop"><button type="button" class="lc-back" data-act="back">✕ Close details</button></div>' + editorialHeader(c) + panelActions(c) + licenseHtml(c) +
      '<section data-detail-id="' + esc(c.id) + '" class="lc-published-details"' + (c._type ? ' style="height:560px;overflow:auto;contain:layout"' : '') + '>' +
      sectionHtml('Address','⌖','<p class="lc-addr">' + esc(directionsAddress(c)) + '</p><span class="lc-precision-chip">' + precision + '</span>' + approximateExplanation(c) + '<p class="lc-prec">' + esc(precText(c)) + '</p>') +
      (c._pending ? '<p role="status">Loading details</p>' : '') + sectionHtml('Contact','☎',contact + publicContacts(c)) + sectionHtml('Services/programs','✚',programs) +
      cardNextSteps(c) + (c.k ? '<p>' + esc(c.k) + '</p>' : '') + (c.z && c.h ? '<div class="lc-hospital-context" id="lc-hospital-context"></div>' : '') +
      '<div class="lc-expanded-context"></div>' + sectionHtml('Source & date','◷',(provenance ? 'Published: ' + provenance : '') + '<p class="lc-small">Details from official published lists. Call ahead before your visit.</p>', 'lc-src') + (function(ask){ var label = ask ? 'Send a correction or address' : 'Report a correction'; return sectionHtml(ask ? 'Help improve this listing' : 'Report a correction','✎', ask + '<a class="lc-btn" aria-label="' + label + ' for ' + esc(displayName(c)) + '" href="' + esc(reportHref(c)) + '">' + label + '</a>'); })(exactAddressRequest(c)) + '</section>';
  }
  function phoneValue(raw, c, dial) {
    var original = String(raw || ""), normalized = window.normalizePhone ? window.normalizePhone(original, c.m || c.c, c.p) : null;
    var main = original.split(/\s+(?:to|loc\.?|local|ext\.?)\s*/i)[0].replace(/\D/g, ""), legacy = main.match(/^(?:630?2|02|2)?([2-9]\d{6})$/);
    var migrated = (c.phone_migrations || []).find(function(value) { return legacy && value.legacy === legacy[1] || main === value.tel.replace(/\D/g, ""); });
    if (migrated) { var display = "+63 2 " + migrated.tel.slice(4,8) + " " + migrated.tel.slice(8); return [display + (normalized && normalized.local ? " · " + normalized.local : ""),migrated.tel,original,"Historical migration; active line unverified."]; }
    if (normalized) return [normalized.displayText, normalized.tel, original, normalized.migrated ? normalized.note : undefined];
    var stored = (c.phone_overrides || []).find(function(value) { return value.original === original && /^\+63\d{9,10}$/.test(value.phone_tel || ""); });
    if (stored) return [stored.phone_display_text || stored.phone_display, stored.phone_tel, original];
    // Offline fallback uses only an already-published international dial value.
    var published = String(dial || original).replace(/[ ()-]/g, "");
    return [original, /^\+63\d{9,10}$/.test(published) ? published : null, original];
  }
  function phoneHtml(t) {
    var {esc} = context();
    var numeric = !String(t[0]).replace(/\b(?:loc(?:al)?s?|ext(?:ension)?s?|x|to|or)\b/gi, "").replace(/[\d\s+().,;:/&|–—-]/g, "");
    if (!t[1] && !numeric) return '<span>' + esc(t[0]) + '</span>';
    return '<span title="' + esc('As published: ' + (t[2] || t[0])) + '">' + esc(t[0]) + '</span>' + (!t[1] && /^\+63 2 \d{3} \d{4}$/.test(t[0]) ? '<small class="lc-phone-published">Old 7-digit Manila number</small>' : '');
  }
  function dirLinks(c) {
    var {displayName, buildingPin, directionsAddress, address} = context();
    var label = displayName(c), addr = directionsAddress(c);
    var withCoords = buildingPin(c), ll = c.y + "," + c.x;
    return [["Google Maps", "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent(withCoords ? ll : label + ", " + addr)],
      ["Apple Maps", "https://maps.apple.com/?q=" + encodeURIComponent(label) + "&address=" + encodeURIComponent(addr) + (withCoords ? "&ll=" + encodeURIComponent(ll) : "")],
      ["Waze", "https://waze.com/ul?" + (withCoords ? "ll=" + encodeURIComponent(ll) : "q=" + encodeURIComponent(label + ", " + addr)) + "&navigate=yes"]];
  }
  function directionsChooser(c, compact) {
    var {esc, displayName, buildingPin, directionsAddress, actionIcon} = context();
    if (!directionsAddress(c) && !buildingPin(c)) return "";
    return '<details class="lc-map-choice' + (compact ? ' lc-map-compact' : '') + '"><summary class="lc-btn lc-directions" data-testid="locator-details-directions" aria-label="Directions to ' + esc(displayName(c)) + '">' + actionIcon("directions") + (compact ? '' : ' Directions') + '</summary><div class="lc-map-options">' + dirLinks(c).map(function(d) {
      return '<a class="lc-btn" data-map-choice="' + d[0] + '" href="' + esc(d[1]) + '" target="_blank" rel="noopener" aria-label="Open ' + d[0] + ' for ' + esc(displayName(c)) + '">' + d[0] + '</a>';
    }).join("") + streetViewOption(c) + '</div></details>';
  }
  function streetViewOption(c) {
    var {esc, displayName, buildingPin, directionsAddress} = context();
    var coordinate = Number.isFinite(c.y) && Number.isFinite(c.x) && Math.abs(c.y) <= 90 && Math.abs(c.x) <= 180;
    var nearby = coordinate && (buildingPin(c) || c.q === 'street');
    var label = nearby ? 'Nearby Street View' : 'Find Street View';
    var url = nearby ? 'https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=' + encodeURIComponent(c.y + ',' + c.x)
      : 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(displayName(c) + ', ' + directionsAddress(c));
    var note = nearby ? (buildingPin(c) ? '' : 'This pin marks a street, not a verified entrance. ') + 'Opens the nearest available panorama; it may be indoors or away from the entrance.'
      : 'Find this facility in Google Maps, then open Street View if available. An approximate pin does not identify the entrance.';
    return '<a class="lc-btn" data-map-choice="Street View" href="' + esc(url) + '" target="_blank" rel="noopener" aria-label="' + esc(label + ' for ' + displayName(c)) + '">' + label + '</a><p class="lc-small">' + note + '</p>';
  }
  function panelActions(c) {
    var {esc, displayName, actionIcon} = context();
    var data = contacts(c), name = esc(displayName(c));
    return '<nav class="lc-panel-actions" aria-label="Center actions" data-center="' + esc(c.id) + '" data-panel-actions="' + esc(c.id) + '">' +
      (data.phones.length === 1 ? '<a class="lc-btn lc-call" data-testid="locator-details-call" aria-label="Call ' + name + '" href="tel:' + esc(data.phones[0][1]) + '" title="' + esc(data.phones[0][0] + ' · Published: ' + data.phones[0][2]) + '">' + actionIcon("call") + ' Call</a>' : '') +
      (data.phones.length > 1 ? '<details class="lc-more-numbers"><summary class="lc-btn lc-call" data-testid="locator-details-call" aria-label="Choose a phone number to call ' + name + '">' + actionIcon('call') + ' Call <span aria-hidden="true">⌄</span></summary><div class="lc-map-options">' + data.phones.map(function(t) { return '<a class="lc-btn" aria-label="Call ' + name + ' at ' + esc(t[0]) + '" href="tel:' + esc(t[1]) + '">' + phoneHtml(t) + '</a>'; }).join('') + '</div></details>' : '') +
      directionsChooser(c,false) + data.emails.slice(0,1).map(function(email) { return '<a class="lc-btn" aria-label="Email ' + name + ' at ' + esc(email) + '" href="' + esc('mailto:' + email) + '">' + actionIcon("email") + ' Email</a>'; }).join('') +
      '<button type="button" class="lc-btn" data-act="share" data-testid="locator-details-share" aria-label="Share ' + name + '">' + actionIcon("share") + ' Share</button></nav>';
  }
  function contactBlock(c) {
    var {META, ZMETA, displayName, address, zLabel, fmtDate, SITE, today} = context();
    var lines = [displayName(c), address(c)];
    var data = contacts(c), ph = data.phones.concat(data.unresolvedPhones).map(function (t) { return t[0] + (t[3] ? " (" + t[3] + ")" : ""); });
    if (ph.length) lines.push("Phone: " + ph.join(" / "));
    var em = (c.e || []).map(function (e) { return e[0]; });
    if (em.length) lines.push("Email: " + em.join(" / "));
    if (c.supplied_by) { lines.push("Hospital-based hemodialysis unit" + (c.stations ? ", " + c.stations + " stations" : "") + (c.hep && c.hep.length ? "; accepts hepatitis " + c.hep.join(" and ") + " patients" : "") + "; accredited for hemodialysis (reported " + fmtDate(c.supplied_date) + ")", SITE + "?c=" + c.id); return lines.join("\n"); }
    if (c.philhealth_accredited === false) { lines.push("DOH-licensed; PhilHealth accreditation not listed", SITE + "?c=" + c.id); return lines.join("\n"); }
    if (c.z) {
      lines.push(zLabel(c) + " (PhilHealth list as of " + fmtDate(ZMETA.as_of) + "). Ask for the Z Benefits coordinator.");
      lines.push(SITE + "?c=" + c.id);
      return lines.join("\n");
    }
    if (c.philhealth_accredited === false) { lines.push("DOH-licensed; PhilHealth accreditation not listed", SITE + "?c=" + c.id); return lines.join("\n"); }
    lines.push(c.a < today
      ? "PhilHealth-accredited freestanding dialysis clinic, listed through " + fmtDate(c.a) + "; renewal not yet shown (PhilHealth list as of " + fmtDate(META.as_of) + ")"
      : "PhilHealth-accredited freestanding dialysis clinic until " + fmtDate(c.a) + " (PhilHealth list as of " + fmtDate(META.as_of) + ")");
    lines.push(SITE + "?c=" + c.id);
    return lines.join("\n");
  }
  function contacts(c) {
    var phones = [], unresolvedPhones = [], seen = new Set();
    var split = window.LocatorPhone ? window.LocatorPhone.splitPhoneNumbers : function(raw) { return String(raw || "").split(/\s*[;\n/,|&]\s*|\s+or\s+/i); };
    var entries = [];
    // A merged facility card lists every source list's numbers (Dec 7 2026).
    [c].concat(c._optional || []).forEach(function(r) {
      (r.t || []).forEach(function(t) { entries.push([t[0],t[1]]); });
      if (r.phone) entries.push([r.phone,null]);
    });
    if (publicContactAllowed(c) && c.public_phone) entries.push([c.public_phone,null]);
    if (!window.LocatorPhone) {
      var originals = entries.map(function(entry) { return String(entry[0] || ""); });
      (c.phone_overrides || []).forEach(function(value) {
        if (value.original && originals.some(function(raw) { return raw.indexOf(value.original) >= 0; })) entries.push([value.original,value.phone_tel]);
      });
    }
    entries.forEach(function(entry) {
      split(entry[0]).forEach(function(raw) {
        var value = phoneValue(raw,c,entry[1]), key = (value[1] || "") + "|" + value[0];
        if (seen.has(key) && value[1] && !value[3]) phones.forEach(function(t) { if (t[1] === value[1]) t[3] = undefined; }); // another list already publishes the 8-digit number
        if (!key || !/\d/.test(value[0]) || seen.has(key)) return;
        seen.add(key); (value[1] ? phones : unresolvedPhones).push(value);
      });
    });
    var emails = [];
    [c].concat(c._optional || []).forEach(function(r) {
      (r.e || []).forEach(function(e) { if (e[1]) emails.push(e[0]); });
      if (r.email) emails.push(r.email);
    });
    return {phones:phones, unresolvedPhones:unresolvedPhones, emails:Array.from(new Set(emails)).filter(function(v) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v); })};
  }
  return {cardNextSteps, shareCenter, publicContacts, listedDate, listedStatus, confirmationChip, licenseHtml, optionalCard, sectionHtml, facilityType, editorialHeader, editorialCard, phoneValue, phoneHtml, dirLinks, directionsChooser, panelActions, contactBlock, contacts};
};
