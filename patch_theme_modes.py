#!/usr/bin/env python3
"""
patch_theme_modes.py — roll out Auto / Daylight / Twilight / Night site-wide
(stored as auto / light / dim / dark).

What it does (idempotent; safe to re-run after adding pages):
  1. Runs build_theme_dim.py to regenerate assets/theme-dim.css.
  2. Writes the fingerprinted copy assets/theme.<hash>.js (immutable-cached via
     _headers) and removes stale fingerprints. The Dim stylesheet keeps ONE stable name,
     /assets/theme-dim.css (Cache-Control: no-cache in _headers): its rules are
     scoped by stable source ids (see build_theme_dim.py), so rebuilding Dim
     changes no page unless that page's own CSS changed.
  3. In every page that has dark-mode support, replaces the legacy pre-paint
     one-liner

       <script>try{if(localStorage.getItem('wgmr-dark')==='1')...}catch(e){}</script>

     with the theme bootstrap (pre-paint, zero CLS) plus a deferred
     <script src="/assets/theme.<hash>.js">. Pages without the one-liner but
     with dark-mode CSS get the block inserted right after <head>. Pages that
     already carry the block get it refreshed in place (new hashes).

The bootstrap must stay in <head>, before first paint. Never convert it to a
post-paint restore — see CLAUDE.md (theme modes).

Usage (repo root):
  python3 patch_theme_modes.py             # build + patch all pages
  python3 patch_theme_modes.py --check     # exit 1 if a run would change anything (writes nothing)
  python3 patch_theme_modes.py --dry-run   # same report, always exit 0
  python3 patch_theme_modes.py --page guides/igan-guide.html

--check and --dry-run use the REAL fingerprints and an in-memory Dim build, so a
clean tree reports "would change: 0". (Before Dec 5 2026 --dry-run used
placeholder names, /assets/theme.HASH.js, and reported every page as refreshed.)
"""

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[0]))
from tools.asset_retention import prune_asset, may_prune

import argparse
import hashlib
import json
from collections import Counter
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent
ASSETS = REPO / "assets"
SKIP_DIRS = {".git", "node_modules", "tests", "scripts-qa", "blueprints", "docs"}

LEGACY = ("<script>try{if(localStorage.getItem('wgmr-dark')==='1')"
          "document.documentElement.setAttribute('data-theme','dark');}catch(e){}</script>")
BLOCK_RE = re.compile(r"<!-- rc-theme-boot -->.*?<!-- /rc-theme-boot -->\n?", re.S)
HAS_DARK = re.compile(r"\[data-theme=['\"]?dark|toggleDark")
HEAD_RE = re.compile(r"<head[^>]*>\n?", re.I)
# Legacy in-body dark restorers that run before #darkLabel exists and throw,
# aborting the rest of their <script> (e.g. the language restore). The head
# bootstrap now restores the theme, so these are removed.
LEGACY_RESTORE = re.compile(
    r"\(function\(\)\{(?:const|var|let) s=localStorage\.getItem\((?:DK|DARK_KEY|'wgmr-dark'|'wgmr-dk')\);"
    r"if\(s==='1'\)\{document\.documentElement\.setAttribute\('data-theme','dark'\);"
    r"document\.getElementById\('darkLabel'\)\.textContent='Light';\}\}\)\(\);\n?"
)

BOOT = r"""<!-- rc-theme-boot -->
<style id="rc-text-size-css">
html { --rc-text-scale: 1; }
html body main#main > section:not(.rcm-hero) { zoom: var(--rc-text-scale); }
html body main.jc-main { overflow-wrap: anywhere; }
html body main.jc-main .vd { white-space: normal; max-width: 100%; }
html body main.jc-main .jc-steps { grid-template-columns: repeat(auto-fit,minmax(min(100%,300px),1fr)); }
html body main.jc-main .jc-compare { display: block; overflow-x: auto; }
html body main#main .rcm-reach-nums { flex-wrap: wrap; }

html[data-text-page="reading"] body main.container, html body [data-rc-main], html body main.a-main, html body main.jc-main { zoom: var(--rc-text-scale); }
html:has(#academy-type) body > main, html:has(#academy-type) body > div.container, html:has(#academy-type) body > .glossary-section, html:has(#academy-type) body > .ref-section, html:has(#academy-type) body > .related-guides { zoom: calc(1.125 * var(--rc-text-scale)); }
html body main.dd-main .dd-sec, html[data-text-page="calculator"] body main.container :is(.calc-result-box,.mdc-acc,.mdc-instructions,.disclaimer) { zoom: var(--rc-text-scale); }
@media(max-width:640px){html:has(#academy-type) body > main,html:has(#academy-type) body > div.container,html:has(#academy-type) body > .glossary-section,html:has(#academy-type) body > .ref-section,html:has(#academy-type) body > .related-guides{zoom:calc(1.09 * var(--rc-text-scale));}}
@media print {
  html { --rc-text-scale: 1!important; }
  html:has(#academy-type) body > main, html:has(#academy-type) body > div.container,
  html:has(#academy-type) body > .glossary-section, html:has(#academy-type) body > .ref-section,
  html:has(#academy-type) body > .related-guides { zoom: 1!important; }
}
</style>

<script>/* Theme bootstrap: Auto/Daylight/Twilight/Night, applied BEFORE first paint (zero CLS). Generated by patch_theme_modes.py — see assets/theme.js. */
(function(){try{var d=document.documentElement,s=localStorage,C='__DIM__';window.__RC_DIM_CSS=C;
d.setAttribute('data-text-page',/\/guides\/(?:calc-|mdcalc-)/.test(location.pathname)?'calculator':'reading');var z=Number(s.getItem('rcm-text-size'));if([90,100,115,130].indexOf(z)<0)z=100;d.style.setProperty('--rc-text-scale',z/100);d.setAttribute('data-text-size',z);
var m=s.getItem('wgmr-theme-mode');if(m==='epaper'){m='light';s.setItem('wgmr-theme-mode',m);}if(['auto','light','dim','dark'].indexOf(m)<0){m=s.getItem('wgmr-dark')==='1'?'dark':'auto';s.setItem('wgmr-theme-mode',m);}
var t=m;if(m==='auto'){var h=new Date().getHours();t=h>=6&&h<18?'light':(h>=18&&h<22?'dim':'dark');}
d.setAttribute('data-theme-mode',m);s.setItem('wgmr-dark',t==='dim'||t==='dark'?'1':'0');
if(t==='dim'||t==='dark')d.setAttribute('data-theme','dark');
d.setAttribute('data-dimg','__G__');if(t==='dim'){d.setAttribute('data-shade','dim');if(document.readyState==='loading'){document.write('<link id="rc-dim-css" rel="stylesheet" href="'+C+'">');}else{var l=document.createElement('link');l.id='rc-dim-css';l.rel='stylesheet';l.href=C;document.head.appendChild(l);}}
}catch(e){}})();</script>
<script src="__JS__" defer></script>
<!-- /rc-theme-boot -->
"""


PENDING = []   # with write=False: the file writes/deletions a real run would make (for --check / --dry-run)
GROUPS_TOUCHED = []   # pages whose Dim ids patch() took from the patched page (written back to theme-dim-groups.json)

STRAY_BOOT = re.compile(r'<script>/\* Theme bootstrap:.*?</script>\n(?:<script src="/assets/theme\.\w+\.js" defer></script>\n)?', re.S)


def fingerprint(src: Path, stem: str, ext: str, write: bool = True) -> str:
    data = src.read_bytes()
    h = hashlib.sha256(data).hexdigest()[:10]
    dst = ASSETS / f"{stem}.{h}.{ext}"
    for old in ASSETS.glob(f"{stem}.*.{ext}"):
        if old != dst and re.fullmatch(rf"{re.escape(stem)}\.[0-9a-f]{{10}}\.{ext}", old.name):
            if write:
                prune_asset(old)
            elif may_prune(old):
                PENDING.append(f"delete assets/{old.name}")
    if not dst.exists():
        if write:
            dst.write_bytes(data)
        else:
            PENDING.append(f"write assets/{dst.name}")
    return f"/assets/{dst.name}"


DIM_URL = "/assets/theme-dim.css"


def prune_dim_fingerprints(write: bool = True):
    """Dim used to be fingerprinted (theme-dim.<hash>.css); it is now one stable file."""
    for old in ASSETS.glob("theme-dim.*.css"):
        if re.fullmatch(r"theme-dim\.[0-9a-f]{10}\.css", old.name):
            if write:
                prune_asset(old)
            elif may_prune(old):
                PENDING.append(f"delete assets/{old.name}")


def current_block(dry=False, rel=None, write=True):
    """The bootstrap block with the current file names. With rel, the page's own Dim ids are filled in
    (used by generators that write the block themselves, e.g. build_watch_pages.py).
    write=False: the real fingerprinted names, nothing written (--check / --dry-run).
    dry=True: placeholder names (/assets/theme.HASH.js), kept for tests that only need the block's shape."""
    if dry:
        js = "/assets/theme.HASH.js"
    else:
        js = fingerprint(ASSETS / "theme.js", "theme", "js", write)
        prune_dim_fingerprints(write)
    block = BOOT.replace("__DIM__", DIM_URL).replace("__JS__", js)
    if rel is not None:
        gpath = ASSETS / "theme-dim-groups.json"
        groups = json.loads(gpath.read_text(encoding="utf-8")) if gpath.exists() else {}
        block = block.replace("__G__", groups.get(rel, ""))
    from tools.landing_lighting import LANDINGS, lighting_block
    if rel in LANDINGS:
        return lighting_block(block, rel)
    if rel in ("kidney-care/map/index.html", "paratus/kidney-care.html"):
        from tools.locator.finder_appearance import scoped_block
        block = scoped_block(block, dry or not write)
    return block


def iter_pages():
    for p in sorted(REPO.rglob("*.html")):
        rel = p.relative_to(REPO)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        yield p


def patch(path: Path, block: str, dry: bool, groups: dict) -> str:
    html = path.read_text(encoding="utf-8")
    group_value = groups.get(path.relative_to(REPO).as_posix(), "")
    prior_groups = re.search(r"d\.setAttribute\('data-dimg','([^']*)'\)", html)
    if prior_groups and set(prior_groups.group(1).split()) == set(group_value.split()):
        group_value = prior_groups.group(1)  # Token order has no meaning; keep an unchanged block stable.
    block = block.replace("__G__", group_value)
    from tools.landing_lighting import LANDINGS, lighting_block, ensure_widget
    rel = path.relative_to(REPO).as_posix()
    if rel in LANDINGS:
        block = lighting_block(block, rel)
    elif rel in ("kidney-care/map/index.html", "paratus/kidney-care.html"):
        from tools.locator.finder_appearance import scoped_block
        block = scoped_block(block, dry)
    # The finder supplies its own critical Dim rules before the shared remainder.
    if 'id="lc-critical-dim"' in html:
        block = block.replace('id="rc-dim-css" rel="stylesheet"',
                              'id="rc-dim-css" rel="stylesheet" media="print" onload="this.media=String.fromCharCode(97,108,108)"')
    if BLOCK_RE.search(html):
        new = BLOCK_RE.sub(lambda _: block, html, count=1)
        new = new.replace(LEGACY, "")
        status = "refreshed"
    elif LEGACY in html:
        new = html.replace(LEGACY, block.rstrip("\n"), 1).replace(LEGACY, "")
        status = "replaced"
    elif rel in LANDINGS or HAS_DARK.search(html):
        m = HEAD_RE.search(html)
        if not m:
            return "no-head"
        new = html[:m.end()] + block + html[m.end():]
        status = "inserted"
    else:
        return "no-dark"
    new = LEGACY_RESTORE.sub("", new)
    # Kitchen pages were built from a page whose bootstrap had lost its markers, so they carried a second, stale copy.
    end = new.find("<!-- /rc-theme-boot -->")
    if end >= 0:
        new = new[:end] + STRAY_BOOT.sub("", new[end:])
    if status in ("replaced", "inserted"):
        # The Dim build ran on the page BEFORE it had the bootstrap, so its ids lack the theme.js source that the
        # block itself adds: take the ids from the patched page, and keep the groups map in step (Dec 5 2026 drift
        # fix: drugdb-pages converted ~3,500 freshly generated drug pages with the short ids, and the next sitemap
        # run rewrote them all with the full ids, after every drug rebuild).
        import build_theme_dim as btd
        rel = path.relative_to(REPO).as_posix()
        m = btd.DIMG_RE.search(new)
        if m:
            ids = btd.page_ids(path, new)
            if set(ids.split()) != set(m.group(2).split()):
                new = new[:m.start(2)] + ids + new[m.end(2):]
            if ids and groups.get(rel) != ids:
                groups[rel] = ids
                GROUPS_TOUCHED.append(rel)
    if rel in LANDINGS:
        new = ensure_widget(new, rel)
    if new == html:
        return "unchanged"
    if not dry:
        path.write_text(new, encoding="utf-8")
    return status


SW_PATH = REPO / "drugs" / "sw.js"
SW_RE = re.compile(r"var RC_THEME=.*?;/\*rc-theme\*/")


def patch_sw(block: str, dry: bool, groups=None) -> str:
    """Give the Dosis worker the current bootstrap (Dim groups left as __G__) so it can refresh pages saved
    for offline use before the themes existed or before a theme file was renamed (Nov 25 2026)."""
    if not SW_PATH.exists():
        return "no sw.js"
    js = SW_PATH.read_text(encoding="utf-8")
    if not SW_RE.search(js):
        return "sw.js has no RC_THEME marker (regenerate drug pages)"
    if groups is None:
        gpath = ASSETS / "theme-dim-groups.json"
        groups = json.loads(gpath.read_text(encoding="utf-8")) if gpath.exists() else {}
    def fam(pre):   # most common Dim ids among the pages directly in that folder
        c = Counter(v for k, v in groups.items() if k.startswith(pre) and k.count("/") == pre.count("/"))
        return c.most_common(1)[0][0] if c else ""
    payload = json.dumps({"boot": block, "legacy": LEGACY, "g": fam("drugs/"), "gs": fam("drugs/supplements/")}, ensure_ascii=False).replace("</", "<\\/")
    new = SW_RE.sub(lambda _: "var RC_THEME=" + payload + ";/*rc-theme*/", js, count=1)
    if new != js and not dry:
        SW_PATH.write_text(new, encoding="utf-8")
    return "updated" if new != js else "unchanged"


def dim_in_memory():
    """build_theme_dim.build() without writing: (groups, list of Dim files that would change)."""
    import build_theme_dim as btd
    css, _count, groups = btd.build()
    gjson = json.dumps(groups, indent=0, sort_keys=True) + "\n"
    stale = []
    for path, want in ((btd.OUT, css), (btd.MAP_OUT, gjson)):
        if not path.exists() or path.read_text(encoding="utf-8") != want:
            stale.append(f"write {path.relative_to(REPO)}")
    return groups, stale


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="report what a run would change; write nothing")
    ap.add_argument("--check", action="store_true", help="like --dry-run, and exit 1 if anything would change")
    ap.add_argument("--page")
    args = ap.parse_args()
    report = args.dry_run or args.check

    if report:
        groups, stale = dim_in_memory()
        PENDING.extend(stale)
        block = current_block(write=False)
    else:
        subprocess.run([sys.executable, str(REPO / "build_theme_dim.py")], check=True)
        block = current_block()
        gpath = ASSETS / "theme-dim-groups.json"
        groups = json.loads(gpath.read_text(encoding="utf-8")) if gpath.exists() else {}
    pages = [REPO / args.page] if args.page else list(iter_pages())
    tally, would = {}, []
    for p in pages:
        st = patch(p, block, report, groups)
        tally[st] = tally.get(st, 0) + 1
        if st == "no-head":
            print(f"  ! no <head>: {p.relative_to(REPO)}")
        elif st in ("refreshed", "replaced", "inserted"):
            would.append(f"{st} {p.relative_to(REPO)}")
    if GROUPS_TOUCHED:
        if report:
            PENDING.append("write assets/theme-dim-groups.json")
        else:   # same format as build_theme_dim.py writes
            (ASSETS / "theme-dim-groups.json").write_text(json.dumps(dict(sorted(groups.items())), indent=0, sort_keys=True) + "\n",
                                                          encoding="utf-8")
    if report:
        from tools.locator.finder_appearance import runtime
        name = "finder-theme." + hashlib.sha1(runtime()).hexdigest()[:10] + ".js"
        if (REPO / "kidney-care/index.html").exists() and not (ASSETS / name).exists():
            PENDING.append(f"write assets/{name}")
    print(("DRY RUN — " if report else "") + ", ".join(f"{k}: {v}" for k, v in sorted(tally.items())))
    if not args.page:
        sw = patch_sw(block, report, groups)
        print("drugs/sw.js: " + sw)
        if sw == "updated" and report:
            would.append("update drugs/sw.js")
    print("bootstrap: " + ", ".join(re.findall(r"/assets/theme[-a-z]*(?:\.[0-9a-f]{10})?\.(?:js|css)", block)))
    if report:
        todo = PENDING + would
        print(f"would change: {len(todo)}")
        for t in todo[:40]:
            print("  " + t)
        if len(todo) > 40:
            print(f"  … and {len(todo) - 40} more")
        if args.check and todo:
            sys.exit(1)


if __name__ == "__main__":
    main()
