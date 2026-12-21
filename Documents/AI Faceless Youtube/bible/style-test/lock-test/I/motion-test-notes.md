# Style I motion test — notes (measurements only)

## Render settings
- Composition: Layered (Remotion), job file ops/scratch/JOBS-motion-test.json
- 150 frames, 5.000 s, 1920x1080, 30 fps, h264, crf 16, yuvj420p, muted, concurrency 1
- Back layer: shot-3.png, gblur 14 + darkened (ops/scratch/motion-public/shot-3-bg.png)
- Front layer: exec-cutout.png, depth 0.7, x 0.68, y 1, h 0.7, enter right, idle breathe
- Camera push-in 8% over 5 s; fx smoke + vignette; seed style-I-motion-test
- Output: 2,391,122 bytes, ~3.82 Mbps
- Render time: 39 s wall (bundle + render), exit 0. (A first attempt failed in 20 s: relative publicDir returned 404; fixed with an absolute path.) Log: ops/logs/editor-render.txt

## Halftone shimmer / flicker check (ffmpeg frame comparison)
- Frame-to-frame luma difference (YDIF), 150 frames: min 0.000 (frame 0, no predecessor), median 0.177, mean 0.176, max 0.219. Frame 149 falls to 0.110 (end ease-out). No spikes.
- High-frequency energy (|gray − gblur σ2|, mean luma): min 0.387, median 0.398, max 0.420. Frame-to-frame change: mean 0.0094, max 0.0234. Drift first→last frame: 0.399 → 0.397.
- Outliers beyond 5×MAD: HF none; YDIF only frames 0 and 149 (start/end edges).
- Frames with visible halftone shimmer or flicker: none detected.
- motion-test-b.mp4 not rendered (no flicker).
- Not verified: visual inspection by eye; the metrics are global-frame, so a small local shimmer could be missed.
