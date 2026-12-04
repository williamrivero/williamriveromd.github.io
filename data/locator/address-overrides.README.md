# Verified address overrides

Private input, seeded as `[]`. Applied after legacy location moves and before precision totals, fingerprinting, and site data emission by `build_locator_data.py` (including `--check`). Supports current HD clinics and PD/transplant Z Benefits facilities by stable `center_id`. YAKAP, GAMOT, and assistance use separate builders without this hook and are not supported yet. Their cards still request exact addresses.

Address overrides record a nonempty label, source_kind (nhfr, osm, web, or center-confirmed), checked date (verified_date), and internal verifier. HD/PD/transplant overrides may be published and feed drive-time areas only for nhfr or center-confirmed pins; the builder rejects osm/web candidates. Center-confirmed updates require matching the PhilHealth accreditation number and calling the published center phone number. NHFR pins must be checked against the DOH Health Facility Registry. Publish source label and checked date, never verified_by or sender fields. Record the confirmation date and internal verifier. Never store sender contact details here or publish the sender's name, phone number, or email. The validator rejects extra fields. Only whitelisted address, coordinate, precision, source, label, source_kind, and checked-date fields are published; `verified_by` remains private.

Schema example (replace the illustrative ID with a current source ID; do not paste this example as a real verification):

```json
[
  {
    "center_id": "current-stable-id",
    "verified_address": "Unit 1, Example Building, Example Street, Barangay Example, Quezon City, Metro Manila",
    "lat": 14.65,
    "lon": 121.03,
    "precision": "building",
    "verified_date": "2026-12-03",
    "verified_by": "Internal verifier",
    "source": "center-submitted, confirmed by phone",
    "label": "the center, confirmed by phone",
    "source_kind": "center-confirmed"
  }
]
```

Dates must be YYYY-MM-DD, coordinates inside 4–22° N / 116–127° E, and IDs unique and present in the current HD/PD/transplant inputs. Run `python3 tools/locator/check_address_overrides.py`. Updated site coordinates feed nearby transport and subsequent drive-time input builds; existing transport and drive-time products require their own rebuild.

`label` and `source` must be nonempty strings. Use `facility website` or `LGU page` for web labels, `OpenStreetMap` for osm, and `the DOH Health Facility Registry` for nhfr. All four source kinds pass schema validation, but the current HD/PD/transplant builder rejects osm/web candidates before publication. `verified_date` is emitted as `checked`; it is the per-pin check date, not the accreditation source date. Keep the real file empty until reviewed records arrive.
