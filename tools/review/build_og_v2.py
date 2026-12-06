"""Compose the generated feedback artwork with exact canonical branding."""
from pathlib import Path
import base64,re
ROOT=Path(__file__).resolve().parents[2]
logo=(ROOT/'brand/care-loop-v2/master/rcm-horizontal-reverse.svg').read_text()
logo=re.sub(r'<\?xml[^>]*>','',logo)
logo=logo.replace('<svg ', '<svg x="64" y="48" width="300" height="65" ',1)
art=base64.b64encode((ROOT/'images/og/review-feedback-art.png').read_bytes()).decode()
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><defs><linearGradient id="wash"><stop stop-color="#091626" stop-opacity=".98"/><stop offset=".46" stop-color="#091626" stop-opacity=".8"/><stop offset=".68" stop-color="#091626" stop-opacity="0"/></linearGradient></defs><rect width="1200" height="630" fill="#091626"/><image href="data:image/png;base64,{art}" width="1200" height="630" preserveAspectRatio="xMidYMid slice"/><rect width="1200" height="630" fill="url(#wash)"/>{logo}<g font-family="Arial,Helvetica,sans-serif"><text x="64" y="176" fill="#9edbd5" font-size="15" font-weight="700" letter-spacing="3">CONNECT · REVIEWS</text><g font-size="76" font-weight="700" letter-spacing="-2.5"><text x="60" y="270" fill="#f3f6fa">Help make</text><text x="60" y="352" fill="#f3f6fa">kidney care</text><text x="60" y="434" fill="#edcb79">clearer.</text></g><text x="64" y="502" fill="#c6d5e2" font-size="24">Rate the site. Share what helped.</text><path d="M64 552h48" stroke="#9edbd5" stroke-width="3"/><text x="128" y="559" fill="#9edbd5" font-size="18">renalcarematters.com/review</text></g></svg>'''
(ROOT/'images/og/review-landing-v2.svg').write_text(svg)
