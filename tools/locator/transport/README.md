# Transport layer

ODbL data: © OpenStreetMap contributors, via the official Geofabrik Philippines extract.
See `data/locator/SOURCES.md`, Transport, for snapshot, inclusion rules, license, and gaps.
The generated transport database (including PMTiles and proximity lookup) remains under ODbL.

Run from the repository root, in this worktree only:

```sh
mkdir -p work/transport
python3 -m venv work/transport/venv
work/transport/venv/bin/pip install osmium
curl --fail --location --output work/transport/philippines-latest.osm.pbf \
  https://download.geofabrik.de/asia/philippines-latest.osm.pbf
work/transport/venv/bin/python tools/locator/transport/build_transport.py \
  work/transport/philippines-latest.osm.pbf
npm install --prefix work/transport --cache work/transport/npm-cache wrangler jsdom
python3 tools/locator/transport/upload_transport.py
PYTHONPYCACHEPREFIX=work/transport/pycache python3 tools/locator/build_locator.py
```

Tippecanoe must already be installed. No system-wide installs are needed for Python or Node.
The local `work/` folder is ignored and excluded from site publication.
The build used pyosmium 4.3.2 and Tippecanoe 2.79.0. Native tag and ID filters keep ordinary map nodes out of Python callbacks while retaining untagged route-stop members and station geometry.
The extractor reads the snapshot from the PBF header, stops if it is missing,
and caches extracted GeoJSON locally. `--reuse-points` reuses that snapshot's cache.
`--centers PATH` selects a center snapshot explicitly. Run again after clinic or Z facility data changes.
Do not overwrite a published dated archive with different data: a changed extract needs its own snapshot date.
The upload command reads the Keychain item `renalcarematters.r2-tiles` without logging it;
set `CLOUDFLARE_ACCOUNT_ID` if account discovery is unavailable or ambiguous.
The upload is the dated transport PMTiles only; site publication is separate.

Only the current viewport's vector tiles load when Transport is enabled.
There are separate, clustered source layers for bus, terminal, rail, ferry, and jeepney/share taxi.
Points are fully retained at zooms 14–15; no nationwide detailed GeoJSON is sent to the browser.
An optional-layer data request is never made at startup. Opening a precise center card presents
**Check nearby transport**; requesting it loads only the small precomputed lookup. Enabling the map
layer also primes this lookup, so subsequent precise cards immediately show the list.
Approximate center cards always show the exact-location confirmation note.

Minimal shared integration: one card event/slot, transport source excluded from basemap failure handling,
and one fingerprinted module tag in the page builder. The isolated module uses `RCMLocator.onLayers`
and `setOverlayCredit`; every map layer is inserted before `clusters`. Population controls are reused.
A style reload restores the enabled layer. Removal cancels vector tile work; manifest requests are aborted
on disable; a request generation guard rejects stale responses. A requested nearby lookup is retained
for card use even when the map layer is subsequently disabled.

Checks:

```sh
node --check assets/locator-transport.js
node --check assets/locator.js
PYTHONPYCACHEPREFIX=work/transport/pycache python3 -m py_compile \
  tools/locator/transport/*.py tools/locator/build_locator.py
work/transport/venv/bin/python tools/locator/transport/test_transport.py
node tools/locator/transport/check_module.cjs
```

`check_module.cjs` uses local jsdom and a MapLibre interface double. It verifies data laziness,
precision guards, escaping, cancellation, loading, all mode layers, credit removal, cached toggling,
and style restoration. It does not measure browser LCP/INP/CLS or pan frame rate.

The public tiles URL returned HTTP 403 to this execution environment after a successful R2 upload. Browser access and performance testing require an environment that can reach that domain; no bypass was attempted.
