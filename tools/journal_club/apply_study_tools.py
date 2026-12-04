#!/usr/bin/env python3
"""Journal Club study tools (Nov 30 2026, Dr. Rivero picked them from a checklist). Idempotent.

For every appraisal in journal-club/ (not the landing page unless noted) this patcher:
  1. wraps each h2-led block of <main> in <section class="section" id="..."> (the id moves from the h2 or box to the
     section, so the "On this page" links still work). "Questions for discussion" and "What we changed on the site"
     become <section class="jc-aside">, so Listen and tap-to-define skip them; bookmarks and search still see them.
     The hero gets class "hero" and its byline class "hero-meta" (the anchors the Academy scripts look for);
     <main> gets data-rc-main (the reading area for Focus mode);
  2. writes the "My verdict" recorder into the "Appraise it first" box (#appraise-first), with a tiny pre-paint
     script that switches to the "saved" line before first paint (no layout shift);
  3. adds a Glossary & abbreviations accordion (tools/journal_club/glossary_data.py: an entry is listed only when its
     pattern occurs in that page), and moves the "Source." citation into a .ref-section list (verbatim, plus the DOI
     already in the hero) so the side rail can show it; the rest of the source/disclaimer paragraph stays below;
  4. adds a "Search" pill to the "On this page" row (landing page: a search field in the hero);
  5. puts one <style id="jc-tools-css"> in the head and the script tags before </body>:
       guide-rail.<hash>.js, academy-glossary.<hash>.js, academy-focus.<hash>.js   (current Academy copies, reused)
       journal-club-listen.<hash>.js   academy-listen.js + easy-speech, with Journal Club wording ("this appraisal")
       journal-club-notes.<hash>.js    academy-notes.js in full Academy mode (highlights, notes, bookmarks, resume),
                                       with Journal Club wording and never writing the Academy's "Continue" key
       journal-club-search.<hash>.js   search dialog over journal-club/pagefind/
       journal-club-verdict.<hash>.js  the verdict recorder
     The two forks are built from the current Academy sources with exact, asserted replacements, so a change in the
     sources is picked up on the next run (and a replacement that no longer matches stops the run);
  6. builds the Pagefind index journal-club/pagefind/ (pip install 'pagefind[extended]'; without it the index is
     left as it is).

Re-run after editing an appraisal, the glossary data or any of the scripts above, and after patch_guide_rail.py /
tools/academy/apply_{listen,notes,focus,glossary_terms}.py re-fingerprint the shared Academy scripts.

    python3 tools/journal_club/apply_study_tools.py             # apply
    python3 tools/journal_club/apply_study_tools.py --no-index  # skip the Pagefind build
    python3 tools/journal_club/apply_study_tools.py --check     # exit 1 if anything would change
"""

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[2]))
from tools.asset_retention import prune_asset
import asyncio, hashlib, html, json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JC = ROOT / "journal-club"
ASSETS = ROOT / "assets"
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(ROOT))
from glossary_data import ABBR, TERMS, STATS, BASIC  # noqa: E402

HEX10 = r"[0-9a-f]{10}"
ASIDE = {"discuss", "changed"}
LABEL = {"chg": "Practice-changing", "inf": "Practice-informing", "pro": "Promising, not ready",
         "hyp": "Hypothesis-generating", "ew": "Evidence watch"}

# ─────────────────────────────── assets ────────────────────────────────
def current(name):
    """The one fingerprinted copy of a shared Academy/site script (assets/<name>.<hash>.js)."""
    hits = sorted(p.name for p in ASSETS.glob(name + ".*.js") if re.fullmatch(re.escape(name) + r"\." + HEX10 + r"\.js", p.name))
    if len(hits) > 1:
        # tools/asset_retention.py keeps recent older copies (Dec 2026), so several can exist: the current one is the
        # copy whose name is the hash of the unhashed source, else the one the Academy pages and Listen bundle name most
        src = ASSETS / (name + ".js")
        digest = hashlib.sha1 if name == "guide-rail" else hashlib.sha256
        want = f"{name}.{digest(src.read_bytes()).hexdigest()[:10]}.js" if src.exists() else None
        if want in hits:
            hits = [want]
        else:
            refs = {h: 0 for h in hits}
            for f in list((ROOT / "academy").glob("*.html")) + list(ASSETS.glob("academy-listen.*.js")):
                t = f.read_text(encoding="utf-8", errors="ignore")
                for h in hits:
                    refs[h] += t.count(h)
            best = max(refs.values())
            hits = [h for h in hits if refs[h] == best]
    if len(hits) != 1:
        raise SystemExit(f"expected exactly one assets/{name}.<hash>.js, found {hits}")
    return hits[0]


def fingerprint(name, data, write):
    out = f"{name}.{hashlib.sha256(data).hexdigest()[:10]}.js"
    if write:
        (ASSETS / out).write_bytes(data)
        for old in ASSETS.glob(name + ".*.js"):
            if old.name != out and re.fullmatch(re.escape(name) + r"\." + HEX10 + r"\.js", old.name):
                prune_asset(old)
    return out


def patched(src, reps, label):
    s = src
    for old, new, n in reps:
        c = s.count(old)
        if c != n:
            raise SystemExit(f"{label}: expected {n} x {old[:70]!r}, found {c}; update tools/journal_club/apply_study_tools.py")
        s = s.replace(old, new)
    return s


NOTES_REPS = [
    # full Academy mode on /journal-club/ (GUIDE stays false): every appraisal is a "module" for Resume ...
    ("var isModule = GUIDE || /-\\d{2}-/.test(FILE);", "var isModule = true;   /* Journal Club: every appraisal offers Resume */", 1),
    # ... but it never writes the Academy landing page's "Continue" card
    ("if (isModule && !GUIDE) localStorage.setItem(LAST_KEY,", "if (false) localStorage.setItem(LAST_KEY,", 1),
    ("Print this module", "Print this appraisal", 1),
    ("Select any text in this module", "Select any text in this appraisal", 1),
    ("Your notes &amp; bookmarks in other modules", "Your notes &amp; bookmarks on other pages", 1),
    ("when the module was updated", "when the appraisal was updated", 1),
    ("because the module text changed", "because the appraisal text changed", 1),
    ("'Tap again to forget every module'", "'Tap again to forget every page'", 1),
    ("Reading positions forgotten in every module.", "Reading positions forgotten on every page.", 1),
    ("'Renal Care Academy · ' + location.origin", "'Renal Care Matters Journal Club · ' + location.origin", 1),
    ("My notes · Renal Care Academy · ", "My notes · Journal Club · ", 1),
    ("esc(sec || 'Module')", "esc(sec || 'Appraisal')", 1),
]
LISTEN_REPS = [
    ('WORD = GUIDE ? "guide" : "module";', 'WORD = "appraisal";   /* Journal Club copy */', 1),
    ('artist: GUIDE ? "Renal Care Matters" : "Renal Care Academy"', 'artist: "Renal Care Matters"', 1),
]


def build_assets(write):
    worker = current("academy-piper-worker")
    sys.path.insert(0, str(ROOT))
    from tools.tts.lexicon import bundle_source     # medical pronunciation dictionary (Dec 4 2026)
    listen_src = (ASSETS / "vendor" / "easy-speech.iife.js").read_bytes() + b"\n;\n" + bundle_source() + b"\n;\n" + \
        patched((ASSETS / "academy-listen.js").read_text(encoding="utf-8"), LISTEN_REPS, "academy-listen.js").encode()
    listen_src = listen_src.replace(b"__PIPER_WORKER__", ("/assets/" + worker).encode())
    notes_src = patched((ASSETS / "academy-notes.js").read_text(encoding="utf-8"), NOTES_REPS, "academy-notes.js").encode()
    head = b"/* Journal Club copy, generated by tools/journal_club/apply_study_tools.py from the Academy source; do not edit. */\n"
    return {
        "rail": current("guide-rail"),
        "glossary": current("academy-glossary"),
        "focus": current("academy-focus"),
        "listen": fingerprint("journal-club-listen", head + listen_src, write),
        "notes": fingerprint("journal-club-notes", head + notes_src, write),
        "search": fingerprint("journal-club-search", (ASSETS / "journal-club-search.js").read_bytes(), write),
        "verdict": fingerprint("journal-club-verdict", (ASSETS / "journal-club-verdict.js").read_bytes(), write),
    }

# ─────────────────────────────── HTML helpers ──────────────────────────
TAG = re.compile(r"<!--.*?-->|<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>", re.S)
VOID = {"br", "img", "input", "hr", "meta", "link", "source", "wbr", "col", "area", "base", "embed", "track", "param"}


def top_level(s):
    """[(start, end, tag)] for each element directly inside the fragment s."""
    out, depth, start, tag = [], 0, None, None
    for m in TAG.finditer(s):
        if m.group(0).startswith("<!--"):
            continue
        close, name, selfc = m.group(1), m.group(2).lower(), m.group(3)
        if name in VOID or selfc:
            continue
        if not close:
            if depth == 0:
                start, tag = m.start(), name
            depth += 1
        else:
            depth -= 1
            if depth == 0 and start is not None:
                out.append((start, m.end(), tag))
                start = None
    return out


def text_of(fragment):
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", fragment or "", flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def slugify(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:40] or "section"


def strip_id(open_tag):
    m = re.search(r'\sid="([^"]+)"', open_tag)
    return (open_tag.replace(m.group(0), "", 1), m.group(1)) if m else (open_tag, None)


def sectionize(main_inner):
    """Wrap h2-led blocks in <section>. Returns the new inner HTML (unchanged if already done)."""
    if '<section class="section"' in main_inner:
        return main_inner
    els = top_level(main_inner)
    pieces, cur, last = [], None, 0
    def flush():
        nonlocal cur
        if cur:
            sid, cls, parts = cur
            pieces.append(f'<section class="{cls}" id="{sid}">\n' + "".join(parts).strip("\n") + "\n</section>\n")
            cur = None
    for (a, b, tag) in els:
        frag = main_inner[a:b]
        gap = main_inner[last:a]
        last = b
        op = re.match(r"<[^>]+>", frag).group(0)
        is_tail = (tag == "p" and 'class="ref' in op) or (tag == "a" and 'class="back"' in op)
        heads = tag == "h2" or (tag == "div" and "appraise-first" not in op and re.search(r"<h2\b", frag))
        if is_tail:
            flush()
            pieces.append(gap + frag)
            continue
        if heads:
            flush()
            sid = None
            new_op, sid = strip_id(op)
            if not sid and tag == "div":
                h = re.search(r"<h2\b[^>]*>", frag)
                nh, sid = strip_id(h.group(0))
                if sid:
                    frag = frag.replace(h.group(0), nh, 1)
            frag = new_op + frag[len(op):]
            if not sid:
                sid = slugify(text_of(re.search(r"<h2\b[^>]*>(.*?)</h2>", frag, re.S).group(1)).split(":")[0])
            cur = (sid, "jc-aside" if sid in ASIDE else "section", ["\n" + frag])
            continue
        if cur:
            cur[2].append(gap + frag)
        else:
            pieces.append(gap + frag)
    flush()
    tail = main_inner[last:]
    return "".join(pieces) + tail


# ─────────────────────────────── page parts ────────────────────────────
def glossary_html(page_text):
    def pick(entries, flags):
        out = [(l, d) for (l, d, rx) in entries if re.search(rx, page_text, flags)]
        return sorted(out, key=lambda x: x[0].lower())
    # Advanced statistics live in Numbers; clinical abbreviations and descriptive basics live in Glossary.
    def normalized_label(label):
        return re.sub(r'\s*\([^)]*\)', '', label).strip().lower()
    labels = [label for t in STATS for label in [t['label']] + t.get('aliases', [])]
    stats_labels = {normalized_label(label) for label in labels}
    stats_labels.update(form.lower() for label in labels for form in re.findall(r'\(([^)]+)\)', label))
    migrated = {"absolute risk increase", "blinding", "c statistic", "carryover effect", "certainty of evidence",
                "cohort study", "composite end point", "confounding", "crossover trial", "decision-curve analysis",
                "diagnostic yield", "double-blind", "end point", "external validation", "hazard ratio",
                "multivariable-adjusted", "number needed to harm", "open-label", "phase 2 trial", "placebo",
                "randomized", "re-adjudication", "run-in", "surrogate marker", "unadjusted analysis",
                "unsupervised clustering", "washout", "stopping early for benefit", "geospatial modeling",
                "heritability", "polygenic risk score", "intention-to-treat", "intention-to-treat (itt)",
                "sham", "sham control"}
    # Each statistical concept has one rendered home, including abbreviation forms.
    def numbers_owns(label):
        return normalized_label(label) in stats_labels or any(
            re.fullmatch(t['pattern'], label, re.I) or label in t['forms'] for t in STATS)
    ab = pick([t for t in ABBR if not numbers_owns(t[0])], 0)
    te = pick([t for t in TERMS if normalized_label(t[0]) not in stats_labels | migrated], re.I)
    basics = [t for t in BASIC if re.search(t['pattern'], page_text, re.I)]
    if not ab and not te and not basics:
        return ""
    dl = lambda rows: "<dl>" + "".join(f"<dt>{html.escape(l)}</dt><dd>{html.escape(d)}</dd>" for l, d in rows) + "</dl>"
    body = (("<h4>Abbreviations</h4>" + dl(ab)) if ab else "") + (("<h4>Terms</h4>" + dl(te)) if te else "")
    if basics:
        from build_numbers import js_pattern
        rows = ''
        for t in sorted(basics, key=lambda t: t['label'].lower()):
            attrs = (f'data-gl-pattern="{html.escape(js_pattern(t), quote=True)}" '
                     f'data-gl-forms="{html.escape(json.dumps(t["forms"]), quote=True)}"')
            rows += f'<dt {attrs}>{html.escape(t["label"])}</dt><dd>{html.escape(t["definition"])}</dd>'
        body += '<h4>Basic terms</h4><dl>' + rows + '</dl>'
    icon = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/>'
            '<path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>')
    return ("<!-- JC-GLOSSARY-START -->\n"
            '<section class="glossary-section" aria-label="Glossary and abbreviations">'
            f'<details class="glossary-acc"><summary>{icon}<span>Glossary &amp; abbreviations</span>'
            f'<span class="jc-gl-n">{len(ab) + len(te) + len(basics)} terms used in this appraisal</span></summary>'
            f'<div class="jc-gl-body">{body}</div></details></section>\n'
            "<!-- JC-GLOSSARY-END -->\n")


def ref_split(s):
    """<p class="ref"><b>Source.</b> CITATION<br><br>REST</p> -> .ref-section list + <p class="ref jc-about">REST</p>."""
    if 'class="ref-section' in s:
        return s
    m = re.search(r'<p class="ref"><b>Source\.</b>\s*(.*?)<br><br>(.*?)</p>', s, re.S)
    if not m:
        return s
    doi = re.search(r'<a href="(https://doi\.org/[^"]+)"[^>]*>(doi:[^<]+)</a>', s)
    link = f' <a href="{doi.group(1)}" rel="noopener">{doi.group(2)}</a>' if doi else ""
    new = ('<div class="ref-section jc-refs" id="source"><h2 class="jc-refs-h">Source</h2>'
           f'<ol><li>{m.group(1).strip()}{link}</li></ol></div>\n'
           f'  <p class="ref jc-about">{m.group(2).strip()}</p>')
    return s[:m.start()] + new + s[m.end():]


def verdict_form(our_key):
    keys = ["chg", "inf", "pro", "hyp"] + (["ew"] if our_key == "ew" else [])
    opts = "".join(f'<label class="jcv-o jcv-{k}"><input type="radio" name="jcv-v" value="{k}"><span>{LABEL[k]}</span></label>' for k in keys)
    certs = "".join(f'<label class="jcv-o jcv-c"><input type="radio" name="jcv-c" value="{k}"><span>{v}</span></label>'
                    for k, v in (("h", "High"), ("m", "Moderate"), ("l", "Low"), ("vl", "Very low")))
    pre = ('<script>try{if(localStorage.getItem("rcm-jc-verdict:"+location.pathname.split("/").pop().replace(/\\.html$/,"")))'
           'document.getElementById("appraise-first").classList.add("jcv-has")}catch(e){}</script>')
    return ("<!-- JCV-START -->"
            '<div class="jcv rcn-ui" data-pagefind-ignore="all">'
            '<form class="jcv-form" novalidate onsubmit="return false" aria-label="Record your own verdict before you read ours">'
            '<fieldset class="jcv-fs"><legend>Your verdict</legend><div class="jcv-opts">' + opts + '</div></fieldset>'
            '<fieldset class="jcv-fs"><legend>Your certainty <span class="jcv-opt">(optional)</span></legend><div class="jcv-opts">' + certs + '</div></fieldset>'
            '<label class="jcv-why"><span>Your main reason, in one line <span class="jcv-opt">(optional)</span></span>'
            '<input type="text" name="jcv-r" maxlength="160" autocomplete="off"></label>'
            '<div class="jcv-act"><button type="submit" class="jcv-btn">Save my verdict</button>'
            '<span class="jcv-priv">Saved on this device only. Nothing is sent.</span></div>'
            '<p class="jcv-msg" role="status" aria-live="polite"></p></form>'
            '<div class="jcv-sum"><span class="jcv-sum-t">You recorded your own verdict on this device.</span>'
            '<button type="button" class="jcv-btn" data-jcv-act="show">Compare with ours</button>'
            '<button type="button" class="jcv-btn jcv-ghost" data-jcv-act="edit">Change my verdict</button></div>'
            '<div class="jcv-cmp" hidden></div>'
            "</div>" + pre + "<!-- JCV-END -->")


SEARCH_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" width="15" height="15"><circle cx="11" cy="11" r="7" fill="none" '
               'stroke="currentColor" stroke-width="2.2"/><path d="M20 20l-4.2-4.2" stroke="currentColor" stroke-width="2.2" '
               'stroke-linecap="round"/></svg>')
TOC_PILL = f'<a class="jcs-pill" href="/journal-club/?search=" data-jc-search>{SEARCH_ICON}<span>Search</span></a>'
HERO_FIELD = ("<!-- JC-SEARCH-HERO-START -->"
              f'<button type="button" class="jcs-field" data-jc-search aria-label="Search the Journal Club">{SEARCH_ICON}'
              '<span>Search every appraisal</span><kbd>/</kbd></button>'
              "<!-- JC-SEARCH-HERO-END -->")

CSS = r"""
:root{--white:#fff;--text-muted:#5b6678;--text-faint:#5b6678;}
html[data-theme~="dark"]{--white:#172235;--text-muted:#9ba6b8;--text-faint:#9ba6b8;}
.a-main section[id],.a-main .ref-section{scroll-margin-top:72px;}
/* nothing in the body may run past the text column (Dr. Rivero, Nov 30 2026: a visual abstract overflowed the page) */
.a-main img,.a-main picture,.a-main svg,.a-main video{max-width:100%;height:auto;}
.a-main section.section>h2:first-child,.a-main section.jc-aside>h2:first-child{margin-top:38px;}
/* search entry points (written in the HTML, so nothing moves when the script loads) */
.jcs-pill{display:inline-flex;align-items:center;gap:6px;font:700 13px/1 Inter,system-ui,sans-serif;color:#fff!important;background:#4B3280!important;border:1px solid #4B3280!important;border-radius:999px;padding:8px 12px;text-decoration:none;}
.jcs-pill svg{flex:none;}
html[data-theme~="dark"] .jcs-pill{background:#3b2a66!important;border-color:#b9a3e3!important;}
.jcs-field{display:flex;align-items:center;gap:10px;width:100%;max-width:560px;margin:16px 0 4px;padding:12px 16px;border-radius:14px;cursor:text;border:1px solid rgba(75,50,128,.28);background:rgba(255,255,255,.92);color:#3d4a5c;font:500 15px/1.3 Manrope,Inter,system-ui,sans-serif;text-align:left;box-shadow:0 2px 10px rgba(40,24,80,.10);}
.jcs-field svg{width:18px;height:18px;flex:none;color:#4B3280;}
.jcs-field kbd{margin-left:auto;font:600 11px/1 Inter,system-ui,sans-serif;padding:3px 6px;border-radius:5px;border:1px solid #c9d3df;color:#5b6678;display:none;}
@media (hover:hover) and (pointer:fine){.jcs-field kbd{display:inline-block;}}
html[data-theme~="dark"] .jcs-field{background:rgba(20,28,42,.9);color:#c9d3df;border-color:#3a4a62;}
html[data-theme~="dark"] .jcs-field svg{color:#c4b5fd;}
html[data-theme~="dark"] .jcs-field kbd{color:#c9d3df;border-color:#3a4a62;}
.jcs-pill:focus-visible,.jcs-field:focus-visible{outline:3px solid #c9a227;outline-offset:2px;}
/* Listen: no figure slideshow here (Dr. Rivero's checklist); reserve the Listen row's space before the script adds it */
.rcm-tts-show{display:none!important;}
.a-hero .in:not(:has(.rcm-tts-row)) .hero-meta{padding-bottom:var(--jc-tts-h,50px);}
html.jc-no-tts .a-hero .in .hero-meta{padding-bottom:0;}
.a-hero .rcm-tts-row{margin:12px 0 4px;}
@media print{.jcs-pill,.jcs-field{display:none!important;}.a-hero .hero-meta{padding-bottom:0!important;}}
/* verdict recorder */
#appraise-first .jcv{font:inherit;color:inherit;margin-top:12px;}
.jcv-form{display:block;}
.jcv-fs{border:0;margin:0 0 10px;padding:0;min-width:0;}
.jcv-fs legend{font:800 12.5px/1.3 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--purple);padding:0;margin:0 0 6px;}
.jcv-opt{font-weight:600;text-transform:none;letter-spacing:0;color:var(--muted);}
.jcv-opts{display:flex;flex-wrap:wrap;gap:6px;}
.jcv-o{position:relative;display:inline-flex;}
.jcv-o input{position:absolute;opacity:0;width:1px;height:1px;}
.jcv-o span{display:inline-flex;align-items:center;min-height:36px;padding:6px 12px;border-radius:999px;border:1.5px solid var(--border);background:var(--card);color:var(--text);font:700 13px/1.2 Inter,system-ui,sans-serif;cursor:pointer;}
.jcv-o input:checked+span{border-color:var(--purple);background:#4B3280;color:#fff;}
html[data-theme~="dark"] .jcv-o input:checked+span{background:#3b2a66;border-color:#b9a3e3;color:#fff;}
.jcv-o input:focus-visible+span{outline:3px solid #c9a227;outline-offset:2px;}
.jcv-why{display:block;margin:0 0 10px;}
.jcv-why>span{display:block;font:800 12.5px/1.3 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--purple);margin:0 0 6px;}
.jcv-why input{width:100%;box-sizing:border-box;min-height:42px;border:1.5px solid var(--border);border-radius:10px;background:var(--card);color:var(--text);padding:8px 12px;font:500 16px/1.3 Manrope,Inter,system-ui,sans-serif;}
.jcv-why input:focus{outline:3px solid #c9a227;outline-offset:1px;}
.jcv-act{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;}
.jcv-btn{min-height:40px;padding:8px 16px;border-radius:10px;border:1.5px solid #4B3280;background:#4B3280;color:#fff;font:700 14px/1.2 Inter,system-ui,sans-serif;cursor:pointer;}
.jcv-btn:focus-visible{outline:3px solid #c9a227;outline-offset:2px;}
.jcv-ghost{background:transparent;color:var(--purple);}
html[data-theme~="dark"] .jcv-btn{background:#3b2a66;border-color:#b9a3e3;}
html[data-theme~="dark"] .jcv-ghost{background:transparent;color:#d6c8f5;}
.jcv-del{border-color:#b42318;color:#b42318;}
html[data-theme~="dark"] .jcv-del{border-color:#fca5a5;color:#fca5a5;}
.jcv-priv{font-size:13px;color:var(--muted);}
#appraise-first .jcv-msg{margin:6px 0 0;font-size:14px;font-weight:700;color:#b42318;}
html[data-theme~="dark"] #appraise-first .jcv-msg{color:#fca5a5;}
#appraise-first .jcv-msg:empty{display:none;}
.jcv-sum{display:none;align-items:center;gap:8px 10px;flex-wrap:wrap;}
.jcv-sum-t{flex:1 1 220px;min-width:0;font-weight:700;color:var(--text);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
#appraise-first.jcv-has .jcv-form{display:none;}
#appraise-first.jcv-has .jcv-sum{display:flex;}
#appraise-first.jcv-open [data-jcv-act="show"]{display:none;}
.jcv-cmp{margin-top:12px;padding-top:12px;border-top:1px solid rgba(75,50,128,.22);}
.jcv-h{font:800 17px/1.3 Inter,system-ui,sans-serif!important;color:var(--text)!important;margin:0 0 10px!important;}
.jcv-h:focus{outline:none;}
.jcv-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;}
.jcv-col{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:12px 14px;}
#appraise-first .jcv-col p{margin:0 0 8px;font-size:15px;}
#appraise-first .jcv-who{font:800 12px/1.2 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);}
#appraise-first .jcv-lab{font:700 12.5px/1.3 Inter,system-ui,sans-serif;color:var(--muted);margin:10px 0 4px!important;}
.jcv-badge{display:inline-flex;align-items:center;gap:7px;font:800 11.5px/1 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;border-radius:999px;padding:7px 11px;}
.jcv-badge:before{content:"";width:8px;height:8px;border-radius:50%;background:currentColor;}
.jcv-cmp .vd{display:inline-flex;align-items:center;gap:7px;font:800 11.5px/1 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;border-radius:999px;padding:7px 11px;}
.jcv-cmp .vd:before{content:"";width:8px;height:8px;border-radius:50%;background:currentColor;}
.jcv-chg,.jcv-cmp .vd.chg{background:#dcfce7;color:#14532d;}
.jcv-inf,.jcv-cmp .vd.inf{background:#dbeafe;color:#1e3a8a;}
.jcv-pro,.jcv-cmp .vd.pro{background:#fef3c7;color:#713f12;}
.jcv-hyp,.jcv-cmp .vd.hyp{background:#ede9fe;color:#4c1d95;}
.jcv-ew,.jcv-cmp .vd.ew{background:#fee2e2;color:#7f1d1d;}
.jcv-c{background:var(--soft);color:var(--text);}
.jcv-o.jcv-chg,.jcv-o.jcv-inf,.jcv-o.jcv-pro,.jcv-o.jcv-hyp,.jcv-o.jcv-ew,.jcv-o.jcv-c{background:none;color:inherit;}
html[data-theme~="dark"] .jcv-chg,html[data-theme~="dark"] .jcv-cmp .vd.chg{background:rgba(74,222,128,.16);color:#86efac;}
html[data-theme~="dark"] .jcv-inf,html[data-theme~="dark"] .jcv-cmp .vd.inf{background:rgba(96,165,250,.16);color:#93c5fd;}
html[data-theme~="dark"] .jcv-pro,html[data-theme~="dark"] .jcv-cmp .vd.pro{background:rgba(250,204,21,.14);color:#fde68a;}
html[data-theme~="dark"] .jcv-hyp,html[data-theme~="dark"] .jcv-cmp .vd.hyp{background:rgba(167,139,250,.16);color:#c4b5fd;}
html[data-theme~="dark"] .jcv-ew,html[data-theme~="dark"] .jcv-cmp .vd.ew{background:rgba(248,113,113,.16);color:#fca5a5;}
html[data-theme~="dark"] .jcv-o.jcv-chg,html[data-theme~="dark"] .jcv-o.jcv-inf,html[data-theme~="dark"] .jcv-o.jcv-pro,html[data-theme~="dark"] .jcv-o.jcv-hyp,html[data-theme~="dark"] .jcv-o.jcv-ew,html[data-theme~="dark"] .jcv-o.jcv-c{background:none;color:inherit;}
#appraise-first .jcv-cl{list-style:none;padding:0!important;margin:0;}
#appraise-first .jcv-cl li{margin:0 0 6px!important;font-size:14.5px!important;line-height:1.45;color:var(--text-mid);}
.jcv-cw{color:var(--text-mid);}
#appraise-first .jcv-r{font-style:italic;color:var(--text-mid);}
#appraise-first .jcv-none{color:var(--muted);font-size:14px;}
#appraise-first .jcv-note2{margin:12px 0 10px!important;font-size:14.5px;color:var(--text-mid);}
@media (max-width:640px){.jcv-grid{grid-template-columns:1fr;}.jcv-o span{min-height:40px;}}
@media print{.jcv-form,.jcv-sum .jcv-btn,.jcv-act{display:none!important;}}
/* glossary and source (the side rail clones .jc-gl-body and the source list) */
.glossary-section{margin:34px 0 0;}
.glossary-acc{border:1px solid var(--border);border-radius:12px;background:var(--card);overflow:hidden;}
.glossary-acc>summary{cursor:pointer;list-style:none;padding:15px 20px;font:600 15px/1.3 Inter,system-ui,sans-serif;color:var(--text);display:flex;align-items:center;gap:10px;}
.glossary-acc>summary::-webkit-details-marker{display:none;}
.glossary-acc>summary svg{flex:none;color:var(--teal);}
.glossary-acc>summary:focus-visible{outline:3px solid #c9a227;outline-offset:-3px;}
.jc-gl-n{margin-left:auto;font-weight:500;font-size:12.5px;color:var(--muted);}
.jc-gl-body{padding:4px 22px 18px;font-size:14px;line-height:1.6;color:var(--text-mid);}
.jc-gl-body h4{font:700 13px/1.3 Inter,system-ui,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);margin:10px 0 6px;}
.jc-gl-body dl{display:grid;grid-template-columns:minmax(80px,max-content) 1fr;column-gap:14px;row-gap:6px;margin:0 0 12px;}
.jc-gl-body dt{font-weight:700;color:var(--text);}
.jc-gl-body dd{margin:0;}
@media (max-width:640px){.jc-gl-body{padding:4px 16px 16px;}.jc-gl-body dl{grid-template-columns:1fr;row-gap:2px;}.jc-gl-body dd{margin:0 0 8px;}}
.jc-refs{margin:28px 0 0;border-top:1px solid var(--border);padding-top:16px;}
html.rcm-rail-on .ref-section.jc-refs{display:block!important;}
.jc-refs-h{font:800 13px/1.3 Inter,system-ui,sans-serif!important;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)!important;margin:0 0 8px!important;}
.jc-refs ol{margin:0;padding-left:22px;}
.jc-refs li{font-size:14.5px!important;color:var(--muted)!important;}
.a-main p.ref.jc-about{border-top:0;padding-top:0;margin-top:14px;}
"""
HEAD = ("<!-- JC-TOOLS-HEAD-START -->\n"
        "<script>(function(){try{if(!('speechSynthesis' in window))document.documentElement.classList.add('jc-no-tts')}catch(e){}})()</script>\n"
        '<noscript><style>.a-hero .in .hero-meta{padding-bottom:0!important}.jcv,.jcs-pill,.jcs-field{display:none!important}</style></noscript>\n'
        '<style id="jc-tools-css">' + CSS + "</style>\n"
        "<!-- JC-TOOLS-HEAD-END -->\n")
HEAD_RE = re.compile(r"<!-- JC-TOOLS-HEAD-START -->.*?<!-- JC-TOOLS-HEAD-END -->\n?", re.S)
TAIL_RE = re.compile(r"<!-- JC-TOOLS-START -->.*?<!-- JC-TOOLS-END -->\n?", re.S)


def tail_tags(a, appraisal):
    names = (["rail", "glossary", "notes", "focus", "listen", "search", "verdict"] if appraisal else ["search"])
    return ("<!-- JC-TOOLS-START -->\n" + "".join(f'<script defer src="/assets/{a[n]}"></script>\n' for n in names)
            + "<!-- JC-TOOLS-END -->\n")


def process_appraisal(s, a):
    s = HEAD_RE.sub("", s)
    s = TAIL_RE.sub("", s)
    # hero anchors for the shared scripts
    s = s.replace('<section class="a-hero"><div class="in">', '<section class="a-hero hero"><div class="in">', 1)
    s = s.replace('<p class="a-meta">', '<p class="a-meta hero-meta">', 1)
    if "data-jc-search" not in s:
        s = re.sub(r'(<nav class="toc" aria-label="On this page">)', r"\1" + TOC_PILL, s, count=1)
    s = s.replace('<main class="a-main">', '<main class="a-main" data-rc-main>', 1)
    # sections
    m = re.search(r'(<main class="a-main" data-rc-main>)(.*)(</main>)', s, re.S)
    inner = sectionize(m.group(2))
    inner = ref_split(inner)
    # verdict recorder
    our = re.search(r'<span class="vd (\w+)">', s)
    form = verdict_form(our.group(1) if our else "")
    if "<!-- JCV-START -->" in inner:
        inner = re.sub(r"<!-- JCV-START -->.*?<!-- JCV-END -->", lambda _: form, inner, count=1, flags=re.S)
    else:
        i = inner.find('id="appraise-first"')
        j = inner.find("</div>", i)
        inner = inner[:j] + form + inner[j:]
    # glossary: from the page's own text (hero + main, without the glossary and the recorder)
    inner = re.sub(r"<!-- JC-NUMBERS-START -->.*?<!-- JC-NUMBERS-END -->\n?", "", inner, flags=re.S)
    inner = re.sub(r"<!-- JC-GLOSSARY-START -->.*?<!-- JC-GLOSSARY-END -->\n(?:  )?", "", inner, flags=re.S)
    hero = re.search(r'<section class="a-hero hero">.*?</section>', s, re.S).group(0)
    page_text = text_of(hero + re.sub(r"<!-- JCV-START -->.*?<!-- JCV-END -->", "", inner, flags=re.S))
    from build_numbers import numbers_html
    gl = glossary_html(page_text) + numbers_html(page_text)
    k = inner.find('<div class="ref-section')
    if k < 0:
        k = inner.find('<p class="ref')
    inner = inner[:k] + gl + "  " + inner[k:] if k >= 0 else inner + gl
    s = s[:m.start(2)] + inner + s[m.end(2):]
    anchor = '<style id="jc-lb-css">' if '<style id="jc-lb-css">' in s else "</head>"
    s = s.replace(anchor, HEAD + anchor, 1)
    i = s.rfind("</body>")
    s = s[:i] + tail_tags(a, True) + s[i:]
    return s


def process_landing(s, a):
    s = HEAD_RE.sub("", s)
    s = TAIL_RE.sub("", s)
    s = re.sub(r"<!-- JC-SEARCH-HERO-START -->.*?<!-- JC-SEARCH-HERO-END -->\n?", "", s, flags=re.S)
    s = s.replace('<div class="w-stats">', HERO_FIELD + "\n" + '<div class="w-stats">', 1)
    # before finalize.py's hero style (it re-appends that block at the end of <head>), so neither tool churns the other
    anchor = '<style id="jc-hero-css">' if '<style id="jc-hero-css">' in s else "</head>"
    s = s.replace(anchor, HEAD + anchor, 1)
    i = s.rfind("</body>")
    return s[:i] + tail_tags(a, False) + s[i:]


def share_slot(s):
    """Keep patch_share_slot.py's output (it places the slot after .hero-meta), so its --check stays clean."""
    import patch_share_slot
    new, _ = patch_share_slot.patch(s)
    return new

# ─────────────────────────────── search index ──────────────────────────
EXCLUDE = [".jc-numbers", "form", "button", "script", "style", "noscript", "template", ".jcv", ".toc", ".back", ".glossary-section",
           ".rcm-share", ".rcm-share-slot", ".rcm-tts-ui", ".rcn-ui", "[aria-hidden='true']", ".jcs-field", ".jcs-pill"]


def record(page):
    s = page.read_text(encoding="utf-8")
    m = re.search(r"<main\b[^>]*>(.*)</main>", s, re.S)
    body = m.group(1)
    body = re.sub(r'<div class="box first" id="appraise-first">.*?<!-- JCV-END --></div>', "", body, flags=re.S)
    def sec(mm):
        block, sid = mm.group(0), mm.group(1)
        return re.sub(r"<(h[23])(?![^>]*\bid=)([^>]*)>", lambda h: f'<{h.group(1)} id="{sid}"{h.group(2)}>', block, count=1)
    body = re.sub(r'<(?:section|div)\b[^>]*\bid="([^"]+)"[^>]*>.*?(?=<section\b|<div class="ref-section|$)', sec, body, flags=re.S)
    h1 = re.search(r"<h1\b[^>]*>(.*?)</h1>", s, re.S)
    title = text_of(h1.group(1)) if h1 else page.stem
    if page.name == "index.html":
        sub = re.search(r'<p class="w-lead hero-tagline">(.*?)</p>', s, re.S)
        meta = '<span data-pagefind-meta="kind">About the Journal Club</span>'
        url = "/"  # Pagefind resolves URLs under its /journal-club/ base.
    elif page.name == "reading-the-numbers.html":
        sub = re.search(r'<p class="a-dek hero-tagline">(.*?)</p>', s, re.S)
        meta = '<span data-pagefind-meta="kind">Journal Club reference</span>'
        url = f"/{page.stem}"
    else:
        sub = re.search(r'<p class="a-dek hero-tagline">(.*?)</p>', s, re.S)
        vd = re.search(r'<span class="vd \w+">(.*?)</span>', s)
        tag = re.search(r'<span class="tag">(.*?)</span>', s)
        verdict = text_of(vd.group(1)) if vd else ""
        meta = (f'<span data-pagefind-meta="kind">Appraisal</span><span data-pagefind-meta="verdict">{html.escape(verdict)}</span>'
                f'<span data-pagefind-filter="verdict">{html.escape(verdict)}</span>'
                + (f'<span data-pagefind-meta="design">{html.escape(text_of(tag.group(1)))}</span>' if tag else ""))
        url = f"/{page.stem}"  # Avoid duplicating the runtime /journal-club/ base.
    doc = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title></head><body>'
           f'<main data-pagefind-body><div data-pagefind-ignore="index">{meta}</div><h1>{html.escape(title)}</h1>'
           + (f"<p>{sub.group(1)}</p>" if sub else "") + body + "</main></body></html>")
    return url, doc


async def build_index(pages):
    from pagefind.index import PagefindIndex, IndexConfig
    out = JC / "pagefind"
    tmp = JC / "pagefind.tmp"
    shutil.rmtree(tmp, ignore_errors=True)
    cfg = IndexConfig(exclude_selectors=EXCLUDE, force_language="en", output_path=str(tmp))
    async with PagefindIndex(config=cfg) as index:
        for p in pages:
            url, doc = record(p)
            await index.add_html_file(content=doc, url=url)
        await index.write_files(output_path=str(tmp))
    shutil.rmtree(out, ignore_errors=True)
    tmp.rename(out)
    for junk in list(out.glob("pagefind-ui*")) + [out / n for n in ("pagefind-highlight.js", "pagefind-modular-ui.js",
            "pagefind-modular-ui.css", "pagefind-component-ui.js", "pagefind-component-ui.css")]:
        if junk.exists():
            junk.unlink()
    return len(pages)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    check = "--check" in argv
    a = build_assets(write=not check)
    changed = []
    pages = sorted(JC.glob("*.html"))
    for p in pages:
        old = p.read_text(encoding="utf-8")
        if p.name == "reading-the-numbers.html":
            from build_numbers import build_page
            new = build_page()
            new = process_landing(new, a)
        else:
            new = process_landing(old, a) if p.name == "index.html" else process_appraisal(old, a)
        new = share_slot(new)
        if new != old:
            changed.append(p.name)
            if not check:
                p.write_text(new, encoding="utf-8")
    print(f"journal club study tools: {len(changed)} page(s) " + ("would change" if check else "updated") +
          (": " + ", ".join(changed) if changed else ""))
    if check:
        sys.exit(1 if changed else 0)
    if "--no-index" not in argv:
        try:
            import pagefind  # noqa: F401
            n = asyncio.run(build_index(pages))
            files = [f for f in (JC / "pagefind").rglob("*") if f.is_file()]
            print(f"journal club search index: {n} pages, {len(files)} files, {sum(f.stat().st_size for f in files) / 1e6:.2f} MB")
        except ImportError:
            print("journal club search: pagefind not installed (pip install 'pagefind[extended]'); index left as it is")


if __name__ == "__main__":
    main()
