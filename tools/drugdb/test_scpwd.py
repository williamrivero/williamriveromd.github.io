#!/usr/bin/env python3
"""Unit tests for the SC/PWD discount calculator (medicines and, since Dec 2 2026, medical services) (tools/drugdb/scpwd.py): the Python twin and the page's JS core (run with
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


# Medical services (Dec 2 2026). expected = (eligible, reason, [ [lines (key, vat, base, disc, pay)], ph, hmo, pay ] per bill)
SVC_CASES = [
    ("PF 1,120, VAT-registered doctor (RR 5-2017 method) -> 800", dict(price=1120, svc="pf", prov_vat="yes"),
     (True, "", [([("main", 12000, 100000, 20000, 80000)], 0, 0, 80000)])),
    ("PF 1,120, non-VAT doctor (RR 5-2017 Sec. 5.1) -> 896", dict(price=1120, svc="pf", prov_vat="no", buyer="pwd"),
     (True, "", [([("main", 0, 112000, 22400, 89600)], 0, 0, 89600)])),
    ("PF, not sure of the doctor's VAT: both results", dict(price=1120, svc="pf", prov_vat="unsure"),
     (True, "", [([("main", 12000, 100000, 20000, 80000)], 0, 0, 80000), ([("main", 0, 112000, 22400, 89600)], 0, 0, 89600)])),
    ("Lab test 1,000: VAT-exempt (NIRC 109(1)(G)) -> 800", dict(price=1000, svc="lab", buyer="pwd"),
     (True, "", [([("main", 0, 100000, 20000, 80000)], 0, 0, 80000)])),
    ("Dental 2,240, VAT-registered dentist -> 1,600", dict(price=2240, svc="dental", prov_vat="yes"),
     (True, "", [([("main", 24000, 200000, 40000, 160000)], 0, 0, 160000)])),
    ("Hemodialysis 3 sessions x 5,000, no payers -> 12,000", dict(price=5000, qty=3, svc="hd"),
     (True, "", [([("main", 0, 1500000, 300000, 1200000)], 0, 0, 1200000)])),
    ("Hemodialysis 8,000, then PhilHealth 6,350 -> 50", dict(price=8000, svc="hd", ph=6350),
     (True, "", [([("main", 0, 800000, 160000, 640000)], 635000, 0, 5000)])),
    ("Hospital 10,000 with VAT on the bill (/1.12), then PhilHealth 5,000 -> 2,142.86 (PhilHealth illustration, 12% of the bill: 2,040)",
     dict(price=10000, svc="hosp", hosp_vat="yes", ph=5000),
     (True, "", [([("main", 107143, 892857, 178571, 714286)], 500000, 0, 214286)])),
    ("Hospital 50,000 + PF 10,000 (VAT doctor), PhilHealth 20,000, HMO 15,000 -> 12,142.86",
     dict(price=50000, svc="hosp", pf=10000, prov_vat="yes", ph=20000, hmo=15000),
     (True, "", [([("main", 0, 5000000, 1000000, 4000000), ("pf", 107143, 892857, 178571, 714286)], 2000000, 1500000, 1214286)])),
    ("Hospital, PhilHealth larger than the discounted bill: pay 0, PhilHealth capped",
     dict(price=10000, svc="hosp", ph=12000, hmo=500),
     (True, "", [([("main", 0, 1000000, 200000, 800000)], 800000, 0, 0)])),
    ("Hospital + PF, not sure of the doctor's VAT: two bills", dict(price=1000, svc="hosp", pf=1120, prov_vat="unsure"),
     (True, "", [([("main", 0, 100000, 20000, 80000), ("pf", 12000, 100000, 20000, 80000)], 0, 0, 160000),
                 ([("main", 0, 100000, 20000, 80000), ("pf", 0, 112000, 22400, 89600)], 0, 0, 169600)])),
    ("Cosmetic procedure: not eligible", dict(price=50000, svc="cosmetic"), (False, "svc", [])),
    ("Service, buyer neither: full price", dict(price=1000, svc="lab", buyer="none"), (False, "buyer", [])),
    ("Service, no fee entered", dict(price=0, svc="pf"), (False, "noprice", [])),
]


def norm_svc(r):
    return (r["eligible"], r["reason"], [([(l["key"], l["vat"], l["base"], l["disc"], l["pay"]) for l in b["lines"]],
                                           b["ph"], b["hmo"], b["pay"]) for b in r["bills"]])


def svc_args(c):
    return dict(price=c["price"], qty=c.get("qty", 1), buyer=c.get("buyer", "sc"), svc=c["svc"],
                prov_vat=c.get("prov_vat", "unsure"), hosp_vat=c.get("hosp_vat", "no"), pf=c.get("pf", 0),
                ph=c.get("ph", 0), hmo=c.get("hmo", 0))


def run_js_svc(cases):
    node = shutil.which("node")
    if not node:
        return None
    js = scpwd.JS_CORE + "\nvar C=" + json.dumps([
        {"price": a["price"], "qty": a["qty"], "buyer": a["buyer"], "svc": a["svc"], "provVat": a["prov_vat"],
         "hospVat": a["hosp_vat"], "pf": a["pf"], "ph": a["ph"], "hmo": a["hmo"]}
        for a in (svc_args(c) for _, c, _ in cases)]) + """;
console.log(JSON.stringify(C.map(function(c){var r=SCPWD.computeService(c);
  return [r.eligible,r.reason,r.bills.map(function(b){return [b.lines.map(function(l){return [l.key,l.vat,l.base,l.disc,l.pay];}),b.ph,b.hmo,b.pay];})];})));"""
    out = subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout
    return [(a, b, [([tuple(x) for x in bl[0]], bl[1], bl[2], bl[3]) for bl in c]) for a, b, c in json.loads(out)]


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
    jss = run_js_svc(SVC_CASES)
    for i, (name, inp, exp) in enumerate(SVC_CASES):
        py = norm_svc(scpwd.compute_service(**svc_args(inp)))
        ok_py = py == exp
        ok_js = jss is None or jss[i] == exp
        fails += int(not ok_py) + int(not ok_js)
        print(f"{'PASS' if ok_py and ok_js else 'FAIL'}  [service] {name}" + ("" if ok_py else f"\n      python {py}\n      expect {exp}")
              + ("" if ok_js else f"\n      js     {jss[i]}\n      expect {exp}"))
    print(f"{'All' if not fails else 'NOT all'} {len(CASES)} medicine + {len(SVC_CASES)} service cases pass (Python{' + JS' if js is not None else ''}); {fails} failure(s)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
