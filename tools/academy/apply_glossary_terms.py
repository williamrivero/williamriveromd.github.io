"""Tap-to-define glossary terms in Academy modules (Dr. Rivero, Nov 28 2026). Idempotent.

assets/academy-glossary.js (edit this) reads each module's own "Glossary & abbreviations" section in the browser,
underlines (dotted) the first use of each term in every section of the module text, and on a tap shows the definition
with "See in glossary", which opens the side rail Glossary drawer on wide screens (term highlighted) or the accordion
at the end of the page. The HTML files are not changed, so Pagefind, Listen and Notes see the same text as before
(the marks are <span role="button">, not <button>, so Listen still reads the words). Skipped: headings, links, buttons,
the self-assessment (#quiz), the interactive case (#sim), further reading (#reading), forms and citation markers.

This patcher fingerprints the script to assets/academy-glossary.<hash>.js (older copies pruned; _headers caches
/assets/academy-glossary.* immutable) and tags every module page (-NN- in the file name) that has a glossary.
Run after every publish, before build_schola.py (publish_academy.py does).

    python3 tools/academy/apply_glossary_terms.py             # apply
    python3 tools/academy/apply_glossary_terms.py --dry-run   # report only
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
NAME = "academy-glossary"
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
GUIDE_OK = lambda text: 'class="glossary-acc"' in text and "nav-strip" in text


def bundle(dry):
    data = (ASSETS / (NAME + ".js")).read_bytes()
    out = f"{NAME}.{hashlib.sha256(data).hexdigest()[:10]}.js"
    if not dry:
        (ASSETS / out).write_bytes(data)
        for old in ASSETS.glob(NAME + ".*.js"):
            if old.name != out and re.fullmatch(re.escape(NAME) + r"\.[0-9a-f]{10}\.js", old.name):
                prune_asset(old)
    return out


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
        if tag in old and len(TAG_RE.findall(old)) == 1 and (MODULE_RE.search(f.name) and 'class="glossary-acc"' in old):
            continue   # already tagged with the current copy: leave it where it is (no reordering churn)
        text = TAG_RE.sub("", old)
        if MODULE_RE.search(f.name) and 'class="glossary-acc"' in text:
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
    print(f"academy glossary terms ({hashed}): {changed} page(s) updated" + (" [dry run]" if dry else ""))


if __name__ == "__main__":
    main()
