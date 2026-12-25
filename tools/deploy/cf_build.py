#!/usr/bin/env python3
"""Cloudflare Pages build step: copy only the files the website serves into _site/.

Cloudflare Pages accepts at most 20,000 files per deployment, and the repo also holds
generators, data sources, prompts and docs that the site never serves. This script
publishes the tracked website files and leaves the rest out.

Cloudflare Pages settings (Settings > Builds):
  Build command:           python3 tools/deploy/cf_build.py
  Build output directory:  _site

Local check (no copying):  python3 tools/deploy/cf_build.py --dry-run
"""
import os, shutil, subprocess, sys
from collections import Counter
if __package__:
    from .cache_rule import generate as generate_cache_rule
else:
    from cache_rule import generate as generate_cache_rule

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "_site")
LIMIT = 100000
HEADER_RULES = 100   # Cloudflare Pages ignores every _headers rule after the 100th

# Folders the site never serves (build sources, prompts, notes, tests).
EXCLUDE_DIRS = ("tools/", "image-prompts/", "blueprints/", "wgmr-image-prompts/", "work/", "tmp/",
                "scripts-qa/", "scripts_i18n/", "tests/", "olmocr/", "docs/", ".github/", ".claude/",
                "functions/", "functions-lib/", ".claude-plugin/")   # Pages Functions source (compiled by Cloudflare, never served as files)
# data/ holds generator inputs; only these subfolders are read by pages in the browser.
DATA_SERVED = ("data/drugs/supplements/", "data/allocation-calculators/", "data/site-search.json", "data/nav-aids.json", "data/help-panel.json")   # sitewide search index (header magnifier); guide "Keep going" data (nav-aids.js); Help panel (help-panel.js)
EXCLUDE_EXT = (".py", ".pyc", ".md", ".sh", ".cjs", ".log", ".command")


def served(path):
    if path in (".mcp.json", ".gitignore", "references-apa-audit.json", "data/drugs/supplements/_report.json"):
        return False   # repo/config files and build-audit reports are never published
    # Public table downloads only. Keep registry inputs and other generator data private.
    if path.startswith("data/observatory/"):
        return path.count("/") == 2 and path.endswith(".csv")
    if path.startswith(DATA_SERVED):
        return True
    if path.startswith("data/"):
        return False
    if path.startswith(EXCLUDE_DIRS):
        return path.startswith("tools/") and path.endswith(".html")   # keep any standalone tool page
    if "__pycache__/" in path or path.endswith(EXCLUDE_EXT):
        return False
    return True


def check_headers(text):
    """Stop the build when _headers has more rules than Cloudflare Pages reads."""
    n = sum(1 for line in text.splitlines() if line.startswith("/"))
    print(f"_headers rules: {n} of {HEADER_RULES}")
    if n > HEADER_RULES:
        sys.exit(f"ERROR: _headers has {n} rules; Cloudflare Pages ignores everything after rule {HEADER_RULES}")


def main():
    with open(os.path.join(ROOT, "_headers"), encoding="utf-8") as f:
        check_headers(f.read())
    files = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout.decode().split("\0")
    files = [f for f in files if f]
    keep = [f for f in files if served(f)]
    left = Counter(f.split("/")[0] for f in files if not served(f))
    print(f"tracked files: {len(files)}  published: {len(keep)}  left out: {len(files) - len(keep)}")
    print("left out by folder:", ", ".join(f"{k} {v}" for k, v in left.most_common(8)))
    if len(keep) > LIMIT:
        sys.exit(f"ERROR: {len(keep)} files exceeds the Cloudflare Pages limit of {LIMIT}")
    if "--dry-run" in sys.argv:
        return
    shutil.rmtree(OUT, ignore_errors=True)
    for f in keep:
        src = os.path.join(ROOT, f)
        if not os.path.isfile(src):          # skip submodules or missing files
            continue
        dst = os.path.join(OUT, f)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        try:
            os.link(src, dst)                 # hard link: fast, no extra disk
        except OSError:
            shutil.copy2(src, dst)
    print(f"wrote {OUT}")
    generate_cache_rule(OUT, os.path.join(ROOT, "tools/deploy/cache-rule-fingerprinted.txt"))


if __name__ == "__main__":
    main()
