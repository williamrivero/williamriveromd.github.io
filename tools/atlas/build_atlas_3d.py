"""Atlas 3D models: bundle assets/atlas-3d.src.js with three.js into assets/atlas-3d.<hash>.js and tag the page.

Needs node with `three` and `esbuild` installed in a folder given by THREE3D_DIR (default /tmp/three3d):
    mkdir -p /tmp/three3d && cd /tmp/three3d && npm init -y && npm i three@0.187.0 esbuild
Run after editing assets/atlas-3d.src.js, then run tools/atlas/build_atlas.py (offline list for Imago).
"""

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[2]))
from tools.asset_retention import prune_asset
import hashlib, os, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "assets" / "atlas-3d.src.js"
PAGE = ROOT / "guides" / "nephrology-atlas-3d.html"
NM = Path(os.environ.get("THREE3D_DIR", "/tmp/three3d"))

def main():
    from atlas_subhero import apply_3d
    if "--check" in sys.argv:
        assert not apply_3d(write=False), "3D section landing is stale"
        page = PAGE.read_text()
        bundle = re.search(r'/assets/(atlas-3d\.[0-9a-f]{10}\.js)', page)[1]
        assert (ROOT / "assets" / bundle).is_file(), "3D viewer bundle is missing"
        print("3D landing and existing viewer bundle verified (viewer source unchanged)")
        return
    apply_3d()
    out = NM / "atlas-3d.bundle.js"
    tmp = NM / "atlas-3d.src.js"
    src = SRC.read_text(encoding="utf-8")
    # model files from the Codex pack: models/atlas-3d/<id>.glb, copied to a content-hashed name the viewer loads
    mdir = ROOT / "models" / "atlas-3d"; glb = {}; sz = {}
    for f in sorted(mdir.glob("*.glb")) if mdir.is_dir() else []:
        if re.search(r"\.[0-9a-f]{10}\.glb$", f.name):
            continue
        b = f.read_bytes(); name = f"{f.stem}.{hashlib.sha1(b).hexdigest()[:10]}.glb"
        (mdir / name).write_bytes(b); glb[f.stem] = name; sz[f.stem] = len(b)
        for old in mdir.glob(f"{f.stem}.*.glb"):
            if old.name != name:
                prune_asset(old)
    import json
    src = src.replace("/*__GLB__*/ {}", json.dumps(glb, sort_keys=True))
    # the viewer shows each model's download size in the list and counts it up while loading
    src = src.replace("/*__GLBSZ__*/ {}", json.dumps(sz, sort_keys=True))
    tmp.write_text(src, encoding="utf-8")
    subprocess.run([str(NM / "node_modules" / ".bin" / "esbuild"), str(tmp), "--bundle", "--minify", "--format=iife",
                    "--target=es2019", "--legal-comments=eof", f"--outfile={out}"], check=True, cwd=NM)
    js = out.read_bytes()
    name = f"atlas-3d.{hashlib.sha1(js).hexdigest()[:10]}.js"
    (ROOT / "assets" / name).write_bytes(js)
    for old in (ROOT / "assets").glob("atlas-3d.*.js"):
        if old.name not in (name, "atlas-3d.src.js"):
            prune_asset(old)
    t = PAGE.read_text(encoding="utf-8")
    t2 = re.sub(r'<script src="/assets/atlas-3d\.[0-9a-f]{10}\.js" defer></script>', f'<script src="/assets/{name}" defer></script>', t)
    if t2 == t and name not in t:
        sys.exit("build_atlas_3d: script tag not found in the page")
    PAGE.write_text(t2, encoding="utf-8")
    print(name, f"{len(js)/1e3:.0f} kB")

if __name__ == "__main__":
    main()
