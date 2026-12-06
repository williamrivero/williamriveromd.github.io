import sys, subprocess, os, time
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
URL = "file://" + os.path.join(HERE, "anim.html")
FPS = 30

def stills(times):
    with sync_playwright() as p:
        b = p.chromium.launch()
        try:
            pg = b.new_page(viewport={"width": 1280, "height": 720})
            pg.goto(URL); pg.evaluate("document.fonts.ready")
            for t in times:
                pg.evaluate(f"seek({t})")
                pg.screenshot(path=os.path.join(HERE, f"still_{t}.jpg"), type="jpeg", quality=90)
        finally:
            b.close()

def chunk(a, b, out):
    tmp = out.replace(".mp4", ".tmp.mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-vf", "format=yuv420p", tmp], stdin=subprocess.PIPE)
    t0 = time.time()
    with sync_playwright() as p:
        br = p.chromium.launch()
        try:
            pg = br.new_page(viewport={"width": 1280, "height": 720})
            pg.goto(URL); pg.evaluate("document.fonts.ready")
            for f in range(int(a * FPS), int(b * FPS)):
                if time.time() - t0 > 540: raise SystemExit("time limit")
                pg.evaluate(f"seek({f / FPS})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        finally:
            br.close()
    ff.stdin.close()
    if ff.wait() == 0: os.rename(tmp, out)

if __name__ == "__main__":
    if sys.argv[1] == "stills": stills([float(x) for x in sys.argv[2:]])
    else: chunk(float(sys.argv[1]), float(sys.argv[2]), sys.argv[3])
