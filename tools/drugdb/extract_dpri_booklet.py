#!/usr/bin/env python3
"""Extract the price table of a DOH Drug Price Reference Index (DPRI) booklet PDF into dpri_<year>.tsv.

Written for the 2026 DPRI booklet (14th edition, interim; procurement year 2025; 37 pages, A4, text layer from
Microsoft Word). The price table is booklet pages 2-27 (PDF pages 4-28): one ruled row per preparation with
Lowest / Median / Highest (PHP). PDF pages 29-37 (the MWP/MRP list and DOH Central Office procurement contracts)
are not part of the DPRI table and are not read.

Usage: python3 tools/drugdb/extract_dpri_booklet.py <booklet.pdf> tools/drugdb/sources/dpri_2026.tsv
Needs pdfplumber. Run by hand when a new booklet arrives; build_prices.py reads the TSV.
"""
import re, sys

import pdfplumber

NUM = re.compile(r"^\d{1,3}(?:,\d{3})*\.\d{2}\*?$")
HEADER = ("# source: DOH Drug Price Reference Index (DPRI) 2026, 14th edition (interim; 2025 procurement data); "
          "https://dpri.doh.gov.ph/\n"
          "# date: 2026-06-26\n"
          "# file: 1063094572-2026-DPRI-Booklet-AsofJune26.pdf (booklet downloaded by Dr. Rivero; imported 2026-12-01)\n"
          "# columns: price_low = lowest, median_price = median, price_high = highest recorded procurement price (PHP, VAT-inclusive);"
          " mwp = highest price based on the Maximum Wholesale Price\n"
          "drugname\tprice_low\tprice_high\tmedian_price\tmwp\n")


def num(s):
    return float(s.rstrip("*").replace(",", ""))


def extract(pdf_path, first=4, last=28):
    rows = []
    with pdfplumber.open(pdf_path) as pdf:
        for pno in range(first, last + 1):
            for table in pdf.pages[pno - 1].extract_tables():
                for r in table:
                    cells = [(c or "").replace("\n", " ").strip() for c in r]
                    joined = " ¦ ".join(cells)
                    # cell-boundary repairs seen in the 2026 booklet
                    if "385.0 ¦ 0" in joined:                       # PROPOFOL 50 mL vial: "385.0" + "0"
                        i = cells.index("385.0")
                        cells[i], cells[i + 1] = "385.00", ""
                    hit = [k for k, c in enumerate(cells) if c.startswith(") ") and NUM.match(c[2:])]
                    if hit:                                         # Hinex "(H" "P" ") 870.00"
                        i = hit[0]
                        n = cells[i][2:]
                        cells[1] = cells[1] + cells[2] + ")"
                        cells[2], cells[i] = "", n
                    mwp = any(c == "*" for c in cells)
                    cells = [c for c in cells if c != "*"]
                    nums = [c for c in cells if NUM.match(c)]
                    text = " ".join(c for c in cells if c and not NUM.match(c))
                    if not nums and (not text or text.startswith("Drug Name") or text == "(PHP) (PHP)"):
                        continue
                    if len(nums) == 3:
                        rows.append({"desc": re.sub(r"\s+", " ", text).strip(), "low": num(nums[0]),
                                     "median": num(nums[1]), "high": num(nums[2]),
                                     "mwp": mwp or nums[2].endswith("*")})
                    elif not nums and rows:                         # wrapped description line
                        rows[-1]["desc"] = re.sub(r"\s+", " ", rows[-1]["desc"] + " " + text).strip()
                    else:
                        raise SystemExit(f"unparsed row on PDF page {pno}: {cells}")
    for r in rows:
        r["desc"] = r["desc"].replace("(HP (Vanilla", "(HP) (Vanilla")
        if not r["low"] <= r["median"] <= r["high"]:
            raise SystemExit(f"price order check failed: {r}")
    return rows


def main(pdf_path, out_path):
    rows = extract(pdf_path)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(HEADER)
        for r in rows:
            f.write(f"{r['desc']}\t{r['low']:.2f}\t{r['high']:.2f}\t{r['median']:.2f}\t{'yes' if r['mwp'] else ''}\n")
    print(f"{len(rows)} rows -> {out_path}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
