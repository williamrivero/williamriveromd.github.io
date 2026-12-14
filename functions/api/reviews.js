// GET  /api/reviews  -> public summary of APPROVED ratings: average, count, distribution, approved comments (shown on /visitor-reviews)
// GET  /api/reviews?form=1 -> only the human-check key, for the rating form on /review
// POST /api/reviews  -> submit a rating (1-5) with an optional comment, name and role; held for approval
import { db, json, hashIp, clean, ROLES, humanCheck, reserveSubmission, COUNTED, ASPECTS, FEATURES, FEATURE_NAMES } from "../../functions-lib/reviews.js";
import { sendAlert, ADMIN_URL } from "../../functions-lib/notify.js";

export async function onRequestGet({ env, request }) {
  const d = await db(env);
  if (!d) return json({ error: "not_configured" }, 503);
  // ?form=1: the rating form needs only the human-check key. It never receives averages, counts or comments,
  // so a new rating is not anchored by earlier ones (Dec 14 2026, Dr. Rivero). Results: /visitor-reviews.
  if (new URL(request.url).searchParams.get('form') === '1') return json({ turnstile: env.TURNSTILE_SITE_KEY || null });
  if (new URL(request.url).searchParams.get('featured') === '1') {
    const quotes = await d.prepare("SELECT comment AS text, COALESCE(quote_name,'') AS quote_name, substr(created,1,10) AS date FROM reviews WHERE featured=1 AND quote_ok=1 AND status='approved' AND trim(COALESCE(comment,''))<>'' ORDER BY id DESC LIMIT 12").all();
    return json({ quotes: quotes.results || [] });
  }
  const agg = await d.prepare(`SELECT stars, COUNT(*) AS n FROM reviews WHERE ${COUNTED} GROUP BY stars`).all();
  const dist = [0, 0, 0, 0, 0];
  let count = 0, sum = 0;
  for (const r of agg.results || []) { dist[r.stars - 1] = r.n; count += r.n; sum += r.n * r.stars; }
  const asp = await d.prepare(`SELECT ${ASPECTS.map((k) => `AVG(${k}) AS ${k}, COUNT(${k}) AS n_${k}`).join(", ")} FROM reviews WHERE ${COUNTED}`).first() || {};
  const aspects = {};
  for (const k of ASPECTS) aspects[k] = { average: asp[k] == null ? null : Math.round(asp[k] * 10) / 10, count: asp["n_" + k] || 0 };
  const featRows = await d.prepare(`SELECT features FROM reviews WHERE ${COUNTED} AND features IS NOT NULL`).all();
  const features = {};
  for (const r of featRows.results || []) for (const f of String(r.features).split(",")) if (FEATURES.includes(f)) features[f] = (features[f] || 0) + 1;
  const rows = await d.prepare(
    "SELECT stars, comment, name, role, substr(created,1,10) AS date FROM reviews WHERE status='approved' AND comment IS NOT NULL ORDER BY id DESC LIMIT 60"
  ).all();
  return json({
    count,
    average: count ? Math.round((sum / count) * 10) / 10 : null,
    distribution: dist,
    aspects,
    features,
    turnstile: env.TURNSTILE_SITE_KEY || null,
    comments: (rows.results || []).map((r) => ({ stars: r.stars, text: r.comment, name: r.name || "", role: r.role || "", date: r.date })),
  }, 200, { "cache-control": "public, max-age=60" });
}

export async function onRequestPost(context) {
  const { request, env } = context;
  const d = await db(env);
  if (!d) return json({ error: "not_configured" }, 503);
  let body;
  try { body = await request.json(); } catch (e) { return json({ error: "bad_request" }, 400); }
  if (body.website) return json({ ok: true });                       // honeypot: quietly ignore bots
  if (!Number.isFinite(body.elapsed) || body.elapsed < 2500) return json({ error: "too_fast" }, 429);
  const stars = Number(body.stars);
  if (!Number.isInteger(stars) || stars < 1 || stars > 5) return json({ error: "stars" }, 400);
  const comment = clean(body.comment, 1000);
  const name = clean(body.name, 60).replace(/\n/g, " ");
  if (body.quote_name != null && (typeof body.quote_name !== 'string' || body.quote_name.length > 60)) return json({ error: 'quote_name' }, 400);
  const quoteOk = body.quote_ok === true || body.quote_ok === 1 ? 1 : 0;
  const quoteName = clean(body.quote_name, 60).replace(/\n/g, ' ');
  if (/https?:\/\/|www\./i.test(quoteName)) return json({ error: 'links' }, 400);
  const role = ROLES.includes(body.role) ? body.role : "";
  const page = clean(body.page, 200);
  const improve = clean(body.improve, 1000);
  const asp = {};
  for (const k of ASPECTS) {
    const v = body.aspects && body.aspects[k] != null ? Number(body.aspects[k]) : null;
    if (v != null && !(Number.isInteger(v) && v >= 1 && v <= 5)) return json({ error: "aspects" }, 400);
    asp[k] = v;
  }
  const feats = (Array.isArray(body.features) ? body.features : []).filter((f) => FEATURES.includes(f));
  const features = [...new Set(feats)].slice(0, 3).join(",");
  if (/https?:\/\/|www\./i.test(comment + " " + name + " " + improve)) return json({ error: "links" }, 400);
  const ts = await humanCheck(request, env, body.turnstile, body.ts_err);
  if (ts.status === 'rejected') return json({ error: "human_check", codes: ts.codes }, 403);
  const iph = await hashIp(request, env);
  if (!await reserveSubmission(d, iph, ts.status)) return json({ error: 'limit', message: 'Today’s submission limit has been reached. Please try again tomorrow.' }, 429);
  const recent = await d.prepare("SELECT COUNT(*) AS n FROM reviews WHERE iph=? AND created > datetime('now','-1 day')").bind(iph).first();
  if (recent && recent.n >= 3) return json({ error: "limit" }, 429);
  await d.prepare(`INSERT INTO reviews (created, stars, ${ASPECTS.join(", ")}, features, improve, comment, name, role, status, iph, page, quote_ok, quote_name, ts_status, ts_err)
      VALUES (datetime('now'), ${["?", ...ASPECTS.map(() => "?"), "?", "?", "?", "?", "?"].join(", ")}, 'pending', ?, ?, ?, ?, ?, ?)`)
    .bind(stars, ...ASPECTS.map((k) => asp[k]), features || null, improve || null, comment || null, name || null, role || null, iph, page || null, quoteOk, quoteOk ? quoteName || null : null, ts.status, ts.err || null).run();
  sendAlert(context, `New ${stars}-star rating waiting for approval`, [
    `Human check: ${ts.status}${ts.err ? " (" + ts.err + ")" : ""}`,
    `Stars: ${"★".repeat(stars)}${"☆".repeat(5 - stars)} (${stars}/5)`,
    name ? `Name: ${name}` : "", role ? `Role: ${role}` : "", page ? `Page: ${page}` : "",
    features ? `Likes most: ${features.split(",").map((f) => FEATURE_NAMES[f] || f).join(", ")}` : "",
    comment ? `\nComment:\n${comment}` : "", improve ? `\nWhat to improve (private):\n${improve}` : "",
    `\nApprove or reject it: ${ADMIN_URL}`,
  ]);
  return json({ ok: true });
}
