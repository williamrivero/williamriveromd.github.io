#!/usr/bin/env python3
"""
patch_share_buttons.py — renalcarematters.com

Installs the journal-style share bar (`assets/share-buttons.js`) on every
content guide. Guides load it with a single deferred <script> tag placed just
before the final </body>:

    <script src="../assets/share-buttons.js" defer></script>

The script renders, at load time:
  - a compact icon row (Facebook, X, LinkedIn, Bluesky, WhatsApp, Viber on
    all devices, Email, plus the phone's own share sheet) under the hero
    byline (.hero-meta), and
  - a labeled icon row and URL / Copy field where the guide content ends (before the
    glossary, else the references accordion, else the signature card).

All markup and styles come from the JS (scoped .rcm-share classes), so nothing
is written into the guide body and patch_master_css.py never clobbers it.

Eligibility is the same as the floating Symptom-Checker widget (narrative
guides only — no index, calculators, interpreter/atlas tools, or printable
logs); the rule set is imported from patch_symptom_widget.py so the two stay
in lockstep.

Fingerprints the source and repoints existing tags throughout the site.
Idempotent: a page with the current fingerprint is skipped. Inserts before
the **last** </body> so JS print-popup strings ('</body></html>') are never
touched.

Usage:
    python3 patch_share_buttons.py
    python3 patch_share_buttons.py --dry-run
    python3 patch_share_buttons.py --report          # list coverage, no writes
    python3 patch_share_buttons.py --guide igan-guide.html
"""

import argparse
import hashlib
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


def asset_name() -> str:
    raw = (Path(__file__).resolve().parent / "assets/share-buttons.js").read_bytes()
    return f"share-buttons.{hashlib.sha1(raw).hexdigest()[:10]}.js"


def fingerprint(root: Path, dry_run: bool) -> str:
    name = asset_name()
    if not dry_run:
        (root / "assets" / name).write_bytes((root / "assets/share-buttons.js").read_bytes())
        for old in (root / "assets").glob("share-buttons.*.js"):
            if old.name != name and re.fullmatch(r"share-buttons\.[0-9a-f]{10}\.js", old.name):
                old.unlink()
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


def patch_guide(path: Path, dry_run: bool) -> str:
    text = path.read_text(encoding="utf-8")
    if SRC_RE.search(text):
        new = SRC_RE.sub(lambda m: m['prefix'] + asset_name(), text)
        seen = []
        tag_re = re.compile(r'<script\b[^>]*\bsrc="[^"<>]*assets/share-buttons\.[0-9a-f]{10}\.js"[^>]*></script>')
        new = tag_re.sub(lambda m: "" if seen else (seen.append(1) or m[0]), new)
        if new == text:
            return "unchanged (already installed)"
        if not dry_run:
            path.write_text(new, encoding="utf-8")
        return "✓ updated fingerprint"
    idx = text.rfind("</body>")
    if idx == -1:
        return "⚠ no </body> — skipped"
    text = text[:idx] + TAG + "\n" + text[idx:]
    if not dry_run:
        path.write_text(text, encoding="utf-8")
    return "✓ installed"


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
        files = sorted(set(p for p in guides_dir.glob("*.html") if eligible(p.name)) |
                       set(p for p in root.rglob("*.html")
                           if ".git" not in p.parts and SRC_RE.search(p.read_text(encoding="utf-8"))))

    if args.report:
        missing = [p.name for p in files if f"assets/{name}" not in p.read_text(encoding="utf-8")]
        print(f"{len(files) - len(missing)}/{len(files)} eligible guides have the share bar.")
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
