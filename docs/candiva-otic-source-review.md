# Candiva otic Philippine insert source review

Research checked December 2, 2026 at 16:36 Philippine time. Status: **official Philippine insert not retrieved; clinical draft remains pending**.

## Exact product identity

The live [Philippine FDA Verification Portal](https://verification.fda.gov.ph/) was opened in Chrome. Searching `DRP-8326` returned one Drug CPR record. Its **View Details** panel confirmed:

| Field | FDA portal value |
| --- | --- |
| Registration number | DRP-8326 |
| Generic | Clotrimazole |
| Brand | Candiva |
| Strength and form | 1% w/v (10 mg / mL) Ear Drops |
| Classification | Prescription Drug (Rx) |
| Packaging | LDPE x 15 mL (Box of 1's); LDPE x 10 mL (Physician's Sample) (Box of 1's) |
| Manufacturer / country | Glenmark Pharmaceuticals Ltd. / India |
| Importer and distributor | Glenmark Philippines, Inc. |
| Application type | Renewal |
| Issuance date | September 22, 2025 |
| Listed expiry date | June 8, 2031 |

The exact product is already present in `data/drugs/registry/c.json` with an empty `pi_links` array. This research confirms the registry identity but does not establish approved indications, doses, warnings, or insert text.

## Official sources checked and limits

1. **FDA live portal, exact registration search:** one Drug CPR result; no PI/PIL category or insert link displayed. The product details were expanded and inspected.
2. **FDA live portal, Candiva brand search:** six Drug CPR results covering ear drops, mouth paint, vaginal gel, cream, dusting powder, and topical solution. No PI/PIL category or insert link displayed. The absence of a displayed link is not proof that an approved insert does not exist.
3. **FDA direct network access:** bounded `curl` requests to the portal's `/api/search` endpoint for `DRP-8326` and `Candiva` returned HTTP 403, including outside the restricted network. The browser UI succeeded. Direct legacy product-PDF URLs could not be retrieved through the browsing service. No guessed insert file URLs were used.
4. **Official Glenmark search:** targeted searches for Candiva on FDA and Glenmark official domains did not identify a Philippine-approved insert. The official [Glenmark Asia page](https://glenmarkpharma.com/global-presence/global-asia/) lists Philippine operations but exposes no Philippine product/insert page in the inspected market list.
5. **Excluded official overseas product:** Glenmark's [Malaysia dermatology page](https://glenmarkpharma.com/global-presence/global-malaysia/malaysia-dermatology/) lists **CANDID EAR DROP**, clotrimazole 1%, 15 mL. It is an overseas brand/product listing, not the Philippine-approved Candiva DRP-8326 insert, and supplies no Philippine approval evidence. It was not used for clinical content.

No MIMS, pharmacy, reseller, or other proprietary clinical content was imported. No message was sent to FDA or Glenmark.

## Pending artifacts and publication behavior

- `data/drugs/ph_insert_sources.json` contains a **pending** research entry with null insert and approval URLs. The loader ignores it; it adds no PI link.
- `data/drugs/summary/clotrimazole-otic.json` is a **pending** formulation draft. Clinical arrays are empty. It contains no dosage or inferred clinical claims and does not overwrite a generic clotrimazole summary.
- No record was marked approved and no fictional direct PI link was created.

## Blocker and next evidence required

Obtain the Philippine-approved **Candiva Ear Drops, clotrimazole 1% w/v (10 mg/mL), DRP-8326** insert from the FDA or Glenmark Philippines. Before changing the supplement entry to approved, verify the product identity, the exact insert revision, an official FDA/MAH HTTPS source, and evidence of Philippine approval. Record the actual reviewer and review timestamp only after that review. Clinical dosing and safety fields must then be drafted from that exact source and remain pending until reviewed.

The FDA's [Circular 2023-008](https://www.fda.gov.ph/fda-circular-no-2023-008-guidelines-on-the-publishing-of-package-insert-and-patient-information-leaflet-of-registered-drug-products-in-the-food-and-drug-administration-fda-verification-portal-sys/) describes publication of approved PI/PIL in the Verification Portal; it is a publication policy, not the missing product-specific insert.
