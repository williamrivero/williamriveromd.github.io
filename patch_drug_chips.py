#!/usr/bin/env python3
"""
patch_drug_chips.py — renalcarematters.com (Dec 2026, Dr. Rivero)

Marks the FIRST mention of each medicine in every `section.section` of a guide, so assets/drug-avail.js can show a
small "PH" chip after it: registered with FDA Philippines (tap: products, brands, forms, Rx/OTC, PNF, DOH reference
price, links to the Drug Index and the interaction checker) or not found in our FDA Philippines registry data (a
neutral "? PH" chip; the data may be incomplete, so it is never worded "not registered"; hand-checked statuses go in
tools/drugdb/guide_drug_overrides.json).

GENERIC names only (no brands, no drug classes, no nutrients); both the Patients and the Clinicians sections; the
first mention per section is marked in every language span (EN/TL/CEB/KAP) on its own. Matching rules live in
tools/drugdb/guide_drug_terms.py (+ guide_drug_terms.json); the data in drugs/availability.json
(tools/drugdb/build_drug_availability.py).

What it writes, idempotently (existing markers are stripped and re-applied, so a rerun is a no-op):
  * <span class="rx" data-rx="<slug>">name</span>        registered (slug = Drug Index page)
    <span class="rx" data-rx-nr="<name>">name</span>     not found in our registry data
    The text itself is unchanged. Never inside headings, links, buttons, labels, figure captions, the hero, nav,
    references, glossary, Evidence Scorecard, scripts or forms (guide_drug_terms.Walk).
  * <style id="rx-css"> in the head: reserves the chip's width from first paint, so the chip causes no layout shift.
  * <script src="../assets/drug-avail.<hash>.js" defer></script> before the last </body>. The script is fingerprinted
    from assets/drug-avail.js (old copies pruned); _headers caches /assets/drug-avail.* immutable.

Usage:
    python3 patch_drug_chips.py                  # the pilot guides (PILOT)
    python3 patch_drug_chips.py --guide anemia-management.html
    python3 patch_drug_chips.py --report         # every content guide: mentions that would be marked (no writes)
    python3 patch_drug_chips.py --check          # exit 1 if a pilot guide (or --guide) is not current
    python3 patch_drug_chips.py --dry-run
    python3 patch_drug_chips.py --remove --guide x.html   # take the chips out of a guide

Rollout: set PILOT = None to patch every content guide.
"""
from __future__ import annotations

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[0]))
from tools.asset_retention import prune_asset

import argparse
import hashlib
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools" / "drugdb"))
import guide_drug_terms as T  # noqa: E402

PILOT = {"anemia-management.html", "heart-kidney-connection.html", "epilepsy-seizures-ckd.html"}
LANGS = ("en", "tl", "ceb", "kap")
SRC = ROOT / "assets" / "drug-avail.js"
TAG_RE = re.compile(r'\n?<script src="\.\./assets/drug-avail(?:\.[0-9a-f]{10})?\.js" defer></script>')
CSS_RE = re.compile(r'\n?<style id="rx-css">.*?</style>', re.S)
# Reserve the chip's box (same font-size, width and margin as .rxa-chip in drug-avail.js) until the script draws it.
CSS = ('<style id="rx-css">.rx{white-space:nowrap}.rx[data-rx]::after,.rx[data-rx-nr]::after{content:"";display:inline-block;font-size:.72em;'
       'width:3.6em;margin-left:.4em;height:1px;vertical-align:baseline}html.rxa-on .rx::after{content:none}'
       '@media print{.rx::after{content:none!important}}</style>')


def fingerprint(write: bool) -> str:
    raw = SRC.read_bytes()
    name = f"drug-avail.{hashlib.sha1(raw).hexdigest()[:10]}.js"
    if write:
        out = SRC.parent / name
        if not out.exists() or out.read_bytes() != raw:
            out.write_bytes(raw)
        for old in SRC.parent.glob("drug-avail.*.js"):
            if old.name != name and re.fullmatch(r"drug-avail\.[0-9a-f]{10}\.js", old.name):
                prune_asset(old)
    return f'<script src="../assets/{name}" defer></script>'


def mark(text: str):
    """Return (new text, [(kind, key, lang, section)]) with first mentions per section and language wrapped."""
    base = T.strip_markers(text)
    w = T.Walk(base)
    used: set = set()
    edits = []
    for off, data, ctx in w.chunks:
        sec = ctx["section"]
        if ctx["skip"] or not sec:
            continue
        lang = ctx["lang"] if ctx["lang"] in LANGS else None
        for s, e, kind, key in T.find(data):
            if re.match(r"[-\u2010\u2011][A-Za-z]", data[e:e + 2]):
                continue                      # "daratumumab-based": mark a later, free-standing mention instead
            langs = [lang] if lang else list(LANGS)
            if all((sec, l, kind, key) in used for l in langs):
                continue
            if lang and (sec, lang, kind, key) in used:
                continue
            for l in langs:
                used.add((sec, l, kind, key))
            edits.append((off + s, off + e, kind, key, lang or "all", sec))
    out = base
    for a, b, kind, key, lang, sec in sorted(edits, reverse=True):
        word = out[a:b]
        attr = f'data-rx="{key}"' if kind == "ph" else f'data-rx-nr="{html.escape(key, quote=True)}"'
        out = out[:a] + f'<span class="rx" {attr}>{word}</span>' + out[b:]
    return out, [(k, key, l, s) for _, _, k, key, l, s in edits]


def apply(text: str, tag: str, remove: bool = False):
    out, edits = (T.strip_markers(text), []) if remove else mark(text)
    out = TAG_RE.sub("", out)
    out = CSS_RE.sub("", out)
    if edits:
        i = out.find("</head>")
        out = out[:i] + CSS + "\n" + out[i:]
        k = out.rfind("</body>")
        out = out[:k] + tag + "\n" + out[k:]
    return out, edits


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--guide")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--remove", action="store_true")
    a = ap.parse_args()
    tag = fingerprint(write=not (a.report or a.check or a.dry_run))
    if a.report:
        tot = 0
        for f in T.content_guides():
            _, edits = mark(f.read_text(encoding="utf-8"))
            en = [e for e in edits if e[2] in ("en", "all")]
            nr = sum(1 for e in en if e[0] == "nr")
            tot += len(edits)
            print(f"{f.name}: {len(en)} English marks ({nr} not found in the registry data), {len(edits)} in all languages"
                  + ("  [pilot]" if PILOT and f.name in PILOT else ""))
        print(f"total marks if rolled out: {tot}")
        return
    if a.guide:
        files = [ROOT / "guides" / a.guide]
    elif PILOT is None:
        files = T.content_guides()
    else:
        files = [ROOT / "guides" / n for n in sorted(PILOT)]
    stale = 0
    for f in files:
        cur = f.read_text(encoding="utf-8")
        new, edits = apply(cur, tag, a.remove)
        if T.strip_markers(TAG_RE.sub("", CSS_RE.sub("", new))) != T.strip_markers(TAG_RE.sub("", CSS_RE.sub("", cur))):
            raise SystemExit(f"{f.name}: text changed outside the markers; refusing to write")
        if new == cur:
            print(f"{f.name}: current ({len(edits)} marks)")
            continue
        stale += 1
        if a.check:
            print(f"{f.name}: needs patch_drug_chips.py")
            continue
        if not a.dry_run:
            f.write_text(new, encoding="utf-8")
        nr = sum(1 for e in edits if e[0] == "nr")
        print(f"{'[dry-run] ' if a.dry_run else ''}{f.name}: {len(edits)} marks ({nr} not found in the registry data)")
    if a.check and stale:
        sys.exit(1)


if __name__ == "__main__":
    main()
