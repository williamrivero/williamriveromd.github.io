"""Build the Review landing social card; render the SVG to JPEG using Chromium."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[2]
logo=(ROOT/'brand/care-loop-v2/master/rcm-horizontal-reverse.svg').read_text()
logo=re.sub(r'<\?xml[^>]*>','',logo)
logo=logo.replace('<svg ', '<svg x="64" y="50" width="300" height="70" ',1)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><defs><linearGradient id="bg"><stop stop-color="#101c30"/><stop offset="1" stop-color="#113337"/></linearGradient></defs><rect width="1200" height="630" fill="url(#bg)"/>{logo}<g font-family="Arial,Helvetica,sans-serif"><text x="64" y="185" font-size="16" fill="#9edbd5" letter-spacing="3">CONNECT · REVIEWS</text><g font-size="68" font-weight="700" fill="#f3f6fa" letter-spacing="-2"><text x="60" y="280">Help make</text><text x="60" y="360">kidney care clearer.</text></g><text x="64" y="432" font-size="25" fill="#c6d5e2">Rate your experience. Share what helped.</text><rect x="64" y="474" width="238" height="58" rx="10" fill="#edcb79"/><text x="100" y="512" font-size="24" font-weight="700" fill="#142137">Rate the site</text><text x="64" y="584" font-size="18" fill="#9edbd5">renalcarematters.com/review</text><g transform="translate(880 128)"><rect width="246" height="112" rx="16" fill="#203f49" stroke="#9edbd566"/><text x="24" y="47" fill="#edcb79" font-size="23">Your experience</text><text x="24" y="82" fill="#c6d5e2" font-size="18">Your voice matters.</text></g></g></svg>'''
(ROOT/'images/og/review-landing.svg').write_text(svg)
