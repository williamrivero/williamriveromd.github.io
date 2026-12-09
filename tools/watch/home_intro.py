"""Featured homepage introduction, shared by the Watch page and its builder."""
from pathlib import Path

INTRO = '''<section class="vi-group" id="site-introduction" aria-labelledby="intro-title">
<h2 id="intro-title">Less uncertainty. More understanding.</h2>
<p class="vi-gd">There’s more beneath the surface of kidney care. Meet Renal Care Matters in this nine-second iceberg animation, with soft light and gentle wave sounds.</p>
<video controls playsinline preload="none" poster="/images/og/rcm-home-ocean-v1.jpg?v=39c23b3edf" width="1200" height="630" aria-label="Introducing Renal Care Matters" style="display:block;width:100%;height:auto;border-radius:12px;background:#062332">
<source src="/videos/home/rcm-iceberg.c10d710564.mp4" type="video/mp4">
<a href="/videos/home/rcm-iceberg.c10d710564.mp4">Download the introduction video</a>
</video>
<div class="vi-acts"><a href="/videos/home/rcm-iceberg.c10d710564.mp4" download="renal-care-matters-introduction.mp4" type="video/mp4">Download video · with sound</a><a href="/">Explore Renal Care Matters &rarr;</a></div>
<details class="w-tr"><summary>Read the on-screen text</summary><p>Kidney knowledge, connected. Less uncertainty. More understanding. From your first questions to your next clinical decision. Physician-written. Free. For everyone in kidney care. renalcarematters.com.</p><p>Audio: gentle waves; no spoken narration.</p></details>
</section>'''

def apply(page):
    if 'id="site-introduction"' in page:
        return page
    marker = '<main class="w-main">'
    assert marker in page, 'Watch main landmark missing'
    return page.replace(marker, marker + '\n' + INTRO, 1)

if __name__ == '__main__':
    p = Path(__file__).resolve().parents[2] / 'watch/index.html'
    p.write_text(apply(p.read_text()))
