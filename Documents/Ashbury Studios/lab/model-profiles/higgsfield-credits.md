# Higgsfield credit costs

For 15's cost estimate on a 20–30 s cinematic short (hands-off job, Nov 2026). All figures from higgsfield.ai's own pages (official, Tier 1) unless marked unverified. Checked 2026-11-29.

## Per image

| Model | Cost | Resolution | Source | Checked |
|---|---|---|---|---|
| Soul 2.0 | 0.125 credits/try (≈$0.006) | 2K | [higgsfield.ai/blog/higgsfield-pricing-explained](https://higgsfield.ai/blog/higgsfield-pricing-explained) | 2026-11-29 (page dated 2026-10-24) |
| Nano Banana Pro | 2 credits | standard | same | same |
| Nano Banana Pro | 4 credits | 4K | same | same |
| Soul Cinema | **unverified** — only "free generations per plan" counts published (e.g. 3,000–5,000/mo on paid tiers), no standalone credit cost found | — | checked [pricing explainer](https://higgsfield.ai/blog/higgsfield-pricing-explained), [help center credits article](https://higgsfield.ai/creator-hub/help-center/credits/how-credits-work) | 2026-11-29 |
| GPT Image 2 | **unverified** — named on the Unlimited list, no per-image credit figure published | — | same two pages | 2026-11-29 |
| Seedream 5.0 | **unverified** — named on the Unlimited list, no per-image credit figure published | — | same two pages | 2026-11-29 |

Higgsfield's own line: "the exact cost is shown on the Generate button before you confirm" — the live in-app number is the only exact source for the three unverified rows.

## Per video clip — Seedance 2.5 (our primary)

| Length | Resolution | Cost | Source | Checked |
|---|---|---|---|---|
| 5 s | 720p | 35 credits | [higgsfield-pricing-explained](https://higgsfield.ai/blog/higgsfield-pricing-explained) (2026-10-24) | 2026-11-29 |
| 5 s | 1080p | 80 credits | same | same |
| 10 s | 480p | 30 credits | [seedance-2-5-pricing-2026](https://higgsfield.ai/blog/seedance-2-5-pricing-2026) (dateModified 2026-11-10) | 2026-11-29 |
| 10 s | 720p | 70 credits | same (consistent with 35/5s ×2) | same |
| 30 s | 720p | 210 credits | pricing-explained | 2026-11-29 |
| 10 s / 30 s | 1080p and up | **unverified** — not published for this length; the 2.5 post gives 1080p/4K exist but no credit figures | — | 2026-11-29 |

A 20–30 s short at 720p ≈ 2–3× the 10 s/720p cost (70 credits), roughly 140–210 credits for video alone, before images, retries, or a 1080p upres.

## Failed / rejected generations

**Usually not charged if the generation fails outright.** Higgsfield's help center: "Do I get my credits back if a generation fails? Usually yes: the refund is automatic and lands within a few minutes. Specific models might not refund credits for failed generations." ([how-credits-work](https://higgsfield.ai/creator-hub/help-center/credits/how-credits-work), 2026-11-29 checked, no page date given)

**A completed take you simply don't like IS charged** — no refund for disliking a finished result ([higgsfield-pricing-explained](https://higgsfield.ai/blog/higgsfield-pricing-explained): "If a generation finishes, the credits aren't returned, even if you don't like the result.")

**Observed, 2026-11-30 (L-004, tested by us, not a published source):** on `01-desert-short`'s C4 stage, 07 found a generation on **Nano Banana Pro at 4K** blocked by the content filter (error: "Something went wrong. Please try again, or change your input files or prompt." — no reason given), charged 4 credits, then refunded 4 credits in the account's own transaction history; an identical resend went through and succeeded. This is the first direct evidence the documented refund rule actually fires on this account, for this one failure mode (content-filter block) on this one model (an image model). It does not confirm the rule for MAGI-2, for any video model, or for other failure modes (timeout, malformed request, a returned bad clip) — those stay unverified; see `lab/model-profiles/magi-2.md`.

## Plan credits & top-ups (information only — nobody buys anything; Robert decides)

| Plan | Price/mo | Credits/mo |
|---|---|---|
| Free | $0 | 0 |
| Starter | $19 | 270 |
| Plus | $59 (first mo $40) | 1,200 |
| Ultra | from $129 | 3,000 / 6,000 / 9,000 tiers |
| Team (per seat) | $79 (promo $55) | 1,000 |
| Scale (per seat) | $215 (promo $120) | 2,500 |

Source: [higgsfield.ai/pricing](https://higgsfield.ai/pricing) via its own linked Markdown, dateModified **2026-11-30** — checked 2026-11-29. Monthly credits do not roll over (expire each billing cycle); annual billing is cheaper per month but no % stated.

**Top-up pack price: unverified.** Higgsfield's own help center says pack prices are "shown at checkout" only, not published on a static page ([how-credit-packs-work](https://higgsfield.ai/creator-hub/help-center/credits/how-credit-packs-work), checked 2026-11-29). Published pack **sizes**: fixed 100/200/500/1,000/2,000/4,000 credits, or adjustable 5,000–25,000 in 1,000 steps; top-up credits expire 90 days from purchase.

## Caveat

Third-party sites (Krea, imagine.art, intercom affiliate pages) gave conflicting numbers for several of the above — not used. Everything here is Higgsfield's own site. Live in-app cost shown on the Generate button is the final word for any model marked unverified.
