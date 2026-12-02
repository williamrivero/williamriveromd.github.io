#!/usr/bin/env python3
"""Prepare a Philippine FDA registry refresh for review. Never publish or modify source data."""
import argparse
from datetime import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import uuid
from zoneinfo import ZoneInfo

MANILA = ZoneInfo("Asia/Manila")
SCRIPTS = ("crawl_ph_fda.py", "build_registry.py", "audit_registry.py", "formulations.py")
DEFAULT_REPORT_ROOT = Path.home() / "Downloads/Codex Handoffs Dec 2/registry-refresh"


def timestamp():
    return datetime.now(MANILA).isoformat(timespec="seconds")


def in_scheduled_window(now):
    """Wednesday from 08 Manila; allow launchd wake-up catch-up that day."""
    local = now.astimezone(MANILA)
    return local.weekday() == 2 and local.hour >= 8


def host_timezone_is_manila():
    """launchd calendar uses the Mac timezone, not a process TZ environment variable."""
    try:
        return str(Path("/etc/localtime").resolve()).endswith("/Asia/Manila")
    except OSError:
        return False


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_command(step, command, run_dir, log, timeout):
    log.write("\n" + timestamp() + " " + step + "\n" + json.dumps(command) + "\n")
    log.flush()
    env = dict(os.environ, TZ="Asia/Manila", PYTHONDONTWRITEBYTECODE="1")
    subprocess.run(command, cwd=str(run_dir), env=env, stdout=log,
                   stderr=subprocess.STDOUT, check=True, timeout=timeout)


def run_refresh(source_worktree, report_root, dry_run=False, scheduled=False,
                now=None, executor=run_command, crawl_timeout=43200):
    source = Path(source_worktree).resolve()
    root = Path(report_root).expanduser().resolve()
    now = now or datetime.now(MANILA)
    if scheduled and not host_timezone_is_manila():
        result = {"status": "failed", "finished_at": timestamp(),
                  "error": "Scheduled refresh refused: Mac timezone is not Asia/Manila. Restore Asia/Manila or revise the launchd calendar before enabling the task.",
                  "source_registry_modified": False, "published": False}
        # launchd captures this message even if the report directory is unavailable.
        print(json.dumps(result), file=sys.stderr)
        return result
    if scheduled and not in_scheduled_window(now):
        return {"status": "skipped", "reason": "Outside Wednesday after 08:00 Asia/Manila"}
    # Keep outputs outside the source worktree, even when a caller overrides paths.
    if root == source or source in root.parents:
        raise ValueError("Report directory must be outside the source worktree")
    root.mkdir(parents=True, exist_ok=True)
    date = now.astimezone(MANILA).strftime("%Y-%m-%d")
    completion = root / ("completed-" + date + ".json")
    with (root / ".refresh.lock").open("a+") as lock:
        try:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return {"status": "skipped", "reason": "Another registry refresh is running"}
        if scheduled and completion.exists() and not dry_run:
            return {"status": "skipped", "reason": "This Manila date already completed", "completion": str(completion)}
        run_dir = root / date / (now.astimezone(MANILA).strftime("%H%M%S") + "-" + uuid.uuid4().hex[:8])
        run_dir.mkdir(parents=True)
        status = {"status": "preparing", "started_at": timestamp(), "source_worktree": str(source),
                  "run_directory": str(run_dir), "dry_run": dry_run,
                  "source_registry_modified": False, "published": False,
                  "completeness_certified": False}
        write_json(run_dir / "status.json", status)
        with (run_dir / "refresh.log").open("w") as log:
            try:
                scripts = run_dir / "scripts"
                scripts.mkdir()
                code_source = source / "tools/drugdb"
                for name in SCRIPTS:
                    shutil.copy2(code_source / name, scripts / name)
                baseline = run_dir / "baseline/registry"
                baseline.mkdir(parents=True)
                source_registry = source / "data/drugs/registry"
                shards = sorted(source_registry.glob("*.json"))
                if not shards:
                    raise ValueError("Source registry contains no shards")
                for path in shards:
                    shutil.copy2(path, baseline / path.name)
                manifest = {"scripts": {name: sha256(scripts / name) for name in SCRIPTS},
                            "baseline_registry": {path.name: sha256(baseline / path.name) for path in shards}}
                write_json(run_dir / "input-fingerprints.json", manifest)
                crawl = run_dir / "fda-snapshot"
                candidate = run_dir / "candidate"
                crawl.mkdir()
                candidate.mkdir()
                commands = [
                    ("crawl", [sys.executable, str(scripts / "crawl_ph_fda.py"), "--out-dir", str(crawl), "--cache-max-age-hours", "0"], crawl_timeout),
                    ("build_candidate", [sys.executable, str(scripts / "build_registry.py"), "--crawl-dir", str(crawl), "--out-dir", str(candidate)], 600),
                    ("audit_baseline", [sys.executable, str(scripts / "audit_registry.py"), "--registry-dir", str(baseline), "--fda-snapshot", str(crawl / "ph-fda-drugs.json"), "--out", str(run_dir / "baseline-vs-fda.json")], 600),
                    ("audit_candidate", [sys.executable, str(scripts / "audit_registry.py"), "--registry-dir", str(candidate / "registry"), "--fda-snapshot", str(crawl / "ph-fda-drugs.json"), "--out", str(run_dir / "candidate-vs-fda.json")], 600),
                ]
                write_json(run_dir / "command-plan.json", [{"step": step, "command": command, "timeout_seconds": timeout}
                                                          for step, command, timeout in commands])
                if dry_run:
                    status.update(status="dry_run", note="No commands executed; no network access or FDA verification performed.")
                else:
                    for step, command, timeout in commands:
                        status.update(status="running", step=step)
                        write_json(run_dir / "status.json", status)
                        executor(step, command, run_dir, log, timeout)
                    for path in shards:
                        if not path.exists() or sha256(path) != manifest["baseline_registry"][path.name]:
                            raise RuntimeError("Source registry changed during refresh; review its baseline before promotion")
                    status.update(status="ready_for_review", step="complete",
                                  note="Candidate and reconciliation reports only. No source registry replacement, commit, push or deployment performed.")
                status["finished_at"] = timestamp()
                write_json(run_dir / "status.json", status)
                if scheduled and not dry_run:
                    write_json(completion, status)
                return status
            except Exception as exc:
                status.update(status="failed", finished_at=timestamp(), error=type(exc).__name__ + ": " + str(exc))
                log.write("\nFAILED " + status["error"] + "\n")
                log.flush()
                write_json(run_dir / "status.json", status)
                return status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-worktree", required=True, type=Path)
    parser.add_argument("--report-root", type=Path, default=DEFAULT_REPORT_ROOT)
    parser.add_argument("--scheduled", action="store_true", help="Manila-host guard; Wednesday after 08; skip after successful completion that date")
    parser.add_argument("--dry-run", action="store_true", help="Copy source evidence and write command plan; never execute commands or use network")
    parser.add_argument("--crawl-timeout", type=int, default=43200)
    args = parser.parse_args()
    result = run_refresh(args.source_worktree, args.report_root, args.dry_run, args.scheduled, crawl_timeout=args.crawl_timeout)
    print(json.dumps(result, ensure_ascii=False))
    return 1 if result["status"] == "failed" else 0


if __name__ == "__main__":
    sys.exit(main())
