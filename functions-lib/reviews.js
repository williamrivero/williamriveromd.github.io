// Shared helpers for the site review API (Cloudflare Pages Functions, Nov 26 2026, Dr. Rivero).
// Storage: a private Cloudflare D1 database bound to the Pages project as REVIEWS_DB.
// Secret: REVIEWS_ADMIN_TOKEN (Pages > Settings > Variables and Secrets) guards approvals.
// Turnstile (Cloudflare's human check): TURNSTILE_SITE_KEY (public, sent to the page) and TURNSTILE_SECRET.
// Once TURNSTILE_SECRET is set, every submission must pass the check.
// Nothing is public until approved: the average counts approved ratings only; comments show only when approved.

export const SCHEMA = `CREATE TABLE IF NOT EXISTS reviews (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  created TEXT NOT NULL,
  stars INTEGER NOT NULL CHECK (stars BETWEEN 1 AND 5),
  a_ease INTEGER, a_design INTEGER, a_read INTEGER, a_nav INTEGER, a_content INTEGER, a_useful INTEGER, a_learn INTEGER,
  features TEXT,
  improve TEXT,
  comment TEXT,
  name TEXT,
  role TEXT,
  status TEXT NOT NULL DEFAULT 'pending',
  iph TEXT,
  page TEXT
)`;
// Aspects (optional, 1-5): ease of use, design (look and feel), readability, navigation, content quality, usefulness
// (worded "Clinical usefulness" for clinicians/students/staff, "Helps me understand and manage my condition" otherwise),
// learning value (Academy modules; asked only of clinicians, students and staff, or anyone who picks Academy).
export const ASPECTS = ["a_ease", "a_design", "a_read", "a_nav", "a_content", "a_useful", "a_learn"];
// "What do you like most?": up to 3 of these keys ("free" = the site being free to use). "improve" is private (admin only); "comment" is public once approved.
export const FEATURES = ["guides", "academy", "physiology", "atlas", "journal", "rounds", "videos", "calculators", "drugs", "scheduler", "interactions", "labs", "nutrition", "finder", "observatory", "handouts", "arcade", "languages", "listen", "offline", "newtools", "free", "other"];
// Readable names for the alert email (keep in step with the chip inputs in review.html, FEATURE_NAMES in
// visitor-reviews.html (the public results page, Dec 14 2026) and FEAT in review-admin.html).
export const FEATURE_NAMES = { guides: "Guides", academy: "Academy", physiology: "Physiology", atlas: "Atlas", journal: "Journal Club", rounds: "Renal Rounds", videos: "How-to videos", calculators: "Calculators", drugs: "Drug Index", scheduler: "Med Scheduler", interactions: "Interaction checker", labs: "Lab Interpreter", nutrition: "Nutrition tools", finder: "Kidney Care Finder", observatory: "Kidney Health Observatory", handouts: "Handouts and booklets", arcade: "Renal Arcade", languages: "Languages", listen: "Listen (read aloud)", offline: "Offline apps", newtools: "New sections and tools", free: "It's free", other: "Other" };
// Every submission starts 'pending' (Dr. Rivero, Nov 26 2026: ratings are validated too).
// status: 'pending' | 'approved' (rating counts, comment shown) | 'rating_only' (rating counts, comment hidden)
//         | 'rejected' (excluded from everything)
export const COUNTED = "status IN ('approved','rating_only')";

export const ROLES = ["patient", "family", "clinician", "staff", "student", "other"];

export function json(data, status = 200, extra = {}) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", ...extra },
  });
}

export async function db(env) {
  if (!env.REVIEWS_DB) return null;
  await env.REVIEWS_DB.prepare(SCHEMA).run();
  // Existing databases gain the quote fields without changing legacy consent (default: no).
  const columns = { ts_status: 'TEXT', ts_err: 'TEXT', quote_ok: 'INTEGER NOT NULL DEFAULT 0', quote_name: 'TEXT', featured: 'INTEGER NOT NULL DEFAULT 0' };
  const info = await env.REVIEWS_DB.prepare('PRAGMA table_info(reviews)').all();
  const existing = new Set((info.results || []).map((r) => r.name));
  for (const [name, type] of Object.entries(columns)) {
    if (existing.has(name)) continue;
    try { await env.REVIEWS_DB.prepare(`ALTER TABLE reviews ADD COLUMN ${name} ${type}`).run(); }
    catch (error) {
      // A concurrent first request may already have added it. Rethrow any other failure.
      const current = await env.REVIEWS_DB.prepare('PRAGMA table_info(reviews)').all();
      if (!(current.results || []).some((r) => r.name === name)) throw error;
    }
  }
  return env.REVIEWS_DB;
}

export async function hashIp(request, env) {
  const ip = request.headers.get("cf-connecting-ip") || "";
  const salt = env.REVIEWS_ADMIN_TOKEN || "rcm-reviews";
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(salt + "|" + ip));
  return Array.from(new Uint8Array(buf)).slice(0, 16).map((b) => b.toString(16).padStart(2, "0")).join("");
}

export function clean(s, max) {
  if (typeof s !== "string") return "";
  // drop control and invisible formatting characters (keep newlines); collapse runs of blank lines
  s = s.replace(/[\u0000-\u0009\u000B-\u001F\u007F\u200B-\u200F\u2028-\u202E\u2060\uFEFF]/g, "").replace(/\n{3,}/g, "\n\n").trim();
  return s.slice(0, max);
}

export function authorized(request, env) {
  const want = env.REVIEWS_ADMIN_TOKEN || "";
  const got = (request.headers.get("authorization") || "").replace(/^Bearer\s+/i, "");
  if (!want || got.length !== want.length) return false;
  let diff = 0;
  for (let i = 0; i < want.length; i++) diff |= want.charCodeAt(i) ^ got.charCodeAt(i);
  return diff === 0;
}

export async function turnstileOk(request, env, token) {
  // Returns { ok, codes }. codes are Turnstile's own error codes, sent back so a failure can be diagnosed.
  if (!env.TURNSTILE_SECRET) return { ok: true, codes: [] };     // not set up yet: rely on the other filters
  if (!token || typeof token !== "string") return { ok: false, codes: ["missing-token"] };
  const form = new FormData();
  form.append("secret", String(env.TURNSTILE_SECRET).trim());
  form.append("response", token);
  try {
    const r = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body: form, signal: AbortSignal.timeout(8000) });
    const j = await r.json();
    return { ok: !!j.success, codes: Array.isArray(j["error-codes"]) ? j["error-codes"].slice(0, 4) : [] };
  } catch (e) { return { ok: false, codes: ["verify-unreachable"] }; }
}

// Additive migrations tolerate concurrent first requests without hiding other failures.
export async function humanColumns(d, table, columns = ['ts_status', 'ts_err']) {
  for (const col of columns) {
    const info = await d.prepare(`PRAGMA table_info(${table})`).all();
    if ((info.results || []).some(r => r.name === col)) continue;
    try { await d.prepare(`ALTER TABLE ${table} ADD COLUMN ${col} TEXT`).run(); }
    catch (e) {
      const current = await d.prepare(`PRAGMA table_info(${table})`).all();
      if (!(current.results || []).some(r => r.name === col)) throw e;
    }
  }
}

export async function humanCheck(request, env, token, clientErr) {
  const err = clean(clientErr, 100).replace(/\s+/g, ' ');
  if (!env.TURNSTILE_SECRET) return { status: 'verified', codes: [], err };
  // A supplied token is always checked: a client error cannot override a rejected token.
  if (!token || typeof token !== 'string') return { status: 'unverified', codes: ['missing-token'], err: err || 'missing-token' };
  const ts = await turnstileOk(request, env, token);
  const ownFailure = ts.codes.some(c => ['invalid-input-secret', 'missing-input-secret', 'verify-unreachable'].includes(c));
  return { status: ts.ok ? (err ? 'unverified' : 'verified') : ownFailure ? 'unverified' : 'rejected',
    codes: ts.codes, err: err || ts.codes.join(',') };
}

// A shared ledger makes both daily limits atomic across reviews and private feedback.
// Retain reservations even after moderation/deletion, so deleting spam cannot reopen the cap.
export async function reserveSubmission(d, iph, status, scope = 'reviews') {
  await d.prepare(`CREATE TABLE IF NOT EXISTS human_submissions (
    id INTEGER PRIMARY KEY AUTOINCREMENT, created TEXT NOT NULL DEFAULT (datetime('now')),
    iph TEXT NOT NULL, ts_status TEXT NOT NULL, scope TEXT)`).run();
  await humanColumns(d, 'human_submissions', ['scope']);
  await d.prepare("DELETE FROM human_submissions WHERE created <= datetime('now','-1 day')").run();
  const unverified = status === 'unverified';
  const result = await d.prepare(`INSERT INTO human_submissions (iph, ts_status, scope)
    SELECT ?, ?, ? WHERE
      (SELECT COUNT(*) FROM human_submissions WHERE iph=? AND scope=? AND created > datetime('now','-1 day')) < 3
      AND (?=0 OR ((SELECT COUNT(*) FROM human_submissions WHERE iph=? AND ts_status='unverified' AND created > datetime('now','-1 day')) < 1
      AND (SELECT COUNT(*) FROM human_submissions WHERE ts_status='unverified' AND created > datetime('now','-1 day')) < 20))`)
    .bind(iph, status, scope, iph, scope, unverified ? 1 : 0, iph).run();
  return !!result.meta?.changes;
}
