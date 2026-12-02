"""Regression checks for retaining indexed labels for PH routes and dosage forms."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import fetch_fda_labels as fetch
from fetch_fda_labels import Collector, build_record, merge_formulation_proposals


def label(sid, route, form, application="NDA000001"):
    return {
        "set_id": sid, "id": sid, "effective_time": "20261125", "version": "1",
        "openfda": {"route": [route], "product_type": ["HUMAN PRESCRIPTION DRUG"],
                    "brand_name": ["Test"], "generic_name": ["Test"],
                    "substance_name": ["TEST"], "application_number": [application],
                    "manufacturer_name": ["Test Pharmaceuticals"]},
        "dosage_forms_and_strengths": [form],
        "dosage_and_administration": [f"Product-specific instructions for {sid}."],
    }


class FormulationLabelTests(unittest.TestCase):
    def collector(self, overrides=None):
        return Collector({"test": {"ingredients": ["test"]}}, "innovator",
                         {"test": {"oral": 10, "otic": 1}},
                         {"test": {"oral_ir": 8, "oral_er": 2, "otic": 1}}, overrides)

    def test_multi_route_candidates_are_proposals_until_explicitly_pinned(self):
        col = self.collector()
        oral = label("oral", "ORAL", "100 mg tablet")
        er = label("er", "ORAL", "100 mg extended-release tablet")
        ear_old = label("ear-old", "AURICULAR (OTIC)", "Ear drops", "ANDA000010")
        ear = label("ear", "AURICULAR (OTIC)", "Ear drops")
        skin = label("skin", "TOPICAL", "Cream")
        for candidate in (oral, er, ear_old, ear, skin):
            col.add("test", candidate)
        self.assertEqual(col.result("test")[0]["set_id"], "oral")
        alts = col.alternates("test")
        self.assertEqual(alts, [])
        proposals = col.proposed_alternates("test")
        self.assertEqual({p["label"]["set_id"] for p in proposals}, {"er", "ear"})
        self.assertTrue(all(p["requires_pin"] for p in proposals))
        self.assertTrue(all("sections" not in p for p in proposals))
        record = build_record("test", {"ingredients": ["test"]}, oral, 5, "innovator",
                              alternates=alts)
        self.assertNotIn("alternate_labels", record)
        pinned = self.collector({"test": {"alternates": [p["suggested_override"] for p in proposals]}})
        for candidate in (oral, er, ear_old, ear, skin):
            pinned.add("test", candidate)
        pinned_record = build_record("test", {"ingredients": ["test"]}, oral, 5, "innovator",
                                     alternates=pinned.alternates("test"))
        self.assertEqual({a["set_id"] for a in pinned_record["alternate_labels"]}, {"er", "ear"})
        self.assertEqual(pinned.proposed_alternates("test"), [])

    def test_curated_alternate_wins_and_duplicate_set_ids_are_suppressed(self):
        criterion = {"set_id": "curated-ear"}
        col = self.collector({"test": {"primary": [{"set_id": "oral"}], "alternates": [
            {"role": "otic", "criteria": [criterion]},
            {"role": "same-ear", "criteria": [criterion]},
            {"role": "same-primary", "criteria": [{"set_id": "oral"}]},
        ]}})
        for candidate in (label("oral", "ORAL", "Tablet"),
                          label("curated-ear", "AURICULAR (OTIC)", "Ear drops", "ANDA000010"),
                          label("auto-ear", "AURICULAR (OTIC)", "Ear drops")):
            col.add("test", candidate)
        alts = col.alternates("test")
        self.assertEqual(len(alts), 1)
        self.assertEqual(alts[0][0]["role"], "otic")
        self.assertEqual(alts[0][1]["set_id"], "curated-ear")
        self.assertEqual(alts[0][2], criterion)
        self.assertEqual(col.proposed_alternates("test"), [])

    def test_pinned_none_suppresses_all_labels(self):
        col = self.collector({"test": {"none": True, "alternates": [
            {"role": "otic", "criteria": [{"set_id": "ear"}]}]}})
        col.add("test", label("ear", "AURICULAR (OTIC)", "Ear drops"))
        self.assertIsNone(col.result("test")[0])
        self.assertEqual(col.alternates("test"), [])
        self.assertEqual(col.proposed_alternates("test"), [])

    def test_unindexed_fallback_does_not_create_automatic_alternates(self):
        col = self.collector()
        col.add("test", label("oral", "ORAL", "Tablet"))
        col.add("test", label("weak-ear", "AURICULAR (OTIC)", "Ear drops"), fallback=True)
        self.assertEqual(col.alternates("test"), [])
        self.assertEqual(col.proposed_alternates("test"), [])


class ProposalManifestTests(unittest.TestCase):
    def proposal(self, slug, sid):
        return {"slug": slug, "label": {"set_id": sid}, "requires_pin": True}

    def test_partial_run_preserves_other_slugs_and_failed_slugs(self):
        previous = {"proposals": [self.proposal("other", "keep"),
                                  self.proposal("failed", "old"), self.proposal("test", "stale")]}
        result = merge_formulation_proposals(previous, [self.proposal("test", "new"),
                                                       self.proposal("failed", "partial-result")],
                                              {"test", "failed"}, {"failed"}, True, "now")
        self.assertEqual([(p["slug"], p["label"]["set_id"]) for p in result["proposals"]],
                         [("failed", "old"), ("other", "keep"), ("test", "new")])
        self.assertEqual(result["count"], 3)

    def test_full_run_removes_resolved_candidates_but_preserves_failures(self):
        previous = {"proposals": [self.proposal("failed", "keep"),
                                  self.proposal("test", "resolved"), self.proposal("removed", "old")]}
        result = merge_formulation_proposals(previous, [], {"test", "failed"}, {"failed"}, False, "now")
        self.assertEqual(result["proposals"], [self.proposal("failed", "keep")])

    def test_main_persists_proposals_when_primary_record_is_unchanged(self):
        oral = label("oral", "ORAL", "100 mg tablet")
        ear = label("ear", "AURICULAR (OTIC)", "Ear drops")
        generics = {"test": {"ingredients": ["test"]}}
        routes, forms = {"test": {"oral": 10, "otic": 1}}, {"test": {"oral_ir": 10, "otic": 1}}

        def collect(generics, col, args):
            col.add("test", oral)
            col.add("test", ear)

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            gpath = root / "generics.json"
            gpath.write_text(json.dumps(generics))
            primary_path = root / "test.json"
            primary_path.write_text(json.dumps(build_record("test", generics["test"], oral, 2, "innovator")))
            before = primary_path.read_bytes()
            argv = ["fetch_fda_labels.py", "--generics-file", str(gpath), "--out-dir", str(root),
                    "--source", "api", "--overrides", ""]
            with patch("sys.argv", argv), patch.object(fetch, "run_api", collect), \
                    patch.object(fetch, "load_ph_profile", return_value=(routes, forms)), patch("builtins.print"):
                self.assertEqual(fetch.main(), 0)
            self.assertEqual(primary_path.read_bytes(), before)
            document = json.loads((root / "_formulation_proposals.json").read_text())
            self.assertEqual(document["proposals"][0]["label"]["set_id"], "ear")
            self.assertNotIn("sections", document["proposals"][0])


if __name__ == "__main__":
    unittest.main()
