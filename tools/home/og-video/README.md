# Homepage Open Graph video

Approved fade and god-ray animation, December 9, 2026. 9 seconds, 1200 × 630, 30 fps, H.264/yuv420p MP4 with stereo AAC wave ambience. Production file: `videos/home/rcm-iceberg.c10d710564.mp4`. SHA-256 prefix: `c10d710564`.

The homepage retains its static OG image and website type. These tags advertise video support; the receiving app decides whether to play video or display the image. The video is metadata only and is not downloaded during ordinary homepage viewing.

## Re-render

From this directory, create `assets/fonts/`, then copy these repository files:
- `assets/home-ocean-iceberg.webp` → `assets/iceberg.webp`
- `brand/care-loop-v2/master/rcm-horizontal-reverse.svg` → `assets/care-loop.svg`
- `tools/home/Manrope.ttf` → `assets/fonts/Manrope.ttf`

Use HyperFrames 0.10.23: check, inspect snapshots, then render with `--quality delivery`. Preserve the shader library license. Hash the MP4 filename and update all homepage og:video URLs after replacing it. Local asset copies and render caches need not be committed.

The included assets/wave-bed.wav is a trimmed public-domain wave recording; see assets/AUDIO-CREDITS.md for provenance and processing. Audio fades and volume automation are in index.html.
