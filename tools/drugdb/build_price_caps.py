#!/usr/bin/env python3
"""Build data/drugs/price-caps.json: legal maximum retail (MRP) and wholesale (MWP) prices for Philippine medicines.

Input: tools/drugdb/sources/mrp_2026.tsv, the "List of Medicines under Maximum Wholesale Price (MWP) and Maximum
Retail Price (MRP)" printed at the back of the DOH Drug Price Reference Index 2026 booklet (14th edition, interim;
PDF pages 29-30). Extract it from the booklet with:

    python3 tools/drugdb/build_price_caps.py --extract <booklet.pdf>     # writes the TSV (needs pdftotext)
    python3 tools/drugdb/build_price_caps.py                             # TSV -> data/drugs/price-caps.json

Output: {slug: [{product, indication, mrp, mwp, currency: "PHP", source, source_date}]}
generate_drug_pages.py shows these as a "Legal price cap" box in the Price section (Dec 13 2026, Dr. Rivero).
A pharmacy may not sell the listed preparation above its MRP. Matching to generics reuses pnf_price_slugs.Resolver.
"""
import argparse, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pnf_price_slugs import Resolver, REPO  # noqa: E402

TSV = os.path.join(HERE, "sources", "mrp_2026.tsv")
OUT = os.path.join(REPO, "data", "drugs", "price-caps.json")
SOURCE = ("DOH Drug Price Reference Index (DPRI) 2026, 14th edition (interim): List of Medicines under Maximum "
          "Wholesale Price (MWP) and Maximum Retail Price (MRP); https://dpri.doh.gov.ph/")
DATE = "2026-06-26"
NUM = r"\d{1,3}(?:,\d{3})*\.\d{2}"
FORM_WORDS = r"\b(\d|tablet|capsule|vial|ampule|gel|nebules?|dry|powder|pre-filled|oral|film-coated|enteric|modified|prolonged|controlled|dispersible)"


def extract(pdf):
    txt = subprocess.run(["pdftotext", "-layout", "-f", "29", "-l", "31", pdf, "-"], capture_output=True, text=True,
                         check=True).stdout
    txt = txt.split("Procurement")[0]          # the DOH Central Office contract list follows; not part of the cap list
    rows, ind, pend = [], "", ""
    for line in txt.splitlines():
        if not line.strip() or "MRP LIST" in line or "List of Medicines" in line or line.strip() in (
                "Corresponding", "Maximum Wholesale", "Price (MWP) and", "Maximum Retail Price", "(MRP)"):
            continue
        m = re.match(rf"^(.*?)\s+({NUM})\s+({NUM})\s*$", line)
        body = m.group(1) if m else line
        lead = len(body) - len(body.lstrip())
        cells = [c.strip() for c in re.split(r"\s{3,}", body.strip()) if c.strip()]
        if lead < 10 and len(cells) >= 2:         # "Indication   Product" on one line
            ind, prod = cells[0], " ".join(cells[1:])
        elif lead < 10 and len(cells) == 1 and not m:
            ind, prod = cells[0], ""              # indication alone; the product follows on the next line
        else:
            prod = " ".join(cells)
        pend = (pend + " " + prod).strip()
        if m:
            rows.append((ind, re.sub(r"- (?=[a-z])", "-", re.sub(r"\s+", " ", pend)), m.group(2), m.group(3)))
            pend = ""
    with open(TSV, "w", encoding="utf-8") as f:
        f.write(f"# source: {SOURCE}\n# date: {DATE}\n# booklet PDF pages 29-30; extracted by build_price_caps.py --extract\n"
                "indication\tproduct\tmrp\tmwp\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    print(f"{len(rows)} rows -> {os.path.relpath(TSV, REPO)}")


def generic_part(product):
    m = re.search(FORM_WORDS, product, re.I)
    return product[:m.start()].strip(" ,") if m else product


def build():
    res = Resolver()
    out, unmatched = {}, []
    for line in open(TSV, encoding="utf-8"):
        if line.startswith("#") or line.startswith("indication\t") or not line.strip():
            continue
        ind, prod, mrp, mwp = line.rstrip("\n").split("\t")
        name = generic_part(prod)
        primary, matches = res.resolve(name)
        slugs = [s for s in ([primary] + matches) if s in res.generics]
        # isosorbide dinitrate must not land on isosorbide mononitrate
        words = set(re.findall(r"[a-z]+", name.lower()))
        slugs = [s for s in dict.fromkeys(slugs) if not ({"dinitrate", "mononitrate"} & set(s.split("-"))) - words]
        if not slugs:
            unmatched.append(prod)
            continue
        e = {"product": prod, "indication": ind, "mrp": float(mrp.replace(",", "")), "mwp": float(mwp.replace(",", "")),
             "currency": "PHP", "source": SOURCE, "source_date": DATE}
        for s in slugs:
            out.setdefault(s, []).append(e)
    data = {"_meta": {"description": "Legal maximum retail price (MRP) and maximum wholesale price (MWP) per preparation, "
                                     "keyed by generic slug. A pharmacy may not sell a listed preparation above its MRP.",
                      "source": SOURCE, "source_date": DATE, "built_by": "tools/drugdb/build_price_caps.py",
                      "see": "data/drugs/SOURCES.md", "unmatched": unmatched}}
    data.update(dict(sorted(out.items())))
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{sum(len(v) for v in out.values())} entries on {len(out)} generics; unmatched: {unmatched}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--extract", metavar="BOOKLET_PDF")
    a = ap.parse_args()
    if a.extract:
        extract(a.extract)
    else:
        build()
