# Reviewed Manila telephone migrations

`reviewed-phone-migrations.json` records the user's returned `Manila-phone-migration-final.xlsx`, including its SHA-256. It contains 245 approved ID/subscriber pairs across 164 facilities. The two “Review provider” rows remain unresolved; their alternative numbers are not applied.

The import validates every original ID/seven-digit pair against the 247-row Finder export, each approved spreadsheet formula and cached result against the reviewed digit plus original subscriber, and the explicit result status. The edited “Published entry” column is not used to match or replace source numbers.

`phone_normalize.enrich` adds per-record `phone_migrations` only when both the stable facility ID and original subscriber match. Published `phone`, `t`, and source fields remain unchanged. Canonical NHFR/FDC and compact builders retain this metadata; compact quick-call rows include the migrated dial value without a global browser lookup. Facility contacts and shared text label these as **Historical migration; active line unverified.** These are historical number conversions, not facility confirmation or verification of an active line.

Affected service records: 9 hemodialysis, 66 hospitals, 86 clinical laboratories, and 3 blood-service facilities. No YAKAP, GAMOT, TB-DOTS, or ambulance records are changed.
