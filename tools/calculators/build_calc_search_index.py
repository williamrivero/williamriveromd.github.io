#!/usr/bin/env python3
"""Search index for the calculator library (Dec 1 2026): guides/calc-search-index.json.

Read from inside every guides/calc-*.html (plus EXTRA: library cards that link to a tool elsewhere, keyed by the card href): title, meta description and keywords, h2/h3/h4 headings, nav-strip labels,
formula / score names, abbreviations in the page (glossary <dt>, figure abbreviation lists, "Term (ABBR)" pairs) and
distinctive body words. guides/calculators.html (assets/calc-index.js) fetches it on first focus of the search box. Deterministic:
the same pages give the same bytes.

    python3 tools/calculators/build_calc_search_index.py
"""
import html
import json
import re
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
G = REPO / "guides"
STOP = set("""a an and are as at be but by can do does for from has have if in into is it its may more most not of on or
per such than that the their them then there these this those to up use used uses using was were what when which who will
with within you your yes no all any each other only also very much many some our we one two three four five six""".split())


def text(s: str) -> str:
    s = re.sub(r"<(script|style|svg|template)\b.*?</\1>", " ", s, flags=re.S | re.I)
    s = re.sub(r'<(span|div|p|li)[^>]*data-lang="(?:tl|ceb|kap)"[^>]*>.*?</\1>', " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


# Library cards that link to a tool outside guides/calc-*.html: (card href, page file, extra search terms).
# The record's "h" is the card's href, so assets/calc-index.js matches it to the card.
EXTRA = [
    ("/drugs/scpwd-calculator.html", REPO / "drugs" / "scpwd-calculator.html",
     "senior citizen · senior · PWD · person with disability · discount · 20% · 20 percent · VAT · VAT-exempt · "
     "medicine price · drugstore · pharmacy · RA 9994 · RA 10754 · OSCA · BIR · SC/PWD · professional fee · "
     "doctor's fee · laboratory · diagnostic test · dental · hemodialysis · hospital bill · PhilHealth · HMO"),
]


def main():
    pages = sorted(G.glob("calc-*.html"))
    bodies, recs = {}, []
    extra_k = {}
    for href, path, terms in EXTRA:
        if path.exists():
            pages.append(path)
            extra_k[path] = (href, terms)
    for p in pages:
        t = p.read_text(encoding="utf-8")
        m = re.search(r"<body\b.*", t, flags=re.S)
        body = m.group(0) if m else t
        body = re.sub(r'<footer class="guide-footer".*', "", body, flags=re.S)
        body = re.sub(r'<div class="related-guides".*?</section>', " ", body, flags=re.S)
        if p in extra_k:   # its result HTML lives in script strings: keep those out of the headings
            body = re.sub(r"<(script|style)\b.*?</\1>", " ", body, flags=re.S | re.I)
        bodies[extra_k[p][0] if p in extra_k else p.name] = text(body).lower()
        title = text(re.search(r"<title>(.*?)</title>", t, flags=re.S).group(1)) if "<title>" in t else p.stem
        title = re.sub(r"\s*[·|–-]\s*Renal Care Matters\s*$", "", title)
        desc = re.search(r'<meta name="description" content="([^"]*)"', t)
        kw = re.search(r'<meta name="keywords" content="([^"]*)"', t)
        heads = [text(h) for h in re.findall(r"<h[234][^>]*>(.*?)</h[234]>", body, flags=re.S)]
        pills = [text(h) for h in re.findall(r'<a class="nav-pill"[^>]*>(.*?)</a>', body, flags=re.S)]
        abbr = set(text(h) for h in re.findall(r"<dt[^>]*>(.*?)</dt>", body, flags=re.S))
        plain = text(body)
        for full, ab in re.findall(r"([A-Z][A-Za-z\- ]{3,60}?) \(([A-Z][A-Za-z0-9/\-]{1,9})\)", plain):
            abbr.add(ab); abbr.add(full.strip())
        k = [html.unescape(kw.group(1))] if kw else []
        if p in extra_k:
            k.append(extra_k[p][1])
        k += heads + pills + sorted(a for a in abbr if 1 < len(a) <= 60)
        recs.append({"h": extra_k[p][0] if p in extra_k else p.name, "t": title, "d": html.unescape(desc.group(1)) if desc else "", "k": " · ".join(dict.fromkeys(x for x in k if x))[:1000]})
    # distinctive body words: used 3+ times on the page and on fewer than 6% of calculator pages
    df = Counter()
    toks = {}
    for n, b in bodies.items():
        w = [x for x in re.findall(r"[a-z][a-z0-9/\-]{2,}", b) if x not in STOP]
        toks[n] = Counter(w)
        df.update(set(w))
    lim = max(3, int(len(bodies) * 0.06))
    for r in recs:
        c = toks[r["h"]]
        r["b"] = " ".join([w for w, k in sorted(c.items(), key=lambda x: (-x[1], x[0])) if k >= 3 and df[w] <= lim][:80])
    out = {"v": 1, "n": len(recs), "tools": recs}
    path = G / "calc-search-index.json"
    path.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":"), sort_keys=False) + "\n", encoding="utf-8")
    print(f"wrote {path.relative_to(REPO)}: {len(recs)} calculators, {path.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
