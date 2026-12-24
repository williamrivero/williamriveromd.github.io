#!/usr/bin/env python3
"""
generate_sitemap.py
Regenerates sitemap.xml from the HTML files actually present in the repo,
so the sitemap can never silently drift out of sync with the guides again.

What it does
------------
- Discovers every indexable page: the homepage, the /guides/ index, all
  guides/*.html, downloads/*.html, and other top-level *.html pages.
- Skips pages that should NOT be indexed: anything under a px/ path
  (matches robots.txt "Disallow: /guides/px/"), 404.html, and any file
  containing <meta name="robots" content="...noindex...">.
- Preserves the existing <lastmod>/<changefreq>/<priority> for URLs that
  are already in sitemap.xml, so deliberate per-page tuning (e.g. the
  0.8 clinician guides, the yearly 0.5 drinking log) is never clobbered.
- Applies sensible defaults only to brand-new pages.
- Drops entries whose files no longer exist (dead-link cleanup).
- Emits a deterministic ordering so future diffs stay small.
- Writes extensionless <loc> URLs (/guides/igan-guide, /drugs/meropenem, /about),
  because Cloudflare Pages 308-redirects every /page.html to /page and
  /folder/index.html to /folder/. Entries from an older sitemap that still
  carry .html keep their lastmod/changefreq/priority under the clean URL.

Usage
-----
    python3 generate_sitemap.py              # rewrite sitemap.xml
    python3 generate_sitemap.py --dry-run    # show what would change, write nothing

Run it before every deploy (or wire it into CI) and the sitemap stays
correct with zero manual maintenance.
"""

from __future__ import annotations

import argparse
import datetime
import os
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
SITE = "https://renalcarematters.com"
SITEMAP_PATH = REPO_ROOT / "sitemap.xml"

# Defaults applied ONLY to pages not already present in sitemap.xml.
DEFAULTS = {
    "home": ("weekly", "1.0"),
    "guides_index": ("weekly", "0.9"),
    "guide": ("monthly", "0.7"),
    "download": ("monthly", "0.6"),
    "toplevel": ("monthly", "0.7"),
    "watch": ("monthly", "0.5"),
    "journal": ("monthly", "0.6"),
    "drugs_index": ("weekly", "0.8"),
    "drug": ("weekly", "0.5"),
    "supplement": ("monthly", "0.4"),
}

META_RE = re.compile(r"<meta\b[^>]*>", re.I)
ROBOTS_RE = re.compile(r"""\bname\s*=\s*["'](?:robots|googlebot)["']""", re.I)
NOINDEX_RE = re.compile(r"""\bcontent\s*=\s*["'][^"']*\b(?:noindex|none)\b""", re.I)
EXISTING_ENTRY_RE = re.compile(
    r"<loc>(?P<loc>.*?)</loc>\s*"
    r"<lastmod>(?P<lastmod>.*?)</lastmod>\s*"
    r"<changefreq>(?P<changefreq>.*?)</changefreq>\s*"
    r"<priority>(?P<priority>.*?)</priority>",
    re.S,
)

# Files that exist on disk but must never appear in the sitemap.
EXCLUDE_NAMES = {"404.html", "dialysis-access-diagrams.html"}  # diagram snippet file, not a page
# iCloud Documents sync clones files as "name 2.html"; .gitignore drops them
# from the repo, but a local run would otherwise list them in the sitemap.
ICLOUD_CLONE_RE = re.compile(r" \d+\.html$")


def page_head(path: Path) -> str:
    # Inlined styles can put the robots tag more than 120 KB into the file.
    return re.split(r"</head\s*>", path.read_text(encoding="utf-8", errors="ignore"),
                    maxsplit=1, flags=re.I)[0]


def is_noindex(path: Path) -> bool:
    return any(ROBOTS_RE.search(tag) and NOINDEX_RE.search(tag)
               for tag in META_RE.findall(page_head(path)))


def static_redirects() -> set[str]:
    rules = REPO_ROOT / "_redirects"
    if not rules.exists():
        return set()
    return {parts[0] for line in rules.read_text(encoding="utf-8").splitlines()
            if len(parts := line.split()) >= 3 and parts[0].startswith("/")
            and parts[2] in {"301", "302", "303", "307", "308"}}


def clean(url_path: str) -> str:
    """'/guides/igan-guide.html' -> '/guides/igan-guide'; '/x/index.html' -> '/x/' (as Cloudflare Pages serves them)."""
    if url_path.endswith("/index.html"):
        return url_path[: -len("index.html")]
    if url_path.endswith(".html"):
        return url_path[: -len(".html")]
    return url_path


def classify(rel_path: str) -> tuple[str, str] | None:
    """Return (url_path, kind) for an indexable file, or None to skip. url_path is extensionless."""
    hit = _classify(rel_path)
    return (clean(hit[0]), hit[1]) if hit else None


def _classify(rel_path: str) -> tuple[str, str] | None:
    parts = rel_path.split("/")
    if "px" in parts:                       # robots.txt Disallow: /guides/px/
        return None
    name = parts[-1]
    if name in EXCLUDE_NAMES:
        return None
    if ICLOUD_CLONE_RE.search(name):        # "name 2.html" iCloud/Finder clones (gitignored)
        return None

    if rel_path == "index.html":
        return "/", "home"
    if rel_path == "guides/index.html":
        return "/guides/", "guides_index"
    if rel_path.startswith(("guides/", "tl/")):
        return "/" + rel_path, "guide"
    if rel_path.startswith("academy/"):          # Renal Care Academy (staff training); index.html -> /academy/
        return "/" + rel_path, "guide"
    if rel_path == "drugs/index.html":
        return "/drugs/", "drugs_index"
    if rel_path == "drugs/supplements/index.html":
        return "/drugs/supplements/", "drugs_index"
    if rel_path.startswith("drugs/supplements/") and rel_path.count("/") == 2:   # food-supplement brand pages
        return "/" + rel_path, "supplement"
    if rel_path.startswith("drugs/") and rel_path.count("/") == 1:   # drug monographs only (not drugs/category/)
        return "/" + rel_path, "drug"
    if rel_path == "watch/index.html":            # Videos page (Nov 29 2026)
        return "/watch/", "watch"
    if rel_path.startswith("watch/") and rel_path.count("/") == 1:   # one page per cartoon explainer
        return "/" + rel_path, "watch"
    if rel_path == "atlas/index.html":            # Atlas landing page (Nov 30 2026)
        return "/atlas/", "toplevel"
    if rel_path == "kidney-care/map/index.html":
        return "/kidney-care/map/", "toplevel"
    if rel_path == "kidney-care/index.html":  # Find Kidney Care (Dec 2 2026)
        return "/kidney-care/", "toplevel"
    if rel_path == "kidney-pathways/index.html":   # Kidney Pathways for Doctors (Dec 24 2026)
        return "/kidney-pathways/", "toplevel"
    if rel_path.startswith("kidney-pathways/") and rel_path.count("/") == 1:
        return "/" + rel_path, "toplevel"
    if rel_path == "my-kidney-journey/index.html":   # My Kidney Journey (Dec 23 2026)
        return "/my-kidney-journey/", "toplevel"
    if rel_path.startswith("my-kidney-journey/") and rel_path.count("/") == 1:
        return "/" + rel_path, "toplevel"
    if rel_path == "kidney-kitchen/index.html":   # Kidney Kitchen recipes (Dec 20 2026)
        return "/kidney-kitchen/", "toplevel"
    if rel_path.startswith("kidney-kitchen/") and rel_path.count("/") == 1:
        return "/" + rel_path, "toplevel"
    if rel_path == "clinical-reasoning/index.html":
        return "/clinical-reasoning/", "journal"
    if rel_path.startswith("clinical-reasoning/") and rel_path.count("/") == 1:
        return "/" + rel_path, "journal"
    if rel_path == "journal-club/index.html":     # Journal Club landing (Nov 30 2026)
        return "/journal-club/", "journal"
    if rel_path.startswith("journal-club/") and rel_path.count("/") == 1:
        return "/" + rel_path, "journal"
    if rel_path.startswith("downloads/"):
        return "/" + rel_path, "download"
    if rel_path.startswith("handouts/") and rel_path.count("/") == 1:   # one page per handout (Dec 11 2026)
        return "/" + rel_path, "download"
    if "/" not in rel_path:                  # other top-level .html page
        return "/" + rel_path, "toplevel"
    return None


def discover_pages() -> list[tuple[str, str]]:
    """Walk the repo and return sorted (url_path, kind) for indexable pages."""
    found: list[tuple[str, str]] = []
    scan_dirs = [REPO_ROOT, REPO_ROOT / "tl", REPO_ROOT / "guides", REPO_ROOT / "academy", REPO_ROOT / "downloads", REPO_ROOT / "handouts", REPO_ROOT / "watch", REPO_ROOT / "journal-club", REPO_ROOT / "clinical-reasoning", REPO_ROOT / "atlas", REPO_ROOT / "kidney-care", REPO_ROOT / "kidney-care" / "map", REPO_ROOT / "kidney-kitchen", REPO_ROOT / "my-kidney-journey", REPO_ROOT / "kidney-pathways", REPO_ROOT / "tl" / "kidney-kitchen", REPO_ROOT / "drugs", REPO_ROOT / "drugs" / "supplements"]
    seen: set[str] = set()
    for base in scan_dirs:
        if not base.is_dir():
            continue
        for entry in sorted(base.glob("*.html")):
            rel = entry.relative_to(REPO_ROOT).as_posix()
            if rel in seen:
                continue
            seen.add(rel)
            classified = classify(rel)
            if classified is None:
                continue
            if is_noindex(entry):
                continue
            url_path, kind = classified
            found.append((url_path, kind))
    # Stand-alone apps in their own top-level folder (Renal Arcade games, Dec 8 2026): include
    # <folder>/index.html only when its canonical points at itself, so copies that canonicalize
    # elsewhere (e.g. paratus/ -> academy/) stay out.
    for entry in sorted(REPO_ROOT.glob("*/index.html")):
        rel = entry.relative_to(REPO_ROOT).as_posix()
        if rel in seen or is_noindex(entry):
            continue
        url_path = "/" + rel[: -len("index.html")]
        if self_canonical(entry, url_path):
            seen.add(rel)
            found.append((url_path, "toplevel"))
    redirects = static_redirects()
    return [(url, kind) for url, kind in found if url not in redirects]


CANONICAL_RE = re.compile(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\']([^"\']+)', re.I)


def self_canonical(path: Path, url_path: str) -> bool:
    try:
        head = page_head(path)
    except OSError:
        return False
    m = CANONICAL_RE.search(head)
    return bool(m) and m.group(1).strip() == SITE + url_path


def load_existing() -> dict[str, dict[str, str]]:
    """Map full URL -> {lastmod, changefreq, priority} from the current sitemap."""
    if not SITEMAP_PATH.exists():
        return {}
    text = SITEMAP_PATH.read_text(encoding="utf-8")
    out: dict[str, dict[str, str]] = {}
    for m in EXISTING_ENTRY_RE.finditer(text):
        loc = m.group("loc").strip()
        if loc.startswith(SITE):            # legacy .html entries map onto their clean URL
            loc = SITE + clean(loc[len(SITE):])
        out[loc] = {
            "lastmod": m.group("lastmod").strip(),
            "changefreq": m.group("changefreq").strip(),
            "priority": m.group("priority").strip(),
        }
    return out


def sort_key(item: tuple[str, str]) -> tuple[int, str]:
    url_path, kind = item
    order = {
        "home": 0,
        "guides_index": 1,
        "toplevel": 2,
        "guide": 3,
        "download": 4,
        "drugs_index": 5,
        "drug": 6,
        "supplement": 7,
        "watch": 8,
        "journal": 9,
    }
    return (order.get(kind, 9), url_path)


def build_sitemap() -> tuple[str, list[str], list[str]]:
    """Return (xml_text, added_urls, removed_urls)."""
    today = datetime.date.today().isoformat()
    existing = load_existing()
    pages = sorted(discover_pages(), key=sort_key)

    current_urls = {f"{SITE}{p}" for p, _ in pages}
    added = sorted(u for u in current_urls if u not in existing)
    removed = sorted(u for u in existing if u not in current_urls)

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for url_path, kind in pages:
        loc = f"{SITE}{url_path}"
        prev = existing.get(loc)
        if prev:  # preserve human-tuned values
            lastmod = prev["lastmod"]
            changefreq = prev["changefreq"]
            priority = prev["priority"]
        else:
            changefreq, priority = DEFAULTS[kind]
            lastmod = today
        lines += [
            "  <url>",
            f"    <loc>{loc}</loc>",
            f"    <lastmod>{lastmod}</lastmod>",
            f"    <changefreq>{changefreq}</changefreq>",
            f"    <priority>{priority}</priority>",
            "  </url>",
        ]
    lines.append("</urlset>")
    return "\n".join(lines) + "\n", added, removed


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without writing sitemap.xml",
    )
    args = parser.parse_args()

    xml_text, added, removed = build_sitemap()
    total = xml_text.count("<loc>")

    label = "DRY RUN — " if args.dry_run else ""
    print(f"{label}{total} URLs in sitemap")
    if added:
        print(f"  + {len(added)} added:")
        for u in added:
            print(f"      {u}")
    if removed:
        print(f"  - {len(removed)} removed (missing, excluded or redirected):")
        for u in removed:
            print(f"      {u}")
    if not added and not removed:
        print("  (no additions or removals — sitemap already in sync)")

    if args.dry_run:
        return 0

    write_section_sitemaps(xml_text)
    old = SITEMAP_PATH.read_text(encoding="utf-8") if SITEMAP_PATH.exists() else ""
    if old == xml_text:
        print("sitemap.xml unchanged.")
        return 0
    SITEMAP_PATH.write_text(xml_text, encoding="utf-8")
    print(f"Wrote {SITEMAP_PATH.relative_to(REPO_ROOT)}")
    return 0


# Per-section copies of the same entries (Dec 8 2026). sitemap.xml stays the full list; submitting
# these extra files in Search Console shows how many pages of EACH section Google has indexed.
SECTION_DIR = REPO_ROOT / "sitemaps"
SECTIONS = (("guides", "/guides/"), ("academy", "/academy/"), ("supplements", "/drugs/supplements/"),
            ("drugs", "/drugs/"))


def section_of(loc: str) -> str:
    path = loc[len(SITE):]
    if path.startswith("/tl/"):
        return "guides"
    for name, prefix in SECTIONS:
        if path.startswith(prefix):
            return name
    return "other"


def write_section_sitemaps(xml_text: str) -> None:
    entries = re.findall(r"  <url>\n.*?\n  </url>", xml_text, re.S)
    groups: dict[str, list[str]] = {}
    for e in entries:
        loc = re.search(r"<loc>(.*?)</loc>", e).group(1)
        groups.setdefault(section_of(loc), []).append(e)
    SECTION_DIR.mkdir(exist_ok=True)
    for name in [n for n, _ in SECTIONS] + ["other"]:
        body = "\n".join(['<?xml version="1.0" encoding="UTF-8"?>',
                          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
                          *groups.get(name, []), "</urlset>"]) + "\n"
        out = SECTION_DIR / f"{name}.xml"
        if not out.exists() or out.read_text(encoding="utf-8") != body:
            out.write_text(body, encoding="utf-8")
            print(f"Wrote sitemaps/{name}.xml ({len(groups.get(name, []))} URLs)")


if __name__ == "__main__":
    raise SystemExit(main())
