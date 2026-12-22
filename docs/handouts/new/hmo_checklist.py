#!/usr/bin/env python3
"""Build downloads/rcm-hmo-ckd-questions-checklist.pdf, the "Download PDF" button of guides/hmo-ckd-coverage (Dec 22 2026).

The 11 questions are read from the guide itself (English with the Tagalog under it), so the two cannot drift apart.

    python3 docs/handouts/new/hmo_checklist.py
"""
import html
import re
from pathlib import Path

import segno
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "downloads" / "rcm-hmo-ckd-questions-checklist.pdf"
GUIDE = "https://renalcarematters.com/guides/hmo-ckd-coverage"


def questions():
    g = (ROOT / "guides" / "hmo-ckd-coverage.html").read_text(encoding="utf-8")
    out = []
    for item in re.findall(r'<div class="q-item">(.*?)</label></div>', g, re.S):
        out.append(tuple(re.search(rf'data-lang="{k}">(.*?)</span>', item, re.S).group(1).strip() for k in ("en", "tl")))
    assert len(out) == 11, f"expected 11 questions in the guide, found {len(out)}"
    return out


CSS = """
@page{size:A4;margin:13mm 14mm 17mm;@bottom-left{content:"For education only. Not legal, insurance or medical advice.";font:7.5pt Inter,sans-serif;color:#475569}
@bottom-right{content:"renalcarematters.com · Page " counter(page) " of " counter(pages);font:7.5pt Inter,sans-serif;color:#475569}}
body{font:9.6pt/1.38 Inter,'Segoe UI',Arial,sans-serif;color:#0f1e2e;margin:0}
.hd{display:flex;justify-content:space-between;align-items:center;border-bottom:1.4pt solid #0c2452;padding-bottom:3mm}
.hd img.logo{height:11mm}.hd span{font-size:8.5pt;color:#475569}
h1{font-size:19pt;line-height:1.15;color:#0c2452;margin:5mm 0 1.5mm}
.tl{color:#1a6b72}.lead{margin:0 0 4mm;color:#334155}
.f{display:flex;flex-wrap:wrap;gap:3mm 6mm;margin:0 0 4mm}.f label{flex:1 1 75mm;font-size:8.6pt;font-weight:600}
input[type=text]{display:block;width:100%;height:6mm;box-sizing:border-box;border:0;border-bottom:.7pt solid #64748b;background:#f8fafc;font-size:9pt}
.q{display:flex;gap:3mm;border:.7pt solid #cbd5e1;border-radius:2mm;padding:2.6mm 3mm;margin:0 0 2.6mm;break-inside:avoid}
.n{flex:0 0 7mm;font-weight:700;font-size:12pt;color:#1a6b72}.q>div:last-child{flex:1}.q b{font-weight:600}
.q p{margin:0 0 .6mm}.q .tl{font-size:8.9pt}.a{font-size:7.8pt;color:#475569;margin-top:1.4mm}
.end{display:flex;gap:5mm;align-items:center;background:#eef6f6;border-radius:2mm;padding:3.5mm;break-inside:avoid;margin-top:4mm}
.end img{width:23mm;height:23mm}.end p{margin:0 0 1mm}
"""


def build():
    qs = "".join(f'<div class="q"><div class="n">{i}</div><div><p><b>{en}</b></p><p class="tl" lang="tl">{tl}</p>'
                 f'<div class="a">Written answer / Nakasulat na sagot<input type="text" name="answer_{i}"></div></div></div>'
                 for i, (en, tl) in enumerate(questions(), 1))
    fields = "".join(f'<label>{t}<input type="text" name="{n}"></label>' for t, n in (
        ("HMO and plan name", "plan"), ("Agent or representative", "agent"), ("Contact number or email", "contact"), ("Date asked", "date")))
    qr = segno.make(GUIDE, error="m").png_data_uri(scale=8, border=1)
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>11 Questions to Ask Your HMO Before Signing</title>
<meta name="author" content="renalcarematters.com"><meta name="description" content="Printable checklist: 11 questions about kidney disease coverage to ask an HMO in writing before signing.">
<style>{CSS}</style></head><body>
<div class="hd"><img class="logo" src="brand/care-loop-v2/master/rcm-horizontal-color.svg" alt="Renal Care Matters"><span>HMO checklist for kidney patients</span></div>
<h1>11 Questions to Ask Your HMO Before Signing<br><span class="tl" lang="tl" style="font-size:12.5pt">11 Tanong na Itanong sa Inyong HMO Bago Pumirma</span></h1>
<p class="lead">Ask these in writing and get the answers in writing. <span class="tl" lang="tl">Itanong nang nakasulat, at hingin ang sagot nang nakasulat.</span></p>
<div class="f">{fields}</div>{qs}
<div class="end"><img src="{qr}" alt="QR code to the HMO coverage guide"><div><p><b>Read the full guide: HMO coverage for CKD in the Philippines</b></p>
<p>{html.escape(GUIDE.replace("https://", ""))}</p><p>Keep this page with your signed contract and the HMO's written replies.</p></div></div>
</body></html>"""
    HTML(string=doc, base_url=str(ROOT) + "/").write_pdf(str(OUT), pdf_forms=True)
    print(OUT.relative_to(ROOT), OUT.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    build()
