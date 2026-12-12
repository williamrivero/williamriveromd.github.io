// GET  /api/cibus?code=4807770270017 -> the newest APPROVED shared label for that barcode, or {found:false}
// POST /api/cibus  -> share a label read from the pack (held for Dr. Rivero's approval; see functions-lib/cibus.js)
import { json, clean, cibusDb, validCode, numOrNull, srcOk, publicRow, NUM } from '../../functions-lib/cibus.js';
import { hashIp } from '../../functions-lib/reviews.js';
import { sendAlert } from '../../functions-lib/notify.js';

export async function onRequestGet({ env, request }) {
  const code = new URL(request.url).searchParams.get('code') || '';
  if (!validCode(code)) return json({ error: 'code' }, 400);
  const d = await cibusDb(env);
  if (!d) return json({ error: 'not_configured' }, 503);
  const r = await d.prepare("SELECT * FROM cibus_labels WHERE code=? AND status='approved' ORDER BY reviewed DESC, id DESC LIMIT 1").bind(code).first();
  return json(r ? { found: true, label: publicRow(r) } : { found: false }, 200, { 'cache-control': 'public, max-age=300' });
}

export async function onRequestPost(context) {
  const { request, env } = context;
  const d = await cibusDb(env);
  if (!d) return json({ error: 'not_configured' }, 503);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_request' }, 400); }
  if (!b || typeof b !== 'object' || Array.isArray(b)) return json({ error: 'bad_request' }, 400);
  if (b.website) return json({ ok: true });                       // honeypot
  if (b.consent !== true) return json({ error: 'consent' }, 400);
  const code = String(b.code || '');
  if (!validCode(code)) return json({ error: 'code' }, 400);
  for (const [k, max] of Object.entries({ name: 120, brand: 80, qty: 40, ingredients: 3000 })) {
    if (b[k] != null && (typeof b[k] !== 'string' || b[k].length > max)) return json({ error: 'length' }, 400);
  }
  const name = clean(b.name, 120).replace(/\n/g, ' '), brand = clean(b.brand, 80).replace(/\n/g, ' '), qty = clean(b.qty, 40).replace(/\n/g, ' ');
  if (name.length < 2) return json({ error: 'name' }, 400);
  if (/https?:\/\/|www\./i.test(name + brand + qty + (b.ingredients || ''))) return json({ error: 'links' }, 400);
  const srcIng = srcOk(b.src_ing), srcNf = srcOk(b.src_nf);
  const ingredients = srcIng ? clean(b.ingredients, 3000) : '';
  const vals = {};
  let nVals = 0;
  for (const k of NUM) {
    const v = srcNf ? numOrNull(b.vals && b.vals[k], k) : null;
    if (v === undefined) return json({ error: 'value', field: k }, 400);
    vals[k] = v; if (v != null) nVals++;
  }
  if (ingredients.length < 10 && nVals < 3) return json({ error: 'empty' }, 400);
  const sg = b.serving_g == null || b.serving_g === '' ? null : Number(b.serving_g);
  if (sg != null && !(Number.isFinite(sg) && sg > 0 && sg <= 5000)) return json({ error: 'serving' }, 400);
  const iph = await hashIp(request, env);
  // 20 a day per connection, 300 waiting in all: everything is reviewed by hand, so the queue must stay readable
  const mine = await d.prepare("SELECT COUNT(*) AS n FROM cibus_labels WHERE iph=? AND created > datetime('now','-1 day')").bind(iph).first();
  if ((mine && mine.n) >= 20) return json({ error: 'limit' }, 429);
  const waiting = await d.prepare("SELECT COUNT(*) AS n FROM cibus_labels WHERE status='pending'").first();
  if ((waiting && waiting.n) >= 300) return json({ error: 'queue_full' }, 429);
  await d.prepare(`INSERT INTO cibus_labels (code, name, brand, qty, serving_g, per100, ${NUM.join(', ')}, ingredients, src_nf, src_ing, iph, off_ok)
    VALUES (?,?,?,?,?,?,${NUM.map(() => '?').join(',')},?,?,?,?,?)`)
    .bind(code, name, brand || null, qty || null, srcNf ? sg : null, b.per100 && srcNf ? 1 : 0, ...NUM.map((k) => vals[k]), ingredients || null, srcNf, srcIng, iph, b.off_ok === true ? 1 : 0).run();
  sendAlert(context, 'Cibus label to review: ' + name, [
    'A reader shared a food label with the Cibus database. It is not visible to others until you approve it.',
    'Product: ' + name + (brand ? ' (' + brand + ')' : '') + (qty ? ', ' + qty : ''),
    'Barcode: ' + code,
    'Nutrition values: ' + nVals + ' of 8' + (srcNf ? ' (' + srcNf + ')' : ''),
    'Ingredient list: ' + (ingredients ? 'yes (' + srcIng + ')' : 'no'),
    'Also add to Open Food Facts after approval: ' + (b.off_ok === true ? 'yes' : 'no'),
    'Review: https://renalcarematters.com/cibus-admin',
  ]);
  return json({ ok: true });
}
