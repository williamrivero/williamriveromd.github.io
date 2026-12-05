#!/usr/bin/env python3
"""Install the universal option C Share first component and its current fingerprint.

Native-capable browsers: one teal Share primary, neutral Copy link, four app
shortcuts and expandable More. Without native sharing: Copy link and all seven
apps. The same renderer serves page blocks, contextual links and rail drawers.
prepare_document() lets generators retain the tag and flow reservation before
calculating offline content hashes. --report audits all covered public families;
--dry-run previews changes, and --guide targets a guide. No page-specific share
markup or network logic should be authored outside assets/share-buttons.js.
"""

import argparse
import hashlib
from functools import lru_cache
from tools.asset_retention import prune_asset
import re
from pathlib import Path

from patch_symptom_widget import eligible as _guide_eligible, find_project_dir

# Calculators get the share bar too (Nov 17 2026): every calc-* page, the calculators index and the
# CKD DRI calculator. Other tools (index, symptom checker, atlas/interpreters, printable logs) stay excluded.
CALC_EXTRA = {"calculators.html", "ckd-dri-calculator.html"}


def eligible(name: str) -> bool:
    return _guide_eligible(name) or name.startswith("calc-") or name in CALC_EXTRA

TAG = '<script src="../assets/share-buttons.js" defer></script>'
MARK = "assets/share-buttons"
SRC_RE = re.compile(r'(?P<prefix>(?:\.\./|/)?assets/)share-buttons(?:\.[0-9a-f]{10})?\.js(?:\?[^"\s<>]*)?')


@lru_cache(maxsize=1)
def asset_name() -> str:
    raw = (Path(__file__).resolve().parent / "assets/share-buttons.js").read_bytes()
    return f"share-buttons.{hashlib.sha1(raw).hexdigest()[:10]}.js"


def fingerprint(root: Path, dry_run: bool) -> str:
    name = asset_name()
    if not dry_run:
        (root / "assets" / name).write_bytes((root / "assets/share-buttons.js").read_bytes())
        for old in (root / "assets").glob("share-buttons.*.js"):
            if old.name != name and re.fullmatch(r"share-buttons\.[0-9a-f]{10}\.js", old.name):
                prune_asset(old)
    worker = root / "drugs/sw.js"
    if worker.exists():
        old = worker.read_text(encoding="utf-8")
        new = re.sub(r'/assets/share-buttons\.[0-9a-f]{10}\.js', '/assets/' + name, old)
        if new != old:
            versionless = re.sub(r"var V='[^']+';", "var V='';", new, count=1)
            version = hashlib.sha1(versionless.encode()).hexdigest()[:10]
            new = re.sub(r"var V='[^']+';", "var V='" + version + "';", new, count=1)
            if not dry_run:
                worker.write_text(new, encoding="utf-8")
    return name


def prepare_document(text: str, reserve: bool = True) -> str:
    """Shared generator hook: current tag first in head, plus capability-sized flow reservation."""
    head = re.search(r'<head\b[^>]*>', text, re.I)
    if not head:
        return text
    text = re.sub(r'<script\b[^>]*\bsrc="[^"<>]*assets/share-buttons(?:\.[0-9a-f]{10})?\.js(?:\?[^"<>]*)?"[^>]*></script>\n?', "", text)
    head = re.search(r'<head\b[^>]*>', text, re.I)
    tag = '<script src="/assets/' + asset_name() + '" defer></script>'
    text = text[:head.end()] + "\n" + tag + text[head.end():]
    if "assets/why-free-letter." in text:
        for ext in ("css", "js"):
            source = Path(__file__).resolve().parent / "assets" / ("why-free-letter." + ext)
            version = hashlib.sha1(source.read_bytes()).hexdigest()[:10]
            text = re.sub(r"(assets/why-free-letter\." + ext + r")(?:\?v=[^\"<>\s]+)?", lambda m: m[1] + "?v=" + version, text)
    if reserve:
        from patch_share_slot import patch
        text, _ = patch(text)
    return text


def patch_guide(path: Path, dry_run: bool) -> str:
    old = path.read_text(encoding="utf-8")
    new = prepare_document(old)
    if new == old:
        return "unchanged (already installed)"
    if not dry_run:
        path.write_text(new, encoding="utf-8")
    return "✓ shared component installed/refreshed"


PUBLIC_DIRS = {"guides", "academy", "journal-club", "paratus", "drugs", "atlas", "watch", "downloads", "kidney-care"}
LEGACY_RE = re.compile(r'xpl-share|vi-share|vlb-share|w-share-link|data-letter-share|data-act="share"|navigator\.share|sharer\.php|share-offsite')


def page_covered(path: Path, root: Path, text: str) -> bool:
    rel = path.relative_to(root)
    if rel.parts[0] in {".git", "tools", "docs", "images", "assets", "data", "brand", "videos"}:
        return False
    if not re.search(r'<head\b', text, re.I) or 'http-equiv="refresh"' in text.lower():
        return False
    if SRC_RE.search(text) or LEGACY_RE.search(text):
        return True
    if rel.as_posix() == "index.html":
        return True
    if rel.parts[0] in PUBLIC_DIRS and (path.name == "index.html" or rel.parts[0] in {"academy", "paratus", "atlas", "watch"}):
        return not re.search(r'(?:-draft|offline| 2)\.html$',path.name)
    return rel.parts[0] == "guides" and eligible(path.name)


def main() -> None:
    ap = argparse.ArgumentParser(description="Install the share bar on every content guide.")
    ap.add_argument("--dry-run", action="store_true", help="preview without writing")
    ap.add_argument("--report", action="store_true", help="list guides missing the share bar")
    ap.add_argument("--guide", help="patch a single guide (filename in guides/)")
    args = ap.parse_args()

    root = find_project_dir(Path(__file__).resolve())
    name = fingerprint(root, args.dry_run or args.report)
    global TAG
    TAG = f'<script src="../assets/{name}" defer></script>'
    guides_dir = root / "guides"
    if args.guide:
        files = [guides_dir / args.guide]
    else:
        files = sorted(p for p in root.rglob("*.html") if page_covered(p, root, p.read_text(encoding="utf-8")))

    if args.report:
        missing = [p.name for p in files if f"assets/{name}" not in p.read_text(encoding="utf-8")]
        print(f"{len(files) - len(missing)}/{len(files)} covered pages have the current shared component.")
        for name in missing:
            print(f"  missing: {name}")
        return

    counts = {}
    for p in files:
        result = patch_guide(p, args.dry_run)
        counts[result] = counts.get(result, 0) + 1
        if result != "unchanged (already installed)":
            print(f"{p.name}: {result}")
    summary = ", ".join(f"{v} {k}" for k, v in sorted(counts.items()))
    print(("[dry-run] " if args.dry_run else "") + summary)


if __name__ == "__main__":
    main()
