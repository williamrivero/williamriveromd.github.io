// Shared Cibus label database (Dec 12 2026, Dr. Rivero chose "Shared Cibus database").
// Readers of the Food Label Scanner / Cibus app may share a label they read from the pack themselves (photo, PDF or
// typed): barcode, product name, ingredient list and Nutrition Facts values. No photo, profile or patient detail is
// sent. Every shared label waits in REVIEWS_DB (table cibus_labels) until Dr. Rivero approves it at /cibus-admin;
// only approved labels are returned to other readers, newest approved first.
import { json, clean } from './reviews.js';
export { json, clean };

export const NUM = ['kcal', 'protein', 'carb', 'sugar', 'fat', 'sodium', 'potassium', 'phosphorus'];
// generous upper limits per serving or per 100 g; anything above is a misread, not food
export const MAX = { kcal: 3000, protein: 200, carb: 500, sugar: 500, fat: 300, sodium: 20000, potassium: 20000, phosphorus: 10000 };
const SRC = ['photo', 'pdf', 'typed'];

export async function cibusDb(env) {
  if (!env.REVIEWS_DB) return null;
  await env.REVIEWS_DB.prepare(`CREATE TABLE IF NOT EXISTS cibus_labels (
    id INTEGER PRIMARY KEY AUTOINCREMENT, created TEXT NOT NULL DEFAULT (datetime('now')),
    code TEXT NOT NULL, name TEXT, brand TEXT, qty TEXT, serving_g REAL, per100 INTEGER NOT NULL DEFAULT 0,
    kcal REAL, protein REAL, carb REAL, sugar REAL, fat REAL, sodium REAL, potassium REAL, phosphorus REAL,
    ingredients TEXT, src_nf TEXT, src_ing TEXT, note TEXT,
    status TEXT NOT NULL DEFAULT 'pending', reviewed TEXT, iph TEXT)`).run();
  await env.REVIEWS_DB.prepare('CREATE INDEX IF NOT EXISTS cibus_labels_code ON cibus_labels(code, status)').run();
  // Dec 12 2026: optional second consent to add the approved label to Open Food Facts
  const info = await env.REVIEWS_DB.prepare('PRAGMA table_info(cibus_labels)').all();
  const have = new Set((info.results || []).map((r) => r.name));
  for (const [name, type] of [['off_ok', 'INTEGER NOT NULL DEFAULT 0'], ['off_status', 'TEXT'], ['off_at', 'TEXT']]) {
    if (have.has(name)) continue;
    try { await env.REVIEWS_DB.prepare(`ALTER TABLE cibus_labels ADD COLUMN ${name} ${type}`).run(); } catch (e) { /* a concurrent request added it */ }
  }
  return env.REVIEWS_DB;
}

// EAN-8, UPC-A (12), EAN-13 (and GTIN-14) with a valid check digit
export function validCode(c) {
  c = String(c || '');
  if (!/^(\d{8}|\d{12,14})$/.test(c)) return false;
  const d = c.split('').map(Number), chk = d.pop();
  let s = 0;
  d.reverse().forEach((x, i) => { s += x * (i % 2 === 0 ? 3 : 1); });
  return (10 - (s % 10)) % 10 === chk;
}

export function numOrNull(v, k) {
  if (v == null || v === '') return null;
  const n = Number(v);
  if (!Number.isFinite(n) || n < 0 || n > MAX[k]) return undefined;   // undefined = invalid
  return Math.round(n * 10) / 10;
}

export function srcOk(s) { return SRC.includes(s) ? s : null; }

export function publicRow(r) {
  if (!r) return null;
  const v = {};
  for (const k of NUM) v[k] = r[k] == null ? null : r[k];
  return { code: r.code, name: r.name || '', brand: r.brand || '', qty: r.qty || '', servingG: r.serving_g, per100: !!r.per100,
    vals: v, ing: r.ingredients || '', reviewed: (r.reviewed || r.created || '').slice(0, 10) };
}

// ── Open Food Facts contribution (only for labels whose sharer ticked the second box, only after approval) ──
// Uses one app account (Cloudflare secrets OFF_USER, OFF_PASSWORD), as Open Food Facts asks of apps. Only fields that
// are EMPTY on Open Food Facts are sent, so a reader's label never overwrites someone else's entry. Returns a short status.
const OFF_HOST = 'https://world.openfoodfacts.org';
const OFF_NUT = { kcal: ['energy-kcal', 'kcal', 1], protein: ['proteins', 'g', 1], carb: ['carbohydrates', 'g', 1], sugar: ['sugars', 'g', 1], fat: ['fat', 'g', 1],
  sodium: ['sodium', 'mg', 1], potassium: ['potassium', 'mg', 1], phosphorus: ['phosphorus', 'mg', 1] };

export async function sendToOff(env, row) {
  if (!env.OFF_USER || !env.OFF_PASSWORD) return 'not_set_up';
  const ua = 'Cibus/1.0 (renalcarematters.com)';
  let cur = {};
  try {
    const r = await fetch(`${OFF_HOST}/api/v2/product/${row.code}.json?fields=product_name,brands,quantity,serving_size,ingredients_text,nutriments`, { headers: { 'user-agent': ua }, signal: AbortSignal.timeout(10000) });
    if (r.ok) { const j = await r.json(); if (j && j.status === 1 && j.product) cur = j.product; }
    else if (r.status !== 404) return 'off_read_' + r.status;
  } catch (e) { return 'off_unreachable'; }
  const n = cur.nutriments || {};
  const f = new URLSearchParams({ code: row.code, user_id: env.OFF_USER, password: env.OFF_PASSWORD,
    app_name: 'Cibus', app_version: '1', comment: 'Label read from the pack by a Cibus reader (renalcarematters.com) and reviewed before sending' });
  let added = 0;
  const put = (k, v) => { if (v != null && v !== '') { f.set(k, String(v)); added++; } };
  if (!cur.product_name) put('product_name', row.name);
  if (!cur.brands) put('brands', row.brand);
  if (!cur.quantity) put('quantity', row.qty);
  if (row.ingredients && !cur.ingredients_text) { put('ingredients_text_en', row.ingredients); f.set('lang', 'en'); }
  const anyNut = Object.keys(n).some((k) => /_(100g|serving)$/.test(k));
  if (!anyNut && Object.keys(OFF_NUT).some((k) => row[k] != null)) {
    f.set('nutrition_data_per', row.per100 ? '100g' : 'serving');
    if (!row.per100 && row.serving_g && !cur.serving_size) put('serving_size', row.serving_g + ' g');
    for (const [k, [off, unit]] of Object.entries(OFF_NUT)) if (row[k] != null) { put('nutriment_' + off, row[k]); f.set('nutriment_' + off + '_unit', unit); }
  }
  if (!added) return 'nothing_missing';
  f.set('add_countries', 'Philippines');
  try {
    const r = await fetch(`${OFF_HOST}/cgi/product_jqm2.pl`, { method: 'POST', headers: { 'user-agent': ua, 'content-type': 'application/x-www-form-urlencoded' }, body: f, signal: AbortSignal.timeout(15000) });
    const j = await r.json().catch(() => ({}));
    return r.ok && j.status === 1 ? 'sent' : 'off_error_' + (j.status_verbose || r.status);
  } catch (e) { return 'off_unreachable'; }
}
