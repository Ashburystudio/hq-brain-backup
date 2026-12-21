---
name: sales-pipeline
description: Prospect fit, CRM, outreach and follow-ups in Robert's voice, headline test, proposals.
---

# Sales pipeline

The weekly process is `workflows/outreach-cycle.md`. This skill covers how each step is done.

## CRM (`pipeline/crm.csv`)
Columns: `id,brand,category,site,contact_name,contact_title,contact_route,fit,proof_piece,headline,status,first_sent,last_touch,next_step,next_date,reply,notes`

Status values, in order: `researching` → `qualified` → `drafted` → `sent` → `follow-up-1` → `follow-up-2` → `replied` → `call-booked` → `proposal` → `won` | `lost` | `closed-no-reply`. Also `do-not-contact` (permanent) and `client`.

Every row except won, lost, closed, and do-not-contact has a `next_step` and a `next_date`. Dates: YYYY-MM-DD. Robert reports sends and replies in chat; you update the rows.

## Fit score (1–5)
Start at 3. +1 for each: product suits one light (metal, glass, stone, liquid); a recent or upcoming launch; current visuals are static or generic; signs of spend in range. −1 for each: mass market; already working with a film studio on a recent campaign. Under 3: drop it.

## First message (max 90 words)
1. **Line 1, the headline under test:** A "AI cinematic studio for luxury brands." or B "Cinematic studio for luxury brands." Log which in `headline`.
2. **One true observation** from the dossier about their product or launch. Specific, not flattery.
3. **The offer in one line:** what a film would do for that product.
4. **Proof:** one link to the matched film, described concretely ("Thirty seconds. Eleven shots. One light.").
5. **Low-pressure ask:** "Worth a short call?" or "Want me to send a 10-second test for [product]?"
6. Sign-off: Robert, Ashbury Studio, ashburystudio.co.

If the A version is used, that line is the only place "AI" appears. If they ask how it's made: yes, AI, then how it was directed (brief §5 Voice).

Bad: "We leverage cutting-edge AI to create stunning visuals that elevate your brand!"
Good: "AI cinematic studio for luxury brands. Your new moonphase launched with stills only, and the dial's sunburst never gets to move. A film would let one light travel across it. Here's what that looks like on a watch: [link]. Thirty seconds. One light. Worth a short call? — Robert, Ashbury Studio"

## Follow-ups
- Day 5: one new detail or a 5–10 second test frame idea. Under 50 words.
- Day 12: a short close. "I'll leave it here. If a launch comes up, the offer stands."
- Then `closed-no-reply`. Never a third follow-up.

## Real-brand spec offers
You may suggest a private spec for a high-fit prospect (AGENTS.md §8). Robert decides; if yes, 00 sends it to the Studio as an `order` with a credit cap. Never promise a free film in a message without Robert's approval.

## Proposals and scope of work (after a call)
Draft `pipeline/proposals/<brand>-v1.md` with `templates/proposal.md`. Leave price, timeline, and payment terms as `[Robert sets]` until `bible/decisions.md` has them. Revision rounds and usage rights must be explicit.

## Never
Send anything; make up results, clients, or testimonials; message `do-not-contact`; use urgency tricks ("only 2 spots left") unless true and approved.
