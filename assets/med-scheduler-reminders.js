/* Med Scheduler: Medication Reminder, intake reminders as a calendar file (.ics, RFC 5545).
   Reads the finished schedule that drugdb.js hands over (event "rcm-ms-built", window.rcmMedSchedule).
   Everything happens in the browser: nothing is uploaded, and the file holds no patient name or details.
   Reminders last as long as the supply: "#30" or "for 7 days" on the prescription when it says, otherwise the
   length chosen here (1 week, 30 days, 90 days, or ongoing with no end date). Edit this file (not generated). */
(function () {
  'use strict';
  var DAYS = ['MO', 'TU', 'WE', 'TH', 'FR', 'SA', 'SU'];
  var DAYNAME = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  var CHOICES = [['7', '1 week'], ['30', '30 days'], ['90', '90 days'], ['ongoing', 'Ongoing (no end date)']];
  var PREF = 'wgmr-ms-remind';   /* stores only the length choice and the private-title choice, never medicines */
  var REFILL_MIN = 14, REFILL_BEFORE = 3;
  var DISCLAIMER = 'Refill and review with your doctor before this ends. Reminders do not replace your prescriber\'s instructions.';

  /* ── dates and times (floating local time: the alarm follows the phone's clock wherever the patient is) ── */
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function dayOnly(d) { return new Date(d.getFullYear(), d.getMonth(), d.getDate(), 12, 0, 0, 0); }
  function addDays(d, n) { var x = new Date(d.getTime()); x.setDate(x.getDate() + n); return dayOnly(x); }
  function ymd(d) { return d.getFullYear() + pad(d.getMonth() + 1) + pad(d.getDate()); }
  function stamp(d, mins) { return ymd(d) + 'T' + pad(Math.floor(mins / 60)) + pad(mins % 60) + '00'; }
  function mon0(d) { return (d.getDay() + 6) % 7; }
  function longDate(d) { return d.toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric' }); }
  function shortDate(d) { return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' }); }
  function clock(t) { t = ((t % 1440) + 1440) % 1440; var h = Math.floor(t / 60), m = t % 60; return (h % 12 || 12) + ':' + pad(m) + ' ' + (h < 12 ? 'AM' : 'PM'); }
  function parseDate(v) { var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(v || ''); return m ? new Date(+m[1], +m[2] - 1, +m[3], 12) : null; }
  function isoDate(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }

  /* ── RFC 5545 text: escape, then fold at 75 octets with CRLF + space ── */
  function escText(s) { return String(s).replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\r?\n/g, '\\n'); }
  function octets(ch) { var c = ch.codePointAt(0); return c < 0x80 ? 1 : c < 0x800 ? 2 : c < 0x10000 ? 3 : 4; }
  function fold(line) {
    var out = [], cur = '', n = 0, lim = 75;
    Array.from(line).forEach(function (ch) {
      var b = octets(ch);
      if (n + b > lim) { out.push(cur); cur = ' '; n = 1; lim = 75; }
      cur += ch; n += b;
    });
    out.push(cur);
    return out.join('\r\n');
  }
  function uid(i) {
    var r = '';
    try { var a = new Uint8Array(8); (window.crypto || {}).getRandomValues(a); r = Array.from(a, function (x) { return ('0' + x.toString(16)).slice(-2); }).join(''); } catch (e) { r = Math.random().toString(16).slice(2); }
    return 'rcm-ms-' + r + '-' + i + '@renalcarematters.com';
  }

  /* ── how long each medicine's reminders run ── */
  /* doses due on one calendar day (i days after the start) */
  function dosesOn(RD, k, start, i) {
    var m = RD.meds[k], day = addDays(start, i), d = mon0(day), n = 0;
    RD.plans.forEach(function (p) {
      if (p.days.indexOf(d) < 0) return;
      n += (p.t[k] || []).length;
      if (p.hd && (m.freq === 'posthd' || m.freq === 'tiw')) n += 1;
    });
    if (m.freq === 'tiw' && !RD.hd && [0, 2, 4].indexOf(d) >= 0) n += 1;
    if (m.freq === 'weekly' && i % 7 === 0) n += 1;
    if (m.freq === 'q2w' && i % 14 === 0) n += 1;
    if (m.freq === 'monthly' && day.getDate() === start.getDate()) n += 1;
    return n;
  }
  /* "#2" after a Mon-Wed-Fri dialysis lasts until the second dialysis day from the start, not for a share of a week
     (Jan 1 2027): walk the calendar and stop at the last day the quantity still covers. */
  function autoSupply(RD, k, from) {
    var m = RD.meds[k], start = dayOnly(from || new Date());
    if (m.sup) return { days: m.sup, why: 'From the prescription: ' + m.sup + ' days' };
    if (m.qty && m.per) {
      var left = m.qty, last = 0, daily = true, doses = 0;
      for (var i = 0; i < 730; i++) {
        var n = dosesOn(RD, k, start, i);
        if (!n) { daily = false; continue; }
        if (n * m.per > left + 1e-9) break;
        left -= n * m.per; doses += n; last = i + 1;
      }
      if (last) return { days: last, why: 'From the prescription: #' + m.qty + (daily ? ' lasts ' + last + ' day' + (last === 1 ? '' : 's') : ' covers ' + doses + ' dose' + (doses === 1 ? '' : 's') + ', the last on ' + shortDate(addDays(start, last - 1))) };
    }
    return null;
  }
  function excluded(m, RD) {
    if (m.pend) return 'Not scheduled yet: clinician review needed';
    if (m.freq === 'prn') return 'As needed: no fixed reminder';
    if (m.unit) return 'Given at the dialysis unit';
    if (m.freq === 'posthd' && !RD.hd) return 'After dialysis, but no dialysis days are set';
    return '';
  }

  /* ── the calendar ── */
  /* opts: {start: Date, days: [number|null per medicine] (null = ongoing), private: bool, now: Date} */
  function buildIcs(RD, opts) {
    var start = dayOnly(opts.start || new Date()), now = opts.now || new Date(), groups = {}, order = [], ends = {};
    function add(pattern, t, lab, k) {
      var len = opts.days[k], key = JSON.stringify([pattern, t, len]);
      if (!groups[key]) { groups[key] = { pattern: pattern, t: t, lab: lab, len: len, meds: [] }; order.push(key); }
      if (groups[key].meds.indexOf(k) < 0) groups[key].meds.push(k);
    }
    var all = [0, 1, 2, 3, 4, 5, 6], base = RD.plans.filter(function (p) { return !p.hd; })[0] || RD.plans[0];
    RD.meds.forEach(function (m, k) {
      if (excluded(m, RD)) return;
      RD.plans.forEach(function (p) {
        (p.t[k] || []).forEach(function (x) { add({ f: 'w', d: p.days, hd: p.hd }, x[0], x[1], k); });
        if (p.hd && (m.freq === 'posthd' || m.freq === 'tiw') && p.post != null) add({ f: 'w', d: p.days, hd: true }, p.post, 'after dialysis', k);
      });
      var b = base ? base.b : 480;
      if (m.freq === 'tiw' && !RD.hd) add({ f: 'w', d: [0, 2, 4], hd: false }, b, 'with breakfast', k);
      if (m.freq === 'weekly') add({ f: 'w', d: [mon0(start)], hd: false, n: 1 }, b, 'once a week', k);
      if (m.freq === 'q2w') add({ f: 'w', d: [mon0(start)], hd: false, n: 2 }, b, 'every 2 weeks', k);
      if (m.freq === 'monthly') add({ f: 'm' }, b, 'once a month', k);
    });
    var L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Renal Care Matters//Med Scheduler//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
      'X-WR-CALNAME:Medication Reminder'];
    var dtstamp = now.getUTCFullYear() + pad(now.getUTCMonth() + 1) + pad(now.getUTCDate()) + 'T' + pad(now.getUTCHours()) + pad(now.getUTCMinutes()) + pad(now.getUTCSeconds()) + 'Z';
    var n = 0, events = 0, perDay = {}, have = {};
    function event(first, mins, rrule, summary, desc) {
      var endM = mins + 15, endD = endM >= 1440 ? addDays(first, 1) : first;
      L.push('BEGIN:VEVENT', 'UID:' + uid(++n), 'DTSTAMP:' + dtstamp, 'DTSTART:' + stamp(first, mins), 'DTEND:' + stamp(endD, endM % 1440));
      if (rrule) L.push('RRULE:' + rrule);
      L.push('SUMMARY:' + escText(summary), 'DESCRIPTION:' + escText(desc), 'CATEGORIES:Medication reminder', 'CLASS:PRIVATE', 'TRANSP:TRANSPARENT',
        'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + escText(summary), 'TRIGGER:PT0S', 'END:VALARM', 'END:VEVENT');
      events++;
    }
    function line(k) {
      var m = RD.meds[k], bits = [m.name + (m.dose ? ' ' + m.dose : '')];
      var how = [m.how, m.note].filter(Boolean).join('. ');
      return '- ' + bits[0] + (how ? ': ' + how : '');
    }
    order.forEach(function (key) {
      var g = groups[key], p = g.pattern, t = g.t, shift = Math.floor(t / 1440), mins = ((t % 1440) + 1440) % 1440;
      var endDay = g.len == null ? null : addDays(start, g.len - 1), rule, first, when;
      if (p.f === 'm') {
        first = start; rule = 'FREQ=MONTHLY'; when = 'Once a month, on day ' + start.getDate() + '.';
      } else {
        var dset = p.d.map(function (d) { return (d + shift) % 7; });
        first = null;
        for (var i = 0; i < 7; i++) { var c = addDays(start, i + shift); if (dset.indexOf(mon0(c)) >= 0) { first = c; break; } }
        if (dset.length === 7) { rule = 'FREQ=DAILY'; when = 'Every day.'; }
        else {
          rule = 'FREQ=WEEKLY' + (p.n === 2 ? ';INTERVAL=2' : '') + ';BYDAY=' + dset.slice().sort().map(function (d) { return DAYS[d]; }).join(',');
          var names = p.d.map(function (d) { return DAYNAME[d]; }).join(', ');
          when = p.n === 2 ? 'Every 2 weeks (' + names + ').' : p.n === 1 ? 'Once a week (' + names + ').' : p.hd ? 'On dialysis days (' + names + ').' : RD.hd ? 'On days without dialysis (' + names + ').' : 'On ' + names + '.';
        }
      }
      if (endDay) {
        var lastDay = addDays(endDay, shift);
        if (!first || first > lastDay) return;
        rule += ';UNTIL=' + ymd(lastDay) + 'T235959';
        g.meds.forEach(function (k) { var e = isoDate(endDay); (ends[e] = ends[e] || { day: endDay, meds: [] }).meds.indexOf(k) < 0 && ends[e].meds.push(k); });
      }
      g.meds.forEach(function (k) { have[k] = true; });
      var summary = opts.private ? 'Medicine time' + (g.meds.length > 1 ? ' (' + g.meds.length + ')' : '')
        : 'Take: ' + g.meds.map(function (k) { var m = RD.meds[k]; return m.name + (m.dose ? ' ' + m.dose : ''); }).join(' · ');
      var desc = [clock(t) + (g.lab ? ' (' + g.lab + ')' : '')].concat(g.meds.map(line), ['', when,
        endDay ? 'Reminders run through ' + longDate(endDay) + ' (' + g.len + '-day supply).' : 'These reminders have no end date. Delete them when a medicine is stopped or changed, and review them with your doctor at every visit.',
        DISCLAIMER, 'Made with Med Scheduler, renalcarematters.com']).join('\n');
      event(first, mins, rule, summary, desc);
      if (p.f !== 'm' && !p.n) p.d.forEach(function (d) { perDay[d] = (perDay[d] || 0) + 1; });
    });
    /* one refill-and-review reminder a few days before each supply runs out (courses shorter than 2 weeks simply end) */
    var b0 = (RD.plans.filter(function (p) { return !p.hd; })[0] || RD.plans[0] || { b: 480 }).b;
    Object.keys(ends).sort().forEach(function (e) {
      var o = ends[e], len = Math.round((o.day - start) / 864e5) + 1;
      if (len < REFILL_MIN) return;
      var day = addDays(o.day, -REFILL_BEFORE), names = o.meds.map(function (k) { return RD.meds[k].name; });
      event(day, b0, null, opts.private ? 'Medicine refill reminder' : 'Refill and review: ' + names.join(', '),
        'Your supply of ' + names.join(', ') + ' ends on ' + longDate(o.day) + '.\n' + DISCLAIMER + '\nMade with Med Scheduler, renalcarematters.com');
    });
    L.push('END:VCALENDAR');
    return { text: L.map(fold).join('\r\n') + '\r\n', events: Object.keys(have).length ? events : 0,
      none: RD.meds.map(function (m, k) { return k; }).filter(function (k) { return !have[k] && !excluded(RD.meds[k], RD); }), refills: Object.keys(ends).filter(function (e) { return Math.round((ends[e].day - start) / 864e5) + 1 >= REFILL_MIN; }).length,
      maxPerDay: Object.keys(perDay).reduce(function (a, d) { return Math.max(a, perDay[d]); }, 0) };
  }

  /* ── panel ── */
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function pref() { try { return JSON.parse(localStorage.getItem(PREF)) || {}; } catch (e) { return {}; } }
  function savePref(p) { try { localStorage.setItem(PREF, JSON.stringify(p)); } catch (e) { } }
  var CSS = '.dd-msr .dd-msr-len{display:flex;flex-wrap:wrap;gap:6px 14px;margin:6px 0 10px;border:0;padding:0}.dd-msr .dd-msr-len legend{font-weight:700;margin-bottom:4px}' +
    '.dd-msr-tab{width:100%;border-collapse:collapse;margin:8px 0}.dd-msr-tab th,.dd-msr-tab td{text-align:left;padding:7px 8px;border-top:1px solid var(--border,#d8dee8);vertical-align:top}' +
    '.dd-msr-tab input[type=number]{width:5.5em;font-size:16px;padding:4px 6px}.dd-msr-tab .dd-sub{display:block}.dd-msr-x td{color:var(--text-muted,#4a5568)}' +
    '.dd-msr-row{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:end;margin:6px 0}.dd-msr-row input[type=date]{font-size:16px;padding:4px 6px}' +
    '.dd-msr-sum{font-weight:600;margin:8px 0}.dd-msr-help summary{cursor:pointer;font-weight:600}.dd-msr-help li{margin:4px 0}' +
    '@media (max-width:640px){.dd-msr-tab thead{display:none}.dd-msr-tab tr{display:block;border-top:1px solid var(--border,#d8dee8);padding:6px 0}.dd-msr-tab td,.dd-msr-tab th{display:block;border:0;padding:3px 0}}';
  function panel(RD) {
    var out = document.getElementById('ms-out');
    if (!out || !RD || !RD.meds || !RD.meds.length) return;
    var old = document.getElementById('ms-remind'); if (old) old.remove();
    if (!document.getElementById('ms-remind-css')) { var st = document.createElement('style'); st.id = 'ms-remind-css'; st.textContent = CSS; document.head.appendChild(st); }
    var P = pref(), choice = P.len || '30', today = dayOnly(new Date());
    var rows = RD.meds.map(function (m, k) {
      var x = excluded(m, RD);
      if (x) return '<tr class="dd-msr-x"><th scope="row">' + esc(m.name) + (m.dose ? ' <span class="dd-sub">' + esc(m.dose) + '</span>' : '') + '</th><td colspan="2">No reminder. ' + esc(x) + '</td></tr>';
      var a = autoSupply(RD, k, today);
      return '<tr><th scope="row">' + esc(m.name) + (m.dose ? ' <span class="dd-sub">' + esc(m.dose) + '</span>' : '') + '</th>' +
        '<td><label><span class="dd-hidden">Days of reminders for ' + esc(m.name) + '</span><input type="number" min="1" max="730" inputmode="numeric" data-msr="' + k + '"' + (a ? ' value="' + a.days + '" data-auto="1"' : '') + ' placeholder="' + (choice === 'ongoing' ? 'ongoing' : choice) + '"></label> days' +
        '<span class="dd-sub" data-msr-why="' + k + '">' + esc(a ? a.why : 'Not on the prescription: uses the length chosen above') + '</span></td>' +
        '<td data-msr-end="' + k + '"></td></tr>';
    }).join('');
    var sec = document.createElement('section');
    sec.className = 'dd-ix-card dd-msr no-print'; sec.id = 'ms-remind'; sec.setAttribute('aria-labelledby', 'ms-remind-h');
    sec.innerHTML = '<h3 id="ms-remind-h">Medication Reminder</h3>' +
      '<p>Add an alarm at each dose time to the patient\'s phone calendar (iPhone, Android, Google or Outlook). Dialysis-day doses repeat on the dialysis days only. The reminders last as long as the supply, then a refill-and-review reminder comes 3 days before the end. The file holds no patient name or details, and it is made on this device; nothing is uploaded.</p>' +
      '<div class="dd-msr-row"><label>First day of reminders <input type="date" id="ms-remind-start" value="' + isoDate(today) + '"></label></div>' +
      '<fieldset class="dd-msr-len"><legend>How long, when the prescription does not give the quantity or days</legend>' +
      CHOICES.map(function (c) { return '<label><input type="radio" name="ms-remind-len" value="' + c[0] + '"' + (c[0] === choice ? ' checked' : '') + '> ' + c[1] + '</label>'; }).join('') + '</fieldset>' +
      '<p class="dd-sub">Ongoing reminders repeat with no end date until they are deleted; use it only for long-term medicines reviewed at every visit.</p>' +
      '<table class="dd-msr-tab"><thead><tr><th>Medicine</th><th>Reminders for</th><th>Last reminder</th></tr></thead><tbody>' + rows + '</tbody></table>' +
      '<label class="dd-check"><input type="checkbox" id="ms-remind-private"' + (P.priv ? ' checked' : '') + '> Private titles: the alarm says "Medicine time" instead of the medicine names (names stay inside the event)</label>' +
      '<p class="dd-msr-sum" id="ms-remind-sum" role="status"></p>' +
      '<div class="dd-ix-btns"><button type="button" class="dd-btn" id="ms-remind-dl">Download Medication Reminder (.ics)</button> ' +
      '<button type="button" class="dd-btn dd-btn-ghost" id="ms-remind-share" hidden>Share to the patient\'s phone</button></div>' +
      '<details class="dd-msr-help"><summary>How to add the reminders</summary><ul>' +
      '<li><strong>iPhone or iPad:</strong> open the file (from Safari, Mail, Viber or Files) and tap <em>Add All</em>. Choose a calendar named, for example, "Medicines" so the reminders are easy to find and remove later.</li>' +
      '<li><strong>Android:</strong> open the file and choose Google Calendar or Samsung Calendar, then <em>Import</em> or <em>Add</em>.</li>' +
      '<li><strong>Google Calendar on a computer:</strong> Settings, <em>Import &amp; export</em>, choose the file and the calendar, then <em>Import</em>. Google uses the calendar\'s own notification setting, so set that calendar\'s default notification to "At time of event".</li>' +
      '<li><strong>Outlook:</strong> open the file, or Add calendar, <em>Upload from file</em>.</li>' +
      '<li><strong>When the prescription changes:</strong> delete the old reminders (or the "Medicines" calendar) before adding the new file, so the patient never gets two sets.</li></ul></details>';
    var anchor = out.querySelector('.dd-ms-days2');
    if (anchor && anchor.nextSibling) out.insertBefore(sec, anchor.nextSibling); else out.insertBefore(sec, out.querySelector('#ms-sheet'));
    var share = sec.querySelector('#ms-remind-share');
    function lens() {
      var ch = (sec.querySelector('input[name=ms-remind-len]:checked') || {}).value || '30';
      return RD.meds.map(function (m, k) {
        if (excluded(m, RD)) return null;
        var inp = sec.querySelector('[data-msr="' + k + '"]'), v = inp && Math.round(+inp.value);
        if (inp && inp.value !== '' && v >= 1 && v <= 730) return v;
        return ch === 'ongoing' ? null : +ch;
      });
    }
    function opts() { return { start: parseDate(sec.querySelector('#ms-remind-start').value) || today, days: lens(), private: sec.querySelector('#ms-remind-private').checked }; }
    function paint() {
      var o = opts(), ch = (sec.querySelector('input[name=ms-remind-len]:checked') || {}).value;
      var r = buildIcs(RD, o);
      RD.meds.forEach(function (m, k) {
        var cell = sec.querySelector('[data-msr-end="' + k + '"]'), inp = sec.querySelector('[data-msr="' + k + '"]');
        if (!cell) return;
        if (inp) inp.placeholder = ch === 'ongoing' ? 'ongoing' : ch;
        cell.textContent = r.none.indexOf(k) >= 0 ? 'No dose day by ' + shortDate(addDays(o.start, o.days[k] - 1)) + ': add days' : o.days[k] == null ? 'No end date (ongoing)' : shortDate(addDays(o.start, o.days[k] - 1));
      });
      var active = o.days.filter(function (d, k) { return !excluded(RD.meds[k], RD); }).length;
      sec.querySelector('#ms-remind-sum').textContent = active && !r.events ? 'No dose day falls between the first day and the end of these reminders, so there is nothing to download. Add days or change the first day.' : active ? r.events + ' repeating reminder' + (r.events === 1 ? '' : 's') + ' (up to ' + r.maxPerDay + ' alarm time' + (r.maxPerDay === 1 ? '' : 's') + ' a day)' + (r.refills ? ' and ' + r.refills + ' refill-and-review reminder' + (r.refills === 1 ? '' : 's') : '') + '.' + (r.none.length ? ' Not included, no dose day in the days set: ' + r.none.map(function (k) { return RD.meds[k].name; }).join(', ') + '.' : '') : 'No medicine on this list has a fixed time to remind.';
      sec.querySelector('#ms-remind-dl').disabled = share.disabled = !active || !r.events;
      return r;
    }
    function file() {
      var r = paint();
      return { r: r, blob: new Blob([r.text], { type: 'text/calendar;charset=utf-8' }), name: 'medication-reminders.ics' };
    }
    sec.addEventListener('input', function (e) { if (e.target.matches('[data-msr]')) { var w = sec.querySelector('[data-msr-why="' + e.target.getAttribute('data-msr') + '"]'); if (w && e.target.hasAttribute('data-auto')) { e.target.removeAttribute('data-auto'); w.textContent = 'Set here'; } } paint(); });
    sec.addEventListener('change', function (e) {
      if (e.target.id === 'ms-remind-start') sec.querySelectorAll('[data-msr][data-auto]').forEach(function (inp) {
        var k = +inp.getAttribute('data-msr'), a = autoSupply(RD, k, parseDate(e.target.value) || today);
        if (a) { inp.value = a.days; sec.querySelector('[data-msr-why="' + k + '"]').textContent = a.why; }
      });
      if (e.target.name === 'ms-remind-len' || e.target.id === 'ms-remind-private') savePref({ len: (sec.querySelector('input[name=ms-remind-len]:checked') || {}).value, priv: sec.querySelector('#ms-remind-private').checked });
      paint();
    });
    sec.querySelector('#ms-remind-dl').addEventListener('click', function () {
      var f = file(); if (!f.r.events) return;
      var url = URL.createObjectURL(f.blob), a = document.createElement('a');
      a.href = url; a.download = f.name; document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
    });
    try {
      var probe = new File(['x'], 'medication-reminders.ics', { type: 'text/calendar' });
      if (navigator.canShare && navigator.canShare({ files: [probe] }) && matchMedia('(pointer: coarse)').matches) share.hidden = false;
    } catch (e) { }
    share.addEventListener('click', function () {
      var f = file(); if (!f.r.events) return;
      navigator.share({ files: [new File([f.blob], f.name, { type: 'text/calendar' })], title: 'Medication Reminder' }).catch(function () { });
    });
    paint();
  }
  window.rcmMsReminders = { buildIcs: buildIcs, autoSupply: autoSupply, panel: panel };
  document.addEventListener('rcm-ms-built', function (e) { panel(e.detail); });
  if (window.rcmMedSchedule) panel(window.rcmMedSchedule);
})();
