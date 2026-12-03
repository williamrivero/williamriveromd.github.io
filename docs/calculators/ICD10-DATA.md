# ICD-10 source data and reproducible build

`tools/calculators/build_icd10.py` builds both lookup references from the retained, unchanged official downloads in `data/icd10/source/`. Requires Python with `openpyxl` for read-only extraction. No workbook is modified.

- PhilHealth: https://www.philhealth.gov.ph/partners/providers/pdf/AnnexC-ClinicalCodeAnnexes.xlsx — official PHL-DRG manual Annex C, sheet A1. Downloaded December 2, 2026; workbook modified May 19, 2026. All 14,418 populated rows are retained under 14,376 unique code/title entries. Duplicate rows reflect distinct assignments; none are discarded. `data/icd10/philhealth-source-rows.json` retains the flattened extraction and source row numbers. A1's MDC name and number cells are identified by their values because its MDC/MDC Description column headers are reversed. Age/sex fields and principal-diagnosis status are displayed, not interpreted as patient eligibility.
- WHO: https://icdcdn.who.int/icd10/index.html — 2019 English metadata plus COVID-expanded ClaML, identifier `icd10_20210322`. All 12,221 metadata entries and 11,243 explicit ClaML categories are covered (12,301 tabular entries after union). All 12,301 published tabular entries are indexed across all 22 chapters. ClaML modifier-class definitions, applicability and exclusions remain in the source notes; unverified code combinations are not synthesized. Source exclusions, inclusions, instructions, hierarchy, dagger/asterisk usage, and optional modifier definitions are retained. Category headings, reserved entries and supplementary subdivisions are labeled.

The references are separate. N18.0 appears in the Philippine source but not the WHO release; US ICD-10-CM codes are not substituted. Preferred code titles are unchanged. Search-only normalization supports American spellings, abbreviations, kidney/renal wording, code decimals, and stage digits. WHO inclusion phrases (including inherited context) are indexed in the Philippine reference only when both the code and preferred title agree exactly (case-insensitive); that context is labeled as WHO 2019 text and does not replace Philippine instructions. For example, “anemia of CKD” retrieves D63.8, with WHO's ≥ stage 3 inclusion visible and the Philippine source's principal-diagnosis restriction shown. These remain candidates for coding review, not diagnoses assigned by the software.

WHO attribution: International Statistical Classification of Diseases and Related Health Problems, Tenth Revision, World Health Organization (2019, COVID-expanded release). Source classification wording is retained. CC BY-ND 3.0 IGO: https://creativecommons.org/licenses/by-nd/3.0/igo/. Definitive version: https://icd.who.int/browse10/2019/en. No WHO or PhilHealth endorsement is implied.

Build:

```sh
python3 tools/calculators/build_icd10.py
python3 tools/calculators/build_calc_search_index.py
python3 build_calc_app.py
python3 tools/updates/build_updates.py
```

Checks:

```sh
python3 tools/calculators/build_icd10.py --check
python3 tests/icd10-data.py
python3 tests/icd10-browser.py --base http://127.0.0.1:8765 --out /tmp/icd10-browser
python3 build_calc_app.py --check
```

The browser check requires Playwright Chromium and WebKit. It covers lazy loading, chapter filters, both editions, code/dotless queries, CKD stages, anemia-of-CKD, source notes, modifier subdivisions, duplicate source rows, principal status, batch matching and empty results, at phone/tablet/desktop widths.

`assets/icd10-provenance.json` records source hashes and coverage. Fingerprinted data, widget JS/CSS and all dependencies are included in Calculo's offline manifest. Keep the source JS/CSS editable; the builder owns hashed copies and the two host pages' references. Do not hand-edit generated JSON. Future source upgrades must reconcile changed titles/codes and rerun the source tests rather than silently replacing the version.
