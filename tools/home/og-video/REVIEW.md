# Fade and god-ray preview review

Nine-second silent animation, 1200 × 630 at 30 fps. Replaced the downward wipe with a 3.5-second sine-eased fade. The surface remains visible while the underwater iceberg fades in. Pale teal Godrays shader light moves slowly from the top-right waterline; headline and logo remain still.

Reused the exact site artwork, canonical Care Loop logo and Manrope font. Godrays comes from the HyperFrames registry / shaders.com (MIT); the bundled third-party license is retained in compositions/lib.

Checks passed runtime, layout, contrast and craft. One intentional lint warning: duplicate image source, because the fixed surface crop and fading underwater image are two layers of the same artwork. Silence is intentional. Inspected the beat sheet and decoded output frame. Render used screenshot capture with hardware GPU; ffprobe verified H.264/yuv420p, 1200 × 630, 9 seconds.

The footer is secondary at phone size; the headline is the primary read. Rays are intentionally restrained behind the text. Approved by the user for publication. Homepage metadata advertises the video and retains the static preview image.
