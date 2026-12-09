#!/usr/bin/env python3
"""Keep personal author details on About and Why It's Free only.

Run after page generators, which may recreate author metadata or cards.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
EXEMPT = {"about.html", "why-free.html"}
NAME = re.compile(
    r"(?:Dr\.\s*)?William\s+(?:(?:Gregory|G\.)\s*)?(?:M\.\s*)?Rivero(?:,?\s*MD(?:,\s*FPCP,\s*DPSN)?)?"
    r"|(?:Dr\.\s*)?W\.?\s*(?:G\.?\s*)?(?:M\.?\s*)?Rivero(?:,?\s*MD(?:,\s*FPCP,\s*DPSN)?)?"
    r"|Dr\.\s*Rivero",
    re.I,
)


def clean(text):
    text = re.sub(r'W\.\s*G\.\s*M\.\s*<strong[^>]*>Rivero</strong>,?\s*MD', 'Renal Care Matters', text, flags=re.I)
    text = re.sub(r'(?m)^[ \t]*<a\b[^>]*>[ \t]*<img\b[^>]*dr-rivero-contact-qr\.svg[^>]*>[ \t]*</a>[ \t]*$', "", text, flags=re.I)
    text = re.sub(r'<a\b[^>]*>\s*<img\b[^>]*dr-rivero-contact-qr\.svg[^>]*>\s*</a>', "", text, flags=re.I)
    text = re.sub(r'(?m)^[ \t]*<img\b[^>]*dr-rivero-contact-qr\.svg[^>]*>[ \t]*$', "", text, flags=re.I)
    text = re.sub(r'<img\b[^>]*dr-rivero-contact-qr\.svg[^>]*>', "", text, flags=re.I)
    text = NAME.sub("Renal Care Matters", text)
    text = re.sub(r'"@type":\s*"Physician"(\s*,\s*"name":\s*"Renal Care Matters")', r'"@type": "Organization"\1', text)
    text = text.replace("by Renal Care Matters, FPCP, DPSN", "by Renal Care Matters")
    text = text.replace("Renal Care Matters, FPCP, DPSN", "Renal Care Matters")
    text = text.replace("Renal Care Matters, MD", "Renal Care Matters")
    text = text.replace("Renal Care Matters's", "Renal Care Matters’")
    text = text.replace("Created by Renal Care Matters, nephrologist.", "Created by Renal Care Matters.")
    text = text.replace("Rivero MD nephrology", "kidney care")
    return text


def main():
    count = 0
    for path in ROOT.rglob("*.html"):
        relative = path.relative_to(ROOT).as_posix()
        if relative in EXEMPT or relative.startswith("about/") or any(part.startswith(".") for part in path.relative_to(ROOT).parts):
            continue
        original = path.read_text(encoding="utf-8")
        changed = clean(original)
        if changed != original:
            path.write_text(changed, encoding="utf-8")
            count += 1
    print(f"Removed personal attribution from {count} HTML pages")


if __name__ == "__main__":
    main()
