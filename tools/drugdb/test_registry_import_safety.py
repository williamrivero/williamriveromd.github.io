"""Importer failure preserves output, and imported provenance is never invented."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).with_name("build_registry.py")


class RegistryImportSafetyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.crawl = root / "crawl"
        self.output = root / "output"
        self.crawl.mkdir()
        (self.output / "registry").mkdir(parents=True)
        self.previous = {
            "registry/c.json": '[{"registration_number":"OLD"}]\n',
            "generics.json": '{"previous":true}\n',
            "_dispensing_flags.json": '[]\n',
        }
        for name, data in self.previous.items():
            (self.output / name).write_text(data)

    def run_import(self, rows, provenance=None):
        (self.crawl / "ph-fda-drugs.json").write_text(json.dumps(rows))
        if provenance is not None:
            (self.crawl / "ph-fda-provenance.json").write_text(json.dumps(provenance))
        return subprocess.run([sys.executable, str(SCRIPT), "--crawl-dir", str(self.crawl),
                               "--out-dir", str(self.output)], capture_output=True, text=True)

    def assert_preserved(self):
        self.assertEqual({str(path.relative_to(self.output)): path.read_text()
                          for path in self.output.rglob("*.json")}, self.previous)

    @staticmethod
    def row(generic="Clotrimazole"):
        return {"generic_name": generic, "brand_name": "Candiva", "classification": "Prescription Drug (Rx)",
                "dosage_strength_form": "1% w/v Ear Drops"}

    def test_empty_master_preserves_existing_shards_and_metadata(self):
        result = self.run_import({})
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("zero human drug products", result.stderr)
        self.assert_preserved()

    def test_all_veterinary_input_preserves_existing_shards(self):
        result = self.run_import({"VR-123": self.row()})
        self.assertNotEqual(result.returncode, 0)
        self.assert_preserved()

    def test_no_normalizable_ingredients_preserves_existing_shards(self):
        result = self.run_import({"DRP-8326": self.row("")})
        self.assertNotEqual(result.returncode, 0)
        self.assert_preserved()

    def test_bounded_provenance_cannot_replace_master(self):
        result = self.run_import({"DRP-8326": self.row()}, {"mode": "bounded", "queries": []})
        self.assertNotEqual(result.returncode, 0)
        self.assert_preserved()

    def test_failed_provenance_cannot_replace_master(self):
        result = self.run_import({"DRP-8326": self.row()},
                                 {"mode": "enumeration", "queries": [{"status": "failed"}]})
        self.assertNotEqual(result.returncode, 0)
        self.assert_preserved()

    def test_legacy_snapshot_has_no_invented_retrieval_or_verification(self):
        result = self.run_import({"DRP-8326": self.row()})
        self.assertEqual(result.returncode, 0, result.stderr)
        row = json.loads((self.output / "registry/c.json").read_text())[0]
        self.assertIn("DRP-8326", row["source_url"])
        for field in ("retrieved_at", "verified_at", "fetched_at"):
            self.assertNotIn(field, row)
            self.assertNotIn(field, row["formulation"]["provenance"])

    def test_observation_timestamp_preserved_without_verification_claim(self):
        observed = "2026-11-20T04:30:00+00:00"
        result = self.run_import({"DRP-8326": self.row()}, {
            "mode": "enumeration", "queries": [{"status": "cached", "retrieved_at": observed}],
            "products": {"DRP-8326": {"retrieved_at": observed}}})
        self.assertEqual(result.returncode, 0, result.stderr)
        row = json.loads((self.output / "registry/c.json").read_text())[0]
        self.assertEqual(row["retrieved_at"], observed)
        self.assertEqual(row["formulation"]["provenance"]["retrieved_at"], observed)
        self.assertNotIn("verified_at", row)
        self.assertNotIn("verified_at", row["formulation"]["provenance"])


if __name__ == "__main__":
    unittest.main()
