"""Build-time twin of phone-normalize.cjs; published contact fields stay intact."""
import json
import re
import unicodedata
from pathlib import Path
TABLE = json.loads((Path(__file__).resolve().parents[2] / 'data/locator/ph-area-codes.json').read_text())
MIGRATION_FILE = Path(__file__).resolve().parents[2] / 'data/locator/reviewed-phone-migrations.json'
MIGRATIONS = {}
if MIGRATION_FILE.exists():
    for item in json.loads(MIGRATION_FILE.read_text())['approved']:
        MIGRATIONS.setdefault(item['id'], []).append(item)

def migration_legacy(raw):
    main = re.split(r'(?i)\s+(?:to|loc\.?|local|ext\.?)\s*', str(raw or ''))[0]
    digits = re.sub(r'\D', '', main)
    match = re.fullmatch(r'(?:630?2|02|2)?([2-9]\d{6})', digits)
    return match[1] if match else None

LOCAL = re.compile(r'(?:(?:loc(?:al)?s?|ext(?:ension)?s?)\.?|x)\s*:?\s*(?=\d)', re.I)

def key(value):
    s = ''.join(c for c in unicodedata.normalize('NFD', str(value or '')) if not unicodedata.combining(c)).lower()
    s = re.sub(r'\([^)]*\)', '', s)
    s = re.sub(r'\b(?:city|of|municipality|province)\b', '', s)
    s = re.sub(r'\bgen\.?(?=\s)', 'general', s)
    s = re.sub(r'\bsta\.?\s', 'santa ', s)
    s = re.sub(r'\bsto\.?\s', 'santo ', s)
    return re.sub(r'\s+', ' ', s).strip()

def split_phone_numbers(raw):
    result = []
    parts = re.split(r'(\s*[/;,\n|&]\s*|\s+or\s+)', str(raw or ''), flags=re.I)
    for i in range(0,len(parts),2):
        part = parts[i]
        if result and ';' not in parts[i-1] and LOCAL.search(result[-1]) and re.fullmatch(r'(?:(?:loc(?:al)?s?|ext(?:ension)?s?|x)\.?\s*:?\s*)?\d{1,6}', part.strip(), re.I):
            result[-1] += parts[i-1] + part.strip()
        elif part.strip(): result.append(part.strip())
    return result

def resolve_area_code(city, province):
    p, c = key(province), key(city)
    if p == 'cavite': c = {'general e. aguinaldo':'general emilio aguinaldo','general m. alvarez':'general mariano alvarez','mendez-nunez':'mendez'}.get(c,c)
    p = TABLE['aliases'].get(p, p)
    if p in ('ncr', 'national capital region', 'national capital region & rizal'): p = 'metro manila'
    if str(city) in TABLE['psgc']: return TABLE['psgc'][str(city)]
    code = TABLE['independent'].get(p) if re.search(r'\bcity\b',str(province),re.I) else None
    if not code: code = TABLE['cities'].get(p+'|'+c)
    if not code and (p not in TABLE['provinces'] or re.search(r'\bcity\b',str(province),re.I)): code = TABLE['independent'].get(p)
    if not code and not p and re.search(r'\bcity\b',str(city),re.I): code = TABLE['independent'].get(c)
    if not code and p == c == 'san juan': code = '02'
    codes = TABLE['provinces'].get(p, [])
    if not code and len(codes) == 1: code = codes[0]
    return code or TABLE['psgc'].get(str(province))

def _single(original, city, province):
    main = re.sub(r'\btrunk\s*line\b\s*:?\s*', '', original.strip(), flags=re.I)
    main = re.sub(r'\(\s*\)', '', main).strip()
    main = re.sub(r'^(?:(?:tel(?:ephone)?|phone|mobile|cell(?:phone)?|cp|fax|HF)\b\.?\s*(?:no(?:s)?\.?|numbers?)?\s*[:#.-]?\s*)+', '', main, flags=re.I)
    # Plain spreadsheet integer formatting is not an extra subscriber digit.
    main = re.sub(r'^\+\s+', '+', main)
    local = ''
    marker = LOCAL.search(main)
    if marker:
        wrapped = bool(re.search(r'\(\s*$', main[:marker.start()]) and re.search(r'\)\s*$',main))
        tail = main[marker.start():]
        if wrapped: tail = re.sub(r'\)\s*$', '', tail)
        tail = re.sub(r'\b(?:loc(?:al)?s?|ext(?:ension)?s?|x)\.?\s*:?\s*', '', tail, flags=re.I).strip()
        if re.fullmatch(r'\d{1,6}(?:\s*[,/&]\s*\d{1,6})*', tail):
            locals_ = re.split(r'\s*[,/&]\s*', tail)
            local = ('locals ' if len(locals_) > 1 else 'local ') + ', '.join(locals_)
        else: local = main[marker.start():].strip()
        main = main[:marker.start()].strip()
        if wrapped: main = re.sub(r'\(\s*$', '', main).strip()
        main = re.sub(r'[,;:/-]\s*$', '', main).strip()
    ambiguous_decimal = bool(re.fullmatch(r'\d{7,12}\.\d+', main) and not re.fullmatch(r'\d{7,12}\.0', main))
    main = re.sub(r'^(\d{7,12})\.0$', r'\1', main)
    result = dict(display=main, tel=None, original=original, added=False, local=local, displayText=main+(' · '+local if local else ''))
    if ambiguous_decimal or not re.fullmatch(r'\+?[\s()\d.-]+', main) or (main.startswith('+') and not main.startswith('+63')): return dict(result, display=original, displayText=original)
    digits = re.sub(r'^0063', '63', re.sub(r'\D', '', main)); national = ''; added = False
    if re.fullmatch(r'(?:0?(?:9\d{9}|89\d{8})|630?(?:9\d{9}|89\d{8}))', digits):
        national = re.sub(r'^0', '', re.sub(r'^63', '', digits))
    else:
        candidate = digits[2:].removeprefix('0') if digits.startswith('63') else digits[1:] if digits.startswith('0') else digits
        codes = {x[1:] for v in TABLE['provinces'].values() for x in v if re.fullmatch(r'0\d+', x)}
        code = next((x for x in codes if candidate.startswith(x) and len(candidate) == len(x)+(8 if x == '2' else 7)), None)
        if code and (digits.startswith(('0','63')) or len(digits) > 8): national = candidate
        elif '+' not in main and re.fullmatch(r'[2-9]\d{6,7}', digits):
            inferred = resolve_area_code(city, province)
            if inferred and len(digits) == (8 if inferred == '02' else 7): national = inferred[1:]+digits; added = True
    if not national:
        # Format an explicit legacy Manila code without guessing its missing digit.
        legacy = re.fullmatch(r'(?:630?2|02)([2-9]\d{6})', digits)
        display = f'+63 2 {legacy[1][:3]} {legacy[1][3:]}' if legacy else (main if local else original)
        display = re.sub(r'^(\+63|0063)([\s.-]*)\(0\)', r'+63\2', display)
        display = re.sub(r'^(\+63|0063)([\s.-]*)(\(?)0(?=\d)', r'+63\2\3', display)
        return dict(result, display=display, displayText=display+(' · '+local if local else ''))
    if re.fullmatch(r'(?:9\d{9}|89\d{8})', national): display = f'+63 {national[:3]} {national[3:6]} {national[6:]}'
    else:
        n = 1 if national.startswith('2') else 2
        subscriber = national[n:]
        display = f'+63 {national[:n]} {subscriber[:-4]} {subscriber[-4:]}'
    return dict(display=display, tel='+63'+national, original=original, added=added, local=local, displayText=display+(' · '+local if local else ''))

def normalize_phone(raw, city, province):
    original = '' if raw is None else str(raw)
    parts = split_phone_numbers(original)
    if len(parts) <= 1: return dict(_single(parts[0] if parts else original, city, province), original=original)
    numbers = [_single(p, city, province) for p in parts]
    return dict(original=original, display='; '.join(n['display'] for n in numbers), tel=None, added=any(n['added'] for n in numbers), local='; '.join(n['local'] for n in numbers if n['local']), displayText='; '.join(n['displayText'] for n in numbers), numbers=numbers)

def enrich(record):
    city = record.get('c') or record.get('m') or record.get('city')
    province = record.get('p') or record.get('province')
    numbers = []
    for field in ('phone', 'public_phone', 'telephone'):
        if record.get(field): numbers.extend(split_phone_numbers(record[field]))
    if not numbers: numbers = [v[0] for v in record.get('t', [])]
    approved = MIGRATIONS.get(record.get('id'), [])
    matched = [dict(legacy=item['legacy'], tel=item['tel'], provider=item['provider']) for item in approved
               if any(migration_legacy(number) == item['legacy'] for number in numbers)]
    if matched: record['phone_migrations'] = matched
    else: record.pop('phone_migrations', None)
    overrides = []
    for number in numbers:
        value = normalize_phone(number, city, province)
        if value['tel']:
            overrides.append(dict(original=number, phone_display=value['display'], phone_tel=value['tel'], phone_local=value['local'], phone_display_text=value['displayText']))
    if overrides: record['phone_overrides'] = overrides
    else: record.pop('phone_overrides', None)
    return record
