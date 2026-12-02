"""Offline scheduler/runner safety tests; live FDA requests are never made."""
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import refresh_registry as runner


WORKTREE = Path(__file__).resolve().parents[3]


class RefreshRunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        timezone_guard = patch.object(runner, "host_timezone_is_manila", return_value=True)
        timezone_guard.start()
        self.addCleanup(timezone_guard.stop)
        root = Path(self.temp.name)
        self.source = root / "source"
        self.reports = root / "reports"
        tools = self.source / "tools/drugdb"
        tools.mkdir(parents=True)
        for name in runner.SCRIPTS:
            shutil.copy2(WORKTREE / "tools/drugdb" / name, tools / name)
        registry = self.source / "data/drugs/registry"
        registry.mkdir(parents=True)
        row = dict(registration_number="DRP-8326", generic_name="Clotrimazole", generic_slug="clotrimazole",
                   brand_name="Candiva", dosage_strength_form="1% w/v Ear Drops", pi_links=[],
                   ingredients=["clotrimazole"], classification="Prescription Drug (Rx)")
        (registry / "c.json").write_text(json.dumps([row]))
        self.before = self.source_bytes()
        self.steps = []

    def source_bytes(self):
        return {str(path.relative_to(self.source)): path.read_bytes() for path in self.source.rglob("*") if path.is_file()}

    def fixture_executor(self, step, command, run_dir, log, timeout):
        self.steps.append(step)
        if step == "crawl":
            output = Path(command[command.index("--out-dir") + 1])
            row = dict(registration_number="DRP-8326", generic_name="Clotrimazole", brand_name="Candiva",
                       dosage_strength_form="1% w/v Ear Drops", classification="Prescription Drug (Rx)")
            (output / "ph-fda-drugs.json").write_text(json.dumps({"DRP-8326": row}))
            (output / "ph-fda-provenance.json").write_text(json.dumps({
                "mode": "enumeration", "queries": [{"status": "fetched"}],
                "products": {"DRP-8326": {"retrieved_at": "2026-12-09T00:00:00+00:00"}}}))
        else:
            runner.run_command(step, command, run_dir, log, timeout)

    def test_dry_run_never_executes_any_command(self):
        def forbidden(*args):
            self.fail("Dry run attempted command execution")
        result = runner.run_refresh(self.source, self.reports, dry_run=True, executor=forbidden)
        self.assertEqual(result["status"], "dry_run")
        plan = json.loads((Path(result["run_directory"]) / "command-plan.json").read_text())
        self.assertEqual(len(plan), 4)
        self.assertIn("--cache-max-age-hours", plan[0]["command"])
        self.assertEqual(self.source_bytes(), self.before)

    def test_offline_fixture_builds_candidate_and_both_reports_without_source_changes(self):
        result = runner.run_refresh(self.source, self.reports, executor=self.fixture_executor)
        self.assertEqual(result["status"], "ready_for_review", result)
        folder = Path(result["run_directory"])
        self.assertTrue((folder / "candidate/registry/c.json").exists())
        for name in ("baseline-vs-fda.json", "candidate-vs-fda.json"):
            self.assertFalse(json.loads((folder / name).read_text())["completeness_certified"])
        self.assertEqual(self.steps, ["crawl", "build_candidate", "audit_baseline", "audit_candidate"])
        self.assertEqual(self.source_bytes(), self.before)

    def test_mock_fda_failure_stops_before_candidate_and_preserves_source(self):
        def failure(step, command, run_dir, log, timeout):
            self.steps.append(step)
            log.write("Mock FDA HTTP 403\n")
            raise subprocess.CalledProcessError(1, command)
        result = runner.run_refresh(self.source, self.reports, executor=failure)
        self.assertEqual(result["status"], "failed")
        self.assertEqual(self.steps, ["crawl"])
        folder = Path(result["run_directory"])
        self.assertIn("Mock FDA HTTP 403", (folder / "refresh.log").read_text())
        self.assertFalse((folder / "candidate/registry").exists())
        self.assertEqual(self.source_bytes(), self.before)

    def test_schedule_uses_manila_even_when_now_is_utc(self):
        self.assertTrue(runner.in_scheduled_window(datetime(2026, 12, 9, 0, 0, tzinfo=timezone.utc)))
        self.assertTrue(runner.in_scheduled_window(datetime(2026, 12, 9, 1, 0, tzinfo=timezone.utc)))
        self.assertFalse(runner.in_scheduled_window(datetime(2026, 12, 8, 23, 59, tzinfo=timezone.utc)))
        result = runner.run_refresh(self.source, self.reports, scheduled=True,
                                    now=datetime(2026, 12, 8, 0, 0, tzinfo=timezone.utc))
        self.assertEqual(result["status"], "skipped")
        self.assertFalse(self.reports.exists())

    def test_successful_scheduled_date_deduplicates_repeat_invocation(self):
        now = datetime(2026, 12, 9, 0, 0, tzinfo=timezone.utc)
        first = runner.run_refresh(self.source, self.reports, scheduled=True, now=now, executor=self.fixture_executor)
        self.assertEqual(first["status"], "ready_for_review", first)
        result = runner.run_refresh(self.source, self.reports, scheduled=True, now=now, executor=self.fixture_executor)
        self.assertEqual(result["status"], "skipped")
        self.assertIn("already completed", result["reason"])
        self.assertEqual(len(self.steps), 4)

    def test_lock_prevents_concurrent_refresh(self):
        self.reports.mkdir()
        with (self.reports / ".refresh.lock").open("a+") as lock:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            result = runner.run_refresh(self.source, self.reports, executor=self.fixture_executor)
        self.assertEqual(result["status"], "skipped")
        self.assertEqual(self.steps, [])

    def test_report_path_inside_source_refused(self):
        with self.assertRaises(ValueError):
            runner.run_refresh(self.source, self.source / "reports", dry_run=True)

    def test_host_timezone_change_refuses_scheduled_run_before_execution(self):
        with patch.object(runner, "host_timezone_is_manila", return_value=False):
            result = runner.run_refresh(self.source, self.reports, scheduled=True,
                                        now=datetime(2026, 12, 9, 0, 0, tzinfo=timezone.utc),
                                        executor=self.fixture_executor)
        self.assertEqual(result["status"], "failed")
        self.assertIn("Mac timezone", result["error"])
        self.assertEqual(self.steps, [])
        self.assertFalse(self.reports.exists())


if __name__ == "__main__":
    unittest.main()
