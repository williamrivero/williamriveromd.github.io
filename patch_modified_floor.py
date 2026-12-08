#!/usr/bin/env python3
"""
patch_modified_floor.py: no page may say it was modified before it was published.

Why (Dec 8 2026 search check): patch_last_reviewed.py stamps a placeholder
modified date ("<year>-05-01"), and patch_published_time.py later stamped the
real go-live date. On ~760 guides and Academy pages the result was
dateModified 2025-05-01 with datePublished 2026-06-23: a date pair Google
reads as unreliable freshness data.

What it does, per page (guides/, academy/, journal-club/, root pages):
- published = <meta property="article:published_time">, else JSON-LD datePublished.
- If <meta property="article:modified_time"> is older, set it to the published datetime.
- If any JSON-LD "dateModified" is older, set it to the published date
  (date-only values stay date-only).
Newer modified dates (e.g. tools/academy/apply_updates.py) are never touched,
and visible text is never changed. Idempotent.

Usage:
    python3 patch_modified_floor.py            # write
    python3 patch_modified_floor.py --check    # exit 1 if any page needs it
    python3 patch_modified_floor.py --dry-run  # report only
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIRS = ["", "guides", "academy", "journal-club", "clinical-reasoning", "watch", "downloads"]

PUB_META = re.compile(r'<meta property="article:published_time" content="([^"]+)"')
MOD_META = re.compile(r'(<meta property="article:modified_time" content=")([^"]+)(")')
PUB_LD = re.compile(r'"datePublished"\s*:\s*"([^"]+)"')
MOD_LD = re.compile(r'("dateModified"\s*:\s*")([^"]+)(")')


def fix(text: str) -> str:
    pm = PUB_META.search(text)
    pub_full = pm.group(1) if pm else None
    if not pub_full:
        ld = PUB_LD.search(text)
        pub_full = ld.group(1) if ld else None
    if not pub_full or not re.match(r"\d{4}-\d\d-\d\d", pub_full):
        return text
    pub_day = pub_full[:10]
    pub_dt = pub_full if "T" in pub_full else f"{pub_day}T00:00:00+08:00"

    def meta(m: re.Match) -> str:
        return m.group(1) + pub_dt + m.group(3) if m.group(2)[:10] < pub_day else m.group(0)

    def ld(m: re.Match) -> str:
        val = m.group(2)
        if val[:10] >= pub_day:
            return m.group(0)
        return m.group(1) + (pub_dt if "T" in val else pub_day) + m.group(3)

    return MOD_LD.sub(ld, MOD_META.sub(meta, text))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    changed = []
    for d in DIRS:
        for p in sorted((ROOT / d).glob("*.html")):
            text = p.read_text(encoding="utf-8")
            new = fix(text)
            if new != text:
                changed.append(p.relative_to(ROOT).as_posix())
                if not (args.check or args.dry_run):
                    p.write_text(new, encoding="utf-8")
    verb = "would fix" if (args.check or args.dry_run) else "fixed"
    print(f"patch_modified_floor: {verb} {len(changed)} page(s)")
    for c in changed[:10]:
        print("  ", c)
    return 1 if (args.check and changed) else 0


if __name__ == "__main__":
    raise SystemExit(main())
