#!/usr/bin/env python3
"""Give pages that have no share tags a full set: canonical, Open Graph, Twitter card and a preview image.

Dec 12 2026 (Dr. Rivero's design checklist: "add meta tags and a preview image"). The audit found 62 printable
handout pages in downloads/ (listed in the sitemap) and a few guide-folder printables with a description but no
og:* / twitter:* tags, so a shared link showed a bare URL. This writes one block between
<!-- RCM-SHARE-META:START --> and <!-- RCM-SHARE-META:END --> right after the page's meta description:

- og:image = images/og/handouts/<file stem>.jpg (the 1200x630 card made by tools/handouts/handout_pages.py), else the
  /downloads/ library card images/og/handouts.jpg
- canonical / og:url = the extensionless URL of the page itself (left alone when the page already has a canonical)
- title and description from the page's own <title> and meta description

Pages that already carry og:image, noindex pages, redirects and partials (_*.html) are skipped. Idempotent: an
up-to-date block is left as it is; a stale one is rewritten in place.

  python3 tools/handouts/patch_share_meta.py            # downloads/*.html + the guide printables in EXTRA
  python3 tools/handouts/patch_share_meta.py --check    # exit 1 if a page would change
"""
import glob, html, os, re, sys

SITE = "https://renalcarematters.com/"
EXTRA = ["guides/bp-log-blank.html", "guides/bp-monitoring-log.html"]
START, END = "<!-- RCM-SHARE-META:START -->", "<!-- RCM-SHARE-META:END -->"
BLOCK_RE = re.compile(re.escape(START) + r".*?" + re.escape(END) + r"\n?", re.S)


def url_for(path):
    rel = path[:-5] if path.endswith(".html") else path
    if rel.endswith("/index"):
        rel = rel[:-5]
    return SITE + rel


def build(path, s):
    body = BLOCK_RE.sub("", s)
    if re.search(r'<meta[^>]+property="og:image"', body) or re.search(r'<meta[^>]+name="robots"[^>]+noindex', body, re.I):
        return None
    if 'http-equiv="refresh"' in body.lower():
        return None
    t = re.search(r"<title>(.*?)</title>", body, re.S)
    d = (re.search(r'<meta name="description" content="([^"]*)"\s*/?>', body)
         or re.search(r'<meta content="([^"]*)" name="description"\s*/?>', body))   # Taglish files write content first
    if not t or not d:
        return None
    title = html.unescape(re.sub(r"\s+", " ", t.group(1)).strip())
    desc = html.unescape(d.group(1)).strip()
    stem = os.path.splitext(os.path.basename(path))[0]
    img = f"images/og/handouts/{stem}.jpg"
    alt = f"First page of the {title} handout"
    if not os.path.exists(img):
        img, alt = "images/og/handouts.jpg", "Printable handouts and booklets on renalcarematters.com"
    url = url_for(path)
    e = lambda x: html.escape(x, quote=True)
    lines = [START]
    if not re.search(r'<link rel="canonical"', body):
        lines.append(f'<link rel="canonical" href="{url}">')
    lines += [
        '<meta property="og:type" content="article">',
        '<meta property="og:site_name" content="Renal Care Matters">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(desc)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{SITE}{img}">',
        '<meta property="og:image:type" content="image/jpeg">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{e(alt)}">',
        '<meta property="og:locale" content="en_PH">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(title)}">',
        f'<meta name="twitter:description" content="{e(desc)}">',
        f'<meta name="twitter:image" content="{SITE}{img}">',
        END,
    ]
    block = "\n".join(lines) + "\n"
    cur = BLOCK_RE.search(s)
    if cur and cur.group(0).rstrip("\n") == block.rstrip("\n"):
        return s
    if cur:
        return s[:cur.start()] + block + s[cur.end():]
    return s[:d.end()] + "\n" + block.rstrip("\n") + s[d.end():]


def main():
    check = "--check" in sys.argv
    files = sorted(f for f in glob.glob("downloads/*.html") if not os.path.basename(f).startswith("_")) + EXTRA
    changed = []
    for f in files:
        if not os.path.exists(f):
            continue
        s = open(f, encoding="utf-8").read()
        new = build(f, s)
        if new is None or new == s:
            continue
        changed.append(f)
        if not check:
            open(f, "w", encoding="utf-8").write(new)
    print(f"share meta: {len(changed)} page(s) {'need' if check else 'updated'}")
    for f in changed[:80]:
        print("  " + f)
    return 1 if (check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
