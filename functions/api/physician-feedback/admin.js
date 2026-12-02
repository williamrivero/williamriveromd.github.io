import { json, authorized } from '../../../functions-lib/reviews.js';
import { feedbackDb } from '../../../functions-lib/physician-feedback.js';
export async function onRequestGet({ request, env }) {
  if (!authorized(request, env)) return json({ error: 'unauthorized' }, 401);
  const d = await feedbackDb(env);
  if (!d) return json({ error: 'not_configured' }, 503);
  const status = new URL(request.url).searchParams.get('status') || 'new';
  if (!['new','read','replied','all'].includes(status)) return json({ error: 'status' }, 400);
  const q = status === 'all' ? d.prepare('SELECT * FROM physician_feedback ORDER BY id DESC LIMIT 300') : d.prepare('SELECT * FROM physician_feedback WHERE status=? ORDER BY id DESC LIMIT 300').bind(status);
  const rows = await q.all();
  return json({ items: (rows.results || []).map(({ iph, ...row }) => row) });
}
export async function onRequestPost({ request, env }) {
  if (!authorized(request, env)) return json({ error: 'unauthorized' }, 401);
  const d = await feedbackDb(env);
  if (!d) return json({ error: 'not_configured' }, 503);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_request' }, 400); }
  if (!b || !Number.isSafeInteger(b.id) || b.id < 1 || !['read','replied','deleted'].includes(b.action)) return json({ error: 'bad_request' }, 400);
  if (b.action === 'deleted') await d.prepare('DELETE FROM physician_feedback WHERE id=?').bind(b.id).run();
  else await d.prepare('UPDATE physician_feedback SET status=? WHERE id=?').bind(b.action, b.id).run();
  return json({ ok: true });
}
