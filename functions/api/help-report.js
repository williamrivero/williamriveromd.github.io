// "Report a problem" form on /help (Dec 11 2026, Dr. Rivero approved a Help page under the Review menu).
// A visitor tells us what went wrong on a page (broken link, layout, a tool, a print). Stored privately in D1
// (REVIEWS_DB, table help_reports) and sent to the site owner as an email alert (functions-lib/notify.js, ALERT_EMAIL).
// Same anti-spam as reviews and private feedback: honeypot, minimum fill time, Turnstile human check when configured,
// 3 per hashed connection per day (shared human_submissions ledger, scope 'help-report'). No email address is required;
// a report that asks for a reply (contact given) is refused unless the human check is verified.
import { json, hashIp, clean, humanCheck, reserveSubmission } from '../../functions-lib/reviews.js';
import { sendAlert } from '../../functions-lib/notify.js';

const KINDS = {
  broken: 'A link or button does not work',
  looks: 'The page looks wrong or will not load',
  tool: 'A calculator or tool gives a strange result',
  print: 'Printing or downloading a handout',
  wording: 'A typo or confusing wording',
  other: 'Something else',
};

async function helpDb(env) {
  if (!env.REVIEWS_DB) return null;
  await env.REVIEWS_DB.prepare(`CREATE TABLE IF NOT EXISTS help_reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT, created TEXT NOT NULL DEFAULT (datetime('now')),
    kind TEXT NOT NULL, page TEXT, details TEXT NOT NULL, device TEXT, contact TEXT,
    status TEXT NOT NULL DEFAULT 'new', iph TEXT, ts_status TEXT, ts_err TEXT)`).run();
  return env.REVIEWS_DB;
}

export async function onRequestGet({ env }) {
  const d = await helpDb(env);
  return d ? json({ turnstile: env.TURNSTILE_SITE_KEY || null }) : json({ error: 'not_configured' }, 503);
}

export async function onRequestPost(context) {
  const { request, env } = context;
  const d = await helpDb(env);
  if (!d) return json({ error: 'not_configured' }, 503);
  let b;
  try { b = await request.json(); } catch { return json({ error: 'bad_request' }, 400); }
  if (!b || typeof b !== 'object' || Array.isArray(b)) return json({ error: 'bad_request' }, 400);
  if (b.website) return json({ ok: true });   // honeypot
  if (!Number.isFinite(b.elapsed) || b.elapsed < 2500) return json({ error: 'too_fast' }, 429);
  if (!Object.prototype.hasOwnProperty.call(KINDS, b.kind)) return json({ error: 'kind' }, 400);
  for (const [k, max] of Object.entries({ details: 1000, page: 300, device: 200, contact: 120 })) {
    if (b[k] != null && (typeof b[k] !== 'string' || b[k].length > max)) return json({ error: 'length' }, 400);
  }
  const details = clean(b.details, 1000);
  if (details.length < 5) return json({ error: 'details' }, 400);
  // The page field holds a path on this site (or a full renalcarematters.com address); anything else is dropped.
  let page = clean(b.page, 300).trim();
  try { if (page) { const u = new URL(page, 'https://renalcarematters.com'); page = u.host === 'renalcarematters.com' ? u.pathname + u.hash : ''; } } catch { page = ''; }
  if (/https?:\/\/|www\./i.test(details)) return json({ error: 'links' }, 400);
  const device = clean(b.device, 200);
  const contact = clean(b.contact, 120);
  if (contact && !(/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(contact) || /^[+\d][\d ()-]{6,24}$/.test(contact))) return json({ error: 'contact' }, 400);
  const ts = await humanCheck(request, env, b.turnstile, b.ts_err);
  if (ts.status === 'rejected') return json({ error: 'human_check', codes: ts.codes }, 403);
  // A reply request carries someone's email or number, so it must pass the human check (Dec 11 2026, Dr. Rivero).
  // Without it a bot could make the site look like it is contacting a stranger. Before the daily ledger, so it costs no quota.
  if (contact && ts.status !== 'verified') return json({ error: 'reply_check', codes: ts.codes }, 403);
  const iph = await hashIp(request, env);
  if (!await reserveSubmission(d, iph, ts.status, 'help-report')) return json({ error: 'limit' }, 429);
  await d.prepare('INSERT INTO help_reports (kind, page, details, device, contact, iph, ts_status, ts_err) VALUES (?,?,?,?,?,?,?,?)')
    .bind(b.kind, page || null, details, device || null, contact || null, iph, ts.status, ts.err || null).run();
  sendAlert(context, 'Site problem report: ' + KINDS[b.kind], [
    'A visitor reported a problem on renalcarematters.com.',
    'What: ' + KINDS[b.kind],
    'Page: ' + (page ? 'https://renalcarematters.com' + page : '(not given)'),
    'Device: ' + (device || '(not given)'),
    'Reply to: ' + (contact || '(no reply wanted)'),
    'Human check: ' + ts.status + (ts.err ? ' (' + ts.err + ')' : ''),
    'Details:',
    details,
  ]);
  return json({ ok: true });
}
