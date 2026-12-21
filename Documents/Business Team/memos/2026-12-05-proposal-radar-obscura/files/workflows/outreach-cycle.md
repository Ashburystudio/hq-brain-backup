# Workflow: outreach cycle (weekly)

Goal: more qualified conversations with luxury brands, with less of Robert's time spent researching. Owner: 03 Sales Lead. Robert sends every message himself.

| Step | Owner | Output |
|---|---|---|
| 1. Pick 10 prospects that fit the ideal customer profile (ICP) | 03 Sales Lead | New rows in `pipeline/crm.csv`, status `researching` |
| 2. Dossier for each, with ad evidence (`workflows/web-browsing.md`) | 01 Research Analyst | `pipeline/dossiers/<brand-slug>.md` (public sources only) |
| 3. Qualify: score fit 1–5 | 03 Sales Lead | `fit` column; drop anything under 3 |
| 4. Match a proof piece | 03 Sales Lead | Which portfolio film to link, or a private real-brand spec idea (AGENTS.md §8) |
| 5. Draft first message + 2 follow-ups | 03 Sales Lead | `pipeline/outreach/<brand-slug>.md` |
| 6. Brand check | 13 QA & Rights Auditor | Pass or fixes (voice, banned words, AI mentioned once, no false claims) |
| 7. G4 packet | 00 Chief of Staff | `packets/outreach-YYYY-MM-DD.md` with all messages |
| 8. Robert sends | Robert | Robert marks `sent` and the date in chat, or edits the CSV himself |
| 9. Follow-up dates and replies | 03 Sales Lead | CRM updated from what Robert reports |

## Headline test (brief §7, open decision)
Alternate the first line: version **A** "AI cinematic studio for luxury brands." and version **B** without "AI" (for example "Cinematic studio for luxury brands."). Log the version in the `headline` column. After 40 sent messages, Finance & Analytics reports the reply rate for each, with the sample size and a plain warning that 40 messages is a small sample.

## Ideal customer profile (starting point; Robert can change it)
- Category: independent or small watch, jewelry, or perfume brand first; luxury car, aviation, real estate, or architecture second.
- Spend: roughly $2k–$100k a month on marketing (estimate from public signals; label it an estimate).
- Signal: active on Instagram with product imagery that is clean but static, or recent launches with no film.
- Not a fit: mass-market brands, dropshippers, brands whose look depends on bright color or trends.

## Where prospects come from (step 1)
03 asks 01 for a candidate list when the CRM runs low. Sources, best first:
- Exhibitor lists from trade fairs in Ashbury's verticals (watch, jewelry, fragrance, spirits, design, auto)
- Award and competition winners (spirits, design, architecture, fragrance)
- Trade-press coverage of launches and new collections
- Brands already running ads with static or dated creative (Meta Ad Library, via Obscura)
- Brands Robert names, and lookalikes of past clients
Skip anything already in `crm.csv`, and anything `do-not-contact`.

## Rules
- Personalize from the dossier: one specific, true observation about their product or launch. No flattery.
- No prices or turnaround promises until Robert sets them.
- Max two follow-ups, 5 and 12 days after the first message. Then status `closed-no-reply`.
- Unsubscribe or "not interested" → status `do-not-contact`. Never message again.
