# Round 7 NHFR data contract

Data only. No UI assets, CSS, templates, page build, sitemap, commits, or pushes.

- Builder: `tools/locator/nhfr/build.py`; reads prepared files in `~/Downloads/Dialysis Locator/nhfr-work/` in place. Raw NHFR exports are never copied. Run with the scratch venv Python; `--check` checks reproducibility without writes.
- Layers: `kidney-care/data/{hospitals,laboratories,blood,ambulance}/`. Entry `{layer}-first.json` plus fingerprinted `{layer}-first.<sha256-10>.json`; `regions` maps region name to a fingerprinted compact file; `details` is the FNV-1a 32-bit modulo-64 shard array (64 shards, matching YAKAP). No layer is an initial page dependency: fetch first only on activation, selected visible/nearby regional compacts next, other regions on demand, details on selection.
- Hospitals/laboratories `regions` keys are the 18 official NHFR region names (including NCR, CAR, MIMAROPA, NIR, BARMM). `activation_groups` maps **NCR, Luzon, Visayas, Mindanao** to arrays of those keys; do not fetch all Luzon regions at once. Blood/ambulance use the four activation region keys directly. Regional string tables are local to each compact. Budget: manifest plus one regional compact <=100 KB gzip.
- Compact positions: 0 id; 1 official name; 2 city string index; 3 province string index; 4 region string index; 5 longitude; 6 latitude; 7 `pr` (`p` precise, `a` approximate, null unmapped); 8 quick phone or null; 9 provenance/location object; 10 `{facility_id,types,record_ids}` or null; **11** `{display_name,barangay,zip,old_names,type,precision,label}`. New fields never shift positions 0–10. Null coordinates are list/search only; `label`/`location_label` is `Location not mapped`.
- Details/full records: `licensing_status`, `license_validity`, `nhfr_code`, `license_label` = `DOH-licensed (NHFR)`, `doh_licensed`; independently `philhealth_accredited` and `philhealth_label`. Dates are supplied values, not an assertion of current validity. NHFR-only HD/transplant `label` = `DOH-licensed; PhilHealth accreditation not listed`. Existing PhilHealth fields remain; NHFR does not imply accreditation.
- HD/transplant integration is rebuilt via `tools/locator/build_locator_data.py` with the NHFR overlay in `data/locator/nhfr/integration.json`. HD is `c`, transplant is `z` with `zp:["kt"]`. Existing IDs survive. Only licensed high/medium matches publish; 49 low dialysis and 2 low transplant matches stay in `/tmp/locator-r4-reports/review-low-confidence.csv` if scratch is not writable. Duplicate decisions and moved/skipped counts: `data/locator/nhfr/reconciliation.json`.
- Barangay movements: `data/locator/nhfr/pins.json`, applied after existing address/coordinate overrides, never replacing building/street/facility/OSM/center-confirmed pins. `precision:barangay`, `location_label:Approximate: barangay center`. Shared compact and PhilHealth builder preserve metadata and row 11. Search indexes append old names, barangay, zip after existing fields; geographic query precedence stays with the UI.
- Small counts: `kidney-care/data/nhfr-counts.json` (`services.<layer>.records`, `.by_region`, `.by_activation_region`, `.unmapped`, `.unmapped_note`), also merged into `kidney-care/data/build-counts.json` and `data/locator/build-counts.json`. Per-region detail and first-load byte budgets in `tools/locator/activation-sizes.json`.
- About-only water lab fragment: `kidney-care/data/nhfr-water-labs-about.json` (six entries, source/date/license fields). Template owner can include/fetch this list in About; never map it. NHFR provenance text is appended to `data/locator/SOURCES.md`.
- Data validation: `tools/locator/test_round7_data.py`; all rendered pins included by `rendered_coordinates.py`; no-Google audit includes all new JSON. Browser zero-request/LCP/CLS/panning checks belong to the concurrent UI run; data build measures gzip budgets, not browser performance.

## Completed integration and handoff

- First manifest files: `/kidney-care/data/hospitals/hospitals-first.json`, `/kidney-care/data/laboratories/laboratories-first.json`, `/kidney-care/data/blood/blood-first.json`, `/kidney-care/data/ambulance/ambulance-first.json`. Fingerprinted equivalents live beside them; all referenced files carry SHA-256 fingerprints.
- HD/transplant lazy search companion: `/kidney-care/data/nhfr-kidney-index.json`; rows `[id,name,city,type,old_names,barangay,zip]`. Includes accepted matches and accepted additions only. Existing FDC records also carry named search fields. Current shared FDC filename is recorded in `activation-sizes.json`; the UI owner must refresh its page config after the data build.
- Exact 18-region layer counts: `tools/locator/nhfr/counts-per-region.csv`. Counts include 3 unmapped hospitals and 46 unmapped laboratories; blood/ambulance have none. Three new HD clinics are unmapped and list/search only.
- Reconciliation: 816 dialysis license updates (600 high, 216 medium; six unlicensed high matches excluded), 23 transplant updates (11 high, 12 medium). Held: 49 dialysis + 2 transplant. Of 310 proposed HD additions, 21 same-city/same-barangay near-duplicates were dropped; 289 HD and 20 transplant additions were published. Full duplicate names, IDs, similarity scores, candidate counts and the rule are in `data/locator/nhfr/reconciliation.json`.
- Applied moves: HD 153, PD 3, transplant 1, YAKAP 2,905, GAMOT 2,288, TB-DOTS 1,510, assistance 0. Skips: 17 held match-related moves, 10 wrong-municipality scratch crosswalks, 0 better-pin downgrades, 0 missing IDs. Wrong crosswalks link Sagay/Negros Occidental to Camiguin, Naga/Cebu to Zamboanga Sibugay, and one Santo Tomas/Batangas record to Pampanga. They retain their previous valid locations. The builder checks disputed province crosswalks against the target municipality geometry before accepting them.
- Maximum manifest + **one** regional compact, gzip KiB: hospitals 16.4, laboratories 44.0, blood 5.2, ambulance 6.7. No nationwide compact or search index should be loaded for first activation. The four new service payloads require zero initial requests by contract; actual request timing, LCP, CLS, INP and pan FPS require the concurrent UI run.
- About provenance is embedded in `nhfr-water-labs-about.json` (source URL, December 3, 2026 export date, six licensed labs); the About template owner must wire this fragment. No template was edited by this data job.
- Rebuild/check: `"$HOME/Downloads/Dialysis Locator/nhfr-work/venv/bin/python" tools/locator/check_round7.py --build` (omit `--build` for reproducibility checks). The Google value audit independently reads fixed official-source columns from the prepared scratch CSVs and HDX barangay names, allowing independently official overlaps without exempting output values themselves. No Google fields or listing URLs are allowed.

Exact hospital/laboratory `regions` keys (shared across both manifests):

- `BANGSAMORO AUTONOMOUS REGION IN MUSLIM MINDANAO (BARMM)`
- `CORDILLERA ADMINISTRATIVE REGION (CAR)`
- `MIMAROPA REGION`
- `NATIONAL CAPITAL REGION (NCR)`
- `NEGROS ISLAND REGION (NIR)`
- `REGION I (ILOCOS REGION)`
- `REGION II (CAGAYAN VALLEY)`
- `REGION III (CENTRAL LUZON)`
- `REGION IV-A (CALABARZON)`
- `REGION IX (ZAMBOANGA PENINSULA)`
- `REGION V (BICOL REGION)`
- `REGION VI (WESTERN VISAYAS)`
- `REGION VII (CENTRAL VISAYAS)`
- `REGION VIII (EASTERN VISAYAS)`
- `REGION X (NORTHERN MINDANAO)`
- `REGION XI (DAVAO REGION)`
- `REGION XII (SOCCSKSARGEN)`
- `REGION XIII (CARAGA)`

Validation results: all 17,025 rendered locations pass land/own-municipality checks. Full test and Google-audit results are recorded at completion below. Browser performance and initial-request claims remain UI validation work.

Final validation: 23 `tools/locator/test_*` Python/Node test files passed (the two geography tests passed after the concurrent UI fix), plus the separate all-rendered-coordinate test: 17,025 valid locations. NHFR and FDC reproducibility checks passed; full no-Google value/field/link audit passed across 8,415 files. `git diff --check` passed. No browser process was started by this data job. The UI run owns preview publication, About inclusion, optional-request verification and device performance; this job did not commit or push.

The concurrent `test_round7_ui.cjs` also passed in the full sweep: its deterministic request harness verifies zero optional requests before activation, exactly one manifest plus one regional compact on first activation, on-demand/cached regional navigation, all populated detail-shard samples, old-name/barangay/zip searches, null-coordinate list-only behavior, separate license/accreditation labels, and six About-only water laboratories. This is a harness result, not a browser LCP/CLS/FPS measurement.
