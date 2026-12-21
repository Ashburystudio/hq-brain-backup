# Proposal: magi-2-shot4-test

Date: re-created 2026-12-14 · Ledger: L-003 · Fit: default look · Status: proposed

**Header note (2026-12-14):** the proposal file cited by the 2026-49 brief and the 2026-12-03 log line was found missing on disk today (not in `lab/proposals/`, not in `_trash/`). Re-created below from L-003's verdict text and `lab/model-profiles/magi-2.md`; the test shape (25 credits, one 10 s clip, 07 runs it, Robert approves the cap) is as stated on 2026-12-03. No other file was touched.

## Problem
Shot 4 of `01-desert-short` is specified for MAGI-2 at 1080p/9:16 with a locked first and last frame. The two gating facts (2.5 credits/second web app, 9:16 among six ratios) are confirmed from Higgsfield's own blog — but MAGI-2's quality on our footage (atmospheric haze, slow camera moves, fine stone/sand texture) is documented nowhere, and its video failure/refund behavior is unverified (L-004 proves the refund rule only for one image model/failure mode). A 20–30 s film at stake over an unverified model.

## What would change
Nothing yet — this is the cheapest test that converts "works on paper" into "works on our shot": generate shot 4's setup as a single 10 s MAGI-2 clip and score it against the shot card before any film-scale spend.

## Patch
None until the test passes. On a pass, 15 updates shot 4's card/plan per the film's normal flow (16 edits nothing outside `lab/`); `lab/model-profiles/magi-2.md` gains a "tested by us" line and L-003 moves to testing/adopted.

## Test
Cheapest test: one 10 s 1080p MAGI-2 generation of shot 4's setup (start frame + end frame attached, prompt per the shot card, one camera move, audio off) · Success = the clip clears the shot card's three checks (haze reads correctly, walker holds shape across the move, no model artifacts on stone/sand) with no more than 2 total generations · Cost estimate: 25 credits (10 s × 2.5 cr/s; a second generation brings 50 — cap at 50 to cover one retry) · Runs it: 07 (reads the on-screen credit count first as the sanity check) · Robert's time: ~5 minutes to watch the clip and call it.

## Evidence
- 2.5 credits/second web app, 9:16 confirmed: [higgsfield.ai/blog/best-ways-to-access-magi-2](https://higgsfield.ai/blog/best-ways-to-access-magi-2), published/checked 2026-11-25, re-checked 2026-12-03 — reported, Tier 1.
- Start+end frames, 10 image/5 video/5 audio references, 4–30 s native, 1080p/25 fps, audio on/off: [higgsfield.ai/creator-hub/changelog](https://higgsfield.ai/creator-hub/changelog), Nov 24 entry — reported, Tier 1.
- Refund rule for video: unverified (L-004 is adjacent evidence only, image model/content-filter case) — budget generations as charged-and-lost on failure.

## Risks and rollback
Rights and terms: MAGI-2 is Sand.ai's Apache-2.0 open-weights model hosted by Higgsfield; Higgsfield's own terms govern generations (no red flag found on the pages read). Price and lock-in: 2.5 cr/s is Higgsfield-blog-published and could lag a quiet change — the on-screen count is checked first. Rollback: none needed — one test clip; if it fails the checks, shot 4 stays on its current path (or L-010's Happy Wan becomes the plan B; it has the same native start+end frames, 9:16 and 1080p).

## Result (fill in after the test)
_pending — 07 fills in the generation id, cost actually charged, any refund observed, and the three check outcomes; 16 records the verdict._
