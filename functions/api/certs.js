// GET  /api/certs            -> { ready: true, turnstile: <site key or null> }  (503 when the database is not bound)
// GET  /api/certs?c=<code>   -> the certificate record for /verify (404 when unknown)
// GET  /api/certs?stats=1    -> { issued: <count of valid certificates> } for the homepage (a number only, no names)
// POST /api/certs            -> register a certificate: {name, track, exam, modules, score, total, exam_min, study_min,
//                               turnstile, website (honeypot)} -> { code, issued }
import { db, json, hashIp, clean, humanCheck, PASS, manilaDate, newCode, publicRecord } from "../../functions-lib/certs.js";
import { sendAlert, ADMIN_URL } from "../../functions-lib/notify.js";

import { validateCurriculum } from "../../functions-lib/curriculum.js";

const CODE_RE = /^RCA-[A-Z]{1,4}-\d{6}-[0-9A-F]{8}$/;

export async function onRequestGet({ request, env }) {
  const d = await db(env);
  if (!d) return json({ error: "not_configured" }, 503);
  const q = new URL(request.url).searchParams;
  if (q.get("stats")) {
    const r = await d.prepare("SELECT COUNT(*) AS n FROM certificates WHERE status='valid'").first();
    return json({ issued: (r && r.n) || 0 }, 200, { "cache-control": "public, max-age=300" });
  }
  const c = (q.get("c") || "").trim().toUpperCase();
  if (!c) return json({ ready: true, turnstile: env.TURNSTILE_SITE_KEY || null });
  if (!CODE_RE.test(c)) return json({ error: "not_found" }, 404);
  const r = await d.prepare("SELECT * FROM certificates WHERE code=?").bind(c).first();
  if (!r) return json({ error: "not_found" }, 404);
  return json(publicRecord(r));
}

function int(v, lo, hi) {
  const n = Number(v);
  return Number.isInteger(n) && n >= lo && n <= hi ? n : null;
}

export async function onRequestPost(context) {
  const { request, env } = context;
  const d = await db(env);
  if (!d) return json({ error: "not_configured" }, 503);
  let b;
  try { b = await request.json(); } catch (e) { return json({ error: "bad_request" }, 400); }
  if (b.website) return json({ error: "bad_request" }, 400);                 // honeypot
  if (String(b.exam || "").startsWith("custom-") && !b.curriculum) return json({error:"curriculum"},400);
  let custom = null;
  if (b.curriculum || b.exam === "custom-curriculum") {
    try { custom = await validateCurriculum(b); } catch(e) { return json({error:e.message || "curriculum"},400); }
    b = {...b,track:custom.track,exam:custom.exam,score:custom.score,total:custom.total,modules:custom.modules,modules_passed:custom.modules,active_min:custom.active_min,exam_min:custom.exam_min,study_min:custom.study_min};
  }
  const name = clean(b.name, 70).replace(/\s+/g, " ");
  const track = clean(b.track, 120).replace(/\s+/g, " ");
  const exam = clean(b.exam, 120);
  if (name.length < 2 || !track || !/^[a-z0-9-]+-final-exam$/.test(exam)) return json({ error: "bad_request" }, 400);
  if (/https?:\/\/|www\.|[<>]/i.test(name + track)) return json({ error: "bad_request" }, 400);
  const score = int(b.score, 0, custom ? 5000 : 500), total = int(b.total, 1, custom ? 5000 : 500);
  if (score == null || total == null || score > total || score / total < PASS) return json({ error: "not_passed" }, 400);
  const modules = int(b.modules, 0, 200), modulesPassed = int(b.modules_passed, 0, 200), activeMin = int(b.active_min, 0, 100000), examMin = int(b.exam_min, 0, custom ? 5000 : 1440), studyMin = int(b.study_min, 0, 100000);
  if (modules && (modulesPassed == null || modulesPassed < modules)) return json({ error: "modules" }, 400);
  const ts = await humanCheck(request, env, b.turnstile, b.ts_err);
  if (ts.status === 'rejected') return json({ error: "human_check", codes: ts.codes }, 403);
  const iph = await hashIp(request, env);
  const recent = await d.prepare("SELECT COUNT(*) AS n FROM certificates WHERE iph=? AND created > datetime('now','-1 day')").bind(iph).first();
  if (recent && recent.n >= 10) return json({ error: "limit" }, 429);
  // Same person, same track, same day and result: hand back the existing code instead of a new one.
  const issued = manilaDate();
  const status = ts.status === 'unverified' ? 'pending' : 'valid';
  if (custom) custom.snapshot.completed_late = !!custom.assignment.completeBy && issued > custom.assignment.completeBy;
  const same = await d.prepare("SELECT code, status FROM certificates WHERE name=? AND exam=? AND issued=? AND score=? AND total=? AND status IN ('valid','pending') ORDER BY status DESC LIMIT 1")
    .bind(name, exam, issued, score, total).first();
  if (same) return json({ code: same.code, issued, status: same.status });
  for (let i = 0; i < 4; i++) {
    const code = newCode(track, issued);
    try {
      await d.prepare(`INSERT INTO certificates (code, created, issued, name, track, exam, modules, modules_passed, active_min, score, total, exam_min, study_min, status, iph, curriculum, ts_status, ts_err)
          VALUES (?, datetime('now'), ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`)
        .bind(code, issued, name, track, exam, modules, modulesPassed, activeMin, score, total, examMin, studyMin, status, iph, custom ? JSON.stringify(custom.snapshot) : null, ts.status, ts.err || null).run();
      sendAlert(context, `Certificate ${status === "pending" ? "pending verification" : "issued"}: ${name}, ${track}`, [
        `Human check: ${ts.status}${ts.err ? " (" + ts.err + ")" : ""}`,
        status === "pending" ? `${name} requested a certificate; manual verification is required before issuance.` : `${name} earned a certificate of completion.`,
        `Track: ${track}`, `Score: ${score}/${total} (${Math.round(score / total * 100)}%)`,
        modules ? `Module quizzes passed: ${modulesPassed}/${modules}` : "",
        examMin != null ? `Exam time: ${examMin} min` : "", activeMin ? `Time on module pages: ${activeMin} min` : "",
        `Code: ${code} · Issued ${issued}`,
        `\nVerify page: https://renalcarematters.com/verify?c=${code}`,
        `Revoke if needed (Certificates tab): ${ADMIN_URL}`,
      ]);
      return json({ code, issued, status });
    } catch (e) { /* code collision: try another */ }
  }
  return json({ error: "server" }, 500);
}
