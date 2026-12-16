"""SC/PWD discount calculator (Drug Reference tool page): medicines and, since Dec 2 2026, medical services. Rules, sources, page body.

Services (research: jc-work/scpwd-services-research.md): doctors' and dentists' fees (VAT only if the professional is
VAT-registered), laboratory/diagnostic tests, hemodialysis and hospital services (VAT-exempt, NIRC 109(1)(G)); hospital
bills: VAT out where shown, 20% off each line, then PhilHealth, then HMO (PhilHealth Circular 2012; DOH AO 2017-0008).

Approved by Dr. Rivero and published Dec 2 2026 (built Dec 1 2026). Research notes with every source:
see the "Senior citizen and PWD discount" entry in CLAUDE.md (## Drug database).

Rules (primary sources in SOURCES below):
  * Buyer is a senior citizen (RA 9994) or a person with disability (RA 10754): 20% discount AND exemption from VAT
    on medicines.
  * VAT-registered seller, VAT-able medicine: remove the 12% VAT first, then take 20% off the VAT-exclusive price
    (BIR RR 5-2017 Sec. 4: 1,120 -> 1,000 -> less 200 -> 800; RMC 38-2012 Q30; DOH AO 2010-0032: 100 -> 89.29 -> 71.43).
  * Medicine already VAT-exempt for everyone (NIRC Sec. 109(1)(AA), TRAIN/CREATE; the FDA list), or a seller that is
    not VAT-registered (RR 5-2017 Sec. 5.1): 20% off the price as charged.
  * Eligible items: prescription and OTC medicines; vitamins and minerals registered as drugs; vitamin and mineral
    supplements medically prescribed by the attending physician (DOH AO 2012-0007-A). Not food, devices, or other food
    supplements.
Money is computed in whole centavos, rounding half up at each printed step, like the BIR and DOH worked examples.
"""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP

CALC_PATH = "/drugs/scpwd-calculator.html"

# id, citation text, URL. Primary issuances first; news reports only where the issuance itself was not reachable.
SOURCES = [
    ("ra9994", "Republic Act No. 9994, Expanded Senior Citizens Act of 2010, Sec. 4(a) (February 15, 2010)",
     "https://lawphil.net/statutes/repacts/ra2010/ra_9994_2010.html"),
    ("rr7", "BIR Revenue Regulations No. 7-2010 (July 20, 2010), as amended by RR No. 8-2010 (September 3, 2010)",
     "https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/10/55831"),
    ("rmc38", "BIR Revenue Memorandum Circular No. 38-2012, Q&A on RR 7-2010, Q30 worked example (August 3, 2012); "
     "copy published by the Davao City Office of Senior Citizens Affairs",
     "https://seniorcitizen.davaocity.gov.ph/index.php/republic-act-9994-page-4"),
    ("ao2010", "DOH Administrative Order No. 2010-0032, guidelines on the sale of medicines to senior citizens "
     "(October 9, 2010)", "https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/10/57534"),
    ("ra10754", "Republic Act No. 10754, An Act Expanding the Benefits and Privileges of Persons with Disability, "
     "amending RA 7277 Sec. 32 (March 23, 2016)", "https://lawphil.net/statutes/repacts/ra2016/ra_10754_2016.html"),
    ("rr5", "BIR Revenue Regulations No. 5-2017, Secs. 4, 5.1 and 6 (April 11, 2017); copy published by the National "
     "Council on Disability Affairs", "https://ncda.gov.ph/?p=7758"),
    ("ao2012a", "DOH Administrative Order No. 2012-0007-A, inclusion of vitamins and mineral supplements (2020)",
     "https://law.upd.edu.ph/wp-content/uploads/2020/05/DOH-AO-No-2012-0007-A.pdf"),
    ("fdarx", "FDA Philippines, reiteration of the coverage and requirements of the 20% senior citizen discount on medicines",
     "https://www.fda.gov.ph/?p=83385"),
    ("create", "National Internal Revenue Code Sec. 109(1)(AA), as amended by RA 10963 (TRAIN) and RA 11534 (CREATE); "
     "BIR RR No. 4-2021: VAT exemption of prescription medicines for diabetes, high cholesterol and hypertension (from "
     "January 1, 2020) and cancer, mental illness, tuberculosis and kidney diseases (from January 1, 2021)",
     "https://lawphil.net/statutes/repacts/ra2021/ra_11534_2021.html"),
    ("fdafaq", "FDA Philippines, Frequently Asked Questions on the List of VAT-Exempt Health Products (inclusion follows "
     "the FDA-approved indication)", "https://www.fda.gov.ph/?p=44"),
    ("fdalist", "FDA Philippines Verification Portal, VAT-Exempt Health Products (searchable list)",
     "https://verification.fda.gov.ph/"),
    ("ao2024", "DOH Administrative Order No. 2024-0017 (December 23, 2024) and FDA Circular No. 2025-005 (September 4, "
     "2025): purchase booklet no longer required for the senior citizen medicine discount (as reported by the "
     "Philippine Star and Manila Bulletin)",
     "https://mb.com.ph/2025/09/04/fda-scraps-senior-citizen-purchase-booklet-for-medicine-device-discounts"),
    ("ao2017", "DOH Administrative Order No. 2017-0008, implementing guidelines for RA 10754 on medicines: PWD purchase "
     "booklet (as reported by the Philippine Star, December 30, 2024)",
     "https://philstar.com/headlines/2024/12/30/2410678/remove-medicine-booklet-requirement-pwds-too"),
    # Medical services (added Dec 2 2026; research notes: jc-work/scpwd-services-research.md). Appended so the medicine
    # source numbers stay the same.
    ("irr9994", "Implementing Rules and Regulations of RA 9994 (DSWD, 2010), Rule IV Art. 5 Secs. 5.10-5.11 and Art. 7 "
     "Sec. 1(c)-(e): medical and dental services, diagnostic and laboratory tests requested by a physician, professional "
     "fees of attending physicians and home health care workers", "https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/10/56201"),
    ("rr7svc", "BIR Revenue Regulations No. 7-2010, Secs. 4(b)-(d), 6(c) and 10: discount on professional fees and "
     "medical services; sellers may not bill VAT to seniors; percentage tax not covered by the exemption",
     "https://elibrary.judiciary.gov.ph/thebookshelf/showdocsfriendly/10/55830"),
    ("nirc109", "National Internal Revenue Code Sec. 109(1)(G), as amended by RA 9337: \"Medical, dental, hospital and "
     "veterinary services except those rendered by professionals\" are exempt from VAT",
     "https://lawphil.net/statutes/repacts/ra2005/ra_9337_2005.html"),
    ("rr16", "BIR Revenue Regulations No. 16-2005 (September 1, 2005), Sec. 4.109-1(B)(1)(g): \"Laboratory services are "
     "exempted\"; drugs sold by a hospital or clinic pharmacy are subject to VAT",
     "https://bir-cdn.bir.gov.ph/BIR/pdf/26116rr16-2005.pdf"),
    ("rr13", "BIR Revenue Regulations No. 13-2018 (TRAIN), Secs. 4.109-1(B)(bb) and 4.116: sellers whose gross sales do "
     "not exceed ₱3,000,000 are not required to register for VAT and pay 3% percentage tax, unless they chose the 8% "
     "income tax (copy published by PwC Philippines)",
     "https://www.pwc.com/ph/en/tax-alerts/assets/2018/RR%20No.%2013-2018.pdf"),
    ("ao2012", "DOH Administrative Order No. 2012-0007 (May 28, 2012), Secs. V.3-V.4 and VI.2: hemodialysis and "
     "radiotherapy rooms and equipment included; no discount for services that are not medically necessary, such as "
     "cosmetic surgery, executive check-up packages and physical examinations without clinical evidence of effectiveness "
     "(certified copy published by the DSWD)",
     "https://old.dswd.gov.ph/download/senior_citizens/administrative_orders_memorandum_circulars_and_other_issuances/doh-ao-no.-2012-0007.pdf"),
    ("ao2017full", "DOH Administrative Order No. 2017-0008 (June 1, 2017), Secs. V, VI.3 and Annex A: PWD discount on "
     "medical, dental and rehabilitation services and diagnostic tests; deduct the VAT exemption, then 20%, then "
     "PhilHealth (copy published by the National Council on Disability Affairs)", "https://ncda.gov.ph/?p=7798"),
    ("ph2012", "PhilHealth Circular No. 56, s. 2012 (November 6, 2012), Updated Guidelines on the Application of the "
     "Senior Citizens' Discount Relative to PhilHealth Reimbursements: VAT exemption, then the 20% discount, then the "
     "PhilHealth benefit; case rates are paid in full regardless of the discount",
     "https://www.philhealth.gov.ph/circulars/2012/circ56_2012.pdf"),
    ("ph2013", "PhilHealth Circular No. 0011, s. 2013 (March 26, 2013), item 9: the VAT exemption and the 20% discount "
     "follow BIR RMC 38-2012 and DOH AO 2012-0007; \"The VAT exemption of 12% shall only be deducted when applicable\"",
     "https://www.philhealth.gov.ph/circulars/2013/circ11_2013.pdf"),
    ("ph2024", "PhilHealth Circular No. 2024-0037 (December 23, 2024), Sec. V.L.3, and No. 2026-0005, Sec. V.L.3: for "
     "the case rates they cover, PhilHealth and the mandatory discounts come first; HMO, private insurance and employee "
     "benefits are applied after PhilHealth deductions", "https://www.philhealth.gov.ph/circulars/2024/PC2024-0037.pdf"),
    ("phhd", "PhilHealth Circular No. 2024-0023, Institutionalization of 156 Hemodialysis Sessions and Coverage "
     "Expansion (Revision 2), Sec. V and Table 2: no co-payment for covered hemodialysis services, with listed exceptions",
     "https://www.philhealth.gov.ph/circulars/2024/PC2024-0023.pdf"),
    ("ph2023", "PhilHealth news release on Advisory No. 2023-0036 (November 2023): \"12% VAT exemption, 20% senior "
     "citizens or PWD discount, then the PhilHealth benefits,\" applied before discharge",
     "https://www.philhealth.gov.ph/news/2023/seniorpwd_discounts.pdf"),
    ("uhcirr", "Implementing Rules and Regulations of the Universal Health Care Act (RA 11223), Secs. 7.3 and 28.23: HMOs "
     "and private insurers cover goods and services not covered by PhilHealth",
     "https://www.philhealth.gov.ph/about_us/UHC-IRR_Signed.pdf"),
]
SRC_NUM = {k: i + 1 for i, (k, _, _) in enumerate(SOURCES)}


def _c(x) -> int:
    return int((Decimal(str(x)) * 100).quantize(Decimal(1), ROUND_HALF_UP))


def scenario(gross_cents: int, remove_vat: bool) -> dict:
    """One computation in centavos. remove_vat=True: VAT-registered seller, VAT-able medicine."""
    g = gross_cents
    if remove_vat:
        base = int((Decimal(g) / Decimal("1.12")).quantize(Decimal(1), ROUND_HALF_UP))
        vat = g - base
    else:
        base, vat = g, 0
    disc = int((Decimal(base) / 5).quantize(Decimal(1), ROUND_HALF_UP))
    pay = base - disc
    return {"gross": g, "vat": vat, "base": base, "disc": disc, "pay": pay, "save": g - pay}


def compute(price, qty: int = 1, buyer: str = "sc", item: str = "rx", vat_exempt: str = "no",
            seller_vat: bool = True) -> dict:
    """Python twin of the page's JS compute() (kept in step by tools/drugdb/test_scpwd.py).
    vat_exempt: 'yes' | 'no' | 'unsure'. Returns centavos."""
    q = max(1, int(qty or 1))
    unit = _c(price or 0)
    g = unit * q
    r = {"gross": g, "eligible": False, "reason": "", "needs_rx": False, "scen": []}
    if unit <= 0:
        r["reason"] = "noprice"
        return r
    if buyer not in ("sc", "pwd"):
        r["reason"] = "buyer"
        return r
    it = ITEMS.get(item)
    if not it or not it["ok"]:
        r["reason"] = "item"
        return r
    r["eligible"], r["needs_rx"] = True, bool(it["rx"])
    if not seller_vat:
        r["scen"].append(dict(scenario(g, False), mode="nonvatseller"))
    elif vat_exempt == "yes":
        r["scen"].append(dict(scenario(g, False), mode="exempt"))
    elif vat_exempt == "no":
        r["scen"].append(dict(scenario(g, True), mode="vat"))
    else:
        r["scen"] += [dict(scenario(g, True), mode="vat"), dict(scenario(g, False), mode="exempt")]
    return r


SVC = {     # medical services: vat = 'ask' (VAT only if the professional is VAT-registered), 'exempt' (NIRC 109(1)(G)),
            # 'hosp' (hospital bill: VAT-exempt hospital charges plus doctors' fees); payers = PhilHealth/HMO fields shown
    "pf": {"ok": 1, "vat": "ask", "payers": 0}, "dental": {"ok": 1, "vat": "ask", "payers": 0},
    "lab": {"ok": 1, "vat": "exempt", "payers": 0}, "hd": {"ok": 1, "vat": "exempt", "payers": 1},
    "hosp": {"ok": 1, "vat": "hosp", "payers": 1}, "cosmetic": {"ok": 0},
}


def compute_service(price, qty: int = 1, buyer: str = "sc", svc: str = "pf", prov_vat: str = "unsure",
                    hosp_vat: str = "no", pf=0, ph=0, hmo=0) -> dict:
    """Python twin of the page's JS computeService(). Order: VAT out (where VAT applies), 20% off each line, then the
    PhilHealth benefit, then the HMO (PhilHealth Circular 2012; DOH AO 2017-0008 VI.3.c; HMO last per UHC IRR 28.23).
    prov_vat: 'yes' | 'no' | 'unsure' (doctor or dentist VAT-registered). Returns centavos; one bill per VAT variant."""
    s = SVC.get(svc)
    q = 1 if svc == "hosp" else max(1, int(qty or 1))
    unit = _c(price or 0)
    pfc = max(0, _c(pf or 0)) if svc == "hosp" else 0
    r = {"gross": unit * q + pfc, "qty": q, "eligible": False, "reason": "", "bills": []}
    if unit <= 0:
        r["reason"] = "noprice"
        return r
    if buyer not in ("sc", "pwd"):
        r["reason"] = "buyer"
        return r
    if not s or not s["ok"]:
        r["reason"] = "svc"
        return r
    r["eligible"] = True
    ask = {"yes": [True], "no": [False]}.get(prov_vat, [True, False])
    if s["vat"] == "exempt":
        variants = [(False, None)]
    elif s["vat"] == "ask":
        variants = [(v, None) for v in ask]
    else:
        variants = [(hosp_vat == "yes", v) for v in (ask if pfc > 0 else [None])]
    for main_vat, pf_vat in variants:
        lines = [dict(scenario(unit * q, main_vat), key="main")]
        if pf_vat is not None:
            lines.append(dict(scenario(pfc, pf_vat), key="pf"))
        gross = sum(x["gross"] for x in lines)
        disc = sum(x["pay"] for x in lines)
        phc = min(max(0, _c(ph or 0)), disc) if s["payers"] else 0
        hmoc = min(max(0, _c(hmo or 0)), disc - phc) if s["payers"] else 0
        r["bills"].append({"lines": lines, "gross": gross, "discounted": disc, "ph": phc, "hmo": hmoc,
                           "pay": disc - phc - hmoc, "save": gross - disc, "mainVat": main_vat, "pfVat": pf_vat})
    return r


ITEMS = {   # ok = eligible for the medicine discount; rx = prescription required
    "rx": {"ok": 1, "rx": 1}, "otc": {"ok": 1, "rx": 0}, "vitdrug": {"ok": 1, "rx": 0},
    "vitfood": {"ok": 1, "rx": 1}, "food": {"ok": 0, "rx": 0}, "other": {"ok": 0, "rx": 0},
}


def peso_c(cents: int) -> str:
    return f"₱{Decimal(cents) / 100:,.2f}"


def calc_link(price, name: str = "", vat: str = "unsure", item: str = "rx", qty: int = 1) -> str:
    from urllib.parse import urlencode
    q = {"p": f"{Decimal(str(price)):.2f}", "item": item, "vat": vat}
    if qty and int(qty) > 1:
        q["q"] = str(int(qty))
    if name:
        q["n"] = name
    return CALC_PATH + "?" + urlencode(q)


def cite(*keys) -> str:
    return "".join(f'<sup class="sc-cite"><a href="#src-{k}" aria-label="Source {SRC_NUM[k]}">[{SRC_NUM[k]}]</a></sup>'
                   for k in keys)


# ── page pieces ──────────────────────────────────────────────────────────────────────────────────────────────────
CSS = r"""
.sc-page .dd-wide{max-width:1180px}
.sc-grid{display:block}
.sc-form-wrap{min-width:0}
.sc-page .sc-in{font-size:16px}
.sc-page #sc-out{display:block;padding:0!important;border:0!important;background:transparent!important}
.sc-page .sc-pay td+td{font-size:21px}
.sc-page .sc-res{font-variant-numeric:tabular-nums}
.sc-page .sc-lab,.sc-page .sc-form legend{text-transform:none;letter-spacing:0}
.sc-page .sc-main .cv-out{max-height:calc(100dvh - 140px);overflow-y:auto}
@media(max-width:1099px){.sc-page .sc-main .cv-out{max-height:85dvh}}
@media (max-width:860px){.sc-grid{grid-template-columns:1fr}}
.sc-form fieldset{border:0;padding:0;margin:0 0 16px;min-width:0}
.sc-form legend,.sc-lab{display:block;font-weight:700;color:var(--text);margin:0 0 6px;font-size:15px}
.sc-hint{display:block;font-size:13.5px;color:var(--text-mid);margin:4px 0 0;line-height:1.5}
.sc-row{display:flex;gap:12px;flex-wrap:wrap}
.sc-row>label{flex:1 1 150px}
.sc-in{width:100%;box-sizing:border-box;font:inherit;font-size:17px;padding:10px 12px;min-height:44px;border:1px solid var(--border);border-radius:10px;background:var(--bg);color:var(--text)}
.sc-in:focus-visible,.sc-opt input:focus-visible+span{outline:3px solid #1A6B72;outline-offset:2px}
.sc-opts{display:flex;flex-wrap:wrap;gap:8px}
.sc-opts.sc-col{flex-direction:column}
.sc-opt{position:relative;display:block;cursor:pointer}
.sc-opt input{position:absolute;opacity:0;width:1px;height:1px}
.sc-opt span{display:block;padding:10px 14px;min-height:44px;box-sizing:border-box;border:1px solid var(--border);border-radius:10px;background:var(--bg);color:var(--text);font-size:15px;line-height:1.35}
.sc-opt input:checked+span{border-color:#1A6B72;background:rgba(26,107,114,.12);box-shadow:inset 0 0 0 1px #1A6B72;font-weight:600}
.sc-opt small{display:block;font-weight:400;color:var(--text-mid);font-size:13px;margin-top:2px}
.sc-for{font-size:14px;color:var(--text-mid);margin:0 0 12px}
.sc-out h2{margin-top:0}
.sc-res{border:1px solid var(--border);border-radius:12px;padding:14px 16px;margin:0 0 14px;background:var(--bg)}
.sc-res h3{margin:0 0 8px;font-size:16px;color:var(--text)}
.sc-tbl{width:100%;border-collapse:collapse;font-size:15.5px}
.sc-tbl td{padding:6px 0;border-bottom:1px solid var(--border);color:var(--text)}
.sc-tbl td+td{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap;padding-left:12px}
.sc-tbl tr.sc-pay td{font-size:19px;font-weight:800;border-bottom:0;padding-top:10px}
.sc-tbl tr.sc-save td{color:#2E6B3E;font-weight:700;border-bottom:0}
html[data-theme="dark"] .sc-tbl tr.sc-save td{color:#7fd19a}
.sc-steps{margin:10px 0 0;padding-left:20px;font-size:14.5px;color:var(--text-mid);line-height:1.6}
.sc-steps li{margin:2px 0}
.sc-cite{font-size:11px;margin-left:1px}
.sc-cite a{text-decoration:none}
html[data-theme="dark"] .sc-cite a{color:#8fd3d9}
.sc-bad{border-color:#C00000;background:rgba(192,0,0,.07)}
.sc-bad h3{color:#C00000}
html[data-theme="dark"] .sc-bad h3{color:#ff8a8a}
.sc-none{border-color:var(--border)}
.sc-tag{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.02em;text-transform:uppercase;padding:2px 8px;border-radius:999px;margin-bottom:6px;background:rgba(26,107,114,.14);color:#1A6B72}
html[data-theme="dark"] .sc-tag{color:#8fd3d9}
.sc-req{font-size:14.5px;line-height:1.6;color:var(--text);margin:0;padding-left:20px}
.sc-req li{margin:3px 0}
.sc-note{font-size:14px;color:var(--text-mid);line-height:1.6}
.sc-src{font-size:13.5px;line-height:1.55;padding-left:22px;color:var(--text-mid)}
.sc-src li{margin:4px 0;overflow-wrap:anywhere}
.sc-tbl tr.sc-sub td{font-weight:700;padding-top:10px;color:var(--text-mid);font-size:14px;text-transform:uppercase;letter-spacing:.03em}
.sc-src li:target{background:rgba(197,90,17,.14);border-radius:4px}
.sc-disc{border-left:4px solid #C55A11;padding:10px 14px;background:rgba(197,90,17,.07);border-radius:0 10px 10px 0;font-size:14.5px;line-height:1.6;color:var(--text)}
@media print{.sc-form,.sc-page .dd-crumb{display:none!important}.sc-grid{grid-template-columns:1fr}}
"""

# The compute core is shared with the unit test (tools/drugdb/test_scpwd.py extracts it between the markers).
JS_CORE = r"""/*scpwd-core-start*/
var SCPWD=(function(){
  var ITEMS={rx:{ok:1,rx:1},otc:{ok:1,rx:0},vitdrug:{ok:1,rx:0},vitfood:{ok:1,rx:1},food:{ok:0,rx:0},other:{ok:0,rx:0}};
  function cents(x){var n=+x;return isFinite(n)?Math.round(n*100):0;}
  function scen(G,removeVat,mode){
    var base=removeVat?Math.round(G*100/112):G, vat=G-base, d=Math.round(base/5), pay=base-d;
    return {mode:mode,gross:G,vat:vat,base:base,disc:d,pay:pay,save:G-pay};
  }
  function compute(i){
    var q=Math.max(1,Math.floor(+i.qty||1)), unit=cents(i.price), G=unit*q;
    var r={gross:G,qty:q,unit:unit,eligible:false,reason:'',needsRx:false,scen:[]};
    if(!(unit>0)){r.reason='noprice';return r;}
    if(i.buyer!=='sc'&&i.buyer!=='pwd'){r.reason='buyer';return r;}
    var it=ITEMS[i.item];
    if(!it||!it.ok){r.reason='item';return r;}
    r.eligible=true;r.needsRx=!!it.rx;
    if(i.sellerVat===false){r.scen.push(scen(G,false,'nonvatseller'));}
    else if(i.vatExempt==='yes'){r.scen.push(scen(G,false,'exempt'));}
    else if(i.vatExempt==='no'){r.scen.push(scen(G,true,'vat'));}
    else{r.scen.push(scen(G,true,'vat'));r.scen.push(scen(G,false,'exempt'));}
    return r;
  }
  var SVC={pf:{ok:1,vat:'ask',payers:0},dental:{ok:1,vat:'ask',payers:0},lab:{ok:1,vat:'exempt',payers:0},
           hd:{ok:1,vat:'exempt',payers:1},hosp:{ok:1,vat:'hosp',payers:1},cosmetic:{ok:0}};
  function computeService(i){
    var s=SVC[i.svc], hosp=i.svc==='hosp', q=hosp?1:Math.max(1,Math.floor(+i.qty||1)), unit=cents(i.price);
    var pfc=hosp?Math.max(0,cents(i.pf)):0;
    var r={kind:'svc',svc:i.svc,qty:q,unit:unit,gross:unit*q+pfc,eligible:false,reason:'',bills:[]};
    if(!(unit>0)){r.reason='noprice';return r;}
    if(i.buyer!=='sc'&&i.buyer!=='pwd'){r.reason='buyer';return r;}
    if(!s||!s.ok){r.reason='svc';return r;}
    r.eligible=true;
    var ask=i.provVat==='yes'?[true]:i.provVat==='no'?[false]:[true,false], V=[];
    if(s.vat==='exempt')V=[[false,null]];
    else if(s.vat==='ask')ask.forEach(function(v){V.push([v,null]);});
    else (pfc>0?ask:[null]).forEach(function(v){V.push([i.hospVat==='yes',v]);});
    V.forEach(function(v){
      var lines=[scen(unit*q,v[0],v[0]?'vat':'novat')]; lines[0].key='main';
      if(v[1]!==null){var l=scen(pfc,v[1],v[1]?'vat':'novat');l.key='pf';lines.push(l);}
      var g=0,d=0; lines.forEach(function(l){g+=l.gross;d+=l.pay;});
      var ph=s.payers?Math.min(Math.max(0,cents(i.ph)),d):0, hmo=s.payers?Math.min(Math.max(0,cents(i.hmo)),d-ph):0;
      r.bills.push({lines:lines,gross:g,discounted:d,ph:ph,hmo:hmo,pay:d-ph-hmo,save:g-d,mainVat:v[0],pfVat:v[1]});
    });
    return r;
  }
  return {compute:compute,computeService:computeService,scen:scen,ITEMS:ITEMS,SVC:SVC};
})();
/*scpwd-core-end*/"""


def _js_ui() -> str:
    c = {k: cite(k) for k, _, _ in SOURCES}
    return JS_CORE + r"""
(function(){
  var C=__CITES__;
  var f=document.getElementById('sc-form'); if(!f) return;
  var out=document.getElementById('sc-out');
  function peso(c){return '₱'+(c/100).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});}
  function val(n){var e=f.querySelector('input[name="'+n+'"]:checked');return e?e.value:'';}
  function esc(s){return String(s).replace(/[&<>"]/g,function(ch){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[ch];});}
  var TITLES={vat:'If the medicine is VAT-able (VAT is removed first)',exempt:'If the medicine is VAT-exempt for everyone',nonvatseller:'Seller is not VAT-registered'};
  var TAGS={vat:'VAT removed, then 20% off',exempt:'20% off the price',nonvatseller:'20% off the price'};
  function scenHtml(s,q,unit){
    var rows='<tr><td>Shelf price'+(q>1?' ('+q+' × '+peso(unit)+')':'')+'</td><td>'+peso(s.gross)+'</td></tr>';
    var steps='';
    if(s.mode==='vat'){
      rows+='<tr><td>Less 12% VAT (price ÷ 1.12)</td><td>−'+peso(s.vat)+'</td></tr><tr><td>Price without VAT</td><td>'+peso(s.base)+'</td></tr>';
      steps+='<li>Remove the 12% VAT: '+peso(s.gross)+' ÷ 1.12 = '+peso(s.base)+'. Seniors and PWDs are exempt from VAT on medicines.'+C.ra9994+C.ra10754+'</li>'+
             '<li>Take 20% off the price without VAT: '+peso(s.base)+' × 20% = '+peso(s.disc)+'. The BIR computes the discount on the VAT-exclusive amount.'+C.rmc38+C.rr5+C.ao2010+'</li>';
    }else if(s.mode==='exempt'){
      steps+='<li>No VAT to remove: medicines on the FDA list of VAT-exempt products are sold without VAT to everyone.'+C.create+C.fdafaq+'</li>'+
             '<li>Take 20% off the price: '+peso(s.gross)+' × 20% = '+peso(s.disc)+'.'+C.ra9994+C.ra10754+'</li>';
    }else{
      steps+='<li>No VAT to remove: a seller that is not VAT-registered does not charge VAT.'+C.rr5+'</li>'+
             '<li>Take 20% off the price: '+peso(s.gross)+' × 20% = '+peso(s.disc)+'.'+C.rr5+'</li>';
    }
    rows+='<tr><td>Less 20% discount</td><td>−'+peso(s.disc)+'</td></tr>'+
          '<tr class="sc-pay"><td>Amount to pay</td><td>'+peso(s.pay)+'</td></tr>'+
          '<tr class="sc-save"><td>Savings</td><td>'+peso(s.save)+'</td></tr>';
    steps+='<li>Amount to pay: '+peso(s.base)+' − '+peso(s.disc)+' = '+peso(s.pay)+'.</li>';
    return '<div class="sc-res"><span class="sc-tag">'+TAGS[s.mode]+'</span><h3>'+TITLES[s.mode]+'</h3><table class="sc-tbl"><tbody>'+rows+'</tbody></table>'+
           '<details><summary>How this was computed</summary><ol class="sc-steps">'+steps+'</ol></details></div>';
  }
  function reqHtml(inp,r){
    var L=[];
    if(inp.buyer==='sc'){L.push('Show a senior citizen ID (OSCA) or another valid government ID that shows your age.'+C.ao2010);
      L.push('A purchase booklet is no longer required for seniors.'+C.ao2024);}
    if(inp.buyer==='pwd'){L.push('Show your PWD ID.'+C.rr5);
      L.push('Some drugstores still ask PWDs for a purchase booklet; DOH guidance for PWDs still lists it.'+C.ao2017);}
    if(inp.item==='rx')L.push('Bring a valid prescription with your name. The pharmacy dispenses as prescribed, up to one month’s supply.'+C.ao2010);
    if(inp.item==='vitfood')L.push('Vitamins and minerals sold as food supplements qualify only when a doctor prescribes them. Bring the prescription.'+C.ao2012a);
    if(inp.item==='otc'||inp.item==='vitdrug')L.push('No prescription is needed for over-the-counter medicines (bring one if the label says Rx). Pharmacies may limit OTC quantities to a few days’ supply.'+C.fdarx+C.ao2010);
    L.push('No double discount: if the store has a promo, you get the promo or the 20% discount, whichever is higher. A senior who is also a PWD gets one 20% discount.'+C.ra9994+C.ra10754+C.rr5);
    return '<div class="sc-res"><h3>What to bring</h3><ul class="sc-req">'+L.map(function(x){return '<li>'+x+'</li>';}).join('')+'</ul></div>';
  }
  // ── medical services (Dec 2 2026) ──
  var SVCUI={
    pf:{who:'doctor',lab:'Professional fee (₱)',q:'Visits',title:'Doctor’s fee',
        note:'Covered in private hospitals, clinics, outpatient clinics and home care. There is VAT only if the doctor is registered for VAT (or required to be).'+C.ra9994+C.ra10754+C.irr9994+C.nirc109},
    lab:{lab:'Test fee (₱)',q:'Tests',title:'Laboratory or diagnostic test (no VAT)',
        note:'Covered when a doctor requests the test to diagnose or treat an illness. Laboratory services carry no VAT, so the 20% comes off the price.'+C.irr9994+C.rr7svc+C.rr16},
    dental:{who:'dentist',lab:'Dental fee (₱)',q:'Visits',title:'Dental fee',
        note:'Covered when the work diagnoses or treats a dental problem: exams, cleaning, fillings, extractions, gum treatment, restorations. Cosmetic work falls outside that definition. There is VAT only if the dentist or clinic is registered for VAT (or required to be).'+C.irr9994+C.nirc109},
    hd:{lab:'Fee per session (₱)',q:'Sessions',title:'Hemodialysis (no VAT)',
        note:'DOH rules include the use of hemodialysis rooms and machines. Dialysis is a medical service, so there is no VAT. Any PhilHealth benefit comes off after the 20%. PhilHealth’s hemodialysis package has no co-payment for covered sessions, with listed exceptions, so a covered session may cost you nothing. A separate nephrologist’s fee is a professional fee: compute it on its own.'+C.ao2012+C.nirc109+C.ph2012+C.phhd},
    hosp:{who:'doctors',lab:'Hospital charges, without doctors’ fees (₱)',title:'Hospital bill',
        note:'Room, nursing, operating room, laboratory and other hospital services carry no VAT. Doctors’ fees are billed apart. The 20% comes off first, then PhilHealth, then the HMO.'+C.nirc109+C.rr16+C.ph2012+C.ao2017full+C.ph2024},
    cosmetic:{lab:'Fee (₱)',q:'Number',title:'',note:''}
  };
  var P_HINT=document.getElementById('sc-p-h').innerHTML, P_LAB=document.getElementById('sc-p-l').textContent;
  function num(id){var e=document.getElementById(id);return e?e.value:'';}
  function layout(kind,svc){
    var isS=kind==='svc', u=SVCUI[svc]||SVCUI.pf, s=SCPWD.SVC[svc]||{};
    document.getElementById('sc-medbox').hidden=isS;
    document.getElementById('sc-svcwrap').hidden=!isS;
    document.getElementById('sc-hospbox').hidden=!(isS&&svc==='hosp');
    document.getElementById('sc-pvbox').hidden=!(isS&&(s.vat==='ask'||(svc==='hosp'&&+num('sc-pf')>0)));
    document.getElementById('sc-paybox').hidden=!(isS&&s.payers);
    document.getElementById('sc-q-wrap').hidden=(isS&&svc==='hosp');
    document.getElementById('sc-p-l').textContent=isS?u.lab:P_LAB;
    document.getElementById('sc-q-l').textContent=isS?(u.q||'Quantity'):'Quantity';
    document.getElementById('sc-p-h').innerHTML=isS?'The full fee or charge before any discount, as written on the bill or receipt.':P_HINT;
    document.getElementById('sc-svc-h').innerHTML=isS?(svc==='cosmetic'?'Not medically necessary: no SC/PWD discount.'+C.ao2012:u.note):'';
    if(u.who)document.getElementById('sc-pv-l').textContent='Is the '+u.who+(u.who==='dentist'?' or dental clinic':'')+' VAT-registered?';
  }
  function svcBill(b,r,inp,many){
    var u=SVCUI[inp.svc], who=u.who||'', rows='', steps='';
    var names={main:inp.svc==='hosp'?'Hospital charges':u.title.replace(/ \(no VAT\)$/,''),pf:'Doctors’ fees'};
    b.lines.forEach(function(l){
      if(b.lines.length>1)rows+='<tr class="sc-sub"><td colspan="2">'+names[l.key]+'</td></tr>';
      rows+='<tr><td>Charged'+(r.qty>1&&l.key==='main'?' ('+r.qty+' × '+peso(r.unit)+')':'')+'</td><td>'+peso(l.gross)+'</td></tr>';
      if(l.mode==='vat')rows+='<tr><td>Less 12% VAT (÷ 1.12)</td><td>−'+peso(l.vat)+'</td></tr>';
      rows+='<tr><td>Less 20% discount</td><td>−'+peso(l.disc)+'</td></tr>';
      if(b.lines.length>1)rows+='<tr><td>After the discount</td><td>'+peso(l.pay)+'</td></tr>';
      var nm=b.lines.length>1?names[l.key].toLowerCase()+': ':'';
      if(l.mode==='vat')steps+='<li>Remove the 12% VAT from the '+nm.replace(': ','')+(nm?'':'fee')+': '+peso(l.gross)+' ÷ 1.12 = '+peso(l.base)+'. Seniors and PWDs are exempt from VAT.'+C.rr5+C.rr7svc+'</li>';
      else steps+='<li>No VAT to remove'+(nm?' from the '+nm.replace(': ',''):'')+': '+(l.key==='pf'||inp.svc==='pf'||inp.svc==='dental'?'the '+(l.key==='pf'?'doctor':who)+' is not VAT-registered, and the 3% percentage tax is not passed on as VAT.'+C.rr13+C.rr7svc:'medical, hospital and laboratory services are exempt from VAT for everyone.'+C.nirc109+C.rr16)+'</li>';
      steps+='<li>Take 20% off: '+peso(l.base)+' × 20% = '+peso(l.disc)+', leaving '+peso(l.pay)+'.'+C.ra9994+C.ra10754+'</li>';
    });
    if(b.lines.length>1)rows+='<tr><td><strong>Total after the discount</strong></td><td><strong>'+peso(b.discounted)+'</strong></td></tr>';
    if(b.ph>0){rows+='<tr><td>Less PhilHealth benefit</td><td>−'+peso(b.ph)+'</td></tr>';
      steps+='<li>Deduct PhilHealth after the discount: '+peso(b.discounted)+' − '+peso(b.ph)+' = '+peso(b.discounted-b.ph)+'. The discount is never charged against the PhilHealth benefit.'+C.ph2012+C.ao2017full+C.ph2023+'</li>';}
    if(b.hmo>0){rows+='<tr><td>Less HMO or insurance</td><td>−'+peso(b.hmo)+'</td></tr>';
      steps+='<li>Deduct the HMO or insurance share after PhilHealth: '+peso(b.discounted-b.ph)+' − '+peso(b.hmo)+' = '+peso(b.pay)+'.'+C.ph2024+C.uhcirr+'</li>';}
    rows+='<tr class="sc-pay"><td>Amount to pay</td><td>'+peso(b.pay)+'</td></tr>'+
          '<tr class="sc-save"><td>Saved by the SC/PWD discount</td><td>'+peso(b.save)+'</td></tr>';
    var t=u.title, tag=b.lines.some(function(l){return l.mode==='vat';})?'VAT removed, then 20% off':'20% off the fee';
    if(inp.svc==='pf'||inp.svc==='dental')t=many?(b.mainVat?'If the '+who+' is VAT-registered':'If the '+who+' is not VAT-registered'):(t+(b.mainVat?' (VAT-registered)':' (no VAT)'));
    if(inp.svc==='hosp'&&b.pfVat!==null&&many)t+=b.pfVat?': if the doctors are VAT-registered':': if the doctors are not VAT-registered';
    if(inp.svc==='hosp'||inp.svc==='hd')tag=(b.ph||b.hmo)?tag+', then PhilHealth'+(b.hmo?' and HMO':''):tag;
    var capped=(+inp.ph>0&&Math.round(+inp.ph*100)>b.ph)?'<p class="sc-note">The PhilHealth amount entered is more than the bill after the discount, so only '+peso(b.ph)+' is used.</p>':'';
    return '<div class="sc-res"><span class="sc-tag">'+tag+'</span><h3>'+t+'</h3><table class="sc-tbl"><tbody>'+rows+'</tbody></table>'+capped+
           '<details><summary>How this was computed</summary><ol class="sc-steps">'+steps+'</ol></details></div>';
  }
  function svcReq(inp){
    var L=[];
    if(inp.buyer==='sc')L.push('Show a senior citizen ID (OSCA) or another valid government ID that shows your age.'+C.ra9994);
    if(inp.buyer==='pwd')L.push('Show your PWD ID.'+C.ao2017full);
    if(inp.svc==='lab')L.push('Bring the doctor’s written request for the test.'+C.irr9994);
    if(inp.svc!=='lab')L.push('Ask for an official receipt that shows the regular fee, the discount and any PhilHealth deduction.'+C.ph2012+C.ao2017full);
    if(inp.svc==='hosp'||inp.svc==='hd')L.push('The discount should be on the bill before you are discharged or leave the unit. If it is missing, ask the billing office or PhilHealth.'+C.ph2023);
    L.push('In government hospitals, seniors in service wards get these services free, and PhilHealth members in basic rooms pay nothing extra (No Balance Billing). This calculator is for private facilities and pay rooms.'+C.irr9994+C.ph2023);
    L.push('No double discount: a store or clinic promo or the 20%, whichever is higher. A senior who is also a PWD gets one 20% discount.'+C.ra9994+C.ra10754+C.rr5);
    return '<div class="sc-res"><h3>What to bring and check</h3><ul class="sc-req">'+L.map(function(x){return '<li>'+x+'</li>';}).join('')+'</ul></div>';
  }
  function renderSvc(){
    var inp={kind:'svc',svc:f.querySelector('#sc-svc').value,price:num('sc-p'),qty:num('sc-q'),buyer:val('b'),provVat:val('pv')||'unsure',
             hospVat:val('hv')||'no',pf:num('sc-pf'),ph:num('sc-ph'),hmo:num('sc-hmo')};
    var r=SCPWD.computeService(inp), h='';
    if(r.reason==='noprice')h='<div class="sc-res sc-none"><h3>Enter the fee or bill</h3><p class="sc-note">Type the full amount charged, before any discount.</p></div>';
    else if(r.reason==='buyer')h='<div class="sc-res sc-none"><h3>No SC/PWD discount</h3><table class="sc-tbl"><tbody><tr class="sc-pay"><td>Amount to pay</td><td>'+peso(r.gross)+'</td></tr></tbody></table><p class="sc-note">The 20% discount and VAT exemption are for senior citizens and persons with disability.'+C.ra9994+C.ra10754+'</p></div>';
    else if(r.reason==='svc')h='<div class="sc-res sc-bad" role="status"><h3>Not covered by the SC/PWD discount</h3><table class="sc-tbl"><tbody><tr class="sc-pay"><td>Amount to pay</td><td>'+peso(r.gross)+'</td></tr></tbody></table><p class="sc-note">The discount covers services needed to diagnose or treat an illness. DOH rules give no discount for services that are not medically necessary, such as cosmetic surgery, executive check-up packages and physical examinations without clinical evidence of effectiveness.'+C.ao2012+C.irr9994+'</p></div>';
    else{
      var many=r.bills.length>1;
      if(many)h+='<p class="sc-note"><strong>Not sure whether the '+(SVCUI[inp.svc].who||'provider')+' is VAT-registered, so both results are shown.</strong> The official receipt says “VAT Reg. TIN” or “Non-VAT.”'+C.rr13+'</p>';
      h+=r.bills.map(function(b){return svcBill(b,r,inp,many);}).join('');
      if(r.bills[0].hmo>0)h+='<p class="sc-note"><strong>About the HMO step.</strong> For the case rates they cover, PhilHealth’s rules put the mandatory discounts and PhilHealth first and the HMO or private insurance after them. Outside those packages no general rule was found, and HMO contracts differ, so ask the billing office to take the SC/PWD discount off the full bill before the HMO share.'+C.ph2024+C.uhcirr+'</p>';
      if(inp.svc==='hosp'&&inp.hospVat==='yes')h+='<p class="sc-note"><strong>About the VAT line.</strong> Hospital services are VAT-exempt by law, and PhilHealth says the 12% VAT exemption is deducted only when it applies, following BIR rules. Use this only for charges that really include VAT; the BIR removes it as the price ÷ 1.12. Never take 12% off a charge that had no VAT.'+C.nirc109+C.ph2013+C.rr5+'</p>';
      if(inp.svc==='hd'&&r.bills[0].ph>0&&r.bills[0].pay>0)h+='<p class="sc-note"><strong>Check before paying a balance.</strong> PhilHealth’s hemodialysis package has no co-payment for covered sessions, with listed exceptions. If your session is covered, ask the unit why there is a balance.'+C.phhd+'</p>';
      h+=svcReq(inp);
    }
    out.innerHTML=h;
    try{var U=new URL(location.href);U.search='';var sp=U.searchParams;sp.set('k','svc');sp.set('svc',inp.svc);
      if(inp.price)sp.set('p',inp.price);if(+inp.qty>1&&inp.svc!=='hosp')sp.set('q',inp.qty);sp.set('b',inp.buyer);
      if(!document.getElementById('sc-pvbox').hidden)sp.set('pv',inp.provVat);
      if(inp.svc==='hosp'){sp.set('hv',inp.hospVat);if(+inp.pf>0)sp.set('pf',inp.pf);}
      if(SCPWD.SVC[inp.svc]&&SCPWD.SVC[inp.svc].payers){if(+inp.ph>0)sp.set('ph',inp.ph);if(+inp.hmo>0)sp.set('hmo',inp.hmo);}
      history.replaceState(null,'',U.toString());}catch(e){}
  }
  function render(){
    var kind=val('k')||'med';
    layout(kind,f.querySelector('#sc-svc').value);
    if(kind==='svc'){renderSvc();return;}
    var inp={price:f.querySelector('#sc-p').value,qty:f.querySelector('#sc-q').value,buyer:val('b'),item:f.querySelector('#sc-item').value,
             vatExempt:val('vat'),sellerVat:val('sv')!=='no'};
    var r=SCPWD.compute(inp), h='';
    document.getElementById('sc-vatbox').hidden=(inp.sellerVat===false);
    if(r.reason==='noprice'){h='<div class="sc-res sc-none"><h3>Enter the shelf price</h3><p class="sc-note">Type the price shown on the shelf or receipt, with VAT, as charged to any customer.</p></div>';}
    else if(r.reason==='buyer'){h='<div class="sc-res sc-none"><h3>No SC/PWD discount</h3><table class="sc-tbl"><tbody><tr class="sc-pay"><td>Amount to pay</td><td>'+peso(r.gross)+'</td></tr></tbody></table><p class="sc-note">The 20% discount and VAT exemption are for senior citizens and persons with disability.'+C.ra9994+C.ra10754+'</p></div>';}
    else if(r.reason==='item'){
      var why=inp.item==='food'?'Food supplements are not medicines under the discount rules. Only vitamins and mineral supplements prescribed by a doctor are included.'+C.ao2012a+C.fdarx
             :'The medicine discount covers medicines, not food, cosmetics, or devices.'+C.ao2012a+' Seniors may have separate discounts on some medical devices and supplies; ask the store.';
      h='<div class="sc-res sc-bad" role="status"><h3>Not eligible for the SC/PWD medicine discount</h3><table class="sc-tbl"><tbody><tr class="sc-pay"><td>Amount to pay</td><td>'+peso(r.gross)+'</td></tr></tbody></table><p class="sc-note">'+why+'</p></div>';}
    else{
      if(r.scen.length>1)h+='<p class="sc-note"><strong>Not sure if the medicine is VAT-exempt, so both results are shown.</strong> Ask the pharmacy, or search the product on the FDA list of VAT-exempt health products.'+C.fdalist+'</p>';
      h+=r.scen.map(function(s){return scenHtml(s,r.qty,r.unit);}).join('');
    }
    if(r.eligible)h+=reqHtml(inp,r);
    out.innerHTML=h;
    try{var u=new URL(location.href);u.search='';var sp=u.searchParams;
      if(inp.price)sp.set('p',inp.price); if(+inp.qty>1)sp.set('q',inp.qty); sp.set('b',inp.buyer); sp.set('item',inp.item); sp.set('vat',inp.vatExempt); if(!inp.sellerVat)sp.set('sv','no');
      var n=f.getAttribute('data-name'); if(n)sp.set('n',n); history.replaceState(null,'',u.toString());}catch(e){}
  }
  // prefill from the link (drug pages pass ?p=price&n=product&vat=&item=)
  try{var sp=new URL(location.href).searchParams;
    if(sp.get('p'))f.querySelector('#sc-p').value=sp.get('p');
    if(sp.get('q'))f.querySelector('#sc-q').value=sp.get('q');
    var sv0=sp.get('svc');if(sv0&&SCPWD.SVC[sv0])f.querySelector('#sc-svc').value=sv0;
    ['pf','ph','hmo'].forEach(function(k){var v=sp.get(k);if(v&&isFinite(+v))document.getElementById('sc-'+k).value=v;});
    ['b','vat','sv','k','pv','hv'].forEach(function(k){var v=sp.get(k);if(v){var e=f.querySelector('input[name="'+k+'"][value="'+v.replace(/[^a-z]/g,'')+'"]');if(e)e.checked=true;}});
    var it=sp.get('item');if(it&&SCPWD.ITEMS[it])f.querySelector('#sc-item').value=it;
    var n=sp.get('n');if(n){n=n.slice(0,120);f.setAttribute('data-name',n);var fe=document.getElementById('sc-forname');fe.innerHTML='For: <strong>'+esc(n)+'</strong>';fe.hidden=false;}
  }catch(e){}
  var p0=f.querySelector('#sc-p').value;
  f.querySelector('#sc-p').addEventListener('input',function(){if(f.getAttribute('data-name')&&this.value!==p0){f.removeAttribute('data-name');document.getElementById('sc-forname').hidden=true;}});
  f.addEventListener('input',render);f.addEventListener('change',render);
  f.addEventListener('submit',function(e){e.preventDefault();render();});
  document.getElementById('sc-reset').addEventListener('click',function(){setTimeout(function(){f.removeAttribute('data-name');document.getElementById('sc-forname').hidden=true;render();},0);});
  render();
})();
""".replace("__CITES__", _json(c))


def _json(o) -> str:
    import json
    return json.dumps(o, ensure_ascii=False).replace("</", "<\\/")


def _opt(name, value, label, small="", checked=False) -> str:
    return (f'<label class="sc-opt"><input type="radio" name="{name}" value="{value}"{" checked" if checked else ""}>'
            f'<span>{label}{f"<small>{small}</small>" if small else ""}</span></label>')


def body() -> str:
    """<main> of the calculator page (inline CSS and JS keep drugdb.css/js, and so every drug page, unchanged)."""
    srcs = "".join(f'<li id="src-{k}">{t}. <a href="{u}" rel="noopener" target="_blank">{u}</a></li>' for k, t, u in SOURCES)
    items = "".join(f'<option value="{v}">{l}</option>' for v, l in (
        ("rx", "Prescription medicine (Rx)"),
        ("otc", "Over-the-counter medicine (OTC)"),
        ("vitdrug", "Vitamin or mineral registered as a medicine"),
        ("vitfood", "Vitamin or mineral food supplement, prescribed by a doctor"),
        ("food", "Other food supplement (herbal, fish oil, probiotic, collagen, and similar)"),
        ("other", "Other item (food, milk, cosmetic, medical device)")))
    svcs = "".join(f'<option value="{v}">{l}</option>' for v, l in (
        ("pf", "Doctor’s professional fee (consultation, attending physician, home care)"),
        ("lab", "Laboratory or diagnostic test (blood test, X-ray, CT scan, ultrasound)"),
        ("dental", "Dental service (exam, cleaning, filling, extraction, gum treatment)"),
        ("hd", "Hemodialysis session"),
        ("hosp", "Hospital bill (confinement)"),
        ("cosmetic", "Cosmetic procedure, executive check-up package, or a check-up not medically needed")))
    return f"""<style>{CSS}</style>
<main class="container dd-wide sc-main" id="dd-sc">
<div class="sc-grid calc-wrap" id="calculator">
<section class="sc-form-wrap" aria-labelledby="sc-in-h">
<h2 id="sc-in-h">Enter the purchase</h2>
<p class="sc-for" id="sc-forname" hidden></p>
<form id="sc-form" class="sc-form" novalidate>
<fieldset><legend>What are you paying for?</legend><div class="sc-opts">
{_opt("k", "med", "Medicine", "Prescription, over-the-counter, prescribed vitamins", True)}{_opt("k", "svc", "Medical service", "Doctor’s fee, lab test, dental, dialysis, hospital bill")}
</div></fieldset>
<div id="sc-svcwrap" hidden>
<label class="sc-lab" for="sc-svc">Which service?</label>
<select class="sc-in" id="sc-svc" aria-describedby="sc-svc-h">{svcs}</select>
<span class="sc-hint" id="sc-svc-h"></span>
</div>
<div class="sc-row" style="margin-top:16px">
<label><span class="sc-lab" id="sc-p-l">Shelf price (₱)</span><input class="sc-in" id="sc-p" type="number" inputmode="decimal" min="0" step="0.01" placeholder="e.g. 1120.00" aria-describedby="sc-p-h"></label>
<label id="sc-q-wrap"><span class="sc-lab" id="sc-q-l">Quantity</span><input class="sc-in" id="sc-q" type="number" inputmode="numeric" min="1" step="1" value="1"></label>
</div>
<span class="sc-hint" id="sc-p-h">The price per piece or pack as shown on the shelf, with VAT, the same price any customer pays.</span>
<div id="sc-hospbox" hidden>
<label style="display:block;margin-top:14px"><span class="sc-lab">Doctors’ professional fees (₱, optional)</span><input class="sc-in" id="sc-pf" type="number" inputmode="decimal" min="0" step="0.01" placeholder="e.g. 10000.00"></label>
<fieldset style="margin-top:14px"><legend>Does the hospital bill list 12% VAT?</legend><div class="sc-opts">
{_opt("hv", "no", "No", "Hospital services are VAT-exempt", True)}{_opt("hv", "yes", "Yes, a VAT line is shown", "VAT is removed first")}
</div><span class="sc-hint">Hospital services are VAT-exempt, so most bills have no VAT. The 12% VAT exemption is deducted only when it applies; then it comes off as the price ÷ 1.12.{cite("nirc109", "ph2013", "rr5")}</span></fieldset>
</div>
<fieldset style="margin-top:16px"><legend>Who is buying?</legend><div class="sc-opts">
{_opt("b", "sc", "Senior citizen", "60 or older", True)}{_opt("b", "pwd", "Person with disability", "With a PWD ID")}{_opt("b", "none", "Neither")}
</div></fieldset>
<div id="sc-medbox">
<label class="sc-lab" for="sc-item">What is the item?</label>
<select class="sc-in" id="sc-item" aria-describedby="sc-item-h">{items}</select>
<span class="sc-hint" id="sc-item-h">Check the box: medicines carry an FDA registration number starting with DR or BR; food supplements carry an FR number and the line "No approved therapeutic claims." You can also search the product in the <a href="/drugs/">Drug Reference</a> or the <a href="/drugs/supplements/">food supplements list</a>.</span>
<fieldset style="margin-top:16px"><legend>Does the store charge VAT?</legend><div class="sc-opts">
{_opt("sv", "yes", "VAT-registered store", "Most drugstore chains; the receipt says VAT Reg. TIN", True)}{_opt("sv", "no", "Not VAT-registered", "Receipt says Non-VAT")}
</div></fieldset>
<fieldset id="sc-vatbox"><legend>Is this medicine VAT-exempt for everyone?</legend><div class="sc-opts">
{_opt("vat", "no", "No")}{_opt("vat", "yes", "Yes")}{_opt("vat", "unsure", "Not sure", "Shows both results", True)}
</div>
<span class="sc-hint">Prescription medicines for diabetes, high cholesterol, high blood pressure, cancer, mental illness, tuberculosis and kidney disease are VAT-exempt for everyone when the product is on the FDA list, which follows the condition the product is approved for.{cite("create", "fdafaq")} Search it on the <a href="https://verification.fda.gov.ph/" rel="noopener" target="_blank">FDA Verification Portal</a> under "VAT-Exempt Health Products," or ask the pharmacy.</span>
</fieldset>
</div>
<fieldset id="sc-pvbox" hidden><legend id="sc-pv-l">Is the doctor VAT-registered?</legend><div class="sc-opts">
{_opt("pv", "yes", "Yes", "Receipt says VAT Reg. TIN")}{_opt("pv", "no", "No", "Receipt says Non-VAT")}{_opt("pv", "unsure", "Not sure", "Shows both results", True)}
</div><span class="sc-hint">Professionals whose yearly gross sales exceed ₱3 million must register for VAT. The rest pay a 3% percentage tax or chose the 8% income tax instead; neither is VAT, so the 20% comes off the fee as charged.{cite("nirc109", "rr13", "rr7svc")}</span></fieldset>
<div id="sc-paybox" hidden>
<div class="sc-row">
<label><span class="sc-lab">PhilHealth benefit (₱, optional)</span><input class="sc-in" id="sc-ph" type="number" inputmode="decimal" min="0" step="0.01" placeholder="e.g. 5000.00"></label>
<label><span class="sc-lab">HMO or insurance (₱, optional)</span><input class="sc-in" id="sc-hmo" type="number" inputmode="decimal" min="0" step="0.01" placeholder="e.g. 3000.00"></label>
</div>
<span class="sc-hint">Leave blank if none. PhilHealth is deducted after the SC/PWD discount, never before it.{cite("ph2012", "ao2017full", "ph2023")} The HMO or insurance share comes after PhilHealth.{cite("ph2024", "uhcirr")}</span>
</div>
<p><button type="reset" class="dd-btn dd-btn-ghost" id="sc-reset">Clear</button></p>
</form>
</section>
<div id="sc-out" class="calc-result-box" aria-live="polite"><noscript><p class="sc-note">Turn on JavaScript to use the calculator. The rule: VAT-able medicine or a VAT-registered doctor's fee, price ÷ 1.12 × 0.80; VAT-exempt medicine, a non-VAT store or doctor, or a hospital, laboratory or dialysis service, price × 0.80. On hospital bills PhilHealth comes off after the discount.</p></noscript></div>
<details class="cu-fine" id="formula">
<summary>Formula, sources &amp; limitations</summary>
<section class="dd-ix-about" aria-labelledby="sc-rules-h">
<h2 id="sc-rules-h">The rules in brief</h2>
<ul class="sc-req">
<li>Senior citizens and persons with disability get a 20% discount <strong>and</strong> exemption from the 12% VAT on medicines.{cite("ra9994", "ra10754")}</li>
<li>At a VAT-registered store, the VAT comes off first and the 20% is taken from the price without VAT: ₱1,120.00 → ₱1,000.00 → less ₱200.00 → <strong>₱800.00</strong>.{cite("rr5", "rmc38", "ao2010")}</li>
<li>If the medicine is already VAT-exempt for everyone, or the store is not VAT-registered, the 20% comes off the price as charged: ₱1,000.00 → <strong>₱800.00</strong>.{cite("create", "rr5")}</li>
<li>Covered: prescription and over-the-counter medicines, generic or branded, and vitamins and mineral supplements prescribed by a doctor. Not covered: food, devices, and other food supplements.{cite("ao2012a", "fdarx")}</li>
<li>One discount at a time: the store promo or the 20%, whichever is higher.{cite("ra9994", "ra10754")}</li>
</ul>
<h3 id="sc-svc-rules">Medical services</h3>
<ul class="sc-req">
<li>The same 20% and VAT exemption cover doctors’ professional fees, medical and dental services, and laboratory and diagnostic tests in private hospitals, clinics, outpatient clinics and home care.{cite("ra9994", "ra10754", "irr9994")}</li>
<li>Hospital, medical, dental and laboratory services carry no VAT for anyone, so the 20% comes off the fee: ₱1,000.00 → <strong>₱800.00</strong>. A doctor’s or dentist’s own fee has VAT only when that professional is VAT-registered; then VAT comes off first: ₱1,120.00 → ₱1,000.00 → <strong>₱800.00</strong>.{cite("nirc109", "rr16", "rr5")}</li>
<li>Hospital bills: the VAT exemption (only where VAT applies) and the 20% come off first, then PhilHealth; the discount is never charged against the PhilHealth benefit. For PhilHealth case rates, the HMO or private insurance comes after PhilHealth.{cite("ph2012", "ph2013", "ao2017full", "ph2024")}</li>
<li>Only services needed to diagnose or treat an illness or injury qualify. No discount for cosmetic surgery, or for executive check-up packages and physical exams without clinical evidence of benefit. Tests need a doctor’s request.{cite("ao2012", "irr9994")}</li>
</ul>
<p class="sc-disc"><strong>An estimate, not legal or tax advice.</strong> This calculator explains the published rules so you know what to expect at the counter or the billing office. The establishment’s computation under BIR rules governs; if the amount differs, ask for the VAT-exempt computation. Seniors can bring complaints to their city or municipal Office of Senior Citizens Affairs (OSCA).{cite("ao2010")} Amounts are rounded to the centavo at each step, as in the BIR examples.</p>
<h2 id="sc-src-h">Sources</h2>
<ol class="sc-src">{srcs}</ol>
</section>
</details>
</div>
</main>
<script>{_js_ui()}</script>
"""
