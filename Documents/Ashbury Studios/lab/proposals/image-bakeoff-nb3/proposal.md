# Proposal: image-bakeoff-nb3

Date: 2026-12-14 · Ledger: L-007 (Nano Banana 3), L-008 (FLUX 3.1 Image) · Fit: default look · Status: proposed

## Problem
Two new image models landed on our stack's platform this month (Nano Banana 3, Dec 8; FLUX 3.1 Image, Dec 3 — FLUX 3.1 advertises multi-image references "to keep people and products consistent", our exact need), while our stills default is Nano Banana Pro at a known 2 credits/standard image. Every still we generate from here costs the same either way — but if NB3 or FLUX 3.1 holds product geometry, label text and material realism better, every future product pass gets cheaper in rounds and Robert's minutes. Nothing published measures that; only a same-prompt blind test does.

## What would change
Nothing until the test passes. On a pass, 16 updates `lab/stack.md` and the model profiles (own files), and 15 can carry a default-model line into the image skills after Robert confirms.

## Patch
File: `lab/stack.md` (16's own file — applied by 16 after the test, not before)
Old: `Images: Soul 2.0, Soul Cinema, GPT Image 2, Seedream 5.0, Nano Banana Pro.`
New: `Images: Soul 2.0, Soul Cinema, GPT Image 2, Seedream 5.0, Nano Banana 3 (product-stills default, per 2026-12 bake-off), Nano Banana Pro (retained).`
(contingent — only if NB3 wins; the analogous line applies if FLUX 3.1 Image wins)

## Test
Cheapest test: one Ashbury on-tone product still task (a watch on stone, per the taste defaults — single motivated light, no sleek AI look), same prompt and same reference still for three models: Nano Banana Pro (control), Nano Banana 3, FLUX 3.1 Image (Quality mode). Two images per model, 6 generations total. 15 picks the winner blind on three criteria: product geometry/label fidelity, material realism, on-tone grain.
Success = at least one challenger beats Pro on the blind pick with no disqualifying artifact (wrong text, warped geometry) — then it becomes the stills default and the winner's spot-edit tools (FLUX's Mask/Change/Move) get a follow-on look.
Cost estimate: Pro side 4 credits (2 × 2, known); NB3 and FLUX 3.1 per-image costs are **unverified** — worst case at 4K-Pro-like 4 credits each = 24, one retry each on failures ≈ 48. **Cap: 50 credits.** 07 reads the Generate button's live count before the first generation and stops if any single image would exceed 8 credits (then 16 re-sizes the grid).
Runs it: 07 · Robert's time: ~5 minutes for the blind pick.

## Evidence
- NB3 specs (1K–8K, Thinking, search refs, formats, 10 ratios): [higgsfield.ai/creator-hub/changelog](https://higgsfield.ai/creator-hub/changelog), Dec 8 entry, checked 2026-12-14 — reported, Tier 1.
- FLUX 3.1 Image specs (area edits, multi-image references for people/product consistency, ~3 s at 1K): same changelog, Dec 3 entry, checked 2026-12-14 — reported, Tier 1.
- NB Pro cost 2 cr standard / 4 cr 4K: [higgsfield-pricing-explained](https://higgsfield.ai/blog/higgsfield-pricing-explained), checked 2026-11-29 — reported, Tier 1.
- NB3 and FLUX 3.1 credit costs: not published anywhere found — unverified, in-app check first.

## Risks and rollback
Rights and terms: same platform and account as current stills; no new terms accepted (NB3's reference-*search* features stay OFF for the test — they pull external images, which is a rights trap for product work). Price and lock-in: none — per-generation credits on the existing plan; if the challenger wins only at settings that cost meaningfully more per image, the verdict records cost-per-usable-image, not just quality. Rollback: none needed — six test images; the stack line reverts by one edit if quality regresses in production.

## Result (fill in after the test)
_pending — 07 fills in the per-image costs actually shown, generation ids, failures/refunds; 15 records the blind pick; 16 records the verdict and updates `lab/stack.md`._
