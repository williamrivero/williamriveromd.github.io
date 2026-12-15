"""Clinical review and source boundaries for the monograph overview."""
import html
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from generate_drug_pages import clinical_metadata


def read(summary=None, kidney=None, label=None):
    return json.loads(html.unescape(clinical_metadata(summary, kidney, label)))


class ClinicalMetadataTests(unittest.TestCase):
    def test_pending_data_never_confers_review(self):
        pending = {"review_status": "pending", "reviewed_date": "2026-01-01",
                   "source_map": {"hd": ["draft"]}, "sources": [{"id": "draft", "citation": "draft"}]}
        self.assertEqual(read(pending, pending), {})

    def test_reviews_are_independent(self):
        approved = {"review_status": "approved", "reviewed_date": "2026-01-01"}
        self.assertEqual(read(summary=approved), {"summary": {"date": "January 1, 2026"}})
        self.assertEqual(read(kidney=approved), {"kidney": {"date": "January 1, 2026"}})

    def test_no_transfer_between_modalities(self):
        kidney = {"review_status": "approved",
                  "sources": [{"id": "a", "citation": "Study A", "url": "https://example.org/"},
                              {"id": "b", "citation": "Study B", "url": "javascript:void(0)"}],
                  "source_map": {"hd": ["a"], "crrt": ["b", "unknown"], "default": ["a"]}}
        result = read(kidney=kidney)["kidney"]
        self.assertEqual(result["hd"], [["Study A", "https://example.org/"]])
        self.assertEqual(result["crrt"], [["Study B", ""]])
        self.assertNotIn("pd", result)
        self.assertNotIn("bands", result)

    def test_label_date_is_independent_of_clinical_review(self):
        label = {"label": {"effective_time": "20260102", "version": "5"}}
        data = read(label=label)
        self.assertEqual(set(data), {"label"})
        self.assertEqual(data["label"]["date"], "January 2, 2026")
        self.assertEqual(data["label"]["version"], "5")


if __name__ == "__main__":
    unittest.main()
