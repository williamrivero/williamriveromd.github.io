"""Regression checks for file-based FDA reconciliation and honest provenance."""
import json
from pathlib import Path
import tempfile
import unittest

from audit_registry import audit, load_snapshot


def product(rn="DRP-8326", **kwargs):
    return dict(registration_number=rn, generic_name="Clotrimazole", brand_name="Candiva",
                dosage_strength_form="1% w/v (10 mg / mL) Ear Drops", **kwargs)


class RegistryAuditTests(unittest.TestCase):
    def test_no_snapshot_never_implies_complete(self):
        result = audit([product()])
        self.assertFalse(result["completeness_certified"])
        self.assertEqual(result["reconciliation"]["status"], "not_run")

    def test_reconciles_identity_and_form_without_cross_form_brand_match(self):
        cream = product("DRP-8325")
        cream["dosage_strength_form"] = "1% Cream"
        result = audit([cream, product("DRP-EXTRA")], [product(), cream])
        self.assertEqual(result["reconciliation"]["missing_from_registry"], ["DRP-8326"])
        self.assertEqual(result["reconciliation"]["not_in_human_snapshot"], ["DRP-EXTRA"])

    def test_field_changes_reported_and_whitespace_ignored(self):
        actual = product(expiry_date="08 June 2031")
        expected = product(expiry_date="08 June 2026")
        expected["brand_name"] = "  Candiva  "
        changes = audit([actual], [expected])["reconciliation"]["changed"]
        self.assertEqual(list(changes[0]["fields"]), ["expiry_date"])

    def test_duplicate_conflicts_not_silently_selected(self):
        other = product()
        other["brand_name"] = "Different"
        result = audit([product(), other], [product()])
        self.assertEqual(result["registry"]["duplicates"][0]["conflicting_fields"], ["brand_name"])
        self.assertEqual(result["reconciliation"]["ambiguous_duplicate_matches"], ["DRP-8326"])

    def test_empty_ingredient_human_record_not_excluded_from_missing(self):
        empty = product("DRP-EMPTY")
        empty["generic_name"] = ""
        vet = product("VR-123")
        result = audit([], [empty, vet])["reconciliation"]
        self.assertEqual(result["missing_from_registry"], ["DRP-EMPTY"])
        self.assertEqual(result["human_records_without_normalizable_ingredients"], ["DRP-EMPTY"])
        self.assertEqual(result["veterinary_excluded"], ["VR-123"])

    def test_regulatory_dates_are_not_verification(self):
        row = product(issuance_date="22 September 2025", expiry_date="08 June 2031")
        missing = audit([row])["registry"]["missing_provenance"]
        self.assertEqual(missing["verified_at"]["count"], 1)
        row["source"] = {"url": "https://verification.fda.gov.ph/api/search?q=Candiva", "retrieved_at": "2026-12-02T00:00:00Z"}
        missing = audit([row])["registry"]["missing_provenance"]
        self.assertEqual(missing["source_url"]["count"], 0)
        self.assertEqual(missing["retrieved_at"]["count"], 0)
        self.assertEqual(missing["verified_at"]["count"], 1)

    def test_crawler_key_supplies_registration_without_mutating_fields(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "snapshot.json"
            path.write_text(json.dumps({"DRP-8326": {"generic_name": "Clotrimazole"}}))
            self.assertEqual(load_snapshot(path)[0]["registration_number"], "DRP-8326")
            path.write_text(json.dumps({"cdrr": [product()]}))
            self.assertEqual(len(load_snapshot(path)), 1)


if __name__ == "__main__":
    unittest.main()
