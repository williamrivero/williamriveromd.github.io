"""Academy Focus Mode (Dr. Rivero, Nov 29 2026). Idempotent.

A distraction-free reading view for module pages, off by default: the learner turns it on with the "Focus mode"
pill in the sticky section bar (or the F key). See the header of assets/academy-focus.js for what it does.

This patcher:
  1. writes a fingerprinted assets/academy-focus.<hash>.js (older copies pruned; _headers caches
     /assets/academy-focus.* immutable), so pages never link the unhashed source;
  2. puts <script src="../assets/academy-focus.<hash>.js" defer></script> before </body> on module pages (file
     names with -NN-), or only on the pages in PILOT when it is a set.

Run after every publish (publish_academy.py does, before build_schola.py, so the script joins the offline list).

    python3 tools/academy/apply_focus.py             # apply
    python3 tools/academy/apply_focus.py --dry-run   # report only
"""

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[2]))
from tools.asset_retention import prune_asset
import hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ACADEMY = ROOT / "academy"
ASSETS = ROOT / "assets"
NAME = "academy-focus"

# Pilot first (Dr. Rivero previews before rollout). Set to None to cover every module page.
PILOT = None   # rolled out to every module page (Dr. Rivero, Nov 29 2026)

TAG_RE = re.compile(r'\n?<script src="[^"]*assets/' + NAME + r'\.[0-9a-f]{10}\.js" defer></script>')
MODULE_RE = re.compile(r"-\d\d-")
GUIDES = ROOT / "guides"


def guide_eligible(name):
    """Content guides only: the Symptom Checker's eligibility (no calculators, index, logs, atlas/physiology tools)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("patch_symptom_widget", ROOT / "patch_symptom_widget.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.eligible(name)


# Content guides use the same script (Dr. Rivero, Nov 29 2026: Academy tools for the guides). Pilot first; set to None
# to cover every guide (glossary terms: only guides that have a Glossary & abbreviations section).
GUIDE_PILOT = None   # rolled out to every content guide (Dr. Rivero, Nov 29 2026, after the nephrotic-syndrome pilot)
# template guides (<main class="container"> + section bar) and older guides marked by patch_reading_roots.py (data-rc-main)
GUIDE_OK = lambda text: ('<main class="container">' in text and 'class="nav-pills"' in text) or 'data-rc-main' in text


def bundle(dry):
    data = (ASSETS / (NAME + ".js")).read_bytes()
    out = f"{NAME}.{hashlib.sha256(data).hexdigest()[:10]}.js"
    if not dry:
        (ASSETS / out).write_bytes(data)
        for old in ASSETS.glob(NAME + ".*.js"):
            if old.name != out and re.fullmatch(re.escape(NAME) + r"\.[0-9a-f]{10}\.js", old.name):
                prune_asset(old)
    return out


def wanted(name):
    return name in PILOT if PILOT is not None else bool(MODULE_RE.search(name))


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    hashed = bundle(dry)
    tag = f'<script src="../assets/{hashed}" defer></script>'
    changed = 0
    for f in sorted(ACADEMY.glob("*.html")):
        old = f.read_text(encoding="utf-8")
        if "</body>" not in old:
            continue
        if tag in old and len(TAG_RE.findall(old)) == 1 and wanted(f.name):
            continue   # already tagged with the current copy: leave it where it is (no reordering churn)
        text = TAG_RE.sub("", old)
        if wanted(f.name):
            i = text.rfind("</body>")
            text = text[:i] + tag + "\n" + text[i:]
        if text != old:
            changed += 1
            if not dry:
                f.write_text(text, encoding="utf-8")
    for f in sorted(GUIDES.glob("*.html")) if GUIDE_PILOT is None else [GUIDES / n for n in sorted(GUIDE_PILOT)]:
        if not f.exists() or not guide_eligible(f.name):
            continue
        old = f.read_text(encoding="utf-8")
        if "</body>" not in old:
            continue
        if tag in old and len(TAG_RE.findall(old)) == 1 and GUIDE_OK(old):
            continue   # already tagged with the current copy: leave it where it is (no reordering churn)
        text = TAG_RE.sub("", old)
        if GUIDE_OK(text):
            i = text.rfind("</body>")
            text = text[:i] + tag + "\n" + text[i:]
        if text != old:
            changed += 1
            if not dry:
                f.write_text(text, encoding="utf-8")
    print(f"academy focus ({hashed}): {changed} page(s) updated" + (" [dry run]" if dry else ""))


if __name__ == "__main__":
    main()
