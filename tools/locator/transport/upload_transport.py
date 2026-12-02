#!/usr/bin/env python3
"""Upload the dated transport archive using the Keychain token; never log credentials.
Run after build_transport.py. Optional CLOUDFLARE_ACCOUNT_ID avoids account discovery.
Install wrangler locally: npm install --prefix work/transport --cache work/transport/npm-cache wrangler
"""
import json
import os
from pathlib import Path
import subprocess
import urllib.request

ROOT = Path(__file__).resolve().parents[3]


def main():
    manifest = json.loads((ROOT / 'kidney-centers/data/transport/manifest.json').read_text())
    name = manifest['tiles'].rsplit('/', 1)[1]
    archive = ROOT / 'work/transport' / name
    if not archive.is_file():
        raise SystemExit('Build the transport archive first.')
    secret = subprocess.run(['security', 'find-generic-password', '-s', 'renalcarematters.r2-tiles', '-w'],
                            capture_output=True, text=True)
    if secret.returncode:
        raise SystemExit('Keychain access unavailable. Run this command on the authorized Mac.')
    token = secret.stdout.strip()
    env = os.environ.copy()
    env['CLOUDFLARE_API_TOKEN'] = token
    if not env.get('CLOUDFLARE_ACCOUNT_ID'):
        request = urllib.request.Request('https://api.cloudflare.com/client/v4/accounts',
                                         headers={'Authorization': 'Bearer ' + token})
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                accounts = json.load(response)['result']
        except Exception:
            raise SystemExit('Account discovery unavailable. Set CLOUDFLARE_ACCOUNT_ID and retry.') from None
        if len(accounts) != 1:
            raise SystemExit('Set CLOUDFLARE_ACCOUNT_ID to the tiles bucket account and retry.')
        env['CLOUDFLARE_ACCOUNT_ID'] = accounts[0]['id']
    env['XDG_CONFIG_HOME'] = str(ROOT / 'work/transport/config')
    env['WRANGLER_LOG_PATH'] = str(ROOT / 'work/transport/wrangler.log')
    env['WRANGLER_SEND_METRICS'] = 'false'
    cli = ROOT / 'work/transport/node_modules/.bin/wrangler'
    if not cli.exists():
        raise SystemExit('Install the local wrangler CLI as described above.')
    # Capture output: upstream failures must never accidentally echo a credential.
    result = subprocess.run([str(cli), 'r2', 'object', 'put', 'renalcarematters-tiles/' + name,
                             '--file', str(archive), '--content-type', 'application/octet-stream', '--remote'],
                            cwd=ROOT / 'work/transport', env=env, capture_output=True, text=True)
    if result.returncode:
        safe = (result.stdout + result.stderr).replace(token, '[redacted]')
        print(safe[-3000:])
        raise SystemExit('Transport upload failed.')
    print('Uploaded ' + manifest['tiles'])


if __name__ == '__main__':
    main()
