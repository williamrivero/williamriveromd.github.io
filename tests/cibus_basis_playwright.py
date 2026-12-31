"""Cibus (finding 17): label basis, amount, comparison and stale lookups. Fictional products, all network answers mocked.
Run with a static server on :8765."""
import sys, json
from playwright.sync_api import sync_playwright
B="http://localhost:8765/guides/ckd-label-scanner.html"; bad=0
def ck(n,ok,x=""):
    global bad; print(("ok   " if ok else "FAIL ")+n+("" if ok else "  "+str(x)[:300])); bad+=not ok
A,Bc="4801234567890","4809876543212"
def chk(c):
    d=[int(x) for x in c[:12]]; return c[:12]+str((10-(sum(d[0::2])+3*sum(d[1::2]))%10)%10)
A,Bc=chk(A),chk(Bc)
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome"); pg=b.new_page(); held={}
    def net(r):
        u=r.request.url
        if "/api/cibus" in u: return r.fulfill(status=200,content_type="application/json",body='{"found":false}')
        if "openfoodfacts" in u and "/product/" in u:
            code=A if A in u else Bc
            body=json.dumps({"status":1,"product":{"product_name":"Fictional "+("A" if code==A else "B"),"serving_size":"30 g","serving_quantity":30,"nutriments":{"energy-kcal_serving":100,"proteins_serving":2,"sodium_serving":0.111 if code==A else 0.222}}})
            if code==A and not held.get("done"): held["r"]=r; held["b"]=body; return
            return r.fulfill(status=200,content_type="application/json",headers={"access-control-allow-origin":"*"},body=body)
        return r.continue_() if "localhost" in u else r.abort()
    pg.route("**/*",net)
    pg.add_init_script("localStorage.setItem('rcm-label-checks',JSON.stringify({order:['barcode','ing','nf'],off:{},lookup:'yes'}))")
    pg.goto(B,wait_until="load"); pg.wait_for_selector("#cnl-basis",state="attached")
    pg.select_option("#cnl-prof select","g3a"); pg.evaluate("()=>{const b=[...document.querySelectorAll('#cnl-prof button')].find(x=>/use|confirm|save|yes/i.test(x.textContent));b&&b.click()}")
    def read(t): pg.evaluate("t=>{document.getElementById('cnl-text').value=t;document.getElementById('cnl-reparse').click()}",t)
    def f(i): return pg.evaluate("i=>document.getElementById(i).value",i)
    out=lambda: pg.evaluate("()=>document.getElementById('cnl-out').innerText")
    read("Nutrition Information\nServing size 250 mL\nper 100 mL\nEnergy 20 kcal\nSodium 480 mg")
    ck("per 100 mL with a 250 mL serving",f("cnl-basis")=="100g" and f("cnl-sg")=="250" and f("cnl-amt")=="250" and f("cnl-amtu")=="g",[f("cnl-basis"),f("cnl-amt")])
    ck("page shows 1,200 mg sodium","1,200" in out(),out())
    read("Nutrition Information\nper 100 mL\nEnergy 20 kcal\nSodium 480 mg")
    ck("no serving size: verdict withheld",f("cnl-amt")=="" and "Enter the serving size" in out() and "480" not in out(),out())
    pg.fill("#cnl-sg","250"); pg.select_option("#cnl-amtu","serving"); ck("serving size typed: 1,200 mg","1,200" in out(),out())
    read("Serving size 30 g\nPer serving  Per 100 g\nEnergy 120 kcal 400 kcal\nSodium 144 mg 480 mg")
    ck("two columns: asks, no verdict",f("cnl-basis")=="" and "Choose what the label values are for" in out() and not pg.query_selector("#cnl-out .cn-verdict"),out())
    pg.select_option("#cnl-basis","serving"); ck("after choosing: judged","144" in out() and pg.query_selector("#cnl-out .cn-verdict") is not None,out())
    # late answer for A after B
    pg.click("#cnl-clear"); look=lambda c: pg.evaluate("c=>{document.getElementById('cnb-code').value=c;document.getElementById('cnb-form').requestSubmit()}",c)
    look(A); pg.wait_for_timeout(400); ck("A is held","r" in held); look(Bc); pg.wait_for_function("()=>/Fictional B/.test(document.getElementById('cnb-out').innerText)")
    held["done"]=1; held["r"].fulfill(status=200,content_type="application/json",headers={"access-control-allow-origin":"*"},body=held["b"]); pg.wait_for_timeout(500)
    ck("late answer for A is ignored","Fictional B" in pg.inner_text("#cnb-out") and f("cnl-sodium")=="222",[pg.inner_text("#cnb-out")[:80],f("cnl-sodium")])
    # comparison with the pack: a PDF text layer stands in for a photo
    from io import BytesIO
    def pdf(lines):
        from reportlab.pdfgen import canvas
        o=BytesIO(); c=canvas.Canvas(o)
        for k,l in enumerate(lines): c.drawString(50,780-20*k,l)
        c.save(); return o.getvalue()
    def pack(lines):
        pg.set_input_files("#cnl-file",files=[{"name":"l.pdf","mimeType":"application/pdf","buffer":pdf(lines)}]); pg.wait_for_function("()=>/pack/i.test(document.getElementById('cnl-msg').innerText)&&/PDF|could not/i.test(document.getElementById('cnl-msg').innerText)",timeout=15000); return pg.inner_text("#cnl-msg")
    t=pack(["Nutrition Information","Serving size 30 g","Per serving","Total Fat 5 g","Total Carbohydrate 20 g","Potassium 90 mg"])
    ck("nothing in common is not a match","nothing could be compared" in t and "agrees" not in t,t)
    pg.click("#cnl-clear"); look(Bc); pg.wait_for_function("()=>document.getElementById('cnl-sodium').value==='222'")
    t=pack(["Nutrition Information","Serving size 30 g","Per serving","Sodium 222 mg","Total Fat 5 g","Total Carbohydrate 20 g"])
    ck("agreement names what was compared","agrees with the database on sodium" in t and "could not be compared" in t,t)
    b.close()
sys.exit(bad)
