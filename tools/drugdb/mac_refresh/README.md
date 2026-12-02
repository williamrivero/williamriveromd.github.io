# Weekly Philippine FDA registry review

`refresh_registry.py` prepares a fresh FDA snapshot, a candidate normalized registry, and comparison reports. It never replaces the site's source registry, commits, pushes, or deploys. Promotion is a separate reviewed action.

The prepared LaunchAgent uses the exact calendar **Wednesday at 08:00 Asia/Manila** (`Weekday=3`, `Hour=8`, `Minute=0`), with no polling and no run at login. A successful run leaves a date marker to prevent repetition that date. If launchd delivers a missed calendar event after the Mac wakes later on Wednesday, the runner accepts it after 08:00 that day. It refuses stale delivery on another day; use a manual run then. Failed runs remain logged and wait for a manual retry or the next scheduled Wednesday. The task runs in this logged-in user's launchd domain. This is a local Mac task, not a cloud job.

On December 2, `/etc/localtime` pointed to `Asia/Manila`. `TZ` does not control launchd's calendar: calendar triggers use the host timezone. Before every scheduled run, the runner verifies that `/etc/localtime` still resolves to `Asia/Manila`. If the host timezone changes, it exits with an error in `launchd-error.log` before using the network or writing a candidate. Restore Manila or revise the task before enabling it in another host timezone.

## Files and output

- `com.renalcarematters.registry-refresh.plist`: prepared LaunchAgent; not installed by creating this file.
- `refresh_registry.py`: runner, with a nonblocking filesystem lock.
- `test_refresh_registry.py`: offline tests with a synthetic FDA fixture and a mock HTTP failure.

Each invocation uses a new directory under:

`~/Downloads/Codex Handoffs Dec 2/registry-refresh/YYYY-MM-DD/HHMMSS-<unique>/`

It contains `refresh.log`, `status.json`, copied exact scripts and their SHA-256 fingerprints, a copied baseline registry, `fda-snapshot/`, `candidate/`, `baseline-vs-fda.json`, and `candidate-vs-fda.json`. The baseline comparison identifies additions/missing records and changed fields; a record absent from a snapshot is not automatically deregistered. All reports explicitly withhold completeness certification. Existing source retrieval/verification dates are never replaced by the runner's execution date.

The crawler runs with a fresh cache and `--cache-max-age-hours 0`. If crawling fails or the master is empty, the pipeline stops and the run log/status remain available. It does not fall back to old FDA responses and claim a successful refresh. Candidate build and audit run only after a successful crawl. A lock prevents overlap, including a long crawl still running when a manual invocation occurs.

## Before installation

The plist points to the durable `review` worktree and the installed runner at `~/Library/Application Support/RenalCareMatters/RegistryRefresh/refresh_registry.py`, using absolute paths. Keep the worktree available, or update the plist to the chosen permanent source checkout. Copy the prepared runner to that Application Support directory before loading the LaunchAgent. The runner copies only four drug-data scripts before running them and copies source registry shards for a stable comparison baseline. The checkout must contain the guarded versions of the crawler/importer and `audit_registry.py`/`formulations.py`.

The configured Python is `/usr/bin/python3`; it must support Python 3.9+ and `zoneinfo`. No third-party packages are required. Create the report root before loading the plist so launchd can open its log files. A first live run is needed to establish FDA reachability from this Mac. An offline dry run does not establish reachability.

Installation requires writing `~/Library/LaunchAgents/com.renalcarematters.registry-refresh.plist` and loading it into this user's launchd domain. The parent task handles that permissioned step. Install the runner in Application Support and the plist in LaunchAgents first; keep the referenced source checkout available. The outer preparation folder is not the installed runner location.

## Validation and manual use

From this folder, run:

```
/usr/bin/python3 -m unittest test_refresh_registry.py -v
/usr/bin/plutil -lint com.renalcarematters.registry-refresh.plist
```

Create a no-network plan with outputs in an authorized directory:

```
/usr/bin/python3 refresh_registry.py --source-worktree /absolute/path/to/review --report-root /absolute/path/to/dry-run-reports --dry-run
```

A manual live review run uses the same command without `--dry-run`. Add `--scheduled` only for calendar invocations; manual invocations can run on any day and always use a new run directory. The crawler has a 12-hour limit, configurable with `--crawl-timeout`; candidate build and each audit have 10-minute limits. Inspect `status.json` and `refresh.log` if the command exits nonzero. The `ready_for_review` status means a candidate exists, not that the FDA registry is exhaustive or that publication has occurred.

To disable an installed agent, use `launchctl bootout gui/<uid> ~/Library/LaunchAgents/com.renalcarematters.registry-refresh.plist`. Remove the installed plist only after unloading it. Report artifacts are retained for comparison; no automatic cleanup is performed.
