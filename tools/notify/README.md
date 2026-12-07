# WhatsApp digest and alerts (to Dr. Rivero only)

`.github/workflows/whatsapp-notify.yml` runs `whatsapp_notify.py`:

| When | What |
|---|---|
| 7:00 AM Manila, daily | Digest: yesterday's What's new entries, pushes to main, Cloudflare Pages build results, traffic (with the Cloudflare token), anything failing |
| Every hour | Alert if a Cloudflare Pages build failed, a workflow is still failing, or the site does not answer 200 |
| Manual (Actions tab, Run workflow) | Send a test alert, a digest now, or submit the templates |

Failed deploys and site outages are urgent: they also get a voice note read by the site's Piper voice
(Lessac by default; Ryan in the manual run). WhatsApp only delivers a voice note while the chat is open
(you sent the business number anything in the last 24 hours). Tapping **Got it** on the morning digest
opens it for the day. When the chat is closed, the text alert still arrives.

Patients are never messaged: the only recipient is the `WA_TO` secret.

## Cost

Meta charges per delivered Utility template: about US$0.011 each to a Philippine number (rate card of
Oct 1 2026). A digest a day plus a few alerts is about US$0.40 a month. Voice notes are service
messages; each business number gets 1,000 free a month. GitHub Actions is free for this public repo.

## Setup (one time)

1. **Meta business portfolio + WhatsApp app.** At developers.facebook.com create an app of type
   Business, add the WhatsApp product, and add a payment method to the WhatsApp Business Account.
2. **Sending number.** It must be a number that is not your personal WhatsApp (a spare SIM or a
   landline that can receive a verification call or SMS). Meta's free test number also works for
   setup. Add your own WhatsApp number as a recipient and verify it with the code Meta sends.
3. **Permanent token.** Business settings, System users, add an admin system user, assign the app and
   the WhatsApp account, generate a token with `whatsapp_business_messaging` and
   `whatsapp_business_management`, no expiry.
4. **GitHub secrets** (repo Settings, Secrets and variables, Actions):
   `WA_TOKEN`, `WA_PHONE_NUMBER_ID`, `WA_WABA_ID`, `WA_TO` (your number, digits only with 63, for
   example 639171234567). Optional: `CF_API_TOKEN` (Zone Analytics: Read) and `CF_ZONE_ID`.
5. **Templates.** Actions, WhatsApp digest and alerts, Run workflow, mode `setup-templates`. Meta
   usually approves Utility templates within minutes to a day (WhatsApp Manager shows the status).
6. **Test.** Run workflow, mode `alert`, tick urgent, then mode `digest`.

Until the secrets exist every run is a dry run that prints what it would send.

## Alerts from Claude threads

A thread that needs a decision can send an alert:

```bash
gh api -X POST repos/williamrivero/williamriveromd.github.io/actions/workflows/whatsapp-notify.yml/dispatches \
  -f ref=main -f 'inputs[mode]=alert' -f 'inputs[title]=A thread needs your decision' \
  -f 'inputs[detail]=Short description, no patient details'
```
