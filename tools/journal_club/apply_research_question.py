#!/usr/bin/env python3
"""Journal Club: state each study's research question at the top of its appraisal (Dec 9 2026).

    python3 tools/journal_club/apply_research_question.py           # write the block into every appraisal
    python3 tools/journal_club/apply_research_question.py --check   # exit 1 if a page is stale or an entry is missing

William (Dec 9 2026): "for each of the studies ... put or define each study's research question so our audience will be
clear what question the study is attempting to answer." The questions live in research_questions.json (one entry per
appraisal slug: "q" for the page, "short" for the /journal-club/ hero walkthrough, optional "label"). Every question is
drawn from the paper (its stated objective, else the page's own PICO table, which was taken from the paper); never add a
claim the page does not make.

The block sits in the hero, between the summary (.a-dek) and the byline (.a-meta), between JC-RQ-START/END markers, with
a "Full PICO" link to the page's #question section when it has one. Its CSS is one <style id="jc-rq-css"> in the head.
Idempotent: a page that already carries the current block and style is left byte-for-byte unchanged, and an existing
block or style is replaced in place, never moved. A new appraisal without an entry fails --check (and is reported, not
skipped silently, on a normal run). Run apply_study_tools.py afterward so the search index picks up the text.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JC = ROOT / "journal-club"
DATA = Path(__file__).resolve().parent / "research_questions.json"

CSS = (
    '<style id="jc-rq-css">'
    ".jc-rq{margin:4px 0 18px;padding:12px 16px 13px;border-left:4px solid #9a6b1f;border-radius:0 12px 12px 0;"
    "background:color-mix(in srgb,#fff 62%,transparent)}"
    ".jc-rq-k{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 12px;margin:0 0 5px;"
    "font:700 11.5px/1.3 Inter,system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#7a4f0c}"
    ".jc-rq-k a{font:600 12.5px/1.3 Manrope,system-ui,sans-serif;letter-spacing:0;text-transform:none;color:var(--teal,#1a6b72);"
    "text-decoration:underline;text-underline-offset:2px}"
    ".jc-rq-q{margin:0;font:600 clamp(16.5px,1.5vw,18.5px)/1.5 Manrope,system-ui,sans-serif;color:var(--text,#1e2a38)}"
    'html[data-theme="dark"] .jc-rq{background:color-mix(in srgb,#0f1520 55%,transparent);border-left-color:#d6ad67}'
    'html[data-theme="dark"] .jc-rq-k{color:#e7c27f}'
    'html[data-theme="dark"] .jc-rq-k a{color:#7fd6cc}'
    'html[data-theme="dark"] .jc-rq-q{color:#eef2f7}'
    'html[data-shade="epaper"] .jc-rq{background:#fff;border-left-color:#333}'
    "@media(max-width:640px){.jc-rq{padding:11px 13px 12px;margin:2px 0 16px}}"
    "@media print{.jc-rq{background:none;border-left-color:#555}.jc-rq-k a{display:none}}"
    "</style>"
)

BLOCK_RE = re.compile(r"<!-- JC-RQ-START -->.*?<!-- JC-RQ-END -->\n?", re.S)
STYLE_RE = re.compile(r'<style id="jc-rq-css">.*?</style>', re.S)
DEK_RE = re.compile(r'(<p class="a-dek[^"]*"[^>]*>.*?</p>\n?)', re.S)


def load():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    return {k: v for k, v in data.items() if not k.startswith("_")}


def slugs():
    return sorted(p.stem for p in JC.glob("*.html") if p.name != "index.html")


def block(slug, entry, has_pico):
    e = html.escape
    label = entry.get("label", "Research question")
    more = "Full PICO ↓" if label == "Research question" else "More detail ↓"
    link = f' <a href="#question">{more}</a>' if has_pico else ""
    return (
        "<!-- JC-RQ-START -->"
        f'<div class="jc-rq" role="note" aria-label="{e(label, quote=True)}">'
        f'<p class="jc-rq-k"><span>{e(label)}</span>{link}</p>'
        f'<p class="jc-rq-q">{e(entry["q"])}</p></div>'
        "<!-- JC-RQ-END -->\n"
    )


def patch(text, slug, entry):
    has_pico = 'id="question"' in text
    want = block(slug, entry, has_pico)
    if BLOCK_RE.search(text):
        text = BLOCK_RE.sub(lambda m: want if m.group(0).endswith("\n") else want.rstrip("\n"), text, count=1)
    else:
        m = DEK_RE.search(text)
        if not m:
            raise ValueError(f"{slug}: no .a-dek paragraph in the hero")
        nl = m.group(1).endswith("\n")
        text = text[: m.end()] + ("  " + want if nl else want.rstrip("\n")) + text[m.end():]
    if STYLE_RE.search(text):
        text = STYLE_RE.sub(lambda m: CSS, text, count=1)
    else:
        text = text.replace("</head>", CSS + "\n</head>", 1)
    return text


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    check = "--check" in argv
    data = load()
    missing = [s for s in slugs() if s not in data]
    orphan = [s for s in data if not (JC / f"{s}.html").exists()]
    changed = []
    for s in slugs():
        if s not in data:
            continue
        p = JC / f"{s}.html"
        old = p.read_text(encoding="utf-8")
        new = patch(old, s, data[s])
        if new != old:
            changed.append(s)
            if not check:
                p.write_text(new, encoding="utf-8")
    for s in missing:
        print(f"MISSING research question for journal-club/{s}.html: add it to {DATA.relative_to(ROOT)}")
    for s in orphan:
        print(f"note: {s} is in research_questions.json but has no page")
    print(f"{'would change' if check else 'changed'} {len(changed)} page(s)" + (": " + ", ".join(changed) if changed and check else ""))
    if check and (changed or missing):
        return 1
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
