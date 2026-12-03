"""Apply offline polygon-reviewed fallbacks consistently in every data builder.
These are approximate navigation anchors, never verified facility addresses.
Verified phone-confirmed address overrides take precedence.
"""
import json
from functools import lru_cache
from pathlib import Path
PATH=Path(__file__).resolve().parents[2]/'data/locator/coordinate-fixes.json'
@lru_cache(maxsize=1)
def reviewed_fixes():
 return json.loads(PATH.read_text()) if PATH.exists() else {}

def apply_coordinate_fix(record, clinic=False):
 fixes=reviewed_fixes()
 fix=fixes.get(record['id'])
 if not fix:return
 if record.get('q')=='building' and record.get('v')=='center-submitted, confirmed by phone':return
 record.update(x=fix['x'],y=fix['y'])
 if clinic:
  record.update(q='municipality',ps='Municipality land interior point; approximate')
  record['k']='Approximate municipality location after polygon review; confirm the facility address before traveling.'
  record.pop('v',None)
 else:record['pr']='a'
