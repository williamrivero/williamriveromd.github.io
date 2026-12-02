"""Offline regression tests for FDA crawl refresh, provenance and failure behavior."""
from contextlib import redirect_stdout
import builtins
from datetime import datetime, timedelta, timezone
import hashlib
import io
import json
from pathlib import Path
import runpy
import sys
import tempfile
import unittest
import warnings
from unittest.mock import patch
from urllib.error import HTTPError


SCRIPT = Path(__file__).with_name("crawl_ph_fda.py")


def record(brand="Candiva"):
    return {"registration_number": "DRP-8326", "generic_name": "Clotrimazole",
            "brand_name": brand, "dosage_strength_form": "1% w/v Ear Drops"}


class FdaCrawlTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        (self.folder / "cache").mkdir()

    def cache(self, query, data, retrieved=None, legacy=False):
        path = self.folder / "cache" / (hashlib.sha1(query.lower().encode()).hexdigest() + ".json")
        content = data if legacy else {"_cache_schema": 1, "retrieved_at": retrieved, "data": data}
        path.write_text(json.dumps(content))
        return path

    def run_crawl(self, queries, responses=(), extra=()):
        replies = iter(responses)
        opened = []
        original_open = builtins.open

        def tracked_open(*args, **kwargs):
            handle = original_open(*args, **kwargs)
            opened.append(handle)
            return handle

        def urlopen(request, **kwargs):
            reply = next(replies)
            if isinstance(reply, Exception):
                raise reply
            return io.BytesIO(json.dumps(reply).encode())

        argv = [str(SCRIPT), "--out-dir", str(self.folder)]
        if queries is not None:
            argv.extend(["--queries", *queries])
        argv.extend(extra)
        with patch.object(sys, "argv", argv), patch("urllib.request.urlopen", side_effect=urlopen) as network, \
                patch("time.sleep"), patch("builtins.open", side_effect=tracked_open), \
                redirect_stdout(io.StringIO()), warnings.catch_warnings():
            warnings.simplefilter("ignore", ResourceWarning)
            code = 0
            try:
                namespace = runpy.run_path(str(SCRIPT), run_name="__main__")
                namespace["log"].close()
            except SystemExit as exc:
                code = exc.code
            finally:
                for handle in opened:
                    handle.close()
        return code, network.call_count

    def read(self, name):
        return json.loads((self.folder / name).read_text())

    def test_legacy_cache_is_refetched(self):
        self.cache("Candiva", {"cdrr": [record("Old")]}, legacy=True)
        code, calls = self.run_crawl(["Candiva"], [{"cdrr": [record()]}])
        self.assertEqual((code, calls), (0, 1))
        self.assertEqual(self.read("ph-fda-bounded-drugs.json")["DRP-8326"]["brand_name"], "Candiva")
        provenance = self.read("ph-fda-bounded-provenance.json")
        self.assertEqual(provenance["queries"][0]["status"], "fetched")
        self.assertTrue(provenance["products"]["DRP-8326"]["retrieved_at"])

    def test_recent_cache_keeps_original_retrieval_evidence(self):
        retrieved = (datetime.now(timezone.utc) - timedelta(hours=1)).isoformat()
        self.cache("Candiva", {"cdrr": [record()]}, retrieved)
        code, calls = self.run_crawl(["Candiva"])
        self.assertEqual((code, calls), (0, 0))
        provenance = self.read("ph-fda-bounded-provenance.json")
        self.assertEqual(provenance["queries"][0]["status"], "cached")
        self.assertEqual(provenance["products"]["DRP-8326"]["retrieved_at"], retrieved)
        self.assertEqual(provenance["mode"], "bounded")
        self.assertEqual(provenance["completeness"], "not_certified")

    def test_force_refresh_bypasses_recent_cache(self):
        self.cache("Candiva", {"cdrr": [record("Old")]}, datetime.now(timezone.utc).isoformat())
        code, calls = self.run_crawl(["Candiva"], [{"cdrr": [record()]}], ["--cache-max-age-hours", "0"])
        self.assertEqual((code, calls), (0, 1))

    def test_403_fails_without_replacing_snapshot_or_provenance(self):
        names = ["ph-fda-drugs.json", "ph-fda-pipil.json", "ph-fda-vat-exempt.json", "ph-fda-provenance.json"]
        for name in names:
            (self.folder / name).write_text('{"previous": true}\n')
        failure = HTTPError("https://verification.fda.gov.ph/api/search", 403, "Forbidden", {}, None)
        code, calls = self.run_crawl(None, [failure])
        self.assertEqual((code, calls), (1, 1))
        for name in names:
            self.assertEqual((self.folder / name).read_text(), '{"previous": true}\n')
        attempt = self.read("ph-fda-attempt.json")
        self.assertEqual(attempt["queries"][0]["status"], "failed")
        self.assertEqual(attempt["queries"][0]["error"], "HTTP 403")

    def test_same_registration_from_later_fresh_query_replaces_old_record(self):
        code, calls = self.run_crawl(["first", "second"], [{"cdrr": [record("Old")]}, {"cdrr": [record("New")]}])
        self.assertEqual((code, calls), (0, 2))
        self.assertEqual(self.read("ph-fda-bounded-drugs.json")["DRP-8326"]["brand_name"], "New")
        self.assertEqual(self.read("ph-fda-bounded-provenance.json")["conflicts"][0]["registration_number"], "DRP-8326")

    def test_bounded_mode_does_not_expand_generic_words(self):
        code, calls = self.run_crawl(["Candiva", "candiva"], [{"cdrr": [record()]}])
        self.assertEqual((code, calls), (0, 1))
        self.assertEqual(len(self.read("ph-fda-bounded-provenance.json")["queries"]), 1)

    def test_bounded_success_preserves_full_snapshot_and_provenance(self):
        for name in ("ph-fda-drugs.json", "ph-fda-provenance.json"):
            (self.folder / name).write_text('{"full": true}\n')
        code, calls = self.run_crawl(["Candiva"], [{"cdrr": [record()]}])
        self.assertEqual((code, calls), (0, 1))
        for name in ("ph-fda-drugs.json", "ph-fda-provenance.json"):
            self.assertEqual((self.folder / name).read_text(), '{"full": true}\n')
        self.assertIn("DRP-8326", self.read("ph-fda-bounded-drugs.json"))

    def test_bounded_failure_preserves_previous_bounded_snapshot(self):
        for name in ("ph-fda-bounded-drugs.json", "ph-fda-bounded-provenance.json"):
            (self.folder / name).write_text('{"bounded": true}\n')
        failure = HTTPError("https://verification.fda.gov.ph/api/search", 403, "Forbidden", {}, None)
        code, calls = self.run_crawl(["Candiva"], [failure])
        self.assertEqual((code, calls), (1, 1))
        for name in ("ph-fda-bounded-drugs.json", "ph-fda-bounded-provenance.json"):
            self.assertEqual((self.folder / name).read_text(), '{"bounded": true}\n')
        self.assertEqual(self.read("ph-fda-bounded-attempt.json")["queries"][0]["status"], "failed")

    def test_older_cached_query_cannot_replace_newer_fetched_record(self):
        retrieved = (datetime.now(timezone.utc) - timedelta(hours=1)).isoformat()
        self.cache("second", {"cdrr": [record("Old")]}, retrieved)
        code, calls = self.run_crawl(["first", "second"], [{"cdrr": [record("New")]}])
        self.assertEqual((code, calls), (0, 1))
        self.assertEqual(self.read("ph-fda-bounded-drugs.json")["DRP-8326"]["brand_name"], "New")
        self.assertNotEqual(self.read("ph-fda-bounded-provenance.json")["products"]["DRP-8326"]["retrieved_at"], retrieved)

    def test_empty_successful_master_refused_without_replacing_files(self):
        names = ("ph-fda-drugs.json", "ph-fda-pipil.json", "ph-fda-vat-exempt.json", "ph-fda-provenance.json")
        for name in names:
            (self.folder / name).write_text('{"previous": true}\n')
        code, calls = self.run_crawl(None, [{"cdrr": []}] * 30)
        self.assertEqual(code, 1)
        self.assertGreater(calls, 1)
        for name in names:
            self.assertEqual((self.folder / name).read_text(), '{"previous": true}\n')
        failed = [q for q in self.read("ph-fda-attempt.json")["queries"] if q["status"] == "failed"]
        self.assertIn("empty master snapshot", failed[-1]["error"])

    def test_malformed_live_category_rejected_and_preserves_bounded_files(self):
        for name in ("ph-fda-bounded-drugs.json", "ph-fda-bounded-provenance.json"):
            (self.folder / name).write_text('{"previous": true}\n')
        code, calls = self.run_crawl(["Candiva"], [{"cdrr": "unavailable"}] * 4)
        self.assertEqual((code, calls), (1, 4))
        for name in ("ph-fda-bounded-drugs.json", "ph-fda-bounded-provenance.json"):
            self.assertEqual((self.folder / name).read_text(), '{"previous": true}\n')
        self.assertEqual(self.read("ph-fda-bounded-attempt.json")["queries"][0]["status"], "failed")


if __name__ == "__main__":
    unittest.main()
