#!/usr/bin/env python3
"""Crawl the PH FDA Verification Portal search API for registered drug products.

The portal (https://verification.fda.gov.ph) only exposes a search endpoint
(/api/search?q=...), so the registry is enumerated by:
  1. registration-number prefix queries (DR-XY, DRP-, BR-, ...), then
  2. a saturation sweep: every distinct word from generic names found so far is
     queried until no new registration numbers appear.
Polite: one request at a time with a pause between requests. Resumable: query
results are cached in cache/<sha1>.json, so a rerun only fetches new queries.

Outputs (in this folder):
  ph-fda-drugs.json      products (category "cdrr"), keyed by registration_number
  ph-fda-pipil.json      package-insert / leaflet links (category "cdrr_PIPIL")
  ph-fda-vat-exempt.json VAT-exempt health products (category "vat_exempt")
  crawl-log.txt
"""
import argparse, datetime as dt, hashlib, json, os, re, sys, time, urllib.parse, urllib.request

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument('--out-dir', default=os.path.dirname(os.path.abspath(__file__)))
ap.add_argument('--cache-max-age-hours', type=float, default=24,
                help='reuse only recent successful responses; 0 forces a refresh')
ap.add_argument('--queries', nargs='+', help='bounded verification queries; not a full enumeration')
args = ap.parse_args()
HERE = os.path.abspath(args.out_dir)
os.makedirs(HERE, exist_ok=True)
CACHE = os.path.join(HERE, "cache"); os.makedirs(CACHE, exist_ok=True)
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
PAUSE = 2.0
PREFIXES = ["DR-XY", "DR-X", "DRP-", "DRHR-", "DRP", "BR-", "BRP-", "HRP-", "DRI-", "VR-", "DR-"]
STOP = set("as and with in of for the hcl hydrochloride sodium potassium calcium tablet capsule mg film coated "
           "solution injection suspension oral powder per ml mcg iu equivalent to base anhydrous monohydrate "
           "dihydrate trihydrate sulfate sulphate phosphate acetate maleate besilate besylate mesylate tartrate "
           "citrate magnesium hydrobromide succinate fumarate chloride bromide dipropionate propionate".split())

log = open(os.path.join(HERE, "crawl-log.txt"), "a")
query_log, observations, conflicts = [], {}, []
def utcnow():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
def say(*a):
    s = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(s, flush=True); log.write(s + "\n"); log.flush()

def query(q):
    key = os.path.join(CACHE, hashlib.sha1(q.lower().encode()).hexdigest() + ".json")
    if os.path.exists(key) and args.cache_max_age_hours > 0 and time.time() - os.path.getmtime(key) < args.cache_max_age_hours * 3600:
        try:
            cached = json.load(open(key))
            # Legacy cache files have no retrieval evidence and must be refreshed.
            stamp = dt.datetime.fromisoformat(cached.get('retrieved_at', '').replace('Z', '+00:00'))
            age = (dt.datetime.now(dt.timezone.utc) - stamp).total_seconds()
            if (isinstance(cached, dict) and cached.get('_cache_schema') == 1 and
                    isinstance(cached.get('data', {}).get('cdrr'), (list, dict)) and
                    0 <= age < args.cache_max_age_hours * 3600):
                query_log.append({'query': q, 'status': 'cached', 'retrieved_at': cached['retrieved_at']})
                return cached['data'], cached['retrieved_at']
        except Exception: pass
    url = "https://verification.fda.gov.ph/api/search?q=" + urllib.parse.quote(q)
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=180) as r:
                data = json.loads(r.read().decode("utf-8", "replace"))
            if not isinstance(data, dict) or not isinstance(data.get('cdrr'), (list, dict)):
                raise ValueError('Unexpected FDA response: missing cdrr category')
            fetched = utcnow()
            json.dump({'_cache_schema': 1, 'retrieved_at': fetched, 'data': data}, open(key, "w"))
            query_log.append({'query': q, 'status': 'fetched', 'retrieved_at': fetched})
            time.sleep(PAUSE)
            return data, fetched
        except urllib.error.HTTPError as e:
            if e.code in (403, 422):
                query_log.append({'query': q, 'status': 'failed', 'error': 'HTTP ' + str(e.code)})
                return {}, None
            say("HTTP", e.code, q, "attempt", attempt); time.sleep(10 * (attempt + 1))
        except Exception as e:
            say("ERR", type(e).__name__, q, "attempt", attempt); time.sleep(10 * (attempt + 1))
    query_log.append({'query': q, 'status': 'failed', 'error': 'retry limit exceeded'})
    return {}, None

def as_list(v):
    if not v: return []
    return v if isinstance(v, list) else list(v.values()) if isinstance(v, dict) else []

drugs, pipil, vat = {}, {}, {}
def absorb(d, retrieved_at):
    new = 0
    for r in as_list(d.get("cdrr")):
        rn = (r.get("registration_number") or "").strip()
        if rn:
            if rn not in drugs:
                new += 1
            elif drugs[rn] != r:
                conflicts.append({'registration_number': rn, 'reason': 'different records returned across queries'})
            # Preserve the latest response, rather than silently keeping an old record forever.
            if rn not in observations or (retrieved_at or '') >= (observations[rn].get('retrieved_at') or ''):
                drugs[rn] = r
                observations[rn] = {'publisher': 'FDA Philippines', 'retrieved_at': retrieved_at,
                                    'source_url': 'https://verification.fda.gov.ph/drug_productsview.php?' + urllib.parse.urlencode({'registration_number': rn})}
    for r in as_list(d.get("cdrr_PIPIL")):
        k = (r.get("registration_number") or "") + "|" + (r.get("version") or "") + "|" + (r.get("file_link") or "")
        pipil[k] = r
    for r in as_list(d.get("vat_exempt")):
        k = "|".join(str(r.get(x, "")) for x in ("generic_name", "dosage_strength", "dosage_form"))
        vat[k] = r
    return new

def words(name):
    for w in re.split(r"[^A-Za-z]+", name or ""):
        w = w.lower()
        if len(w) >= 4 and w not in STOP: yield w

done = set()
def run(q):
    if q.lower() in done: return 0
    done.add(q.lower())
    data, retrieved_at = query(q)
    n = absorb(data, retrieved_at)
    say(f"q={q!r:28} +{n:5} total={len(drugs)}")
    return n

def save(final=False):
    if final and not args.queries and not drugs:
        query_log.append({'query': '(master snapshot)', 'status': 'failed', 'error': 'empty master snapshot refused'})
    failed = any(q['status'] == 'failed' for q in query_log)
    prefix = 'ph-fda-bounded' if args.queries else 'ph-fda'
    provenance_name = prefix + ('-provenance.json' if final and not failed else '-attempt.json')
    json.dump({'schema_version': 1, 'finished_at': utcnow(), 'mode': 'bounded' if args.queries else 'enumeration',
               'completeness': 'not_certified', 'queries': query_log, 'products': observations,
               'conflicts': conflicts}, open(os.path.join(HERE, provenance_name), 'w'), ensure_ascii=False, indent=2)
    if failed:
        if final:
            say('FAILED: source snapshot was not replaced; see ph-fda-attempt.json')
        if final:
            sys.exit(1)
        return
    if not final:
        return
    json.dump(drugs, open(os.path.join(HERE, prefix + "-drugs.json"), "w"), ensure_ascii=False, indent=0)
    json.dump(list(pipil.values()), open(os.path.join(HERE, prefix + "-pipil.json"), "w"), ensure_ascii=False, indent=0)
    json.dump(list(vat.values()), open(os.path.join(HERE, prefix + "-vat-exempt.json"), "w"), ensure_ascii=False, indent=0)
    if final: say("DONE products", len(drugs), "PI/PIL", len(pipil), "VAT-exempt", len(vat), "queries", len(done))

for p in args.queries or PREFIXES:
    run(p)
    if query_log and query_log[-1]['status'] == 'failed':
        save(final=True)
        sys.exit(1)
save()
# saturation sweep over generic-name words (repeat until no new words)
i = 0
while not args.queries:
    pending = sorted({w for r in drugs.values() for w in words(r.get("generic_name"))} - done)
    if not pending: break
    say("sweep: pending words", len(pending))
    for w in pending:
        run(w); i += 1
        if query_log and query_log[-1]['status'] == 'failed':
            save(final=True)
            sys.exit(1)
        if i % 50 == 0: save()
save(final=True)
