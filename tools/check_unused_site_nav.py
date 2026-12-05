#!/usr/bin/env python3
"""Reject branch-introduced Site Nav builds with no live page script reference.

Run before pushing a navigation change. Existing main assets are retained normally;
every additional build still present in this branch/worktree must be used.
"""
import argparse
from collections import defaultdict
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from patch_site_nav import pages

BUILD = re.compile(r"site-nav\.[0-9a-f]{10}\.js")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


class Scripts(HTMLParser):
    def __init__(self):
        super().__init__()
        self.builds = set()

    def handle_starttag(self, tag, attrs):
        if tag != "script":
            return
        src = dict(attrs).get("src")
        if src:
            path = urlsplit(src).path
            name = path.rsplit("/", 1)[-1]
            if "/assets/" in "/" + path and BUILD.fullmatch(name):
                self.builds.add(name)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--base", help="Comparison commit; defaults to merge-base with origin/main")
    ap.add_argument("--json", type=Path, help="Optional audit result file")
    args = ap.parse_args()
    base = git("rev-parse", args.base) if args.base else git("merge-base", "HEAD", "origin/main")
    baseline = {Path(p).name for p in git("ls-tree", "-r", "--name-only", base, "--", "assets").splitlines()
                if BUILD.fullmatch(Path(p).name)}
    present = {p.name for p in (ROOT / "assets").glob("site-nav.*.js") if BUILD.fullmatch(p.name)}
    introduced = sorted(present - baseline)
    references = defaultdict(list)
    for page in pages():
        parser = Scripts()
        parser.feed(page.read_text(encoding="utf-8"))
        for name in parser.builds:
            references[name].append(page.relative_to(ROOT).as_posix())
    unused = [name for name in introduced if not references[name]]
    result = {"base": base, "introduced": [{"build": n, "pageReferences": len(references[n]),
               "samplePages": references[n][:3]} for n in introduced], "unreferenced": unused}
    if args.json:
        args.json.write_text(json.dumps(result, indent=2) + "\n")
    for item in result["introduced"]:
        print(f"{item['build']}: {item['pageReferences']} live page reference(s)")
    print(f"{'FAIL' if unused else 'PASS'}: {len(introduced)} branch-introduced build(s), {len(unused)} unused")
    return bool(unused)


if __name__ == "__main__":
    sys.exit(main())
