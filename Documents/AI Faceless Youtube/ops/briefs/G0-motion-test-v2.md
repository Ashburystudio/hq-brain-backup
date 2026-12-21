# Brief: style I motion test, version 2 (from Claude, 2026-11-18)

**Why v2:** in `motion-test.mp4` the executive never appears. The copy `ops/scratch/motion-public/exec-cutout.png` is a broken 11 KB file (the original is 1.08 MB), so the layer failed to load while the render still exited 0. The back plate was also blurred far too much (gblur 14), and the source images are only 1376×768, so they look soft once enlarged to 1080p. The halftone check in v1 measured a blurred image, so it doesn't count.

New rules this brief follows (now in the skills): stills are ≥2048 px on the long side (`generation-production`, "Still resolution"); every Remotion render is checked by looking at frames before it's reported (`edit-and-finish`, section 0).

## Step 1 — Production (on Claude; progress `ops/progress/production.md`)
Upscale two images once each with Higgsfield `upscale_image` to at least 2752×1536: `bible/style-test/lock-test/I/shot-3.png` and `bible/style-test/lock-test/I/exec-cutout.png` (keep the transparent background; if the upscaler drops transparency, upscale `sheet.png`'s executive instead and cut it out with `remove_background`). Project "Faceless Channel - Production". Save as `lock-test/I/shot-3-2k.png` and `lock-test/I/exec-cutout-2k.png` with `fetch_media.py`. **Budget: ≤10 credits**; check `transactions` before and after. Report sizes and credits.

## Step 2 — Editor (progress `ops/progress/editor.md`)
Two renders, same layout as v1 except:
- Back layer: `shot-3-2k.png`, **light** blur (sigma 3) and slightly darkened.
- Front layer: `exec-cutout-2k.png`, x 0.68, y 1, h 0.75, enter right, idle breathe. Verify the public-folder copies match their sources before rendering.
- Smoke + vignette as before.
- `motion-test-v2-slow.mp4`: push-in 8% over 5 s (documentary pace).
- `motion-test-v2-fast.mp4`: push-in 15% over 5 s.
Then, for each file, extract frames at 0.5 s, 2.5 s and 4.5 s, look at them, and write in `motion-test-v2-notes.md`: is the executive visible and sharp, is the background soft but readable, any halftone shimmer between neighbouring frames (compare 2.5 s and 2.53 s crops of the executive's suit at 100%). Measurements as in v1, plus what you saw.

**Done when:** both files exist, the notes describe the frames, and all ticks are done. No `.bat` files: run commands directly in your own shell (a `chk1.bat` was written at 19:59 during v1).
