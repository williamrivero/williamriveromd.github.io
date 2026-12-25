#!/usr/bin/env python3
"""Data for the Help panel (assets/help-panel.js): data/help-panel.json.

    python3 tools/help/build_help_panel.py          # write
    python3 tools/help/build_help_panel.py --check  # exit 1 when stale

Nothing is written by hand here. Every word comes from a page that is already on the site:
  help   the "How do I...?" answers in help.html
  news   the newest cards of data/site-updates.json, grouped as on /updates
  paths  the "Prepare" lists of My Kidney Journey (tools/journey/content.py), with the same item ids as
         tools/journey/build.py, so a tick made in the panel is also ticked on the pathway page
Run it after editing any of the three.
"""
import ast
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "help-panel.json"
sys.path.insert(0, str(ROOT / "tools" / "journey"))
from content import P  # noqa: E402

NEWS = 6


def help_items():
    page = (ROOT / "help.html").read_text()
    faq = page[page.index('<div class="faq">'):page.index('id="videos"')]
    out = []
    for m in re.finditer(r'<details id="([\w-]+)">\s*<summary>(.*?)</summary>\s*<div class="ans">(.*?)</div>\s*</details>', faq, re.S):
        q = re.sub(r"<[^>]+>", "", re.sub(r"<svg.*?</svg>", "", m[2], flags=re.S)).strip()
        a = re.sub(r"\s*\n\s*", " ", m[3]).strip()
        a = a.replace('id="open-appearance"', "data-look").replace('href="#', 'href="/help#')
        out.append({"id": m[1], "q": q, "a": a})
    if len(out) < 5:
        sys.exit("build_help_panel.py: the answers in help.html were not found")
    return out


def news_items():
    # group_entries() and its helpers only; importing build_updates.py would pull in the whole page builder
    src = (ROOT / "tools" / "updates" / "build_updates.py").read_text()
    want = {"project_of", "subtitle", "group_entries"}
    keep = [n for n in ast.parse(src).body
            if (isinstance(n, ast.FunctionDef) and n.name in want)
            or (isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "TAG_ORDER")]
    ns = {}
    exec(compile(ast.Module(keep, []), "build_updates", "exec"), ns)
    d = json.loads((ROOT / "data" / "site-updates.json").read_text())
    out = []
    for c in ns["group_entries"](d["entries"], d.get("groups", []))[:NEWS]:
        text = ""
        for s in re.split(r"(?<=[.!?]) (?=[A-Z])", c["text"]):   # whole sentences, about two lines
            if text and len(text) + len(s) > 170:
                break
            text = (text + " " + s).strip()
        out.append({"date": c["date"], "tags": c["tags"], "title": c["title"], "text": text, "link": c["link"]})
    return out


def paths():
    uid = lambda s: hashlib.md5(s.encode()).hexdigest()[:7]  # noqa: E731  (same as tools/journey/build.py)
    out = []
    for key, p in P.items():
        prep = []
        for item in p["prepare"]:
            text, link, when = (list(item) + [None, None])[:3]
            prep.append([uid(text), text, when or ""])
        out.append({"key": key, "slug": p["slug"], "say": p["say"], "line": p["line"], "more": [list(m) for m in p["more"]], "prep": prep})
    return out


def main():
    body = json.dumps({"help": help_items(), "news": news_items(), "paths": paths()}, ensure_ascii=False, separators=(",", ":")) + "\n"
    if "--check" in sys.argv:
        sys.exit(0 if OUT.exists() and OUT.read_text() == body else "data/help-panel.json is stale: run tools/help/build_help_panel.py")
    OUT.write_text(body)
    print(f"{OUT.relative_to(ROOT)}: {len(body) // 1024} KB")


main()
