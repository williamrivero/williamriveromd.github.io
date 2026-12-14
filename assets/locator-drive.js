/* Opt-in map layer; no requests at evaluation. */
window.RCMLocatorDrive = function(context) {
  function drivePalette() {
    var {$, map, state, setLayerFilter, isDark, driveOn, CFG} = context();
    var shade = document.documentElement.getAttribute("data-shade");
    if (shade === "epaper") return ["#595959", "#a0a0a0", "#e5e5e5"];
    if (shade === "dim") return ["#d99625", "#ab7226", "#765431"];
    return isDark() ? ["#ffe391", "#d9a544", "#8a672e"] : ["#a65d08", "#e9a931", "#fff0b3"];
  }
  function paintDriveTime() {
    var {$, map, state, setLayerFilter, isDark, driveOn, CFG} = context();
    var palette = drivePalette(), legend = $("lc-drive-legend");
    if (legend) legend.innerHTML = [30,60,90].map(function(n,i) { return '<span><i style="background:' + palette[i] + '"></i>' + n + ' min</span>'; }).join("");
    if (!map) return;
    [90,60,30].forEach(function(n) {
      var id = "drive-" + n, filter = ["all", ["==", ["get", "center_id"], state.selected || ""], ["==", ["get", "minutes"], n]];
      if (!map.getLayer(id)) return;
      setLayerFilter(id,filter); setLayerFilter(id + "-outline",filter);
      map.setPaintProperty(id,"fill-color",palette[[30,60,90].indexOf(n)]);
      map.setPaintProperty(id + "-outline","line-color",document.documentElement.getAttribute("data-shade") === "epaper" ? "#222222" : palette[[30,60,90].indexOf(n)]);
    });
  }
  function overlayBefore(kind) { var api = window.RCMLocator; return api && api.overlayBefore ? api.overlayBefore(kind) : "clusters"; }
  function driveLayers() {
    var {$, map, state, setLayerFilter, isDark, driveOn, CFG} = context();
    if (!driveOn || !map.getLayer("clusters")) return;
    if (!map.getSource("drive")) map.addSource("drive",{type:"vector",url:"pmtiles://" + CFG.driveTime});
    [90,60,30].forEach(function(n) {
      var id = "drive-" + n;
      if (map.getLayer(id)) return;
      map.addLayer({id:id,type:"fill",source:"drive","source-layer":"travel",filter:["==",["get","center_id"],""],paint:{"fill-color":"#fff0b3","fill-opacity":0.48}},overlayBefore("fill"));
      map.addLayer({id:id + "-outline",type:"line",source:"drive","source-layer":"travel",filter:["==",["get","center_id"],""],paint:{"line-color":"#a65d08","line-width":1,"line-opacity":0.8}},overlayBefore("line"));
    });
    paintDriveTime();
  }
 return {drivePalette, paintDriveTime, driveLayers};
};
