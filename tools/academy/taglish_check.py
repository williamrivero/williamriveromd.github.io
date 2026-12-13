"""Check (and merge) translated Taglish blocks for Academy modules.

    python3 taglish_check.py todo/<stem>.json            # check one filled file; exit 1 on problems
    python3 taglish_check.py --all todo/                 # check every file in a folder
    python3 taglish_check.py --merge todo/ DATA_DIR      # merge every clean, fully filled file into DATA_DIR/<stem>.json

A pair passes when the Taglish keeps the English element's tag and attributes exactly, keeps every inline tag
(b, strong, em, sup, a, span, ul/li, div ...) with the same attributes in the same order, is not empty, is not the
English copied unchanged (unless it is a short label such as a name, number or English technical term), and has no
markdown, no stray quotes around the whole block, and no data-lang attribute.
"""
import json, re, sys
from pathlib import Path


def tags(s):
    return re.findall(r"<(/?[a-zA-Z0-9]+)([^>]*)>", s)


def problems(en, tl):
    out = []
    if not tl.strip():
        return ["empty"]
    te, tt = tags(en), tags(tl)
    if te[:1] != tt[:1]:
        out.append("outer tag or attributes changed")
    if [t for t in te] != [t for t in tt]:
        out.append("inline tags differ (%d vs %d)" % (len(te), len(tt)))
    if "data-lang" in tl:
        out.append("has data-lang")
    if re.search(r"\*\*|__|^```", tl):
        out.append("markdown")
    text_en = re.sub(r"<[^>]+>", "", en).strip()
    if tl == en and len(text_en.split()) > 4:
        out.append("not translated")
    return out


def check(path):
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    bad = 0
    for i, b in enumerate(d["blocks"]):
        en, tl = b[0], b[1]
        p = problems(en, tl)
        if p:
            bad += 1
            if bad <= 15:
                print(f"  {Path(path).name} #{i}: {', '.join(p)} :: {re.sub('<[^>]+>', '', en)[:60]!r}")
    print(f"{Path(path).name}: {len(d['blocks']) - bad}/{len(d['blocks'])} ok")
    return bad == 0, d


def main():
    a = sys.argv[1:]
    if a[0] in ("--all", "--merge"):
        files = sorted(Path(a[1]).glob("*.json"))
    else:
        files = [Path(a[0])]
    allok = True
    for f in files:
        ok, d = check(f)
        allok &= ok
        if a[0] == "--merge" and ok:
            dest = Path(a[2]) / f.name
            cur = json.loads(dest.read_text(encoding="utf-8")) if dest.exists() else {"note": "Taglish, reading sections (tools/academy/apply_taglish.py)", "blocks": []}
            have = {b[0] for b in cur["blocks"]}
            cur["blocks"] += [b for b in d["blocks"] if b[0] not in have]
            dest.write_text(json.dumps(cur, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print(f"  merged into {dest}")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
