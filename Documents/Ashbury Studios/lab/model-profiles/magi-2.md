# Model profile: MAGI-2 (Sand.ai, on Higgsfield)

Built for the `01-desert-short` gate after Robert moved the target model off Seedance 2.5/480p. First checked 2026-11-29, from Higgsfield's own changelog and pricing pages (Tier 1). **Updated 2026-12-03: cost and aspect ratio below are now confirmed** from a dedicated Higgsfield blog post not seen on the first pass — see "Credit cost" and "Lengths, frame rate, aspect ratio".

**It exists, under that name.** Higgsfield's changelog: "Sand.ai's new video model is now on Higgsfield with exclusive first access" — "Video → MAGI-2 → Generate." ([higgsfield.ai/creator-hub/changelog](https://higgsfield.ai/creator-hub/changelog), Nov 24, 2026 entry, re-checked 2026-12-03). This is Sand.ai's open-source MAGI-2-preview model (released 2026-08-05, Apache 2.0, 114B total/~28B-active MoE per Sand.ai/Hugging Face), now hosted inside Higgsfield.

## Credit cost — **confirmed: 2.5 credits/second on the web app**

Higgsfield's own blog states it plainly: "Web generation uses 2.5 credits per second" ([higgsfield.ai/blog/best-ways-to-access-magi-2](https://higgsfield.ai/blog/best-ways-to-access-magi-2), published/modified 2026-11-25, "Pricing checked on November 25, 2026" — re-checked by us 2026-12-03). This is a named exception to the general per-generation billing described on `pricing.md` (which still has no MAGI-2 row) — the blog is the only place this model's rate is published, but it is Higgsfield's own domain and explicit, so this moves from unverified to **reported, Tier 1**.

The same page gives the API rate as $0.08/second (both via Higgsfield's API and Sand.ai's own API directly) — a separate, cheaper path if we ever generate outside the web app.

| Length | Resolution | Cost (web app) | Cost (API) | Status |
|---|---|---|---|---|
| 4 s | 1080p | 10 credits | $0.32 | confirmed, Tier 1 |
| 30 s | 1080p | 75 credits | $2.40 | confirmed, Tier 1 |

**Still open:** whether the in-app Generate button matches this blog figure exactly (the blog could lag a quiet price change) — 07 should still glance at the on-screen credit count before the first spend, but this is now a sanity check, not a blind unknown.

## Image-to-video, references, and keyframes

- **Start image: yes.** The changelog lists "optional start and end frames" as part of its reference set.
- **Last/end frame: yes — confirmed, not a Seedance-style workaround.** "plus optional start and end frames" is explicit in the changelog, both optional. This answers 05's shot-4 haze-clearing question directly: MAGI-2 supports a locked first *and* last frame as a native option, not inferred from reference-image tricks.
- **References: up to 10 images, 5 videos, 5 audio clips per generation.** ([changelog](https://higgsfield.ai/creator-hub/changelog), checked 2026-11-29)

## Lengths, frame rate, aspect ratio

- **Length:** 4–30 seconds, in-generation (matches our 20–30 s short format without extension).
- **Resolution/fps:** 1080p at 25 fps, confirmed on both the changelog and the blog — no 480p/720p/4K tier exists for this model.
- **Aspect ratio: confirmed, 9:16 is included.** The blog names all six: "16:9, 21:9, 4:3, 1:1, 3:4, or 9:16" ([higgsfield.ai/blog/best-ways-to-access-magi-2](https://higgsfield.ai/blog/best-ways-to-access-magi-2), checked 2026-12-03). R-006 (native 9:16, no widescreen crop) is now confirmed, not open.

## Audio

Generated with the video: "lip-synced dialogue, sound effects, ambience, and music"; Sound can be turned off for a silent clip. (changelog)

## Strengths / weaknesses / prompt dialect

**Not published anywhere found.** No Higgsfield or Sand.ai page states performance on slow camera moves, locked-off shots, atmospheric haze, or fine stone/sand texture — mark all of that **unverified** until we test it. The one documented prompt guidance: describe framing, camera moves, timing and cuts directly in the prompt, and "keep each clip to one or two actions and a single camera move" for consistent results. No negative-prompt field or dialect structure is documented (unlike Seedance's INTENT/REFERENCES/... pattern) — **unverified** whether the same structured-prompt approach transfers.

## Discard / failure rule

**Still unverified for MAGI-2 and for video generally.** Not mentioned in the changelog entry, and no separate MAGI-2 pricing/help page was found to check against the general Higgsfield failed-generation rule (documented elsewhere as "usually refunded automatically, specific models might not" — whether MAGI-2 is one of the exceptions is unknown).

**Adjacent evidence only (L-004, 2026-11-30, tested by us):** 07 observed one failed generation on **Nano Banana Pro at 4K** — an image model, blocked by the content filter — charged then refunded 4 credits in this account's own transaction history, with an identical resend succeeding. This is the first hard evidence that this account's refund rule fires at all, in practice, for at least one failure mode on at least one model. **It does not settle the MAGI-2 case:** different model, image not video, and a content-filter block rather than a timeout, malformed request, or a job that returns a bad clip. Keep budgeting MAGI-2 generations as charged-and-lost on failure until a MAGI-2 (or other video-model) failure is directly observed in the transaction history. That observation — not this one — is what would move this row off "unverified."

## What changed from the brief's assumption

Robert's "2.5 credits a second" is now confirmed by Higgsfield's own blog (2026-12-03 re-check) — both open gates (cost, 9:16) are closed. The model does what the brief needs on paper (start+end frame, stills-first workflow, 1080p native, 20–30 s native length) and the price is cheap relative to Seedance 2.5 at the same length. Remaining unknowns are about quality on our footage (haze, slow moves, texture) and the failure/refund rule for this model specifically — both need a real test, not another search. See `lab/proposals/magi-2-shot4-test/proposal.md`.
