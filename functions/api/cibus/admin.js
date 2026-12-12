// Admin API for shared Cibus labels (header Authorization: Bearer <REVIEWS_ADMIN_TOKEN>, the same key as /review-admin)
// GET  /api/cibus/admin?status=pending|approved|rejected|all -> labels with same_code (other labels for that barcode)
// POST /api/cibus/admin {ids:[...], action:"approve"|"reject"|"delete"}  or  {id, action:"edit", fields:{...}}
import { json, clean, cibusDb, numOrNull, NUM } from '../../../functions-lib/cibus.js';
import { authorized } from '../../../functions-lib/reviews.js';

const ACTIONS = {
  approve: "UPDATE cibus_labels SET status='approved', reviewed=datetime('now') WHERE id=?",
  reject: "UPDATE cibus_labels SET status='rejected', reviewed=datetime('now') WHERE id=?",
  pending: "UPDATE cibus_labels SET status='pending', reviewed=NULL WHERE id=?",
  delete: 'DELETE FROM cibus_labels WHERE id=?',
};

export async function onRequestGet({ request, env }) {
  if (!authorized(request, env)) return json({ error: 'unauthorized' }, 401);
  const d = await cibusDb(env);
  if (!d) return json({ error: 'not_configured' }, 503);
  const status = new URL(request.url).searchParams.get('status') || 'pending';
  const where = status === 'all' ? '' : 'WHERE c.status=?';
  const sql = `SELECT c.*, (SELECT COUNT(*) FROM cibus_labels o WHERE o.code=c.code AND o.id<>c.id) AS same_code,
      (SELECT COUNT(*) FROM cibus_labels o WHERE o.iph=c.iph AND o.id<>c.id) AS same_conn
    FROM cibus_labels c ${where} ORDER BY c.id DESC LIMIT 300`;
  const rows = await (status === 'all' ? d.prepare(sql) : d.prepare(sql).bind(status)).all();
  const counts = await d.prepare('SELECT status, COUNT(*) AS n FROM cibus_labels GROUP BY status').all();
  return json({ items: (rows.results || []).map(({ iph, ...r }) => r), counts: Object.fromEntries((counts.results || []).map((r) => [r.status, r.n])) });
}

export async function onRequestPost({ request, env }) {
  if (!authorized(request, env)) return json({ error: 'unauthorized' }, 401);
  const d = await cibusDb(env);
  if (!d) return json({ error: 'not_configured' }, 503);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_request' }, 400); }
  if (b && b.action === 'edit') {
    const id = Number(b.id), f = b.fields || {};
    if (!Number.isInteger(id)) return json({ error: 'id' }, 400);
    const set = [], args = [];
    for (const k of ['name', 'brand', 'qty', 'note']) if (k in f) { set.push(k + '=?'); args.push(clean(String(f[k] ?? ''), k === 'note' ? 300 : 120) || null); }
    if ('ingredients' in f) { set.push('ingredients=?'); args.push(clean(String(f.ingredients ?? ''), 3000) || null); }
    if ('serving_g' in f) { const v = f.serving_g === '' || f.serving_g == null ? null : Number(f.serving_g); if (v != null && !(v > 0 && v <= 5000)) return json({ error: 'serving' }, 400); set.push('serving_g=?'); args.push(v); }
    if ('per100' in f) { set.push('per100=?'); args.push(f.per100 ? 1 : 0); }
    for (const k of NUM) if (k in f) { const v = numOrNull(f[k], k); if (v === undefined) return json({ error: 'value', field: k }, 400); set.push(k + '=?'); args.push(v); }
    if (!set.length) return json({ error: 'nothing' }, 400);
    await d.prepare(`UPDATE cibus_labels SET ${set.join(', ')} WHERE id=?`).bind(...args, id).run();
    return json({ ok: true });
  }
  const sql = b && ACTIONS[b.action];
  const ids = b && Array.isArray(b.ids) ? b.ids.map(Number).filter(Number.isInteger).slice(0, 200) : [];
  if (!sql || !ids.length) return json({ error: 'bad_request' }, 400);
  await d.batch(ids.map((id) => d.prepare(sql).bind(id)));
  return json({ ok: true, n: ids.length });
}
