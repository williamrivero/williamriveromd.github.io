// Email alerts for the site owner (Dr. Rivero, Nov 29 2026): one email per new rating (held for approval) and per newly
// issued Academy certificate, sent through Resend (https://resend.com). Quietly does nothing until the Pages project has:
//   RESEND_API_KEY  (secret)   the Resend API key
//   ALERT_EMAIL     (variable) where alerts go, e.g. williamrivero@gmail.com
//   ALERT_FROM      (variable, optional) a sender on a domain verified in Resend, e.g. "Renal Care Matters <alerts@renalcarematters.com>".
//                   Without it, Resend's test sender is used, which only delivers to the Resend account's own email.
// Sent in the background (context.waitUntil), so a slow or failed email never delays or breaks the visitor's request.
export const ADMIN_URL = "https://renalcarematters.com/review-admin";

export function sendAlert(context, subject, lines) {
  const env = context.env || {};
  if (!env.RESEND_API_KEY || !env.ALERT_EMAIL) return;
  const body = {
    from: env.ALERT_FROM || "Renal Care Matters <onboarding@resend.dev>",
    to: String(env.ALERT_EMAIL).split(",").map((s) => s.trim()).filter(Boolean),
    subject,
    text: lines.filter((l) => l != null && l !== "").join("\n"),
  };
  const p = fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { "content-type": "application/json", authorization: "Bearer " + env.RESEND_API_KEY },
    body: JSON.stringify(body),
  }).catch(() => {});
  if (context.waitUntil) context.waitUntil(p);
}
