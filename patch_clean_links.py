#!/usr/bin/env python3
"""Internal links point at the final clean apex URL (Dec 7 2026, Dr. Rivero).

Cloudflare Pages answers every /path.html with a 308 to /path (and /folder/index.html with a 308 to /folder/), so an
internal link that keeps ".html" costs the reader, and every crawler, one extra round trip. The Nov 7 to Dec 7 2026
analytics showed about 427,000 such 308s, led by /drugs/interactions.html (77,000 hits): every drug page links to the
Interaction checker with its own ?add=<drug> address, so crawlers fetched each one twice.

Scope: the Drug Index (drugs/, about 4,000 generated pages, the source of the parameterized links above) by default.
The header menu links on every other page are cleaned by patch_site_nav.py. Guides, Academy and hub pages keep
their in-body ".html" links for now, because several generators read those hrefs as file names (guides/index.html
tiles, Related Guides cards, calculator nav pills); give a folder with --dir only after checking its generators.

This patcher rewrites href attributes in HTML markup (never inside <script> or <style>, never in comments):
  /guides/igan-guide.html        -> /guides/igan-guide
  interactions.html?add=zinc      -> interactions?add=zinc
  /drugs/index.html#browse        -> /drugs/#browse
  index.html                      -> ./
  https://www.renalcarematters.com/x.html -> https://renalcarematters.com/x
Only links to this site change (relative, root-relative or renalcarematters.com). External links, mailto:, data:,
template placeholders and links that carry a download attribute are left alone.

The sitemap workflow runs it near the end (after the generators that still write ".html" hrefs, before the
identity step), and the drugdb-pages workflow runs it after the drug generator. Idempotent: a clean page is
never rewritten.

    python3 patch_clean_links.py              # rewrite the Drug Index pages
    python3 patch_clean_links.py --dir watch  # another folder (repeatable)
    python3 patch_clean_links.py --check      # exit 1 if any page still links to a .html address
    python3 patch_clean_links.py --dry-run    # report counts, write nothing
    python3 patch_clean_links.py --path guides/igan-guide.html   # one file

Local preview note: python3 -m http.server does not map /path to path.html, so a clicked clean link 404s there.
Open the page you are checking directly, or use `npx wrangler pages dev .`, which serves URLs like Cloudflare.
"""
import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Folders that are not part of the published reading experience (dev notes, prompts, build output).
SKIP_DIRS = {".git", ".github", ".claude", "node_modules", "graphify-out", "previews", "docs", "tools",
             "blueprints", "image-prompts", "brand"}

# Markup only: skip script/style bodies and comments.
OPAQUE = re.compile(r"<script\b[^>]*>.*?</script\s*>|<style\b[^>]*>.*?</style\s*>|<!--.*?-->", re.S | re.I)
TAG = re.compile(r"<[a-zA-Z][^<>]*>")
HREF = re.compile(r"""(\shref\s*=\s*)(["'])([^"'<>]*)\2""", re.I)
SITE = re.compile(r"^https?://(?:www\.)?renalcarematters\.com(?=[/?#]|$)", re.I)


def clean_url(url: str) -> str:
    """Return the clean form of one href value (unchanged when it is not an internal .html link)."""
    u = url.strip()
    if not u or u != url:
        return url
    if any(c in u for c in "{}$`\\") or u.startswith(("#", "//")):
        return url
    m = SITE.match(u)
    prefix = ""
    if m:
        prefix, u = "https://renalcarematters.com", u[m.end():] or "/"
    elif re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", u):
        return url      # mailto:, tel:, data:, other sites
    cut = min([i for i in (u.find("?"), u.find("#")) if i >= 0] or [len(u)])
    path, rest = u[:cut], u[cut:]
    if not path.lower().endswith(".html"):
        return (prefix + u) if prefix and prefix + u != url else url
    last = path.rsplit("/", 1)[-1]
    if last.lower() == "index.html":
        path = path[: -len(last)] or "./"
    else:
        path = path[:-5]
        if not last[:-5]:
            return url
    return prefix + path + rest


def _fix_tag(tag: str) -> str:
    if re.search(r"\sdownload(\s|=|>|/)", tag, re.I):
        return tag
    return HREF.sub(lambda m: m.group(1) + m.group(2) + clean_url(m.group(3)) + m.group(2), tag)


def clean_html(text: str):
    """Return (new_text, number_of_links_changed)."""
    out, n, pos = [], 0, 0

    def markup(chunk):
        nonlocal n
        def rep(m):
            nonlocal n
            new = _fix_tag(m.group(0))
            if new != m.group(0):
                n += sum(1 for a, b in zip(HREF.findall(m.group(0)), HREF.findall(new)) if a != b)
            return new
        return TAG.sub(rep, chunk)

    for m in OPAQUE.finditer(text):
        out.append(markup(text[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(markup(text[pos:]))
    return "".join(out), n


DEFAULT_DIRS = ["drugs"]


def pages(dirs):
    for d in dirs:
        yield from _walk(ROOT / d)


def _walk(top):
    for dp, dns, fns in os.walk(top):
        dns[:] = sorted(d for d in dns if d not in SKIP_DIRS and not d.startswith("."))
        for fn in sorted(fns):
            if fn.endswith(".html"):
                yield Path(dp) / fn


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="exit 1 if any page would change; write nothing")
    ap.add_argument("--dry-run", action="store_true", help="report only")
    ap.add_argument("--path", action="append", help="limit to these files (repo-relative)")
    ap.add_argument("--dir", action="append", help="folders to clean (default: drugs)")
    a = ap.parse_args()
    targets = [ROOT / p for p in a.path] if a.path else list(pages(a.dir or DEFAULT_DIRS))
    files = links = 0
    for p in targets:
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        new, n = clean_html(text)
        if new == text:
            continue
        files += 1
        links += n
        if a.check or a.dry_run:
            if files <= 20:
                print(f"  would clean {n:4d} link(s): {p.relative_to(ROOT)}")
            continue
        p.write_text(new, encoding="utf-8")
    verb = "would clean" if (a.check or a.dry_run) else "cleaned"
    print(f"patch_clean_links: {verb} {links} link(s) in {files} file(s)")
    return 1 if (a.check and files) else 0


if __name__ == "__main__":
    sys.exit(main())
