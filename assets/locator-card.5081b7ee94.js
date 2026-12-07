/* Lazy facility details. No data or network requests at module evaluation. */
window.RCMLocatorCard = function(context) {
  var confirmationSerial = 0;
  function cardNextSteps(c) {
    var {services, esc} = context();
    var notes = {hospitals:"Call the hospital to ask whether hemodialysis is available, whether it accepts outpatients, and about schedules, referrals and PhilHealth coverage.",laboratories:"Call ahead to confirm the requested tests, preparation, sample requirements and fees.",blood:"Call ahead to confirm the requested blood service, referral and requirements.",ambulance:"Call the provider to confirm coverage, availability and arrangements. This directory does not dispatch an ambulance.",cancer:"Call ahead to confirm the test or treatment, a doctor's request if needed, preparation, fees and PhilHealth coverage.",abtc:"Go the same day after an animal bite or scratch, after washing the wound with soap and running water. Bring any vaccine record you have and ask about the full vaccine schedule.",hiv:"Call ahead to ask about clinic hours, what to bring and PhilHealth requirements. Your visit and results are confidential.",asc:"Call ahead to confirm the procedure, referral, tests needed beforehand, fees and PhilHealth coverage.",tbdots:"Contact the center about TB screening, treatment and PhilHealth requirements before traveling.",hd:"Confirm the schedule and shift. Ask about hepatitis results, latest labs, your dialysis prescription, and PhilHealth or HMO requirements.",pd:"Ask about PD training, supplies, follow-up, and the documents needed for enrollment. Confirm the contracted package and coverage.",kt:"TB checks are part of transplant evaluation. Ask about nearby TB-DOTS screening and treatment. Ask about referral and work-up documents and the PhilHealth contract. Confirm the coordinator’s contact and appointment process.",yakap:"Contact the clinic about registration steps and available services. Bring identification and ask which registration documents are required.",gamot:"Confirm dispensing requirements and medicine availability. Ask which ID and prescription to bring.","assist-local":"Confirm requirements and residency rules before traveling. Requirements: " + (c.requirements || c.req || "Not published. Ask the office which documents to bring.")};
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
    if (!publicContactAllowed(c)) return "";
    return '<div class="lc-public-contacts">' + (c.public_website ? safeLink(c.public_website,"Website or social page") : "") + (c.public_phone ? '<p>Additional phone: ' + (window.LocatorPhone ? window.LocatorPhone.splitPhoneNumbers(c.public_phone) : [c.public_phone]).map(function(raw) { return phoneHtml(phoneValue(raw,c)); }).join('<br>') + '</p>' : '') + (c.public_email ? '<p>Additional email: ' + esc(c.public_email) + '</p>' : '') + '<p>Contact source: ' + safeLink(c.public_contact_source_url,c.public_contact_source_name) + '</p></div>';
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
    var {META, ZMETA, typeMeta, esc, safeLink, displayName, copy} = context();
    var status = listedStatus(expiry,today), meta = Object.assign({},typeMeta[c._type] || {},c._meta || {});
    var sourceDate = doh ? c.license_source_date || c.nhfr_source_date || meta.export_date || (META.nhfr || {}).export_date : c.source_date || c.list_date || meta.published || meta.as_of || (c.z ? ZMETA : META).as_of;
    var date = listedStatus(sourceDate).date || "date not published", id = "lc-confirm-" + (++confirmationSerial);
    var title = status.expired ? label + " · Listed " + (doh ? "DOH license" : "accreditation") + " ended " + status.date : label + (status.date ? " · " + (doh ? "valid " : "") + status.date : "");
    var data = contacts(c), name = esc(displayName(c));
    var actions = data.phones.map(function(t) { return '<a class="lc-btn" href="tel:' + esc(t[1]) + '" aria-label="Call ' + name + '">Call ' + esc(t[0]) + '</a>'; }).join("") + data.emails.map(function(email) { return '<a class="lc-btn" href="mailto:' + esc(email) + '" aria-label="Email ' + name + '">Email</a>'; }).join("");
    var copy = doh ? "DOH license, validity as published. DOH license list date: " + date + ". For DOH licensing, check with the DOH regional office. Call or email the facility to confirm its DOH license is current." : "PhilHealth publishes its compiled list about once a year (this one: " + date + "), so newer renewals may not show yet. Call or email the facility to confirm its accreditation is current. For DOH licensing, check with the DOH regional office.";
    return '<div class="lc-confirm-chip' + (status.expired ? ' lc-confirm-caution' : '') + '"><span>' + esc(title) + (status.due ? ' <small class="lc-renewal">· Renewal due</small>' : '') + '</span><button type="button" class="lc-confirm-toggle" aria-expanded="false" aria-controls="' + id + '" aria-label="' + esc((status.expired ? 'Ask the facility if renewed' : "Confirm it's current") + ': ' + label + ' at ' + displayName(c)) + '">' + (status.expired ? 'Ask the facility if renewed' : "Confirm it's current") + '</button><div class="lc-confirm-popover" id="' + id + '" role="region" aria-label="Confirm current listing" hidden><button type="button" class="lc-btn lc-confirm-close">Close<span class="lc-sr-only"> current listing information</span></button><p>' + esc(copy) + '</p><div class="lc-confirm-actions">' + actions + '</div>' + safeLink("https://www.philhealth.gov.ph/partners/providers/facilities/accredited/","PhilHealth accreditation page") + safeLink("https://nhfr.doh.gov.ph/VActivefacilitiesList","DOH NHFR page") + '</div></div>';
  }
  function licenseHtml(c) {
    var {NHFR_TYPES, services, TYPE_NAMES, zLabel} = context();
    if (c._type === "assist-local") return "";
    var licensed = c.doh_licensed === true || c.license_label === "DOH-licensed (NHFR)";
    var covered = services(c).some(function(t) { return /^(hd|pd|kt|hospitals|laboratories|blood|ambulance)$/.test(t); });
    var doh = !covered ? "" : licensed ? confirmationChip(c,"DOH-licensed (NHFR)",c.license_validity,true) : '<p>DOH license: Not listed in this extract</p>';
    var records = [c].concat(c._optional || [], c._zRecord ? [c._zRecord] : []);
    var ph = services(c).filter(function(t) { return /^(hd|pd|kt|yakap|gamot|tbdots|abtc|hiv|asc|cancer)$/.test(t); }).map(function(t) {
      var record = records.find(function(r) { return r._type === t || !r._type && (t === 'hd' && !r.z || r.z && (t === 'pd' || t === 'kt')); });
      if (!record) return confirmationChip(Object.assign({},c,{source_date:'',accredited_until:''}), 'PhilHealth · ' + TYPE_NAMES[t] + ' · Expiry not published', '', false);
      if (record.supplied_by && t === 'hd') return '<p>Accredited for hemodialysis · reported to Renal Care Matters, ' + context().fmtDate(record.supplied_date) + '. Hospital-based units are not in PhilHealth’s freestanding-clinic list, so ask the unit about PhilHealth coverage.</p>';
      if (record.philhealth_accredited === false) return '<p>PhilHealth accreditation not listed · ' + TYPE_NAMES[t] + '</p>';
      return confirmationChip(record, 'PhilHealth-accredited · ' + TYPE_NAMES[t], record.accredited_until || (!record._type ? record.a : '') || '', false);
    }).join('');
    if (!ph && (c.philhealth_accredited === false || NHFR_TYPES.indexOf(c._type) >= 0)) ph = c._type === 'hospitals' ? '<p>PhilHealth dialysis coverage: confirm with the hospital. This NHFR hospital record does not establish benefit accreditation.</p>' : '<p>PhilHealth accreditation not listed</p>';
    return '<div class="lc-license">' + doh + ph + '</div>';
  }
  function optionalCard(c) {
    var {NHFR_TYPES, META, ZMETA, typeMeta, services, esc, safeLink, displayName, markerColors, markerSvg, badgesHtml, buildingPin, located, directionsAddress, approximateExplanation, precText, exactAddressRequest, zNote, TYPE_NAMES, PROGRAM_URLS, homeLookup, uniq, EVERY, zSourceLine, sourceLine, reportHref, allowedTypes, state, copy, address, zLabel, fmtDate, SITE, today, actionIcon} = context(); return editorialCard(c); }
  function sectionHtml(title, icon, body, cls) {
    return body ? '<section class="lc-grp ' + (cls || '') + '"><h3><span aria-hidden="true">' + icon + '</span> ' + title + '</h3>' + body + '</section>' : '';
  }
  function facilityType(c) {
    var {NHFR_TYPES, META, ZMETA, typeMeta, services, esc, safeLink, displayName, markerColors, markerSvg, badgesHtml, buildingPin, located, directionsAddress, approximateExplanation, precText, exactAddressRequest, zNote, TYPE_NAMES, PROGRAM_URLS, homeLookup, uniq, EVERY, zSourceLine, sourceLine, reportHref, allowedTypes, state, copy, address, zLabel, fmtDate, SITE, today, actionIcon} = context(); return c._type === "assist-local" ? c._sub || "assist-local" : services(c)[0] || "hd"; }
  function editorialHeader(c) {
    var {esc, displayName, formatAddress, markerColors, markerSvg, badgesHtml, favoriteButton} = context();
    var type = facilityType(c); if (type === "hd" && c.g === "G") type = "hd-public"; var color = "var(--lc-marker-" + (markerColors[type] ? type : "hd") + ")";
    return '<header class="lc-facility-header" style="--lc-type-color:' + color + '">' + markerSvg(type) + '<div><h2 class="lc-cn">' + esc(displayName(c)) + '</h2><p class="lc-locality">' + esc(formatAddress([c.m || c.c,c.r].filter(Boolean).join(' · '))) + '</p><div class="lc-badges">' + badgesHtml(c) + '</div>' + '</div>' + favoriteButton(c) + '</header>';
  }
  function editorialCard(c) {
    var {META, ZMETA, typeMeta, services, esc, safeLink, displayName, buildingPin, located, directionsAddress, approximateExplanation, precText, exactAddressRequest, zNote, TYPE_NAMES, PROGRAM_URLS, homeLookup, uniq, EVERY, zSourceLine, sourceLine, reportHref} = context();
    var data = contacts(c), meta = Object.assign({},typeMeta[c._type] || {},c._meta || {});
    var descriptions = {hd:'In-center hemodialysis treatment.',pd:'Peritoneal dialysis training, supplies and follow-up.',kt:'Kidney transplant evaluation and care.',yakap:'YAKAP: primary care consultations, covered tests and referrals.',gamot:'GAMOT: covered outpatient medicines; confirm stock and dispensing requirements.',tbdots:'TB-DOTS: tuberculosis screening and treatment.',cancer:'Cancer screening and care under PhilHealth.',abtc:'Animal bite treatment: wound care and rabies vaccine under the PhilHealth Animal Bite Package. After a bite or scratch, go the same day.',hiv:'HIV care hub: confidential testing, treatment and follow-up under the PhilHealth outpatient HIV package. Your health information is protected by law (Republic Act 11166).',asc:'Ambulatory surgical clinic: same-day procedures without an overnight stay. Some create dialysis access (AV fistula); ask whether they do vascular access surgery.',hospitals:'Hospital care; confirm the department and available services.',laboratories:'Clinical laboratory testing; confirm the requested tests and preparation.',blood:'Blood services; confirm availability and referral requirements.',ambulance:'Ambulance services; contact the provider to arrange transport.', 'assist-local':'Medical assistance; confirm eligibility, residency rules and required documents.'};
    var precision = !located(c) ? 'Location not mapped' : buildingPin(c) ? 'Exact' : c.q === 'street' ? 'Street' : c.q === 'barangay' ? 'Barangay center' : 'Town center';
    var contact = data.phones.concat(data.unresolvedPhones).map(function(t) { return '<p>' + phoneHtml(t) + '</p>'; }).join('') + data.emails.map(function(value) { return '<p>' + esc(value) + '</p>'; }).join('');
    if (!data.phones.length && !data.unresolvedPhones.length && !c._pending) contact = '<p>Phone not published - use email or visit</p>' + contact;
    var facts = [['Ownership',c.ownership || (c.sector === 'P' || c.g === 'P' ? 'Private' : c.sector === 'G' || c.g === 'G' ? 'Government' : c.sector)],['Bed capacity (as published)',c.bed_capacity],['Hours',c.hours],['Facility category',c.category || c.facility_type]];
    var cancerRec = [c].concat(c._optional || []).find(function(r) { return r._type === 'cancer' || r.type === 'cancer'; });
    var programs = services(c).map(function(t) { if (t === 'cancer' && cancerRec) return (cancerRec.treatment ? '<p>Cancer treatment facility under the PhilHealth cancer package.</p>' : '') + ((cancerRec.tests || []).length ? '<p>PhilHealth-accredited cancer screening tests: ' + esc(cancerRec.tests.join(', ')) + '.</p>' : ''); return '<p>' + esc(descriptions[t] || TYPE_NAMES[t]) + '</p>'; }).join('') + facts.filter(function(f) { return f[1]; }).map(function(f) { return '<p>' + f[0] + ': ' + esc(f[1]) + '</p>'; }).join('');
    var sup = [c].concat(c._optional || []).find(function(r) { return r.supplied_by; });
    if (sup) programs += '<p><strong>' + esc(sup.unit || 'Hemodialysis unit') + (sup.stations ? ' · ' + esc(sup.stations) + ' hemodialysis stations' : '') + '.</strong></p>' + (sup.hep && sup.hep.length ? '<p><strong>Accepts patients with hepatitis ' + esc(sup.hep.join(' and ')) + '.</strong> Bring your latest hepatitis results and ask about the schedule for your shift.</p>' : '');
    if (services(c).indexOf("hospitals") >= 0 && services(c).indexOf("hd") < 0) {
      programs += '<p><strong>Call to inquire about hemodialysis.</strong> ' + (c.hospital_level === "Level 3" ? 'Listed as Level 3 in the DOH NHFR. Level 3 hospitals must provide dialysis, which may be hemodialysis, peritoneal dialysis, or both. Hemodialysis is not confirmed by this hospital listing.' : 'Hospital level alone does not confirm a hemodialysis service.') + ' Ask the hospital about its current services and coverage.</p>';
    }
    if (c.hospital_level) programs += '<p>Hospital level: ' + esc(c.hospital_level) + ' · ' + safeLink('https://nhfr.doh.gov.ph/VActivefacilitiesList','DOH NHFR, December 3, 2026 export') + '</p>';
    // Emergency room: DOH AO 2012-0012 requires emergency services in every licensed Level 1, 2 and 3 hospital.
    if (/^Level [123]$/.test(c.hospital_level || '')) programs += '<p><strong>Emergency room:</strong> DOH licensing requires emergency services in every Level 1, 2 and 3 hospital (Administrative Order 2012-0012). What the ER can handle differs by level; Level 2 and 3 hospitals add intensive care. For a life-threatening emergency, call 911 or go to the nearest hospital.</p>';
    if (c.prc_categories) programs += '<p>PRC directory category: ' + esc(c.prc_categories.join('; ')) + '</p><p>Call ahead to confirm blood components, stock, requirements and coordination with your treating hospital.</p>';
    programs += services(c).filter(function(t) { return PROGRAM_URLS[t]; }).map(function(t) { return '<p>' + safeLink(PROGRAM_URLS[t], 'Program information · ' + TYPE_NAMES[t]) + '</p>'; }).join('');
    if (c.z) programs += '<p>' + esc(zNote(c)) + '</p>';
    if (c._type === 'assist-local') programs += '<p>' + esc(c.service_confirmed ? 'Published medical-assistance service.' : 'Office contact — assistance unconfirmed.') + '</p><p>Residency rules: ' + esc(c.eligibility || c.elig || 'Confirm eligibility with the office.') + '</p>';
    if (c._type === 'assist-local') {
      programs += '<p>Assistance programs may pause during election periods. Call ahead.</p>' + (c.service_url || c.svc_url || c.charter_url ? safeLink(c.service_url || c.svc_url || c.charter_url,'Service information') : '');
      var cities = homeLookup.length ? homeLookup.map(function(row) { return row.lgu; }) : uniq(EVERY.filter(function(v) { return v._type === 'assist-local'; }),'m');
      programs += '<label for="lc-home-city">Choose your city or municipality</label><select class="lc-sel" id="lc-home-city"><option value="">Choose your city or municipality</option>' + cities.map(function(city) { return '<option>' + esc(city) + '</option>'; }).join('') + '</select><div id="lc-home-results"></div>';
    }
    var source = sup ? "https://nhfr.doh.gov.ph/VActivefacilitiesList" : c.source_url || (c.source_kind === "nhfr" ? c.source : "") || meta.source_url || (c.z && ZMETA ? ZMETA.source : !c._type ? META.source : '');
    var dates = [meta.published || meta.export_date,meta.extracted || meta.export_date,c.checked].filter(Boolean).map(context().fmtDate).join(' · ');
    var provenance = sup ? safeLink(source,'DOH NHFR hospital record') + ' (address, phone, map point) · December 3, 2026<p>Unit details (accreditation, stations, hepatitis B and C): reported to Renal Care Matters, ' + esc(context().fmtDate(sup.supplied_date)) + '. Not in the PhilHealth freestanding-clinic list.</p>' : (source ? safeLink(source,meta.source_name || meta.source || (c._type ? 'Published facility list' : 'PhilHealth list')) : '') + (dates ? ' · ' + esc(dates) : !c._type ? esc(c.z ? zSourceLine() : sourceLine()) : '');
    provenance += [c.source_page ? 'Page: ' + c.source_page : '',c.source_record || c.source_number || c.source_row ? 'Entry: ' + (c.source_record || c.source_number || c.source_row) : ''].filter(Boolean).map(function(v) { return '<p>' + esc(v) + '</p>'; }).join('');
    if (c.prc_source_url) provenance += '<p>' + safeLink(c.prc_source_url,'Philippine Red Cross blood bank directory') + ' · Checked ' + esc(context().fmtDate(c.prc_checked)) + '</p>';
    return '<div class="lc-cardtop"><button type="button" class="lc-back" data-act="back">✕ Close details</button></div>' + editorialHeader(c) + panelActions(c) + licenseHtml(c) +
      '<section data-detail-id="' + esc(c.id) + '" class="lc-published-details"' + (c._type ? ' style="height:560px;overflow:auto;contain:layout"' : '') + '>' +
      sectionHtml('Address','⌖','<p class="lc-addr">' + esc(directionsAddress(c)) + '</p><span class="lc-precision-chip">' + precision + '</span>' + approximateExplanation(c) + '<p class="lc-prec">' + esc(precText(c)) + '</p>' + exactAddressRequest(c)) +
      (c._pending ? '<p role="status">Loading details</p>' : '') + sectionHtml('Contact','☎',contact + publicContacts(c)) + sectionHtml('Services/programs','✚',programs) +
      cardNextSteps(c) + (c.k ? '<p>' + esc(c.k) + '</p>' : '') + (c.z && c.h ? '<div class="lc-hospital-context" id="lc-hospital-context"></div>' : '') +
      '<div class="lc-expanded-context"></div>' + sectionHtml('Source & date','◷',provenance ? 'Published: ' + provenance : '', 'lc-src') + sectionHtml('Report a correction','✎','<a class="lc-btn" aria-label="Report a correction for ' + esc(displayName(c)) + '" href="' + esc(reportHref(c)) + '">Report a correction</a>') + '</section>';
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
    if (!t[1] && !numeric) return '<span>Phone details need confirmation.</span>';
    return (t[3] ? '<small class="lc-phone-published">' + esc(t[3]) + '</small>' : '') + '<span title="' + esc(t[2] || t[0]) + '">' + esc(t[0]) + '</span>' + (!t[1] ? '<small class="lc-phone-published">Confirm dialing details with the facility.</small>' : '') + (t[2] && t[2] !== t[0] ? '<small class="lc-phone-published">Published: ' + esc(t[2]) + '</small>' : '');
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
