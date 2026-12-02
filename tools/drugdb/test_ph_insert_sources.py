"""Fail-closed checks for reviewed Philippine insert supplement links."""
import copy
import unittest

from ph_insert_sources import apply_insert_sources, load_insert_sources


PRODUCT = {"registration_number": "DRP-8326", "generic_name": "Clotrimazole",
           "dosage_strength_form": "1% w/v (10 mg / mL) Ear Drops", "pi_links": []}


def record(**changes):
    result = {**{key: PRODUCT[key] for key in ("registration_number", "generic_name", "dosage_strength_form")},
              "status": "approved", "publisher": "FDA Philippines", "publisher_type": "fda",
              "url": "https://verification.fda.gov.ph/files/fixture.pdf", "reviewer": "Reviewer fixture",
              "reviewed_at": "2026-12-02T16:00:00+08:00",
              "approval_evidence_url": "https://verification.fda.gov.ph/fixture"}
    result.update(changes)
    return result


def manifest(*records):
    return {"schema_version": 1, "records": list(records)}


class InsertSourceTests(unittest.TestCase):
    def test_shipped_manifest_has_no_approved_insert_claims(self):
        shipped = load_insert_sources()
        self.assertTrue(all(row["status"] == "pending" for row in shipped["records"]))
        self.assertEqual(apply_insert_sources([PRODUCT], shipped), [PRODUCT])

    def test_exact_reviewed_fda_link_added_without_mutating_registry(self):
        original = copy.deepcopy(PRODUCT)
        rows = apply_insert_sources([PRODUCT], manifest(record()))
        link = rows[0]["pi_links"][0]
        self.assertEqual(link["source"], "ph-fda-reviewed-insert")
        self.assertEqual(link["reviewer"], "Reviewer fixture")
        self.assertEqual(PRODUCT, original)
        self.assertEqual(apply_insert_sources(rows, manifest(record())), rows)

    def test_mah_link_has_distinct_provenance_and_reviewed_official_host(self):
        entry = record(publisher="MAH fixture", publisher_type="mah", official_host="manufacturer.example",
                       url="https://manufacturer.example/ph/insert.pdf")
        rows = apply_insert_sources([PRODUCT], manifest(entry))
        self.assertEqual(rows[0]["pi_links"][0]["source"], "ph-mah-reviewed-insert")
        with self.assertRaisesRegex(ValueError, "official_host"):
            apply_insert_sources([PRODUCT], manifest({**entry, "url": "https://other.example/insert.pdf"}))

    def test_pending_record_is_not_published(self):
        self.assertEqual(apply_insert_sources([PRODUCT], manifest({"status": "pending"})), [PRODUCT])

    def test_wrong_product_or_formulation_fails_closed(self):
        for changes in ({"registration_number": "DRP-other"}, {"generic_name": "Other"},
                        {"dosage_strength_form": "1% Cream"}):
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, "identity"):
                apply_insert_sources([PRODUCT], manifest(record(**changes)))

    def test_duplicate_registry_identity_is_not_accepted(self):
        with self.assertRaisesRegex(ValueError, "identity"):
            apply_insert_sources([PRODUCT, PRODUCT], manifest(record()))

    def test_malformed_approved_records_fail_closed(self):
        for changes in ({"reviewer": ""}, {"reviewed_at": "2026-12-02"},
                        {"approval_evidence_url": "http://verification.fda.gov.ph/fixture"},
                        {"approval_evidence_url": "https://unreviewed.example/fixture"},
                        {"url": "https://fda.gov.ph.example/insert.pdf"},
                        {"url": "http://verification.fda.gov.ph/insert.pdf"},
                        {"url": "https://user:secret@verification.fda.gov.ph/insert.pdf"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                apply_insert_sources([PRODUCT], manifest(record(**changes)))

    def test_existing_crawl_link_and_provenance_are_preserved(self):
        product = copy.deepcopy(PRODUCT)
        product["pi_links"] = [{"file_link": record()["url"], "version": "PI_01"}]
        self.assertEqual(apply_insert_sources([product], manifest(record())), [product])


if __name__ == "__main__":
    unittest.main()
