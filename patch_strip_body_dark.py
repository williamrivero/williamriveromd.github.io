#!/usr/bin/env python3
"""patch_strip_body_dark.py — remove dead `body.dark` CSS from pages (Dec 1 2026 theme audit).

Nothing sets the class `dark` on <body> (theme.js removes it if an old script adds it); dark mode is
html[data-theme="dark"] (plus body.dark-mode on Dosis pages, which theme.js mirrors). Rules written for
`body.dark` therefore never apply and only confuse later edits. This patcher, in every <style> block:
  - drops a rule whose selectors ALL contain `body.dark`;
  - drops only the `body.dark` selectors from a mixed selector list.
`body.dark-mode` is never touched. Idempotent.

  python3 patch_strip_body_dark.py              # all pages under guides/, academy/, root
  python3 patch_strip_body_dark.py --dry-run
  python3 patch_strip_body_dark.py --guide understanding-ckd.html
  python3 patch_strip_body_dark.py --skip a.html,b.html   # leave files another task is editing
"""
import argparse
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent
DEAD = re.compile(r"body\.dark(?![-\w])")
STYLE = re.compile(r"(<style[^>]*>)(.*?)(</style>)", re.S | re.I)


def split_sel(pre):
    out, buf, depth = [], "", 0
    for ch in pre:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(buf)
            buf = ""
            continue
        buf += ch
    out.append(buf)
    return out


def clean_css(css):
    """Walk rules at any nesting depth; rewrite or drop the ones that mention body.dark."""
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            out.append(css[i:])
            break
        k = css.rfind("}", i, j)
        sem = css.rfind(";", i, j)
        start = max(k, sem) + 1 if max(k, sem) >= i else i
        out.append(css[i:start])
        pre = css[start:j]
        depth, e = 1, j + 1
        while e < n and depth:
            depth += {"{": 1, "}": -1}.get(css[e], 0)
            e += 1
        body = css[j + 1:e - 1]
        if pre.strip().startswith("@"):
            out.append(pre + "{" + clean_css(body) + "}")
        elif DEAD.search(pre):
            keep = [s for s in split_sel(pre) if not DEAD.search(s)]
            if keep:
                lead = pre[:len(pre) - len(pre.lstrip())]
                out.append(lead + ",".join(x.strip() for x in keep) + " {" + body + "}")
            # else: the whole rule is dead, drop it
        else:
            out.append(pre + "{" + body + "}")
        i = e
    return "".join(out)


def patch(path, dry):
    html = path.read_text(encoding="utf-8")
    if not DEAD.search(html):
        return False
    new = STYLE.sub(lambda m: m.group(1) + (clean_css(m.group(2)) if DEAD.search(m.group(2)) else m.group(2)) + m.group(3), html)
    new = re.sub(r"/\* Dark mode \*/\s*\n(?=\s*(?:/\*|</style>|\n))", "", new)
    if new == html:
        return False
    if not dry:
        path.write_text(new, encoding="utf-8")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--guide")
    ap.add_argument("--skip", default="")
    a = ap.parse_args()
    skip = {x.strip() for x in a.skip.split(",") if x.strip()}
    if a.guide:
        pages = [REPO / "guides" / a.guide]
    else:
        pages = [p for d in ("", "guides", "academy") for p in (REPO / d).glob("*.html")]
    done = [p for p in pages if p.name not in skip and not p.name.startswith("preview-") and patch(p, a.dry_run)]
    left = sum(1 for p in pages if p.exists() and DEAD.search(p.read_text(encoding="utf-8")))
    print(("DRY RUN — " if a.dry_run else "") + f"body.dark CSS removed from {len(done)} page(s); {left} page(s) still mention body.dark")


if __name__ == "__main__":
    main()
