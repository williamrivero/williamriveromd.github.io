# Round 7 area-code report

Audit date: December 3, 2026. Current manifest-selected payloads in `kidney-care/data/*`; no build or site payload mutation. Counts are published number occurrences, not unique subscriptions. Historical orphan detail shards are excluded. Published phone fields take precedence over rendered `t` pairs.

| Type | Numbers | Landline codes added | Mobiles normalized | Already-+63 respaced | Resolved | Unresolved | With locals |
|---|---:|---:|---:|---:|---:|---:|---:|
| yakap | 4796 | 399 | 3139 | 8 | 4626 | 170 | 66 |
| gamot | 4249 | 170 | 3119 | 4 | 4117 | 132 | 30 |
| tbdots | 2562 | 363 | 1614 | 0 | 2441 | 121 | 61 |
| hospitals | 1586 | 24 | 10 | 1013 | 1374 | 212 | 19 |
| laboratories | 1930 | 339 | 31 | 681 | 1579 | 351 | 33 |
| blood | 73 | 3 | 1 | 34 | 55 | 18 | 0 |
| ambulance | 63 | 6 | 0 | 30 | 59 | 4 | 0 |
| assist-local | 7 | 4 | 0 | 0 | 7 | 0 | 2 |
| financial-assistance | 4 | 0 | 1 | 0 | 3 | 1 | 0 |
| HD/PD | 1540 | 74 | 903 | 51 | 1449 | 91 | 10 |
| transplant/PD Z | 24 | 9 | 0 | 0 | 22 | 2 | 0 |
| Total | 16834 | 1391 | 8818 | 1821 | 15732 | 1102 | 221 |

Already-+63 is an overlapping subset of resolved numbers (including mobiles); other resolved numbers are published domestic or country-coded landlines. “Codes added” counts inference only, not respacing existing codes. Locals are counted even where the main number cannot resolve.

## Unresolved reasons by type

- yakap: malformed, unsupported, short service number, or incomplete published number: 139; subscriber length incompatible with resolved area code: 31.
- gamot: malformed, unsupported, short service number, or incomplete published number: 117; subscriber length incompatible with resolved area code: 15.
- tbdots: subscriber length incompatible with resolved area code: 26; malformed, unsupported, short service number, or incomplete published number: 95.
- hospitals: malformed, unsupported, short service number, or incomplete published number: 207; subscriber length incompatible with resolved area code: 5.
- laboratories: malformed, unsupported, short service number, or incomplete published number: 281; subscriber length incompatible with resolved area code: 70.
- blood: malformed, unsupported, short service number, or incomplete published number: 14; subscriber length incompatible with resolved area code: 4.
- ambulance: malformed, unsupported, short service number, or incomplete published number: 4.
- assist-local: none.
- financial-assistance: unknown or ambiguous geography: 1.
- HD/PD: malformed, unsupported, short service number, or incomplete published number: 66; subscriber length incompatible with resolved area code: 25.
- transplant/PD Z: malformed, unsupported, short service number, or incomplete published number: 1; subscriber length incompatible with resolved area code: 1.

## Geographic validation

Reference: 82 province units, 1,642 city/municipality rows, HUCs/ICCs included by their own PSGC keys, plus the Special Geographic Area. Municipality PSGC/name lookup precedes province fallback. Cavite and Laguna require a known municipality; their province-level area_code is null. All reference municipalities have one default code, but carrier exchanges can cross geographic boundaries; explicit published codes take precedence.

Every nonempty source province/municipality pair resolves. The following records publish neither location field and cannot supply an inferred code:

| Province | Municipality | Records |
|---|---|---:|
| (missing) | (missing) | 25 |

## Source conflicts and decisions

- Rizal: the former table held unknown towns. NTC MC 4-6-98 explicitly covers the province under code 2; all Rizal municipalities now default to 02. No invented split.
- Bacoor: the 1996 NTC allocation and 2018 BSP directory say Cavite 046; the later NTC 2019 advisory reproduced in the Globe Business brief includes Bacoor in 02. Use the newer 02 allocation for compatible eight-digit local numbers. Explicit 046 seven-digit published numbers remain 046; incompatible bare seven-digit Bacoor numbers stay unresolved.
- Meycauayan: the BSP 2018 directory says 02; NTC’s Bulacan allocation is 044 and the current provincial government publishes +63(44) for Meycauayan. Correct the former 02 override to 044. Do not convert an eight-digit bare number to 044.
- Obando: an older PLDT manual lists 02; NTC’s province allocation is 044. Use 044; explicit 02 contacts remain authoritative.
- Davao de Oro: secondary pages disagree between 084 and 087. Use its parent Davao del Norte NTC allocation 084, corroborated by the provincial judiciary contact in Nabunturan. This is administrative inheritance, not a claim that every operator was individually surveyed.
- New provinces (Zamboanga Sibugay, Dinagat Islands, Davao Occidental, Maguindanao del Norte/Sur) inherit their parent NTC allocation, respectively 062, 086, 082, 064. The SGA inherits Cotabato 064. These inherited mappings are labeled in the JSON basis field.
- PSGC: the PSA download/API is access-restricted in this session. Identifiers and names come from a pinned 2026-Q2 transcription of PSA data; it supplies geography only, never area codes. This is not claimed as a direct fresh PSA verification.
- NTC, PLDT, Globe, and Converge searches were performed. Converge did not yield a complete official allocation list. The Globe-authored migration PDF, hosted by a customer, reproduces the NTC advisory; its hosting limitation is disclosed. No Google Maps data was obtained or used.

## Artifacts and scope

`r7-local-examples.md` contains five actual contacts. `reports/r7-phone-normalized.json` contains every derived value and unresolved reason list for review; source payloads remain unchanged. The Python build helper now emits international display, main-number tel, local, and display text for downstream builds. UI integration requires the existing UI owner to use displayText and per-number results. No existing UI files were edited.

The requested Downloads destinations are outside this session’s writable roots. Reports and the readable CSV are staged at `tools/locator/r7-area-code-report.md`, `tools/locator/r7-local-examples.md`, and `tools/locator/reference/ph-area-codes.csv`; they were not copied into Downloads.

## Validation

All 22 `tools/locator/test_*.cjs` files passed with `NODE_PATH=/tmp/locator-perf/node_modules`. The phone test separately passed 99 cases, JS/Python parity, and name resolution for every reference municipality. `git diff --check` passed.
