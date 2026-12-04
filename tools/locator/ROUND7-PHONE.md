# Round 7 phone API

`normalizePhone(rawPhone, city, province)` returns
`{display, tel, original, added, local, displayText}`. `tel` contains E.164
`+63…` digits without spaces or the `tel:` prefix, and never an extension.
`added` means a missing landline area code was inferred; it is false for
normalized mobiles and already-coded landlines. A valid tel can accompany either
value of `added`. `original` retains the complete input string.

```js
normalizePhone('8807-3891', 'San Juan', 'Metro Manila')
// {display:'+63 2 8807 3891', tel:'+63288073891',
//  original:'8807-3891', added:true, local:'',
//  displayText:'+63 2 8807 3891'}
normalizePhone('trunkline 8123-4567 loc. 210/211', 'San Juan', 'NCR')
// display: '+63 2 8123 4567'
// displayText: '+63 2 8123 4567 · locals 210, 211'
// tel: '+63281234567', local: 'locals 210, 211'
```

Use `displayText` for the complete visible label, or show `display` as the
link with `local` beside it as plain text. `display` itself contains only the
main number. Mobiles accept 09xx, 9xx, +639xx, and 639xx, all displayed as
`+63 917 123 4567`. Landlines display as `+63 2 8123 4567` or
`+63 44 791 1234`. Already-+63 numbers use the same spacing. Published area
codes take precedence over geography. Incompatible lengths and unresolved
multi-code locations retain the published main number without inventing +63.

Locals accept loc, loc., local, locals, ext, ext., extension, and x, with
case-insensitive matching, optional colon, and slash/comma lists. `trunkline`
is recognized, including attached x/loc markers and parenthesized locals. Unrecognized extension tails remain visible verbatim and never
enter tel. Full numbers separated by slash, semicolon, or comma remain separate;
short numeric tokens after a local marker attach to that local list. Short
numbers without a marker are not guessed to be extensions. Ranges and service
numbers are preserved, not expanded or repaired.

For combined fields, the result also has `numbers`, an array of the per-number
objects above. Its aggregate `tel` is null: render each number's own tel and
`displayText`, so no number or local is discarded. Aggregate `displayText` joins
those labels with semicolons. `splitPhoneNumbers(raw)` exposes the same safe
splitter. Never split a raw field on slash/comma before calling these helpers.

CommonJS: `require('./phone-normalize.cjs')`. Browser: load only the new
`assets/locator-phone.js`, then use `LocatorPhone` or global `normalizePhone`.
Both files are identical; no runtime fetch/dependency is needed. Existing UI
files and the prototype were not modified under this task's file restrictions;
the San Juan example above is the integration contract for its UI owner.

`data/locator/ph-area-codes.json` has PSGC-keyed `records` with the required
fields, plus generated runtime name/PSGC indexes. Municipality lookup wins;
province fallback applies only to a single-code province. Cavite and Laguna
require a municipality. All 82 provinces, HUCs/ICCs, and 1,642 municipalities/
cities are represented. Abbreviations/diacritics and explicit source groupings
are supported without conflating Quezon Province/Quezon City or Isabela
Province/Isabela City. Unknown locations and incompatible subscriber lengths
remain unresolved. Administrative inheritance and source-access limitations
are documented in `SOURCES.md` and `r7-area-code-report.md`.

The Python twin uses the same contract. `enrich(record)` preserves published
phone/public_phone/telephone/t fields and emits `phone_overrides` with
`original`, `phone_display`, `phone_tel`, `phone_local`, and
`phone_display_text` for resolvable entries. Builders were not run.

After reference edits, refresh both embedded helpers:

```sh
python3 tools/locator/build_phone_lookup.py
NODE_PATH=/tmp/locator-perf/node_modules node tools/locator/test_phone_normalize.cjs
python3 tools/locator/report_phone_normalize.py
```

The phone tests verify parser variants, list boundaries, international display,
province/city ambiguity, schema coverage, and JS/Python parity. The audit reads
only active manifests and writes review artifacts under `tools/locator/`; it
never runs `build_locator.py`, changes site payloads, or refreshes fingerprints.
Five real local examples and per-type counts are in `r7-local-examples.md`.
The CSV is `reference/ph-area-codes.csv`. The requested Downloads copies could
not be written because this session permits only worktree and temporary writes.
