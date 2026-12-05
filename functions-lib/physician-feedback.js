import { humanColumns } from './reviews.js';
// Private patient feedback. Never queried by any public review summary.
export const RATINGS = ['explained', 'listened', 'time', 'respect', 'decisions', 'overall'];
export const SETTINGS = ['Clinic', 'Dialysis unit', 'Hospital (inpatient)', 'Teleconsult', 'Other'];
export const RESPONDENTS = ['Patient', 'Family member or care partner'];
export async function feedbackDb(env) {
  const d = env.REVIEWS_DB;
  if (!d) return null;
  await d.prepare(`CREATE TABLE IF NOT EXISTS physician_feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT, created TEXT NOT NULL DEFAULT (datetime('now')),
    status TEXT NOT NULL DEFAULT 'new' CHECK(status IN ('new','read','replied')),
    setting TEXT NOT NULL, month TEXT, respondent TEXT NOT NULL,
    explained INTEGER, listened INTEGER, time INTEGER, respect INTEGER, decisions INTEGER,
    overall INTEGER NOT NULL CHECK(overall BETWEEN 1 AND 5), recommend TEXT,
    well TEXT, better TEXT, reply INTEGER NOT NULL DEFAULT 0, name TEXT, contact TEXT, iph TEXT
  )`).run();
  await humanColumns(d, 'physician_feedback');
  await d.prepare('CREATE INDEX IF NOT EXISTS physician_feedback_connection ON physician_feedback(iph, created)').run();
  // Enforce the notice on every API request, including configuration and admin reads.
  await d.prepare("DELETE FROM physician_feedback WHERE created <= datetime('now','-2 years')").run();
  return d;
}
