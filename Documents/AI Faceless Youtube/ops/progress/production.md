# Production progress

## G0 motion test v2 — Step 1 (brief: ops/briefs/G0-motion-test-v2.md, started 2026-11-18 20:55)
- [x] 1. Transactions/balance check before — balance 6007 (latest txns are Sound ElevenLabs spends, concurrent) — 20:58
- [x] 2. Upload — media shot-3=adf44ff5-2909-451f-a135-a3a62dd7cda4, exec-cutout=2750eb68-8392-47a0-871d-629aef4b8475 — 21:02
- [x] 3. Estimate — 2 credits each (2k and 4k same), using 4k, total 4 — 21:02
- [x] 4. Upscale shot-3 — job c32c9720-37f5-4c41-8fcd-5f97d578184c (4k, attached to project) — 21:08
- [x] 5. Upscale exec-cutout — job 9266a911-2535-48b6-90ff-249308c381ab (4k, attached) — alpha DROPPED (RGB on flat grey) — kept as bible/style-test/lock-test/I/exec-upscaled-rgb-4k.png — 21:06
- [x] 5b. remove_background on upscaled exec (job 9266a911) -> job 2c9e8b73-628d-4a5d-ae81-6587a8891118 (attached) -> exec-cutout-2k.png. Chosen over the sheet.png fallback: same pose as v1, higher-res source. Raw saved as exec-cutout-2k-raw.png; it inherited v1's hole at the left hand/cuff (7034 px, enclosed) -> filled locally from exec-upscaled-rgb-4k.png (ops/scratch/fill_holes.py, 0 credits) — 21:16
- [x] 6. Save shot-3-2k.png — bible/style-test/lock-test/I/shot-3-2k.png (4096x2294) — 21:09
- [x] 7. Save exec-cutout-2k.png — fetch_media OK (raw), repaired -> bible/style-test/lock-test/I/exec-cutout-2k.png — 21:16
- [x] 8. Verify — shot-3-2k.png 4096x2294 RGB 17.6 MB, sharp; exec-cutout-2k.png 4096x2294 RGBA 2.1 MB (raw 4.3 MB), alpha 0-255, 91.3% transparent (same as original), edges checked on green — 21:18
- [x] 9. Transactions after — 2+2 (Bytedance Image Upscale) +1 (Image Background Remover) = 5 credits; balance 6007 -> 6002 — 21:19

Note: progress file was rewritten at 21:10 after a script encoding error truncated it; contents restored from session log.
