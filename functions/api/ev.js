// Cookie-free usage counters (Dec 18 2026, Dr. Rivero: "implement" the analytics growth plan, action 1).
// assets/site-nav.js posts {e, l, p}: event name, short label, page path. Stored only as daily counts in D1
// (REVIEWS_DB, table usage_events): no cookies, no IDs, no IP address, no user agent. Results: /api/ev/admin.
import { json, clean } from '../../functions-lib/reviews.js';

const EVENTS = new Set(['land', 'nav', 'tool', 'handout', 'share', 'install']);

export async function evDb(env) {
  if (!env.REVIEWS_DB) return null;
  await env.REVIEWS_DB.prepare(`CREATE TABLE IF NOT EXISTS usage_events (
    day TEXT NOT NULL, ev TEXT NOT NULL, label TEXT NOT NULL, path TEXT NOT NULL, n INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (day, ev, label, path))`).run();
  return env.REVIEWS_DB;
}

export async function onRequestPost({ request, env }) {
  const ua = request.headers.get('user-agent') || '';
  if (/bot|crawl|spider|headless|lighthouse|preview/i.test(ua)) return new Response(null, { status: 204 });
  const origin = request.headers.get('origin');
  if (origin && origin !== 'https://renalcarematters.com') return new Response(null, { status: 204 });
  let b;
  try { b = JSON.parse((await request.text()).slice(0, 600)); } catch { return new Response(null, { status: 400 }); }
  if (!b || !EVENTS.has(b.e)) return new Response(null, { status: 400 });
  const label = clean(String(b.l || ''), 80).replace(/[^\w .:>\-/]/g, '');
  let path = clean(String(b.p || ''), 160);
  if (!path.startsWith('/') || /[?#<>"]/.test(path)) path = '/?';
  const d = await evDb(env);
  if (!d) return new Response(null, { status: 204 });
  const day = new Date(Date.now() + 8 * 3600e3).toISOString().slice(0, 10);   // Manila date
  await d.prepare(`INSERT INTO usage_events (day, ev, label, path, n) VALUES (?, ?, ?, ?, 1)
    ON CONFLICT(day, ev, label, path) DO UPDATE SET n = n + 1`).bind(day, b.e, label, path).run();
  return new Response(null, { status: 204 });
}

export async function onRequestGet() { return json({ ok: true }); }
