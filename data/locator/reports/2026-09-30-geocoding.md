# Geocoding report

Input: 1012 clinics. All input columns preserved. Improved over fallback: 159.

## Precision counts

| Region | facility | street | building | barangay | municipality | unmatched | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Overall | 23 | 99 | 26 | 656 | 208 | 0 | 1012 |
| BANGSAMORO AUTONOMOUS REGION OF MUSLIM MINDANAO | 0 | 0 | 0 | 4 | 2 | 0 | 6 |
| CARAGA REGION | 1 | 0 | 0 | 16 | 1 | 0 | 18 |
| CORDILLERA ADMINISTRATIVE REGION | 0 | 2 | 1 | 15 | 5 | 0 | 23 |
| NCR | 10 | 28 | 10 | 105 | 39 | 0 | 192 |
| REGION I | 1 | 6 | 1 | 37 | 7 | 0 | 52 |
| REGION II | 0 | 3 | 0 | 36 | 2 | 0 | 41 |
| REGION III | 4 | 18 | 4 | 134 | 29 | 0 | 189 |
| REGION IV-A | 2 | 14 | 9 | 136 | 43 | 0 | 204 |
| REGION IV-B | 0 | 1 | 0 | 10 | 2 | 0 | 13 |
| REGION IX | 1 | 4 | 0 | 10 | 2 | 0 | 17 |
| REGION V | 0 | 7 | 0 | 21 | 8 | 0 | 36 |
| REGION VI | 1 | 3 | 1 | 30 | 12 | 0 | 47 |
| REGION VII | 0 | 3 | 0 | 36 | 19 | 0 | 58 |
| REGION VIII | 2 | 4 | 0 | 17 | 3 | 0 | 26 |
| REGION X | 0 | 2 | 0 | 18 | 13 | 0 | 33 |
| REGION XI | 1 | 2 | 0 | 19 | 12 | 0 | 34 |
| REGION XII | 0 | 2 | 0 | 12 | 9 | 0 | 23 |

## Method and limitations

Nominatim searches used one thread and a minimum 1.1-second interval between request starts, with User-Agent RenalCareMatters-DialysisGeocoding/1.0 (admin@renalcarematters.com). Every response, including empty/error responses, is cached by request URL in geocoding_cache. Cached requests are never repeated on restart. Facility names and healthcare types were screened; address searches required address/street-level results and a matching road or building name. Points were checked against the PSGC municipality polygon associated with the supplied fallback code, including after six-decimal rounding. Municipality centroids are geometric polygon centroids; distances are great-circle distances.

Boundaries: https://github.com/faeldon/philippines-json-maps, release v1.1.1, PSGC 2026-3q, geojson-hires.zip, provdists (10% vertex retention; archive SHA-256 verified against release SHA256SUMS). These are generalized boundaries, not survey boundaries, and cannot guarantee 100 m accuracy near borders. Offline barangay/district/municipality points represent areas, not verified clinic positions. Street results may represent a whole road rather than a street number. The supplied fallback was retained where no strictly finer accepted result was found. Manila district precision is documented in row notes.

OpenStreetMap contributors, ODbL: https://www.openstreetmap.org/copyright . Nominatim policy: https://operations.osmfoundation.org/policies/nominatim/ . Boundary files and raw search responses are retained locally for audit.

Clinics with another point within 50 m: 238. Other clinic IDs are listed in each row note.

## Unmatched rows

None.

## Validation rejections

6 rejected candidates.

- No. 285: (15.3350216, 120.5900345), query/source: M.H. DEL PILAR ST. SAN NICOLAS, TARLAC, Philippines; outside municipality polygon. M. H. del Pilar Street, San Nicolas, Santo Rosario, Aranguren, Capas, Tarlac, Central Luzon, 2315, Philippines
- No. 340: (14.5821899, 121.0872073), query/source: PRIME DIALYSIS CENTER INC., MANILA, CITY OF MANILA, Philippines; outside municipality polygon. Prime Dialysis Center Inc., Garnet Street Extension, Dona Juana Subdivision, Rosario, Pasig Second District, Pasig, Eastern Manila District, Metro Manila, 1609, Philippines
- No. 377: (14.6207083, 121.1032412), query/source: EASTERN MARIKINA DIALYSIS CENTER, MARIKINA CITY, Philippines; outside municipality polygon. Eastern Marikina Dialysis Center, Pangustura Street, Midtown Subdivision, San Roque, District I, Cainta, Eastern Manila District, Metro Manila, 1900, Philippines
- No. 421: (14.6373512, 120.9930711), query/source: ACCUTEQS DIAGNOSTICS, QUEZON CITY, Philippines; outside municipality polygon. Accuteqs Diagnostics, Andres Bonifacio Avenue, N.S. Amoranto, La Loma, 1st District, Quezon City, Eastern Manila District, Metro Manila, 1114, Philippines
- No. 938: (6.7379017, 125.3643322), query/source: FRESENIUS KIDNEY CARE, DAVAO CITY, Philippines; outside municipality polygon. Fresenius Kidney Care Dialysis Center, Doña Aurora Street, Tangigue, Tienda Aplaya, Dawis, Digos, Davao del Sur, Davao Region, 8002, Philippines
- No. 939: (6.7379017, 125.3643322), query/source: FRESENIUS KIDNEY CARE, DAVAO CITY, Philippines; outside municipality polygon. Fresenius Kidney Care Dialysis Center, Doña Aurora Street, Tangigue, Tienda Aplaya, Dawis, Digos, Davao del Sur, Davao Region, 8002, Philippines

## Random spot-check sample

Seed 20261202; facility and street matches only.

- No. 189: **PRO RENAL SPECIALIST DIALYSIS CENTER CORPORATION** (street; 14.956678, 120.904695) — F. Rustia Street, Tibag, Baliwag, Bulacan, Central Luzon, 3006, Philippines; query: F. RUSTIA STREET, TIBAG, BALIUAG, BULACAN, Philippines
- No. 521: **NEPHROLOGY CENTER OF PASIG CITY, INC.** (street; 14.624932, 121.128141) — Marcos Highway, Maries Village II Phase 1, Mayamot, Antipolo, Rizal, Calabarzon, 1870, Philippines; query: #45 MARCOS HIGHWAY, BRGY. MAYAMOT, ANTIPOLO, PROVINCE OF RIZAL, Philippines
- No. 338: **PASSION HEALTHCARE PHILS INC.** (street; 14.601077, 120.974316) — Insular Street, Binondo, Third District, Manila, Capital District, Metro Manila, 1006, Philippines; query: 627 INSULAR ST., BINONDO, MANILA, CITY OF MANILA, Philippines
- No. 6: **GLOBAL MULTISPECIALTY DIAGNOSTIC CENTER CORP.** (street; 16.414184, 120.598761) — Lower General Luna Road, Lower General Luna, District 10, Central Business District, Baguio, Cordillera Administrative Region, 2600, Philippines; query: NO. 101 LOWER GENERAL LUNA ROAD, BAGUIO CITY, Philippines
- No. 735: **RINCONADA DIALYSIS CENTER CORP.** (street; 13.400244, 123.343851) — Nabua-Balatan Road, San Esteban, Santo Domingo, Nabua, Camarines Sur, Bicol Region, 4434, Philippines; query: 365 NABUA-BALATAN ROAD, SANTO DOMINGO, NABUA, CAMARINES SUR, Philippines
- No. 885: **ZAMBOANGA DIALYSIS CENTER (BRENT)** (street; 6.908056, 122.066313) — R.T. Lim Boulevard, Armor Village, Baliwasan, Campo Islam, Zamboanga City, Zamboanga Peninsula, 7000, Philippines; query: R.T. LIM BOULEVARD, BRGY. SAN JOSE CAWA- CAWA, ZAMBOANGA CITY, Philippines
- No. 139: **JFD DIALYSIS CENTER** (facility; 14.790757, 120.534893) — JFD Dialysis Center, Main Road, Petronila Village, Apollo, Maria Fe, Orani, Bataan, Central Luzon, 2112, Philippines; query: JFD DIALYSIS CENTER, ORANI, BATAAN, Philippines
- No. 929: **TOTALCARE DIALYSIS CENTER** (street; 8.818614, 125.107867) — F. Dugenio Street, Barangay 22-A, Poblacion, Kahulogan, Gingoog, Misamis Oriental, Northern Mindanao, 9014, Philippines; query: F. DUGENIO ST., BRGY. 22-A, GINGOOG CITY, MISAMIS ORIENTAL, Philippines
- No. 462: **NEPHROLAB PLUS CORP.** (street; 14.668140, 121.034074) — Congressional Avenue, Congressional Subdivision, Bahay Toro, Project 8, 1st District, Quezon City, Eastern Manila District, Metro Manila, 1106, Philippines; query: CONGRESSIONAL AVE., BAHAY TORO, QUEZON CITY, Philippines
- No. 281: **CONCEPCION DIALYSIS CENTER** (facility; 15.326816, 120.655396) — Concepcion Dialysis Center, Plaridel Street, San Jose, Minane, Concepcion, Tarlac, Central Luzon, 2316, Philippines; query: CONCEPCION DIALYSIS CENTER, CONCEPCION, TARLAC, Philippines
- No. 493: **TAGUIG CITY DIALYSIS CENTER** (street; 14.515364, 121.054566) — Ipil-ipil Street, Engineer's Hills, North Signal Village, Signal Village, Taguig District 2, Taguig, Southern Manila District, Metro Manila, 1633, Philippines; query: IPIL-IPIL ST., NORTH SIGNAL, TAGUIG, TAGUIG CITY, Philippines
- No. 336: **NEPHROLOGY CENTER OF MANILA, INC.** (street; 14.571466, 120.990956) — Taft Avenue, Barangay 692, Malate, Fifth District, Manila, Capital District, Metro Manila, 1004, Philippines; query: 1963 TAFT AVENUE, MALATE, MANILA, CITY OF MANILA, Philippines
- No. 450: **LIFEBRIDGE DIALYSIS CENTER** (street; 14.673372, 121.057791) — Congressional Avenue Extension, Pasong Tamo, 6th District, Quezon City, Eastern Manila District, Metro Manila, 1107, Philippines; query: 77 CONGRESSIONAL AVE. EXT., PASONG TAMO, QUEZON CITY, Philippines
- No. 496: **HEALTHWAY QUALIMED HOSPITAL SAN JOSE DEL MONTE** (street; 14.708186, 120.956851) — G. Lazaro Street, Dalandanan, 1st District, Valenzuela, Northern Manila District, Metro Manila, 1444, Philippines; query: G. LAZARO, DALANDANAN, VALENZUELA CITY, Philippines
- No. 33: **HEMOTEK RENAL CENTER, INC.** (street; 17.192211, 120.446568) — 25 de Marso Street, San Antonio, Candon, Ilocos Sur, Ilocos Region, 2710, Philippines; query: 25 DE MARSO ST., SAN ANTONIO, CANDON, ILOCOS SUR, Philippines
- No. 882: **ONE NEPHRO** (street; 6.907193, 122.079141) — Governor Lim Avenue, Zone IV, Santa Catalina, Zamboanga City, Zamboanga Peninsula, 7000, Philippines; query: GOVERNOR LIM AVENUE, ZONE IV, ZAMBOANGA CITY, Philippines
- No. 362: **CB MEDICAL SERVICE CENTER CORPORATION** (street; 14.659951, 120.951724) — General Luna Street, San Agustin, Malabon, Northern Manila District, Metro Manila, 1458, Philippines; query: #57 GENERAL LUNA ST., SAN AGUSTIN, MALABON, MALABON CITY, Philippines
- No. 588: **NEPHROZONE HEALTH CARE CENTER INC** (street; 14.117917, 120.961139) — Aguinaldo Highway, Purok 157, San Jose, Tolentino West, Tagaytay, Cavite, Calabarzon, 4120, Philippines; query: EMILIO AGUINALDO HIGHWAY EAST SILANG JUNCTION, TAGAYTAY CITY, CAVITE, Philippines
- No. 157: **EMMANUEL HOSPITAL DIALYSIS CENTER** (facility; 15.135058, 120.964844) — Emmanuel Hospital Dialysis Center, Cagayan Valley Road, Guillerma Subdivision, Poblacion, San Vicente, San Miguel, Bulacan, Central Luzon, 3011, Philippines; query: EMMANUEL HOSPITAL DIALYSIS CENTER, SAN MIGUEL, BULACAN, Philippines
- No. 89: **CAUAYAN CITY RENAL CARE SERVICES, INC.** (street; 16.938070, 121.773962) — Rizal Avenue, District II, Poblacion, Cauayan, Isabela, Cagayan Valley, 3305, Philippines; query: # 25 RIZAL AVENUE, DISTRICT II, CAUAYAN, ISABELA, Philippines

## Request errors

None.

## Cache audit

Unique cached Nominatim responses: 2297. Municipality polygon files: 88. All processing and outputs stayed within this folder. No paid APIs were used.

## Final integrity checks

- 1,012 unique input rows preserved in original order, with every original column value unchanged.
- 1,012 GeoJSON features; properties and coordinates agree with the CSV.
- All saved coordinates have six decimal places in the CSV and pass municipality containment after rounding.
- 159 rows improved over the supplied fallback; retained fallback coordinates agree exactly with the supplied file.
- 238 clinics participate in 260 distinct pairs within 50 m; flags were independently checked using spherical unit-vector distances.
- The report includes 20 reproducibly selected facility/street matches (seed 20261202).
- 2,297 unique cached search responses, no cached request errors. Recorded monotonic request starts were checked within each process run; remaining earlier requests used the same serialized 1.1-second limiter.
- Final acceptance also requires a matching road or building name for street searches. Six provisional street matches were discarded by this check.

The 208 municipality-labelled rows include retained Manila district baselines, whose finer administrative label is recorded in their notes. Area-level points must not be interpreted as clinic locations accurate to 100 m.
