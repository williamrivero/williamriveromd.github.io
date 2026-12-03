#!/usr/bin/env python3
"""
patch_symptom_widget.py — renalcarematters.com

Installs the floating Symptom-Checker button on every content guide.

The widget source is `assets/symptom-checker-widget.js` — a vanilla-JS floating
44 px round button (stethoscope + gold beacon dot) that opens the symptom checker
in a modal iframe (it self-disables on symptom-checker.html). Edit that file only.

Flyout pilot (Dec 2026): on the guides in PILOT (in the source) the button opens a flyout that reads ONE data
file, data/symptom-checker.json (built from guides/symptom-checker.html by tools/symptom_checker/build_data.py,
checked by tests/symptom-checker-parity.cjs). This script writes its minified, fingerprinted copy
`assets/symptom-widget.<hash>.json` (same immutable `/assets/symptom-widget.*` rule) and fills the file name into
the widget's '__SC_DATA__' placeholder before hashing the script, so a data change also renames the script.

Fingerprinting (Dec 1 2026): this script writes `assets/symptom-widget.<sha1[:10]>.js`
from the source, prunes older copies, and points every eligible guide at it with one
deferred tag just before the final </body>:

    <script src="../assets/symptom-widget.<hash>.js" defer></script>

`_headers` caches `/assets/symptom-widget.*` immutable, so a change reaches every
reader at once (the unhashed source stays on the short `/assets/*` cache; the hashed
name deliberately does not start with `symptom-checker-widget.`, so the immutable rule
can never match the source). Older tags (`symptom-checker-widget.js`, an older hash,
or the legacy broken `../js/` path) are rewritten to the current one (one tag per page).
The tag is inserted before the **last** </body>, so print-popup JS strings like
'</body></html>' are never touched. Idempotent.

Skipped (not narrative guides): the guides index, the symptom checker itself,
calculators (`calc-*` + the calculators index + ckd-dri-calculator), the
pure interpreter/atlas tools (WIDGET_SKIP adds the Atlas radiology/biopsy/video
pages, widget-only, so the share bar and rail keep their own eligibility),
and printable log/blank sheets. The Academy strips it (tools/academy/strip_symptom_widget.py).

Usage:
    python3 patch_symptom_widget.py
    python3 patch_symptom_widget.py --dry-run
    python3 patch_symptom_widget.py --report          # has / stale / none per guide, no writes
    python3 patch_symptom_widget.py --guide hmo-ckd-coverage.html
"""

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[0]))
from tools.asset_retention import prune_asset

import argparse
import hashlib
import re
from pathlib import Path

SRC_NAME = "symptom-checker-widget.js"
# any widget tag, old or new: the unhashed source, a fingerprint, or the legacy broken ../js/ path
TAG_RE = re.compile(r'<script\s+src="[^"]*(?:symptom-checker-widget|symptom-widget\.[0-9a-f]{10})\.js"[^>]*>\s*</script>')
TAG = None   # set by fingerprint()
GOOD = "assets/symptom-"   # substring every widget tag carries (kept for importers)
BROKEN = '../js/symptom-checker-widget.js'

SKIP_EXACT = {
    "why-free.html",  # bespoke signed letter, no floating guide controls
    "index.html", "symptom-checker.html", "calculators.html",
    "ckd-dri-calculator.html", "dyslipidemia-management-tool.html",
    "nephrology-atlas.html", "nephrology-atlas-illustrations.html", "nephrology-atlas-3d.html", "prostate-panel-interpreter.html",
}
SKIP_PREFIX = ("calc-",)
SKIP_SUFFIX = ("-log.html", "-log-blank.html", "-blank.html")
# Widget-only exclusions: Atlas tool pages that are not narrative guides. Kept out of eligible() because
# patch_share_buttons.py / patch_guide_rail.py import eligible() and must keep repointing these pages' rail.
WIDGET_SKIP = {"nephrology-atlas-pathology.html", "nephrology-atlas-radiology.html", "nephrology-atlas-videos.html"}


def find_project_dir(script_path: Path) -> Path:
    for candidate in [script_path.parent, script_path.parent.parent]:
        if (candidate / "guides").is_dir() and (candidate / "index.html").exists():
            return candidate
    raise FileNotFoundError("Cannot find project root. Run from the repo directory.")


def eligible(name: str) -> bool:
    if name in SKIP_EXACT:
        return False
    if name.startswith(SKIP_PREFIX):
        return False
    if name.endswith(SKIP_SUFFIX):
        return False
    return True


def widget_eligible(name: str) -> bool:
    # preview-*.html are internal layout mock-ups: left as their authors made them
    return eligible(name) and name not in WIDGET_SKIP and not name.startswith("preview-")


DATA_SRC = "data/symptom-checker.json"     # built by tools/symptom_checker/build_data.py from guides/symptom-checker.html
PLACEHOLDER = "'__SC_DATA__'"


def stale_data_warning(root: Path) -> None:
    """Warn (never fail: CI has no bs4) when the checker page changed after the flyout data was built."""
    try:
        import json, sys
        sys.path.insert(0, str(root / "tools" / "symptom_checker"))
        from build_data import source_sha1   # needs bs4 only at import of build(); source_sha1 is plain text
        data = json.loads((root / DATA_SRC).read_text(encoding="utf-8"))
        page = (root / "guides" / "symptom-checker.html").read_text(encoding="utf-8")
        if data.get("source_sha1") != source_sha1(page):
            print("  ! guides/symptom-checker.html changed after data/symptom-checker.json was built: run\n"
                  "    python3 tools/symptom_checker/build_data.py && node tests/symptom-checker-parity.cjs")
    except Exception as e:  # pragma: no cover
        print(f"  (flyout data freshness not checked: {e})")


def fingerprint(assets: Path, dry_run: bool) -> str:
    """Write assets/symptom-widget.<hash>.json (the flyout data, minified) and assets/symptom-widget.<hash>.js
    (the source with the data file name filled in), prune older copies; return the tag."""
    import json
    root = assets.parent
    data_raw = json.dumps(json.loads((root / DATA_SRC).read_text(encoding="utf-8")),
                          ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    data_name = f"symptom-widget.{hashlib.sha1(data_raw).hexdigest()[:10]}.json"
    src = (assets / SRC_NAME).read_text(encoding="utf-8")
    if PLACEHOLDER not in src:
        raise SystemExit(f"{SRC_NAME} has lost its {PLACEHOLDER} placeholder")
    raw = src.replace(PLACEHOLDER, f"'{data_name}'", 1).encode("utf-8")
    name = f"symptom-widget.{hashlib.sha1(raw).hexdigest()[:10]}.js"
    if not dry_run:
        for fname, blob in ((data_name, data_raw), (name, raw)):
            out = assets / fname
            if not out.exists() or out.read_bytes() != blob:
                out.write_bytes(blob)
        for old in assets.glob("symptom-widget.*"):
            if old.name not in (name, data_name) and re.fullmatch(r"symptom-widget\.[0-9a-f]{10}\.(js|json)", old.name):
                prune_asset(old)
    stale_data_warning(root)
    return f'<script src="../assets/{name}" defer></script>'


def patch_guide(path: Path, dry_run: bool) -> str:
    if path.name == "why-free.html":
        return "excluded-bespoke-page"
    text = path.read_text(encoding="utf-8")
    found = TAG_RE.findall(text)
    if found:
        if found == [TAG]:
            return "unchanged (current)"
        seen = []  # first tag becomes the current one; duplicates are dropped
        new = TAG_RE.sub(lambda m: "" if seen else (seen.append(1) or TAG), text)
        if not dry_run:
            path.write_text(new, encoding="utf-8")
        return "✓ updated to current fingerprint"
    idx = text.rfind("</body>")
    if idx == -1:
        return "skip (no </body>)"
    text = text[:idx] + TAG + "\n" + text[idx:]
    if not dry_run:
        path.write_text(text, encoding="utf-8")
    return "✓ installed"


def main():
    ap = argparse.ArgumentParser(description="Install the floating symptom-checker button.")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--report", action="store_true", help="list coverage only")
    ap.add_argument("--guide", help="patch a single guide (filename in guides/)")
    args = ap.parse_args()

    project_dir = find_project_dir(Path(__file__).resolve())
    guides_dir = project_dir / "guides"
    global TAG
    TAG = fingerprint(project_dir / "assets", args.dry_run or args.report)
    targets = ([guides_dir / args.guide] if args.guide
               else sorted(guides_dir.glob("*.html")))

    changed, missing = 0, []
    for path in targets:
        if not path.exists():
            print(f"  ! {path.name}: not found"); continue
        if not args.guide and not widget_eligible(path.name):
            continue
        if args.report:
            found = TAG_RE.findall(path.read_text(encoding="utf-8"))
            has = found == [TAG]
            print(f"  {'has  ' if has else ('stale' if found else '——   ')}  {path.name}")
            if not has:
                missing.append(path.name)
            continue
        status = patch_guide(path, args.dry_run)
        if status.startswith("✓"):
            changed += 1
            print(f"  {status}  {path.name}")

    if not args.report:
        verb = "Would update" if args.dry_run else "Updated"
        print(f"\n{verb} {changed} guide(s).")
    elif missing:
        print(f"\n{len(missing)} eligible guide(s) without the current tag (stale = older tag, —— = none).")


if __name__ == "__main__":
    main()
