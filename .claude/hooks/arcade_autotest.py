#!/usr/bin/env python3
"""PostToolUse hook: after Claude edits a Renal Arcade file, run that game's test.

Reads the hook JSON on stdin. If the edited file belongs to a game that has a
test in tools/arcade/, runs it and, on failure, exits 2 so the output goes back
to Claude to fix. Files outside the Arcade are ignored (exit 0, no output).

Browser tests need Playwright. If it cannot be loaded, the test is skipped with
a note instead of failing. Set NODE_PATH if Playwright is installed globally
(the tests' own headers use NODE_PATH=/opt/npm-tools/node_modules).
"""
import json, os, socket, subprocess, sys, time
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])

# path prefix (relative to repo root) -> (test file, needs a static server, server path)
TESTS = [
    ("christmas-live/", "test_christmas.cjs", False, None),
    ("nephron-crossing/",     "test_crossing.cjs",        False, None),
    ("dry-weight-detective/", "test_detective_audio.cjs", False, None),
    ("nephron-runner/",       "test_runner_audio.cjs",    False, None),
    ("kasama/",               "test_kasama.cjs",          False, None),  # starts its own server
    ("palengke-plate/",       "test_palengke.cjs",        True,  "/palengke-plate/"),
    ("renal-arcade.html",     "test_landing.cjs",         True,  "/renal-arcade.html"),
    ("images/arcade/",        "test_landing.cjs",         True,  "/renal-arcade.html"),
]

def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    ti = data.get("tool_input") or {}
    fp = ti.get("file_path") or ti.get("notebook_path") or ""
    if not fp:
        return 0
    try:
        rel = Path(fp).resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return 0
    match = next((t for t in TESTS if rel.startswith(t[0])), None)
    if not match:
        return 0
    _, test, needs_server, url_path = match
    test_path = ROOT / "tools/arcade" / test
    if not test_path.exists():
        return 0

    env = dict(os.environ)
    if "NODE_PATH" not in env and Path("/opt/npm-tools/node_modules").exists():
        env["NODE_PATH"] = "/opt/npm-tools/node_modules"
    uses_browser = "playwright" in test_path.read_text(errors="ignore")
    if uses_browser:
        probe = subprocess.run(["node", "-e", "require('playwright')"], cwd=ROOT, env=env,
                               capture_output=True)
        if probe.returncode != 0:
            print(f"Arcade auto-test: skipped {test} (Playwright not found; set NODE_PATH).")
            return 0

    server = None
    if needs_server:
        s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
        server = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"],
                                  cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(0.8)
        env["ARCADE_URL"] = f"http://127.0.0.1:{port}{url_path}"
    try:
        r = subprocess.run(["node", str(test_path)], cwd=ROOT, env=env,
                           capture_output=True, text=True, timeout=200)
    except subprocess.TimeoutExpired:
        print(f"Arcade auto-test: {test} timed out after 200 s.", file=sys.stderr)
        return 2
    finally:
        if server:
            server.terminate()
    if r.returncode != 0:
        out = (r.stdout + r.stderr)[-4000:]
        print(f"Arcade auto-test FAILED: {test} (after editing {rel})\n{out}", file=sys.stderr)
        return 2
    print(f"Arcade auto-test passed: {test}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
