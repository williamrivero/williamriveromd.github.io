import { json, authorized } from '../../../functions-lib/reviews.js';
import { feedbackDb } from '../../../functions-lib/physician-feedback.js';
export async function onRequestGet({ request, env }) {
  if (!authorized(request, env)) return json({ error: 'unauthorized' }, 401);
  const d = await feedbackDb(env);
  if (!d) return json({ error: 'not_configured' }, 503);
  const status = new URL(request.url).searchParams.get('status') || 'new';
  if (!['new','read','replied','all'].includes(status)) return json({ error: 'status' }, 400);
  const unverified = new URL(request.url).searchParams.get('human') === 'unverified';
  const conditions = [], args = [];
  if (status !== 'all') { conditions.push('status=?'); args.push(status); }
  if (unverified) conditions.push("ts_status='unverified'");
  const q = d.prepare(`SELECT * FROM physician_feedback ${conditions.length ? 'WHERE ' + conditions.join(' AND ') : ''} ORDER BY id DESC LIMIT 300`).bind(...args);
  const rows = await q.all();
  return json({ items: (rows.results || []).map(({ iph, ...row }) => row) });
}
export async function onRequestPost({ request, env }) {
  if (!authorized(request, env)) return json({ error: 'unauthorized' }, 401);
  const d = await feedbackDb(env);
  if (!d) return json({ error: 'not_configured' }, 503);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_request' }, 400); }
  if (b?.action === 'delete_unverified') {
    if (b.confirm !== true) return json({ error: 'confirmation_required' }, 400);
    const result = await d.prepare("DELETE FROM physician_feedback WHERE ts_status='unverified' AND status='new'").run();
    return json({ ok: true, deleted: result.meta?.changes || 0 });
  }
  if (!b || !Number.isSafeInteger(b.id) || b.id < 1 || !['read','replied','deleted'].includes(b.action)) return json({ error: 'bad_request' }, 400);
  if (b.action === 'deleted') await d.prepare('DELETE FROM physician_feedback WHERE id=?').bind(b.id).run();
  else await d.prepare('UPDATE physician_feedback SET status=? WHERE id=?').bind(b.action, b.id).run();
  return json({ ok: true });
}
