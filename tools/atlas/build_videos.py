"""Nephrology Visual Atlas: Video Lessons PILOT (Nov 30 2026; named "Video Lessons" by Dr. Rivero, not "Video Atlas",
to keep it distinct from the site's "Videos" page /watch/ of how-to explainers). Writes guides/nephrology-atlas-videos.html.

Cards: tools/atlas/video_cases.py (our teaching notes; STATUS "draft" until Dr. Rivero signs them off).
Sources: data/atlas-videos/sources-pilot.json (author, license, length, Commons page; read from the Commons API).
Videos STREAM from Wikimedia Commons (native <video> with Commons' own transcodes and WebVTT subtitles; the
Commons embed player is the fallback), never downloaded or re-hosted:
no file enters the repo, the 25 MB Pages file limit and the 20,000-file deploy limit are untouched, and the
credit line names author, source and license. Posters are Commons thumbnails. preload="none": nothing but the
poster loads until Play. The video plays INSIDE the stage box beside the teaching points (no lightbox; Dr. Rivero,
Nov 30 2026); on phones the playing video sticks to the top of the screen while the card scrolls under it.

While STATUS is "draft" the page is noindex and not linked from the Atlas landing page or the site menu.
    python3 tools/atlas/build_videos.py [--check]
Then patch_theme_modes.py and patch_site_nav.py, as for the radiology page.
"""
import hashlib, html, json, re, sys
from pathlib import Path
from urllib.parse import quote
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
import atlas_subhero as SH  # noqa: E402
from build_radiology import SEARCH_CSS, SEARCH_JS, search_html  # noqa: E402  (search field, Dec 1 2026)
from video_cases import CASES, CORRECTIONS, GROUPS, STATUS  # noqa: E402

PAGE = ROOT / "guides" / "nephrology-atlas-videos.html"
SRC3D = ROOT / "guides" / "nephrology-atlas-3d.html"
LIC = {"CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/", "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/", "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/", "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/",
       "CC0": "https://creativecommons.org/publicdomain/zero/1.0/", "Public domain": "",
       # our own explainers, self-hosted under videos/ (Dec 1 2026, Dr. Rivero: "self-host them, do not upload to Commons")
       "self": "/terms"}
SELF_CREDIT = "© renalcarematters.com"
LANG = {"en": "English", "es": "Spanish", "fr": "French", "de": "German", "it": "Italian", "pt": "Portuguese", "vi": "Vietnamese",
        "ar": "Arabic", "mk": "Macedonian", "ru": "Russian", "zh": "Chinese", "sl": "Slovenian", "bg": "Bulgarian", "zh-hant": "Chinese (traditional)", "tl": "Tagalog", "fil": "Filipino", "ceb": "Cebuano", "pam": "Kapampangan"}
INDEX = STATUS != "draft"


def thumb(fname, width):
    """Commons thumbnail (poster frame) of a video file. Commons serves only its standard widths
    (e.g. 330, 960, 1280) and the single-dash form "<w>px-<name>.jpg" (checked Nov 30 2026)."""
    name = fname.replace(" ", "_")
    h = hashlib.md5(name.encode("utf-8")).hexdigest()
    q = quote(name)
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{width}px-{q}.jpg"


TYPES = {"webm": "video/webm", "mov": "video/quicktime"}


def media(fname, codes, dur, key):
    """Ordered <source> list for one Commons file: 480p VP9 WebM (light on mobile data), then the 360p MPEG-4 .mov
    (older iPhones), then 240p WebM. Short clips (under 30 s) play the original file first. Commons URL pattern:
    transcoded/<h>/<hh>/<name>/<name>.<transcode key>  (checked against the API, Nov 30 2026)."""
    name = fname.replace(" ", "_")
    h = hashlib.md5(name.encode("utf-8")).hexdigest()
    q = quote(name)
    orig = f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"
    tc = lambda k: f"https://upload.wikimedia.org/wikipedia/commons/transcoded/{h[0]}/{h[:2]}/{q}/{q}.{key[k]}"
    order = ([("O", orig)] if dur < 30 and name.endswith(".webm") else []) + [(c, tc(c)) for c in "WML" if c in codes]
    if dur >= 30 and not any(c in codes for c in "WML"):
        order.append(("O", orig))
    return [[u, TYPES["mov" if u.endswith(".mov") else "webm"]] for _, u in order]


TRDIR = ROOT / "data" / "atlas-videos" / "transcripts"


def self_transcript(name):
    """Our own explainer: the narration is tools/academy/explainers/<name>/script.txt, one paragraph per scene."""
    f = ROOT / "tools" / "academy" / "explainers" / name / "script.txt"
    if not f.exists():
        return None
    return dict(p=[l.strip() for l in f.read_text(encoding="utf-8").split("\n") if l.strip()],
                by="Transcript: the narration of this renalcarematters.com explainer.")


def self_clip(cid, s):
    """A self-hosted video (sources item with "host": "self"): one MP4 under videos/, its poster, the watch page."""
    for k in ("video", "poster", "script", "watch"):
        if not s.get(k):
            sys.exit(f"{cid}: self-hosted source needs {k!r}")
    for k in ("video", "poster"):
        if not (ROOT / s[k].lstrip("/")).is_file():
            sys.exit(f"{cid}: {s[k]} not found")
    return dict(self=True, page=s["watch"], embed="", author=SELF_CREDIT, lic=SELF_CREDIT, licUrl=LIC["self"], licNote="",
                label="", source="renalcarematters.com", len=mmss(s["duration_s"]), year=s["date"][:4], verified=s["verified"][:10],
                subs=[], tr=self_transcript(s["script"]), src=[[s["video"], "video/mp4"]], tracks=[[s["vtt"], "en", "English"]] if s.get("vtt") else [], thumbS=s["poster"], thumbL=s["poster"])


def transcript(sid, author):
    """Published English subtitles from Commons TimedText, saved once as data/atlas-videos/transcripts/<id>.en.txt
    (Nov 30 2026): cue numbers and times removed, lines joined into paragraphs; the wording is as published."""
    f = TRDIR / f"{sid}.en.txt"
    if not f.exists():
        return None
    paras = [p.strip() for p in f.read_text(encoding="utf-8").split("\n\n") if p.strip()]
    by = ("Transcript: Osmosis subtitles on Wikimedia Commons, CC BY-SA 4.0." if author == "Osmosis"
          else "Transcript: Wikipedia VideoWiki subtitles on Wikimedia Commons, public domain." if "VideoWiki" in author
          else f"Transcript: {author} subtitles on Wikimedia Commons.")
    return dict(p=paras, by=by)


def tracks(fname, langs):
    """Subtitle tracks from the Commons TimedText API (WebVTT, CORS-enabled with origin=*). English is the default."""
    t = quote("File:" + fname.replace(" ", "_"))
    out = []
    for lg in sorted(langs, key=lambda x: (x != "en", x)):
        out.append([f"https://commons.wikimedia.org/w/api.php?action=timedtext&title={t}&lang={lg}&trackformat=vtt&origin=*",
                    lg, LANG.get(lg, lg)])
    return out


def mmss(s):
    return f"{s // 60}:{s % 60:02d}" if s < 3600 else f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}"


def plate_meta():
    page = (ROOT / "guides/nephrology-atlas-illustrations.html").read_text(encoding="utf-8")
    return {m.group(1): (m.group(2), m.group(3).replace("\\'", "'")) for m in re.finditer(
        r"\{ id:'([a-z]+\d+)', num:'([^']+)', title:'((?:[^'\\]|\\.)*)'", page)}


def rx_meta():
    s = json.loads((ROOT / "data/atlas-radiology/sources-pilot.json").read_text(encoding="utf-8"))
    s = s["items"] if isinstance(s, dict) else s
    return {i["id"]: i["title"] for i in s}


CSS = r"""
:root{--navy:#1f3864;--teal:#1a6b72;--plum:#3b1f4a;--text:#1e2a38;--text-mid:#2c3a4a;--text-muted:#4a5568;--bg:#f6f7fa;--white:#fff;--border:#e2e6eb;--accent:#1a6b72;--warn:#7a4a00;--warnbg:#fff4dc}
html[data-theme~="dark"]{--text:#e6ebf2;--text-mid:#d0d7e2;--text-muted:#b3bccb;--bg:#0f1622;--white:#16202f;--border:#2a3547;--accent:#5fc4cc;--warn:#f7d58a;--warnbg:#33280f}
*{box-sizing:border-box;margin:0;padding:0}[hidden]{display:none!important}
body{font-family:'Manrope',system-ui,sans-serif;color:var(--text);background:var(--bg);line-height:1.55;-webkit-font-smoothing:antialiased}
.site-header{display:flex;align-items:center;gap:16px;padding:10px 20px;background:var(--navy);min-height:52px}
.site-header .brand{color:#fff;font:700 13px/1 Inter,sans-serif;letter-spacing:.08em;text-decoration:none}
.header-nav{margin-left:auto;display:flex;gap:16px;flex-wrap:wrap}
.header-nav a{color:rgba(255,255,255,.82);font:600 12px/1 Inter,sans-serif;letter-spacing:.06em;text-decoration:none}.header-nav a.is-current{color:#d4af4f}
.va-pilot{max-width:1280px;margin:14px auto 0;padding:0 16px}
.va-pilot div{background:var(--warnbg);color:var(--warn);border:1px solid color-mix(in srgb,var(--warn) 35%,transparent);border-radius:12px;padding:10px 14px;font-size:14px}
.va-chips{max-width:1280px;margin:12px auto 0;padding:0 16px;display:flex;gap:8px;flex-wrap:wrap}
.va-chips button{font:700 13.5px Inter,sans-serif;border:1px solid var(--border);background:var(--white);color:var(--text);border-radius:999px;padding:8px 16px;cursor:pointer}
.va-chips button[aria-pressed="true"]{background:var(--navy);border-color:var(--navy);color:#fff}
#va{max-width:1280px;margin:0 auto;padding:14px 16px 24px;display:grid;grid-template-columns:260px minmax(0,1fr) 370px;gap:16px;align-items:start}
.va-list{position:sticky;top:12px;max-height:calc(100vh - 24px);overflow:auto;display:flex;flex-direction:column;gap:12px}
.va-sets{display:flex;flex-direction:column;gap:14px}
.atl-drw .va-sets{display:flex!important;flex-direction:column!important;overflow:visible!important}
.va-set-h{font:700 11px/1.3 Inter,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--text-muted);margin:0 0 6px 2px}
.va-pick{display:flex;gap:9px;align-items:center;width:100%;text-align:left;border:1px solid var(--border);background:var(--white);color:var(--text);border-radius:12px;padding:6px 8px;margin-bottom:6px;cursor:pointer;font:inherit}
.va-pick img{width:64px;height:36px;object-fit:cover;border-radius:6px;background:#000;flex:none}
.va-pick b{display:block;font:700 13px/1.3 Inter,sans-serif}.va-pick span{display:block;font-size:12px;color:var(--text-muted);line-height:1.3}
.va-pick:hover{border-color:var(--accent)}.va-pick.on{border-color:var(--accent);box-shadow:0 0 0 2px color-mix(in srgb,var(--accent) 35%,transparent)}
.va-stage{position:sticky;top:12px;border-radius:16px;overflow:hidden;background:#000;border:1px solid var(--border)}
.va-player{position:relative;background:#000;line-height:0}
.va-player video,.va-player iframe{width:100%;aspect-ratio:16/9;display:block;background:#000;border:0}
.va-player video::cue{font:500 17px/1.35 Manrope,system-ui,sans-serif;background:rgba(0,0,0,.78)}
.va-fb{position:absolute;left:10px;bottom:52px;font:600 12.5px/1.3 Inter,sans-serif;line-height:1.3;color:#fff;background:rgba(10,16,28,.88);border-radius:8px;padding:6px 9px}
.va-novid{padding:22px 22px 18px;background:linear-gradient(135deg,#1f3864,#1a6b72);color:#fff;line-height:1.5}
.va-novid b{display:block;font:800 18px/1.25 Inter,sans-serif;margin-bottom:6px}.va-novid p{font-size:14.5px;opacity:.92;max-width:640px}
.va-novid ul{list-style:none;display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.va-novid a{display:inline-block;color:#fff;text-decoration:none;font:700 13px Inter,sans-serif;border:1px solid rgba(255,255,255,.5);border-radius:999px;padding:7px 12px;background:rgba(255,255,255,.08)}
.va-novid a:hover{background:rgba(255,255,255,.18)}
.va-noimg{width:64px;height:36px;border-radius:6px;flex:none;background:linear-gradient(135deg,#1f3864,#1a6b72);display:grid;place-items:center;color:#fff;font:800 10px/1 Inter,sans-serif;letter-spacing:.04em}
.va-tabs{display:flex;flex-wrap:wrap;gap:6px;padding:8px 8px 0;background:#0b111b}
.va-tabs button{display:flex;align-items:center;gap:7px;font:700 12.5px Inter,sans-serif;color:#e6ebf2;background:#172235;border:1px solid #2a3547;border-radius:10px;padding:4px 10px 4px 4px;cursor:pointer}
.va-tabs button img{width:52px;height:30px;object-fit:cover;border-radius:6px;background:#000}
.va-tabs button[aria-pressed="true"]{background:#2b3f5e;border-color:#6d87b3}
.va-meta{display:flex;flex-wrap:wrap;gap:6px;padding:8px 10px;background:#0b111b}
.va-fs{position:absolute;top:10px;left:10px;z-index:6;width:36px;height:36px;padding:0;border-radius:50%;border:1px solid rgba(255,255,255,.28);background:rgba(11,17,27,.62);color:#fff;display:grid;place-items:center;cursor:pointer;opacity:.82;line-height:0}
.va-fs:hover,.va-fs:focus-visible{opacity:1;outline:2px solid #8fd3d8;outline-offset:1px}
.va-fs svg{width:18px;height:18px}
.va-stage:fullscreen{display:flex;flex-direction:column;width:100vw;height:100vh;border:0;border-radius:0;margin:0;background:#000}
.va-stage:-webkit-full-screen{display:flex;flex-direction:column;width:100vw;height:100vh;border:0;border-radius:0;margin:0;background:#000}
.va-stage:fullscreen .va-player{flex:1;min-height:0}.va-stage:-webkit-full-screen .va-player{flex:1;min-height:0}
.va-stage:fullscreen .va-player video,.va-stage:fullscreen .va-player iframe{height:100%;aspect-ratio:auto;object-fit:contain}
.va-stage:-webkit-full-screen .va-player video,.va-stage:-webkit-full-screen .va-player iframe{height:100%;aspect-ratio:auto;object-fit:contain}
.va-stage:fullscreen .va-tabs,.va-stage:fullscreen .va-meta,.va-stage:fullscreen .va-credit{display:none}
.va-stage:-webkit-full-screen .va-tabs,.va-stage:-webkit-full-screen .va-meta,.va-stage:-webkit-full-screen .va-credit{display:none}
.va-meta span{font:600 12px/1 Inter,sans-serif;color:#e6ebf2;background:#172235;border:1px solid #2a3547;border-radius:999px;padding:6px 10px}
.va-credit{font-size:11.5px;line-height:1.45;color:#b3bccb;background:#0b111b;padding:0 10px 9px}.va-credit a{color:#cdd8ea}
.va-info{background:var(--white);border:1px solid var(--border);border-radius:16px;padding:16px 18px}
.va-info h2{font:800 21px/1.2 Inter,sans-serif;margin-bottom:4px}.va-mod{font:700 11px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--accent)}
.va-info h3{font:700 13px Inter,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--text-muted);margin:14px 0 6px}
:where(.va-info) a:not([class]){color:#0f6a72}html[data-theme~="dark"] :where(.va-info) a:not([class]){color:#7fd0d6}
.va-info ul{padding-left:18px}.va-info li{margin:0 0 6px;font-size:14.5px}.va-info p{font-size:14.5px}
.va-vig{background:var(--bg);border-left:3px solid var(--accent);padding:8px 10px;border-radius:0 8px 8px 0;margin-top:8px}
.va-notes{background:var(--warnbg);border:1px solid color-mix(in srgb,var(--warn) 30%,transparent);border-radius:12px;padding:10px 12px;margin-top:10px}
.va-notes h3{margin:0 0 6px!important;color:var(--warn)!important}.va-notes p{font-size:12.5px;color:var(--text-muted);margin-bottom:6px}
.va-notes ul{list-style:none;padding:0!important}.va-notes li{display:flex;gap:8px;align-items:flex-start;font-size:14px}
.va-ts{flex:none;font:700 12px/1 Inter,sans-serif;color:#fff;background:var(--navy);border:0;border-radius:6px;padding:5px 7px;margin-top:1px;cursor:pointer}
.va-ts:hover{background:var(--teal)}
.va-since{background:var(--warnbg);color:var(--text);border-radius:10px;padding:8px 12px 2px 28px!important}
.va-btn{font:700 14px Inter,sans-serif;background:var(--navy);color:#fff;border:0;border-radius:10px;padding:9px 14px;cursor:pointer;margin:8px 0 0}
.va-tr{margin:12px 0 4px;border:1px solid var(--border);border-radius:10px;padding:8px 12px}.va-tr summary{cursor:pointer;font:700 13px Inter,sans-serif;color:var(--accent)}
.va-tr p{font-size:14px;line-height:1.6;margin:8px 0 2px}.va-tr p.va-tr-by{font-size:12.5px;color:var(--text-muted)}
.va-review{margin-top:14px;font-size:12.5px;color:var(--text-muted);border-top:1px solid var(--border);padding-top:10px}
.va-how{max-width:1280px;margin:0 auto 20px;padding:0 16px}.va-how details{background:var(--white);border:1px solid var(--border);border-radius:14px;padding:12px 16px}
.va-how summary{font:700 15px Inter,sans-serif;cursor:pointer}.va-how ul{padding:8px 0 0 18px}.va-how li{margin:0 0 6px;font-size:14.5px}
.atlas-footer{max-width:1280px;margin:0 auto;padding:18px 16px 40px;display:flex;justify-content:space-between;gap:12px;font-size:12.5px;color:var(--text-muted)}.atlas-footer a{color:inherit}
#darkToggle{position:fixed;right:20px;bottom:24px;width:44px;height:44px;border-radius:50%;border:1px solid var(--border);background:var(--white);color:var(--text);display:grid;place-items:center;cursor:pointer;z-index:50;box-shadow:0 4px 14px rgba(0,0,0,.15)}#darkToggle svg{width:20px;height:20px}
@media (max-width:1100px){#va{grid-template-columns:230px minmax(0,1fr)}.va-info{grid-column:1/-1}}
@media (max-width:760px){#va{grid-template-columns:1fr}.va-list{position:static;max-height:none}.va-sets{flex-direction:row;overflow-x:auto;gap:8px}.va-set{display:flex;gap:6px;align-items:flex-start}
 .va-set-h{display:none}.va-pick{width:170px;flex:none;margin:0}.va-stage{position:static;border-radius:12px}
 .va-stage.playing{position:sticky;top:0;z-index:20;border-radius:0;margin:0 -16px;box-shadow:0 6px 18px rgba(0,0,0,.35)}.va-stage.playing .va-meta,.va-stage.playing .va-credit{display:none}}
@media print{.va-chips,#darkToggle,.site-header,.va-list,.va-stage{display:none}#va{display:block}}
@media (prefers-reduced-motion:reduce){.va-stage.playing{box-shadow:none}}
"""
CSS += SEARCH_CSS

JS = r"""
(function(){
__SEARCH_JS__
var D=JSON.parse(document.getElementById('va-data').textContent), C=D.cases, G=D.groups;
var list=document.querySelector('.va-list'), stage=document.querySelector('.va-stage'), info=document.querySelector('.va-info');
var who='all', cur=null, sets=list.querySelector('.va-sets');
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function ul(a,cls){return '<ul'+(cls?' class="'+cls+'"':'')+'>'+a.map(function(x){return '<li>'+esc(x)+'</li>';}).join('')+'</ul>';}
function visible(c){return who==='all'||c.who.indexOf(who)>=0;}
function drawList(){sets.innerHTML=G.map(function(g){var it=C.filter(function(c){return c.g===g[0]&&visible(c);});if(!it.length)return '';
  return '<div class="va-set"><div class="va-set-h">'+esc(g[1])+'</div>'+it.map(function(c){
  return '<button type="button" class="va-pick'+(cur&&cur.id===c.id?' on':'')+'" data-id="'+c.id+'">'+(c.clips.length?'<img src="'+c.clips[0].thumbS+'" alt="" loading="lazy" width="64" height="36">':'<span class="va-noimg" aria-hidden="true">NO VIDEO</span>')+'<span><b>'+esc(c.title)+'</b><span>'+esc(c.len)+' · '+esc(c.short)+'</span></span></button>';}).join('')+'</div>';}).join('');}
list.addEventListener('click',function(e){var b=e.target.closest('.va-pick');if(b)show(b.dataset.id,true);});
var S=atlSearch({box:list.querySelector('.atl-ls'),root:sets,item:'.va-pick',set:'.va-set',noun:['lesson','lessons'],
  text:function(id){var c=C.find(function(k){return k.id===id;})||{};return [c.title,c.short,c.gname,c.chip,c.vignette,(c.who||[]).join(' ')].concat(c.ask||[],c.teach||[],c.since||[]).join(' ');}});
function credit(k){if(k.self)return 'Video: <a href="'+k.licUrl+'">'+esc(k.lic)+'</a> · <a href="'+k.page+'">Video page</a>. A cartoon explainer made by renalcarematters.com.';
  var lic=k.licUrl?'<a href="'+k.licUrl+'" rel="license noopener" target="_blank">'+esc(k.lic)+'</a>':esc(k.lic)+(k.licNote?' ('+esc(k.licNote)+')':'');
  return 'Video: '+esc(k.author)+' · <a href="'+k.page+'" target="_blank" rel="noopener">Wikimedia Commons</a> · '+lic+'. Streams unmodified from Wikimedia Commons.';}
function show(id,push){cur=C.find(function(c){return c.id===id;})||C[0];
  var n=cur.clips.length;
  stage.classList.remove('playing');
  // a lesson change turns the Pointer off: left on, its drawing layer covered the new video, so Play seemed frozen (Nov 30 2026)
  var ptb=stage.querySelector(':scope>.atl-pt-btn[aria-pressed="true"]');if(ptb)ptb.click();
  // keep the Atlas tools' pointer (button, canvas, tip, colors) when the stage is redrawn for another lesson
  var keep=[].slice.call(stage.querySelectorAll(':scope>.atl-pt-cv,:scope>.atl-pt-tip,:scope>.atl-pt-btn,:scope>.atl-pt-sw'));
  if(!n){stage.innerHTML='<div class="va-novid"><b>No video yet</b><p>'+esc(cur.novideo)+'</p>'+(cur.links.length?'<ul>'+cur.links.map(function(l){return '<li><a href="'+l[1]+'">'+esc(l[0])+'</a></li>';}).join('')+'</ul>':(cur.plates.length?'<ul>'+cur.plates.map(function(p){return '<li><a href="nephrology-atlas-illustrations.html#'+p[0]+'">See plate '+esc(p[2])+' · '+esc(p[1])+'</a></li>';}).join('')+'</ul>':''))+'</div>';}
  else{
  stage.innerHTML='<div class="va-player"></div><button type="button" class="va-fs" aria-label="Full screen" title="Full screen">'+FS_IN+'</button>'
    +(n>1?'<div class="va-tabs" role="group" aria-label="Clips">'+cur.clips.map(function(k,i){return '<button type="button" data-i="'+i+'" aria-pressed="'+(i===0)+'"><img src="'+k.thumbS+'" alt="" loading="lazy">'+(i+1)+(k.label?' · '+esc(k.label):' · '+esc(k.len))+'</button>';}).join('')+'</div>':'')
    +'<div class="va-meta"><span>'+esc(cur.chip||(cur.real?'Real ultrasound':(cur.clips[0].author==='Osmosis'?'Animated explainer':'Video')))+'</span><span>'+esc(cur.len)+(cur.long?' · long':'')+'</span><span>'+esc(cur.clips[0].lic)+'</span><span>'+esc(cur.clips[0].year)+'</span>'
    +(cur.clips[0].self?'<span>Captions in the video</span>':'')+(cur.clips[0].subs.length?'<span>Subtitles: '+esc(cur.clips[0].subs.join(', '))+'</span>':'')+'</div>'
    +'<div class="va-credit">'+credit(cur.clips[0])+(cur.creditExtra?' '+esc(cur.creditExtra):'')+'</div>';
  load(0,false);}
  keep.forEach(function(x){stage.appendChild(x);});
  var h='<div class="va-mod">'+esc(cur.gname)+' · For '+esc(cur.who.map(function(w){return w==='patients'?'patients and care partners':'clinicians and students';}).join(' and '))+'</div><h2>'+esc(cur.title)+'</h2>';
  if(cur.vignette)h+='<p class="va-vig">'+esc(cur.vignette)+'</p>';
  if(cur.notes.length)h+='<div class="va-notes"><h3>RENALCAREMATTERS NOTES: corrections and updates</h3><p>Checked against the video\'s transcript. Tap a time to jump there.</p><ul>'+cur.notes.map(function(x){return '<li><button type="button" class="va-ts" data-s="'+x[0]+'" aria-label="Jump to '+x[1]+'">'+x[1]+'</button><span>'+esc(x[2])+'</span></li>';}).join('')+'</ul></div>';
  h+='<h3>'+(n?'While you watch, ask yourself':'Questions to think about')+'</h3>'+ul(cur.ask);
  if(cur.reading&&cur.reading.length)h+='<h3>Our reading of the clips</h3><button type="button" class="va-btn" data-x="reveal">Show the reading</button><div data-x="ans" hidden>'+ul(cur.reading)+'</div>';
  h+='<h3>Teaching points</h3>'+ul(cur.teach);
  cur.clips.forEach(function(k,i){if(k.tr)h+='<details class="va-tr"><summary>Read the transcript'+(n>1?' (clip '+(i+1)+')':'')+'</summary>'+k.tr.p.map(function(x){return '<p>'+esc(x)+'</p>';}).join('')+'<p class="va-tr-by">'+esc(k.tr.by)+'</p></details>';});
  if(cur.since.length)h+='<h3>What has changed since this video ('+esc(cur.clips[0].year)+')</h3>'+ul(cur.since,'va-since');
  if(cur.links.length)h+='<h3>'+esc(cur.linksH||'Emergency Quick Cards')+'</h3><ul>'+cur.links.map(function(l){return '<li><a href="'+l[1]+'">'+esc(l[0])+'</a></li>';}).join('')+'</ul>';
  if(cur.plates.length)h+='<h3>In the illustrated Atlas</h3><ul>'+cur.plates.map(function(p){return '<li><a href="nephrology-atlas-illustrations.html#'+p[0]+'">Plate '+esc(p[2])+' · '+esc(p[1])+'</a></li>';}).join('')+'</ul>';
  if(cur.phys&&cur.phys.length)h+='<h3>In the physiology course</h3><ul>'+cur.phys.map(function(r){return '<li><a href="'+r[0]+'">'+esc(r[1])+'</a></li>';}).join('')+'</ul>';
  if(cur.rx.length)h+='<h3>On real images</h3><ul>'+cur.rx.map(function(r){return '<li><a href="nephrology-atlas-radiology.html#'+r[0]+'">'+esc(r[1])+'</a></li>';}).join('')+'</ul>';
  if(n&&!cur.checked&&!cur.real&&!cur.clips[0].self)h+='<p class="va-review">Not yet checked against a transcript: Commons has no English transcript for this video. The "What has changed" box covers guidance known to be newer than the video.</p>';
  if(D.status==='draft'||cur.unsigned)h+='<p class="va-review">Draft teaching notes: awaiting clinical sign-off.'+(n?' License checked '+esc(cur.clips[0].verified)+'.':'')+'</p>';
  info.innerHTML=h;
  list.querySelectorAll('.va-pick').forEach(function(b){b.classList.toggle('on',b.dataset.id===cur.id);});
  if(push)try{history.replaceState(null,'','#'+cur.id);}catch(e){}
  document.title=cur.title+' · Video Lessons · Nephrology Visual Atlas';}
info.addEventListener('click',function(e){var ts=e.target.closest('.va-ts');if(ts){var v=stage.querySelector('video');if(v){var go=function(){v.currentTime=+ts.dataset.s;var p=v.play();if(p&&p.catch)p.catch(function(){});};if(v.readyState>=1)go();else{v.preload='metadata';v.addEventListener('loadedmetadata',go,{once:true});v.load();}if(window.matchMedia('(max-width:760px)').matches)stage.scrollIntoView({behavior:'smooth',block:'start'});}return;}
  var x=e.target.closest('[data-x=reveal]');if(!x)return;info.querySelector('[data-x=ans]').hidden=false;x.hidden=true;});
// ----- inline player: plays in the box, so the teaching points stay in view (Dr. Rivero, Nov 30 2026) -----
// Native <video> streaming from Wikimedia's servers (preload none: only the poster loads until Play).
// If the browser cannot play any version, the Commons player takes over in the same box.
// Full screen on the whole stage, not the bare <video>, so the Pointer stays on top of the playing video
// (Dr. Rivero, Nov 30 2026). iPhone has no element full screen: it falls back to the video's own.
var FS_IN='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>',
    FS_OUT='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/></svg>';
var fsOK=!!(stage.requestFullscreen||stage.webkitRequestFullscreen);
function fsEl(){return document.fullscreenElement||document.webkitFullscreenElement;}
function fsToggle(){if(fsEl()){(document.exitFullscreen||document.webkitExitFullscreen).call(document);return;}
  if(fsOK){var p=(stage.requestFullscreen||stage.webkitRequestFullscreen).call(stage);if(p&&p.catch)p.catch(function(){});return;}
  var v=stage.querySelector('video');if(v&&v.webkitEnterFullscreen)v.webkitEnterFullscreen();}
['fullscreenchange','webkitfullscreenchange'].forEach(function(ev){document.addEventListener(ev,function(){var on=fsEl()===stage, b=stage.querySelector('.va-fs');
  if(b){b.innerHTML=on?FS_OUT:FS_IN;b.setAttribute('aria-label',on?'Exit full screen':'Full screen');b.title=on?'Exit full screen (Esc)':'Full screen';}});});
function load(i,autoplay){var k=cur.clips[i], box=stage.querySelector('.va-player');
  stage.querySelectorAll('.va-tabs button').forEach(function(b){b.setAttribute('aria-pressed',+b.dataset.i===i);});
  var v=document.createElement('video');
  v.controls=true;v.preload='none';v.setAttribute('playsinline','');if(!k.self)v.crossOrigin='anonymous';v.poster=k.thumbL;
  v.setAttribute('aria-label',cur.title+(cur.clips.length>1?', clip '+(i+1):''));
  if(cur.real)v.loop=true;
  if(fsOK){v.setAttribute('controlslist','nofullscreen');v.addEventListener('dblclick',function(e){e.preventDefault();fsToggle();});}
  k.src.forEach(function(s){var e=document.createElement('source');e.src=s[0];e.type=s[1];v.appendChild(e);});
  k.tracks.forEach(function(tr){var e=document.createElement('track');e.kind='subtitles';e.src=tr[0];e.srclang=tr[1];e.label=tr[2];if(tr[1]==='en')e['default']=true;v.appendChild(e);});
  var srcs=v.querySelectorAll('source'), last=srcs[srcs.length-1];
  if(last&&!k.self)last.addEventListener('error',function(){fallback(k,box);});
  v.addEventListener('play',function(){stage.classList.add('playing');document.querySelectorAll('.va-player video').forEach(function(o){if(o!==v)o.pause();});});
  v.addEventListener('pause',function(){if(!v.seeking)stage.classList.remove('playing');});
  v.addEventListener('ended',function(){stage.classList.remove('playing');});
  box.innerHTML='';box.appendChild(v);
  if(autoplay){var p=v.play();if(p&&p.catch)p.catch(function(){});}}
function fallback(k,box){box.innerHTML='<iframe src="'+k.embed+'" title="'+esc(cur.title)+'" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe><span class="va-fb">Playing in the Wikimedia Commons player</span>';}
stage.addEventListener('click',function(e){if(e.target.closest('.va-fs')){fsToggle();return;}var b=e.target.closest('.va-tabs button');if(b)load(+b.dataset.i,true);});
document.addEventListener('keydown',function(e){if(e.key==='k'&&e.target===document.body){var v=stage.querySelector('video');if(v){v.paused?v.play():v.pause();e.preventDefault();}}});
document.querySelectorAll('.va-chips button').forEach(function(b){b.addEventListener('click',function(){who=b.dataset.w;
  document.querySelectorAll('.va-chips button').forEach(function(x){x.setAttribute('aria-pressed',x===b);});
  drawList();S.run();if(!visible(cur)){var f=C.filter(visible)[0];if(f)show(f.id,true);}});});
var h=(location.hash||'').slice(1);cur=C.find(function(c){return c.id===h;})||C[0];drawList();show(cur.id,false);
window.addEventListener('hashchange',function(){var id=(location.hash||'').slice(1);if(C.some(function(c){return c.id===id;}))show(id,false);});
})();
""".replace("__SEARCH_JS__", SEARCH_JS.strip())


def main():
    check = "--check" in sys.argv
    SP = json.loads((ROOT / "data/atlas-videos/sources-pilot.json").read_text(encoding="utf-8"))
    src, TKEY = {i["id"]: i for i in SP["items"]}, SP["transcode_key"]
    gname = dict(GROUPS)
    PM, RX = plate_meta(), rx_meta()
    # Links back to the Normal Kidney Physiology modules that show this video (tools/physiology/video_links.json)
    sys.path.insert(0, str(ROOT / "tools" / "physiology"))
    import course as KP  # noqa: E402
    VL = json.loads((ROOT / "tools/physiology/video_links.json").read_text(encoding="utf-8"))
    mods = {m[0]: m for m in KP.MODULES}
    PHYS = {}
    for k, pairs in VL.items():
        if not k[0].isdigit(): continue
        m = mods[int(k)]
        for sid, vid in pairs:
            row = [f"{KP.file_for(m[0], m[1])}#{sid}", f"Module {m[0]} · {m[3]}"]
            if row not in PHYS.setdefault(vid, []): PHYS[vid].append(row)
    seen = set()
    data, hidden = [], []
    bad = set(CORRECTIONS) - {c["id"] for c in CASES if c["clips"]}
    if bad:
        sys.exit(f"viewer notes for unknown or hidden cards: {sorted(bad)}")
    for c in CASES:
        if c["g"] not in gname:
            sys.exit(f"{c['id']}: unknown group {c['g']}")
        for p in c["plates"]:
            if p not in PM:
                sys.exit(f"{c['id']}: unknown plate {p}")
        for r in c["rx"]:
            if r not in RX:
                sys.exit(f"{c['id']}: unknown radiology case {r}")
        if not c["clips"]:
            hidden.append(c["id"])  # "No video yet" cards are hidden until a video exists (Dr. Rivero, Nov 30 2026)
            continue
        clips = []
        for cid in c["clips"]:
            s = src[cid]
            seen.add(cid)
            if s["license"] not in LIC:
                sys.exit(f"{cid}: license {s['license']} not on the allowed list")
            if (s.get("host") == "self") != (s["license"] == "self"):
                sys.exit(f"{cid}: license 'self' is only for our own self-hosted videos (host 'self')")
            if s.get("host") == "self":
                clips.append(self_clip(cid, s)); continue
            clips.append(dict(page=s["page"], embed=s["page"] + "?embedplayer=yes", author=s["author"], lic=s["license"],
                              licUrl=LIC[s["license"]], licNote=s.get("license_note", ""), label=s.get("clip_label", ""), source=s.get("source", ""), len=mmss(s["duration_s"]), year=s["date"][:4], verified=s["verified"][:10],
                              subs=[LANG.get(x, x) for x in s.get("subtitles", [])], tr=transcript(cid, s["author"]),
                              src=media(s["commons_file"], s["transcodes"], s["duration_s"], TKEY), tracks=tracks(s["commons_file"], s.get("subtitles", [])),
                              thumbS=thumb(s["commons_file"], 330), thumbL=thumb(s["commons_file"], 960)))
        total = sum(src[cid]["duration_s"] for cid in c["clips"])
        data.append(dict(id=c["id"], g=c["g"], gname=gname[c["g"]], who=c["who"], title=c["title"], short=c["short"],
                         len=("No video yet" if not clips else mmss(total) if len(clips) == 1 else f"{len(clips)} clips"),
                         novideo=c.get("novideo", ""), links=c.get("links", []), linksH=c.get("links_h", ""), unsigned=c.get("unsigned", False),
                         notes=[[int(m) * 60 + int(s), f"{m}:{s}", txt] for (ts, txt) in CORRECTIONS.get(c["id"], []) for m, s in [ts.split(":")]],
                         checked=c["id"] in CORRECTIONS, creditExtra=c.get("credit_extra", ""), chip=c.get("chip", ""), long=c.get("long", False), real=c.get("real", False),
                         vignette=c.get("vignette", ""), ask=c["ask"], reading=c.get("reading", []), teach=c["teach"], since=c["since"],
                         plates=[[p, PM[p][1], PM[p][0]] for p in c["plates"]], rx=[[r, RX[r]] for r in c["rx"]], phys=PHYS.get(c["id"], []), clips=clips))
    unused = set(src) - seen
    if unused:
        sys.exit(f"sources not used by any card: {sorted(unused)}")
    n = len(data)
    nnov = 0
    nself = sum(1 for i in src.values() if i.get("host") == "self")
    where = "open-licensed sources" + (" and our own explainers" if nself else "")
    mins = round(sum(i["duration_s"] for i in src.values()) / 60)
    t3 = SRC3D.read_text(encoding="utf-8")
    head = t3[t3.index("<head>") + 6:t3.index("<style>")]
    title = "Video Lessons · Nephrology Visual Atlas"
    head = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", head)
    desc = ("Open-licensed kidney videos with teaching notes: how the kidney works, acute kidney injury, CKD, diabetic kidney disease, "
            "IgA nephropathy, polycystic kidneys, hyperkalemia, stones, hydronephrosis, bedside ultrasound and dialysis safety.")
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(desc)}">', head)
    head = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="' + ("index, follow" if INDEX else "noindex, nofollow") + '">', head)
    head = head.replace("nephrology-atlas-3d", "nephrology-atlas-videos")
    head = re.sub(r'(og:title|twitter:title)" content="[^"]*"', rf'\1" content="{title}"', head)
    head = re.sub(r'og:description" content="[^"]*"', 'og:description" content="Kidney videos from open-licensed sources, each with questions to ask while you watch, teaching points and what has changed since."', head)
    head = re.sub(r"<script type=\"application/ld\+json\">.*?</script>\n?", "", head, flags=re.S)
    hdr = t3[t3.index('<header class="site-header">'):t3.index("</header>") + 9]
    pilot = ("" if INDEX else '<div class="va-pilot"><div><b>Pilot draft, local only.</b> The teaching notes await clinical sign-off. '
             'This page is not indexed and not linked from the Atlas yet.</div></div>\n')
    body = f"""<body>

{hdr}

{SH.hero("va", "Video <em>Lessons</em>", f"{n} kidney videos from {where} (about {mins} minutes){f", plus {nnov} topics where no open video exists yet" if nnov else ""}, each with questions to ask while you watch, our teaching points, and what has changed since the video was made.", [(n, "videos"), (mins, "minutes"), ("", "For patients and clinicians")])}

{pilot}<div class="va-chips" role="group" aria-label="Show videos for"><button type="button" data-w="all" aria-pressed="true">All videos</button><button type="button" data-w="patients" aria-pressed="false">Patients and care partners</button><button type="button" data-w="clinicians" aria-pressed="false">Clinicians and students</button></div>

<div id="va">
  <nav class="va-list" aria-label="Videos">{search_html("lessons", "Search the lessons", "Search the video lessons")}<div class="va-sets"></div></nav>
  <div class="va-stage"></div>
  <aside class="va-info" aria-live="polite"></aside>
</div>

<section class="va-how">
  <details>
    <summary>About these videos</summary>
    <ul>
      <li><b>How to use them:</b> read the questions first, watch, then check yourself against the teaching points. The "What has changed" box flags guidance that is newer than the video.</li>
      <li><b>Where they come from:</b> {"the open-licensed videos stream unmodified from Wikimedia Commons; the Medicines at home explainers are our own, played from renalcarematters.com. All play" if nself else "every video streams unmodified from Wikimedia Commons and plays"} right here, beside its teaching points. The credit line under each video names the author, source and license (CC BY-SA 4.0 or public domain{"; our own: © renalcarematters.com" if nself else ""}). The teaching notes are written by renalcarematters.com.</li>
      <li><b>Mobile data:</b> nothing loads until you press Play, and the videos stream at 480p (about 7 to 15 MB for a 5 to 15 minute explainer). On a phone the video stays pinned at the top while you scroll through the teaching points.</li>
      <li><b>Subtitles:</b> where Commons has English subtitles they are on by default; switch or turn them off with the CC button in the player.</li>
      <li>These videos are for education only. They are not endorsed by, and do not endorse, renalcarematters.com, and they do not replace your own care team's advice or your unit's protocols.</li>
    </ul>
  </details>
</section>

<footer class="atlas-footer">
  <div>Nephrology Visual Atlas · Video lessons<br>Videos remain under their own licenses (credited on each video){"; our explainers © renalcarematters.com" if nself else ""}</div>
  <div style="text-align:right">© 2026 renalcarematters.com<br><a href="/terms">Terms of use</a></div>
</footer>

<button id="darkToggle" type="button" aria-label="Appearance"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button>
<script type="application/json" id="va-data">{json.dumps(dict(status=STATUS, groups=GROUPS, cases=data), ensure_ascii=False).replace("</", "<\\/")}</script>
<script>{JS}</script>
</body>
</html>
"""
    out = "<!DOCTYPE html>\n<html lang=\"en\">\n<head>" + head + "<style>" + CSS + "</style>\n" + SH.style_tag() + "\n</head>\n" + body
    old = PAGE.read_text(encoding="utf-8") if PAGE.exists() else ""
    m = re.search(r"<!-- rc-theme-boot -->.*?<!-- /rc-theme-boot -->", old, re.S)
    if m:
        out = re.sub(r"<!-- rc-theme-boot -->.*?<!-- /rc-theme-boot -->", lambda _: m.group(0), out, flags=re.S)
    # keep the tags later steps add (the side rail from patch_guide_rail.py; the Atlas tools from build_atlas.py:
    # Pointer, Lessons drawer; Focus mode from apply_focus.py), as build_radiology.py does
    for pat in (r'<script src="\.\./assets/guide-rail\.[0-9a-f]+\.js" defer></script>',
                r'<script src="\.\./assets/academy-focus\.[0-9a-f]+\.js" defer></script>',
                r'<script src="/assets/atlas-tools\.[0-9a-f]+\.js" defer></script>'):
        t = re.search(pat, old)
        if t and not re.search(pat, out):
            k = out.rfind("</body>")
            out = out[:k] + t.group(0) + "\n" + out[k:]
    from section_composition import apply as apply_section
    out = apply_section(out, "va")
    if check:
        sys.exit(0 if out == old else 1)
    if out != old:
        PAGE.write_text(out, encoding="utf-8")
    print(f"videos: {n} cards ({len(hidden)} no-video cards hidden: {', '.join(hidden)}), {sum(len(x['notes']) for x in data)} viewer notes on {sum(1 for x in data if x['checked'])} cards, {len(src)} clips, ~{mins} min -> {PAGE.relative_to(ROOT)} ({'indexed' if INDEX else 'noindex draft'})")


if __name__ == "__main__":
    main()
