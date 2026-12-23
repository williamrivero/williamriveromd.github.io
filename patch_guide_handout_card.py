#!/usr/bin/env python3
"""Offer a guide's own printable handout inside the guide, right after its opening paragraph.

The "Keep going" block (assets/nav-aids.js) also lists the handout, but only at the very end of the page and only
with JavaScript. This card is static HTML near the top, for guides whose reader needs the paper itself: a plan to
fill in, a checklist, worksheets, an application log.

    python3 patch_guide_handout_card.py            # add or refresh the cards
    python3 patch_guide_handout_card.py --check    # exit 1 if a page is stale

To add a guide: one CARDS row. "before" is the HTML the card goes in front of, searched from "section" onward.
English and Tagalog readers get their own version of the handout; Cebuano and Kapampangan readers are offered both.
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))

CARE = {
    "slug": "my-kidney-care-plan", "pages": 6,
    "en": ("My Kidney Care Plan", "Bring this to your visit. Fill it in with your doctor or nurse: your CKD stage, targets, medicine changes, tests, and next appointment."),
    "tl": ("Ang Kidney Care Plan Ko", "Dalhin ito sa inyong visit. Sagutan kasama ang doktor o nurse: CKD stage, mga target, pagbabago sa gamot, mga test, at susunod na appointment."),
}
TRAVEL = {
    "slug": "travel-transient-dialysis-checklist", "pages": 6,
    "en": ("Travel and Transient Dialysis Checklist", "Fill this in as you plan: timeline, documents, hepatitis tests, medicines, and the details of the unit that will receive you."),
    "tl": ("Checklist sa Pagbiyahe at Transient Dialysis", "Sagutan ito habang nagpaplano: timeline, mga dokumento, hepatitis tests, mga gamot, at detalye ng dialysis unit na tatanggap sa inyo."),
}
WORKSHEETS = {
    "slug": "caregiver-worksheets", "pages": 6,
    "en": ("Caregiver Worksheets", "Share the work at home: a weekly care calendar, a who-does-what list, a handover sheet for a reliever, and a self-check for you."),
    "tl": ("Caregiver Worksheets", "Para mahati ang trabaho sa bahay: lingguhang care calendar, listahan kung sino ang gagawa ng ano, handover sheet para sa kapalit, at self-check para sa iyo."),
}
MONEY = {
    "slug": "financial-help-kidney-care", "pages": 10,
    "en": ("Where Can I Get Financial Help for Kidney Care?", "Take this with you when you apply: where to ask first, the documents to prepare, a request letter, and an application log."),
    "tl": ("Saan Ako Makakakuha ng Tulong Pinansyal para sa Kidney Care?", "Dalhin ito kapag mag-a-apply: kung saan unang lalapit, mga dokumentong ihahanda, request letter, at application log."),
}
DONATION = {
    "slug": "kidney-donation-philippines", "pages": 8,
    "en": ("Kidney Donation in the Philippines: Living and Deceased Donors", "Read this with your family: who may donate, the donor tests, the risks in numbers, how to pledge, and a decision checklist."),
    "tl": ("Kidney Donation sa Pilipinas: Living at Deceased Donors", "Basahin ito kasama ang pamilya: sino ang puwedeng mag-donate, mga test sa donor, mga risk ayon sa numero, paano mag-pledge, at decision checklist."),
}

# (page, language shown first, section, before, card)
CARDS = [
    ("guides/first-nephrology-visit-guide.html", "en", 'id="why-nephrology"', '<div class="feature-card"', CARE),
    ("guides/travel-dialysis-ckd.html", "en", 'id="planning"', '<div class="illus-wrap', TRAVEL),
    ("guides/caregiver-guide-ckd.html", "en", 'id="reality"', '<div class="stat-grid"', WORKSHEETS),
    ("guides/ckd-financial-stress.html", "en", 'id="burden"', '<figure', MONEY),
    # The organ and kidney tabs are never on screen together, so each has the card.
    ("guides/organ-donation-philippines.html", "en", 'id="crisis"', '<div class="stat-grid"', DONATION),
    ("guides/organ-donation-philippines.html", "en", 'id="kidney"', '<div class="mode-toggle-bar"', DONATION),
    ("tl/organ-donation-philippines.html", "tl", 'id="crisis"', '<div class="stat-grid"', DONATION),
]

START, END = "<!-- HANDOUT-CARD:START -->", "<!-- HANDOUT-CARD:END -->"
BLOCK_RE = re.compile(re.escape(START) + r".*?" + re.escape(END) + r"\n", re.S)
CSS = """<style>
.rcm-ho{display:flex;gap:18px;align-items:center;margin:24px 0;padding:16px 18px;border:1px solid var(--border,#e2e6eb);border-radius:14px;background:var(--white,#fff)}
.rcm-ho-img{flex:0 0 84px;width:84px;height:auto;border-radius:6px;border:1px solid var(--border,#e2e6eb);display:block;margin:0}
.rcm-ho-txt{min-width:0}
.rcm-ho p{margin:0;text-align:left;line-height:1.5}
.rcm-ho .rcm-ho-k{font-size:13px;font-weight:700;color:var(--teal,#1a6b72)}
.rcm-ho .rcm-ho-t{font-size:18px;font-weight:700;line-height:1.3;color:var(--text,#1e2a38);margin:2px 0 4px}
.rcm-ho .rcm-ho-d{font-size:15px;color:var(--text-mid,#2c3a4a)}
.rcm-ho-b{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.rcm-ho-b a{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:10px;border:1px solid var(--teal,#1a6b72);color:var(--teal,#1a6b72);font-size:15px;font-weight:700;text-decoration:none}
.rcm-ho-b a.rcm-ho-main{background:#1a6b72;border-color:#1a6b72;color:#fff}
html[data-shade=epaper] .rcm-ho-b a{background:#fff;border-color:#000;color:#000}
html[data-shade=epaper] .rcm-ho-b a.rcm-ho-main{background:#000;color:#fff}
@media(max-width:480px){.rcm-ho{align-items:flex-start;gap:14px;padding:14px}.rcm-ho-img{flex-basis:64px;width:64px}}
@media print{.rcm-ho-b{display:none}}
</style>
"""


def card(c, first, css):
    page, pdf = "/handouts/" + c["slug"], "/downloads/rcm-" + c["slug"]
    tag = {"en": "en", "tl": "tl", "ceb": "ceb", "kap": "pam"}

    def lang(code, body, el="div"):
        return '<%s lang="%s" data-lang="%s"%s>%s</%s>' % (el, tag[code], code, "" if code == first else ' class="lang-hidden"', body, el)

    def text(kick, title, desc, btns):
        return ('<p class="rcm-ho-k">%s</p><p class="rcm-ho-t">%s</p>' % (kick, html.escape(title))
                + ('<p class="rcm-ho-d">%s</p>' % html.escape(desc) if desc else "")
                + '<div class="rcm-ho-b">%s</div>' % btns)

    def main(href, label):
        return '<a class="rcm-ho-main" href="%s">%s</a>' % (href, label)

    en, tl = c["en"], c["tl"]
    save = '<a href="%s.pdf" target="_blank" rel="noopener">%s</a>'
    both = main(page, "English") + main(page + "-tl", "Tagalog")
    out = [
        lang("en", text("Printable handout", *en, main(page, "Open handout") + save % (pdf, "PDF, %d pages" % c["pages"]))),
        lang("tl", text("Handout na puwedeng i-print", *tl, main(page + "-tl", "Buksan ang handout") + save % (pdf + "-tl", "PDF, %d pahina" % c["pages"]))),
        lang("ceb", text("Handout nga ma-print", en[0], "", both)),
        lang("kap", text("Handout a malyaring i-print", en[0], "", both)),
    ]
    img = "/images/downloads/rcm-%s%s.webp" % (c["slug"], "-tl" if first == "tl" else "")
    return (START + "\n" + (CSS if css else "")
            + '<aside class="rcm-ho"><img class="rcm-ho-img no-lightbox" src="%s" alt="" width="%d" height="%d" loading="lazy" decoding="async">\n<div class="rcm-ho-txt">\n' % ((img,) + SIZE)
            + "\n".join(out) + "\n</div></aside>\n" + END + "\n")


SIZE = (84, 119)


def build(text, rows):
    text = BLOCK_RE.sub("", text)
    for n, (_, first, section, before, c) in enumerate(rows):
        at = text.index(before, text.index(section))
        text = text[:at] + card(c, first, n == 0) + text[at:]
    return text


def main():
    check, stale = "--check" in sys.argv, []
    for page in dict.fromkeys(r[0] for r in CARDS):
        path = os.path.join(ROOT, page)
        with open(path, encoding="utf-8", newline="") as f:
            old = f.read()
        new = build(old, [r for r in CARDS if r[0] == page])
        if new != old:
            stale.append(page)
            if not check:
                with open(path, "w", encoding="utf-8", newline="") as f:
                    f.write(new)
    print(("stale: " if check else "updated: ") + (", ".join(stale) or "none"))
    return 1 if check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
