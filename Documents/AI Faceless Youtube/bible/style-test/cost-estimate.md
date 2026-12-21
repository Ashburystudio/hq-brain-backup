# Style Test Credit Estimate

## Models
- **Keyframes: nano_banana_2_1** — Best match for "nano_banana_pro" from brief. Supports up to 14 reference images (style frames + character refs), 16:9 aspect ratio, 1k–4k resolution, strong style consistency across shots. Cost: **1.5 credits/image**.
- **Animation: seedance_2_5** — Matches brief's "seedance_2_5 or kling3_0" for I2V via start_image. Supports `omni_reference` mode with start_image + up to 30 reference images, 4–30s duration, **480p draft mode** (finalizable within 7 days), 16:9 aspect ratio. Cost: **12 credits/clip (480p draft)**, **28 credits/clip (720p final)**, **64 credits/clip (1080p)**.
- *Alternative noted:* kling3_0 at 5 credits/clip (std mode, 4s, sound off) but only start/end image refs, max 15s, less style-control flexibility.

## Breakdown
| Item | Count | Est. credits each | Subtotal |
|---|---|---|---|
| Style frames (shot 1, both variants) | 2 | 1.5 | 3 |
| Keyframes (shots 2–8, both variants) | 14 | 1.5 | 21 |
| Keyframe retries (budget 1 extra try per shot) | 16 | 1.5 | 24 |
| Animation (16 clips × 4s, **720p final**) | 16 | 28 | 448 |
| Animation retries (budget 1 extra try per shot) | 16 | 28 | 448 |
| **Total estimated (720p final)** | | | **944** |

### Draft-first alternative (480p draft → finalize selected)
| Item | Count | Est. credits each | Subtotal |
|---|---|---|---|
| Style frames (shot 1, both variants) | 2 | 1.5 | 3 |
| Keyframes (shots 2–8, both variants) | 14 | 1.5 | 21 |
| Keyframe retries (budget 1 extra try per shot) | 16 | 1.5 | 24 |
| Animation drafts (16 clips × 4s, **480p draft**) | 16 | 12 | 192 |
| Animation draft retries (budget 1 extra try per shot) | 16 | 12 | 192 |
| **Subtotal draft phase** | | | **432** |
| Finalize selected clips to 720p (est. 8 clips × 2 variants) | 16 | +16* | 256 |
| **Total estimated (draft + finalize)** | | | **688** |

\* Finalizing a 480p draft to 720p costs the 720p rate (28 credits) minus the draft already paid (12 credits) = **+16 credits per clip finalized**.

## Notes
- All estimates from Higgsfield MCP `get_cost:true` preflights on active connection `higgsfield_mcp_gamont-socman`.
- 16 keyframes total (8 per variant × 2 variants). Shot 1 of each variant = style frame (2 total), reused as reference for shots 2–8 in that variant.
- 16 animation clips total (1 per keyframe, 4s each, 16:9).
- Retry budget: 1 extra attempt per shot for both keyframes and animation (max 3 tries per shot per standing instructions).
- nano_banana_2_1 supports `use_unlim:true` (free-trial unlimited generations) — if available, keyframe costs could be $0 credits.
- seedance_2_5 supports `draft:true` (480p) → `draft_job_id` to finalize at 720p/1080p/4k within 7 days.
- kling3_0 is cheaper (5 credits/clip) but limited to start/end image only; less suitable for multi-reference style locking.
- Credit cap for this test: **OWNER SETS AFTER SEEING ESTIMATE**.