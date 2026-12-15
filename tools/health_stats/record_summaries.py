"""Run after build.py to record changed Filipino summaries with Azure Speech."""
import html
import os
import re
import subprocess
import time
import urllib.error
import urllib.request
from test_observatory import ROOT, URL, local, sync_playwright

OUT = ROOT / 'audio/observatory'
VOICES = {'Blessica': 'Jenny', 'Angelo': 'Guy'}
TERMS = {
    'Global Burden of Disease', 'Philippine Renal Disease Registry',
    'Philippine National Health Accounts', 'Philippine Society of Nephrology',
    'Kidney Care Finder', 'PhilHealth', 'dialysis', 'hemodialysis',
    'diabetes', 'CKD', 'WHO', 'DOH', 'PSA', 'March',
}
SPOKEN = {'PhilHealth': 'Phil Health', 'WHO': 'World Health Organization',
          'CKD': 'C K D', 'DOH': 'D O H', 'PSA': 'P S A'}
EN = re.compile(r'\b(' + '|'.join(sorted(TERMS)) + r')\b')


def summaries():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.route('**/*', local)
        page.goto(URL + '?lang=fil')
        page.wait_for_selector('body.ob-fil')
        rows = page.locator('.ob-questions a').evaluate_all("""links=>links.map(a=>
          [a.hash.slice(1),a.textContent+' '+document.querySelector(a.hash+' .ob-brief p').textContent])""")
        browser.close()
        assert len(rows) == 17
        return rows


def filename(topic, text):
    # Same FNV-1a fingerprint as the player, over BMP transcript characters.
    h = 2166136261
    for c in text:
        h = ((h ^ ord(c)) * 16777619) & 0xffffffff
    return f'{topic}-{h:x}'


def script(text, voice):
    text = re.sub(r'₱(\d+)', r'\1 piso', text).replace('%', ' porsiyento')
    text = text.replace(' (March 2025)', ' noong Marso 2025').replace('ika-5', 'ikalimang')
    chunks = []
    for i, part in enumerate(EN.split(text)):
        if not part.strip():
            continue
        name = f'en-US-{VOICES[voice]}' if i % 2 else f'fil-PH-{voice}'
        value = html.escape(SPOKEN.get(part, part))
        chunks.append(f'<voice name="{name}Neural">{value}</voice>')
    return ('<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="fil-PH">'
            + ''.join(chunks) + '</speak>').encode()


def record():
    OUT.mkdir(parents=True, exist_ok=True)
    region = os.getenv('AZURE_SPEECH_REGION', 'southeastasia')
    key = os.getenv('AZURE_SPEECH_KEY') or subprocess.check_output(
        ['security', 'find-generic-password', '-s', 'azure-speech-key', '-w'], text=True).strip()
    for topic, text in summaries():
        for voice in VOICES:
            path = OUT / f'{filename(topic, text)}-{voice}.mp3'
            if path.exists():
                continue
            request = urllib.request.Request(
                f'https://{region}.tts.speech.microsoft.com/cognitiveservices/v1',
                data=script(text, voice), headers={'Ocp-Apim-Subscription-Key': key,
                'Content-Type': 'application/ssml+xml',
                'X-Microsoft-OutputFormat': 'audio-24khz-48kbitrate-mono-mp3'})
            for attempt in range(5):
                try:
                    with urllib.request.urlopen(request, timeout=60) as response:
                        audio = response.read()
                    assert len(audio) > 30000
                    path.write_bytes(audio)
                    print(path.name, len(audio), flush=True)
                    break
                except urllib.error.HTTPError as exc:
                    if attempt == 4 or exc.code not in (429, 500, 503):
                        raise
                    time.sleep(15)


if __name__ == '__main__':
    record()
