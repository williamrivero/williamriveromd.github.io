/* Find Kidney Care (/kidney-care/, Dec 2 2026, Dr. Rivero). Source file: edit this, then run
   python3 tools/locator/build_locator.py (it fingerprints this file as assets/locator.<hash>.js).
   The list is the complete, accessible view; the map (MapLibre GL JS, vendored) is an enhancement loaded after first
   paint. Everything runs in the browser: no search logging, and the visitor's location never leaves the device. */
(function () {
  "use strict";
  var cfgEl = document.getElementById("lc-cfg");
  var app = document.getElementById("lc-app");
  if (!cfgEl || !app) return;
  var CFG = JSON.parse(cfgEl.textContent);
  var BASEMAP = CFG.basemap;        // { mode, light, dark, pmtiles?, font, label } (see build_locator.py, TILES)
  var SITE = "https://renalcarematters.com/kidney-care/";
  var COLORS = { P: "#1A6B72", G: "#2E6B3E", cluster: "#1F3864", sel: "#C55A11", kt: "#4B3280", pd: "#1F3864" };   // locked palette
  // PhilHealth Z Benefits kidney facilities (Dec 2 2026): their own layer, a purple diamond (kidney transplant) or a navy
  // square (peritoneal dialysis only); package names exactly as the PhilHealth list heads them
  var ZPKG = { kt: "kidney transplant", kt_post_adult: "post-kidney transplant in adults",
               kt_post_child: "post-kidney transplant in children", pd: "peritoneal dialysis" };
  var NEAR_KM = 25;
  var PRECISE = { facility: 1, building: 1 };
  var RADIUS_M = { street: 300, barangay: 1200, city_center: 3000, municipality: 6000 };
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var phoneMq = window.matchMedia("(max-width: 640px)");

  var $ = function (id) { return document.getElementById(id); };
  var el = {
    q: $("lc-q"), near: $("lc-near"), region: $("lc-region"), prov: $("lc-prov"), muni: $("lc-muni"),
    sector: $("lc-sector"), year: $("lc-year"), prec: $("lc-prec"), clear: $("lc-clear"), area: $("lc-area"),
    count: $("lc-count"), live: $("lc-live"), list: $("lc-list"), card: $("lc-card"), panel: $("lc-panel"),
    msg: $("lc-msg"), mapmsg: $("lc-mapmsg"), map: $("lc-map"), print: $("lc-print"), printBtn: $("lc-printbtn"),
    grab: $("lc-grab"), bar: $("lc-bar"), toast: $("lc-toast"), listhead: $("lc-listhead"), more: $("lc-more"),
    hd: $("lc-hd"), zkt: $("lc-zkt"), zpd: $("lc-zpd")
  };

  // Hospital context: card callbacks keep optional context out of the core data.
  var cardCallbacks = [];
  var META = null, ZMETA = null, ALL = [], ZALL = [], EVERY = [], BYID = {}, today = todayIso();
  var state = { q: "", region: "", prov: "", muni: "", sector: "", year: "", prec: "", here: null, nearMode: false,
                areaOnly: true, results: [], selected: null, stack: null, hd: true, kt: true, pd: true };
  var map = null, mapReady = false, mapLoading = false, lastFocus = null;

  // ── helpers ────────────────────────────────────────────────────────────────────────────────────────────────
  function todayIso() {
    var m = /[?&]asof=(\d{4}-\d\d-\d\d)/.exec(location.search);    // preview the wording on a later date
    if (m) return m[1];
    var d = new Date();
    return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
  }
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function fmtDate(iso) {
    var p = iso.split("-");
    return MONTHS[+p[1] - 1] + " " + (+p[2]) + ", " + p[0];
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function fold(s) {
    return String(s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase()
      .replace(/[^a-z0-9]+/g, " ").trim();
  }
  var acronyms = new Set("JRRMMC PGH NKTI DOH LGU RHU PHIC HD PD CKD ESRD II III IV OPC FMC BBR PCI RCI BDC DCI DMC SJDM UST UP CPU SPH".split(" "));
  function displayName(c) {
    if (c._name) return c._name;
    if (c.n !== c.n.toUpperCase()) return c.n;
    var first = true;
    return c.n.replace(/\p{L}+(?:['’]\p{L}+)?\.?/gu, function (token) {
      var word = token.replace(/\.$/, ""), upper = word.toUpperCase(), lower = word.toLowerCase();
      var suffix = {inc:"Inc.",corp:"Corp.",co:"Co.",st:"St.",sto:"Sto.",sta:"Sta.",ma:"Ma.",dr:"Dr.",jr:"Jr.",sr:"Sr."};
      var out = suffix[lower] || (!first && /^(of|the|and|de|del|ng)$/.test(lower) ? lower :
        acronyms.has(upper) || (/^[A-Z]{2,6}$/.test(upper) && !/[AEIOU]/.test(upper)) ? upper :
        lower[0].toUpperCase() + lower.slice(1));
      if (!suffix[lower] && /\.$/.test(token)) out += ".";
      first = false; return out;
    });
  }
  function num(n) { return n.toLocaleString("en-US"); }
  function km(a, b) {
    var R = 6371, toR = Math.PI / 180;
    var dLat = (b.y - a.y) * toR, dLon = (b.x - a.x) * toR;
    var s = Math.sin(dLat / 2) * Math.sin(dLat / 2) +
      Math.cos(a.y * toR) * Math.cos(b.y * toR) * Math.sin(dLon / 2) * Math.sin(dLon / 2);
    return 2 * R * Math.asin(Math.sqrt(s));
  }
  function fmtKm(d) { return d < 10 ? d.toFixed(1) + " km" : Math.round(d) + " km"; }
  function announce(t) { el.live.textContent = ""; setTimeout(function () { el.live.textContent = t; }, 40); }
  function toast(t) {
    el.toast.textContent = t; el.toast.classList.add("on");
    clearTimeout(toast.t); toast.t = setTimeout(function () { el.toast.classList.remove("on"); }, 2600);
  }
  function copy(text, done) {
    function fallback() {
      var ta = document.createElement("textarea");
      ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta); ta.select();
      try { document.execCommand("copy"); toast(done); } catch (e) { toast("Copy failed. Select the text and copy it."); }
      document.body.removeChild(ta);
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(function () { toast(done); }, fallback);
    else fallback();
  }
  function address(c) {
    var parts = [c.s, c.m];
    if (fold(c.p) !== fold(c.m) && fold(c.p) !== "city of " + fold(c.m)) parts.push(c.p);   // Marikina City, Marikina City
    return parts.filter(Boolean).join(", ");
  }
  function isPrecise(c) { return !!PRECISE[c.q]; }

  // ── PhilHealth Z Benefits facilities ───────────────────────────────────────────────────────────────────────
  function hasKT(c) { return (c.zp || []).some(function (p) { return p.indexOf("kt") === 0; }); }
  function hasPD(c) { return (c.zp || []).indexOf("pd") >= 0; }
  function zPackages(c) { return (c.zp || []).map(function (p) { return ZPKG[p]; }).join("; "); }
  // the label says what PhilHealth's list says: its category (hospital or freestanding dialysis clinic) and its packages
  function zLabel(c) {
    return "PhilHealth Z Benefits contracted " + (c.h ? "hospital" : "dialysis clinic") + ": " + zPackages(c);
  }
  function zNote(c) {
    return hasKT(c)
      ? "Listed by PhilHealth as contracted for the Z Benefits package; ask for the hospital’s Z Benefits coordinator. Other DOH-licensed transplant centers without a PhilHealth Z contract are not shown."
      : "Listed by PhilHealth as contracted for the Z Benefits package; ask for the " + (c.h ? "hospital" : "clinic") + "’s Z Benefits coordinator. Other peritoneal dialysis providers without a PhilHealth Z contract are not shown.";
  }
  function zSourceLine() {
    return "Source: PhilHealth Z Benefits contracted list as of " + fmtDate(ZMETA.as_of) + " · checked " + fmtDate(ZMETA.checked) + ".";
  }
  function noun(c) { return c.z ? (c.h ? "hospital" : "clinic") : "clinic"; }

  // accreditation wording (Dr. Rivero, Dec 2 2026: the neutral form, no "expired" badge)
  function accText(c) {
    if (c.z) return zLabel(c);
    if (c.a < today) {
      return "Listed through " + fmtDate(c.a) + "; renewal not yet shown in PhilHealth’s latest list (" + fmtDate(META.as_of) + ")";
    }
    return "Accredited until " + fmtDate(c.a);
  }
  function precText(c) {
    var w = noun(c);
    switch (c.q) {
      case "facility": return c.v ? "Location verified (" + c.v + ", " + monthYear(META.checked) + "): mapped at the " + w + " itself." : "Location: mapped at the " + w + " itself.";
      case "building": return c.v ? "Location verified (" + c.v + ", " + monthYear(META.checked) + "): mapped at the " + w + "’s building." : "Location: mapped at the " + w + "’s building.";
      case "street": return "Approximate location: on the " + w + "’s street. Call ahead to confirm the address.";
      case "barangay": return "Approximate location: barangay center. Call ahead to confirm the address.";
      case "city_center": return "Approximate location: city or town center" + (c.ps === "city hall" ? " (city or municipal hall)" : "") + ". Call ahead to confirm the address.";
      default: return "Approximate location: somewhere in the city or municipality, not the " + w + ". Call ahead to confirm the address.";
    }
  }
  function monthYear(iso) { var p = iso.split("-"); return MONTHS[+p[1] - 1] + " " + p[0]; }
  function sourceLine() {
    return "Source: PhilHealth accredited list as of " + fmtDate(META.as_of) + " · checked " + fmtDate(META.checked) + ".";
  }

  // directions: search by name and address; only facility, building or verified points also pass coordinates
  function dirLinks(c) {
    var label = displayName(c), addr = address(c) + ", Philippines";
    var withCoords = isPrecise(c);
    var ll = c.y + "," + c.x;
    var g = "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent(withCoords ? ll : label + ", " + addr);
    var a = "https://maps.apple.com/?q=" + encodeURIComponent(label) + "&address=" + encodeURIComponent(addr) + (withCoords ? "&ll=" + ll : "");
    var w = "https://www.waze.com/ul?" + (withCoords ? "ll=" + encodeURIComponent(ll) + "&" : "") + "q=" + encodeURIComponent(label + " " + addr) + "&navigate=yes";
    return [["Google Maps", g], ["Apple Maps", a], ["Waze", w]];
  }

  function contactBlock(c) {
    var lines = [displayName(c), address(c)];
    var ph = (c.t || []).map(function (t) { return t[0]; });
    if (ph.length) lines.push("Phone: " + ph.join(" / "));
    var em = (c.e || []).map(function (e) { return e[0]; });
    if (em.length) lines.push("Email: " + em.join(" / "));
    if (c.z) {
      lines.push(zLabel(c) + " (PhilHealth list as of " + fmtDate(ZMETA.as_of) + "). Ask for the Z Benefits coordinator.");
      lines.push(SITE + "?c=" + c.id);
      return lines.join("\n");
    }
    lines.push(c.a < today
      ? "PhilHealth-accredited freestanding dialysis clinic, listed through " + fmtDate(c.a) + "; renewal not yet shown (PhilHealth list as of " + fmtDate(META.as_of) + ")"
      : "PhilHealth-accredited freestanding dialysis clinic until " + fmtDate(c.a) + " (PhilHealth list as of " + fmtDate(META.as_of) + ")");
    lines.push(SITE + "?c=" + c.id);
    return lines.join("\n");
  }

  function reportHref(c) {
    var body = [
      (c.z ? "Z Benefits facility: " : "Clinic: ") + displayName(c), "ID: " + c.id, "Link: " + SITE + "?c=" + c.id, "",
      "Details shown now:",
      "Address: " + address(c),
      "Phone: " + ((c.t || []).map(function (t) { return t[0]; }).join(" / ") || "none listed"),
      "Email: " + ((c.e || []).map(function (e) { return e[0]; }).join(" / ") || "none listed"),
      "PhilHealth: " + accText(c),
      "Map point: " + c.y + ", " + c.x + " (" + c.q.replace("_", " ") + ")", "",
      "What is wrong:", "", "What is correct, and how you know:", ""
    ].join("\n");
    return "mailto:" + CFG.report + "?subject=" + encodeURIComponent("Wrong details: " + c.n + " (" + c.id + ")") +
      "&body=" + encodeURIComponent(body);
  }

  // ── search ─────────────────────────────────────────────────────────────────────────────────────────────────
  var ALIASES = [
    [/\bqc\b/g, "quezon city"], [/\bmetro manila\b/g, "ncr"], [/\bbaliuag\b/g, "baliwag"], [/\bsta\b/g, "santa"],
    [/\bsto\b/g, "santo"], [/\bgensan\b/g, "general santos"], [/\bcdo\b/g, "cagayan de oro"], [/\bpob\b/g, "poblacion"],
    [/\bbrgy\b/g, "barangay"], [/\bstreet\b/g, "st"], [/\bavenue\b/g, "ave"]
  ];
  function expand(s) {
    s = " " + fold(s) + " ";
    ALIASES.forEach(function (a) { s = s.replace(a[0], a[1]); });
    return s.replace(/\s+/g, " ").trim();
  }
  function hay(c) {
    var h = expand([c.n, displayName(c), c.s, c.m, c.p, c.r].join(" "));
    if (c.z) h += " " + expand("philhealth z benefits zbenefits " + c.lv + " " + zPackages(c) + (hasKT(c) ? " transplantation kt" : "") + (hasPD(c) ? " pd first capd" : ""));
    if (/baliwag/.test(h)) h += " baliuag";
    if (/ncr/.test(h)) h += " metro manila manila";
    if (/^santa | santa /.test(" " + h)) h += " sta";
    return " " + h + " ";
  }

  // ── filters ───────────────────────────────────────────────────────────────────────────────────────────────
  function options(sel, values, all) {
    var cur = sel.value;
    sel.innerHTML = '<option value="">' + esc(all) + "</option>" + values.map(function (v) {
      return '<option value="' + esc(v) + '">' + esc(v) + "</option>";
    }).join("");
    sel.value = values.indexOf(cur) >= 0 ? cur : "";
    sel.disabled = values.length === 0;
  }
  function uniq(list, key) {
    var seen = {}, out = [];
    list.forEach(function (c) { var v = c[key]; if (v && !seen[v]) { seen[v] = 1; out.push(v); } });
    return out;
  }
  function refreshSelects() {
    var inReg = EVERY.filter(function (c) { return !state.region || c.r === state.region; });
    options(el.prov, uniq(inReg, "p").sort(), "All provinces and cities");
    state.prov = el.prov.value;
    var inProv = inReg.filter(function (c) { return !state.prov || c.p === state.prov; });
    options(el.muni, state.prov ? uniq(inProv, "m").sort() : [], state.prov ? "All municipalities" : "Choose a province first");
    state.muni = el.muni.value;
  }

  function matches(c, tokens) {
    if (c.z) {
      if (!((state.kt && hasKT(c)) || (state.pd && hasPD(c)))) return false;
      if (state.year) return false;                     // the accreditation-year filter is about the dialysis-clinic list
    }
    if (!c.z && !state.hd) return false;
    if (state.region && c.r !== state.region) return false;
    if (state.prov && c.p !== state.prov) return false;
    if (state.muni && c.m !== state.muni) return false;
    if (state.sector && c.g !== state.sector) return false;
    if (state.year && c.a.slice(0, 4) !== state.year) return false;
    if (state.prec === "exact" && !isPrecise(c)) return false;
    for (var i = 0; i < tokens.length; i++) if (c._h.indexOf(" " + tokens[i]) < 0) return false;
    return true;
  }

  function compute() {
    var tokens = expand(state.q).split(" ").filter(Boolean);
    var res = EVERY.filter(function (c) { return matches(c, tokens); });
    var note = "";
    if (state.here) {
      res.forEach(function (c) { c._d = km(state.here, c); });
      res.sort(function (a, b) { return a._d - b._d; });
      if (state.nearMode) {
        var within = res.filter(function (c) { return c._d <= NEAR_KM; });
        if (!within.length && res.length) {
          within = res.slice(0, 5);
          note = "No clinic within " + NEAR_KM + " km (straight-line distance). The 5 nearest are shown.";
        }
        res = within;
      }
    } else {
      EVERY.forEach(function (c) { c._d = null; });
    }
    if ((state.areaOnly || phoneMq.matches) && map && mapReady) {
      var b = map.getBounds();
      res = res.filter(function (c) { return b.contains([c.x, c.y]); });
    }
    state.results = res;
    return note;
  }

  // ── list ──────────────────────────────────────────────────────────────────────────────────────────────────
  var rowHeight = 208, overscan = 3, listStart = -1, listEnd = -1;
  var listScroll = el.list.parentElement;
  function renderWindow(force) {
    var res = state.results, start = Math.max(0, Math.floor(listScroll.scrollTop / rowHeight) - overscan);
    var end = Math.min(res.length, Math.ceil((listScroll.scrollTop + listScroll.clientHeight) / rowHeight) + overscan);
    if (!force && start === listStart && end === listEnd) return;
    var active = document.activeElement, focused = active && active.closest("#lc-list .lc-open");
    // Keep a focused row mounted during pointer scrolling, without mounting intervening rows.
    var focusId = focused && focused.dataset.id;
    var indices = []; for (var i = start; i < end; i++) indices.push(i);
    var fi = focusId ? res.findIndex(function (c) { return c.id === focusId; }) : -1;
    if (fi >= 0 && indices.indexOf(fi) < 0) indices.push(fi);
    indices.sort(function (a, b) { return a - b; });
    var nodes = new Map(Array.from(el.list.children).map(function (n) { return [n.dataset.id, n]; }));
    var fragment = document.createDocumentFragment();
    indices.forEach(function (i) {
      var c = res[i], row = nodes.get(c.id);
      if (!row) { var holder = document.createElement("ol"); holder.innerHTML = rowHtml(c); row = holder.firstChild; }
      row.style.top = (i * rowHeight) + "px";
      row.setAttribute("aria-posinset", i + 1); row.setAttribute("aria-setsize", res.length);
      row.querySelector("button").setAttribute("aria-current", c.id === state.selected ? "true" : "false");
      fragment.appendChild(row);
    });
    el.list.replaceChildren(fragment); el.list.style.height = (res.length * rowHeight) + "px";
    if (focused && document.contains(focused)) focused.focus({preventScroll: true});
    listStart = start; listEnd = end;
  }
  function revealRow(id, focus) {
    var i = state.results.findIndex(function (c) { return c.id === id; });
    if (i < 0) return;
    listScroll.scrollTop = i * rowHeight; renderWindow(true);
    if (focus) { var row = el.list.querySelector('[data-id="' + id + '"] button'); if (row) row.focus({preventScroll: true}); }
  }
  listScroll.addEventListener("scroll", function () { renderWindow(false); }, {passive: true});
  if (window.ResizeObserver) new ResizeObserver(function () { renderWindow(true); }).observe(listScroll);
  el.list.addEventListener("keydown", function (e) {
    var button = e.target.closest(".lc-open"); if (!button) return;
    var i = state.results.findIndex(function (c) { return c.id === button.dataset.id; }), next = i;
    if (e.key === "ArrowDown" || (e.key === "Tab" && !e.shiftKey)) next++;
    else if (e.key === "ArrowUp" || (e.key === "Tab" && e.shiftKey)) next--;
    else if (e.key === "Home") next = 0;
    else if (e.key === "End") next = state.results.length - 1;
    else return;
    if (next >= 0 && next < state.results.length) { e.preventDefault(); revealRow(state.results[next].id, true); }
  });
  function rowHtml(c) {
    var d = c._d != null ? '<span class="lc-dist">' + fmtKm(c._d) + ' <span class="lc-sl">straight-line</span></span>' : "";
    return '<li class="lc-row" data-id="' + c.id + '"><button type="button" class="lc-open" data-id="' + c.id + '">' +
      '<span class="lc-rn">' + esc(displayName(c)) + "</span>" +
      '<span class="lc-ra">' + esc(address({ m: c.m, p: c.p })) + "</span>" +
      (c.z ? '<span class="lc-rz"><i class="lc-zk ' + (hasKT(c) ? "kt" : "pd") + '" aria-hidden="true"></i>PhilHealth Z Benefits: ' + esc(zPackages(c)) + "</span>" : "") +
      '<span class="lc-rm">' + (c.z ? '<span class="lc-badge z">' + esc(c.lv) + "</span>" : "") +
      '<span class="lc-badge ' + (c.g === "G" ? "g" : "p") + '">' + (c.g === "G" ? "Government" : "Private") + "</span>" +
      (isPrecise(c) ? "" : '<span class="lc-approx">approximate location</span>') + d + "</span></button></li>";
  }
  function renderList(note) {
    var res = state.results;
    el.list.innerHTML = "";
    var parts = [];
    if (state.q) parts.push("matching “" + state.q + "”");
    if (state.muni) parts.push("in " + state.muni); else if (state.prov) parts.push("in " + state.prov); else if (state.region) parts.push("in " + state.region);
    if (state.sector) parts.push(state.sector === "G" ? "government" : "private");
    if (state.nearMode && state.here && !note) parts.push("within " + NEAR_KM + " km of you");
    if (state.areaOnly) parts.push("in the map view");
    var nz = res.filter(function (c) { return c.z; }).length, nc = res.length - nz;
    var head = num(nc) + (nc === 1 ? " clinic" : " clinics") +
      (nz ? " and Z Benefits: " + num(nz) + " facilities; some offer both" : "") + (parts.length ? " " + parts.join(", ") : "");
    el.count.textContent = num(res.length) + " centers in this view";
    el.msg.hidden = !note && res.length > 0;
    if (!res.length) {
      el.msg.innerHTML = '<p><b>No clinics match.</b> Clear the filters, or search for a nearby city or province.</p>' +
        '<button type="button" class="lc-btn" data-act="clear">Clear filters</button>';
    } else if (note) {
      el.msg.innerHTML = "<p>" + esc(note) + "</p>";
    }
    announce(head + (note ? ". " + note : ""));
    listScroll.scrollTop = 0; renderWindow(true);
    updateSheetPeek();
  }

  function update(opts) {
    var note = compute();
    renderList(note);
    if (opts && opts.keepMap) refreshMarkers(); else syncMap();
  }

  // ── card ──────────────────────────────────────────────────────────────────────────────────────────────────
  function cardHtml(c) {
    var ph = (c.t || []).map(function (t) {
      return t[1] ? '<a class="lc-act" href="tel:' + t[1] + '">Call ' + esc(t[0]) + "</a>"
        : '<span class="lc-plain" title="This number has no area code in PhilHealth’s list">' + esc(t[0]) + " <small>(no area code listed)</small></span>";
    }).join("");
    var em = (c.e || []).map(function (e) {
      return e[1] ? '<a class="lc-act" href="mailto:' + esc(e[0]) + '">Email ' + esc(e[0]) + "</a>"
        : '<span class="lc-plain">' + esc(e[0]) + " <small>(as printed by PhilHealth; may be incomplete)</small></span>";
    }).join("");
    var dirs = dirLinks(c).map(function (d) {
      return '<a class="lc-dir" href="' + esc(d[1]) + '" target="_blank" rel="noopener">' + d[0] + "</a>";
    }).join("");
    var dist = c._d != null ? '<p class="lc-dline">' + fmtKm(c._d) + " away, straight-line distance (the road is longer).</p>" : "";
    // same place on the other list: the two cards link to each other, never merged (Dr. Rivero, Dec 2 2026)
    var other = BYID[c.z ? c.f : c.zf], twin = "";
    if (other) {
      twin = '<div class="lc-twin"><p>' + (c.z
        ? "The same place is also on PhilHealth’s freestanding dialysis clinic list, which has its own card with phone numbers."
        : "The same place is also on PhilHealth’s Z Benefits list: " + esc(zPackages(other)) + ".") + "</p>" +
        '<button type="button" class="lc-btn" data-act="twin" data-id="' + other.id + '">' +
        (c.z ? "Open the dialysis clinic card" : "Open the Z Benefits card") + "</button></div>";
    }
    var none = c.z
      ? '<p class="lc-none">No phone number or email in PhilHealth’s Z Benefits list. Call the ' + noun(c) + " and ask for its Z Benefits coordinator.</p>"
      : '<p class="lc-none">No phone number or email in PhilHealth’s list.</p>';
    return '<div class="lc-cardtop"><button type="button" class="lc-back" data-act="back">✕ Close details</button></div>' +
      '<h2 class="lc-cn" tabindex="-1" id="lc-cn">' + esc(displayName(c)) + "</h2>" +
      '<p class="lc-cmeta">' + (c.z ? '<span class="lc-badge z">' + esc(c.lv) + "</span> " : "") +
      '<span class="lc-badge ' + (c.g === "G" ? "g" : "p") + '">' + (c.g === "G" ? "Government" : "Private") + "</span> " +
      (c.z ? "" : '<span class="lc-acc">' + esc(accText(c)) + "</span>") + "</p>" +
      (c.z ? '<p class="lc-zlabel"><i class="lc-zk ' + (hasKT(c) ? "kt" : "pd") + '" aria-hidden="true"></i>' + esc(zLabel(c)) + "</p>" +
             '<p class="lc-znote">' + esc(zNote(c)) + "</p>" : "") +
      // Hospital context: only existing Z Benefits hospital cards get a slot.
      (c.z && c.h ? '<div class="lc-hospital-context" id="lc-hospital-context"></div>' : '') +
      '<p class="lc-addr">' + esc(address(c)) + "</p>" + dist +
      '<p class="lc-prec ' + (isPrecise(c) ? "ok" : "approx") + '">' + esc(precText(c)) + "</p>" +
      (c.k ? '<p class="lc-knote">' + esc(c.k) + "</p>" : "") + twin +
      '<div class="lc-grp"><h3>Contact</h3>' + (ph || em ? '<div class="lc-acts">' + ph + em + "</div>" : none) + "</div>" +
      '<div class="lc-grp"><h3>Directions</h3><div class="lc-dirs">' + dirs + "</div>" +
      '<p class="lc-small">' + (isPrecise(c) ? "Opens at the mapped point." : "Searches the " + noun(c) + "’s name and address, because the map point is approximate.") + "</p></div>" +
      '<div class="lc-grp lc-tools"><button type="button" class="lc-btn" data-act="copy">Copy contact details</button>' +
      '<button type="button" class="lc-btn" data-act="link">Copy link to this ' + noun(c) + "</button>" +
      '<a class="lc-btn" href="' + esc(reportHref(c)) + '">Report wrong details</a></div>' +
      (c.z
        ? '<p class="lc-src">' + esc(zSourceLine()) + ' <a href="' + esc(ZMETA.source) + '" target="_blank" rel="noopener">PhilHealth’s Z Benefits list (PDF)</a></p>'
        : '<p class="lc-src">' + esc(sourceLine()) + ' <a href="' + esc(META.source) + '" target="_blank" rel="noopener">PhilHealth’s list</a></p>');
  }

  function openCard(id, opts) {
    var c = BYID[id];
    if (!c) return false;
    opts = opts || {};
    window.dispatchEvent(new CustomEvent("lc:close-drawers"));
    if (!opts.fromHistory) {
      var url = location.pathname + "?c=" + id;
      if (state.selected || (history.state && history.state.lcDrawer)) history.replaceState({ c: id, lcSheet: true }, "", url); else history.pushState({ c: id, lcSheet: true }, "", url);
    }
    if (!state.selected) lastFocus = document.activeElement;
    state.selected = id;
    revealRow(id, false);
    refreshMarkers();
    state.stack = null;
    if (state.here) c._d = km(state.here, c);
    // Financial assistance layer: stable hospital identity for its opt-in badge.
    el.card.dataset.centerId = c.id;
    el.card.innerHTML = cardHtml(c);
    // Transport layer: card extension; data is requested only after opt-in.
    el.card.insertAdjacentHTML("beforeend", '<div class="lc-grp lc-transport-card"></div>');
    window.dispatchEvent(new CustomEvent("rcm:locator-card", { detail: c }));
    // Hospital context: render cached details synchronously; first request is deferred.
    cardCallbacks.forEach(function (fn) { fn(c); });
    el.card.hidden = false;
    el.panel.classList.add("lc-has-card");
    if (!opts.fromHistory) window.dispatchEvent(new CustomEvent("lc:details"));
    var h = $("lc-cn");
    if (h) h.focus({ preventScroll: true });
    el.card.scrollTop = 0;
    highlight(id, true);
    if (map && mapReady) {
      var z = opts.noFly ? map.getZoom() : Math.max(map.getZoom(), isPrecise(c) ? 15 : 13);
      var o = { center: [c.x, c.y], zoom: z, padding: mapPadding() };
      if (reduce) map.jumpTo(o); else map.easeTo(o);
    }
    document.title = displayName(c) + " · Find Kidney Care";
    return true;
  }
  function closeCard(fromHistory) {
    if (!state.selected) return;
    var closedId = state.selected;
    state.selected = null;
    refreshMarkers();
    delete el.card.dataset.centerId; // Financial assistance: clear hospital identity.
    el.card.hidden = true; el.card.innerHTML = "";
    el.panel.classList.remove("lc-has-card");
    highlight(null, true);
    if (map && mapReady) map.easeTo({padding:mapPadding()});
    document.title = CFG.title;
    if (!fromHistory) { if (history.state && history.state.lcSheet) history.back(); else history.replaceState({}, "", location.pathname); }
    var back = document.querySelector("#lc-centers.atl-drw:not(.atl-open)") ? document.querySelector(".atl-tab-l") : (lastFocus && document.contains(lastFocus) ? lastFocus : el.listhead);
    if (back) back.focus();
    revealRow(closedId, true);
    setSheet(phoneMq.matches ? "closed" : null);
  }

  function showStack(ids) {
    var items = ids.map(function (id) { return BYID[id]; }).filter(Boolean);
    if (state.selected) closeCard(true);
    window.dispatchEvent(new CustomEvent("lc:close-drawers"));
    if (history.state && (history.state.lcSheet || history.state.lcDrawer)) history.replaceState({lcSheet:true}, "", location.pathname);
    else history.pushState({lcSheet:true}, "", location.pathname);
    el.card.innerHTML = '<div class="lc-cardtop"><button type="button" class="lc-back" data-act="back">✕ Close details</button></div>' +
      '<h2 class="lc-cn" tabindex="-1" id="lc-cn">' + items.length + (items.some(function (c) { return c.z; }) ? " facilities; some offer both" : " clinics") + " in this area</h2>" +
      '<p class="lc-small">These share one map point, usually a barangay or city center, or the same building. Choose one to see its details.</p>' +
      '<ol class="lc-list lc-stack">' + items.map(rowHtml).join("") + "</ol>";
    lastFocus = document.activeElement;
    el.card.hidden = false;
    el.panel.classList.add("lc-has-card");
    state.stack = ids;
    if (map && mapReady && items.length) {
      var move = {center:[items[0].x,items[0].y],padding:mapPadding()};
      if (reduce) map.jumpTo(move); else map.easeTo(move);
    }
    window.dispatchEvent(new CustomEvent("lc:details"));
    $("lc-cn").focus();
    announce(items.length + " facilities in this area");
  }

  // Atlas owns margin drawers; the independent card occupies half the map height.
  var sheet = "closed";
  function setSheet() { el.panel.inert = false; }
  function openList() { window.dispatchEvent(new CustomEvent("lc:search")); }
  function updateSheetPeek() {}
  function phoneDrawers() {
    if (CFG.phase3) {
      $("lc-support").hidden = false;
      ["YAKAP primary care", "GAMOT providers", "Local medical assistance"].forEach(function (label) {
        var row = document.createElement("p"); row.textContent = label + " · Coming soon";
        $("lc-support-layers").appendChild(row);
      });
    }
    ["pointerdown", "pointermove", "pointerup", "wheel", "touchstart", "touchmove"].forEach(function (type) {
      el.card.addEventListener(type, function (e) { e.stopPropagation(); }, {passive:true});
    });
    [["hd", "Clinic markers", "Circles: private / government; hollow points mark approximate areas. PhilHealth · " + fmtDate(META.as_of) + ". Coverage: accredited freestanding hemodialysis clinics only."],
     ["kt", "Transplant", "Purple diamonds; hollow diamonds mark approximate areas. PhilHealth · " + fmtDate(ZMETA.as_of) + ". Coverage: contracted kidney transplant facilities in this list."],
     ["pd", "PD First", "Navy squares; hollow squares mark approximate areas. PhilHealth · " + fmtDate(ZMETA.as_of) + ". Coverage: contracted peritoneal dialysis facilities in this list; some also offer transplant."]].forEach(function (row) {
      var wrap = document.createElement("div"), button = document.createElement("button"), note = document.createElement("p");
      wrap.className = "lc-layer"; button.type = "button"; button.className = "lc-chip";
      button.textContent = row[1]; button.id = "lc-marker-" + row[0]; button.setAttribute("aria-pressed", "true");
      note.id = button.id + "-note"; note.className = "lc-pop-note"; note.textContent = row[2];
      button.setAttribute("aria-controls", note.id); wrap.append(button, note); $("lc-marker-layers").appendChild(wrap);
      button.addEventListener("click", function () {
        markerOn[row[0]] = !markerOn[row[0]]; button.setAttribute("aria-pressed", String(markerOn[row[0]])); note.hidden = !markerOn[row[0]];
        refreshMarkers();
      });
    });
    el.area.checked = true;
    document.querySelector(".lc-ptools").appendChild(document.createTextNode("Some facilities offer both services."));
  }
  // ── map (MapLibre GL JS, loaded after first paint) ───────────────────────────────────────────────────────
  function isDark() { return /(^|\s)dark(\s|$)/.test(document.documentElement.getAttribute("data-theme") || ""); }
  function styleUrl() { return isDark() ? BASEMAP.dark : BASEMAP.light; }
  function mapPadding() { var h = document.querySelector(".lc-mapwrap").clientHeight; return {top:24,bottom:el.card.hidden ? 40 : Math.round(h / 2) + 16,left:44,right:44}; }
  function loadScript(src) {
    return new Promise(function (ok, fail) {
      var s = document.createElement("script"); s.src = src; s.async = true;
      s.onload = ok; s.onerror = fail; document.head.appendChild(s);
    });
  }
  function loadCss(href) {
    var l = document.createElement("link"); l.rel = "stylesheet"; l.href = href; document.head.appendChild(l);
  }
  function mapMessage(t) {
    el.mapmsg.textContent = t || "";
    el.mapmsg.hidden = !t;
  }
  function startMap() {
    if (mapLoading) return;
    mapLoading = true;
    if (navigator.onLine === false) { mapMessage("Map needs a connection. The list still works."); mapLoading = false; return; }
    loadCss(CFG.maplibreCss);
    var p = loadScript(CFG.maplibre);
    if (BASEMAP.pmtiles) p = p.then(function () { return loadScript(CFG.pmtilesJs); });
    p.then(initMap, function () { mapLoading = false; mapMessage("Map needs a connection. The list still works."); });
  }

  var markerOn = {hd:true, kt:true, pd:true};
  function markerVisible(c) { return c.z ? ((hasKT(c) && markerOn.kt) || (hasPD(c) && markerOn.pd)) : markerOn.hd; }
  function geojson() {
    return {
      type: "FeatureCollection",
      features: state.results.filter(function (c) { return c.id !== state.selected && markerVisible(c); }).map(function (c) {
        return { type: "Feature", geometry: { type: "Point", coordinates: [c.x, c.y] },
          properties: { id: c.id, g: c.g, z: c.z ? 1 : 0, icon: c.z ? "z-" + (hasKT(c) ? "kt" : "pd") + (isPrecise(c) ? "" : "-a") : "", kt: c.z && hasKT(c) ? 1 : 0, ex: isPrecise(c) ? 1 : 0 } };
      })
    };
  }
  // Z Benefits facilities: not clustered with the clinics, drawn on top as their own shapes
  function zgeojson() {
    return {
      type: "FeatureCollection",
      features: state.results.filter(function (c) { return c.z && markerVisible(c); }).map(function (c) {
        return { type: "Feature", geometry: { type: "Point", coordinates: [c.x, c.y] },
          properties: { id: c.id, icon: "z-" + (hasKT(c) ? "kt" : "pd") + (isPrecise(c) ? "" : "-a"), kt: hasKT(c) ? 1 : 0 } };
      })
    };
  }
  // diamond (kidney transplant, purple) and square (peritoneal dialysis only, navy); approximate points are hollow
  function zIcon(shape, color, hollow) {
    var r = 2, s = 26 * r, cv = document.createElement("canvas");
    cv.width = cv.height = s;
    var g = cv.getContext("2d"), m = s / 2, lw = 2.5 * r;
    g.beginPath();
    if (shape === "diamond") { var d = 11.5 * r; g.moveTo(m, m - d); g.lineTo(m + d, m); g.lineTo(m, m + d); g.lineTo(m - d, m); g.closePath(); }
    else { var h = 8 * r; g.rect(m - h, m - h, 2 * h, 2 * h); }
    g.lineJoin = "round";
    if (hollow) {
      g.fillStyle = "#ffffff"; g.fill(); g.lineWidth = lw * 1.4; g.strokeStyle = color; g.stroke();
      g.beginPath(); g.arc(m, m, 2.6 * r, 0, Math.PI * 2); g.fillStyle = color; g.fill();
    } else {
      g.fillStyle = color; g.fill(); g.lineWidth = lw; g.strokeStyle = "#ffffff"; g.stroke();
    }
    return { img: g.getImageData(0, 0, s, s), ratio: r };
  }
  function addIcons() {
    [["z-kt", "diamond", COLORS.kt, false], ["z-kt-a", "diamond", COLORS.kt, true],
     ["z-pd", "square", COLORS.pd, false], ["z-pd-a", "square", COLORS.pd, true]].forEach(function (a) {
      if (map.hasImage(a[0])) return;
      var i = zIcon(a[1], a[2], a[3]);
      map.addImage(a[0], i.img, { pixelRatio: i.ratio });
    });
  }

  function addLayers() {
    if (!map.getSource("clinics")) {
      map.addSource("clinics", { type: "geojson", data: geojson(), cluster: true, clusterMaxZoom: 22, clusterRadius: 44, maxzoom: 23 });
    }
    if (!map.getSource("zfac")) map.addSource("zfac", { type: "geojson", data: zgeojson() });
    addIcons();
    if (!map.getSource("sel")) map.addSource("sel", { type: "geojson", data: { type: "FeatureCollection", features: [] } });
    if (!map.getSource("me")) map.addSource("me", { type: "geojson", data: { type: "FeatureCollection", features: [] } });
    var dark = isDark(), ring = dark ? "#0f1520" : "#ffffff", font = [BASEMAP.font];
    var add = function (l) { if (!map.getLayer(l.id)) map.addLayer(l); };
    add({ id: "sel-area", type: "circle", source: "sel", filter: ["==", ["get", "kind"], "area"],
      paint: { "circle-color": COLORS.sel, "circle-opacity": 0.08, "circle-stroke-color": COLORS.sel, "circle-stroke-width": 1,
        "circle-stroke-opacity": 0.45, "circle-radius": ["get", "r0"] } });
    add({ id: "clusters", type: "circle", source: "clinics", filter: ["has", "point_count"],
      paint: { "circle-color": COLORS.cluster, "circle-stroke-color": "#ffffff", "circle-stroke-width": 2,
        "circle-radius": ["step", ["get", "point_count"], 22, 50, 24, 150, 29] } });
    add({ id: "cluster-count", type: "symbol", source: "clinics", filter: ["has", "point_count"],
      layout: { "text-field": ["get", "point_count_abbreviated"], "text-font": font, "text-size": 13, "text-allow-overlap": true },
      paint: { "text-color": "#ffffff" } });
    add({ id: "pts", type: "circle", source: "clinics", filter: ["all", ["!", ["has", "point_count"]], ["==", ["get", "z"], 0]],
      paint: {
        "circle-radius": ["interpolate", ["linear"], ["zoom"], 5, 5, 12, 7, 16, 9],
        "circle-color": ["case", ["==", ["get", "ex"], 1], ["match", ["get", "g"], "G", COLORS.G, COLORS.P], ring],
        "circle-opacity": ["case", ["==", ["get", "ex"], 1], 1, 0.92],
        "circle-stroke-color": ["case", ["==", ["get", "ex"], 1], "#ffffff", ["match", ["get", "g"], "G", COLORS.G, COLORS.P]],
        "circle-stroke-width": ["case", ["==", ["get", "ex"], 1], 2, 3]
      } });
    add({ id: "zpts", type: "symbol", source: "clinics", filter: ["all", ["!", ["has", "point_count"]], ["==", ["get", "z"], 1]],
      layout: { "icon-image": ["get", "icon"], "icon-allow-overlap": true, "icon-ignore-placement": true,
        "icon-size": ["interpolate", ["linear"], ["zoom"], 5, 0.8, 12, 1, 16, 1.15],
        "symbol-sort-key": ["get", "kt"] } });
    add({ id: "selected-dot", type: "circle", source: "sel", filter: ["==", ["get", "selected"], true],
      paint: { "circle-radius": 7, "circle-color": ["get", "color"], "circle-stroke-color": "#ffffff", "circle-stroke-width": 2 } });
    add({ id: "sel-pt", type: "circle", source: "sel", filter: ["==", ["get", "kind"], "pt"],
      paint: { "circle-radius": 13, "circle-color": "rgba(0,0,0,0)", "circle-stroke-color": COLORS.sel, "circle-stroke-width": 4 } });
    add({ id: "me", type: "circle", source: "me",
      paint: { "circle-radius": 8, "circle-color": "#2563eb", "circle-stroke-color": "#ffffff", "circle-stroke-width": 3 } });
    addOverlays();
    topLayers();
    highlight(state.selected || hoverId, false);
    if (state.here) setMe(state.here);
  }

  function topLayers() {
    ["sel-area", "selected-dot", "sel-pt", "me"].forEach(function (id) { if (map.getLayer(id)) map.moveLayer(id); });
  }
  function refreshMarkers() {
    if (map && mapReady && map.getSource("clinics")) map.getSource("clinics").setData(geojson());
  }
  var overlayCredits = [], overlayKeys = [], overlayCallbacks = [], attrib = null, attribFrame = null, attribText = null;
  function setOverlayCredit(key, html) {
    var i = overlayKeys.indexOf(key);
    if (i >= 0) { overlayKeys.splice(i, 1); overlayCredits.splice(i, 1); }
    if (html != null) { overlayKeys.push(key); overlayCredits.push(html); }
    setAttribution();
  }
  function setAttribution() {
    if (!map || attribFrame !== null) return;
    // MapLibre snapshots event listeners: removing a control during dispatch leaves
    // its queued data handler with no _map. Rebuild only after dispatch completes.
    attribFrame = window.requestAnimationFrame(function () {
      attribFrame = null;
      var sources = (map.getStyle() || {}).sources || {};
      var supplied = Object.keys(sources).some(function (key) { var source = map.getSource(key);
        return /openstreetmap/i.test((source && source.attribution) || sources[key].attribution || ""); });
      var sourceCredits = Object.keys(sources).map(function (key) {
        var source = map.getSource(key);
        return (source && source.attribution) || sources[key].attribution || "";
      }).filter(Boolean);
      var osmSeen = false;
      var credits = [CFG.attribution].concat(supplied ? [] : [BASEMAP.credit], sourceCredits, overlayCredits).map(function (credit) {
        return credit.replace(/(?:©\s*)?<a\b[^>]*href=["'][^"']*openstreetmap\.org[^"']*["'][^>]*>.*?<\/a>(?:\s*\(ODbL\))?/gi, function (link) {
          if (osmSeen) return "";
          osmSeen = true; return link;
        }).replace(/^[\s·|]+|[\s·|]+$/g, "");
      }).filter(function (credit, i, all) { return credit && all.indexOf(credit) === i; });
      var text = JSON.stringify(credits);
      if (attrib && text === attribText) return;
      if (attrib) map.removeControl(attrib);
      attrib = new window.maplibregl.AttributionControl({ compact: true, customAttribution: credits });
      // Custom list includes source credits; prevent MapLibre from adding them twice.
      attrib._updateAttributions = function () {
        if (this._innerContainer) this._innerContainer.innerHTML = credits.join(" | ");
      };
      map.addControl(attrib, "bottom-right");
      attribText = text;
    });
  }

  function addOverlays() {
    // Overlay fill layers must use beforeId "clusters" so markers stay on top.
    overlayCallbacks.forEach(function (fn) { fn(map); });
  }
  window.RCMLocator = { financialAssistance: CFG.financialAssistance === true, map: function () { return map; }, setOverlayCredit: setOverlayCredit,
    // Hospital context extension; independent of map availability.
    onCard: function (fn) { cardCallbacks.push(fn); if (state.selected && BYID[state.selected]) fn(BYID[state.selected]); },
    onLayers: function (fn) { overlayCallbacks.push(fn); if (map && mapReady) { fn(map); topLayers(); } } };

  // POPCEN overlay: no source, archive header or tiles are requested before opt-in.
  var popOn = false, popMode = "ratio", popPopup = null;
  var popIds = ["pop-fill", "pop-hatch", "pop-outline"];
  var popRanges = { ratio: ["<70k", "70–100k", "100–150k", "150–250k", "≥250k"],
    population: ["<300k", "300–600k", "600k–1M", "1–1.5M", "≥1.5M"] };
  function popPalette() {
    var shade = document.documentElement.getAttribute("data-shade");
    if (shade === "epaper") return ["#f2f2f2", "#cfcfcf", "#a3a3a3", "#757575", "#404040"];
    if (isDark() && shade !== "dim") return ["#2e2548", "#453b72", "#6a5fa3", "#9e9ac8", "#d9d6ef"];
    return ["#efedf5", "#cbc9e2", "#9e9ac8", "#756bb1", "#54278f"];
  }
  function popColor() {
    var palette = popPalette(), ratio = popMode === "ratio";
    var breaks = ratio ? [70000, 100000, 150000, 250000] : [300000, 600000, 1000000, 1500000];
    var expr = ["step", ["coalesce", ["get", ratio ? "people_per_clinic" : "pop2024"], 0], palette[0]];
    breaks.forEach(function (value, i) { expr.push(value, palette[i + 1]); });
    return expr;
  }
  function popHatch() {
    var dark = isDark(), data = new Uint8Array(8 * 8 * 4);
    for (var y = 0; y < 8; y++) for (var x = 0; x < 8; x++) {
      var i = (y * 8 + x) * 4, line = (x + y) % 8 < 2;
      var gray = dark ? (line ? 185 : 75) : (line ? 110 : 220);
      data[i] = data[i + 1] = data[i + 2] = gray; data[i + 3] = 255;
    }
    return { width: 8, height: 8, data: data };
  }
  function paintPopulation() {
    var legend = $("lc-pop-legend");
    if (legend) legend.innerHTML = popRanges[popMode].map(function (label, i) {
      return '<span><i style="background:' + popPalette()[i] + '"></i>' + esc(label) + '</span>';
    }).join("") + (popMode === "ratio" ? '<span><i class="lc-hatch-key"></i>No clinic listed</span>' : "");
    if (!map || !map.getLayer("pop-fill")) return;
    map.setPaintProperty("pop-fill", "fill-color", popColor());
    map.setFilter("pop-fill", popMode === "ratio" ? ["!=", ["get", "hd_clinics"], 0] : null);
    map.setLayoutProperty("pop-hatch", "visibility", popMode === "ratio" ? "visible" : "none");
    map.updateImage("pop-hatch-image", popHatch());
    map.setPaintProperty("pop-outline", "line-color", isDark() ? "#b8b6c4" : "#666272");
  }
  function populationLayers() {
    if (!popOn || !map.getLayer("clusters")) return;
    if (!map.getSource("pop")) map.addSource("pop", { type: "vector", url: "pmtiles://" + CFG.population });
    if (!map.hasImage("pop-hatch-image")) map.addImage("pop-hatch-image", popHatch());
    if (!map.getLayer("pop-fill")) {
      map.addLayer({ id: "pop-fill", type: "fill", source: "pop", "source-layer": "areas",
        paint: { "fill-color": popColor(), "fill-opacity": 0.6 } }, "clusters");
      map.addLayer({ id: "pop-hatch", type: "fill", source: "pop", "source-layer": "areas",
        filter: ["==", ["get", "hd_clinics"], 0], paint: { "fill-pattern": "pop-hatch-image", "fill-opacity": 0.6 } }, "clusters");
      map.addLayer({ id: "pop-outline", type: "line", source: "pop", "source-layer": "areas",
        paint: { "line-color": "#666272", "line-width": 0.6, "line-opacity": 0.65 } }, "clusters");
    }
    paintPopulation();
  }
  window.RCMLocator.onLayers(populationLayers);
  function showPopulation(point) {
    if (!popOn || !map || !map.getLayer("pop-fill")) return;
    var markers = ["clusters", "pts", "zpts", "sel-pt", "selected-dot", "fa-clusters", "fa-points"].filter(function (id) { return !!map.getLayer(id); });
    if (map.queryRenderedFeatures(point, { layers: markers }).length) return;
    var features = map.queryRenderedFeatures(point, { layers: ["pop-fill", "pop-hatch"] });
    if (!features.length) { announce("No population area at this point. Move the map and try again."); return; }
    var p = features[0].properties;
    var lines = [p.name, "2024 population: " + num(+p.pop2024), "Dialysis clinics (hemodialysis): " + num(+p.hd_clinics),
      +p.hd_clinics === 0 ? "No clinic listed" : "People per clinic: " + num(+p.people_per_clinic)];
    if (popPopup) popPopup.remove();
    popPopup = new window.maplibregl.Popup({ maxWidth: "270px", focusAfterOpen: false }).setLngLat(map.unproject(point))
      .setHTML('<div class="lc-pop-popup"><b>' + esc(lines[0]) + '</b><p>' + lines.slice(1).map(esc).join('<br>') + '</p></div>').addTo(map);
    announce(lines.join(". "));
  }
  function initPopulation() {
    var slot = $("lc-population-layers");
    $("lc-layers").hidden = false;
    // Financial assistance integration: preserve independently registered layer controls.
    slot.insertAdjacentHTML("beforeend", '<div class="lc-layer"><button type="button" class="lc-chip" id="lc-pop-toggle" aria-pressed="false" aria-controls="lc-pop-options">Population</button>' +
      '<div id="lc-pop-options" hidden><div class="lc-pop-switch" role="group" aria-label="Population view">' +
      '<button type="button" class="lc-chip" id="lc-pop-ratio" aria-pressed="true">People per clinic</button>' +
      '<button type="button" class="lc-chip" id="lc-pop-total" aria-pressed="false">Population</button></div>' +
      '<div id="lc-pop-legend" class="lc-pop-legend" aria-label="Population legend"></div>' +
      '<p class="lc-pop-note">PSA 2024 POPCEN · July 1, 2024. Coverage: provinces and highly urbanized cities. A rough guide to access, not a measure of need. Clinics near borders also serve neighboring areas. Counts clinics, not machines or slots.</p>' +
      '<button type="button" class="lc-linkbtn" id="lc-pop-center">Area at map center</button></div></div>');

    $("lc-pop-toggle").addEventListener("click", function () {
      popOn = !popOn;
      this.setAttribute("aria-pressed", String(popOn)); $("lc-pop-options").hidden = !popOn;
      if (popOn) {
        populationLayers(); topLayers();
        setOverlayCredit("pop", 'Boundaries: <a href="https://data.humdata.org/dataset/cod-ab-phl" target="_blank" rel="noopener">NAMRIA, PSA via OCHA HDX (CC BY-IGO)</a> · Population: <a href="https://psa.gov.ph/statistics/population-and-housing" target="_blank" rel="noopener">PSA 2024 POPCEN (July 1, 2024)</a>');
      } else {
        if (popPopup) popPopup.remove();
        popIds.slice().reverse().forEach(function (id) { if (map.getLayer(id)) map.removeLayer(id); });
        if (map.getSource("pop")) map.removeSource("pop");
        if (map.hasImage("pop-hatch-image")) map.removeImage("pop-hatch-image");
        setOverlayCredit("pop", null);
      }
      announce("Population layer " + (popOn ? "on" : "off"));
    });
    [["lc-pop-ratio", "ratio"], ["lc-pop-total", "population"]].forEach(function (pair) {
      $(pair[0]).addEventListener("click", function () {
        popMode = pair[1];
        $("lc-pop-ratio").setAttribute("aria-pressed", String(popMode === "ratio"));
        $("lc-pop-total").setAttribute("aria-pressed", String(popMode === "population"));
        if (popPopup) popPopup.remove(); paintPopulation();
      });
    });
    $("lc-pop-center").addEventListener("click", function () { showPopulation(map.project(map.getCenter())); });
    map.on("click", function (e) { showPopulation(e.point); });
    paintPopulation();
  }

  // House hero motif: defer until load/idle, CSS motion only, pause when out of view or hidden.
  function initHero() {
    var hero = document.querySelector(".kc-anim"), visible = false;
    if (!hero) return;
    function sync() {
      var run = visible && !document.hidden;
      if (hero.classList.contains("kc-running") !== run) hero.classList.toggle("kc-running", run);
    }
    if ("IntersectionObserver" in window) new IntersectionObserver(function (entries) { visible = entries[0].isIntersecting; sync(); }).observe(hero);
    document.addEventListener("visibilitychange", sync);
  }
  window.addEventListener("load", function () {
    if (window.requestIdleCallback) window.requestIdleCallback(initHero); else setTimeout(initHero, 500);
  });

  var hoverId = null;
  function highlight(id, fromList) {
    if (fromList !== false && !id) hoverId = null;
    if (!map || !mapReady || !map.getSource("sel")) return;
    var c = id && BYID[id];
    var feats = [];
    if (c) {
      feats.push({ type: "Feature", geometry: { type: "Point", coordinates: [c.x, c.y] }, properties: { kind: "pt", selected: id === state.selected, color: c.z ? (hasKT(c) ? COLORS.kt : COLORS.pd) : COLORS[c.g] || COLORS.P } });
      var m = RADIUS_M[c.q];
      if (m && id === state.selected) {
        var px0 = m / (156543.03 * Math.cos(c.y * Math.PI / 180));
        feats.push({ type: "Feature", geometry: { type: "Point", coordinates: [c.x, c.y] }, properties: { kind: "area", r0: px0 } });
      }
    }
    topLayers();
    map.getSource("sel").setData({ type: "FeatureCollection", features: feats });
    if (map.getLayer("sel-area")) {
      var r = feats[1] ? feats[1].properties.r0 : 0;
      map.setPaintProperty("sel-area", "circle-radius", ["interpolate", ["exponential", 2], ["zoom"], 0, r, 22, r * Math.pow(2, 22)]);
    }
  }
  function setMe(p) {
    if (!map || !mapReady || !map.getSource("me")) return;
    map.getSource("me").setData({ type: "FeatureCollection", features: p ? [{ type: "Feature", geometry: { type: "Point", coordinates: [p.x, p.y] }, properties: {} }] : [] });
  }

  function syncMap() {
    if (!map || !mapReady || !map.getSource("clinics")) return;
    map.getSource("clinics").setData(geojson());
    if (map.getSource("zfac")) map.getSource("zfac").setData(zgeojson());
    var res = state.results;
    if (state.areaOnly || !res.length) return;
    if (state.here && state.nearMode) {
      var pts = res.slice(0, 40).map(function (c) { return [c.x, c.y]; }).concat([[state.here.x, state.here.y]]);
      fit(pts, 13);
    } else if (state.q || state.region || state.prov || state.muni) {
      fit(res.map(function (c) { return [c.x, c.y]; }), 14);
    }
  }
  function fit(pts, maxZoom) {
    var minX = 180, minY = 90, maxX = -180, maxY = -90;
    pts.forEach(function (p) { minX = Math.min(minX, p[0]); maxX = Math.max(maxX, p[0]); minY = Math.min(minY, p[1]); maxY = Math.max(maxY, p[1]); });
    map.fitBounds([[minX, minY], [maxX, maxY]], { padding: mapPadding(), maxZoom: maxZoom, animate: !reduce, duration: reduce ? 0 : 700 });
  }

  function initMap() {
    var ml = window.maplibregl;
    if (!ml) { mapMessage("The map could not load. The list still works."); return; }
    if (BASEMAP.pmtiles && window.pmtiles) {
      var proto = new window.pmtiles.Protocol();
      ml.addProtocol("pmtiles", proto.tile);
    }
    try {
      map = new ml.Map({
        container: el.map, style: styleUrl(), bounds: [[116.9, 4.5], [126.7, 21.2]], fitBoundsOptions: { padding: 10 },
        attributionControl: false, cooperativeGestures: false, dragRotate: false, pitchWithRotate: false,
        maxBounds: [[110, 0], [134, 25]], renderWorldCopies: false, maxZoom: 19
      });
    } catch (e) {
      mapMessage("Your browser cannot show the map. The list still works."); return;
    }
    // Register missing decorative basemap icons synchronously, including townhall.
    // The public style endpoint rejected retrieval (HTTP 403); retain its dated URL.
    map.on("styleimagemissing", function (e) {
      if (!map.hasImage(e.id)) map.addImage(e.id, {width: 1, height: 1, data: new Uint8Array(4)});
    });
    map.touchZoomRotate.disableRotation();
    map.addControl(new ml.NavigationControl({ showCompass: false }), "top-right");
    setAttribution();
    // basemap fallback (Dec 2 2026): our R2 Protomaps tiles first; OpenFreeMap ONCE per page load if the style JSON fails,
    // a basemap request fails, or no basemap tile arrives within CFG.fallbackMs. Never switches back (no loop).
    var canFallBack = !!CFG.fallback, fellBack = false, tileSeen = false, fbTimer = null;
    var OWN = { clinics: 1, zfac: 1, sel: 1, me: 1, pop: 1, transport: 1 }; // Transport is not a basemap source.
    function fallBack() {
      if (!canFallBack || fellBack) return;
      fellBack = true; canFallBack = false; clearTimeout(fbTimer);
      console.info("basemap fallback: openfreemap");
      BASEMAP = CFG.fallback;
      setAttribution();
      map.setStyle(styleUrl());
    }
    if (canFallBack) {
      fbTimer = setTimeout(function () { if (!tileSeen) fallBack(); }, CFG.fallbackMs || 8000);
      map.on("data", function (e) {
        if (e && e.dataType === "source" && e.tile && !OWN[e.sourceId]) { tileSeen = true; clearTimeout(fbTimer); }
      });
    }
    var failed = false;
    map.on("error", function (e) {
      var msg = String(e && e.error && (e.error.message || e.error) || "");
      if (e && e.sourceId === "transport") return; // Transport module owns its loading/error state.
      if (e && e.sourceId === "pop") { announce("Population areas could not load. Check your connection, then turn Population off and on to retry."); return; }
      var err = e && e.error, sourceId = e && e.sourceId;
      var transportFailure = !!(err && Number(err.status || err.statusCode) >= 400) ||
        /failed to fetch|fetch failed|fetch error|network|failed to load|load failed|error loading|could not load|HTTP(?: error)?[ :]+[45]\d\d/i.test(msg);
      // Fetch can itself throw TypeError; JavaScript/property-access errors are not basemap failures.
      var scriptFailure = /cannot read|cannot set|undefined is|is not a function/i.test(msg) ||
        (err && err.name === "TypeError" && !/fetch|network|load/i.test(msg));
      var sources = (map.getStyle() || {}).sources || {};
      var basemapFailure = sourceId && !OWN[sourceId] && Object.prototype.hasOwnProperty.call(sources, sourceId) && transportFailure;
      var errorUrl = String(err && err.url || "");
      var styleFailure = !sourceId && transportFailure &&
        (errorUrl === styleUrl() || msg.indexOf(styleUrl()) >= 0 || /style(?:[ ._-]*json| JSON)|load(?:ing)? (?:the )?style/i.test(msg));
      if (canFallBack && !scriptFailure && (styleFailure || basemapFailure)) { fallBack(); return; }
      if (!mapReady && !failed && /fetch|network|load/i.test(msg)) {
        failed = true; mapMessage("Map needs a connection. The list still works.");
      }
    });
    map.on("sourcedata", function (e) { if (e.sourceDataType === "metadata") setAttribution(); });
    map.on("style.load", function () { addLayers(); setAttribution(); });
    map.on("load", function () {
      mapReady = true; mapMessage("");
      initPopulation();
      addLayers();
      if (state.selected) openCard(state.selected, { fromHistory: true });
      else syncMap();
    });
    var onZ = function (e) { return map.getLayer("zpts") && map.queryRenderedFeatures(e.point, { layers: ["zpts"] }).length > 0; };
    map.on("click", "zpts", function (e) {
      var ids = [];
      map.queryRenderedFeatures(e.point, { layers: ["zpts", "pts"] }).forEach(function (f) {
        if (ids.indexOf(f.properties.id) < 0) ids.push(f.properties.id);
      });
      if (ids.length > 1) showStack(ids); else if (ids.length) openCard(ids[0], { noFly: true });
    });
    map.on("click", "clusters", function (e) {
      var f = e.features[0], src = map.getSource("clinics"), id = f.properties.cluster_id;
      // a stacked spot (clinics sharing one barangay or city point) opens a list instead of zooming forever
      Promise.all([Promise.resolve(src.getClusterLeaves(id, 300, 0)), Promise.resolve(src.getClusterExpansionZoom(id))]).then(function (r) {
        var leaves = r[0], z = r[1], a = leaves[0].geometry.coordinates, spread = 0;
        leaves.forEach(function (l) {
          spread = Math.max(spread, km({ y: a[1], x: a[0] }, { y: l.geometry.coordinates[1], x: l.geometry.coordinates[0] }));
        });
        if (spread < 0.08 || map.getZoom() >= 17) {
          showStack(leaves.map(function (l) { return l.properties.id; }));
          return;
        }
        var o = { center: f.geometry.coordinates, zoom: Math.min(z, 18) };
        if (reduce) map.jumpTo(o); else map.easeTo(o);
      });
    });
    map.on("click", "pts", function (e) {
      if (onZ(e)) return;
      var ids = [];
      map.queryRenderedFeatures(e.point, { layers: ["pts"] }).forEach(function (f) {
        if (ids.indexOf(f.properties.id) < 0) ids.push(f.properties.id);
      });
      if (ids.length > 1) showStack(ids); else if (ids.length) openCard(ids[0], { noFly: true });
    });
    ["clusters", "pts", "zpts"].forEach(function (l) {
      map.on("mouseenter", l, function () { map.getCanvas().style.cursor = "pointer"; });
      map.on("mouseleave", l, function () { map.getCanvas().style.cursor = ""; });
    });
    var moveT = null;
    map.on("moveend", function () {
      updateSheetPeek();
      if (!state.areaOnly && !phoneMq.matches) return;
      clearTimeout(moveT);
      moveT = setTimeout(function () { update({ keepMap: true }); }, 150);
    });
    // follow the site theme (theme.js sets data-theme on <html>); act only when light/dark actually changes
    var wasDark = isDark(), wasShade = document.documentElement.getAttribute("data-shade");
    new MutationObserver(function () {
      requestAnimationFrame(function () {
        var d = isDark();
        var shade = document.documentElement.getAttribute("data-shade");
        if (d === wasDark && shade === wasShade) return;
        wasShade = shade;
        if (d === wasDark) { paintPopulation(); return; }
        wasDark = d;
        map.setStyle(styleUrl());
      });
    }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme", "data-shade"] });
  }

  // ── near me ──────────────────────────────────────────────────────────────────────────────────────────────
  function nearMe() {
    if (!navigator.geolocation) { locationOff("Your browser cannot share a location. Type your city instead."); return; }
    el.near.setAttribute("aria-busy", "true");
    el.near.classList.add("busy");
    navigator.geolocation.getCurrentPosition(function (pos) {
      el.near.removeAttribute("aria-busy"); el.near.classList.remove("busy");
      state.here = { y: pos.coords.latitude, x: pos.coords.longitude };
      state.nearMode = true;
      el.near.setAttribute("aria-pressed", "true");
      setMe(state.here);
      if (map && mapReady) map.jumpTo({center:[state.here.x, state.here.y], zoom:11});
      if (state.selected) closeCard();
      update();
    }, function () {
      el.near.removeAttribute("aria-busy"); el.near.classList.remove("busy");
      locationOff("Location is off. Type your city or province instead.");
    }, { enableHighAccuracy: false, timeout: 12000, maximumAge: 300000 });
  }
  function locationOff(t) {
    el.msg.hidden = false;
    el.msg.innerHTML = "<p>" + esc(t) + "</p>";
    announce(t);
    el.q.focus();
  }

  // ── print the current list ────────────────────────────────────────────────────────────────────────────────
  function buildPrint() {
    var res = state.results;
    var rows = res.map(function (c) {
      return "<tr><td><b>" + esc(displayName(c)) + "</b><br>" + (c.z ? esc(c.lv) + ", " : "") + (c.g === "G" ? "Government" : "Private") + "</td><td>" + esc(address(c)) +
        "</td><td>" + esc((c.t || []).map(function (t) { return t[0]; }).join(" / ")) + "<br>" +
        esc((c.e || []).map(function (e) { return e[0]; }).join(" / ")) + "</td><td>" + esc(accText(c)) + "</td>" +
        (state.here ? "<td>" + (c._d != null ? fmtKm(c._d) : "") + "</td>" : "") + "</tr>";
    }).join("");
    var zs = res.some(function (c) { return c.z; }) && ZMETA ? " " + zSourceLine() : "";
    el.print.innerHTML = "<h1>Dialysis clinics: " + esc(el.count.textContent) + "</h1>" +
      "<p>" + esc(sourceLine() + zs) + " Printed " + fmtDate(todayIso()) + " from renalcarematters.com/kidney-care. " +
      "Call ahead: many locations are approximate, and accreditation can change.</p>" +
      "<table><thead><tr><th>Clinic</th><th>Address</th><th>Phone and email</th><th>PhilHealth</th>" +
      (state.here ? "<th>Straight-line distance</th>" : "") + "</tr></thead><tbody>" + rows + "</tbody></table>";
  }

  // ── wiring ───────────────────────────────────────────────────────────────────────────────────────────────
  function wire() {
    el.more.open = !matchMedia("(max-width: 600px)").matches;
    document.querySelector(".lc-intro").open = false;
    var qT = null;
    el.q.addEventListener("input", function () {
      clearTimeout(qT);
      qT = setTimeout(function () { state.q = el.q.value.trim(); if (state.selected) closeCard(); update(); }, 160);
    });
    el.q.form && el.q.form.addEventListener("submit", function (e) { e.preventDefault(); state.q = el.q.value.trim(); update(); el.listhead.focus(); });
    el.region.addEventListener("change", function () { state.region = el.region.value; refreshSelects(); update(); });
    el.prov.addEventListener("change", function () { state.prov = el.prov.value; refreshSelects(); update(); });
    el.muni.addEventListener("change", function () { state.muni = el.muni.value; update(); });
    el.sector.addEventListener("change", function () { state.sector = el.sector.value; update(); });
    el.year.addEventListener("change", function () { state.year = el.year.value; update(); });
    el.prec.addEventListener("change", function () { state.prec = el.prec.value; update(); });
    el.area.addEventListener("change", function () {
      state.areaOnly = el.area.checked;
      if (!state.areaOnly && map && mapReady) { map.getSource("clinics").setData(geojson()); map.getSource("zfac").setData(zgeojson()); }
      update({ keepMap: true });
      if (!state.areaOnly) syncMap();
    });
    el.near.addEventListener("click", function () {
      if (state.nearMode) {
        state.nearMode = false; state.here = null; el.near.setAttribute("aria-pressed", "false");
        setMe(null); update(); return;
      }
      nearMe();
    });
    [["hd", el.hd], ["kt", el.zkt], ["pd", el.zpd]].forEach(function (z) {
      if (!z[1]) return;
      z[1].addEventListener("click", function () {
        state[z[0]] = !state[z[0]];
        z[1].setAttribute("aria-pressed", state[z[0]] ? "true" : "false");
        if (state.selected) closeCard();
        update();
      });
    });
    el.clear.addEventListener("click", clearAll);
    el.printBtn.addEventListener("click", function () { buildPrint(); window.print(); });
    window.addEventListener("beforeprint", buildPrint);

    app.addEventListener("click", function (e) {
      var t = e.target.closest("[data-act],.lc-open");
      if (!t) return;
      if (t.classList.contains("lc-open")) { openCard(t.getAttribute("data-id")); return; }
      var act = t.getAttribute("data-act"), c = BYID[state.selected];
      if (act === "back") { if (state.stack && !state.selected) { closeStack(); } else closeCard(); }
      else if (act === "clear") clearAll();
      else if (act === "twin") openCard(t.getAttribute("data-id"));
      else if (act === "copy" && c) copy(contactBlock(c), "Contact details copied");
      else if (act === "link" && c) copy(SITE + "?c=" + c.id, "Link copied");
    });
    el.list.addEventListener("mouseover", function (e) {
      var r = e.target.closest(".lc-row");
      var id = r && r.getAttribute("data-id");
      if (id !== hoverId && !state.selected) { hoverId = id; highlight(id, false); }
    });
    el.list.addEventListener("mouseleave", function () { if (!state.selected) { hoverId = null; highlight(null, false); } });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && (state.selected || state.stack) && !e.defaultPrevented) {
        if (state.selected) closeCard(); else closeStack();
      } else if (e.key === "Escape" && phoneMq.matches && sheet !== "closed") {
        if (history.state && history.state.lcSheet) history.back(); else setSheet("closed");
      }
    });
    window.addEventListener("popstate", function () {
      var m = /[?&]c=([0-9a-f]{6,12})/.exec(location.search);
      if (m && BYID[m[1]]) openCard(m[1], { fromHistory: true }); else { if (state.stack) closeStack(true); closeCard(true); if (phoneMq.matches) setSheet("closed"); }
    });
    phoneDrawers();

    var onMq = function () { el.panel.inert = false; setSheet(state.selected ? "half" : "closed"); if (map) map.resize(); };
    if (phoneMq.addEventListener) phoneMq.addEventListener("change", onMq); else phoneMq.addListener(onMq);
    if (window.ResizeObserver) new ResizeObserver(function () {
      app.style.setProperty("--lc-bar-h", el.bar.offsetHeight + "px");
    }).observe(el.bar);
    if (window.ResizeObserver) new ResizeObserver(function () {
      if (map && mapReady && state.selected) {
        var c = BYID[state.selected]; map.resize(); map.jumpTo({center:[c.x,c.y],padding:mapPadding()});
      }
    }).observe(document.querySelector(".lc-mapwrap"));
    window.addEventListener("online", function () { if (!mapReady) { mapLoading = false; mapMessage(""); startMap(); } });
  }
  function closeStack(fromHistory) {
    state.stack = null;
    if (!fromHistory && history.state && history.state.lcSheet) history.back();
    delete el.card.dataset.centerId; // Financial assistance: clear hospital identity.
    el.card.hidden = true; el.card.innerHTML = "";
    if (map && mapReady) map.easeTo({padding:mapPadding()});
    el.panel.classList.remove("lc-has-card");
    if (lastFocus && document.contains(lastFocus)) lastFocus.focus(); else el.listhead.focus();
    setSheet(phoneMq.matches ? "closed" : null);
  }
  function clearAll() {
    el.q.value = ""; el.region.value = ""; el.sector.value = ""; el.year.value = ""; el.prec.value = "";
    el.prov.value = ""; el.muni.value = "";
    state.q = state.region = state.prov = state.muni = state.sector = state.year = state.prec = "";
    state.nearMode = false; state.here = null; el.near.setAttribute("aria-pressed", "false"); setMe(null);
    state.hd = state.kt = state.pd = true;
    [el.hd, el.zkt, el.zpd].forEach(function (b) { if (b) b.setAttribute("aria-pressed", "true"); });
    refreshSelects();
    if (state.selected) closeCard();
    update();
    if (map && mapReady) map.fitBounds([[116.9, 4.5], [126.7, 21.2]], { padding: 10, animate: !reduce });
  }

  function boot(data) {
    META = data.meta;
    (META.name_acronyms || []).forEach(function (t) { acronyms.add(t); });
    ZMETA = META.z || null;
    ALL = data.c;
    ZALL = ZMETA ? (data.z || []) : [];
    EVERY = ALL.concat(ZALL);
    var order = function (c) { var i = META.regions.indexOf(c.r); return i < 0 ? 99 : i; };
    EVERY.sort(function (a, b) {       // one list, Z Benefits facilities among the clinics of their city
      return order(a) - order(b) || (a.p < b.p ? -1 : a.p > b.p ? 1 : 0) || (a.m < b.m ? -1 : a.m > b.m ? 1 : 0) ||
        (a.n < b.n ? -1 : a.n > b.n ? 1 : 0);
    });
    EVERY.forEach(function (c) {
      // Mixed-case records are evidence of abbreviations; all-uppercase prose is not.
      if (c.n !== c.n.toUpperCase()) (c.n.match(/\b[A-Z]{2,6}\b/g) || []).forEach(function (t) { acronyms.add(t); });
    });
    EVERY.forEach(function (c) { c._name = displayName(c); c._h = hay(c); BYID[c.id] = c; });
    if (!ZALL.length) [el.zkt, el.zpd].forEach(function (b) { if (b) b.hidden = true; });
    options(el.region, META.regions.filter(function (r) { return EVERY.some(function (c) { return c.r === r; }); }), "All regions");
    refreshSelects();
    wire();
    setSheet("peek");
    app.style.setProperty("--lc-bar-h", el.bar.offsetHeight + "px");
    app.classList.add("lc-ready");
    var m = /[?&]c=([0-9a-f]{6,12})/.exec(location.search);
    update();
    if (m) {
      if (BYID[m[1]]) {
        if (phoneMq.matches) { history.replaceState({ lcSheet: true }, "", location.pathname); history.pushState({ lcSheet: true, c: m[1] }, "", location.pathname + "?c=" + m[1]); }
        openCard(m[1], { fromHistory: true });
        window.dispatchEvent(new CustomEvent("lc:details"));
      }
      else {
        el.msg.hidden = false;
        el.msg.innerHTML = "<p><b>That clinic is not on PhilHealth’s latest list</b> (" + esc(fmtDate(META.as_of)) +
          "). It may have closed, changed its name or not renewed its accreditation. Search the list below for clinics nearby.</p>";
      }
    }
    var go = function () { startMap(); };
    var later = function () {
      if (window.requestIdleCallback) window.requestIdleCallback(go, { timeout: 1200 }); else setTimeout(go, 200);
    };
    if (document.readyState === "complete") later(); else window.addEventListener("load", later);
  }

  fetch(CFG.data).then(function (r) {
    if (!r.ok) throw new Error(r.status);
    return r.json();
  }).then(boot).catch(function () {
    el.count.textContent = "The clinic list could not load.";
    el.msg.hidden = false;
    el.msg.innerHTML = "<p>The clinic list could not load. Check your connection and reload the page, or open " +
      '<a href="' + esc(CFG.sourceUrl) + '">PhilHealth’s list</a>.</p>';
  });
})();
