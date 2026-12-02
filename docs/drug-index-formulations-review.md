# Drug Index formulation and source review

Review branch: `review/drug-formulations-20261202`. Stop before pushing. No deployment or clinical sign-off is included.

## Changes

Philippine registrations are grouped by ingredients, raw strength, formulation and route. The original FDA fields remain intact. The page identifies the scope of its primary US label, lists product registrations by formulation, and explicitly marks missing Philippine inserts. The automated panel checks US labels only; existing EMA and national references remain separately identified and require product-level review. A route/form match is a reference only: it does not prove matching strength, Philippine approval, availability or dose equivalence.

The clotrimazole primary topical reference is pinned to its existing set ID in `tools/drugdb/label_overrides.json`. Other candidate formulations are retained as metadata-only proposals in `data/drugs/labels/_formulation_proposals.json` on a future fetch. They do not render until a reviewed pick is pinned in the override file. No label refresh is claimed in this change.

US label and EMA SmPC clinical text remains unchanged and acknowledged. National regulatory sources remain link-only. `data/drugs/ph_insert_sources.json` is an empty, optional bridge for reviewed official product-insert links. An approved link requires exact registration, generic and strength/form identity plus publisher, review timestamp, reviewer and approval evidence. This link-review status does not authorize clinical prose. No Philippine insert text is reproduced. Any future PH-derived summary must follow `CLAUDE.md` and the applicable delegated sign-off rules; clinical choices still require Dr. Rivero.

## Mac-side FDA refresh

Run on Dr. Rivero’s Mac from a clean worktree on a Philippine connection. The FDA rejects requests from the current research environment with HTTP 403. No GitHub Actions FDA crawl has been added.

Use a new output directory for every full attempt:

```sh
FDA_CRAWL_DIR="/tmp/ph-fda-refresh-2026-12-02"
python3 tools/drugdb/crawl_ph_fda.py --out-dir "$FDA_CRAWL_DIR" --cache-max-age-hours 0
```

Only continue if the command succeeds. Failures return a nonzero status, preserve previous snapshots and write an attempt report. Bounded `--queries Candiva Clotrimazole` checks write separate `ph-fda-bounded-*` files and must never become the master registry. A word-saturation crawl is not an independently certified full census; inspect errors, response limits and conflicts even after success.

Build a candidate dataset separately, then reconcile by registration number:

```sh
python3 tools/drugdb/build_registry.py --crawl-dir "$FDA_CRAWL_DIR" --out-dir /tmp/ph-fda-candidate
python3 tools/drugdb/audit_registry.py --registry-dir data/drugs/registry --fda-snapshot "$FDA_CRAWL_DIR/ph-fda-drugs.json" --out /tmp/ph-fda-reconciliation.json
```

Review missing/extra/changed registrations, exclusions, duplicate IDs, conflicting responses and retrieval evidence before replacing `data/drugs/registry` or `generics.json`. Do not delete retained pending-renewal exceptions or infer that a product is unregistered just because a query missed it. Regenerate aliases and inspect their existing overrides after a registry update. The audit cannot certify live completeness from supplied files alone.

**Proposed schedule, not installed:** Wednesday at 8:00 a.m. Asia/Manila on the Mac, while online, following the FDA’s published Tuesday update cycle; additionally before a clinical content release. Use a fresh run directory and retain the reconciliation report for review. Do not schedule a cloud runner or silently publish replacement data.

## Dates and review items

Run the presentation-only rebuild with `python3 generate_drug_pages.py --keep-dates --no-prune`. All existing page dates must be checked before and after. Future actual clinical/source changes use the normal date logic and affect only changed content. No review_status fields, doses, contraindications or warning text are approved or changed here.

Items awaiting clinical decisions: the applicable Philippine Candiva otic insert and any otic dosing summary; additional exact US/EMA formulation label picks; any disagreement between labels or Philippine product information; product/route identities that remain ambiguous. Missing inserts stay unavailable rather than receiving cream instructions or guessed dosing. No MIMS content or licensed database was imported.

## Reviewed insert link manifest

The manifest accepts only links, not clinical section text. Each reviewed record contains `status`, `registration_number`, `generic_name`, `dosage_strength_form`, `publisher`, `publisher_type` (`fda` or `mah`), `url`, `reviewer`, timezone-aware `reviewed_at`, and `approval_evidence_url`. A manufacturer source additionally requires its reviewed `official_host`. Pending records do not render. Do not set a link record to approved merely because a commercial directory lists the brand.

FDA source retrieval time, clinical summary approval and page build date are different evidence. The legacy imported dataset has no row-level retrieval timestamps; the code does not backfill them with today's date.
