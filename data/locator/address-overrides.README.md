# Verified address overrides

Private input, seeded as `[]`. Applied after legacy location moves and before precision totals, fingerprinting, and site data emission by `build_locator_data.py` (including `--check`). Supports current HD clinics and PD/transplant Z Benefits facilities by stable `center_id`. YAKAP, GAMOT, and assistance use separate builders without this hook and are not supported yet. Their cards still request exact addresses.

Confirm the PhilHealth accreditation number and call the published facility phone number before adding an entry. Record the confirmation date and internal verifier. Never store sender contact details here or publish the sender's name, phone number, or email. The validator rejects extra fields. Only the verified address, coordinates, precision, and source are published; `verified_by` and `verified_date` remain private.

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
    "source": "center-submitted, confirmed by phone"
  }
]
```

Dates must be YYYY-MM-DD, coordinates inside 4–22° N / 116–127° E, and IDs unique and present in the current HD/PD/transplant inputs. Run `python3 tools/locator/check_address_overrides.py`. Updated site coordinates feed nearby transport and subsequent drive-time input builds; existing transport and drive-time products require their own rebuild.
