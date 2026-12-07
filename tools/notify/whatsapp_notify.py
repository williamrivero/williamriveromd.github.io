#!/usr/bin/env python3
"""WhatsApp digest and alerts for Dr. Rivero's own phone (never patients).

Runs in GitHub Actions (.github/workflows/whatsapp-notify.yml). Sends through the
WhatsApp Cloud API (Meta) with two approved Utility templates, so messages reach
the phone at any time (business-initiated messages need a template).

Modes
  digest           daily summary: What's new entries, pushes to main, failed
                   workflows / Cloudflare Pages builds, Cloudflare traffic
  check            hourly: alert on failed workflows, failed Cloudflare Pages
                   builds, or the live site not answering 200
  alert            send one alert (--title, --detail, --urgent for a voice note)
  setup-templates  submit the two templates to Meta for approval (once)

Secrets (GitHub Actions secrets; nothing personal is kept in the repo)
  WA_TOKEN            permanent System User access token
  WA_PHONE_NUMBER_ID  the sending business number's id
  WA_TO               Dr. Rivero's WhatsApp number, digits with country code
  WA_WABA_ID          WhatsApp Business Account id (setup-templates only)
  CF_API_TOKEN        optional, Cloudflare token with Zone Analytics: Read
  CF_ZONE_ID          optional, renalcarematters.com zone id
Without WA_TOKEN / WA_PHONE_NUMBER_ID / WA_TO the script prints what it would
send (with --dry-run it never sends).

Urgent alerts also get a voice note read by the site's Piper voice (Lessac by
default, VOICE=ryan for Ryan). WhatsApp only delivers free-form audio while the
24-hour chat window is open (you wrote to the business number in the last 24 h);
outside it the text alert still arrives and the voice note is skipped. The daily
digest's "Got it" button opens that window for the next 24 hours.

Standard library only (Python 3.10+).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REPO = os.environ.get("GITHUB_REPOSITORY", "williamrivero/williamriveromd.github.io")
SITE = "https://renalcarematters.com"
GRAPH = "https://graph.facebook.com/" + os.environ.get("WA_API_VERSION", "v23.0")
MANILA = dt.timezone(dt.timedelta(hours=8))
SELF_WORKFLOW = "whatsapp-notify.yml"
CF_PAGES_APP = "cloudflare-workers-and-pages"
HEALTH_PATHS = ["/", "/guides/", "/drugs/", "/updates"]

DIGEST_TEMPLATE = "rcm_daily_digest"
ALERT_TEMPLATE = "rcm_alert"
TEMPLATES = [
    {
        "name": DIGEST_TEMPLATE,
        "language": "en_US",
        "category": "UTILITY",
        "components": [{
            "type": "BODY",
            "text": ("Renal Care Matters daily digest for {{1}}.\n\n"
                     "What's new: {{2}}\n"
                     "Site changes: {{3}}\n"
                     "Traffic: {{4}}\n"
                     "Needs your attention: {{5}}\n\n"
                     "Tap Got it to keep urgent voice alerts on for the next 24 hours."),
            "example": {"body_text": [[
                "Mon, Dec 7",
                "3 entries: Kidney Care Finder: new how-to video; Drug Index: 12 new monographs",
                "14 pushes to main, all Cloudflare builds passed",
                "92,410 requests, 8,120 visitors, 41% cached, 312 not found, 0 server errors",
                "nothing",
            ]]},
        }, {
            "type": "BUTTONS",
            "buttons": [{"type": "QUICK_REPLY", "text": "Got it"}],
        }],
    },
    {
        "name": ALERT_TEMPLATE,
        "language": "en_US",
        "category": "UTILITY",
        "components": [{
            "type": "BODY",
            "text": ("Renal Care Matters alert: {{1}}.\n\n"
                     "Details: {{2}}\n\n"
                     "This is an automatic alert from your site's monitoring."),
            "example": {"body_text": [[
                "Cloudflare Pages build failed",
                "Commit 1a2b3c4 (Drug Index refresh) did not deploy. https://github.com/owner/repo/commit/1a2b3c4",
            ]]},
        }],
    },
]


# ---------------------------------------------------------------- helpers

def env(name: str) -> str:
    return os.environ.get(name, "").strip()


def http_json(url: str, *, method: str = "GET", headers: dict | None = None,
              body: dict | bytes | None = None, ctype: str | None = None, timeout: int = 30):
    data = None
    hdrs = dict(headers or {})
    if isinstance(body, dict):
        data = json.dumps(body).encode()
        hdrs["Content-Type"] = "application/json"
    elif body is not None:
        data = body
        if ctype:
            hdrs["Content-Type"] = ctype
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            return r.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as e:
        raw = e.read()
        try:
            return e.code, json.loads(raw)
        except Exception:
            return e.code, {"raw": raw[:500].decode("utf-8", "replace")}


def gh(path: str):
    hdrs = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    if env("GITHUB_TOKEN"):
        hdrs["Authorization"] = "Bearer " + env("GITHUB_TOKEN")
    status, data = http_json("https://api.github.com/repos/" + REPO + path, headers=hdrs)
    if status >= 400:
        raise RuntimeError(f"GitHub API {path}: HTTP {status}")
    return data


def iso(t: dt.datetime) -> str:
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_ts(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def one_line(text: str, limit: int) -> str:
    # Template parameters may not hold new lines, tabs or 4+ spaces in a row.
    text = " ".join(str(text).split())
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def plural(n: int, word: str) -> str:
    if n == 1:
        return f"1 {word}"
    return f"{n:,} " + (word + "es" if word.endswith(("sh", "ch", "s")) else word + "s")


# ---------------------------------------------------------------- sources

def failed_workflow_runs(since: dt.datetime) -> list[dict]:
    out = []
    data = gh(f"/actions/runs?status=failure&per_page=50&created=%3E%3D{iso(since - dt.timedelta(hours=6))}")
    for run in data.get("workflow_runs", []):
        if run.get("conclusion") != "failure":
            continue
        if run.get("path", "").endswith(SELF_WORKFLOW):
            continue
        done = parse_ts(run.get("updated_at") or run["created_at"])
        if done >= since:
            out.append(run)
    return out


def still_failing(runs: list[dict]) -> list[tuple[str, int, dict]]:
    """Group failed runs by workflow; keep a workflow only if its newest finished run failed."""
    groups: dict[int, list[dict]] = {}
    for r in runs:
        groups.setdefault(r["workflow_id"], []).append(r)
    out = []
    for wid, rs in groups.items():
        latest = None
        for r in gh(f"/actions/workflows/{wid}/runs?status=completed&per_page=10").get("workflow_runs", []):
            if r.get("conclusion") not in ("cancelled", "skipped"):
                latest = r
                break
        if latest and latest.get("conclusion") == "failure":
            out.append((rs[0].get("name", "A workflow"), len(rs), latest))
    return out


def main_commits(since: dt.datetime) -> list[dict]:
    return gh(f"/commits?sha=main&per_page=100&since={iso(since)}")


def failed_pages_builds(since: dt.datetime) -> list[tuple[dict, dict]]:
    out = []
    commits = gh(f"/commits?sha=main&per_page=25&since={iso(since - dt.timedelta(hours=1))}")
    for c in commits:
        runs = gh(f"/commits/{c['sha']}/check-runs?per_page=50").get("check_runs", [])
        for run in runs:
            if (run.get("app") or {}).get("slug") != CF_PAGES_APP:
                continue
            if run.get("conclusion") not in ("failure", "timed_out"):
                continue
            done = parse_ts(run.get("completed_at") or run.get("started_at"))
            if done >= since:
                out.append((c, run))
    return out


def site_health() -> list[str]:
    problems = []
    for path in HEALTH_PATHS:
        status = None
        for _ in range(2):  # one retry before calling it down
            try:
                req = urllib.request.Request(SITE + path, headers={"User-Agent": "rcm-monitor"})
                with urllib.request.urlopen(req, timeout=25) as r:
                    status = r.status
            except urllib.error.HTTPError as e:
                status = e.code
            except Exception as e:  # DNS, TLS, timeout
                status = type(e).__name__
            if status == 200:
                break
            subprocess.run(["sleep", "20"])
        if status != 200:
            problems.append(f"{path} answered {status}")
    return problems


def whats_new(day: dt.date) -> list[dict]:
    try:
        with open(os.path.join(ROOT, "data", "site-updates.json"), encoding="utf-8") as f:
            entries = json.load(f).get("entries", [])
    except Exception:
        return []
    return [e for e in entries if e.get("date") == day.isoformat()]


def cloudflare_day(day: dt.date) -> str | None:
    token, zone = env("CF_API_TOKEN"), env("CF_ZONE_ID")
    if not (token and zone):
        return None
    query = """query($zone: String!, $day: Date!) {
      viewer { zones(filter: {zoneTag: $zone}) {
        httpRequests1dGroups(limit: 1, filter: {date: $day}) {
          sum { requests cachedRequests pageViews
                responseStatusMap { edgeResponseStatus requests } }
          uniq { uniques }
        } } } }"""
    status, data = http_json(
        "https://api.cloudflare.com/client/v4/graphql", method="POST",
        headers={"Authorization": "Bearer " + token},
        body={"query": query, "variables": {"zone": zone, "day": day.isoformat()}})
    try:
        g = data["data"]["viewer"]["zones"][0]["httpRequests1dGroups"][0]
    except Exception:
        return f"Cloudflare analytics unavailable (HTTP {status})"
    s, req = g["sum"], g["sum"]["requests"] or 0
    by = {}
    for row in s.get("responseStatusMap") or []:
        k = row["edgeResponseStatus"] // 100
        by[k] = by.get(k, 0) + row["requests"]
    cached = round(100 * (s.get("cachedRequests") or 0) / req) if req else 0
    nf = sum(r["requests"] for r in s.get("responseStatusMap") or [] if r["edgeResponseStatus"] == 404)
    return (f"{req:,} requests, {g['uniq']['uniques']:,} visitors, {s.get('pageViews') or 0:,} page views, "
            f"{cached}% cached, {nf:,} not found, {by.get(5, 0):,} server errors")


# ---------------------------------------------------------------- WhatsApp

def wa_ready() -> bool:
    return all(env(k) for k in ("WA_TOKEN", "WA_PHONE_NUMBER_ID", "WA_TO"))


def wa_post(payload: dict, dry: bool) -> tuple[bool, dict]:
    if dry or not wa_ready():
        why = "dry run" if dry else "WhatsApp secrets not set"
        shown = json.loads(json.dumps(payload))
        shown["to"] = "<WA_TO>"
        print(f"[{why}] would send:\n" + json.dumps(shown, indent=1, ensure_ascii=False))
        return True, {}
    status, data = http_json(
        f"{GRAPH}/{env('WA_PHONE_NUMBER_ID')}/messages", method="POST",
        headers={"Authorization": "Bearer " + env("WA_TOKEN")}, body=payload)
    ok = status < 300 and bool(data.get("messages"))
    if not ok:
        err = data.get("error", {})
        print(f"WhatsApp send failed: HTTP {status} code {err.get('code')} {err.get('message')}", file=sys.stderr)
    return ok, data


def send_template(name: str, params: list[str], dry: bool) -> bool:
    payload = {
        "messaging_product": "whatsapp",
        "to": env("WA_TO") or "<WA_TO>",
        "type": "template",
        "template": {
            "name": name,
            "language": {"code": "en_US"},
            "components": [{"type": "body",
                            "parameters": [{"type": "text", "text": p} for p in params]}],
        },
    }
    ok, _ = wa_post(payload, dry)
    return ok


def piper_voice_note(text: str) -> str | None:
    """Speak text with Piper (model fetched by the workflow), return an OGG/Opus path."""
    voice = (env("VOICE") or "lessac").lower()
    model_dir = env("PIPER_DIR") or "/tmp/piper"
    model = os.path.join(model_dir, f"en_US-{voice}-medium.onnx")
    if not os.path.exists(model):
        # Fetched only when an urgent alert needs it (same models the site's Listen player uses).
        base = f"https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/en/en_US/{voice}/medium/"
        try:
            os.makedirs(model_dir, exist_ok=True)
            subprocess.run([sys.executable, "-m", "pip", "install", "-q", "piper-tts==1.*"],
                           check=True, timeout=300)
            for name in (os.path.basename(model), os.path.basename(model) + ".json"):
                urllib.request.urlretrieve(base + name, os.path.join(model_dir, name))
        except Exception as e:
            print(f"Could not set up the {voice} voice ({e}); text alert only.", file=sys.stderr)
            return None
    wav, ogg = "/tmp/rcm-alert.wav", "/tmp/rcm-alert.ogg"
    try:
        if subprocess.run(["which", "ffmpeg"], capture_output=True).returncode != 0:
            subprocess.run("sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg",
                           shell=True, check=True, capture_output=True, timeout=300)
        subprocess.run([sys.executable, "-m", "piper", "-m", model, "-f", wav],
                       input=text.encode(), check=True, capture_output=True, timeout=180)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1",
                        "-c:a", "libopus", "-b:a", "32k", ogg], check=True, timeout=120)
    except Exception as e:
        print(f"Voice note failed ({e}); text alert only.", file=sys.stderr)
        return None
    return ogg


def send_voice_note(path: str, dry: bool) -> bool:
    if dry or not wa_ready():
        print(f"[{'dry run' if dry else 'WhatsApp secrets not set'}] would upload and send voice note {path} "
              f"({os.path.getsize(path):,} bytes)")
        return True
    boundary = uuid.uuid4().hex
    with open(path, "rb") as f:
        audio = f.read()
    parts = []
    for k, v in (("messaging_product", "whatsapp"), ("type", "audio/ogg")):
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    parts.append((f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="alert.ogg"\r\n'
                  f"Content-Type: audio/ogg\r\n\r\n").encode() + audio + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    status, data = http_json(
        f"{GRAPH}/{env('WA_PHONE_NUMBER_ID')}/media", method="POST",
        headers={"Authorization": "Bearer " + env("WA_TOKEN")}, body=b"".join(parts),
        ctype=f"multipart/form-data; boundary={boundary}", timeout=60)
    media_id = data.get("id")
    if not media_id:
        print(f"Voice note upload failed: HTTP {status}", file=sys.stderr)
        return False
    ok, resp = wa_post({"messaging_product": "whatsapp", "to": env("WA_TO"), "type": "audio",
                        "audio": {"id": media_id, "voice": True}}, dry)
    if not ok and resp.get("error", {}).get("code") == 131047:
        print("Chat window closed (no message from you in 24 h): voice note not delivered.", file=sys.stderr)
    return ok


def send_alert(title: str, detail: str, urgent: bool, dry: bool) -> bool:
    ok = send_template(ALERT_TEMPLATE, [one_line(title, 120), one_line(detail, 700)], dry)
    if urgent:
        path = piper_voice_note(f"Renal Care Matters alert. {title}. {detail}")
        if path:
            send_voice_note(path, dry)
    return ok


# ---------------------------------------------------------------- modes

def run_digest(dry: bool) -> int:
    now = dt.datetime.now(dt.timezone.utc)
    since = now - dt.timedelta(hours=24)
    yday = (now.astimezone(MANILA) - dt.timedelta(days=1)).date()
    label = yday.strftime("%a, %b ") + str(yday.day)

    new = whats_new(yday)
    if new:
        titles = "; ".join(e.get("title", "") for e in new[:3])
        more = f"; and {len(new) - 3} more" if len(new) > 3 else ""
        p_new = f"{len(new)} {'entry' if len(new) == 1 else 'entries'}: {titles}{more}"
    else:
        p_new = "no new entries"

    commits = main_commits(since)
    bots = sum(1 for c in commits if (c.get("author") or {}).get("type") == "Bot"
               or "[bot]" in (c.get("commit", {}).get("author", {}).get("name") or ""))
    pages_fail = failed_pages_builds(since)
    wf_fail = failed_workflow_runs(since)
    p_changes = (f"{len(commits)}+ pushes" if len(commits) >= 100 else plural(len(commits), "push")) + " to main"
    if bots:
        p_changes += f" ({bots} automatic)"
    p_changes += (", all Cloudflare builds passed" if not pages_fail
                  else f", {plural(len(pages_fail), 'Cloudflare build')} failed")

    p_traffic = cloudflare_day(yday) or "add the Cloudflare token to include traffic"

    needs = []
    if pages_fail:
        needs.append(f"{plural(len(pages_fail), 'failed deploy')}")
    for name, n, _ in still_failing(wf_fail):
        needs.append(f"{name} is failing ({plural(n, 'failed run')} in 24 h)")
    down = site_health()
    if down:
        needs.append("site check: " + ", ".join(down))
    p_needs = "; ".join(needs) or "nothing"

    params = [label, one_line(p_new, 300), one_line(p_changes, 200),
              one_line(p_traffic, 200), one_line(p_needs, 250)]
    return 0 if send_template(DIGEST_TEMPLATE, params, dry) else 1


def previous_check_time(default: dt.datetime) -> dt.datetime:
    """Start of the last finished scheduled run of this workflow, so no event is alerted twice."""
    try:
        runs = gh(f"/actions/workflows/{SELF_WORKFLOW}/runs?event=schedule&status=completed&per_page=10")
        this = env("GITHUB_RUN_ID")
        for r in runs.get("workflow_runs", []):
            if str(r["id"]) != this:
                return max(parse_ts(r["run_started_at"] or r["created_at"]), default - dt.timedelta(hours=6))
    except Exception as e:
        print(f"Could not read earlier runs ({e}); using the default window.", file=sys.stderr)
    return default


def run_check(dry: bool) -> int:
    now = dt.datetime.now(dt.timezone.utc)
    since = previous_check_time(now - dt.timedelta(minutes=65))
    sent = 0
    for commit, run in failed_pages_builds(since):
        msg = commit["commit"]["message"].splitlines()[0]
        send_alert("Cloudflare Pages build failed",
                   f"Commit {commit['sha'][:7]} ({msg}) did not deploy. {run.get('details_url') or commit['html_url']}",
                   urgent=True, dry=dry)
        sent += 1
    for name, n, latest in still_failing(failed_workflow_runs(since)):
        send_alert(f"{name} is failing",
                   f"{plural(n, 'failed run')} since the last check; the latest ended "
                   f"{parse_ts(latest['updated_at']).astimezone(MANILA):%b %d %H:%M} Manila time. {latest['html_url']}",
                   urgent=False, dry=dry)
        sent += 1
    down = site_health()
    if down:
        send_alert("renalcarematters.com is not answering",
                   "Checked twice from GitHub: " + ", ".join(down) + ".", urgent=True, dry=dry)
        sent += 1
    print(f"Checked events since {iso(since)}: {sent} alert(s).")
    return 0


def run_setup_templates(dry: bool) -> int:
    waba, token = env("WA_WABA_ID"), env("WA_TOKEN")
    if dry or not (waba and token):
        print("[dry run or WA_WABA_ID/WA_TOKEN not set] would submit:\n" + json.dumps(TEMPLATES, indent=1))
        return 0
    rc = 0
    for t in TEMPLATES:
        status, data = http_json(f"{GRAPH}/{waba}/message_templates", method="POST",
                                 headers={"Authorization": "Bearer " + token}, body=t)
        if status < 300:
            print(f"{t['name']}: submitted, status {data.get('status')}, category {data.get('category')}")
        else:
            err = data.get("error", {})
            print(f"{t['name']}: HTTP {status} {err.get('error_user_msg') or err.get('message')}")
            rc = 1
    return rc


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["digest", "check", "alert", "setup-templates", "voice-sample"])
    ap.add_argument("--title", default="Test alert")
    ap.add_argument("--detail", default="This is a test of the WhatsApp alert.")
    ap.add_argument("--urgent", action="store_true", help="also send a Piper voice note")
    ap.add_argument("--dry-run", action="store_true", help="print, never send")
    a = ap.parse_args()
    if a.mode == "digest":
        return run_digest(a.dry_run)
    if a.mode == "check":
        return run_check(a.dry_run)
    if a.mode == "alert":
        return 0 if send_alert(a.title, a.detail, a.urgent, a.dry_run) else 1
    if a.mode == "voice-sample":
        # Writes /tmp/voice-samples/<voice>.ogg and .mp3 for listening; sends nothing.
        import shutil
        os.makedirs("/tmp/voice-samples", exist_ok=True)
        for v in ("lessac", "ryan"):
            os.environ["VOICE"] = v
            path = piper_voice_note(f"Renal Care Matters alert. {a.title}. {a.detail}")
            if not path:
                return 1
            shutil.copy(path, f"/tmp/voice-samples/{v}.ogg")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/rcm-alert.wav",
                            "-ac", "1", "-b:a", "96k", f"/tmp/voice-samples/{v}.mp3"], check=True)
        return 0
    return run_setup_templates(a.dry_run)


if __name__ == "__main__":
    sys.exit(main())
