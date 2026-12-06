#!/usr/bin/env python3
"""Put the compositor color wash (hero_wash.py) on every animated section hero.

Nov 30 2026, Dr. Rivero: "the website, though, feels sluggish". The heroes below animated `background-position`, which
makes the browser recalculate styles and repaint the hero on every frame. This patcher, idempotent:
  1. inserts <div class="hx-wash"> as the hero's first child (it inherits the hero's gradient and slides by transform);
  2. adds <style id="hx-wash-css"> before </head>: the wash CSS plus `<hero>{animation:none!important;isolation:isolate}`.
The page's own gradient, colors and dark rules are untouched (the hero keeps them as a static fallback).

Run after any generator rewrites one of these pages; the sitemap and drugdb-pages workflows, publish_academy.py,
build_course.py --pipeline and build_watch_pages.py run it.
  python3 patch_hero_wash.py           # patch
  python3 patch_hero_wash.py --check   # exit 1 if a page needs it
"""
import re
import sys
from pathlib import Path

from hero_wash import CSS, WASH_DIV, hero_rules
import hero_title

ROOT = Path(__file__).resolve().parent

# file glob -> (opening-tag regex of the hero, CSS selector of the hero)
TARGETS = [
    ("kidney-care/map/index.html", r'<section class="w-hero lc-hero kc-anim">', ".w-hero.kc-anim"),
    ("guides/index.html", r'<div class="hero">', ".hero"),
    ("guides/calculators.html", r'<section class="hero">', "body.calc-page .hero"),
    ("guides/nephrology-atlas-illustrations.html", r'<header class="atlas-header">', ".atlas-header"),
    ("academy/index.html", r'<section class="hero acad-hero">', "body .hero.acad-hero"),
    ("academy/emergency-readiness.html", r'<section class="hero erh">', "body .hero.erh"),
    ("paratus/index.html", r'<section class="hero erh">', "body .hero.erh"),
    ("paratus/emergency-readiness.html", r'<section class="hero erh">', "body .hero.erh"),
    ("watch/index.html", r'<section class="w-hero vi-anim">', ".w-hero.vi-anim"),
    ("drugs/index.html", r'<section class="hero">', "body.dd-index-page section.hero"),
    ("guides/normal-kidney-physiology.html", r'<section class="hero kp-home-hero kph">', "body .hero.kph"),
    ("journal-club/index.html", r'<section class="w-hero jc-anim">', ".w-hero.jc-anim"),   # Journal Club (Nov 30 2026)
    ("downloads/index.html", r'<section class="w-hero ho-anim">', ".w-hero.ho-anim"),   # Handouts (Dec 1 2026)
]

TITLE_ONLY = ["updates.html", "clinical-reasoning/index.html"]   # What's new, Find Kidney Care (static heroes; hero_title.py only)

STYLE_RE = re.compile(r'<style id="hx-wash-css">.*?</style>\n?', re.S)
TITLE_RE = re.compile(r'<style id="hx-title-css">.*?</style>\n?', re.S)
H1_RE = re.compile(r"<h1([^>]*)>(.*?)</h1>", re.S)


def title(text, rel):
    """Landing-page title (hero_title.py): its CSS block, and an <em> on the last word of a title that has none."""
    tcss = hero_title.css(rel)
    if not tcss:
        return text
    block = f'<style id="hx-title-css">{tcss}</style>\n'
    if TITLE_RE.search(text):
        text = TITLE_RE.sub(lambda m: block, text, count=1)
    else:
        i = text.find("</head>")
        text = text[:i] + block + text[i:]
    m = H1_RE.search(text)
    if m and hero_title.PAGES[rel][5] and re.search(r"<br\s*/?>", m.group(2)):   # one-line title: a line break becomes a space
        text = text[:m.start()] + f"<h1{m.group(1)}>" + re.sub(r"\s*<br\s*/?>\s*", " ", m.group(2)) + "</h1>" + text[m.end():]
        m = H1_RE.search(text)
    if m and "<em" not in m.group(2) and "<" not in m.group(2).strip():
        words = m.group(2).strip().rsplit(" ", 1)
        if len(words) == 2:
            text = text[:m.start()] + f"<h1{m.group(1)}>{words[0]} <em>{words[1]}</em></h1>" + text[m.end():]
    return text


def patch(text, tag_re, sel):
    block = f'<style id="hx-wash-css">{CSS}{hero_rules(sel)}</style>\n'
    if STYLE_RE.search(text):   # keep an existing block where it is (other builders append to the head after it)
        text = STYLE_RE.sub(lambda m: block, text, count=1)
    else:
        i = text.find("</head>")
        if i < 0:
            return None
        text = text[:i] + block + text[i:]
    m = re.search(tag_re, text)
    if not m:
        return None
    after = text[m.end():m.end() + 200]
    if 'class="hx-wash"' not in after:
        text = text[:m.end()] + "\n  " + WASH_DIV + text[m.end():]
    return text


def main():
    check = "--check" in sys.argv
    stale, done, missing = [], [], []
    for rel, tag_re, sel in TARGETS:
        f = ROOT / rel
        if not f.exists():
            continue
        old = f.read_text(encoding="utf-8")
        new = patch(old, tag_re, sel)
        if new is None:
            missing.append(rel)
            continue
        new = title(new, rel)
        if new != old:
            stale.append(rel)
            if not check:
                f.write_text(new, encoding="utf-8")
        done.append(rel)
    for rel in TITLE_ONLY:                      # landing pages with a static hero: the title treatment only
        f = ROOT / rel
        if not f.exists():
            continue
        old = f.read_text(encoding="utf-8")
        new = title(old, rel)
        if new != old:
            stale.append(rel)
            if not check:
                f.write_text(new, encoding="utf-8")
    if missing:
        print("hero not found in:", ", ".join(missing))
    if check:
        print("hero-wash: pages needing it:", len(stale), *stale)
        sys.exit(1 if stale else 0)
    print(f"hero-wash: {len(stale)} page(s) updated of {len(done)}")


if __name__ == "__main__":
    main()
