#!/usr/bin/env python3
"""Unit tests for the SC/PWD discount calculator (tools/drugdb/scpwd.py): the Python twin and the page's JS core (run with
node) must give the same centavos for every case. Run: python3 tools/drugdb/test_scpwd.py  (exits 1 on any failure)."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scpwd  # noqa: E402

# (name, inputs, expected): expected = (eligible, reason, [(mode, vat, base, disc, pay)] in centavos)
CASES = [
    ("BIR RR 5-2017 example: VAT-able 1,120", dict(price=1120, buyer="sc", item="rx", vat_exempt="no"),
     (True, "", [("vat", 12000, 100000, 20000, 80000)])),
    ("VAT-exempt medicine 1,000", dict(price=1000, buyer="pwd", item="rx", vat_exempt="yes"),
     (True, "", [("exempt", 0, 100000, 20000, 80000)])),
    ("Food supplement: not eligible", dict(price=500, buyer="sc", item="food", vat_exempt="no"), (False, "item", [])),
    ("Other item: not eligible", dict(price=500, buyer="pwd", item="other", vat_exempt="no"), (False, "item", [])),
    ("Buyer neither: full price", dict(price=1120, buyer="none", item="rx", vat_exempt="no"), (False, "buyer", [])),
    ("Not sure: both results", dict(price=1120, buyer="sc", item="otc", vat_exempt="unsure"),
     (True, "", [("vat", 12000, 100000, 20000, 80000), ("exempt", 0, 112000, 22400, 89600)])),
    ("Non-VAT seller (RR 5-2017 Sec. 5.1): 1,120 -> 896", dict(price=1120, buyer="pwd", item="rx", vat_exempt="no", seller_vat=False),
     (True, "", [("nonvatseller", 0, 112000, 22400, 89600)])),
    ("DOH AO 2010-0032 example: 100 -> 71.43", dict(price=100, buyer="sc", item="rx", vat_exempt="no"),
     (True, "", [("vat", 1071, 8929, 1786, 7143)])),
    ("BIR RMC 38-2012 Q30: 844.75 -> 603.39", dict(price=844.75, buyer="sc", item="rx", vat_exempt="no"),
     (True, "", [("vat", 9051, 75424, 15085, 60339)])),
    ("Wegovy 8,188 VAT-able -> 5,848.57", dict(price=8188, buyer="sc", item="rx", vat_exempt="no"),
     (True, "", [("vat", 87729, 731071, 146214, 584857)])),
    ("Mounjaro 11,450 VAT-exempt -> 9,160", dict(price=11450, buyer="sc", item="rx", vat_exempt="yes"),
     (True, "", [("exempt", 0, 1145000, 229000, 916000)])),
    ("Quantity 3 x 1,120 VAT-able -> 2,400", dict(price=1120, qty=3, buyer="sc", item="rx", vat_exempt="no"),
     (True, "", [("vat", 36000, 300000, 60000, 240000)])),
    ("Prescribed vitamin food supplement: eligible", dict(price=560, buyer="sc", item="vitfood", vat_exempt="no"),
     (True, "", [("vat", 6000, 50000, 10000, 40000)])),
    ("No price", dict(price=0, buyer="sc", item="rx", vat_exempt="no"), (False, "noprice", [])),
]


def norm(r):
    return (r["eligible"], r["reason"], [(s["mode"], s["vat"], s["base"], s["disc"], s["pay"]) for s in r["scen"]])


def run_js(cases):
    node = shutil.which("node")
    if not node:
        print("  ! node not found: JS core not tested")
        return None
    js = scpwd.JS_CORE + "\nvar C=" + json.dumps([
        {"price": c["price"], "qty": c.get("qty", 1), "buyer": c["buyer"], "item": c["item"], "vatExempt": c["vat_exempt"],
         "sellerVat": c.get("seller_vat", True)} for _, c, _ in cases]) + """;
console.log(JSON.stringify(C.map(function(c){var r=SCPWD.compute(c);
  return [r.eligible,r.reason,r.scen.map(function(s){return [s.mode,s.vat,s.base,s.disc,s.pay];})];})));"""
    out = subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout
    return [(a, b, [tuple(x) for x in c]) for a, b, c in json.loads(out)]


def main():
    fails = 0
    js = run_js(CASES)
    for i, (name, inp, exp) in enumerate(CASES):
        py = norm(scpwd.compute(inp["price"], inp.get("qty", 1), inp["buyer"], inp["item"], inp["vat_exempt"], inp.get("seller_vat", True)))
        ok_py = py == exp
        ok_js = js is None or js[i] == exp
        fails += int(not ok_py) + int(not ok_js)
        print(f"{'PASS' if ok_py and ok_js else 'FAIL'}  {name}" + ("" if ok_py else f"\n      python {py}\n      expect {exp}")
              + ("" if ok_js else f"\n      js     {js[i]}\n      expect {exp}"))
    print(f"{'All' if not fails else 'NOT all'} {len(CASES)} cases pass (Python{' + JS' if js is not None else ''}); {fails} failure(s)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
