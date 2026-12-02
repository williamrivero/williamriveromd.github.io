#!/usr/bin/env python3
"""Find a Kidney Center: extract the kidney rows of PhilHealth's Z Benefits contracted-facility list (Dec 2 2026).

Source (kept in data/locator/sources/, never published):
  "Contracted Health facilities for Z Benefit Packages as of September 30, 2026"
  https://www.philhealth.gov.ph/partners/providers/facilities/contracted/20260930_ContractedZBen.pdf

Columns in the PDF: REGION (PhilHealth regional office), NO., NAME OF HEALTH FACILITY, CATEGORY, STREET, MUNICIPALITY,
PROVINCE, SECTOR. No phone, email or Z coordinator column. The PDF is an Excel print with fixed column positions,
so words are read with their x/y boxes (pdftotext -bbox, Poppler) and each word joins the row whose NO. it sits
closest to (Excel centers wrapped cells on the row).

Sections kept (heading as printed -> package key):
  KIDNEY TRANSPLANT                     kt
  POST-KIDNEY TRANSPLANT IN ADULTS      kt_post_adult
  POST-KIDNEY TRANSPLANT IN CHILDREN    kt_post_child
  PERITONEAL DIALYSIS                   pd
The list has no separate kidney-donor section.

Writes data/locator/zben_rows.csv (one row per listing) and prints counts.

    python3 tools/locator/extract_zbenefits.py [pdf]
"""
import csv, re, subprocess, sys, html, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "data" / "locator" / "sources" / "20260930_ContractedZBen.pdf"
OUT = ROOT / "data" / "locator" / "zben_rows.csv"
SECTIONS = {"KIDNEY TRANSPLANT": "kt", "POST-KIDNEY TRANSPLANT IN ADULTS": "kt_post_adult",
            "POST-KIDNEY TRANSPLANT IN CHILDREN": "kt_post_child", "PERITONEAL DIALYSIS": "pd"}
# column x ranges in PDF points (header on page 1: NO. 68, NAME 136, CATEGORY 318, STREET 447, MUNICIPALITY 562,
# PROVINCE 664, SECTOR 734); the cells are left-aligned inside them
COLS = [("region", 0, 60), ("no", 60, 88), ("name", 88, 300), ("category", 300, 383), ("street", 383, 540),
        ("municipality", 540, 643), ("province", 643, 740), ("sector", 740, 800)]
REGION_WORDS = {"CAR", "I", "II", "III", "IVA", "IVB", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "NCR",
                "Central", "North", "South", "CARAGA", "BARMM"}
WORD_RE = re.compile(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<')


def words(pdf):
    out = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    pages = out.split("<page ")[1:]
    for pn, p in enumerate(pages, 1):
        yield pn, [(float(a), float(b), float(c), float(d), html.unescape(w)) for a, b, c, d, w in WORD_RE.findall(p)]


def col(x):
    for name, a, b in COLS:
        if a <= x < b:
            return name
    return None


def main():
    pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else PDF
    rows, as_of = [], None
    section = None
    for pn, ws in words(pdf):
        lines = collections.defaultdict(list)
        for w in ws:
            lines[round((w[1] + w[3]) / 2)].append(w)
        # page title, header and footer
        body = []
        for y in sorted(lines):
            ln = sorted(lines[y])
            text = " ".join(w[4] for w in ln)
            if text.startswith("Contracted Health facilities"):
                m = re.search(r"as of (\w+ \d+, \d{4})", text)
                as_of = as_of or (m and m.group(1)); continue
            if text.startswith("REGION NO.") or re.match(r"Page \d+ of \d+", text):
                continue
            body.append((y, ln, text))
        anchors = []
        events = []      # (y, kind, payload): section headings and anchors in page order
        for y, ln, text in body:
            nos = [w for w in ln if col(w[0]) == "no" and w[4].isdigit()]
            if nos:
                anchors.append(y); events.append((y, "row", int(nos[0][4])))
            elif ln[0][0] < 25 and not any(col(w[0]) not in ("region", "no", "name", "category") for w in ln) \
                    and text.upper() == text and not set(text.split()) <= REGION_WORDS:
                events.append((y, "section", text.strip()))
        recs = {}
        for y, kind, payload in sorted(events):
            if kind == "section":
                section = payload; continue
            recs[y] = {"section": section, "page": pn, "No.": payload, **{c[0]: [] for c in COLS}}
        for y, ln, text in body:
            if not anchors:
                break
            if any(ev[0] == y and ev[1] == "section" for ev in events):
                continue
            a = min(anchors, key=lambda v: abs(v - y))
            for w in ln:
                c = col(w[0])
                if c == "no" and not w[4].isdigit():
                    c = "name"          # names on some pages start inside the NO. column's box
                if c and c != "no":
                    recs[a][c].append((y, w[0], w[4]))
        for a in sorted(recs):
            r = recs[a]
            if r["section"] not in SECTIONS:
                continue
            out = {"package": SECTIONS[r["section"]], "section": r["section"], "No.": r["No."], "page": r["page"]}
            for c, *_ in COLS:
                if c == "no":
                    continue
                out[c] = re.sub(r"\s+", " ", " ".join(t for _, _, t in sorted(r[c]))).strip().rstrip(",").strip()
            rows.append(out)
    fields = ["package", "section", "No.", "page", "region", "name", "category", "street", "municipality", "province", "sector"]
    with open(OUT, "w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    c = collections.Counter(r["package"] for r in rows)
    print(f"as of {as_of}; {len(rows)} rows -> {OUT.relative_to(ROOT)}; {dict(c)}")
    for k, n in c.items():
        nos = sorted(r["No."] for r in rows if r["package"] == k)
        assert nos == list(range(1, n + 1)), (k, nos)
    bad = [r for r in rows if not (r["name"] and r["municipality"] and r["province"] and r["sector"] in ("G", "P"))]
    for r in bad:
        print("CHECK", r)


if __name__ == "__main__":
    main()
