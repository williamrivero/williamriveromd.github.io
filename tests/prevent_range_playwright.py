"""PREVENT range (finding 14): no estimate, band or LDL goal prefill outside eGFR 15 to 140 or on dialysis. Fictional inputs.
Run with a static server on :8765."""
import sys
from playwright.sync_api import sync_playwright
B="http://localhost:8765/guides/"; bad=0
def ck(n,ok):
    global bad; print(("ok   " if ok else "FAIL ")+n); bad+=not ok
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome"); pg=b.new_page()
    pg.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort())
    pg.goto(B+"calc-prevent-cvd.html",wait_until="domcontentloaded")
    def calc(e,d,dm="0"):
        return pg.evaluate("""([e,d,dm])=>{const v={'p-age':55,'p-sex':'M','p-tc':220,'p-hdl':45,'p-sbp':140,'p-egfr':e,'p-dial':d,'p-bpmed':'1','p-dm':dm,'p-smoke':'0','p-statin':'0','p-bmi':27};
          for(const k in v)document.getElementById(k).value=v[k];calcPREVENT();const r=document.getElementById('prevent-result');return r.style.display==='none'?'':r.innerText}""",[e,d,dm])
    for e,d,ok in [(10,"0",0),(14,"0",0),(14.9,"0",0),(15,"0",1),(140,"0",1),(141,"0",0),(60,"1",0),(75,"0",1)]:
        t=calc(e,d); ck(f"PREVENT eGFR {e} dialysis {d}",("%" in t and "risk band" in t and "No PREVENT" not in t) if ok else ("No PREVENT score" in t and "%" not in t))
    ck("dialysis unanswered: nothing shown",calc(75,"")=="")
    ck("diabetes reason kept separately",("Diabetes at ages 40 to 75" in calc(10,"0","1")))
    pg.goto(B+"dyslipidemia-management-tool.html",wait_until="domcontentloaded")
    def risk(e,hd,dm=0,ldl=145):
        return pg.evaluate("""([e,hd,dm,ldl])=>{const v={'r-age':55,'r-sex':'male','r-tc':220,'r-hdl':45,'r-ldl':ldl,'r-sbp':140,'r-egfr':e};for(const k in v)document.getElementById(k).value=v[k];
          document.getElementById('r-hd').checked=!!hd;document.getElementById('r-dm').checked=!!dm;calcRisk({preventDefault(){}});const r=document.getElementById('risk-result');return [r.textContent,r.querySelector('button').getAttribute('onclick')]}""",[e,hd,dm,ldl])
    def ldl():
        return pg.evaluate("""()=>{document.querySelector('#risk-result button').click();calcLDL({preventDefault(){}});return [document.getElementById('l-risk-cat').value,document.getElementById('ldl-result').textContent.replace(/\\s+/g,' ')]}""")
    ck("sex value", pg.evaluate("[...document.getElementById('r-sex').options].map(o=>o.value).includes('male')"))
    for e,hd,ok in [(10,0,0),(14,0,0),(15,0,1),(140,0,1),(141,0,0),(60,1,0)]:
        t,o=risk(e,hd); c,l=ldl()
        ck(f"Dyslipidemia eGFR {e} HD {hd}",("ASCVD risk (PREVENT" in t and "'none'" not in o) if ok else ("No PREVENT Score" in t and "'none'" in o and "10-year ASCVD risk" not in t and c=="none" and "Goal: <" not in l))
        if not ok: print("     ",l[:170])
    t,o=risk(10,0,1); ck("diabetes and CKD named as independent reasons","diabetes at ages 40 to 75" in t and "CKD stage 3" in t)
    t,o=risk(141,0,0,200); ck("LDL 190 or higher acts without a score","190 mg/dL or higher" in t)
    b.close()
sys.exit(bad)
