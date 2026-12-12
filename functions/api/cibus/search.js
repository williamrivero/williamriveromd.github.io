// GET /api/cibus/search?q=lucky+me&ph=1 -> Open Food Facts name search, made server-side.
// Why: browsers calling OFF search directly can be refused (CORS on the legacy search, no custom User-Agent,
// shared phone-network addresses hitting OFF's 10-a-minute limit). Here we send a proper User-Agent,
// call Search-a-licious, and cache each answer for a day.
import { json } from '../../../functions-lib/cibus.js';

const UA = 'Cibus/1.0 (renalcarematters.com)';
const FIELDS = 'code,product_name,product_name_en,brands,quantity,countries_tags,ingredients_text,ingredients_text_en,nutriments,image_front_thumb_url,image_front_small_url';

async function get(url, ms) {
  const ctl = new AbortController(); const t = setTimeout(() => ctl.abort(), ms);
  try {
    const r = await fetch(url, { signal: ctl.signal, headers: { 'User-Agent': UA, Accept: 'application/json' } });
    if (!r.ok) throw new Error('HTTP ' + r.status);
    return await r.json();
  } finally { clearTimeout(t); }
}

export async function onRequestGet({ request, waitUntil }) {
  const u = new URL(request.url);
  const q = (u.searchParams.get('q') || '').replace(/["\\:()]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 80);
  const ph = u.searchParams.get('ph') === '1';
  if (q.length < 3) return json({ error: 'q' }, 400);
  const cache = typeof caches !== 'undefined' ? caches.default : null;
  const ckey = new Request('https://cibus-search.cache/' + (ph ? 'ph/' : 'all/') + encodeURIComponent(q.toLowerCase()));
  if (cache) { const hit = await cache.match(ckey); if (hit) return hit; }
  // Country filter: the field is 'countries' inside q (countries_tags is not in their index -> 400).
  // The index returns only code, name and front image; nutrition comes from /api/v2/product after a pick.
  // (The legacy /cgi/search.pl now needs an OFF login, so it is no fallback any more.)
  const a = 'https://search.openfoodfacts.org/search?q=' + encodeURIComponent(q + (ph ? ' countries:"en:philippines"' : '')) + '&langs=en&page_size=20&fields=' + FIELDS;
  let out = null, errs = [];
  try {
    const j = await get(a, 10000);
    if (j && Array.isArray(j.hits)) {
      out = { list: j.hits, n: j.count, via: 'sal' };
    } else errs.push('sal:shape');
  } catch (e) { errs.push('sal:' + (e && e.message)); }
  if (!out) return json({ error: 'off_unreachable', detail: errs.join('; ') }, 502, { 'cache-control': 'no-store' });
  const res = json(out, 200, { 'cache-control': 'public, max-age=86400' });
  if (cache) { const p = cache.put(ckey, res.clone()); if (waitUntil) waitUntil(p); else await p; }
  return res;
}
