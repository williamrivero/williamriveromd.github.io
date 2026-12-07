## Population

- PSA 2024 Census of Population (POPCEN), reference date July 1, 2024: https://psa.gov.ph/content/2024-census-population-popcen-population-counts-declared-official-president . Boundaries: NAMRIA, PSA via OCHA HDX, CC BY-IGO: https://data.humdata.org/dataset/cod-ab-phl .
- Delivery: prebuilt zoom-appropriate vector tiles at `https://tiles.renalcarematters.com/ph-popcen2024-areas-2026-12-02.pmtiles`, requested only after Population is enabled. Population/clinic summaries are precomputed, not joined in the browser. The preprocessing script is not present in this worktree.
- Counts describe listed freestanding clinics, not machines, slots, need, or complete hospital-based HD coverage; clinics near borders also serve neighboring areas.

## Transport

- URL: https://download.geofabrik.de/asia/philippines-latest.osm.pbf (resolved extract: https://download.geofabrik.de/asia/philippines/philippines-261201.osm.pbf).
- Snapshot date: **2026-12-01T20:58:13Z**, from the PBF header's `osmosis_replication_timestamp`; not the download date.
- License: **Open Database License (ODbL) 1.0**, © OpenStreetMap contributors; https://www.openstreetmap.org/copyright and https://opendatacommons.org/licenses/odbl/1-0/. The derived transport database, vector tiles, and nearby-stop lookup remain under ODbL. They are a separate database from PhilHealth center records.
- Method: pyosmium extracts explicitly mapped bus stops (`highway=bus_stop`, or `public_transport=platform` + `bus=yes`), bus terminals (`amenity=bus_station`), rail/LRT/MRT stations (`railway=station/halt`, or `public_transport=station` with `train/light_rail/subway=yes`), ferry terminals (`amenity=ferry_terminal`), explicitly tagged jeepney/share taxi stops/terminals, and stop/platform-role members of `route=share_taxi` relations. Excludes explicitly disused/abandoned/proposed objects. Nodes retain coordinates; mapped way/relation station footprints use the center of their bounding box. No routes or untagged stops are inferred. One record per OSM object, without guessing whether separate OSM objects are the same physical stop.
- Delivery: self-hosted, dated PMTiles, separate vector source layers per type, Tippecanoe clustering through zoom 13, all individual points at zooms 14–15. Only visible tiles are requested, after opt-in. Static proximity JSON is keyed by center ID; haversine straight-line distance at build time, up to five nearest records within 1,500 meters, rounded to about 10 meters. Only `q=facility/building` clinics and Z facilities qualify; approximate center points are excluded. Rebuild after the center data changes.
- Coverage: Philippines Geofabrik extract, all areas with explicitly mapped qualifying objects: **12,781 points** (8,984 bus stops; 1,637 bus terminals/stations; 182 rail stations; 1,214 ferry terminals; 764 jeepney/share taxi stops/terminals). Proximity: 107 precise center records (51 clinics and 56 Z facilities), with at least one mapped stop within 1.5 km for 95 records (43 clinics, 52 Z facilities). Transport coverage varies by area; missing stops do not mean no service.
- Known gaps: The extract retains some overseas ferry endpoints through completed OSM references; retaining these explicitly mapped points does not imply any route or service to a center. Relations without resolvable node/way member geometry are omitted (none in this snapshot). OSM is incomplete and uneven, especially for jeepneys; names may be missing; multiple mapped objects can describe one interchange; station footprint representative points are approximate. No service, walking route, fare, schedule, accessibility, or travel-time confirmation. A hospital record is never evidence of dialysis. Nearby transport describes proximity to mapped features, not verified access.

## Financial assistance

Launch flag: `FINANCIAL_ASSISTANCE_ENABLED = False` in `tools/locator/build_locator.py`; `window.RCMLocator.financialAssistance` must be true to initialize the extension. No layer control, badges, or financial-assistance data requests when off.

- Snapshot date: December 2, 2026. Directory editions are 2025; snapshot date is retrieval/review, not a guarantee that offices remain at those addresses.
- DSWD NCR Citizen’s Charter 2025, second edition, printed pp. 175–177 (PDF pp. 174–176): https://ncr.dswd.gov.ph/wp-content/uploads/2026/01/FO-NCR-CITIZENS-CHARTER-2025-2nd-Edition.pdf . Official regional directory names satellite offices, crisis intervention offices, and the hospitals under its Malasakit Center heading.
- PCSO 2025 Annual Report, directory, printed p. 143 (PDF p. 148): https://www.pcso.gov.ph/pcsofiles/transparency/02/Annual%20Report%202025%20%2820260901%29.pdf#page=148 . Official alternative office listing; six northern branch records transcribed, only the Benguet office resolved sufficiently for publication.
- PCSO Medical Assistance Program (link only; no requirements reproduced): https://www.pcso.gov.ph/ProgramsAndServices/CAD/MedicalAccessProgram.aspx . Program page independently indexed by the web reader; direct retrieval failed TLS.
- License/basis: Philippine government works, public domain under Republic Act No. 8293, section 176.1, for these official agency directories; factual office/hospital names and addresses only, no logos, photographs, requirements, or third-party artwork reused. Government-work status is not a claim that every asset on these sites has an open license.
- Geocoding: https://nominatim.openstreetmap.org/search ; OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright . Serial requests at least 1.1 seconds apart; required User-Agent; every response cached under `tools/locator/financial-assistance/cache/nominatim/`. Explicitly reviewed OSM object IDs in `records.json`; lottery shops, bingo venues, locality centroids and conflicting hospital sites excluded. Two DSWD points are explicitly approximate street locations.
- Method: manually transcribed official facts → cached build-time geocoding → reviewed OSM object selection → one-degree geographic shards with precomputed bounds, content-hashed filenames and compact manifest. Only visible shards are fetched after opt-in. MapLibre worker clustering; no browser spatial joins or routing. Seven matching Z Benefits hospitals receive badges instead of duplicate markers. Their existing IDs are explicit reviewed matches, not fuzzy browser matching.
- Published coverage: **DSWD: NCR only (partial), 3 offices. PCSO: Benguet only, 1 branch. Malasakit: NCR only (partial), 28 hospitals: 7 existing-card badges and 21 separate markers.** A hospital record or assistance badge does not establish dialysis availability.
- Access gaps: national DSWD field-office and satellite-office pages failed TLS; DSWD Standards Bureau directory inaccessible in the web reader. PCSO homepage, branch-office endpoint and attempted direct PDF downloads returned HTTP 403. No alternate host, mirror, proxy, anti-bot workaround or scraping trick used. The official PCSO annual-report PDF was readable using the ordinary web reader.
- Known gaps: unresolved NCR field office, CAMANAVA and Pasig DSWD offices; five unresolved PCSO branches (Abra, Apayao, Cagayan, Ifugao, Ilocos Norte); Fabella address conflict (charter Lope de Vega versus OSM Tayuman hospital / old social-facility object), PNP address conflict (charter Camp Panopio versus OSM Camp Crame), and unresolved Philippine Orthopedic Center. All are excluded from pins. Full excluded records are in `tools/locator/financial-assistance/excluded.json`.
- Directory conflicts: national DSWD directory could not be read, so no national-versus-regional disagreement could be established. Regional NCR charter used directly; no national address substituted. The charter’s “Palatiz” and “Padrigal” spellings are preserved as printed in source records; no location inferred from those apparent typos.
- DOH national Malasakit directory: blocked automated access as supplied in the task; not bypassed. This layer uses only the reachable DSWD NCR charter for Malasakit evidence.
## Hospital level / ownership

- Official source: [PhilHealth accredited health facilities](https://www.philhealth.gov.ph/partners/providers/facilities/accredited/), linking to [List of Accredited Hospitals and Infirmaries for CY 2026, updated September 30, 2026](https://www.philhealth.gov.ph/partners/providers/facilities/accredited/HOSP_093026.pdf).
- Snapshot/retrieval date: December 2, 2026. Source reference date: September 30, 2026. Cached PDF and SHA-256 are in `tools/locator/hospital-context/cache/` and `match-audit.json` respectively.
- License: official Philippine government publication; the PDF states no explicit open-data license. Used as an official source under the task's official-or-openly-licensed rule; no third-party license is asserted.
- Method: `tools/locator/hospital-context/build.py` reads the PDF's fixed columns using Poppler bounding boxes (1,934 records); takes `CAT` Level 1/2/3 verbatim (sentence case) and `SEC` G/P as Government/Private, consistent with the existing PhilHealth sector convention. Match only existing `z && h` records by unique normalized exact name and municipality. Normalization removes punctuation, corporate suffixes, accents, and AND/&, and normalizes CITY OF/CITY locality wording. No fuzzy automatic matches. Sixty exact normalized matches and three explicitly reviewed Manila district aliases (identical names; district versus district, Manila). Every result records source page, row, name, municipality, method, and confidence in `match-audit.json`; aliases are pinned to source row/name/locality in `reviewed-matches.json`. Unmatched or ambiguous hospitals remain unknown and render no context.
- Coverage: **PhilHealth-accredited hospitals only**; context for all 63 existing Z Benefits hospitals (transplant and/or peritoneal dialysis); zero added markers. The nine Z Benefits nonhospital records and freestanding clinic records receive no added context. A hospital record is not proof of dialysis; no new service claims are made.
- Blocked source: [DOH National Health Facility Registry active facilities](https://nhfr.doh.gov.ph/VActivefacilitiesList) returned HTTP 403 (Cloudflare “Attention Required!”) on December 2, 2026. No bypass, mirror, or proxy was used; no NHFR data is included. Response status/headers are cached with session cookies removed.
- Known gaps: no NHFR cross-check; no inference of current classification beyond the source date, service availability, staffing, or dialysis capacity. Source category and ownership describe the hospital, not a dialysis unit. The pre-existing Z Benefits badges remain attributed to their contracted-facility source; this separately labeled context uses the accredited-hospital list.
- Delivery/performance: a separate 4.4 KB same-origin static JSON is requested only when a Z Benefits hospital card first opens. Cached cards render synchronously; a shared immutable request is reused across hospital selections, and detached-card checks suppress stale updates. No spatial calculations, geometry, layers, routing, geocoding, or additional map markers. Map credits appear when hospital context is displayed; About this list includes the source/date and PhilHealth-only coverage. Uses existing small text/button components and theme tokens.

## Estimated travel access (item 14) — initial deferral, superseded December 3, 2026

The initial Docker-based plan was deferred because Docker was unavailable. The later local Java 21 / openrouteservice 9.10.0 run completed without Docker. The published exact-location drive-time layer and private population analysis are documented under “Drive time and population reach” below; the locator requests drive-time polygons only after opt-in.

## Kidney Care Finder rename — Dec 3, 2026

The page is `/kidney-care/` (H1: “Find Kidney Care”); data stays under
`/kidney-care/data/`, and the offline page is `/paratus/kidney-care`.
History: `/dialysis-locator/` → `/kidney-centers/` (Dec 2) → `/kidney-care/` (Dec 3, 2026).
Clinics are PhilHealth-accredited; Z Benefits facilities are PhilHealth-contracted.
Phase 3 support placeholders and the expanded subtitle share `PHASE_3_ENABLED`
in `build_locator.py` (off at launch); financial assistance stays off.


# Consolidated Kidney Care Finder additions (December 3, 2026)

## YAKAP primary care providers

- URL: https://www.philhealth.gov.ph/partners/providers/facilities/accredited/YAKAP.pdf
- Discovery/current-version check: https://www.philhealth.gov.ph/partners/providers/facilities/accredited/ (September 30, 2026 version linked; older 2025 search-index copy not used).
- Source: PhilHealth, List of Accredited YAKAP Clinics for CY 2026, updated September 30, 2026; extracted December 3, 2026 per project contract. PDF creation metadata October 12, 2026 does not replace its published as-of date.
- Reuse terms: https://www.philhealth.gov.ph/disclaimer/ permits educational or informative reproduction without written permission. No logos or photographs reproduced. PDF checksum: SHA-256 2b288424cff77a37f2a31a02470165469be9877b021011966eceea52eceabf55; original PDF not committed in this task's owned paths.
- Coverage: nationwide; all 4,138 numbered providers across 158 pages. Geocoding partial: 4,059 approximate municipality locations; 79 without verified municipality match. No precise facility geocodes.
- Method: ruled-table extraction with pdfplumber, whitespace joining of wrapped cells only; preserve names/addresses/municipalities/provinces/region headings and G/P sector codes. Full numbered-row completeness independently checked with Poppler. Source truth and provenance in data/locator/yakap/. Reproducible builder tools/locator/yakap/build.py supports --check.
- Round 4: published facility telephone and email columns retained verbatim. Missing source cells are null.
- Geographic source: https://github.com/faeldon/philippines-json-maps, MIT, v1.1.1 / PSGC 2026-3q, reused existing locator cache and data/locator/fdc_geocoded_v2.csv PSGC province crosswalk. Offline polygon centroids or interior representative points, boundary-checked after rounding; no Nominatim requests. Per-record PSGC mappings, cache/crosswalk checksums, methods, and unresolved groups in geocoding.json.
- Limitations: approximate pins are municipality-level and must show no distance estimates. Unlocated providers remain searchable. Published headings are preserved, including BATANGAS under REGION IV-B on page 75; city boundaries constrain geocoding independently. Source spelling errors and older aliases are preserved. No dialysis, specialists, specific tests, or availability inferred. Access was not blocked; dated directory completeness is not a claim of present enrollment availability.


## PhilHealth GAMOT providers

- Official facilities page: https://www.philhealth.gov.ph/partners/providers/facilities/accredited/ ; checked 2026-12-03; page updated September 30, 2026. It links to the current GAMOT PDF, with no newer GAMOT edition linked on that page.
- Provider source: https://www.philhealth.gov.ph/partners/providers/facilities/accredited/GAMOT.pdf ; printed publication/as-of date 2026-09-30; extracted 2026-12-03. Title: List of Accredited PhilHealth GAMOT Package Providers for CY 2026 Updated as of September 30, 2026. 138 pages, 3,483 numbered rows. PDF SHA-256: `a8649244ca31baa484607ca62a7cba44cf273725eea868ed4c54935c6436111a`.
- Independent official count cross-check: https://www.philhealth.gov.ph/partners/providers/facilities/status.php ; September 30, 2026, GAMOT total 3,483 (592 government, 2,891 private).
- License/reuse: official Philippine government directory; no explicit open-data license stated in the PDF. Only factual facility fields transcribed. Original PDF and HTML snapshots are not redistributed; URL, checksum, date, page/row provenance and extraction scripts are retained. No logos, named heads, or center-submitted sender contacts copied; published facility directory contacts retained.
- Coverage: nationwide official list, all 3,483 published rows extracted (complete directory extraction). Location coverage is partial: 29 precise, 3404 approximate municipality/locality points, 50 unlocated. Unlocated records remain in the lookup/index. No source access blocks encountered; no bypass used.
- Method: Python 3.13 + pdfplumber ruled-cell extraction; join visual line wraps with one space, preserve published spelling and headings; require contiguous row numbering. Names, street addresses, municipality, province/group heading, region heading, SEC and EXPIRE DATE taken directly from cells. Separate facility subtype is not published and remains null. Round 4 retains TEL_NO and EMAIL cells as published facility contacts.
- Geocoding: reuse existing `tools/locator/geocoding` reviewed FDC/Z Benefits outputs with exact name/city/street matches and existing Downloads caches. No new Nominatim requests; shared caches unchanged. Province-constrained municipality polygon centroids are explicitly approximate and have no distance estimates. Null coordinates when locality is unresolved or ambiguous. Committed geocode audit records cache checksums and provenance; the builder runs offline.
- Geographic sources/reuse: https://github.com/faeldon/philippines-json-maps/releases/tag/v1.1.1 (PSGC 3Q 2026), MIT, copyright James Faeldon; license notice included in `data/locator/gamot/geo-license.txt`. Cached municipality polygons used by the existing geocoding pipeline supply centroids. OpenStreetMap-derived reviewed points and cached Nominatim town/city points: © OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright and https://opendatacommons.org/licenses/odbl/1-0/ . Nominatim policy: https://operations.osmfoundation.org/policies/nominatim/ . Keep geographic attribution visible.
- Limitations: published headings retained, including NCR & Rizal, Batangas under Region IV-B, and independent-city headings occupying the province field; these are source groupings, not corrected administrative boundaries. No medicine stock, particular medicine, YAKAP status or current accreditation status inferred. Approximate pins do not establish dispensing-site locations. No route or distance estimates for approximate records. 179 normalized name/city keys repeat, often pharmacy branches; `ukey_ambiguous` flags them, so require address/location verification before cross-type merging. Identical source rows 3248/3249 are retained with distinct stable IDs. Contact null indicates an empty source cell.
- Build: `python3.13 tools/locator/gamot/build.py` and `--check`; outputs `kidney-care/data/gamot/gamot.json` and `gamot-index.json`, both with `{meta, records}` envelopes; index rows `[id,name,city,"gamot"]`. No fingerprinting in this builder.


# Local financial-assistance sources — entry for SOURCES.md

Extraction: December 3, 2026. Coverage: **partial pilot** — NCR (17 LGUs), Pampanga including Angeles (22), Bulacan (24). Ten offices across eight LGUs; one mapped office; nine lookup-only offices. All 63 LGUs have lookup rows. No national DSWD, PCSO, or Malasakit records duplicated.

## Official service and office sources

Published date is null where the document/page does not state an exact date. Edition years and URL upload paths are not treated as publication dates. Per-source URLs, checksums and access results are committed in `data/locator/assist-local/sources.json`.

| Source | URL | Publication date | Access/result |
| --- | --- | --- | --- |
| qc | https://quezoncity.gov.ph/departments/social-services-development-department/ | Not published (exact date unverified) | 200; SHA-256 recorded; factual extracts only |
| baliwag | https://www.baliwag.gov.ph/community/residents | Not published (exact date unverified) | 200; SHA-256 recorded; factual extracts only |
| pasig_directory | https://pasigcity.gov.ph/about-pasig-city/directory | Not published (exact date unverified) | TLS validation failed; <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1032)> |
| pasig_services | https://pasigcity.gov.ph/services/social-development-sector/s/health | Not published (exact date unverified) | TLS validation failed; <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1032)> |
| pasig_cswdo | https://assets.pasigcity.gov.ph/storage/attachments/pasig_social_welfare_and_development_office/686b67911b50c1751869329Citizen_s%20Charter%20English.pdf | Not published (exact date unverified) | 200; SHA-256 recorded; factual extracts only |
| pasig_mayor | https://assets.pasigcity.gov.ph/storage/attachments/office_of_the_city_mayor/686b1b4aac07e1751849802Citizen_s%20Charter%20English.pdf | Not published (exact date unverified) | 200; SHA-256 recorded; factual extracts only |
| sanfernando_office | https://cityofsanfernando.gov.ph/city-social-welfare-and-development-office/ | Not published (exact date unverified) | 200; SHA-256 recorded; factual extracts only |
| sanfernando_charter | https://cityofsanfernando.gov.ph/wp-content/uploads/2026/04/CGSFP-CITIZENS-CHARTER-2026-1ST-EDITION.pdf | Not published (exact date unverified) | 200; SHA-256 recorded; factual extracts only |
| malolos | https://maloloscity.gov.ph/citizen-charter-cswdo/ | Not published (exact date unverified) | 200; SHA-256 recorded; factual extracts only |
| mabalacat | https://mabalacatcity.gov.ph/wp-content/uploads/2025/06/MABALACAT-CITY-CITIZENS-CHARTER-2025-1st-Edition.pdf | Not published (exact date unverified) | 403; Access denied; stopped without retry or workaround. |
| guiguinto | https://www.guiguinto.gov.ph/wp-content/uploads/2026/01/MSWD-CC-10-27-2025-2.pdf | Not published (exact date unverified) | 200; SHA-256 recorded; factual extracts only |
| mandaluyong_services | https://mandaluyong.gov.ph/services/ | Not published (exact date unverified) | 200; SHA-256 recorded; factual extracts only |
| mandaluyong_mayor | https://mandaluyong.gov.ph/services/city-social-welfare-and-development-department/ | Not published (exact date unverified) | 200; SHA-256 recorded; factual extracts only |
| sjdm_district | https://csjdm.gov.ph/bagong-tayong-congressional-district-building-makikita-sa-new-government-center/ | Not published (exact date unverified) | 403; Access denied; stopped without retry or workaround. |
| psgc | https://psa.gov.ph/classification/psgc | Not published (exact date unverified) | 403; Direct automated request returned 403. Stopped; pilot list uses existing PSGC-derived cache, not a new PSA download. |

Reuse terms: these are factual office names, addresses and service-status extracts from Philippine government pages. No blanket bulk-redistribution license was verified; no HTML or PDF snapshots are redistributed. Keep official source links and checksums. No officials’ names, personal mobile contacts, emails, pictures, party marks, or slogans appear in the office dataset.

## LGU list

Source: PSA PSGC, https://psa.gov.ph/classification/psgc — reference date September 30, 2026; exact document publication date not assigned here. Direct automated retrieval returned HTTP 403; stopped without workaround. Reused existing cached PSGC-derived names/codes from https://github.com/faeldon/philippines-json-maps/releases/tag/v1.1.1 (release November 7, 2026). Six selected cache SHA-256 checksums and provenance are committed in `lgu-provenance.json`; no geometries copied. NCR province is null. Angeles is included geographically while retaining its HUC status. Municipality “Bulacan” is the cached PSGC label; “Bulakan” is its common alias.

## Location verification and OpenStreetMap

Geocoding: https://nominatim.openstreetmap.org/search — four serial requests spaced at least 1.1 seconds, using a nonpersonal User-Agent; all responses cached in `geocode-review.json`. Existing shared geocoding helpers and cache were inspected; no matching office result was available. Reused their building-level acceptance principle and never reused generic city-hall/centroid points. One manually approved match: https://www.openstreetmap.org/way/945508390 (Bahay Aruga, Caruncho Avenue, Pasig), matched to the official CSWDO directory and 2025 charter. The similarly named Molave Street facility was rejected. Coordinates are building-level, not a verified desk entrance. Other offices retain null coordinates.

License: © OpenStreetMap contributors, Open Database License (ODbL) 1.0; https://www.openstreetmap.org/copyright and https://opendatacommons.org/licenses/odbl/1-0/. Extraction December 3, 2026. Attribution is included in file metadata.

Overpass: https://overpass-api.de/api/interpreter — tagged government social-welfare office query in the pilot bounding box returned HTTP 502. No alternate endpoint or retry. Query and failure are committed in `osm-review.json`; no Overpass offices imported.

## Method and limitations

Manual review of official service pages and Citizen’s Charters; offline deterministic builder. `svc=published` includes documented medical-assistance intake or social-case-study/referral services, not a guarantee of grants, eligibility, funding, or current availability. `loc_verified=true` requires an official office-specific address; only nonnull paired coordinates create a pin. Missing fields are null and render “Not published.” All records carry the standing election-period note through file metadata.

Mabalacat charter and San Jose del Monte district page returned 403; stopped. Mabalacat omitted. The district office existence is supported only by indexed official LGU text; current desk location, service, hours and phone remain unconfirmed. No Batasan address substituted. Pasig directory/service pages failed direct TLS verification; certificate checks were not disabled. Official web text supported the CSWDO address; its successful official charter download and matching named OSM building support the single pin.

Coverage is incomplete for every LGU and every subtype. An empty offices array means not verified in this extract, not no available assistance. Further official-source review is required before claiming broader coverage. UI owner must merge this entry into SOURCES.md and preserve the public approval flag before publication.


## Drive time and population reach

## SOURCES — driving travel time and population

- **Clinic inputs:** `fdc_geocoded_v2.csv`, stable IDs from `id_map.json` and the locator builder's `assign_ids` logic, with `overrides.json` move/keep corrections applied. Snapshot used December 2, 2026: 1,012 clinics; 51 building/facility precision. Source permissions remain those of the locator dataset; no new license is asserted here.
- **Roads:** © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), supplied by [Geofabrik Philippines](https://download.geofabrik.de/asia/philippines.html). Extract filename `philippines-261201.osm.pbf`; actual replication timestamp **2026-12-01 20:58:13 UTC**. Derived driving-time polygons contain OpenStreetMap-derived routing information; preserve ODbL attribution and applicable database obligations when distributing.
- **Routing software:** [openrouteservice 9.10.0](https://github.com/GIScience/openrouteservice/releases/tag/v9.10.0), GIScience Research Group, Heidelberg Institute for Geoinformation Technology (HeiGIT), [GPL-3.0](https://github.com/GIScience/openrouteservice/blob/main/LICENSE). Local graph built **2026-12-02 16:17:08 UTC**; driving-car, destination isochrones, ferries avoided, 30/60/90 minutes, smoothing 35. Software license is distinct from source-data licenses.
- **Population:** © WorldPop, University of Southampton, **2024 Global2 R2025A v1 constrained 100 m population counts**, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Exact raster](https://data.worldpop.org/GIS/Population/Global_2015_2030/R2025A/2024/PHL/v1/100m/constrained/phl_pop_2024_CN_100m_R2025A_v1.tif), retrieved December 3, 2026, Asia/Manila. Derived cell-center zonal sums and coverage statistics calculated locally; no raster rescaling. UN WPP 2024-adjusted, January 1 basis; alpha release.
- **WorldPop citation:** Bondarenko M., Priyatikanto R., Tejedor-Garavito N., Zhang W., McKeen T., Cunningham A., Woods T., Hilton J., Cihan D., Nosatiuk B., Brinkhoff T., Tatem A., Sorichetta A. (2025). *Constrained estimates of 2015–2030 total number of people per grid square at a resolution of 3 arc (approximately 100m at the equator), R2025A version v1.* Global Demographic Data Project, funded by the Bill and Melinda Gates Foundation (INV-045237). WorldPop, School of Geography and Environmental Science, University of Southampton. [doi:10.5258/SOTON/WP00839](https://doi.org/10.5258/SOTON/WP00839).
- **Census comparator:** Philippine Statistics Authority, **2024 Census of Population (POPCEN), Table A: population by region, province, and highly urbanized city**, reference date **July 1, 2024**. Read-only supplied `population/src/popcen2024_TableA_region_province_HUC.xlsx`, joined via `population/areas_full.geojson` and `areas.csv`; national 112,729,484, including 1,708 embassy residents outside the polygons. PSA attribution retained; no additional census license was supplied or inferred.
- **Land/administrative boundaries:** OCHA HDX Philippines COD-AB, NAMRIA/PSA, **CC BY-IGO** as documented in supplied `population/REPORT.md`. Local derived 118 province/HUC/other census areas incorporate its documented administrative corrections. Attribution: administrative boundaries © NAMRIA/PSA, distributed by OCHA HDX; derived clipping/simplification performed locally. Supplied administrative levels have documented coverage gaps; this is not a complete cadastral land mask.
- **Interpretation:** `precise` uses 51 precisely located clinics; `all_approx` uses all 1,012 and is a sensitivity layer, not for the public site. Missing hospital-based units, approximate clinic positions, modeled population, routing/generalization, boundary gaps, and absence of capacity or appointment data limit interpretation. Beyond-60 estimates describe access to the included centers, not proven unmet dialysis need. Population bands overlap across centers and must not be summed across centers.

Published layer: `ph-drivetime-2026-12-03.pmtiles` (25,650 bytes, zoom 0–5), uploaded December 3, 2026. Only the 51 exact-location clinics have published drive-time polygons.

“Beyond 60 minutes” estimates are NOT published. The all-approx layer is NOT published. WorldPop is recorded here for the local analysis but is not credited on the map because no population-within-reach numbers are shown.

### Search and count-scope audit — December 3, 2026

No source refresh or new external requests. Published Cebu Street/New Cebu
addresses were retained: the false geographic implication comes from runtime
full-text matching, not shifted extraction columns. Optional indexes now append
published province, region and address after their original four columns.
See `search-scope-review.md` for reproduction and the unapplied UI proposal,
`count-scopes.md` for source/service/unique-card counts. Run
`node tools/locator/test_search_scope.cjs` after the documented optional builds.

### YAKAP/GAMOT activation transport

Activation format (December 3, 2026): the full archival JSON and existing search
index remain unchanged. `<type>-compact.json` v1 uses one sorted `strings`
dictionary for city/province/region and rows
`[id,name,cityIndex,provinceIndex,regionIndex,x,y,precision,phone?]`.
Type is stored once in the envelope; coordinates have five decimal places.
`<type>-first.json` contains metadata, 64 content-addressed detail filenames,
and four region filenames (NCR, Luzon, Visayas, Mindanao). It contains no rows.
The locator fingerprints this manifest, fetches the nearest region on activation,
paints each type independently, then fetches remaining regions during idle time.
Both primary-care requests start together; no optional request precedes activation
(except search indexes requested explicitly by searching). Addresses remain in
the lazy search index, including the Cebu location-field scope behavior.

Details use unsigned 32-bit FNV-1a over the ASCII record ID, modulo 64. Each
shard has `{records:[full published records]}` and a content hash in its filename.
Fetch on first card open, cache successful shard promises in memory, and retry
failed requests on reopen. Preserve ambiguous branch identities until published
addresses can be verified; connected help retains the Possible match label.
The card reserves a 560px scrolling details viewport with Loading details;
Call uses compact phone and Directions are available immediately from coordinates.
The source page/entry and accreditation date stay available in loaded details.
`--check` validates every generated regional file, manifest and detail shard.
Builder reports include raw and deterministic gzip bytes for every output.
Run `node tools/locator/test_compact.cjs` for full/regional field parity, stable
sharding and on-open cache checks, alongside all existing locator tests.

Address overrides record a nonempty label, source_kind (nhfr, osm, web, or center-confirmed), checked date (verified_date), and internal verifier. HD/PD/transplant overrides may be published and feed drive-time areas only for nhfr or center-confirmed pins; the builder rejects osm/web candidates. Center-confirmed updates require matching the PhilHealth accreditation number and calling the published center phone number. NHFR pins must be checked against the DOH Health Facility Registry. Publish source label and checked date, never verified_by or sender fields.

### Round 4 extraction and coordinate audit (2026-12-03)
Re-extracted all eight columns of the September 30, 2026 PhilHealth YAKAP and
GAMOT PDFs using the committed extractors. Published facility telephone and email
columns are retained (previously filtered out). These are facility directory
contacts, not center-submitted sender contacts. Source spelling remains in build
inputs and `source_spelling` in details; display values reuse the HD `tcase` function.
Municipality validation uses the existing HDX COD-AB admin3 shapefile
(`population/cod_ab/phl_admin3.shp`, snapshot valid February 13, 2025) and the
PSA/HDX `areas_full.geojson` land mask. These reuse the population layer's recorded
source and terms; boundaries can lag new PSGC names. Exact normalized municipality
and province matches only; ambiguous matches are reported. Invalid points fall
back to a municipality land centroid/interior point with approximate precision,
never an inferred building location. See `tools/locator/audit_coordinates.py`.

### Round 4 follow-up — final rendered coordinate review (2026-12-03)

Offline inputs: the supplied `population/areas_full.geojson` and
`population/cod_ab/phl_admin3.shp` (OCHA HDX COD-AB Philippines, NAMRIA/PSA,
CC BY-IGO; see the population source audit). No new network data or coastline
was obtained. These are polygon containment checks, not entrance verification;
small islands/reefs may differ from the basemap. All national regions and all
facility types are checked using the coordinates actually emitted in the compact
regional payloads, lazy details, HD/Z file, and assistance shards.

`coordinate-fixes.json` stores approximate polygon-reviewed anchors keyed by
stable ID, applied by every data builder. An invalid point uses a pole of
inaccessibility on the principal land component intersected with its stated
municipality; coordinates are tested again after five-decimal rounding. For
municipality-level fallbacks, a detached-islet anchor is also replaced with a
principal-land point. Barangay, street, and precisely located points on valid
land retain their existing positions. No source address or source spelling is
changed, and no fallback is represented as an exact facility location.

The national-assistance builder's offline `financial-assistance/approved-points.json`
is a transcription of the 25 already published/audited GeoJSON coordinates and
OSM provenance from the previous shards (snapshot 2026-12-02). It adds no new
locations or contact information. It prevents absent local Nominatim response
cache files from silently removing existing reviewed offices during regeneration.

## Address source matching — December 3, 2026

- DOH National Health Facility Registry: https://nhfr.doh.gov.ph/ ; homepage and robots.txt returned HTTP 403 on 2026-12-03 (NHFR blocked). No bypass, mirrors, or blocked downloads used; 0 accepted fixes.
- OpenStreetMap via Geofabrik Philippines extract `philippines-261201.osm.pbf`, https://download.geofabrik.de/asia/philippines.html ; supplied local extract read only, replication timestamp 2026-12-01 20:58:13 UTC. Extracted 18,027 named hospital/clinic/doctors/pharmacy/healthcare node, way, and relation records. License: ODbL 1.0, https://opendatacommons.org/licenses/odbl/1-0/ ; credit: "(c) OpenStreetMap contributors", https://www.openstreetmap.org/copyright . Source facts and coordinates were checked 2026-12-03.
- OSM matched 298 distinct record IDs (298 service listings). Exact normalized facility name plus municipality tag agreement or <=15 km plausibility, <=25 km displacement, rough province-envelope check, source street/locality address required. Ambiguity remains in needs-confirmation.csv. Source OSM identifiers are retained per candidate and in work/match-audit.json. This is a source-matched candidate dataset, not phone-confirmed data.
- Facility website https://calcuttamed.com.ph/contact/ checked 2026-12-03; robots and page HTTP 200. Verified address lead only; no accepted website-coordinate fixes. The website's map embed and plus code were not used.
- https://zcmc.doh.gov.ph/about-us/ and https://drpjgmrmc.doh.gov.ph/ : robots HTTP 403; direct page requests skipped. Search leads are unconfirmed, not accepted facts.
- https://www.axcessdialysis.com.ph/ : access result in work/axcess-access.json; no accepted fixes. Website factual-address research only; no blanket reuse license assumed and no page text redistributed in this snippet.
- Facility website https://acemctacloban.com/ checked 2026-12-03; robots/page HTTP 200, barangay-only address; no fix. https://simc.doh.gov.ph/ robots request failed TLS handshake; no bypass.
- Nominatim https://nominatim.openstreetmap.org/search : one query, cached in cache/nominatim-mother-teresa.json, required User-Agent, more than one second apart from other requests; HTTP 200, zero results. OSM ODbL attribution applies. No bulk Overpass/Nominatim queries.

| Type | Approximate | NHFR fixes | OSM fixes | Website fixes | Unresolved | Still approximate | Unlocated |
|---|---:|---:|---:|---:|---:|---:|---:|
| hemodialysis | 962 | 0 | 5 | 0 | 957 | 958 | 0 |
| PD | 15 | 0 | 1 | 0 | 14 | 15 | 0 |
| transplant | 2 | 0 | 0 | 0 | 2 | 2 | 0 |
| YAKAP | 4059 | 0 | 182 | 0 | 3877 | 4015 | 79 |
| GAMOT | 3404 | 0 | 110 | 0 | 3294 | 3387 | 50 |
| financial assistance | 2 | 0 | 0 | 0 | 2 | 2 | 9 |

YAKAP/GAMOT/financial-assistance source matches have no address-override builder hook yet. Before publishing, resolve the current phone-confirmation policy and validator incompatibility documented in REPORT.md and work/validation.json. No Google Maps-derived data used.

### Build integration correction — December 3, 2026

The source-matching table above is the helper's original research snapshot, not
published-output counts. Its "Still approximate" column is superseded by the
built-output audit: YAKAP 4,059 → 3,878; GAMOT 3,404 → 3,294. Of 292 submitted
YAKAP/GAMOT OSM matches, 291 passed both land and municipality checks (including
five-decimal compact coordinates). `yk-1601`, Binangonan Municipal Community
Health Center, was excluded because the OSM point is outside its municipality;
its approximate pin remains. Accepted matches: 181 YAKAP and 110 GAMOT.

YAKAP/GAMOT now apply sanitized OSM overrides at build time; the source label,
checked date, precision and OpenStreetMap contributors/ODbL credit are public.
These are OSM source matches, not phone confirmations. No verifier or sender
fields are shipped. The six HD/PD candidates remain excluded; HD/PD/transplant
publication still requires an NHFR or center-confirmed location. Their approximate
counts remain 962 HD, 15 PD and 2 transplant. Financial assistance remains 2.

## Round 6 PhilHealth workbook reconciliation (December 3, 2026)

Source: private `PhilHealth_Centers_Nationwide.xlsx`; never publish the workbook or its Google lead columns. Read the “Sources and method” sheet first. Official lists are dated **September 30, 2026**; workbook research date **December 3, 2026**.

- Provider index: https://www.philhealth.gov.ph/partners/providers/facilities/accredited/
- YAKAP PDF: https://www.philhealth.gov.ph/partners/providers/facilities/accredited/YAKAP.pdf (158 pages; numbered records 1–4,138)
- GAMOT PDF: https://www.philhealth.gov.ph/partners/providers/facilities/accredited/GAMOT.pdf (138 pages; numbered records 1–3,483)
- TB-DOTS PDF: https://www.philhealth.gov.ph/partners/providers/facilities/accredited/DOTS_093026.pdf (85 pages; numbered records 1–2,097)
- Summary: https://www.philhealth.gov.ph/partners/providers/facilities/status.php

The official YAKAP summary says **4,658**, while the downloadable PDF has **4,138** (520 fewer). No provider identities are inferred to fill that discrepancy. Each numbered PDF row is preserved once per program. Workbook extraction joins PDF email line wraps, retains apparent source errors without guessing corrections, and preserves PhilHealth registered names, address groupings, phone/email, sector, expiry, page and source record. Blank contacts mean not published; nobody was called, emailed or texted to test availability. Expiry does not establish renewal or current availability; reconciliation retains newer existing expiry dates.

Centers groups registered names and addresses after punctuation, common street abbreviation and city-label normalization. The Duplicate audit Treatment controls grouping: known same-name/address records share a facility ID, while possible branches/relocations/duplicates remain separate. This is not a certified count of unique physical facilities. See `tools/locator/ROUND6-DATA.md` for records versus facility counts. Other-program contacts remain tied to their own record IDs.

`tools/locator/import_philhealth.py` uses a strict official-column allowlist. Google listing names, addresses, coordinates, phones, opening hours, links and lookup timestamps are not ingested. Workbook comparisons are private review leads only, never proof of a location. Optional website or additional public contacts require a facility-owned, LGU or DOH source, shown alongside the contact; unproven entries are omitted. NHFR access restrictions are not bypassed. Geocoding uses supplied PSA/HDX municipality/land boundaries and existing reviewed OSM overrides. Uncertain anchors use an interior land point and remain approximate; unresolved municipalities are searchable without pins.

The existing exact-address verification rule applies to TB-DOTS as to YAKAP: confirm the PhilHealth accreditation number and call the center’s published number before publishing a center-submitted update; retain confirmation date and verifier privately, never emit verifier or sender data.

PhilHealth reuse follows its educational/informative reproduction notice: https://www.philhealth.gov.ph/disclaimer/ . TB-DOTS coverage is nationwide source-list coverage, not confirmation of current service availability. Boundary-derived locations retain the PSA/NAMRIA/HDX terms above; reviewed OSM location overrides retain ODbL attribution separately from the official PhilHealth records.

Independent additional contacts in this workbook are explicitly sourced to the facilities’ own pages: https://www.wellcare.com.ph/ , https://healthserv.com.ph/contact/ , and http://www.olcmc.com.ph/ . These contribute 7 program-record email/website enrichments (5 YAKAP, 2 GAMOT), including 4 phone enrichments (2 per program); no TB-DOTS enrichment has a qualifying source. The source label and URL accompany each contact. Website links present only as Maps results are omitted. Research date is December 3, 2026; no live contact verification is implied.

### Department of Health National Health Facility Registry (NHFR)

Official DOH NHFR exports dated December 3, 2026, from the [Active Facilities List](https://nhfr.doh.gov.ph/VActivefacilitiesList): dialysis clinics, kidney transplant facilities, hospitals, clinical laboratories, blood service facilities, ambulance providers, and laboratories for chemical analysis of dialysis water. Publishing uses only rows whose `Licensing Status` is exactly `Licensing Status:With License`. Without-license and blank-status records are excluded. The NHFR label does not establish PhilHealth accreditation. License validity dates are reproduced as supplied; blank dates remain blank. Dialysis-water laboratories are listed on the About page only.

Barangay approximation points use the Philippines COD-AB administrative level 4 polygons distributed by [OCHA HDX](https://data.humdata.org/dataset/cod-ab-phl), downloaded December 3, 2026. Dataset license: [Creative Commons Attribution for Intergovernmental Organisations (CC BY-IGO)](https://creativecommons.org/licenses/by/3.0/igo/legalcode). Attribution: OCHA Philippines COD-AB; original boundary sources and contributors are identified in the HDX metadata. Each point is Shapely `representative_point()` (point on surface), not a centroid or a facility entrance. PSGC/P-code and unambiguous normalized locality matching link records to barangays. Precision is `barangay`; the location label is “Approximate: barangay center.” Existing more precise street, building, or facility locations are retained. Administrative level 3 containment and barangay-land containment are checked before publishing approximate coordinates. Unmatched or failed locations have null coordinates.

## Round 7 phone and area-code reference (checked December 3, 2026)

`ph-area-codes.json` contains PSGC-keyed records for all 82 provinces and all
1,642 cities/municipalities (including HUCs/ICCs), plus the Special Geographic
Area. Each record carries its sources, check date, area code, and subscriber
length. The readable CSV is staged at `tools/locator/reference/ph-area-codes.csv`.

Allocation evidence, in priority order:

- [NTC MC 11-5-94A, Annex A](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/10/39837), the final numbering plan. Province defaults are transcribed from this official archive. Later province divisions inherit the parent allocation; these inferences are labeled in the JSON basis fields.
- [NTC MC 4-6-98](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/10/42486), explicitly covering Metro Manila, San Pedro, and Rizal under code 2.
- [NTC MC 04-07-2018](https://www.ntc.gov.ph/wp-content/uploads/2018/MC/MC-04-07-2018.pdf) and [NTC regional circular index](https://region7.ntc.gov.ph/information/laws-rules-and-regulations/memorandum-circulars/telecom-services/), listing MO 10-10-2017. The 02 area uses eight subscriber digits; other included areas use seven. Old seven-digit 02 numbers are not automatically repaired with a guessed carrier prefix.
- [Globe Business September 4, 2019 migration brief](https://www.royalcargo.com/wp-content/uploads/2019/09/GLOBE.pdf), a carrier-authored primary document hosted by a customer. Pages 2–3 reproduce the NTC public advisories specifying Metro Manila, Rizal, San Pedro, and Bacoor and the October 6, 2019 migration date. This later advisory resolves the historical Bacoor allocation conflict for compatible eight-digit numbers. Published 046 numbers remain 046.
- [PLDT historical dialing manual](https://pldthome.com/docs/default-source/default-document-library/dualsuser-manual.pdf), cross-check only: its Obando 02 entry is historical and conflicts with NTC's province allocation. PLDT, Globe, and Converge official pages were searched; no complete newer nationwide Converge allocation table was located.
- [BSP Directory 2018, pages iii–iv](https://www.bsp.gov.ph/Lists/Download%20Section/Attachments/105/exporters.pdf), cross-check only. Its Meycauayan 02 and Bacoor 046 entries are superseded here by NTC and later primary evidence. The [Bulacan provincial government Meycauayan page](https://bulacan.gov.ph/cities-and-municipalities/meycauayan-city/) publishes +63(44); the [Davao de Oro provincial judiciary page](https://davaodeoro.gov.ph/judiciary/) corroborates 084 for Nabunturan.

Geographic identities originate with [PSA PSGC](https://psa.gov.ph/classification/psgc).
The direct PSA workbook/API could not be accessed in this session; names and
10-digit keys use the pinned [PSA 2026-Q2 transcription](https://github.com/Tenasia/ph-psgc/tree/2026-Q2/psgc).
This mirror supplies geography only, never telephone allocations or coordinates.
It is not represented as a fresh direct PSA verification. The regeneration script
`tools/locator/extend_area_codes.py` documents the temporary input it requires.

Municipality lookup precedes province fallback. Cavite/Laguna province rows have
null codes because a known municipality is required. Administrative default
coverage does not establish every carrier's exchange footprint. Explicit published
area codes always win; incompatible lengths, malformed contacts, and missing
locations remain unresolved. Conflicts and all unresolved reasons are documented
in `tools/locator/r7-area-code-report.md` and the review JSON.

International display applies to mobiles and landlines; locals remain plain text
beside the number, while tel values contain only the main number. Original contact
strings are retained. No Google Maps data was fetched or used. No site build or
fingerprint refresh was run for this phone-only extension.

UI marker identity and offline contrast/color-vision checks: [DESIGN-PALETTE.md](../../tools/locator/DESIGN-PALETTE.md). Source names remain unchanged; display casing is applied only in the UI.

## Web and OpenStreetMap address checks (December 3, 2026)

Exact or street-level pins for TB-DOTS, YAKAP, and GAMOT facilities were found by searching official pages: the facility's own website, LGU and government pages, the PhilHealth accreditation PDFs (street-level gain only), and OpenStreetMap contributors (ODbL; attribution kept on those rows). No Google data was fetched, stored, or used. A facility is accepted only when its name and municipality match the page and the pin falls inside that municipality.
Pilot scope: NCR, Pampanga, and Bulacan (400 facilities processed, 205 accepted). Published: 169 pins (TB-DOTS 47, YAKAP 72, GAMOT 50; web 131, OpenStreetMap 38), each with its label and checked date (2026-12-03). The verifier field stays private and is never published.
Spot check: 24 of 25 sampled rows passed. The one failure was a Healthway Medical (Alabang) row whose source page could not be verified; the healthwaymedicalnetwork.com.ph rows were excluded. One further row (Electron College, gm-6f6414742829d2ed) was held back because its source is only a college homepage for a GAMOT outlet; it awaits review.
Approximate-pin counts (not exact) before and after this commit: YAKAP 3,910 to 3,838, GAMOT 3,316 to 3,266, TB-DOTS 2,064 to 2,017.

## DSWD address reconciliation (December 4, 2026)

For the pending DSWD Field Office CAR import, use **40 North Drive, Baguio City**, as directed by Dr. Rivero, from the official [2025 (2nd Edition) Citizen’s Charter](https://fo12.dswd.gov.ph/wp-content/uploads/2026/01/DSWD-XII-2025-2nd-Edition-Unified-Citizens-Charter.pdf#page=198), printed page 184 (PDF page 198). The supplied satellite-office directory lists 50 North Drive; retain that only as a conflicting source value. This decision resolves the address, not building coordinates or entrance verification. The CAR office is not yet published in Finder.

## External Street View links (December 4, 2026)

The Directions chooser offers Street View only for existing building/facility-precision pins. It generates a Google Maps URL from the existing independently sourced latitude/longitude; no imagery, Google place data, panorama IDs, or API requests are stored or loaded by Finder. The external service selects the nearest panorama, which may be indoors or show a different entrance. The documented Maps URLs panorama action has no outdoor-only parameter; the UI does not promise an outdoor or entrance view. Approximate street, barangay, and city pins do not receive this link.

## Reviewed transplant identity merge (December 4, 2026)

`nhfr/reviewed-merges.json` joins NHFR `DOH000000000054604` (St. Luke’s Medical Center–Quezon City) to PhilHealth transplant record `4011b86d` (St. Luke’s Medical Center): both identify 279 E. Rodriguez Sr. Avenue in Quezon City. The published card keeps the PhilHealth identity, contracted status, transplant package and finer facility pin, adds NHFR licensing/contact metadata, and uses the explicit Quezon City display name. Source names remain searchable. Global City/Taguig stays separate. This reviewed identity decision does not alter coordinates or infer a new PhilHealth contract.

## Philippine Red Cross blood directory (December 4, 2026)

The user supplied PRC_Blood_Banks_International.csv and its XLSX companion. The first workbook sheet and CSV contain the same 97 entry IDs; the second sheet expands contacts and is not a second set of facilities. Directory names, published addresses, institutional contacts and categories were checked against https://redcross.org.ph/give-blood/#blood-bank. The sanitized whitelist is `blood/prc-directory.json`; raw Google lookup/place IDs, cross-referenced addresses and coordinates were not imported. Named staff email and staff-specific phone segments were excluded, and fax-only contacts are not Call actions. Legacy seven-digit NCR numbers remain unresolved; no carrier prefix is guessed.

The reviewed crosswalk matches 67 directory entries into existing NHFR records (Laguna and Laguna–Santa Cruz share one NHFR identity), preserving NHFR addresses, license metadata and coordinates even when PRC's older directory address differs. The remaining 30 entries are searchable/listed, with null coordinates and no asserted DOH license. Chapter names with an address in another city retain the published address and no pin. The supplied PRC Tower building centroid was not imported; its existing NHFR area pin remains unchanged. No blood stock, patient eligibility or currently available component is inferred from a directory entry.

`tools/locator/blood/build.py` combines the retained 103-record NHFR snapshot with PRC into 133 blood-service records, regenerating the activation manifest, regional payloads, search index, detail shards and counts. The page builder synchronizes these on every run. `blood/nhfr-base.json` is the independently sourced NHFR snapshot; refresh it deliberately after new official NHFR evidence. Original NHFR-only counts remain in nhfr-counts.json; startup blood-service counts use the combined blood manifest.

Sulu/Jolo is classified under Region IX, consistent with the [PSA transfer notice](https://psa.gov.ph/content/province-sulu-officially-transferred-region-ix-zamboanga-peninsula) and the September 2026 PSGC; PRC directory grouping is not treated as a current administrative region.

Additional identity review joined PRC Zambales to NHFR 055816 (same chapter and Palanginan/Iba address), Tarlac to NHFR 044568 (same Capitol/San Vicente address and published 045-9820318 number), and the two Pampanga/Pampanga-Angeles directory labels to NHFR 044433 (same combined chapter/address/contacts; categories retained). The combined chapter identity is corroborated by [official PRC correspondence hosted by DepEd](https://www.deped.gov.ph/wp-content/uploads/2018/10/Advisory-53-s.-2017-Red-Cross-Membership-Program.pdf#page=2). Ambiguous East Rizal and Mandaue directory address differences remain unmapped source entries pending confirmation.

## Hotels, landmarks & more, and street search

- URL: https://download.geofabrik.de/asia/philippines-latest.osm.pbf (the same extract as Transport, `philippines-261201.osm.pbf`).
- Snapshot date: **2026-12-01T20:58:13Z**, from the PBF header's `osmosis_replication_timestamp`.
- License: **Open Database License (ODbL) 1.0**, © OpenStreetMap contributors. The place cells and the name index under `kidney-care/data/landmarks/` and `kidney-care/data/places/` remain under ODbL and are separate from the PhilHealth center records.
- Method: `tools/locator/landmarks/build_landmarks.py` (pyosmium + shapely). Explicitly tagged objects only, in six map groups: places to stay (`tourism=hotel/motel/guest_house/hostel/apartment/resort`, `leisure=resort`); landmarks (`shop=mall`, `amenity=place_of_worship/university/college/townhall/police`, `tourism=attraction/museum`, `historic=monument`, `leisure=park`, `place=square`, public or international `aeroway=aerodrome`); pharmacies (`amenity=pharmacy`, `healthcare=pharmacy`); banks and ATMs (`amenity=bank/atm`); supermarkets and markets (`shop=supermarket/grocery`, `amenity=marketplace`); parking (`amenity=parking` with public, customer or no access tag; street-side parking excluded). Names are required except for ATMs and parking (labeled by brand/operator or "ATM"/"Parking"). Disused, abandoned and proposed objects are excluded. Building footprints use their bounding-box center. A node and a building with the same name and type count once (within 150 m; 30 m for pharmacies, banks, ATMs, shops, markets and parking). Phone is kept for places to stay and pharmacies, website for places to stay (Google links dropped). Wheelchair access is shown only where `wheelchair=yes/designated/limited/no` is mapped, or for parking with `capacity:disabled`. Streets are named `highway` ways (motorway to residential, service, pedestrian); ways with the same name within about 1.5 km are joined into one entry placed on the street itself. Every point is labeled "barangay, city or municipality" from OSM administrative boundaries (levels 10, 6 and 4), else the nearest mapped village or town within 1.5 km or 15 km.
- Coverage: **83,806 points** in 702 grid cells of 0.25°: 12,960 places to stay; 37,346 landmarks; 6,963 pharmacies; 8,734 banks and 2,901 ATMs; 3,382 supermarkets/groceries and 2,006 public markets; 11,209 parking areas. **113,416 street entries.** The name index (streets plus every named place except ATMs and parking) is split into 1,005 shards by the first two or three letters of the name.
- Delivery: static JSON in dated folders. The map loads only the grid cells in view, after the reader turns on "Hotels, landmarks & more", at zoom 11+; places to stay and landmarks are shown by default, the other groups by checkbox. Search loads only the shard for the first letters typed, and matching runs in the browser: no geocoding service is called and typed text never leaves the device. "Places to stay nearby" on precise center cards loads the surrounding cells and lists up to six lodgings within 3 km, straight-line.
- Known gaps: OpenStreetMap is uneven; small inns, apartelles, drugstores and sari-sari stores are often missing, names can be informal, and barangay boundaries cover about a quarter of the country, so some labels fall back to the nearest mapped village. Wheelchair tags are rare, so "unknown" is the usual state. Listings are not checked for current operation, hours, rates or accessibility. No DOT accreditation status is shown.

## Provinces & regions layer (Dec 7 2026)
- Source: https://github.com/faeldon/philippines-json-maps v1.1.1 (PSGC 3Q 2026, built 2026-11-07 from faeldon/philippines-psgc-shapefiles v1.0.1), MIT, copyright James Faeldon; license copy in `kidney-care/data/boundaries/2026-3q/LICENSE-faeldon.txt`. Medium-resolution GeoJSON (country = 18 regions; regions/provdists-region-<code> = 82 provinces plus Cotabato City and Isabela City; NCR districts left out).
- Build: `python3 tools/locator/boundaries/build_boundaries.py --src <download dir>` simplifies to about 400 m and 3 decimals and adds one label point per area -> `kidney-care/data/boundaries/2026-3q/boundaries.json` (721 KB, about 190 KB gzipped), fingerprinted by build_locator.py and fetched only when the layer is turned on.
- Limitations: outlines are simplified for display and are not legal boundaries.
