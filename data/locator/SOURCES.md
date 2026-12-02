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

## Estimated travel access (item 14) — not built

openrouteservice must run locally with Docker. Docker is not installed on this Mac, so the item stopped as instructed; no system software was installed without asking.

Planned later, not built: 30/60/90-minute driving-car isochrones toward centers with building-level coordinates only, with ferries excluded. Also planned later and not built: population within reach, and areas beyond 60 minutes from any listed HD center. Any such analysis must disclose the missing hospital-based units. No travel polygons are generated or requested by the locator.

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
- Privacy: only identifiable geographic office landlines retained; mobile/ambiguous numbers and all emails excluded. Missing published fields are null.
- Geographic source: https://github.com/faeldon/philippines-json-maps, MIT, v1.1.1 / PSGC 2026-3q, reused existing locator cache and data/locator/fdc_geocoded_v2.csv PSGC province crosswalk. Offline polygon centroids or interior representative points, boundary-checked after rounding; no Nominatim requests. Per-record PSGC mappings, cache/crosswalk checksums, methods, and unresolved groups in geocoding.json.
- Limitations: approximate pins are municipality-level and must show no distance estimates. Unlocated providers remain searchable. Published headings are preserved, including BATANGAS under REGION IV-B on page 75; city boundaries constrain geocoding independently. Source spelling errors and older aliases are preserved. No dialysis, specialists, specific tests, or availability inferred. Access was not blocked; dated directory completeness is not a claim of present enrollment availability.


## PhilHealth GAMOT providers

- Official facilities page: https://www.philhealth.gov.ph/partners/providers/facilities/accredited/ ; checked 2026-12-03; page updated September 30, 2026. It links to the current GAMOT PDF, with no newer GAMOT edition linked on that page.
- Provider source: https://www.philhealth.gov.ph/partners/providers/facilities/accredited/GAMOT.pdf ; printed publication/as-of date 2026-09-30; extracted 2026-12-03. Title: List of Accredited PhilHealth GAMOT Package Providers for CY 2026 Updated as of September 30, 2026. 138 pages, 3,483 numbered rows. PDF SHA-256: `a8649244ca31baa484607ca62a7cba44cf273725eea868ed4c54935c6436111a`.
- Independent official count cross-check: https://www.philhealth.gov.ph/partners/providers/facilities/status.php ; September 30, 2026, GAMOT total 3,483 (592 government, 2,891 private).
- License/reuse: official Philippine government directory; no explicit open-data license stated in the PDF. Only factual facility fields transcribed. Original PDF and HTML snapshots are not redistributed; URL, checksum, date, page/row provenance and extraction scripts are retained. No logos, personal mobiles, emails or named heads copied.
- Coverage: nationwide official list, all 3,483 published rows extracted (complete directory extraction). Location coverage is partial: 29 precise, 3404 approximate municipality/locality points, 50 unlocated. Unlocated records remain in the lookup/index. No source access blocks encountered; no bypass used.
- Method: Python 3.13 + pdfplumber ruled-cell extraction; join visual line wraps with one space, preserve published spelling and headings; require contiguous row numbering. Names, street addresses, municipality, province/group heading, region heading, SEC and EXPIRE DATE taken directly from cells. Separate facility subtype is not published and remains null. Retain only identifiable area-coded office landline fragments from TEL_NO (797 records); discard mobiles, emails and ambiguous/unqualified numbers.
- Geocoding: reuse existing `tools/locator/geocoding` reviewed FDC/Z Benefits outputs with exact name/city/street matches and existing Downloads caches. No new Nominatim requests; shared caches unchanged. Province-constrained municipality polygon centroids are explicitly approximate and have no distance estimates. Null coordinates when locality is unresolved or ambiguous. Committed geocode audit records cache checksums and provenance; the builder runs offline.
- Geographic sources/reuse: https://github.com/faeldon/philippines-json-maps/releases/tag/v1.1.1 (PSGC 3Q 2026), MIT, copyright James Faeldon; license notice included in `data/locator/gamot/geo-license.txt`. Cached municipality polygons used by the existing geocoding pipeline supply centroids. OpenStreetMap-derived reviewed points and cached Nominatim town/city points: © OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright and https://opendatacommons.org/licenses/odbl/1-0/ . Nominatim policy: https://operations.osmfoundation.org/policies/nominatim/ . Keep geographic attribution visible.
- Limitations: published headings retained, including NCR & Rizal, Batangas under Region IV-B, and independent-city headings occupying the province field; these are source groupings, not corrected administrative boundaries. No medicine stock, particular medicine, YAKAP status or current accreditation status inferred. Approximate pins do not establish dispensing-site locations. No route or distance estimates for approximate records. 179 normalized name/city keys repeat, often pharmacy branches; `ukey_ambiguous` flags them, so require address/location verification before cross-type merging. Identical source rows 3248/3249 are retained with distinct stable IDs. Contact null can mean no suitable office landline was published, not that the facility has no telephone.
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
