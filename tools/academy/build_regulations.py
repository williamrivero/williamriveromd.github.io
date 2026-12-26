#!/usr/bin/env python3
"""Academy reference page: Philippine circulars and laws for dialysis units (Dr. Rivero, Dec 26 2026). Idempotent.

Writes academy/dialysis-regulations.html from data/dialysis-regulations.json, on the same shell as the group pages
(build_groups.page). Edit the JSON, never the page. When a rule is replaced, set "status": "superseded" and add the new
one; move "checked" only after opening the links again.

    python3 tools/academy/build_regulations.py [--check]
"""
import datetime
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_groups as bg

ROOT = bg.ROOT
SRC = json.loads((ROOT / "data/dialysis-regulations.json").read_text(encoding="utf-8"))
SECTIONS = SRC["sections"]
ITEMS = [i for s in SECTIONS for i in s["items"]]
LIVE = [i for i in ITEMS if not i.get("status")]
ROLES = [("h", "Clinical head", "Clinical head or head nephrologist"), ("m", "Unit manager", "Unit manager"), ("o", "Owner", "Clinic owner")]
D = datetime.date.fromisoformat(SRC["checked"])
CHECKED = f"{D:%B} {D.day}, {D.year}"
NOTES = {
    "nocopy": "No official copy found online. Ask the regional DOH office for one.",
    "maint": f"The Supreme Court E-Library was down for maintenance on {CHECKED}. Try the link later.",
    "blocked": "This office&rsquo;s website turns away automated checks, so the link was confirmed only from the office&rsquo;s own listing or a search result.",
}
STATUS = {"superseded": "Replaced", "history": "Past emergency"}

PAGE = {
    "slug": "dialysis-regulations", "label": "Rules and laws", "h1": "Dialysis Rules <em>and Laws</em>",
    "title": "Philippine Dialysis Clinic Rules and Laws: Reference Index",
    "hero": "dialysis-clinical-head-02-licensing-and-inspection-vignette-hero",
    "alt": "A nephrologist and a unit manager checking the floor plan of a dialysis unit.",
    "sub": "The circulars, guidelines, and laws a Philippine dialysis unit answers to, with links to the documents and a note on what each one asks of you.",
    "audience": "Clinical heads, head nephrologists, unit managers, and clinic owners",
    "desc": "A linked index of the DOH, PhilHealth, PSN, BFP, DENR, DOLE, BIR, FDA, and privacy rules that apply to dialysis clinics in the Philippines, sorted by role and office.",
    "kw": "DOH AO 2012-0001 dialysis, PhilHealth hemodialysis circular 2024-0023, dialysis clinic license Philippines, PSN hemodialysis guidelines, dialysis clinic requirements, BFP DENR DOLE BIR clinic requirements",
}

CSS = """<style id="regs-css">
.rg-pick{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px;margin-top:18px}
.rg-pick h3{margin:0 0 8px;padding-bottom:8px;border-bottom:2px solid var(--teal);font-size:18px}
.rg-pick ul{list-style:none;margin:0;padding:0}.rg-pick li{padding:7px 0;border-bottom:1px solid var(--border);font-size:15px;line-height:1.45;color:var(--text-mid)}
.rg-pick li a{font-weight:700;margin-right:4px}
.rg-tools{display:flex;flex-wrap:wrap;gap:12px;align-items:end;margin:18px 0 6px}
.rg-roles{display:flex;flex-wrap:wrap;gap:6px;border:0;margin:0;padding:0;min-width:0}
.rg-tools legend,.rg-tools label{font:600 14px/1.4 Inter,system-ui,sans-serif;color:var(--text-mid);padding:0;margin:0 0 5px;display:block}
.rg-roles button,.rg-tools input,.rg-tools select{min-height:44px;font:500 15px/1.3 Inter,system-ui,sans-serif;color:var(--text);background:var(--white);border:1px solid var(--border);border-radius:10px;padding:0 14px}
.rg-tools input{width:100%}.rg-tools .rg-find{flex:1 1 220px}.rg-roles button{cursor:pointer}
.rg-roles button[aria-pressed=true]{background:#0b5f5a;border-color:#0b5f5a;color:#fff;font-weight:700}
.rg-tools :focus-visible,.rg-old summary:focus-visible{outline:3px solid var(--teal);outline-offset:2px}
.rg-count{font-size:14.5px;color:var(--text-mid);margin:8px 0 0}
.section .rg-sub{margin:0 0 6px}.rg-home{font-size:15px;margin:0 0 10px}
.rg-list{list-style:none;margin:0;padding:0;border-top:1px solid var(--border)}
.rg-item{display:grid;grid-template-columns:150px minmax(0,1fr);gap:4px 22px;padding:16px 0;border-bottom:1px solid var(--border);scroll-margin-top:130px}
.section .rg-list{margin:0!important;padding:0!important}.section .rg-item :is(.rg-t,.rg-note){text-align:left!important}
.section .rg-list .rg-item{margin:0;padding-left:0;padding-right:0}.section .rg-list .rg-item::before{display:none}
.section .rg-list .rg-item:target{box-shadow:inset 4px 0 0 var(--teal);padding-left:14px}
.rg-no{font:700 15.5px/1.4 Inter,system-ui,sans-serif;color:var(--text)}
.rg-no small{display:block;font-weight:500;font-size:13.5px;color:var(--text-muted);margin-top:2px}
.rg-t{font:700 16.5px/1.4 Inter,system-ui,sans-serif;color:var(--text);margin:0 0 4px}
.section .rg-item p{margin:0 0 5px;font-size:15.5px;line-height:1.6}
.section .rg-item .rg-also{font-size:14.5px}.section .rg-item .rg-also a{display:inline-block;padding:3px 0;margin-right:16px}
.section .rg-item .rg-note{font-size:14px;color:var(--text-mid);border-left:3px solid #c98a1b;padding-left:10px}
.section .rg-item .rg-who{font-size:13.5px;color:var(--text-muted);margin:0}
.rg-old{margin-top:6px}.rg-old summary{cursor:pointer;padding:12px 0;font:600 15px/1.4 Inter,system-ui,sans-serif;color:var(--text)}
.rg-item[hidden],.rg-sec[hidden]{display:none}
.rg-none{padding:18px 0;font-size:16px}
.rg-cal td:first-child{width:24%;font-weight:700}.rg-cal td:last-child{width:22%}
@media (max-width:760px){.rg-pick{grid-template-columns:1fr;gap:22px}.rg-item{grid-template-columns:1fr}.rg-no small{display:inline;margin-left:8px}.rg-tools .rg-find,.rg-tools .rg-office,.rg-tools select{width:100%;flex-basis:100%}.rg-pick li a,.rg-also a{padding:4px 0}.rg-cal td{width:auto!important}}
@media print{.rg-tools,.rg-count{display:none!important}.rg-item{break-inside:avoid}}
</style>"""

JS = """<script>
(function(){
  var root=document.getElementById('index');if(!root)return;
  var tools=root.querySelector('.rg-tools'),btns=[].slice.call(root.querySelectorAll('.rg-roles button')),
      q=document.getElementById('rg-q'),of=document.getElementById('rg-office'),out=document.getElementById('rg-count'),
      none=document.getElementById('rg-none'),secs=[].slice.call(document.querySelectorAll('.rg-sec')),role='';
  tools.hidden=false;
  function run(){
    var words=q.value.toLowerCase().trim().split(/\\s+/).filter(Boolean),n=0,past=0;
    secs.forEach(function(s){
      var hit=0,old=0;
      [].forEach.call(s.querySelectorAll('.rg-item'),function(i){
        var t=i._t||(i._t=(i.textContent+' '+s.getAttribute('data-name')).toLowerCase());
        var ok=(!of.value||of.value===s.id)&&(!role||i.getAttribute('data-r').indexOf(role)>-1)&&words.every(function(w){return t.indexOf(w)>-1});
        i.hidden=!ok;if(ok){hit++;if(i.closest('.rg-old'))old++}
      });
      s.hidden=!hit;n+=hit;past+=old;
      var d=s.querySelector('.rg-old');if(d){d.hidden=!old;if(words.length&&old)d.open=true}
    });
    none.hidden=n>0;out.textContent=n+(n===1?' document':' documents')+' shown'+(past?', including '+past+' older':'');
  }
  btns.forEach(function(b){b.addEventListener('click',function(){role=b.getAttribute('data-role');btns.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});run()})});
  q.addEventListener('input',run);of.addEventListener('change',run);
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href^="#rule-"]');if(!a)return;
    var t=document.getElementById(a.getAttribute('href').slice(1));
    if(t&&(t.hidden||t.closest('[hidden]'))){q.value='';of.value='';btns[0].click()}
  });
  run();
})();
</script>"""


def anchor(i):
    return "rule-" + re.sub(r"[^a-z0-9]+", "-", i["no"].lower()).strip("-")


def link(url, text):
    return f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{text}</a>'


def item(i):
    old = STATUS.get(i.get("status"))
    title = link(i["url"], i["title"]) if i["url"] else i["title"]
    who = ", ".join(n.lower() for k, n, _ in ROLES if k in i["roles"])
    rows = [f'<p class="rg-t">{title}</p>', f'<p>{i["what"]}</p>']
    if i.get("also"):
        rows.append('<p class="rg-also">' + " ".join(link(u, t) for t, u in i["also"]) + "</p>")
    if i.get("note"):
        rows.append(f'<p class="rg-note">{NOTES[i["note"]]}</p>')
    rows.append(f'<p class="rg-who">For: {who}</p>')
    date = " &middot; ".join(x for x in (old, i["date"]) if x)
    return (f'<li class="rg-item" id="{anchor(i)}" data-r="{i["roles"]}"><div class="rg-no">{i["no"]}' + (f"<small>{date}</small>" if date else "")
            + "</div><div>" + "".join(rows) + "</div></li>")


def section(s):
    live, old = [i for i in s["items"] if not i.get("status")], [i for i in s["items"] if i.get("status")]
    out = [f'<section class="section rg-sec" id="{s["id"]}" data-name="{html.escape(s["name"])}">', f'  <h2>{s["name"]}</h2>', f'  <p class="rg-sub">{s["sub"]}</p>',
           f'  <p class="rg-home">Look for newer issuances: {link(s["home"][1], s["home"][0])}</p>', *([f'  <p class="rg-home">{link(s["search"][1], s["search"][0])} {s["search"][2]}</p>'] if s.get("search") else []), '  <ul class="rg-list">', *map(item, live), "  </ul>"]
    if old:
        out += [f'  <details class="rg-old"><summary>Replaced or past rules ({len(old)})</summary><ul class="rg-list">', *map(item, old), "</ul></details>"]
    return "\n".join(out + ["</section>"])


def body(_):
    start = "\n".join(f'<div><h3>{full}</h3><ul>' + "".join(f'<li><a href="#{anchor(i)}">{i["no"]}</a> {i["title"]}</li>' for i in LIVE if k in i.get("first", "")) + "</ul></div>" for k, _, full in ROLES)
    by_no = {i["no"]: i for i in ITEMS}
    cal = [[a, b, f'<a href="#{anchor(by_no[c])}">{c}</a>'] for a, b, c in SRC["calendar"]]
    offices = "".join(f'<option value="{s["id"]}">{s["name"]}</option>' for s in SECTIONS)
    roles = '<button type="button" data-role="" aria-pressed="true">Everyone</button>' + "".join(f'<button type="button" data-role="{k}" aria-pressed="false">{n}</button>' for k, n, _ in ROLES)
    return f"""{CSS}
<section class="section" id="start">
  <h2>Start with these</h2>
  <p>If you have one afternoon, read the list for your job. The full index follows.</p>
  <div class="rg-pick">
{start}
  </div>
</section>

<section class="section" id="calendar">
  <h2>What comes due, and when</h2>
  <p>Recurring duties named in the documents below. Your license, your accreditation letter, or your city may set a tighter date.</p>
{bg.table(["When", "What", "Rule"], cal).replace("ag-table", "ag-table rg-cal", 1)}
</section>

<section class="section" id="index">
  <h2>The full index</h2>
  <p>{len(LIVE)} current documents from {len(SECTIONS)} groups of offices, and {len(ITEMS) - len(LIVE)} older ones kept for reference. Last checked {CHECKED}.</p>
  <div class="rg-tools" hidden>
    <fieldset class="rg-roles"><legend>Show what applies to</legend>{roles}</fieldset>
    <div class="rg-office"><label for="rg-office">Office</label><select id="rg-office"><option value="">All offices</option>{offices}</select></div>
    <div class="rg-find"><label for="rg-q">Find a number or word</label><input id="rg-q" type="search" placeholder="Try water, waste, or 2012-0001" autocomplete="off"></div>
  </div>
  <p class="rg-count" id="rg-count" role="status"></p>
  <p class="rg-none" id="rg-none" hidden>No document matches. Try a shorter word, or choose Everyone and All offices.</p>
</section>

{chr(10).join(map(section, SECTIONS))}

<section class="section" id="limits">
  <h2>How to use this index</h2>
  <p>The notes are short summaries for finding the right document. Read the document itself before you act on it, and ask the issuing office when a rule is unclear. Fees, forms, and local permits change by city and by year. For contracts, taxes, and labor disputes, consult a lawyer or an accountant.</p>
  <p>When the DOH license and a PSN guideline differ, the license rule is the floor. Meet the stricter of the two.</p>
</section>
{JS}"""


def build(old):
    keep, bg.body = bg.body, body
    try:
        s = bg.page({**PAGE, "tracks": []}, (bg.ACADEMY / f"{bg.SHELL}.html").read_text(encoding="utf-8"), old)
    finally:
        bg.body = keep
    pills = [("start", "Start with these"), ("calendar", "What comes due"), ("index", "Full index")] + [(x["id"], {"philhealth": "PhilHealth", "psn": "PSN", "doh": "DOH", "bfp": "Fire", "denr": "Environment", "dole": "Labor", "bir": "Tax", "npc": "Privacy", "fda": "FDA", "prc": "Professions", "health-laws": "Patient rights", "local": "Local permits"}[x["id"]]) for x in SECTIONS]
    s = bg.sub1(r'<div class="nav-pills">.*?</div>', '<div class="nav-pills">\n' + "\n".join(f'<a class="nav-pill" href="#{i}">{t}</a>' for i, t in pills) + "\n</div>", s)
    return s.replace('<span class="nc-chip">0 tracks</span>', f'<span class="nc-chip">{len(LIVE)} documents</span>', 1)


def main():
    path = bg.ACADEMY / f'{PAGE["slug"]}.html'
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    ids = [anchor(i) for i in ITEMS]
    assert len(ids) == len(set(ids)), "duplicate document numbers"
    new, check = build(old), "--check" in sys.argv
    if new != old and not check:
        path.write_text(new, encoding="utf-8")
    print("Dialysis regulations page:", "current" if new == old else ("stale" if check else "written"), f"({len(LIVE)} current, {len(ITEMS) - len(LIVE)} older)")
    return 1 if check and new != old else 0


if __name__ == "__main__":
    sys.exit(main())
