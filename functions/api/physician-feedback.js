import { json, hashIp, clean, humanCheck, reserveSubmission } from '../../functions-lib/reviews.js';
import { feedbackDb, RATINGS, SETTINGS, RESPONDENTS } from '../../functions-lib/physician-feedback.js';
import { sendAlert } from '../../functions-lib/notify.js';
export async function onRequestGet({ env }) {
  const d = await feedbackDb(env);
  return d ? json({ turnstile: env.TURNSTILE_SITE_KEY || null }) : json({ error: 'not_configured' }, 503);
}
export async function onRequestPost(context) {
  const { request, env } = context;
  const d = await feedbackDb(env);
  if (!d) return json({ error: 'not_configured' }, 503);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_request' }, 400); }
  if (!b || typeof b !== 'object' || Array.isArray(b)) return json({ error: 'bad_request' }, 400);
  if (b.website) return json({ ok: true });
  if (!Number.isFinite(b.elapsed) || b.elapsed < 2500) return json({ error: 'too_fast' }, 429);
  if (!SETTINGS.includes(b.setting) || !RESPONDENTS.includes(b.respondent)) return json({ error: 'fields' }, 400);
  const ratings = [];
  for (const k of RATINGS) {
    const v = b[k] == null || b[k] === '' ? null : Number(b[k]);
    if ((k === 'overall' && v == null) || (v != null && (!Number.isInteger(v) || v < 1 || v > 5))) return json({ error: 'ratings' }, 400);
    ratings.push(v);
  }
  if (b.month && (!/^\d{4}-(0[1-9]|1[0-2])$/.test(b.month) || b.month > new Date().toISOString().slice(0, 7))) return json({ error: 'month' }, 400);
  if (b.recommend && !['Yes', 'Not sure', 'No'].includes(b.recommend)) return json({ error: 'recommend' }, 400);
  const reply = b.reply === true;
  const fields = { well: 1000, better: 1000, name: 60, contact: 120 };
  const text = {};
  for (const [k, max] of Object.entries(fields)) {
    const value = (k === 'name' || k === 'contact') && !reply ? '' : b[k];
    if (value != null && (typeof value !== 'string' || value.length > max)) return json({ error: 'length' }, 400);
    text[k] = clean(value, max);
  }
  if (/https?:\/\/|www\./i.test(Object.values(text).join(' '))) return json({ error: 'links' }, 400);
  if (text.contact && !(/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(text.contact) || /^[+\d][\d ()-]{6,24}$/.test(text.contact))) return json({ error: 'contact' }, 400);
  const ts = await humanCheck(request, env, b.turnstile, b.ts_err);
  if (ts.status === 'rejected') return json({ error: 'human_check', codes: ts.codes }, 403);
  const iph = await hashIp(request, env);
  if (!await reserveSubmission(d, iph, ts.status, 'physician-feedback')) return json({ error: 'limit', message: 'Today’s submission limit has been reached. Please try again tomorrow.' }, 429);
  // One atomic statement prevents concurrent requests bypassing the daily limit.
  const columns = ['setting','month','respondent',...RATINGS,'recommend','well','better','reply','name','contact','iph','ts_status','ts_err'];
  const values = [b.setting,b.month || null,b.respondent,...ratings,b.recommend || null,text.well || null,text.better || null,reply ? 1 : 0,text.name || null,text.contact || null,iph,ts.status,ts.err || null];
  const result = await d.prepare(`INSERT INTO physician_feedback (${columns.join(',')}) SELECT ${columns.map(() => '?').join(',')} WHERE (SELECT COUNT(*) FROM physician_feedback WHERE iph=? AND created > datetime('now','-1 day')) < 3`).bind(...values, iph).run();
  if (!result.meta.changes) return json({ error: 'limit' }, 429);
  sendAlert(context, 'New private feedback', ['New private feedback', `Human check: ${ts.status}${ts.err ? ' (' + ts.err + ')' : ''}`]);
  return json({ ok: true });
}
