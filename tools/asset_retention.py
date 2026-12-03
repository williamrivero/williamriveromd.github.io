"""Keep the newest three fingerprints per family OR every version added in 30 days.

Addition dates/order come from git history, never filesystem modification times.
Unknown/untracked assets are retained conservatively. Callers still own dry-run behavior.
"""
from datetime import datetime, timedelta, timezone
from functools import lru_cache
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
FP = re.compile(r"^(.*)\.([0-9a-f]{8,64})\.(css|js|json|jpg|jpeg|png|webp|glb)$")


def family(path):
    m = FP.fullmatch(str(path))
    return (m[1], m[3]) if m else None


@lru_cache(maxsize=1)
def additions():
    """Newest addition first, including files subsequently deleted."""
    raw = subprocess.check_output(
        ['git', 'log', '--all', '--no-renames', '--diff-filter=A', '--format=@%cI', '--name-only', '--',
         'assets', 'drugs', 'images', 'models'], cwd=ROOT, text=True)
    rows = {}
    stamp = None
    for line in raw.splitlines():
        if line.startswith('@'):
            stamp = datetime.fromisoformat(line[1:].replace("Z", "+00:00"))
        elif family(line) and stamp is not None and line not in rows:
            rows[line] = stamp
    return rows


def retained(now=None):
    now = now or datetime.now(timezone.utc)
    cutoff = now - timedelta(days=30)
    groups = {}
    for path, stamp in sorted(additions().items(), key=lambda row: row[1], reverse=True):
        groups.setdefault(family(path), []).append((path, stamp))
    return {path for versions in groups.values()
            for i, (path, stamp) in enumerate(versions)
            if i < 3 or stamp >= cutoff}


def may_prune(path, now=None):
    path = Path(path).resolve()
    try:
        rel = path.relative_to(ROOT).as_posix()
    except ValueError:
        return False
    # Refuse to delete sources, unknown dates, or retained versions.
    return bool(family(rel) and rel in additions() and rel not in retained(now))


def prune_asset(path):
    if may_prune(path):
        Path(path).unlink(missing_ok=True)
        return True
    return False
