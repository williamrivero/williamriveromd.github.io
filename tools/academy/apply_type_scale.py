"""Larger reading type for every Renal Care Academy page (Dr. Rivero, Nov 25 2026). Idempotent.

The Academy pages set their font sizes in px across the master CSS and the course CSS, so one rule scales the
reading area instead: CSS zoom on the content blocks (main, the pre-main callouts, glossary, references and
related guides) plus the hero subtitle and meta. The header, nav strip, floating buttons and the side rail are not
zoomed. Runs after every publish (publish_academy.py), so generator rebuilds keep it.

    python3 tools/academy/apply_type_scale.py
"""
import re
from pathlib import Path

ACADEMY = Path(__file__).resolve().parents[2] / "academy"

CSS = """<style id="academy-type">
/* Larger reading type for the Academy: about 18 px body text on computers, 17.5 px on phones */
body > main, body > div.container, body > .glossary-section, body > .ref-section, body > .related-guides { zoom: 1.125; }
.hero .hero-sub, .hero .hero-meta, .hero .hero-abstract { zoom: 1.12; }
html body .hero.hero h1 { font-size: 46px; line-height: 1.12; }   /* page title: larger than the ~36 px section headings */
@media (max-width: 640px) {
  body > main, body > div.container, body > .glossary-section, body > .ref-section, body > .related-guides { zoom: 1.09; }
  .hero .hero-sub, .hero .hero-meta, .hero .hero-abstract { zoom: 1.08; }
  html body .hero.hero h1 { font-size: 31px; line-height: 1.15; }
}
@media print {
  body > main, body > div.container, body > .glossary-section, body > .ref-section, body > .related-guides,
  .hero .hero-sub, .hero .hero-meta, .hero .hero-abstract { zoom: 1; }
}
/* Plain text links (Dec 1 2026, Dr. Rivero: no browser-blue links): the site link teal (--teal flips to its lighter
   variant in dark mode). Zero specificity, so buttons, cards, pills and any link with its own color keep theirs. */
:where(main, .hero, .related-guides, .glossary-section, .ref-section) :where(a:not([class])) { color: var(--teal); text-underline-offset: 2px; }
:where(.xpl-thumb) { color: inherit; }
</style>"""

BLOCK_RE = re.compile(r'\n?<style id="academy-type">.*?</style>', re.S)


def apply(text):
    # Update the block where it stands (Dec 1 2026), so a CSS change does not reorder every head; a page without
    # the block gets it last in the head, after the course CSS it overrides.
    if BLOCK_RE.search(text):
        return BLOCK_RE.sub(lambda m: "\n" + CSS if m.group(0).startswith("\n") else CSS, text, count=1)
    return text.replace("</head>", CSS + "\n</head>", 1)


def main():
    n = 0
    for f in sorted(ACADEMY.glob("*.html")):
        old = f.read_text(encoding="utf-8")
        if "</head>" not in old:
            continue
        new = apply(old)
        if new != old:
            f.write_text(new, encoding="utf-8")
            n += 1
    print(f"academy type scale: {n} page(s) updated")


if __name__ == "__main__":
    main()
