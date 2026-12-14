/* Provinces & regions layer (Dec 7 2026, Dr. Rivero): region and province outlines with names, from
   faeldon/philippines-json-maps v1.1.1 (PSGC 3Q 2026, MIT), built by tools/locator/boundaries/build_boundaries.py into one
   static file (CFG.boundaries.data). Nothing is requested until the reader turns the layer on. */
(function () {
  "use strict";
  var api = window.RCMLocator, cfgNode = document.getElementById("lc-cfg");
  if (!api || !cfgNode) return;
  var CFG = JSON.parse(cfgNode.textContent), conf = CFG.boundaries;
  if (!conf || !conf.data) return;
  var on = false, data = null, loading = null, map = null, toggle = null, status = null;
  var IDS = ["bd-prov-line", "bd-reg-line", "bd-prov-label", "bd-reg-label"];
  function el(tag, text, cls) { var n = document.createElement(tag); if (text) n.textContent = text; if (cls) n.className = cls; return n; }
  function dark() { return /\bdark\b/.test(document.documentElement.getAttribute("data-theme") || ""); }
  function epaper() { return document.documentElement.getAttribute("data-shade") === "epaper"; }
  function pal() {
    if (epaper()) return {reg: "#111111", prov: "#555555", text: "#111111", halo: "#ffffff"};
    return dark() ? {reg: "#c4b5fd", prov: "#a5b4c8", text: "#e2e8f0", halo: "#0f1520"} : {reg: "#5b21b6", prov: "#64748b", text: "#3b2a6b", halo: "#ffffff"};
  }
  function say(t) { if (status) status.textContent = t; }
  function before() { return ["lm-clusters", "fa-clusters", "cluster-shadow", "clusters"].filter(function (id) { return map.getLayer(id); })[0]; }
  function remove() { if (!map) return; IDS.forEach(function (id) { if (map.getLayer(id)) map.removeLayer(id); }); }
  function credit() {
    api.setOverlayCredit("boundaries", on ? 'Boundaries: <a href="https://github.com/faeldon/philippines-json-maps" target="_blank" rel="noopener">philippines-json-maps</a> (PSGC 3Q 2026, MIT)' : null);
  }
  function layers() {
    if (!on || !data || !map || !map.getLayer("clusters")) return;
    remove();
    if (!map.getSource("bd-shapes")) map.addSource("bd-shapes", {type: "geojson", data: data.shapes});
    if (!map.getSource("bd-labels")) map.addSource("bd-labels", {type: "geojson", data: data.labels});
    var p = pal(), b = before(), font = map.getStyle().layers.filter(function (l) { return l.layout && l.layout["text-font"]; })[0];
    font = font ? font.layout["text-font"] : ["Noto Sans Regular"];
    map.addLayer({id: "bd-prov-line", type: "line", source: "bd-shapes", filter: ["==", ["get", "k"], "province"], minzoom: 5,
      paint: {"line-color": p.prov, "line-width": ["interpolate", ["linear"], ["zoom"], 5, 0.6, 10, 1.4], "line-dasharray": [3, 2], "line-opacity": 0.9}}, b);
    map.addLayer({id: "bd-reg-line", type: "line", source: "bd-shapes", filter: ["==", ["get", "k"], "region"],
      paint: {"line-color": p.reg, "line-width": ["interpolate", ["linear"], ["zoom"], 4, 1.2, 10, 2.6], "line-opacity": 0.85}}, b);
    map.addLayer({id: "bd-reg-label", type: "symbol", source: "bd-labels", filter: ["==", ["get", "k"], "region"], maxzoom: 7.5,
      layout: {"text-field": ["get", "n"], "text-font": font, "text-size": 12, "text-max-width": 9, "text-transform": "uppercase", "text-letter-spacing": 0.04},
      paint: {"text-color": p.reg, "text-halo-color": p.halo, "text-halo-width": 1.6}}, b);
    map.addLayer({id: "bd-prov-label", type: "symbol", source: "bd-labels", filter: ["==", ["get", "k"], "province"], minzoom: 7.5, maxzoom: 11,
      layout: {"text-field": ["get", "n"], "text-font": font, "text-size": 12.5, "text-max-width": 8},
      paint: {"text-color": p.text, "text-halo-color": p.halo, "text-halo-width": 1.6}}, b);
    say("Region outlines are solid; province outlines are dashed. Zoom in to see province names.");
  }
  function load() {
    if (data) return Promise.resolve(data);
    if (!loading) loading = fetch(conf.data).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (d) { data = d; return d; }).catch(function (e) { loading = null; throw e; });
    return loading;
  }
  function initToggle() {
    var slot = document.getElementById("lc-boundary-layers");
    if (!slot || document.getElementById("lc-bd-toggle")) return;
    toggle = el("button", "Provinces & regions", "lc-chip"); toggle.id = "lc-bd-toggle"; toggle.type = "button";
    toggle.setAttribute("role", "switch"); toggle.setAttribute("aria-checked", "false");
    status = el("p", "", "lc-small"); status.setAttribute("role", "status");
    var wrapper = el("div", "", "lc-layer"); wrapper.append(toggle, status); slot.appendChild(wrapper);
    toggle.addEventListener("click", function () {
      on = !on; toggle.setAttribute("aria-checked", String(on)); credit();
      if (!on) { remove(); say(""); return; }
      say("Loading boundaries...");
      load().then(layers).catch(function () { say("Boundaries could not load. Turn the layer off and on to retry."); });
    });
  }
  /* "Where am I" label (Dec 14 2026, Dr. Rivero: "Sometimes I forget where we are already while zooming"): province and region
     at the map center, shown from zoom 6.5 up; the boundary file loads on the first such view. */
  var here = null, hereFrame = 0, boxes = null;
  function bbox(g) {
    var b = [180, 90, -180, -90];
    (g.type === "Polygon" ? [g.coordinates] : g.coordinates).forEach(function (poly) { poly[0].forEach(function (c) {
      if (c[0] < b[0]) b[0] = c[0]; if (c[1] < b[1]) b[1] = c[1]; if (c[0] > b[2]) b[2] = c[0]; if (c[1] > b[3]) b[3] = c[1]; }); });
    return b;
  }
  function inRing(r, x, y) {
    var c = false;
    for (var i = 0, j = r.length - 1; i < r.length; j = i++) {
      if (((r[i][1] > y) !== (r[j][1] > y)) && (x < (r[j][0] - r[i][0]) * (y - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0])) c = !c;
    }
    return c;
  }
  function inShape(g, x, y) {
    return (g.type === "Polygon" ? [g.coordinates] : g.coordinates).some(function (poly) {
      if (!inRing(poly[0], x, y)) return false;
      for (var h = 1; h < poly.length; h++) if (inRing(poly[h], x, y)) return false;
      return true;
    });
  }
  function find(kind, x, y) {
    for (var i = 0; i < boxes.length; i++) {
      var f = boxes[i];
      if (f.k !== kind || x < f.b[0] || x > f.b[2] || y < f.b[1] || y > f.b[3]) continue;
      if (inShape(f.g, x, y)) return f.n;
    }
    return "";
  }
  // The outlines are simplified, so a spot on the shore can fall just outside them: look about 2 km around before giving up.
  function near(kind, x, y) {
    var n = find(kind, x, y), d = 0.02, o = [[d, 0], [-d, 0], [0, d], [0, -d]];
    for (var i = 0; !n && i < o.length; i++) n = find(kind, x + o[i][0], y + o[i][1]);
    return n;
  }
  /* Coordinates switch (Dec 14 2026, Dr. Rivero: "the coordinates must be below the pointer and move with it"): a small tag
     just under the mouse pointer on computers (the place name above then follows the mouse too); on touch screens a small
     cross marks the map center with the tag under it. Remembered on this device. */
  var KEY = "rcm-finder-coords", coordsOn = false, mouse = null, mousePt = null, fine = window.matchMedia && matchMedia("(hover: hover) and (pointer: fine)").matches;
  try { coordsOn = localStorage.getItem(KEY) === "1"; } catch (e) {}
  var line1 = null, tag = null, cross = null;
  function hereCss() {
    if (document.getElementById("lc-here-css")) return;
    var st = el("style"); st.id = "lc-here-css";
    st.textContent = ".lc-here{position:absolute;top:56px;left:50%;transform:translateX(-50%);z-index:3;pointer-events:none;max-width:min(calc(100% - 300px),520px);min-width:0;" +
      "padding:6px 14px;border-radius:14px;background:rgba(255,255,255,.95);color:#0d1b2e;border:1px solid rgba(15,23,42,.2);" +
      "box-shadow:0 2px 8px rgba(15,23,42,.16);font:600 13px/1.35 Manrope,Inter,system-ui,sans-serif;text-align:center;transition:opacity .2s}" +
      ".lc-here[hidden]{display:block;opacity:0}.lc-here>div{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.lc-here>div:empty{display:none}" +
      ".lc-here b{font-family:Inter,system-ui,sans-serif;font-weight:800}.lc-here span{color:#3b4a5e}" +
      ".lc-xy{position:absolute;left:0;top:0;z-index:3;pointer-events:none;white-space:nowrap;padding:3px 8px;border-radius:8px;background:rgba(255,255,255,.95);" +
      "border:1px solid rgba(15,23,42,.22);box-shadow:0 1px 5px rgba(15,23,42,.18);font:700 12px/1.3 Inter,system-ui,sans-serif;font-variant-numeric:tabular-nums;color:#0e4a50;will-change:transform}" +
      ".lc-xy[hidden]{display:none}" +
      ".lc-cross{position:absolute;left:50%;top:50%;width:22px;height:22px;margin:-11px 0 0 -11px;z-index:2;pointer-events:none}" +
      ".lc-cross:before,.lc-cross:after{content:'';position:absolute;background:#0d1b2e;box-shadow:0 0 0 1.5px #fff}.lc-cross:before{left:10px;top:0;width:2px;height:22px}.lc-cross:after{top:10px;left:0;height:2px;width:22px}" +
      "html[data-theme~=dark] .lc-here{background:rgba(15,21,32,.93);color:#f2f6fb;border-color:rgba(226,232,240,.3)}html[data-theme~=dark] .lc-here span{color:#c8d3e1}" +
      "html[data-theme~=dark] .lc-xy{background:rgba(15,21,32,.94);color:#7fd6c9;border-color:rgba(226,232,240,.3)}html[data-theme~=dark] .lc-cross:before,html[data-theme~=dark] .lc-cross:after{background:#fff;box-shadow:0 0 0 1.5px #0f1520}" +
      "html[data-shade=epaper] .lc-here{background:#fff;color:#000;border-color:#000;box-shadow:none;transition:none}html[data-shade=epaper] .lc-here span{color:#000}html[data-shade=epaper] .lc-xy{background:#fff;color:#000;border-color:#000;box-shadow:none}" +
      "@media (max-width:640px){.lc-here{top:104px;font-size:12px;padding:5px 10px;max-width:calc(100% - 96px)}}@media print{.lc-here,.lc-cross,.lc-xy{display:none}}";
    document.head.appendChild(st);
  }
  function fmt(v, pos, neg) { return Math.abs(v).toFixed(4) + "° " + (v >= 0 ? pos : neg); }
  function xyUpdate() {
    if (!here) return;
    if (!coordsOn || (fine && !mouse)) { tag.hidden = true; return; }
    var p = mouse || map.getCenter(), c = map.getContainer(), w = c.clientWidth, h = c.clientHeight;
    var pt = mousePt || {x: w / 2, y: h / 2};
    tag.textContent = fmt(p.lat, "N", "S") + ", " + fmt(p.lng, "E", "W");
    tag.hidden = false;
    var tw = tag.offsetWidth, th = tag.offsetHeight, x = pt.x - tw / 2, y = pt.y + (mousePt ? 24 : 18);
    if (y + th > h - 4) y = pt.y - th - 14; // near the bottom edge: show it above the pointer instead
    x = Math.max(4, Math.min(w - tw - 4, x));
    tag.style.transform = "translate(" + Math.round(x) + "px," + Math.round(y) + "px)";
  }
  function show() { here.hidden = !line1.textContent; }
  function hereUpdate() {
    hereFrame = 0;
    if (!map || !here) return;
    xyUpdate();
    if (map.getZoom() < 6.5) { line1.textContent = ""; line1.removeAttribute("data-k"); show(); return; }
    if (!boxes) {
      load().then(function (d) {
        if (!boxes) boxes = d.shapes.features.map(function (f) { return {k: f.properties.k, n: f.properties.n, g: f.geometry, b: bbox(f.geometry)}; });
        hereUpdate();
      }).catch(function () {});
      show();
      return;
    }
    var c = (coordsOn && mouse) || map.getCenter(), prov = near("province", c.lng, c.lat), reg = near("region", c.lng, c.lat);
    if (line1.getAttribute("data-k") !== prov + "|" + reg) {
      line1.setAttribute("data-k", prov + "|" + reg);
      line1.textContent = "";
      if (prov && prov !== reg) { line1.appendChild(el("b", prov)); if (reg) line1.appendChild(el("span", " · " + reg)); }
      else if (reg || prov) line1.appendChild(el("b", reg || prov));
      line1.title = line1.textContent;
    }
    show();
  }
  function coordsSet(v) {
    coordsOn = v;
    try { localStorage.setItem(KEY, v ? "1" : "0"); } catch (e) {}
    var t = document.getElementById("lc-xy-toggle"); if (t) t.setAttribute("aria-checked", String(v));
    if (cross) cross.hidden = !v || fine;
    if (!v) { mouse = null; mousePt = null; }
    hereUpdate();
  }
  function coordsToggle() {
    var slot = document.getElementById("lc-boundary-layers");
    if (!slot || document.getElementById("lc-xy-toggle")) return;
    var t = el("button", "Coordinates", "lc-chip"); t.id = "lc-xy-toggle"; t.type = "button";
    t.setAttribute("role", "switch"); t.setAttribute("aria-checked", String(coordsOn));
    var note = el("p", fine ? "Latitude and longitude follow the mouse pointer." : "Latitude and longitude at the cross in the middle of the map.", "lc-small");
    var w = el("div", "", "lc-layer"); w.append(t, note); slot.appendChild(w);
    t.addEventListener("click", function () { coordsSet(!coordsOn); });
  }
  function hereInit() {
    if (here || !map) return;
    hereCss();
    here = el("div", "", "lc-here"); here.hidden = true; here.setAttribute("aria-label", "Map location");
    line1 = el("div"); here.append(line1);
    tag = el("div", "", "lc-xy"); tag.hidden = true; tag.setAttribute("aria-hidden", "true");
    cross = el("div", "", "lc-cross"); cross.setAttribute("aria-hidden", "true"); cross.hidden = !coordsOn || fine;
    map.getContainer().append(here, cross, tag);
    map.on("moveend", function () { if (!hereFrame) hereFrame = requestAnimationFrame(hereUpdate); });
    map.on("move", function () { if (coordsOn && !mouse) xyUpdate(); });
    if (fine) {
      var xyFrame = 0;
      map.on("mousemove", function (e) { if (!coordsOn) return; mouse = e.lngLat; mousePt = e.point; if (!xyFrame) xyFrame = requestAnimationFrame(function () { xyFrame = 0; hereUpdate(); }); });
      map.getCanvas().addEventListener("mouseleave", function () { if (coordsOn) { mouse = null; mousePt = null; hereUpdate(); } });
    }
    coordsToggle();
    hereUpdate();
  }
  new MutationObserver(function () { if (on) layers(); }).observe(document.documentElement, {attributes: true, attributeFilter: ["data-shade", "data-theme"]});
  api.onLayers(function (m) { map = m; initToggle(); layers(); hereInit(); });
})();
