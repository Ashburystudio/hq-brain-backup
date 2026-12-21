# ElevenLabs credit costs — sound effects

For 15's `01-desert-short` ("The Seam") SFX allowance. All figures from elevenlabs.io's own pages (official, Tier 1) unless marked unverified. Checked 2026-11-29.

## Per generation

| Mode | Cost | Notes | Source | Checked |
|---|---|---|---|---|
| Default (AI picks duration) | **200 credits/generation** | — | [elevenlabs.io/pricing FAQ](https://elevenlabs.io/pricing) | 2026-11-29 |
| Manual duration | **40 credits/second** | duration range 0.1–30 s per generation; 30 s is the per-clip cap (a "seamless looping" option exists for longer, mechanism not documented) | [pricing FAQ](https://elevenlabs.io/pricing) + [docs/capabilities/sound-effects](https://elevenlabs.io/docs/capabilities/sound-effects) (two independent official pages agree on 40/s) | 2026-11-29 |

The help-center article ([how-much-does-it-cost…](https://elevenlabs.io/docs/help-center/product/content-production/sound-effects/how-much-does-it-cost-to-generate-sound-effects), 2026-11-29) gives no numbers and just points to these two pages — an older "100 credits / 11 per second" figure found in search results does not appear on either live official page, so treat it as stale and ignore it. The cost is **not** affected by prompt text length.

## Format / quality tier

**Unverified.** No official page states whether MP3 vs WAV output, or model choice (`eleven_text_to_sound_v2`, deprecated 2027-03-01, vs the current `eleven_text_to_sound_v3`), changes the credit cost. The pricing pages give one flat rate regardless of format.

## Discard / failure rule

**Unverified — no SFX-specific policy found.** Nothing on ElevenLabs' pricing, capabilities, or help-center pages says whether a failed (errored) sound-effect generation is refunded, or whether a successful generation you simply don't use (discarded) is charged. The only adjacent official statement found concerns Text-to-Speech, not Sound Effects, so it doesn't carry over. **Assume every generation that completes is charged**, whether or not you keep it — that's consistent with how the per-generation rate is described, and this is the safer assumption for a cap.

## Plan credits & top-ups (information only — nobody buys anything; Robert decides)

| Plan | Price/mo | Credits/mo |
|---|---|---|
| Free | $0 | 10,000 |
| Starter | $6 (promo $1 first mo, active to 2026-12-01) | 30,000 |
| Creator | $22 (promo $11 first mo) | 121,000 |
| Pro | $99 | 600,000 |
| Scale | $299 | 1,800,000 |
| Business | $990 | 6,000,000 |

Source: [elevenlabs.io/pricing](https://elevenlabs.io/pricing), checked 2026-11-29 (page is running a Black Friday promo through 2026-12-01; the prices above are the regular, non-promo monthly prices). Unused credits roll over up to 2 months, capped at 2× quota (balance capped at 3× total); doesn't apply to Free; rollover ends on downgrade or cancel.

**Top-up (pay-as-you-go):** minimum purchase **$5 USD**; no flat credits-per-dollar rate is published — ElevenLabs stores the PAYG balance as a dollar amount at "each plan's own credit-to-dollar rate" (not stated as a number). Auto Top-Up default $20, triggers below a $10 balance. PAYG credits expire 12 months after purchase. Source: [docs/administration/pay-as-you-go](https://elevenlabs.io/docs/overview/administration/pay-as-you-go), checked 2026-11-29.

## Estimate for "The Seam" (6 effects × 6–10 variations = 36–60 generations)

Two bounds, both built from the verified per-generation rate above — the only unverified input is which duration mode the sound-design skill's run actually uses:

- **If left on default/AI-picked duration** (200 credits/gen): **7,200–12,000 credits** for 36–60 generations.
- **If duration is set manually to ~4 s per cue** (the sound-design skill's own worked example — "The Light": 4 s, instant attack, 3 s tail — is an Ashbury pattern, not an ElevenLabs figure): 40 cr/s × 4 s = 160 credits/gen → **5,760–9,600 credits**.

Real cost will likely fall between these two bounds since cue lengths vary (wind/cloth/pour are probably 2–6 s; footfalls shorter). No single verified number exists without knowing the actual duration setting per cue.

## Caveat

Third-party blogs (magichour, eesel, bigvu, dev.to) gave different plan prices and a conflicting "100 credits / 11 per second" SFX rate — not used; both live official pages (pricing FAQ, capabilities docs) independently agree on 200/generation and 40/second, so that pair is the verified rate.
