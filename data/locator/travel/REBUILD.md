# Rebuild the local drive-time polygons
Based on travel/scripts, logs/ors_run.md, logs/codex_ors.log, travel_meta.json,
TASK.md and REPORT.md. The deleted `ors/` held the JAR, graph, PBF copy and temp files.
Do not rerun the historic analysis merely to rebuild the published display archive.
1. Open a terminal and use the retained travel directory:
```sh
cd "$HOME/Downloads/Dialysis Locator/travel"
mkdir -p ors/osm ors/graphs ors/tmp logs
```
2. Obtain the Geofabrik Philippines snapshot `philippines-261201.osm.pbf` from
https://download.geofabrik.de/asia/philippines-261201.osm.pbf (or a retained copy).
The original input path recorded by setup.py and download.sh is
`/Volumes/Lexar/GitHub/kc-transport/work/transport/philippines-261201.osm.pbf`.
Do not substitute today's extract: the PBF replication timestamp must be
2026-12-01 20:58:13 UTC. If that historical URL is unavailable, recover the snapshot
from backup; do not silently use a newer road network.
SHA-256: `ba568cc859b9b196d0aa6eaac75180ab71e881a6c3a3db8cd4149db3cbb250cd`.
Copy it to `ors/osm/philippines-261201.osm.pbf`.
3. The retained scripts have absolute paths. Review them before running.
`setup.py` reads the original PBF path above, plus the locator worktree's
`fdc_geocoded_v2.csv`, `id_map.json`, `overrides.json` and pure ID helpers from
`build_locator_data.py`. Restore that input path or update setup.py and download.sh
to point at your recovered snapshot. Move overrides replace coordinates and precision;
keep overrides retain the original point. Expected: 1,012 total, 51 building/facility,
961 skipped from the precise set. Scripts take no command-line arguments.
```sh
python3 scripts/setup.py
sh scripts/download.sh
```
`download.sh` downloads the official ORS 9.10.0 release and reference config,
copies the PBF and creates `.venv` with shapely, requests and pyproj.
JAR URL: https://github.com/GIScience/openrouteservice/releases/download/v9.10.0/ors.jar
JAR SHA-256: `ca413c820ba295580d60ea1122e2a1776ba25a5004285739ab614a20af23d620`.
For the recorded geometry behavior, pin the original package versions:
```sh
.venv/bin/pip install shapely==2.0.7 requests==2.32.5 pyproj==3.6.1
```

4. Save this reconstructed `ors/ors-config.yml` (verbatim from the run log):

```yaml
server:
  address: 127.0.0.1
  port: 8082
ors:
  endpoints:
    isochrones:
      enabled: true
      maximum_locations: 2
      maximum_intervals: 3
      maximum_range_time_default: 5400
      maximum_range_time:
        - profiles: driving-car
          value: 5400
  engine:
    init_threads: 1
    graphs_data_access: MMAP
    profile_default:
      enabled: false
      graph_path: ./graphs
      build:
        source_file: ./osm/philippines-261201.osm.pbf
        elevation: false
    profiles:
      driving-car:
        enabled: true
        encoder_name: driving-car
        build:
          elevation: false
          preparation:
            methods:
              ch:
                enabled: false
              lm:
                enabled: false
              core:
                enabled: false
        service:
          maximum_snapping_radius: 2000
```

5. Start the graph/server in a separate terminal. `start_ors.sh` uses Java 21 at
`/opt/homebrew/opt/openjdk@21/bin/java`, `-Xmx10g`, and sets both TMPDIR and
`-Djava.io.tmpdir` to `ors/tmp`. Its working directory is `travel/ors`.

```sh
sh scripts/start_ors.sh > logs/ors_build.log 2>&1
```

Wait until `curl -f http://127.0.0.1:8082/ors/v2/health` reports ready.
Check `/ors/v2/status` for driving-car, ORS 9.10.0 and the expected OSM timestamp.
Recorded graph build: 38.462 seconds; graph date 2026-12-02T16:17:08Z.
A fresh rebuild will have a new graph date. The original graph occupied about 216 MB.
The initial run failed with the default Java temp directory; keep the explicit temp settings.

6. Run the request/geometry/tile script, with no arguments:

```sh
.venv/bin/python scripts/run_isochrones.py > logs/isochrones.log 2>&1
```

It POSTs to `http://127.0.0.1:8082/ors/v2/isochrones/driving-car` with:

```json
{"locations":[["longitude","latitude"]],"range":[1800,3600,5400],"range_type":"time","location_type":"destination","options":{"avoid_features":["ferries"]},"smoothing":35}
```

Replace the coordinate placeholders with numeric CSV values; no area_units is sent.
Requests are sequential, 300-second timeout, 0.5-second pauses, precise centers first.
Successful raw responses in `isochrones_raw/<center_id>.json` are reused on restart.
To recompute against a changed graph, archive/remove those cached responses first.
The historic script processes all 1,012 centers and creates private sensitivity outputs;
those outputs are NOT published. Only `travel_precise.pmtiles` is used by the site.
Inspect `logs/failures.csv` and `logs/snapping.csv`: original run had zero failures,
zero snaps over 1 km, maximum snap 974.78 m (configured search radius 2 km).
Destination polygons model driving toward each center, without traffic, avoiding ferries.
No island bridging is added. Snapping and polygon smoothing can distort local access.

7. Geometry uses make_valid, topology-preserving simplification of 0.001 degrees,
and removal of polygons/holes smaller than 1e-8 square degrees.
Display polygons are cumulative; unsimplified differences produce disjoint bands per center.
Population sums across different centers must not be added because their areas overlap.
The exact packaging command from PMTiles metadata `generator_options` is:

```sh
/opt/homebrew/bin/tippecanoe -f -t '/Users/williamgregoryriveromd/Downloads/Dialysis Locator/travel/ors/tmp' -o '/Users/williamgregoryriveromd/Downloads/Dialysis Locator/travel/travel_precise.pmtiles' -l travel -zg --drop-densest-as-needed --coalesce-smallest-as-needed -y center_id -y minutes -n travel_precise -N 'Precise clinic locations; cumulative 30/60/90 minute driving isochrones' '/Users/williamgregoryriveromd/Downloads/Dialysis Locator/travel/travel_precise.geojson'
```

This used tippecanoe v2.79.0 at `/opt/homebrew/bin/tippecanoe`; `-zg` selected
maxzoom 5 (minzoom 0). MapLibre overzooms it. Preserve source layer `travel` and
only `center_id` (string) and `minutes` (30/60/90) properties.
Expected original archive: 25,650 bytes, 153 features, 51 unique stable clinic IDs.

8. Validate with `.venv/bin/python scripts/verify_outputs.py` (no arguments).
It checks IDs, precise-first timestamps, valid geometry, non-overlapping bands and
PMTiles metadata, and updates travel_meta.json/logs. It expects both historic sets.
Recorded total ORS run: 3,095.82 seconds (51.60 minutes); request span 2,897.594 seconds.
Stop the Java process with Ctrl-C after validation to release memory.

9. Optional private analysis is separate: `pop_zonal.py`, `analysis.py`,
`verify_analysis.py`, `finalize_analysis.py`, then `verify_final.py`, all with no arguments.
Read each script first: they require the retained WorldPop raster, sibling population
boundaries/census workbook, rasterio/numpy/Pillow and external tile utilities.
They generate local reach estimates and sensitivity products. “Beyond 60 minutes”
estimates and the all-approx layer are NOT published. No population reach numbers
are displayed by the site. Missing hospital units, approximate clinics, model dates,
boundary gaps, no capacity/appointments and coastline generalization limit interpretation.
Published archive name: `ph-drivetime-2026-12-03.pmtiles`, uploaded December 3, 2026.
