"""Taglish text for Academy modules (Dec 12 2026, Dr. Rivero: Tagalog narration for the technician modules). Idempotent.

The module pages stay generated in English. For each data/academy-tl/<page-stem>.json this patcher finds every English
block listed there (exact HTML as the generator writes it) and puts a Taglish copy right after it:

    <p data-lang="en">English ...</p><p data-lang="tl" class="lang-hidden">Taglish ...</p>

It also adds an English | Taglish switch under the hero subtitle (ids glb-en / glb-tl, the same ids the guides use, so
the Listen player can drive it) and a tiny script that remembers the choice (localStorage rcm-academy-lang). The Listen
player offers the Tag voices (Blessica, Angelo) once tools/tts/build_tl_audio.py has made the audio and added
<meta name="rcm-listen-tl"> to the page.

JSON: {"blocks": [[english_outer_html, taglish_outer_html], ...]}. A third item "inline" (phase 2, Dec 13 2026: quiz
stems, answer choices and rationales, skills/competency checklists) keeps ONE element and puts both languages inside it:
    <label for="q1a"><span data-lang="en">English</span><span data-lang="tl" class="lang-hidden">Taglish</span></label>
A leading <span class="nc-qn"> (question number, rewritten by tech-course.js) stays outside both spans. An English block that is no longer on the page (the
generator text changed) is reported as stale and left untranslated.

    python3 tools/academy/apply_taglish.py            # apply to every page with a JSON file
    python3 tools/academy/apply_taglish.py --check    # exit 1 if a page would change or a block is stale
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "academy-tl"
ACADEMY = ROOT / "academy"
S0, S1 = "<!-- RCM-TL-SWITCH -->", "<!-- /RCM-TL-SWITCH -->"
SWITCH = S0 + """<div class="rcm-tl-switch" role="group" aria-label="Language of this module">
<button type="button" id="glb-en" class="active" aria-pressed="true">English</button><button type="button" id="glb-tl" aria-pressed="false">Taglish</button>
</div>
<style>
.rcm-tl-switch{display:inline-flex;gap:0;margin:0 0 18px;border:1px solid rgba(31,56,100,.45);border-radius:999px;overflow:hidden}
.rcm-tl-switch button{font:600 13px/1 'Inter',sans-serif;letter-spacing:.02em;padding:9px 16px;min-height:36px;background:transparent;color:#1f3864;border:0;cursor:pointer}
.rcm-tl-switch button.active{background:#1f3864;color:#fff}
.rcm-tl-switch button:focus-visible{outline:3px solid #c2410c;outline-offset:-3px}
html[data-theme="dark"] .rcm-tl-switch{border-color:rgba(232,234,240,.5)}
html[data-theme="dark"] .rcm-tl-switch button{color:#e8eaf0}
html[data-theme="dark"] .rcm-tl-switch button.active{background:#e8eaf0;color:#0f1520}
@media print{.rcm-tl-switch{display:none}}
</style>
<script>
(function(){
  var K="rcm-academy-lang";
  function set(l){
    document.querySelectorAll("[data-lang]").forEach(function(el){el.classList.toggle("lang-hidden",el.getAttribute("data-lang")!==l);});
    ["en","tl"].forEach(function(x){var b=document.getElementById("glb-"+x);if(b){b.classList.toggle("active",x===l);b.setAttribute("aria-pressed",x===l?"true":"false");}});
    document.documentElement.setAttribute("lang",l==="tl"?"fil":"en");
    try{localStorage.setItem(K,l);}catch(e){}
  }
  document.getElementById("glb-en").addEventListener("click",function(){set("en");});
  document.getElementById("glb-tl").addEventListener("click",function(){set("tl");});
  var saved=null;try{saved=localStorage.getItem(K);}catch(e){}
  if(saved==="tl"){set("tl");if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",function(){set("tl");});}
})();
</script>""" + S1


def tag(outer, lang):
    m = re.match(r"<([a-zA-Z0-9]+)", outer)
    if not m:
        raise ValueError("not an element: " + outer[:60])
    head_end = outer.index(">")
    head, rest = outer[:head_end], outer[head_end:]
    if lang == "tl":
        head = re.sub(r'\sid="[^"]*"', "", head)                       # no duplicate ids
        if re.search(r'\sclass="', head):
            head = re.sub(r'\sclass="([^"]*)"', lambda c: ' class="%s lang-hidden"' % c.group(1), head, count=1)
        else:
            head += ' class="lang-hidden"'
    head = head.replace("<" + m.group(1), "<%s data-lang=\"%s\"" % (m.group(1), lang), 1)
    return head + rest


def element_end(text, start):
    """End index of the element starting at text[start] (depth count of its own tag name)."""
    name = re.match(r"<([a-zA-Z0-9]+)", text[start:]).group(1)
    pat = re.compile(r"<(/?)%s\b[^>]*>" % name)
    depth = 0
    for m in pat.finditer(text, start):
        if m.group(0).endswith("/>"):
            continue
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise ValueError("unclosed element")


QN = re.compile(r'^\s*<span class="nc-qn">.*?</span>', re.S)


def split_el(outer):
    """(head, lead, inner, tail) of a single element; lead = a leading nc-qn span."""
    h = outer.index(">") + 1
    t = outer.rindex("</")
    inner = outer[h:t]
    m = QN.match(inner)
    lead = m.group(0) if m else ""
    return outer[:h], lead, inner[len(lead):], outer[t:]


def inline_pair(en, tl):
    h, lead, inner, tail = split_el(en)
    _, _, tinner, _ = split_el(tl)
    return (h + lead + '<span data-lang="en">' + inner + '</span><span data-lang="tl" class="lang-hidden">'
            + tinner + "</span>" + tail)


def apply_inline(text, en, tl):
    new = inline_pair(en, tl)
    if new in text:
        return text, True
    h, lead, inner, tail = split_el(en)
    old_start = h + lead + '<span data-lang="en">' + inner + '</span><span data-lang="tl" class="lang-hidden">'
    i = text.find(old_start)
    if i >= 0:                                                          # earlier Taglish: replace it
        j = text.index(tail, element_end(text, i + len(old_start) - len('<span data-lang="tl" class="lang-hidden">')))
        return text[:i] + new + text[j + len(tail):], True
    if en in text:
        return text.replace(en, new), True
    return text, False


def apply(text, blocks):
    stale = []
    for b in blocks:
        en, tl = b[0], b[1]
        if len(b) > 2 and b[2] == "inline":
            text, ok = apply_inline(text, en, tl)
            if not ok:
                stale.append(en)
            continue
        en_t = tag(en, "en")
        while en_t in text:                                             # remove an earlier copy (the Taglish may have changed)
            i = text.index(en_t) + len(en_t)
            if text.startswith("<", i) and 'data-lang="tl"' in text[i:text.index(">", i)]:
                text = text[:i] + text[element_end(text, i):]
            text = text.replace(en_t, en, 1)
        if en not in text:
            stale.append(en)
            continue
        text = text.replace(en, en_t + tag(tl, "tl"))
    if S0 in text:
        a = text.index(S0)
        if text[a - 1:a] == "\n":
            a -= 1
        text = text[:a] + text[text.index(S1) + len(S1):]
    m = re.search(r'<p data-lang="tl" class="hero-sub[^"]*"[^>]*>.*?</p>', text, re.S)
    if m:
        text = text[:m.end()] + "\n" + SWITCH + text[m.end():]
    return text, stale


def main():
    check = "--check" in sys.argv
    changed = bad = 0
    for js in sorted(DATA.glob("*.json")):
        page = ACADEMY / (js.stem + ".html")
        if not page.exists():
            print(f"{js.name}: page {page.name} not found"); bad += 1; continue
        blocks = json.loads(js.read_text(encoding="utf-8"))["blocks"]
        old = page.read_text(encoding="utf-8")
        new, stale = apply(old, blocks)
        for s in stale:
            print(f"{page.name}: stale block (English changed): {re.sub(r'<[^>]+>', '', s)[:70]!r}"); bad += 1
        if new != old:
            changed += 1
            if not check:
                page.write_text(new, encoding="utf-8")
        print(f"{page.name}: {len(blocks) - len(stale)}/{len(blocks)} Taglish blocks" + (" (updated)" if new != old else ""))
    if check and (changed or bad):
        sys.exit(1)


if __name__ == "__main__":
    main()
