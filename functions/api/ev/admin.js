// Usage counters report (header Authorization: Bearer <REVIEWS_ADMIN_TOKEN>, the same key as /review-admin).
// GET /api/ev/admin?days=30            -> totals by event + label, and top paths per event
// GET /api/ev/admin?days=30&ev=nav     -> one event only
import { json, authorized } from '../../../functions-lib/reviews.js';
import { evDb } from '../ev.js';

export async function onRequestGet({ request, env }) {
  if (!authorized(request, env)) return json({ error: 'unauthorized' }, 401);
  const d = await evDb(env);
  if (!d) return json({ error: 'not_configured' }, 503);
  const q = new URL(request.url).searchParams;
  const days = Math.min(365, Math.max(1, parseInt(q.get('days') || '30', 10) || 30));
  const since = new Date(Date.now() + 8 * 3600e3 - days * 864e5).toISOString().slice(0, 10);
  const ev = q.get('ev');
  const w = ev ? 'WHERE day >= ? AND ev = ?' : 'WHERE day >= ?';
  const args = ev ? [since, ev] : [since];
  const byDay = await d.prepare(`SELECT day, ev, SUM(n) n FROM usage_events ${w} GROUP BY day, ev ORDER BY day`).bind(...args).all();
  const byLabel = await d.prepare(`SELECT ev, label, SUM(n) n FROM usage_events ${w} GROUP BY ev, label ORDER BY n DESC LIMIT 300`).bind(...args).all();
  const byPath = await d.prepare(`SELECT ev, path, SUM(n) n FROM usage_events ${w} GROUP BY ev, path ORDER BY n DESC LIMIT 300`).bind(...args).all();
  return json({ since, by_day: byDay.results || [], by_label: byLabel.results || [], by_path: byPath.results || [] });
}
