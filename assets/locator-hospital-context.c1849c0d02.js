/* Hospital context (item 12): enrich existing Z Benefits hospital cards only.
   No map source, marker, toggle, or pre-card data request. */
(function () {
  "use strict";
  var api = window.RCMLocator;
  if (!api || !api.onCard) return;
  var cfg = document.getElementById("lc-cfg");
  var url = cfg && JSON.parse(cfg.textContent).hospitalContext;
  if (!url || !/^\/kidney-care\/data\/hospital-context\/context\.[a-f0-9]{12}\.json$/.test(url)) return;
  var listDate = window.lcFormatDate("2026-09-30"), checkedDate = window.lcFormatDate("2026-12-02");
  var data = null, pending = null, creditActive = false, enabled = false;
  var controls = document.getElementById("lc-kidney-layers");
  if (controls) {
    var wrap = document.createElement("div"); wrap.className = "lc-layer";
    var toggle = document.createElement("button"); toggle.type = "button"; toggle.className = "lc-chip";
    toggle.textContent = "Hospital info"; toggle.setAttribute("role", "switch"); toggle.setAttribute("aria-checked", "false");
    var note = document.createElement("p"); note.className = "lc-pop-note"; note.hidden = true;
    note.textContent = "Level 1–3 · Government / Private. PhilHealth · " + listDate + "; checked " + checkedDate + ". Coverage: matched accredited hospitals only; classification does not establish dialysis services. Select a hospital to see its information.";
    wrap.append(toggle, note); controls.appendChild(wrap);
    toggle.addEventListener("click", function () {
      enabled = !enabled; toggle.setAttribute("aria-checked", String(enabled)); note.hidden = !enabled;
      var slot = document.getElementById("lc-hospital-context"); if (slot) slot.hidden = !enabled;
      window.dispatchEvent(new CustomEvent("lc:hospital-info"));
    });
  }
  var source = "https://www.philhealth.gov.ph/partners/providers/facilities/accredited/HOSP_093026.pdf";
  function load() {
    if (!pending) {
      pending = fetch(url, { credentials: "omit", cache: "force-cache" })
        .then(function (response) { if (!response.ok) throw new Error("Hospital context unavailable"); return response.json(); })
        .then(function (result) {
          if (!result.hospitals || result.source !== source || result.as_of !== "2026-09-30") throw new Error("Invalid hospital context");
          data = result; return result;
        }).catch(function (error) { pending = null; throw error; });
    }
    return pending;
  }
  function paint(slot, center, result) {
    // A detached card never receives a late result after a different selection.
    if (!slot.isConnected || document.getElementById("lc-hospital-context") !== slot) return;
    var match = result.hospitals[center.id];
    slot.replaceChildren();
    if (!match || !/^Level [123]$/.test(match.level) || !/^(Government|Private)$/.test(match.ownership)) return;
    var line = document.createElement("p");
    line.className = "lc-small";
    line.textContent = "Hospital level: " + match.level + " · Ownership: " + match.ownership;
    var credit = document.createElement("p");
    credit.className = "lc-small";
    var link = document.createElement("a");
    link.href = source + "#page=" + Number(match.page);
    link.target = "_blank"; link.rel = "noopener";
    link.textContent = "PhilHealth accredited hospitals · " + listDate + "";
    credit.append(link, document.createTextNode(" · Checked " + checkedDate + ". Coverage: PhilHealth-accredited hospitals only. Hospital classification does not establish dialysis services."));
    slot.append(line, credit);
    if (!creditActive) { creditActive = true; updateCredit(); }
  }
  function updateCredit() {
    api.setOverlayCredit("hospital-context", '<a href="' + source + '" target="_blank" rel="noopener">Hospital context: PhilHealth</a> (' + listDate + '; checked ' + checkedDate + '; PhilHealth only)');
  }
  // Register through the existing layer lifecycle without creating a map layer/toggle.
  api.onLayers(function () { if (creditActive) updateCredit(); });
  var current = null;
  window.addEventListener("lc:hospital-info", function () { if (current) render(current); });
  api.onCard(function (center) { current = center; render(center); });
  function render(center) {
    if (!enabled) return;
    if (!center.z || !center.h) return;
    var slot = document.getElementById("lc-hospital-context");
    if (!slot) return;
    if (data) { paint(slot, center, data); return; }
    var status = document.createElement("p");
    status.className = "lc-small"; status.setAttribute("role", "status");
    status.textContent = "Loading hospital classification…";
    slot.append(status);
    // One shared immutable request can serve the next hospital card too. DOM identity
    // guards discard old card updates; retaining it avoids cancel/restart churn.
    load().then(function (result) { paint(slot, center, result); }).catch(function () {
      if (!slot.isConnected) return;
      status.textContent = "Hospital classification is unavailable. ";
      var retry = document.createElement("button");
      retry.type = "button"; retry.className = "lc-btn"; retry.textContent = "Retry";
      retry.addEventListener("click", function () {
        retry.disabled = true;
        load().then(function (result) { paint(slot, center, result); }).catch(function () { retry.disabled = false; });
      });
      status.append(retry);
    });
  }
}());
