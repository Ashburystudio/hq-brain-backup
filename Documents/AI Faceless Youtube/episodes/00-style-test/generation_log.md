# G0 Style Test — Generation Log

**Date:** 2026-11-17
**Task:** Two 30-second variants of Porsche cold open (Ink noir + Painted graphic novel)

## Model Selection

| Role | Model | Credits/Unit | Reason |
|------|-------|-------------|--------|
| Keyframes (images) | `recraft_v4_styles` | 1.0 | Built for custom style consistency via `style_id` + `style_match` — perfect for "style frame as reference" workflow |
| Animation (video) | `cinematic_studio_video_v2` | 6.0/4s | Cinematic camera/color/genre controls; supports reference frames; best value |

## Credit Estimate

| Variant | Keyframes (8) | Clips 4s×8 | Subtotal |
|---------|---------------|------------|----------|
| A — Ink noir | 8 × 1.0 = 8 | 8 × 6.0 = 48 | **56** |
| B — Painted graphic novel | 8 × 1.0 = 8 | 8 × 6.0 = 48 | **56** |
| **Total** | **16** | **96** | **112 credits** |

## Credit Cap

**Task template says:** `Credit cap for this test: [SET CAP]` — **not yet set.**

→ Need cap decision before generating.

## Shot List (8 shots × 4s = 32s per variant)

1. Night. Vast stock-exchange hall, giant ticker board, one number climbing. Slow push-in.
2. Trading floor, traders in silhouette, papers in the air. Slow drifting camera.
3. Close-up: a fictional trader lit by red screens. Slow push-in.
4. Rainy city at night, a glass tower, lights snapping on floor by floor. Crane up.
5. Chessboard: a small knight cornering a much larger king, dramatic side light. Slow orbit.
6. Wet country road, a sports car's taillights glowing in the rain. Low tracking shot.
7. Enormous factory complex at dawn, one small car in the foreground. Slow pull-back revealing the scale.
8. Calendar pages flipping back to 2005, dissolving into glowing lines and nodes of a network map. Push-in.

## Variant Palettes

| | Variant A — Ink noir | Variant B — Painted graphic novel |
|---|---|---|
| Dark | navy `#0E1A2B` | forest `#1E3B2F` |
| Light | parchment `#F2E8D5` | ivory `#F5F0E6` |
| Accent 1 | brass `#C9A227` | antique gold `#B8963E` |
| Accent 2 | oxblood `#A3262A` | burgundy `#6D1A36` |

## Generation Rules

- Fictional, generic characters only. No real people, no real faces, no likenesses.
- No logos, brand marks, real newspaper mastheads or exchange names.
- Car = generic sports-car silhouette, not a branded model.
- Keyframes first. Animate only after keyframes pass review.
- Max 3 tries per shot. Log every generation (model, prompt, credits).
- If estimate exceeds cap, halt and report.

---

## Generation Log Entries

*Entries will be appended as generations proceed.*