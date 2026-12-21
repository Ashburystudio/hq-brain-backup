# 09 — Thumbnail base images: cost estimate (ESTIMATE ONLY) — Episode 01: Porsche vs Volkswagen

Written by Production, 2026-11-19 14:35 PT, after G1 (working title + S1; Test & Compare across S1–S3).
Source concepts: `02-packaging-concepts.md` (revision 2). **Nothing has been generated; 0 credits spent.**

## The three base images (16:9, no text, no numbers)

All three: 16:9, Style I · Noir round-heads, palette "Moat and blood" (ink #14110F, parchment #F2E8D5, brass #C9A227, oxblood #A3262A, smoke #8A8178). **No lettering, numbers, logos or brand marks baked in** (the Packaging Lead overlays text in Oswald 700). Each frame leaves a clean, flat ink area for the overlay. Output 2752×1536 (2k), so the Packaging Lead can crop down to 1280×720 and the S1/S2 image can double as the cold-open frame.

| # | Content | Clear space for text | People? | References |
|---|---|---|---|---|
| S1 | One round-head figure, dark coat, oxblood pocket square, small at bottom-left, looking up at a brass share-price line shooting vertically up the right two-thirds, ending in a brass glow with a plain generic factory silhouette (no VW mark) on top | Empty ink band, upper-left (for MOST VALUABLE) | Yes, 1 foreground figure: full face rule + the bible's people prompt lines | Style sheet + face-rule sheet (bible §5: two references for every shot with people) |
| S2 | Pure chart: flat smoke-grey line across the frame, then one brass spike straight up; small oxblood node at its foot, large brass-outlined node at the peak. No axes labels, no gridline numbers | Ink area left/upper-left (for MOST VALUABLE) | No | Style sheet |
| S3 | Hard oxblood diagonal split. Left: small car-shaped node (generic silhouette). Right: huge factory-shaped node with a brass spike rising behind it (right half only) | One flat ink zone on each side for PORSCHE · VW | No | Style sheet |

## Model and price (price check 2026-11-19 14:33 PT)

- **Model:** `nano_banana_2_1`, 16:9, 2k. This is the model the bible's style sheet and face-rule sheet were made with today, so the look matches (skill rule: don't switch the keyframe model mid-episode).
- **Higgsfield cost estimate:** **2 credits per image** (quote: 2, exact 2). Edit passes (face-rule fixes) cost the same, 2 credits each (confirmed on today's sheet edits).
- Older bible arithmetic listed 1.5 credits/image; the current price is 2.

## Tries and totals

Max 3 tries per image (`episode.py loop`), then NEEDS REWRITE. Only S1 has a person, so only S1 can need face-rule edit passes (bible: max 2 edit passes, then a retry).

| Case | S1 | S2 | S3 | **Total** |
|---|---|---|---|---|
| **Best** (each passes first try, no fixes) | 1 × 2 = 2 | 1 × 2 = 2 | 1 × 2 = 2 | **6 credits** |
| **Worst, tries only** (3 tries each) | 3 × 2 = 6 | 6 | 6 | **18 credits** |
| **Worst, incl. face-rule fixes** (S1: 3 tries × [1 generation + 2 edit passes]) | 9 × 2 = 18 | 6 | 6 | **30 credits** |

## Cap

- Episode 01 cap: **800 credits**; spent so far: **0** (`episode.py credits` → `spent 0 / cap 800`).
- After this job: **794 left (best)** · **770 left (worst)**.
- `episode.py credits 01-porsche-vw --check 30` → `ok: spent 0 + estimate 30.0 = 30.0 / cap 800`.
- Thumbnails come out of the episode cap, which the bible arithmetic did not plan for (§13). Worst case uses 3.75% of the cap.

## When approved to generate

One batch of 3 (`generate_image_batch`, `folder_id` from `ops/higgsfield.json`), re-quote before submitting, log each row in `generation-log.csv` and `ops/credit-log.csv`, save with `fetch_media.py` to `13-package/thumbnail-base/S1.png`, `S2.png`, `S3.png`, and check each frame for generated text, logos, realistic faces and style drift before handing it over.
