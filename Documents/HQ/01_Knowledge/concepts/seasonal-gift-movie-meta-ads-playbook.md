# Seasonal Gift Movie & Meta Ads Playbook

- **Tags:** `#meta-ads` `#seasonal-spike` `#digital-product` `#funnel` `#automation`
- **Source:** `@joshiii999` `$494,420` Meta Ads Playbook (4 slides + thread, `2026-12-17`); his store `unser-weihnachtsfilm.de` (read `2026-12-23`)
- **Ventures:** `Business Team`, `Ashbury Studios`, `Content Factory`

## Core Insight
Personalized 60s animated gift movies ($49–$59) scale rapidly during seasonal panic-buy windows (Valentine's, Christmas, Mother's Day) when emotional "show, don't label" cartoon ads feed a free watermarked poster preview and automated `ffmpeg` fulfillment.

## Verified Product (his store, `2026-12-23`)
- **Made per order, not a face-swap of finished films:** 20-step quiz (how they met, how it began, what they laugh about) + optional photos -> free poster preview -> pay -> script + first images in ~1h -> customer approves -> film within 24h. Whether a fixed beat structure sits underneath is not stated.
- **Price:** 1:30 `€39.90` / 2:00 `€54.90` (most chosen) / 3:00 `€59.90`; extras: song `€23.90`, PDF book `€14.90`, read-aloud letter `€9.90`. Free fixes, then refund, for 14 days.

## Actionable Workflow / Rule
- **Campaign & Budget Guardrails:**
  1. `1 campaign/country, 1 adset/concept` (never drop new ads into running winners); never launch ad sets at night.
  2. Start €50–€100/day, judge Day 7 (`<= 12h` budget touches); scale exhausted winners `+40%`–`2x`, kill losers after 7d.
  3. Target broad country + language only (no interest stacks; test 45+ men panic-buyers); skip email-lead warmup campaigns.
  4. **Single-Agent Budget Ownership:** Only one agent/human touches ad spend (4 sessions scaling together caused 9x spend).
  5. **Own Tracking:** Judge ROAS on Stripe/own tracking (Meta undercounts ~35%).
  6. **Meta MCP Ban & Approval Table:** Never wire official Meta Ads MCP directly to live ad-account mutations; use an intermediate API connector + daily `Raise / Hold / Cut` human-approval tables (checking geo/country leaks).
  7. **ABO Concept Tests & LTV:CAC (Oren):** Test ABO concept sets (~\$50/day, 3–10 ads/set, lookalikes -> broad), target ~3:1 LTV:CAC, keep Meta MCP strictly read-only, and feed customer/checkout objections back into ad hooks and email flows.
- **Creative & Funnel Rules (Emotional Gifts):**
  - **Show, Don't Label:** Explanatory arrows crushed ROAS (`4.53` → `0.96`); **Cartoon (`4.62` ROAS) > Photoreal (`1.23`)**.
  - Wrap concepts in native phone lock-screen / Notes / input-field frames; test whole new ideas, swap scene ~Day 7 when CPA rises 2x, and translate headlines only (informal tone).
  - Funnel: `Ad → Quiz + 2–3 Photos → Free Watermarked Poster Preview → Stripe Express Checkout (Apple Pay/PayPal/Klarna)` → narration-only cartoon + automated `ffmpeg` assembly.
  - **AOV/LTV Bumps & Split-Test Stack:** Add zero-COGS digital bumps (`Priority 2-Hr Rush +$19`, `4K + Printable Poster Pack +$15`) for Feb 8–14 CPM resilience; split-test strictly in order: `Offer -> Headline -> Visuals -> Quiz/Checkout UX`.
  - **Pre-Launch QA & 3-Tier Fulfillment:** Run automated **10-viewport + checkout-click QA** before paid spend; split fulfillment into deterministic webhook/`ffmpeg` code + fresh per-order AI instances (zero context bloat) + human QA on anomalies only.
  - **4-Stage Campaign Arc:** Pace mid-Jan → Feb 14 as `Teaser -> Campaign -> Unveil -> Sustain` (soft teaser mid-Jan → core campaign late-Jan → Feb 8–14 panic-buy push → post-Feb-14 anniversary/Mother's Day sustain).
  - **Two-Tier Repeat-Occasion Capture:** Capture **email + next gift date** (Anniversary, Mother's Day, Father's Day, Birthday) inside the quiz/checkout so paid Valentine's buyers convert at zero CAC across future holidays.
  - **Daily Net Contribution Profit (`Sales ≠ Profit`):** Scale strictly off daily `Net Profit = Revenue - Ad Spend - AI Compute - Stripe Fees`, never top-line gross sales or platform ROAS alone.

## Connected Concepts
- `concepts/meta-ads-avatar-stacking-and-proof.md` — Emotional Gift vs. Functional DTC creative split.
- `concepts/ai-filmmaking-asset-first-pipeline.md` — Cartoon Keyframe-I2V vs. Photoreal Ref-to-Video split.
- `concepts/speed-and-focus-operating-system.md` — Dual-track seasonal spikes alongside MRR goals.
- `concepts/business-os-and-marketing-agent-fleet.md` — 3-tier fulfillment split, 10-viewport QA, and Meta MCP ban.
- `concepts/brand-world-and-ai-marketing-stack.md` — ABO concept tests, read-only MCP, objection-to-ad loop, and 4-stage campaign arcs.
