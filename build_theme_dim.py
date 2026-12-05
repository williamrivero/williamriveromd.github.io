#!/usr/bin/env python3
"""
build_theme_dim.py — generate assets/theme-dim.css (the "Dim" theme).

The site has three appearance themes plus Auto (see assets/theme.js):

  Light  — default, no attribute
  Dim    — html[data-theme="dark"][data-shade="dim"]
  Dark   — html[data-theme="dark"]

Dim is an overlay on Dark: every existing dark-mode rule still applies, and
this stylesheet re-maps only the colors that need to change. That way the
thousands of per-guide dark-mode rules never have to be hand-duplicated.

How it works
  1. Scan every <style> block in every .html page plus every .css file.
  2. Collect each rule whose selector contains [data-theme="dark"].
  3. For each color literal in those rules:
       - dark SURFACES (backgrounds, borders, surface tokens; luminance
         < 0.05) are lifted to a soft charcoal gray, keeping their hue at
         reduced saturation (#0f1520 → #262b33-ish);
       - light TEXT colors are lightened, only as far as needed, to keep
         WCAG AA ≥ 4.5:1 against the lightest Dim card surface;
       - everything else (images, light cards, chips, shadows) is left alone.
  4. Emit the same selector with [data-shade="dim"] added — one attribute
     more specific, so it always wins over the Dark rule it shadows.
  5. Every rule is scoped to the CSS SOURCE it came from, with
     [data-dimg~="<id>"], so a token defined on one page cannot leak into
     another. Source ids are STABLE: an inline <style> block is keyed by a hash
     of its own text, a linked stylesheet or a shared script by its file name
     (fingerprints stripped). A page's id list therefore changes only when its
     own CSS changes, so rebuilding Dim never rewrites thousands of pages; the
     pages load one stable /assets/theme-dim.css (revalidated, no-cache).
     assets/theme-dim-groups.json maps each page to its ids;
     patch_theme_modes.py writes them into that page's bootstrap.
  6. Sources: inline <style> blocks, local stylesheets the page links, and the
     dark CSS that shared scripts inject at run time (site-nav frame, side rail,
     share bar, Calculo, Schola, Paratus, Academy tools, language switch, Atlas
     tools, Symptom Checker, Dosis ...), read from the string literals of every
     local <script src> the page loads. Dark rules may be written
     [data-theme="dark"], [data-theme~="dark"] / [data-theme~=dark] or
     body.dark-mode; all are picked up.

Re-run after adding guides that carry new dark-mode rules (idempotent):

  python3 build_theme_dim.py            # write assets/theme-dim.css
  python3 build_theme_dim.py --check    # report only, exit 1 if stale
"""

import argparse
import colorsys
import hashlib
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent
OUT = REPO / "assets" / "theme-dim.css"
SKIP_DIRS = {".git", "node_modules", "tests", "scripts-qa", "blueprints", "docs"}

DARK_ATTR = re.compile(r"\[data-theme~?=(['\"]?)dark\1\]")
# Some stylesheets (Dosis drugdb.css) mark dark mode with body.dark-mode
# instead; their rules are picked up too.
DARK_MARK = re.compile(r"\[data-theme~?=(['\"]?)dark\1\]|body\.dark-mode\b")
COLOR_RE = re.compile(
    r"#[0-9a-fA-F]{8}\b|#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3,4}\b"
    r"|rgba?\(\s*[\d.]+%?\s*,?\s*[\d.]+%?\s*,?\s*[\d.]+%?\s*(?:[,/]\s*[\d.]+%?\s*)?\)"
)

# Lightest Dim card surface that text may sit on; text must clear 4.5:1 on it.
MIN_TEXT_CONTRAST = 4.6           # a hair above 4.5 for rounding safety
TEXT_TOKENS = re.compile(r"^--(text|red|amber|green|purple|teal|gold|blue|orange|link|accent|muted|faint|ink|fg|slate|gray|grey|subtle|body|heading)(?!.*(soft|bg|surface|light|border|tint|wash))")
COLOR_PROPS = re.compile(r"^(color|background(-color|-image)?|border(-top|-right|-bottom|-left)?(-color)?|outline(-color)?|fill|stroke|-webkit-text-fill-color|caret-color|text-decoration-color|--.*)$", re.I)


# ── color helpers ────────────────────────────────────────────────────────────
def parse_color(tok):
    t = tok.strip()
    if t.startswith("#"):
        h = t[1:]
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h)
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return r, g, b, a
    nums = re.findall(r"[\d.]+%?", t)
    vals = []
    for i, n in enumerate(nums[:3]):
        vals.append(float(n[:-1]) * 2.55 if n.endswith("%") else float(n))
    a = 1.0
    if len(nums) > 3:
        n = nums[3]
        a = float(n[:-1]) / 100 if n.endswith("%") else float(n)
    return int(round(vals[0])), int(round(vals[1])), int(round(vals[2])), a


def fmt(r, g, b, a):
    r, g, b = (max(0, min(255, int(round(v)))) for v in (r, g, b))
    if a >= 0.999:
        return f"#{r:02x}{g:02x}{b:02x}"
    return f"rgba({r},{g},{b},{a:.2f})".replace(".00)", ")")


def lum(r, g, b):
    def ch(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


DIM_LIGHTNESS = 1.25   # Dim surfaces 25% lighter than the original charcoal (Nov 25 2026)


def lift_surface(r, g, b):
    """Map a near-black surface to soft charcoal. Neutral surfaces are lifted
    and desaturated; saturated brand colors (navy buttons, deep teal chips)
    keep their hue and saturation so they still read as the brand color."""
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    if s >= 0.4 and l >= 0.12:
        l2 = min(0.42, l * 1.18)
        s2 = s
    else:
        l2 = (0.112 + 0.68 * l) * DIM_LIGHTNESS
        s2 = s * 0.45
    rr, gg, bb = colorsys.hls_to_rgb(h, l2, s2)
    return rr * 255, gg * 255, bb * 255


def _ref_surface_lum():
    """Text must clear 4.5:1 on the lightest common Dim card (up to lifted #2a3548, used for tags)."""
    return max(lum(*lift_surface(*c)) for c in ((0x1a, 0x25, 0x35), (0x1e, 0x30, 0x40), (0x14, 0x1c, 0x2a), (0x2a, 0x35, 0x48)))


def ensure_text(r, g, b):
    """Lighten toward white only as far as needed to pass on Dim cards."""
    need = MIN_TEXT_CONTRAST * (REF_SURFACE_LUM + 0.05) - 0.05
    if lum(r, g, b) >= need:
        return None
    for i in range(1, 101):
        t = i / 100
        rr, gg, bb = (c + (255 - c) * t for c in (r, g, b))
        if lum(rr, gg, bb) >= need:
            return rr, gg, bb
    return 255, 255, 255


def map_value(prop, value):
    """Return the Dim value for one declaration, or None if unchanged."""
    p = prop.lower()
    if p in ("box-shadow", "text-shadow", "filter", "backdrop-filter", "-webkit-filter"):
        return None
    is_text = p == "color" or p == "-webkit-text-fill-color" or (p.startswith("--") and TEXT_TOKENS.match(p))
    is_custom = p.startswith("--")
    if p.startswith("--navy"):
        return None   # brand navy stays the Dark value (buttons, headers)
    changed = False

    def repl(m):
        nonlocal changed
        try:
            r, g, b, a = parse_color(m.group(0))
        except Exception:
            return m.group(0)
        L = lum(r, g, b)
        if is_text:
            if L >= 0.5 and a < 0.95 and not is_custom:
                changed = True
                return fmt(r, g, b, max(a, 0.8))
            if L >= 0.10:
                out = ensure_text(r, g, b)
                if out:
                    changed = True
                    return fmt(*out, a)
            elif is_custom and L < 0.05 and a >= 0.6:
                # surface-ish token mis-named as text (e.g. --teal-light)
                changed = True
                return fmt(*lift_surface(r, g, b), a)
            return m.group(0)
        if L < 0.05 and a >= 0.6:
            changed = True
            return fmt(*lift_surface(r, g, b), a)
        return m.group(0)

    new = COLOR_RE.sub(repl, value)
    return new if changed else None


REF_SURFACE_LUM = _ref_surface_lum()


# ── tiny CSS parser ──────────────────────────────────────────────────────────
def strip_comments(s):
    return re.sub(r"/\*.*?\*/", "", s, flags=re.S)


def parse(s):
    out, i, n = [], 0, len(s)
    while i < n:
        j = s.find("{", i)
        if j < 0:
            break
        prelude = s[i:j].strip()
        if ";" in prelude and not prelude.startswith("@"):
            prelude = prelude.split(";")[-1].strip()
        depth, k = 1, j + 1
        while k < n and depth:
            if s[k] == "{":
                depth += 1
            elif s[k] == "}":
                depth -= 1
            k += 1
        body = s[j + 1:k - 1]
        if prelude.startswith(("@media", "@supports", "@layer")):
            out.append((prelude, parse(body)))
        else:
            out.append((prelude, body.strip()))
        i = k
    return out


def split_decls(body):
    decls, buf, depth = [], "", 0
    for ch in body:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == ";" and depth == 0:
            decls.append(buf)
            buf = ""
        else:
            buf += ch
    if buf.strip():
        decls.append(buf)
    res = []
    for d in decls:
        if ":" not in d:
            continue
        prop, val = d.split(":", 1)
        res.append((prop.strip(), val.strip()))
    return res


NOT_RE = re.compile(r":not\((?:[^()]|\([^()]*\))*\)")


def is_dark_sel(sel):
    """A selector for dark mode: the dark marker outside any :not(...) (html:not([data-theme="dark"]) is LIGHT)."""
    return bool(DARK_MARK.search(NOT_RE.sub("", sel)))


def dimify_selector(sel):
    return DARK_ATTR.sub(lambda m: m.group(0) + '[data-shade="dim"]', sel, count=1)


# ── main ─────────────────────────────────────────────────────────────────────
OUT_NAME = "/assets/theme-dim.css"     # stable name; pages revalidate it (no-cache in _headers)
MAP_OUT = REPO / "assets" / "theme-dim-groups.json"
LINK_RE = re.compile(r"<link[^>]+href=[\"']([^\"'?#]+\.css)[^\"']*[\"'][^>]*>", re.I)
STYLE_RE = re.compile(r"<style[^>]*>(.*?)</style>", re.S | re.I)
SCRIPT_RE = re.compile(r"<script\b[^>]*\bsrc=[\"']([^\"'?#]+\.js)[^\"']*[\"']", re.I)
FPRINT = re.compile(r"\.[0-9a-f]{8,12}(?=\.(?:js|css)$)")
# Theme JS owns the shared Appearance panel; include its injected CSS in Dim.
SKIP_ASSETS = re.compile(r"/(theme-dim|theme-epaper)(\.[0-9a-f]{10})?\.(js|css)$|/vendor/|pagefind")


def page_key(path):
    return path.relative_to(REPO).as_posix()


def iter_pages():
    for path in sorted(REPO.rglob("*.html")):
        rel = path.relative_to(REPO)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        yield path


def short_id(prefix, text):
    n = int(hashlib.sha1(text.encode("utf-8")).hexdigest(), 16)
    a = "0123456789abcdefghijklmnopqrstuvwxyz"
    o = ""
    for _ in range(6):
        n, r = divmod(n, 36)
        o += a[r]
    return prefix + o


# ── CSS carried in JavaScript string literals ───────────────────────────────
_ESC = {"n": "\n", "t": "\t", "r": "", "b": "", "f": "", "v": "", "0": ""}


def _js_tokens(src):
    """Tiny JS tokenizer: strings (value), identifiers, '+', and other punctuation.
    Comments are skipped and regex literals are recognized well enough not to be
    mistaken for strings."""
    toks, i, n = [], 0, len(src)
    prev_sig = "("
    while i < n:
        c = src[i]
        if c in " \t\r\n":
            i += 1
            continue
        if src.startswith("//", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        if src.startswith("/*", i):
            j = src.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        if c in "'\"`":
            q, j, buf = c, i + 1, []
            while j < n and src[j] != q:
                ch = src[j]
                if ch == "\\" and j + 1 < n:
                    e = src[j + 1]
                    if e == "u" and src[j + 2:j + 6].isalnum():
                        try:
                            buf.append(chr(int(src[j + 2:j + 6], 16)))
                        except ValueError:
                            pass
                        j += 6
                        continue
                    if e == "x":
                        try:
                            buf.append(chr(int(src[j + 2:j + 4], 16)))
                        except ValueError:
                            pass
                        j += 4
                        continue
                    if e == "\n":
                        j += 2
                        continue
                    buf.append(_ESC.get(e, e))
                    j += 2
                    continue
                if q == "`" and ch == "$" and j + 1 < n and src[j + 1] == "{":
                    depth, j = 1, j + 2
                    while j < n and depth:
                        depth += {"{": 1, "}": -1}.get(src[j], 0)
                        j += 1
                    buf.append("\x00")          # interpolation: unknown value
                    continue
                buf.append(ch)
                j += 1
            toks.append(("s", "".join(buf)))
            i = j + 1
            prev_sig = "a"
            continue
        if c == "/" and prev_sig in "(,=:[!&|?{};+-*%<>~^" :
            j, cls = i + 1, False
            while j < n and src[j] != "\n":
                ch = src[j]
                if ch == "\\":
                    j += 2
                    continue
                if ch == "[":
                    cls = True
                elif ch == "]":
                    cls = False
                elif ch == "/" and not cls:
                    break
                j += 1
            i = j + 1
            toks.append(("o", "re"))
            prev_sig = "a"
            continue
        m = re.match(r"[A-Za-z_$][\w$]*", src[i:i + 80])
        if m:
            w = m.group(0)
            toks.append(("i", w))
            i += len(w)
            prev_sig = "(" if w in ("return", "typeof", "case", "in", "of", "else") else "a"
            continue
        toks.append(("+" if c == "+" else "o", c))
        prev_sig = c if c not in ")]}" else "a"
        if c.isdigit() or c == ".":
            prev_sig = "a"
        i += 1
    return toks


def js_css(src):
    """CSS text found in a script's string literals: '+'-joined chains are
    joined (a variable holding a string literal is substituted; a chain with an
    unknown value is split back into its own literals)."""
    toks = _js_tokens(src)
    consts = {}
    for a in range(len(toks) - 3):
        if toks[a][0] == "i" and toks[a][1] in ("var", "const", "let") and toks[a + 1][0] == "i" \
                and toks[a + 2] == ("o", "=") and toks[a + 3][0] == "s" \
                and (a + 4 >= len(toks) or toks[a + 4][0] != "+"):
            consts[toks[a + 1][1]] = toks[a + 3][1]
    units, i, n = [], 0, len(toks)
    while i < n:
        if toks[i][0] != "s":
            i += 1
            continue
        chain, j = [toks[i]], i + 1
        while j + 1 < n and toks[j][0] == "+" and toks[j + 1][0] in ("s", "i"):
            chain.append(toks[j + 1])
            j += 2
        if all(t[0] == "s" or t[1] in consts for t in chain):
            units.append("".join(t[1] if t[0] == "s" else consts[t[1]] for t in chain))
        else:
            units.extend(t[1] for t in chain if t[0] == "s")
        i = j
    out = []
    for u in units:
        if "{" in u and "}" in u and DARK_MARK.search(u) and "\x00" not in u:
            out.append(u)
    return "\n".join(out)


def page_sources(path, text, file_cache):
    """(id, css) for every CSS source a page uses: inline blocks, linked
    stylesheets, and CSS injected by the local scripts it loads."""
    out = []
    # Finder's critical Dim block is generated from this stylesheet. Reading it
    # back as a source nests the same rules on every site regeneration.
    text = re.sub(r'<style\b[^>]*\bid=["\']lc-critical-dim["\'][^>]*>.*?</style>', '', text, flags=re.S | re.I)
    for block in STYLE_RE.findall(text):
        if DARK_MARK.search(block) or "color" in block:
            out.append((short_id("i", block), block))

    def local(href):
        if href.startswith(("http:", "https:", "//", "data:")):
            return None
        target = (REPO / href.lstrip("/")) if href.startswith("/") else (path.parent / href)
        try:
            target = target.resolve()
            target.relative_to(REPO)
        except Exception:
            return None
        return target

    for href in LINK_RE.findall(text):
        if SKIP_ASSETS.search(href):
            continue
        t = local(href)
        if not t:
            continue
        if t not in file_cache:
            file_cache[t] = t.read_text(encoding="utf-8", errors="ignore") if t.is_file() else ""
        name = FPRINT.sub("", t.relative_to(REPO).as_posix())
        out.append((short_id("c", name), file_cache[t]))
    for src in SCRIPT_RE.findall(text):
        if SKIP_ASSETS.search(src):
            continue
        t = local(src)
        if not t:
            continue
        # The panel CSS must come from the current source even before the
        # theme patcher has repointed pages to its next fingerprint.
        if FPRINT.sub("", t.relative_to(REPO).as_posix()) == "assets/theme.js":
            t = REPO / "assets/theme.js"
        key = ("js", t)
        if key not in file_cache:
            raw = t.read_text(encoding="utf-8", errors="ignore") if t.is_file() else ""
            file_cache[key] = js_css(raw) if DARK_MARK.search(raw) else ""
        if file_cache[key]:
            name = FPRINT.sub("", t.relative_to(REPO).as_posix())
            out.append((short_id("j", name), file_cache[key]))
    return out


def split_selectors(pre):
    """Split a selector list on top-level commas only (respects :is(), [..], quotes)."""
    out, buf, depth, quote = [], "", 0, None
    for ch in pre:
        if quote:
            buf += ch
            if ch == quote:
                quote = None
            continue
        if ch in "\"'":
            quote = ch
        elif ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        elif ch == "," and depth == 0:
            out.append(buf.strip())
            buf = ""
            continue
        buf += ch
    if buf.strip():
        out.append(buf.strip())
    return out


def base_text_rule(pre, body):
    """Light-mode rules whose text colour can only be meant for dark surfaces
    (mid/light grays that fail on white, or translucent white). On Dim's
    lighter charcoal they can slip under 4.5:1, so lift them for Dim only."""
    decls = []
    for prop, val in split_decls(body):
        if prop.lower() != "color":
            continue
        m = COLOR_RE.fullmatch(val.replace("!important", "").strip())
        if not m:
            continue
        r, g, b, a = parse_color(m.group(0))
        h, l, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        L = lum(r, g, b)
        imp = " !important" if "!important" in val else ""
        if L >= 0.8 and a < 0.8:
            decls.append(f"color:{fmt(r, g, b, 0.82)}{imp}")
        elif 0.2 <= L < 0.6 and sat < 0.3 and a >= 0.95:
            out = ensure_text(r, g, b)
            if out:
                decls.append(f"color:{fmt(*out, 1)}{imp}")
    if not decls:
        return None
    sels = []
    for sel in split_selectors(pre):
        if not sel or sel.startswith(("html", ":root", "body")) or ":root" in sel or "[data-theme" in sel or "dark-mode" in sel:
            continue
        sels.append('html[data-theme="dark"] ' + sel)
    if not sels:
        return None
    return tuple(sels), ";".join(decls)


def dim_rules(css, memo):
    """Return the list of (media, rule) Dim overrides for one CSS string."""
    if css in memo:
        return memo[css]
    out = []

    def walk(items, media):
        for pre, body in items:
            if isinstance(body, list):
                walk(body, media + (pre,))
                continue
            if pre.startswith("@"):
                continue
            sels = [s for s in split_selectors(pre) if is_dark_sel(s)]
            if not sels:
                base = base_text_rule(pre, body)
                if base:
                    out.append((media,) + base)
                continue
            # Re-emit every colour declaration (changed or not) so the Dark
            # cascade order survives the specificity boost; skip rules with
            # nothing changed AND no colour declarations at all.
            decls, any_changed = [], False
            for prop, val in split_decls(body):
                if not COLOR_PROPS.match(prop):
                    continue
                if prop.lower() == "background" and val.lstrip().lower().startswith(("linear-gradient", "radial-gradient", "conic-gradient", "repeating-")):
                    prop = "background-image"   # Dec 1 2026: the shorthand reset background-clip:text, so gradient titles turned into solid boxes in Dim
                new = map_value(prop, val)
                if new is not None:
                    any_changed = True
                    decls.append(f"{prop}:{new}")
                elif COLOR_RE.search(val) or "var(" in val or val.lower().startswith(("transparent", "inherit", "currentcolor", "none", "#", "rgb", "white", "black")):
                    decls.append(f"{prop}:{val}")
            if decls:
                out.append((media, tuple(sels), ";".join(decls)))

    walk(parse(strip_comments(css)), ())
    memo[css] = out
    return out


def scope(sel, ids):
    if len(ids) == 1:
        g = f'[data-dimg~="{ids[0]}"]'
    else:
        g = ":is(" + ",".join(f'[data-dimg~="{x}"]' for x in ids) + ")"
    tag = '[data-shade="dim"]' + g
    masked = NOT_RE.sub(lambda x: "_" * len(x.group(0)), sel)
    m = DARK_ATTR.search(masked)
    if m:
        return sel[:m.end()] + tag + sel[m.end():]
    return 'html[data-theme="dark"]' + tag + " " + sel   # body.dark-mode rules


def _page_rules(path, text, file_cache, memo):
    """(id, Dim rules) for each CSS source of a page that yields Dim rules."""
    for sid, css in page_sources(path, text, file_cache):
        rules = dim_rules(css, memo)
        if rules:
            yield sid, rules


_SHARED = ({}, {})   # file_cache, memo for page_ids() calls from other generators
DIMG_RE = re.compile(r"(d\.setAttribute\('data-dimg',')([^']*)('\))")


def page_ids(path, text):
    """The data-dimg ids build() gives this page (same ids, same order), computed from the page text itself."""
    ids = []
    for sid, _ in _page_rules(path, text, *_SHARED):
        if sid not in ids:
            ids.append(sid)
    return " ".join(ids)


def refresh_dimg(path, text):
    """Point the theme bootstrap's data-dimg at the page's own CSS sources.

    For generators that write a page derived from another page (build_paratus.py copies Academy pages,
    apply_curriculum.py reuses the Academy landing's <head>): the copied bootstrap carries the SOURCE page's ids,
    so patch_theme_modes.py and the generator rewrote each other's output on every run (Dec 5 2026 drift fix).
    Token order is kept when the set is unchanged, as patch_theme_modes.patch() does."""
    m = DIMG_RE.search(text)
    if not m:
        return text
    want = page_ids(path, text)
    if set(want.split()) == set(m.group(2).split()):
        return text
    return text[:m.start(2)] + want + text[m.end(2):]


def build():
    """Each Dim rule is scoped to the ids of the CSS sources it came from (see
    the module docstring), so ids are stable across rebuilds and one page's
    tokens never leak into another page that does not load that source."""
    file_cache, memo = {}, {}
    rule_ids, order = {}, []
    page_groups = {}
    for path in iter_pages():
        text = path.read_text(encoding="utf-8", errors="ignore")
        ids = []
        for sid, rules in _page_rules(path, text, file_cache, memo):
            if sid not in ids:
                ids.append(sid)
            for r in rules:
                if r not in rule_ids:
                    rule_ids[r] = []
                    order.append(r)
                if sid not in rule_ids[r]:
                    rule_ids[r].append(sid)
        if ids:
            page_groups[page_key(path)] = " ".join(ids)

    blocks, morder = {}, []
    for r in order:
        media, sels, decls = r
        ids = sorted(rule_ids[r])
        rule = ",".join(scope(s, ids) for s in sels) + "{" + decls + "}"
        if media not in blocks:
            blocks[media] = []
            morder.append(media)
        if rule not in blocks[media]:
            blocks[media].append(rule)

    lines = [
        "/* theme-dim.css — GENERATED by build_theme_dim.py. Do not edit by hand.",
        "   Dim = html[data-theme=\"dark\"][data-shade=\"dim\"]: soft charcoal surfaces,",
        "   text re-checked to WCAG AA. Every rule is scoped to the CSS source it came",
        "   from with [data-dimg~=\"id\"] (stable ids, set per page by the theme bootstrap). */",
        'html[data-theme="dark"][data-shade="dim"]{color-scheme:dark}',
    ]
    count = 0
    for media in morder:
        rules = blocks[media]
        count += len(rules)
        body = "\n".join(rules)
        for m in reversed(media):
            body = f"{m}{{\n{body}\n}}"
        lines.append(body)
    groups = dict(sorted(page_groups.items()))
    return "\n".join(lines) + "\n", count, groups


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    css, count, groups = build()
    gjson = json.dumps(groups, indent=0, sort_keys=True) + "\n"
    if args.check:
        cur = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        curg = MAP_OUT.read_text(encoding="utf-8") if MAP_OUT.exists() else ""
        if cur != css or curg != gjson:
            print(f"theme-dim.css is stale ({count} rules) — run build_theme_dim.py")
            sys.exit(1)
        print(f"theme-dim.css up to date ({count} rules)")
        return
    OUT.write_text(css, encoding="utf-8")
    MAP_OUT.write_text(gjson, encoding="utf-8")
    longest = max((len(v) for v in groups.values()), default=0)
    print(f"wrote {OUT.relative_to(REPO)} — {count} rules, {len(css)/1024:.1f} KB; "
          f"{len(groups)} pages tagged, longest tag {longest} chars")


if __name__ == "__main__":
    main()
