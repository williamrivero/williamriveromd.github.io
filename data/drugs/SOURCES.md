# Drug database: official Philippine sources for `pnf.json` and `prices.json`

Built by `tools/drugdb/build_pnf.py` and `tools/drugdb/build_prices.py`. Both resolve names to the
contract slugs through `tools/drugdb/pnf_price_slugs.py`, which reuses `ingredients_of` / `slug_of` from
`tools/drugdb/build_registry.py`. When a government list spells a generic differently from the PH FDA
registry (salts, synonyms, typos), the record is copied under every matching `generics.json` slug and the
copy carries `"same_as": "<primary slug>"`.

Source documents are downloaded by `.github/workflows/drugdb-fetch-pnf-prices.yml` (manual dispatch).
The list of URLs is `tools/drugdb/sources/pnf_price_urls.txt`. The workflow commits the PDFs, their
`pdftotext -layout` text and a fetch log (`tools/drugdb/sources/fetch-log.tsv`, with HTTP status and
UTC retrieval time) to `tools/drugdb/sources/raw/`. The documents below were retrieved on
**November 16, 2026**.

No MIMS, Mercury Drug, Watsons, Southstar or other drugstore data is used. Their terms forbid scraping.
Pages may link out to them only.

## `pnf.json`: Philippine National Formulary (PNF) and PhilHealth GAMOT

| Source | Edition / as-of date | URL | How it is used |
|---|---|---|---|
| DOH PNF Essential Medicines List (EML), Volume I, 8th edition (2019) | As of November 2, 2022 | https://www.philhealth.gov.ph/partners/providers/pdf/PNF-EML_11022022.pdf | Main list. Parsed from the PDF text layer (two-column layout). PNF codes are turned into `restriction_notes`: (1) specialist expertise or equipment, (2) limited indications, (A1)/(A2) dangerous drugs or controlled chemicals, (B) bioequivalence list. Reserve antimicrobials and program-only notes ("For use by the National Tuberculosis Control Program …") are kept too. |
| PhilHealth Advisory PA2024-0026 | Additions as of April 25, 2024 | https://www.philhealth.gov.ph/advisories/2024/PA2024-0026.pdf | Medicines added in 2022–2024 (DOH-DC 2022-0593, 2023-0059/0060/0061/0169/0282, 2024-0051). |
| PhilHealth Advisory PA2025-0013 | Additions as of January 27, 2025 | https://www.philhealth.gov.ph/advisories/2025/PA2025-0013.pdf | Medicines added in 2024 (DOH-DC 2024-0051, 2024-0498). |
| PhilHealth Advisory PA2025-0060 | ePNF additions as of September 19, 2025 | https://www.philhealth.gov.ph/advisories/2025/PA2025-0060_v1.pdf | Medicines added in 2025 (DOH-DC 2025-0094, 2025-0341). The annex is a scanned image; it was transcribed visually. |
| PhilHealth Circular PC2025-0013, Annex A.i (GAMOT List) | 75 molecules; master copy stamped July 28, 2025 | https://www.philhealth.gov.ph/circulars/2025/PC2025-0013.pdf | The original GAMOT list. Sets `philhealth_gamot: true` and flags the 21 drugs also covered by PhilHealth YAKAP, formerly Konsulta (`konsulta_yakap`). |
| PhilHealth Circular PC-2026-0018, Annex A.i (GAMOT List), the **current** list | 81 molecules; master copy stamped October 13, 2026 | https://www.philhealth.gov.ph/circulars/2026/PC-2026-0018.pdf | Adds tobramycin + dexamethasone, losartan + hydrochlorothiazide, and first-line anti-TB drugs (ethambutol; isoniazid + rifampicin; isoniazid + rifampicin + pyrazinamide; isoniazid + rifampicin + pyrazinamide + ethambutol). `gamot_source` cites this circular; `gamot_listed_since` gives the date of the circular that first listed the molecule. |
| GAMOT Fixed Fee Schedule (Annex A.2 of both circulars) | 242 rows (2025) and 249 rows (2026) | both PDFs | Also sets `philhealth_gamot` for molecules priced there. |

On December 1, 2026 Dr. Rivero supplied `PNF-EML_11022022.pdf` from his Downloads folder; it is byte-identical
(SHA-256 `92d13995…6309`) to `tools/drugdb/sources/raw/PNF-EML_11022022.pdf` already used above, so `pnf.json` was
not rebuilt.

The hand transcriptions live in `tools/drugdb/sources/pnf_additions.json`, `gamot_list.json` and
`gamot_fixed_fee_pc2025-0013.tsv` / `gamot_fixed_fee_pc2026-0018_additions.tsv`. Each one names its source document.
The PhilHealth PDFs are scans with a poor text layer, so prices were read from the page images (fees are always
whole centavos, e.g. ₱1.75), not from the OCR text.

`philhealth_gamot` is `true` for generics on the GAMOT list and `false` for PNF generics that are not on it. The value is `null` only if a
record exists for some other reason. Generics absent from `pnf.json` were not found in these documents. That
does **not** prove they are absent from the live ePNF.

Also downloaded and checked, but they contain no medicine list or price data: PC2026-0002 (GAMOT
supplemental guidelines), PC2026-0007 (YAKAP clinical and pharmaceutical standards), PA2026-0007 (the 21
YAKAP medicines remain available; the PDF has no text layer), PA2026-0018, PA2026-0043, PA2024-0062 (2024
GAMOT fees for 13 drugs, superseded by PC2025-0013), TS_PC2025-0013 (Filipino Q&A) and DOH DC 2026-0312 (call
for clinical practice guidelines). All are in `tools/drugdb/sources/raw/`.

## `prices.json`: government price references (not retail prices)

| Source | Edition / as-of date | URL | `price_type` |
|---|---|---|---|
| DOH Drug Price Reference Index (DPRI) 2026, 14th edition (interim), the **current** edition | As of June 26, 2026 (booklet file date; prices from 2025 government procurement) | https://dpri.doh.gov.ph/ (booklet PDF `1063094572-2026-DPRI-Booklet-AsofJune26.pdf`, downloaded by Dr. Rivero from the DOH site and imported on December 1, 2026) | `dpri_range`: `price_low`–`price_high` is the lowest–highest recorded procurement price and `median_price` the median, as the booklet prints them. Under DOH DC 2026-0303 / DC 2026-0313 the range replaces the median benchmark, and procuring entities may budget up to the highest price plus 6.8% (2026–2027 inflation). One row (trastuzumab 150 mg) has its highest price based on the MWP; it carries a note. For a generic with any 2026 row, its 2021 DPRI rows are dropped; generics absent from the 2026 booklet keep their 2021 rows. |
| DOH Drug Price Reference Index (DPRI), 9th edition | 2021 (as of September 17, 2021); based on 2019–2020 government purchase orders | https://caro.doh.gov.ph/wp-content/uploads/2021/09/2021DPRI-as-of-9-17-2021.pdf (hosted by DOH CHD–Cordillera) | `dpri_range`: `price_low`–`price_high` is the lowest–highest procurement price, and `reference_price` is the 2021 DPRI ceiling (median). The highest price is usable only in GIDA areas. `dpri_reference` is a single published price with no range; `price_low` = `price_high` = reference. Footnote markers become `notes` (COBAC 2020 price, MWP-based, no inflation allowance). |
| PhilHealth GAMOT Fixed Fee Schedule (PC-2026-0018 Annex A.2, 249 preparations) | 2026 (master copy stamped October 13, 2026) | https://www.philhealth.gov.ph/circulars/2026/PC-2026-0018.pdf | `philhealth_gamot_fixed_fee`: the PhilHealth payment per unit dispensed. `price_low` = `price_high`. 242 rows were transcribed from the scanned PC2025-0013 annex (`gamot_fixed_fee_pc2025-0013.tsv`), and the 7 anti-TB rows from PC-2026-0018 (`gamot_fixed_fee_pc2026-0018_additions.tsv`). Every other fee in PC-2026-0018 was compared, in order, with its text layer and is unchanged. |

All prices are PHP and VAT-inclusive as published. `unit` is taken from the preparation wording ("per tablet",
"per vial", "per bottle"; "per unit" when none is stated).

### DPRI 2026 import (December 1, 2026)

The DPRI website returns HTTP 403 outside the Philippines, so Dr. Rivero downloaded the 2026 booklet himself.
`tools/drugdb/extract_dpri_booklet.py <booklet.pdf> tools/drugdb/sources/dpri_2026.tsv` reads the price table
(booklet pages 2–27, PDF pages 4–28; pdfplumber, text layer, no OCR) into the TSV, with these header lines:

```
# source: DOH Drug Price Reference Index (DPRI) 2026, 14th edition (interim; 2025 procurement data); https://dpri.doh.gov.ph/
# date: 2026-06-26
drugname	price_low	price_high	median_price	mwp
AMLODIPINE 5 mg tablet (as besilate / camsylate)	0.18	4.50	0.29
```

All 798 entries were extracted (the booklet states "Total Entries: 798"); each row passed lowest ≤ median ≤ highest,
and 24 rows were checked by hand against the page images (among them spironolactone 25 and 50 mg, losartan 50 and
100 mg, losartan + hydrochlorothiazide, amlodipine 5 and 10 mg, epoetin alfa (3 rows), iron sucrose, sevelamer,
calcium carbonate (3 rows), atorvastatin, enalapril, enoxaparin, apixaban, aspirin, sacubitril/valsartan and sodium
bicarbonate). All prices are per unit as printed (per tablet, vial, ampule, bottle, syringe); the booklet has no
per-box prices. 752 rows match a registry generic; the other 46 (mostly IV fluids and parenteral nutrition, vaccines,
contrast media, lipids, enteral nutrition, vitamin B1 + B6 + B12) are kept under their own slug and appear on no page;
`python3 tools/drugdb/build_prices.py --report` lists them. Empagliflozin, dapagliflozin, finerenone and calcitriol are
not in the 2026 booklet (calcitriol keeps its 2021 row). The booklet also prints a Maximum Wholesale / Retail Price
(MWP/MRP) list and DOH Central Office procurement contracts (PDF pages 29–37); neither is imported.

Then rerun `python3 tools/drugdb/build_prices.py` (it reads any `dpri_*.tsv`) and
`python3 tools/drugdb/build_drug_availability.py` (the "PH" chips in the guides now show the 2026 median, else the
2021 reference). A future edition: export to `dpri_<year>.tsv` with the same columns.

## `price-caps.json`: legal maximum retail and wholesale prices (Dec 13 2026)

The DPRI 2026 booklet (PDF pages 29-30) prints the "List of Medicines under Maximum Wholesale Price (MWP) and Maximum
Retail Price (MRP)": 46 preparations, including tacrolimus prolonged-release, sirolimus, mycophenolic acid,
azathioprine, ciclosporin oral solution and sevelamer 800 mg tablets. `tools/drugdb/build_price_caps.py --extract
<booklet.pdf>` writes `tools/drugdb/sources/mrp_2026.tsv`; `python3 tools/drugdb/build_price_caps.py` matches it to
generics (30 generics; basiliximab and naloxone + oxycodone have no page) and writes `data/drugs/price-caps.json`.
`generate_drug_pages.py` shows a "Price-capped" box (`price_cap_html`) in the pricing section with the MRP and MWP
per listed preparation; other strengths and forms are not covered. Booklet copy on Dr. Rivero's Mac:
`~/Downloads/Research and References/Drug References/Resources/2026-DOH-Drug-Price-Reference-Index.pdf`.

## `prices-retail-ranges.json`: online drugstore listing ranges (Dec 15 2026)

Regular listing prices per tablet or capsule from three online drugstores whose robots.txt and terms do not bar
automated collection (checked Dec 15 2026): Southstar Drug (Shopify catalog), TGP (online price, no store selected)
and MedExpress (one branch). Watsons, Healthy Options, Generika and Rose Pharmacy terms bar it, so they are not used.
Listings were matched to generics by ingredient (combination products never matched as a single drug), grouped by
strength and form, and per-unit prices computed from the stated pack count. Published: oral tablets and capsules only;
promo bundles, per-unit prices under PHP 0.50, listings more than 8x from their group median, and groups of one or two
listings more than 10x apart are left out (pack size unclear). Injectables, topicals, liquids and inhalers are held
out. `generate_drug_pages.py` shows the "Retail listing range" box (`retail_range_html`) after the price-cap box:
low-high, median at 3+ listings, listings and pharmacies, "1 pharmacy" chip, date checked. Not a legal price.
Working files (matcher, combined table, workbook): project files `southstar-prices/`.

## Documents that need a Philippine connection

| What | URL | Status from GitHub Actions / sandbox |
|---|---|---|
| Live electronic PNF (ePNF), the authoritative current list, including additions after September 19, 2025 | https://pnf.doh.gov.ph/ | DNS does not resolve outside the Philippines |
| DPRI 2026 (14th edition) price table (imported from the booklet Dr. Rivero downloaded, December 1, 2026; the site itself is still blocked from here) | https://dpri.doh.gov.ph/ (search: https://dpri.doh.gov.ph/index.php?page=search) | HTTP 403 |
| DOH Pharmaceutical Division DPRI pages and issuances | https://pharma.doh.gov.ph/dpri/ and https://pharma.doh.gov.ph/drug-price-reference-index/ | Connection fails |
| Possible PNF additions since September 2025. The HTA Council issued 2026 recommendations with Secretary of Health decisions (for example ezetimibe, erlotinib/gefitinib/afatinib, and pneumococcal vaccines for adults 60 and older); these decisions have not been checked here | https://hta.dost.gov.ph/issuances/ and the PhilHealth 2026 advisories list https://www.philhealth.gov.ph/advisories/2026/archives.php | No 2026 PhilHealth PNF advisory existed as of the retrieval date. Check the ePNF. |

## Updating

1. Add or replace URLs in `tools/drugdb/sources/pnf_price_urls.txt`, then dispatch the
   `drugdb-fetch-pnf-prices` workflow. It commits to `tools/drugdb/sources/raw/`.
2. When a new PhilHealth PNF advisory or GAMOT circular appears, add its rows to `pnf_additions.json`,
   `gamot_list.json` or the fixed-fee TSV (keep the `source` and dates).
3. Run `python3 tools/drugdb/build_pnf.py --report` and `python3 tools/drugdb/build_prices.py --report`.
   `--report` lists the names that did not match a registry generic. Add spelling fixes to
   `tools/drugdb/pnf_price_slugs.py` (`NAME_FIXES`, `WORD_FIXES`).

# `controlled.json`: Philippine dangerous drugs (S2) and controlled precursors

Built by `tools/drugdb/build_controlled.py` from the hand-curated `tools/drugdb/sources/ddb_schedules.tsv`
(one row per scheduled substance with medical use; every row names the issuances that schedule it). Generics
not in `controlled.json` follow their FDA Philippines registration classification (`dispensing`: Rx / OTC / HR,
normalized by `build_registry.py`). The documents were downloaded by `.github/workflows/drugdb-fetch-ddb.yml`
(URL list `tools/drugdb/sources/ddb_urls.txt`, log `tools/drugdb/sources/ddb-fetch-log.tsv`) on
**November 16, 2026** and are kept with their text (`pdftotext`, or Tesseract OCR for scans, `*.ocr.txt`) in
`tools/drugdb/sources/raw/ddb/`. Nothing was scheduled from memory.

| Source id | Issuance | Date | URL | Used for |
|---|---|---|---|---|
| `ddb-list-2026` | DDB, *Updated Lists of Scheduled Controlled Substances* (DDB-LEGAL) | as of July 20, 2026 | https://ddb.gov.ph/wp-content/uploads/2026/08/2026_7-Updated-Lists-of-controlled-substances.pdf | The master list: 1988 Convention Tables I–II (as of Dec 3, 2024), 1961 Single Convention Schedules I–IV (as of June 9, 2025), 1971 Convention Schedules I–IV (as of Dec 6, 2025), and the Philippine Schedule (DDB regulations). |
| `ra9165` | Republic Act No. 9165, Comprehensive Dangerous Drugs Act of 2002 | June 7, 2002 | https://ddb.gov.ph/wp-content/uploads/2022/01/RA-9165.pdf | Sec. 3(j) definition of dangerous drugs; Secs. 18–19 prescriptions; Sec. 93 reclassification. |
| `br1-2014` | DDB Board Regulation No. 1, s. 2014 (amends BR 3 s. 2003) | June 19, 2014 | https://ddb.gov.ph/images/Board_Regulation/2014/BD.REG1.14.pdf (mirror: WTO import-licensing site, same file) | Sec. 2(2) domestic additions = Philippine Schedule 5; Sec. 4 preparations and exemptions (4(2)(b) buprenorphine patches; 4(4)(a) oral Schedule 4 and 5 preparations on ordinary triplicate prescription; 4(5) oral ergometrine, ergotamine and norephedrine preparations and potassium permanganate solutions exempt); Sec. 6(3) S-2 license; Sec. 6(14)–(15) phenylpropanolamine ≤ 25 mg OTC; Sec. 31 prescriptions (special form, triplicate, one drug, no refill, 30/60-day supply). |
| `br3-2020` | DDB Board Regulation No. 3, s. 2020 | Sept. 24, 2020 | https://ddb.gov.ph/images/Board_Regulation/2020/BOARD_REG_NO._3_S._2020.pdf | CBD drug products (≤ 0.1% THC) in Philippine Schedule 4; Sec. 1 defines Philippine Schedules 1, 2 and 4 by their UN-convention equivalents (Schedule 2 = 1961 I–II and 1971 II; Schedule 4 = 1961 III and 1971 IV). |
| `br1-2020` | DDB Board Regulation No. 1, s. 2020 | June 18, 2020 | https://ddb.gov.ph/images/Board_Regulation/2020/2020-BRD._REG.__1_-_Immediate_Adoption_of_Changes_in_the_Scope_of_Control_of_Substance_Pursuant_to_the_Three_3_United_Nation_International_Drug_Conve.pdf | Immediate adoption of UN scope-of-control changes (e.g., carisoprodol, 1971 Schedule IV). |
| `br10-2025` | DDB Board Regulation No. 10, s. 2025 | June 26, 2025 | https://ddb.gov.ph/wp-content/uploads/2025/07/BOARD-REGULATION-NO.-10-SERIES-OF-2025_Preemptive-Response-to-Emerging-Public-Health-Concerns-through-Temporary-Authorization-of-Ordinary-Prescriptions-for-Dangerous-Drugs-2.pdf | S-2 licensed practitioners may prescribe any dangerous-drug preparation on an ordinary prescription in triplicate (originally until June 30, 2026). |
| `br5-2026` | DDB Board Regulation No. 5, s. 2026 | June 23, 2026 | https://ddb.gov.ph/wp-content/uploads/2026/06/Board-Regulation-No.-5-Series-of-2026.pdf | Extends BR 10 s. 2025 until **June 30, 2027**. |
| `br3-2005` | DDB Board Regulation No. 3, s. 2005 | July 19, 2005 | https://ddb.gov.ph/images/Board_Regulation/2005/Bd.%20Reg.%203%2005.pdf | Ketamine (salts, isomers) a dangerous drug; vial/prescription exception (≤ 50 mg/mL × 10 mL; ≤ 1.5 g/day, ≤ 30 days). |
| `br5-2021` | DDB Board Regulation No. 5, s. 2021 | July 29, 2021 | https://ddb.gov.ph/images/Board_Regulation/2021/BOARD_REG_NO._5_S._2021.pdf | Esketamine (ketamine isomer) nasal spray device on ordinary triplicate prescription. |
| `br1-2010` | DDB Board Regulation No. 1, s. 2010 | Dec. 16, 2010 | https://ddb.gov.ph/images/Board_Regulation/2010/BD.REG1%20%2010.pdf | Nalbuphine a dangerous drug; special form, max 40 mg per prescription. |
| `br4-2005` | DDB Board Regulation No. 4, s. 2005 | July 19, 2005 | https://ddb.gov.ph/images/Board_Regulation/2005/Bd.%20Reg.%204%2005.pdf | Ephedrine and pseudoephedrine (and preparations) reclassified as dangerous drugs; Sec. 2 exemption criteria; Sec. 4 no OTC sale or samples. |
| `br1-2018` | DDB Board Regulation No. 1, s. 2018 | Jan. 24, 2018 | https://ddb.gov.ph/images/Board_Regulation/2018/2018_Board_Regulation_No._1_-__RECLASSIFYING_EPHEDRINE_AND_PSUEDOEPHERINE.pdf | Amends BR 4 s. 2005 Sec. 1 (isomers, halogenated/alkylated forms, any mixture or preparation). |
| `br2-2013` | DDB Board Regulation No. 2, s. 2013 | Sept. 12, 2013 | https://ddb.gov.ph/images/Board_Regulation/2013/BD.REG2%2013.pdf | Methylephedrine a dangerous drug. |

Also fetched and read (no product in the registry depends on them): BR 3 s. 2003 and BR 9 s. 2003 (superseded
or adopted by BR 1 s. 2014), BR 7 s. 2007, BR 4 s. 2009, BR 3 s. 2018, BR 8 s. 2019 (unregistered products for
personal use), BR 3 s. 2019 (plants), BR 1 and BR 2 s. 2008 (oripavine, amineptine), BR 13 s. 2025, BR 2 s. 2024
(Lianhua Qingwen provisional removal, one year from March 8, 2024; no later extension appears on the DDB list or
Board Regulations page), the July 2023 consolidated list, and the DDB Board Regulations, Board Resolutions and
Regulatory Control index pages.

**How categories are assigned.** "S2 — Dangerous drug" = a substance in the 1961 or 1971 Convention schedules
adopted by RA 9165 Sec. 3(j), or in the Philippine Schedule by DDB regulation. "Controlled precursor / essential
chemical" = a 1988 Convention Table I/II chemical that is not also a dangerous drug (ephedrine and pseudoephedrine
are Table I chemicals but the DDB reclassified them as dangerous drugs, so they are S2). A combination product takes
the status of the scheduled ingredient it contains (BR 1 s. 2014 Sec. 4(1)); dangerous drug outranks precursor.
Each item keeps `review[]` for points that need Dr. Rivero's judgment; `pnf_crosscheck[]` lists every disagreement
with the PNF A1/A2 codes in `pnf.json` (never merged automatically). `unmatched_substances[]` lists curated
substances with no registered product.

**Checked and not scheduled** on the July 20, 2026 list or in any DDB regulation found: tramadol, butorphanol,
thiopental, methylergometrine (a distinct compound from ergometrine), gabapentin, pregabalin, and dextromethorphan
(the list notes it is not under international control).

**Updating.** When the DDB posts a new consolidated list or Board Regulation, add its URL to
`tools/drugdb/sources/ddb_urls.txt`, dispatch `drugdb-fetch-ddb`, update `ddb_schedules.tsv` (and `SOURCES` in
`build_controlled.py` for a new issuance), then run `python3 tools/drugdb/build_controlled.py`.

# Prescribing information for generics with no US FDA label: EU SmPCs and national links

Built by `tools/drugdb/fetch_eu_smpc.py` (weekly workflow `.github/workflows/drugdb-eu-labels.yml`, Mondays
02:30 Manila, after the US label run). Targets are the generics in `data/drugs/labels/_missing.json`; alias
variants in `aliases.json` are skipped (their main slug is fetched instead). Reuse terms were read on
**November 17, 2026**. Quotes are verbatim and short; read the linked page for the full terms.

| Source | Reuse terms (verbatim excerpt) | How it is used |
|---|---|---|
| European Medicines Agency (EMA), legal notice, https://www.ema.europa.eu/en/about-us/legal-notice | Content "may be reproduced and / or distributed, totally or in part" … "for non-commercial and commercial purposes, provided that EMA is always acknowledged as the source". Exception: the permissions "do not apply to content supplied by third parties." | **Verbatim** SmPC text (Annex I of the EPAR product information): sections 4.1–4.6, 4.8 (frequency tables kept), 4.9, 5.1, 5.2, and renal-impairment excerpts of 4.2/5.2. Stored in `data/drugs/labels-eu/<slug>.json`; each page carries the acknowledgment and links the EPAR and the PDF. |
| EMA medicines data (JSON), https://www.ema.europa.eu/en/medicines/download-medicine-data | Same EMA legal notice. | `medicines-output-medicines_json-report_en.json` (active substance, INN, holder, generic/biosimilar flags, decision date) and `documents-output-epar_documents_json-report_en.json` (product-information PDF URL and last-updated date). |
| UK MHRA, https://products.mhra.gov.uk/ and https://www.gov.uk/government/publications/reproduce-or-re-use-mhra-information | MHRA content is under the Open Government Licence "except where otherwise stated"; for third-party copyright "you will need to obtain permission". SPCs are written by the licence holder. | **Not linked.** Checked from GitHub Actions on November 17, 2026: `products.mhra.gov.uk/search/?search=<INN>` and `/substance/?substance=<INN>` return the same page for every query (results are drawn in the browser), so a per-drug link could not be verified. |
| Ireland HPRA, https://www.hpra.ie/terms-of-use | Reproduction needs permission: "without the express written permission of the HPRA." | **Not linked.** `find-a-medicine/for-human-use/authorised-medicines?searchrequest=<INN>` (the form's own field) returns the same page for every query; results are drawn in the browser, so a link could not be verified. |
| New Zealand Medsafe, https://www.medsafe.govt.nz/Other/siteinfo.asp | Data sheets "remain the property of the sponsor"; commercial use: "contact the medicine sponsor for permission." | **Not linked.** The data-sheet search (`/DbSearch/InfoSearch`, `/DbSearch/`) runs only as a form post with an anti-forgery token, so it works only interactively. |
| Health Canada Drug Product Database (DPD), https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database/what-data-extract-drug-product-database.html | The DPD pages give no reuse licence for product monographs; they point to the DPD terms and conditions. Product monographs are sponsor documents. | **Link only.** The DPD data extract (`allfiles.zip`, marketed products) maps ingredients to products; `data/drugs/labels-intl/<slug>.json` → `links[]` stores brand, company, DIN, the DPD record URL and, when the record page shows them, the product-monograph PDF URL and date. No text is stored or shown. |
| Spain AEMPS / CIMA, https://www.aemps.gob.es/aviso-legal/ | "Se autoriza la reproducción total o parcial … siempre que se cite expresamente su origen" (reproduction allowed with the source cited, and the last-update date). | **Search link only, no text** (`labels-intl/<slug>.json` → `search_links[]`), for single-ingredient generics with no US label and no EU SmPC: `https://cima.aemps.es/cima/publico/lista.html?practiv1=<Spanish INN>` (the page script reads `practiv1` from the URL and runs the search). The fetcher tries the INN and Spanish forms (betahistine → betahistina, "X-ic acid" → "ácido X-ico") against the CIMA REST API (`/cima/rest/medicamentos?practiv1=`) and stores a link only when at least one product comes back. Labeled "Spain CIMA (Spanish)", with the note "external search; text not reproduced." |

**Rules applied.** Verbatim text appears only from EMA, with the acknowledgment "EU Summary of Product
Characteristics (EMA), <product>, revised <date>, reproduced with acknowledgment of the source" and a link to
the EPAR. National sources whose terms do not clearly permit reproduction are shown as a "Prescribing
information" link list only. SmPC text keeps its original British spelling because it is quoted verbatim; all
of our own wording is American English. Dr. Rivero asked (November 17, 2026) for search links to UK MHRA, Ireland
HPRA and NZ Medsafe as well; none could be verified as a working deep link (see the table), so only Spain CIMA is linked.

**Decision (Dr. Rivero, November 17, 2026): verbatim EMA text stays.** SmPCs are reproduced as EMA-published product
information (Annex I of the EPAR, adopted with the European Commission decision and published by EMA), with the
acknowledgment of EMA as the source on every page (`EU_VERBATIM = True` in `tools/drugdb/eu_smpc_render.py`). The EMA
notice excludes "content supplied by third parties"; the SmPC is drafted by the marketing authorization holder, and this
was weighed and accepted. Setting `EU_VERBATIM = False` would switch pages to a metadata-and-link view.

**Product picks** (`tools/drugdb/eu_label_overrides.json`, read by the fetcher every week): ibandronic acid uses
Bonviva (osteoporosis), not Bondronat; glycopyrronium + indacaterol uses Ultibro Breezhaler, not Xoterna; pneumococcal
conjugate vaccines are matched by valency to the PH registrations (10-valent → Synflorix, 13-valent Prevenar 13 →
Prevenar 13, 15-valent → Vaxneuvance; Pneumocon-13, a different 13-valent vaccine with a tetanus-toxoid carrier, gets
none); "amino acids" (parenteral nutrition) is never mapped to Maapliv.

**Matching and ranking.** Ingredient-for-ingredient, as for the US labels (salts and hydrates ignored, INN and US
names both accepted). Only authorized human medicines. The originator (EMA flags generic = No, biosimilar = No;
earliest Commission decision) is preferred, then the SmPC whose pharmaceutical form matches the PH route and form.
A product-information PDF holding several SmPCs is split and the matching one used. Review lists:
`data/drugs/labels-eu/_changes.json` (added/changed/removed) and `_missing.json`.

## Explicitly requested reference monographs outside the registry crawl

`additional_monographs.json` records narrowly scoped, user-requested clinical references.
These entries never create FDA registrations or increase the Philippine product count.
On 25 November 2026, Dr. Rivero explicitly requested metolazone/Metoz (Dega). DOH's
[medicine-price information flipchart](https://doh.gov.ph/wp-content/uploads/2023/08/Sa-gamot-na-abot-kaya-sakit-makakaya-A4-Flipchart-v8.pdf),
row 38, lists Metoz 5 mg tablets (Dega). Live FDA portal searches for `metolazone`,
`metoz` and `Dega` did not return an exact matching drug-registration record; the
metolazone response contained a VAT-exempt 5 mg tablet entry only. The page therefore
identifies the brand reference while explicitly leaving current registration details
unconfirmed. No registration number, expiry date or US/Metoz formulation equivalence
has been inferred. Searchable brand terms come from the documented DOH source.

## Source-checked monograph coverage and reference labels (25 November 2026)

Approved `summary/` files support both narrative evidence (each paragraph has source IDs)
and study tables. Narrative paragraphs render only with at least one absolute HTTP(S) source
link. Summaries marked pending never render. Descriptive `special_populations.renal` notes
are shown separately from dosing schedules; no renal doses are inferred from them.

`tools/drugdb/dailymed_pins.json` contains seven explicitly verified, formulation-specific
US reference SPL selections. `fetch_dailymed_pins.py` checks identity/application and
required indication, dosage, contraindication and warning sections, retains separate legacy
WARNINGS/PRECAUTIONS, and refreshes them after the weekly openFDA fetch. These are US
reference labels, not confirmation of Philippine-product equivalence. Albumin is the 25%
reference, NPH is distinguished from rapid insulin, and insulin mixtures keep their ratios.
Sodium valproate is not divalproex: the inappropriate empty match is removed and blocked.

`registry_issues.json` preserves raw registration fields while flagging ambiguous headings.
Isosorbide mononitrate and dinitrate are distinct actives; normalization now preserves them.
The former combined isosorbide product list has now been split by exact registered ingredient:
33 mononitrate and 26 dinitrate rows. The historical URL is a noindex ingredient-selection hub. Three malformed generic headings are excluded from indexing.

Source citations and historical/regional/formulation limitations are recorded in each
monograph. Isoxsuprine's cited DailyMed entry is expressly unapproved labeling, and historical
US references are dated. Neither the source publication nor the approved summary status
establishes a current Philippine indication or an unsupported dialysis schedule.

## Nitrate identity and next monograph batch (25 November 2026)

The scoped isosorbide repair preserves all 59 original registration numbers, names, strengths,
forms, dates and other raw fields; only normalized ingredient/slug assignments change. The
mononitrate canonical page includes 41 products (33 reassigned, seven existing 5-mononitrate
and one existing spelling variant). Dinitrate remains a separate 26-product group. Immediate-
release, extended-release, sublingual and IV regimens are not transferred across formulations.
`repair_isosorbide_registry.py` can reproduce a proposal from the original baseline and rejects
unknown names or repeated application. Alias overrides preserve the mononitrate canonical.

The broad bupivacaine-in-dextrose heading is a medium-confidence related entry, not a
consolidated 8% dextrose synonym: its raw records include 7% dextrose and an ambiguous
strength. US spinal 0.75%/8.25% comparator labeling is distinguished from Philippine
0.5% products; no milliliter dose schedule is transferred. New regional summaries cite primary
clinical studies and explicitly state evidence and kidney-prescribing limitations.

## Formulation-sensitive monograph batch (25 November 2026)

Ten additional summaries cite primary clinical studies, the dated US reference labels and
NICE adult IV-fluid guidance. Rabies-vaccine routes remain product-specific; equine tetanus
antitoxin is not human TIG; L-asparaginase records do not establish native/PEG/source-species
equivalence. Dequalinium vaginal-tablet evidence is separated from oral/throat products, and
the negative six-month amorolfine trial is retained. No unsupported renal schedule is added.

Water for injection is a diluent: plain IV administration can cause hemolysis. Cached product
rows do not establish preservative content; the bacteriostatic-water US-label mismatch remains
blocked. Standard D5LR reference labeling is distinguished from added-potassium products and
from inconsistent raw Philippine quantities. Adult and pediatric maintenance formulations are
not assigned one generic composition or rate. Four registry notices preserve raw fields while
flagging these gaps, a truncated multivitamin heading and first-aid kits; the kit page is noindex.

The offline manifest and stale-page cleanup accept only valid generated filename stems.
Local duplicate copy files (including HTML and supplement JSON copies with spaces) are
skipped before opening; legitimate generated pages and supplement shards remain included.
This prevents local backup/sync copies from entering offline downloads or blocking a build.

Plain/sterile water-for-injection national-reference searches exclude products explicitly named
bacteriostatic before choosing links. The mismatched Health Canada bacteriostatic link has
been removed; the sterile-water reference remains, without asserting Philippine equivalence.

## Single portal records added between crawls (Dec 15 2026)

When a portal check finds registrations issued after the last full crawl, Dr. Rivero can approve adding them one
by one. The raw portal records (copied from `verification.fda.gov.ph/api/search`, cdrr) go in
`data/drugs/portal-additions/<date>.json`, and `python3 tools/drugdb/add_portal_records.py <file>` upserts them into
the registry shards with the same normalization as `build_registry.py`, keeping existing package-insert links and the
VAT flag, and recounts `generics.json` for the touched generics. A later full crawl replaces them with its own copy.
Dec 15 2026: Mycovent 360 (DR-XY49861, new), Vaxicarb (DRP-12382-08, new), Bicarbisaph 8.4% injection
(DRP-11307, renewed to Nov 23 2031), Tacrostal-1 (DRP-7154, renewed to Apr 27 2032).
Dec 18 2026: catch-up for registrations issued Dec 1-17 2026 (`portal-additions/2026-12-18.json`, 681 records:
409 new registration numbers, 270 renewals/variations of listed products). Pulled with registration-number prefix
queries on `/api/search` (DRP-, DR-X, BR-, BRP-, DRHR, HRP, HMR-, HMRP, DRMO, THPR, DR-1..DR-9), which return the
whole matching series. New generic: amlodipine + benazepril (Amtrel). Two numbers the portal now assigns to a
different product (DRP-10788, DRP-17382-01) had their older copies removed. Four portal typos corrected in the file.
