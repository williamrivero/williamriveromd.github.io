#!/usr/bin/env python3
"""PreToolUse hook: ask before any `git push`.

Pushing to main deploys renalcarematters.com in 30-60 seconds, so every push
gets a confirmation prompt. Remove this hook from .claude/settings.json to
turn it off.
"""
import json, re, sys
try:
    cmd = (json.load(sys.stdin).get("tool_input") or {}).get("command", "")
except Exception:
    sys.exit(0)
if re.search(r"(^|[\s;&|(])git(\s+-C\s+\S+)?(\s+-c\s+\S+)*\s+push\b", cmd):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "ask",
        "permissionDecisionReason": "git push to main goes live on renalcarematters.com within a minute. Confirm?"}}))
sys.exit(0)
