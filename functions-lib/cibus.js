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
