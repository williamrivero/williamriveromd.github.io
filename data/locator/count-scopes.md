# Count scopes — December 3, 2026

Counts below come from the committed source extracts and generated JSON, not
from viewport results. Hero totals are national-list totals where the source
is nationwide; assistance is explicitly partial coverage, not a national total.
Show counts should say **“in this view”** and count unique displayed cards with
that service. Service counts cannot be added to obtain unique places.

| Type | Source records | Generated service records / identities |
| --- | ---: | --- |
| HD | 1,012 `fdc_geocoded_v2.csv` rows | 1,012 clinic IDs |
| PD | 58 facility rows with PD in `zben_geocoded.csv` | 58 contracted facility IDs |
| Transplant | 30 facility rows with any `kt*` package | 30 contracted facility IDs |
| YAKAP | 4,138 official numbered entries | 4,138 IDs and distinct name/address/city/province/region identities |
| GAMOT | 3,483 official numbered entries | 3,483 IDs; 3,482 distinct name/address/city/province/region identities |
| Assistance | 43 national-office input records + 10 local pilot offices | 32 national records accepted (25 standalone pins + 7 hospital badges), 11 excluded for no acceptable geocode; 10 local identities (1 pin, 9 lookup-only) |

The Z Benefits raw package extract (`zben_rows.csv`) has 106 package rows,
consolidated to 72 facilities in `zben_geocoded.csv`. Sixteen facilities offer
both PD and transplant: 58 + 30 − 16 = 72. Ten of those 72 have an explicit HD
link (`f`), so merging those links yields 1,074 core places before other
name/city merges. PD includes contracted facilities, not an inferred count of
all PD providers. HD covers listed freestanding clinics, not all hospital units.

GAMOT numbered rows 3248/3249 are identical and deliberately retained, with
an occurrence suffix in the second ID. Repeated name/city keys are ambiguous
across branches: 3,070 literal lowercase name/city pairs in GAMOT versus 3,483
rows, and 4,111 in YAKAP versus 4,138. These are candidate keys, not verified
unique-facility totals. Never collapse them solely to advertise a smaller count.

The runtime `mergeServices()` matches `ukey` (normalized name without trailing
legal suffixes, plus city), explicit HD/Z links, and avoids automatic merging
for `ukey_ambiguous` records. Different addresses block ordinary optional
merges; same-place services share one card/pin and retain service badges.
Counts after merging depend on activated datasets and this runtime policy;
source rows remain intact. Seven national Malasakit records decorate existing
hospital pins; they are not seven new map pins. National accepted records are
3 DSWD + 1 PCSO + 28 Malasakit. Local lookup rows cover 63 LGUs but represent
only 10 offices; empty LGU rows are not facilities. Assistance coverage is NCR
(partial), Benguet PCSO, plus the NCR/Pampanga/Bulacan local pilot. Do not call
42 accepted assistance records “42 mapped offices” (only 26 standalone pins,
7 hospital badges and 9 lookup-only records).

Inputs: `kidney-care/data/fdc.*.json`, each optional type's unfingerprinted
full JSON, national `financial-assistance/manifest.json`, its referenced shards,
`tools/locator/financial-assistance/{records,excluded}.json`, and the CSVs above.

## Round 6 PhilHealth facility links

The workbook contributes **9,718 program records** (YAKAP 4,138; GAMOT 3,483;
TB-DOTS 2,097), linked to **8,782 Centers rows**, including **875 multi-badge
facilities**. These Centers rows are normalized official name/address groups,
not a certified count of physical facilities. All 2,660 unresolved duplicate
audit pairs remain separate. Per-type source records are never removed during
linking, including repeats within a program.

For these three programs, the workbook `facility_id` now takes precedence over
name/city `ukey`: a compact record carries `facility_id`, `types` and
`record_ids` at row 10; full/details use the same named fields. Deduplicate
visible map cards/pins by this ID across activated types; preserve per-type
record IDs for contacts and accreditation. Other service linking retains its
existing explicit HD/Z rules. Do not merge possible duplicates by proximity,
name or a shared third-party listing.

`services.<type>.records`, `.by_region` and `.by_activation_region` count
program records. `.unique_facilities` counts Centers IDs represented in that
program. `philhealth.records`, `.unique_facilities` and
`.multi_badge_facilities` are combined totals for these three programs only.
The UI About fold must explain this scope; these totals exclude HD, PD,
transplant and assistance. See `tools/locator/ROUND6-DATA.md`.
