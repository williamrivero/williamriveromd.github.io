"""Refresh embedded tiny lookup in both identical JS targets after editing official table."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
d=json.loads((ROOT/'data/locator/ph-area-codes.json').read_text())
p=ROOT/'tools/locator/phone-normalize.cjs'
s=re.sub(r'const lookup = .*?;\n',lambda _: 'const lookup = '+json.dumps({k:d[k] for k in ('provinces','cities','independent','psgc','aliases')},ensure_ascii=False,separators=(',',':'))+';\n',p.read_text(),count=1)
p.write_text(s)
(ROOT/'assets/locator-phone.js').write_text(s)
