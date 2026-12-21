# Style I motion test v2 — notes (Editor, 2026-11-18)
Files: `motion-test-v2-slow.mp4` (8% push-in, 8.58 MB) and `motion-test-v2-fast.mp4` (15% push-in, 8.84 MB). Both 1920x1080, 30 fps, 150 frames, 5.0 s, h264 crf 16, muted. Render log: ops/logs/editor-render-v2.txt (exit 0, no errors).

## Inputs
- Front: `exec-cutout-2k.png` (4096x2294 RGBA, hand repaired), 2,109,120 bytes, SHA-256 ef5655c2…ff92d — public-folder copy identical (size + hash). The broken 11 KB v1 `exec-cutout.png` was deleted from the public folder.
- Back: `shot-3-2k.png` → scaled/cropped to 3840x2160, gaussian blur sigma 3 (applied at 3840 px, about 1.5 px at 1080p), brightness -0.06 → `shot-3-2k-bg.png` (derived file, not a copy). Source shot-3-2k.png is 17.6 MB.
- Layout as v1: exec x 0.68, y 1, h 0.75, depth 0.7, enter right, idle breathe; smoke + vignette; bg scale 1.12 + camera.
- Code change (additive, default unchanged): `pushAmount` prop in Layered.tsx sets the push-in zoom (0.08 default).

## What I saw (frames at 0.5, 2.5, 4.5 s of both files, viewed)
- **Executive visible and sharp in all six frames.** Red three-piece suit, round glasses, arms crossed, clean cut-out edge, no grey halo, no hand artefact. He is already in place at 0.5 s (entrance finished in ~0.6 s), feet on the floor line, head clear of the top edge. Slow: height ~750 px at 0.5 s, a little larger by 4.5 s. Fast: clearly bigger at 4.5 s (head ~235 px from top, suit fills x 1180–1430), still fully in frame.
- **Background soft but readable?** Readable yes; soft only slightly. Halftone, crowd faces, board text and the chart are all legible. Sigma 3 at 4K is mild, so the crowd is still crisp next to the executive; the depth separation comes mostly from the darkening and vignette. Say if you want sigma 6 for more separation.
- **Halftone shimmer:** compared 2.5 s vs 2.533 s, 360x300 crop of the suit at 100% (ops/scratch/mt2/crop-slow.png, crop-fast.png). Dot pattern on the waistcoat and trousers stays stable between the frames in the slow file; no flicker seen. Whole-frame difference 2.5 vs 2.533: slow mean luma diff 1.34 (max 148), fast 2.06 (max 170). The difference is the camera move plus moving papers/smoke; fast is higher because it moves more. No extra checks were run on the fast crop beyond the numbers; I looked at the slow crop closely and the fast frames at full size.
- Smoke: very faint, hard to see at the feet; at the floor line there is a small dark smear under the shoes, which reads as a shadow. Fine for a test.
- Fast pushes the exec noticeably bigger and crops the board text ("VINTAGE STOCK…", "STATUS BOARD") more than slow; slow feels documentary, fast feels like an emphasis move.
- Shot-3 contains generated text ("VINTAGE STOCK EXCHANGE", "STATUS BOARD", garbled numbers). Fine for a test; a real episode shot needs text-free plates or a legibility check.
