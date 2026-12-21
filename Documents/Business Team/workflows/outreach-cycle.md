# Workflow: outreach cycle (weekly)

Goal: more qualified conversations with luxury brands, with less of Robert's time spent researching. Owner: 03 Sales Lead. Robert sends every message himself.

| Step | Owner | Output |
|---|---|---|
| 1. Pick 25–30 prospects that fit the ideal customer profile (ICP — direct brands + complementary partner track) | 03 Sales Lead | New rows in `pipeline/crm.csv`, status `researching` |
| 2. Dossier for each, with ad evidence (`workflows/web-browsing.md`) | 01 Research Analyst | `pipeline/dossiers/<brand-slug>.md` (public sources only) |
| 3. Qualify: score fit 1–5 + BANT signals + disqualifier check | 03 Sales Lead | `fit` column; drop under 3, corporate subsidiaries, or heavy compliance (CMMC/SOC 2) |
| 4. Match a proof piece | 03 Sales Lead | Portfolio film (fictional concept brand), Permission-First test offer, optional Permission-First Drive-vs-Live-Ads unused-winner audit, brief Loom audit outline (Meta Ad Library), IG Close Friends single-prospect pitch, or templated per-lead `noindex` VSL + inline booking page (`/[slug]` with real 90s `P-004`-safe Loom + `/preview` QA link; never fake Looms or scraped brand mockups) (strictly per AGENTS.md §3 IP firewall) |
| 5. Draft first message + 2 follow-ups | 03 Sales Lead | `pipeline/outreach/<brand-slug>.md` (frame offer around a **Level-3 Outcome**: `Result + Timeframe + Method`, zero ROAS guarantees; optional `"Bad, but Good"` Damaging Admission framing) |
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
- Not a fit: mass-market brands, dropshippers. A brand's look is never a reason to skip it: Ashbury makes any style.

## Where prospects come from (step 1)
03 asks 01 for a candidate list when the CRM runs low. Sources, best first:
- **Warm-50 Network Audit (Priority #1 for fastest seed cash):** ~50 existing contacts, peers, and warm intros — lead with a 2-min `P-004`-safe Loom teardown of their live Meta Ad Library / funnel gaps + fictional luxury concept reel (never scraped brand photos)
- Exhibitor lists from trade fairs in Ashbury's verticals (watch, jewelry, fragrance, spirits, design, auto)
- Award and competition winners (spirits, design, architecture, fragrance)
- Trade-press coverage of launches and new collections
- Brands already running ads with static or dated creative (Meta Ad Library, via Obscura)
- Brands Robert names, and lookalikes of past clients
- Brands actively hiring creative/video/paid-social roles on LinkedIn/job boards (verified budget signal)
- Curated Watch & Jewelry Seed List (47 brands, 18 Priority A SoCal first) in `C:\Users\Bots\Documents\HQ\01_Knowledge\reference\ashbury_salvaged_assets.md` §5 — verify active ads in Meta Ad Library first; strictly Permission-First outreach only (`AGENTS.md` §3 IP firewall, zero scraped spec ads).
- Complementary Partner Track (3-Niche Referral Loop): non-competing Meta media buyers, Shopify CRO, and Klaviyo agencies serving the same buyer — candidate for a Hormozi "Peel-Off" front-end pilot arrangement (partner bundles/resells pilot keeping up to 100% above hard compute cost while Ashbury captures the recurring retainer; quote exact pricing only once Robert sets it in `bible/decisions.md`)
Skip anything already in `crm.csv`, and anything `do-not-contact`.

## Rules
- Personalize from the dossier: one specific, true observation about their product or launch. No flattery.
- No prices or turnaround promises until Robert sets them.
- Max two follow-ups, 5 and 12 days after the first message. Then status `closed-no-reply`.
- Unsubscribe or "not interested" → status `do-not-contact`. Never message again.

## Call & Follow-Through Discipline (Robert)
- **Show-Rate Confirmation & Reminders:** Use `"Your call is not booked—watch this video to confirm"` + a `<=10m` pre-call proof/VSL video, backed by `24h/6h/1h` email, `2h/15m` SMS, and a personal text/video touch.
- **Qualification & `<10 min` Diagnostic Call:** Pre-qualify calls on **BANT** (`Budget / Authority / Need / Timing`). Keep founder talk `<10 min`; ask the supply-vs.-demand test (*"If I gave you 100 new customers tomorrow, could you take them?"*) and the 3 Magic Questions (`bottleneck`, `perfect world`, `what's stopping us right now`).
- **Closing, BAMFAM & Paperwork:** Use `1`-call close `<$10K` vs. `2`-call close + **BAMFAM** (`$10K+`, never hang up Call 1 without Call 2 booked on calendar). Send 1 combined Proposal + Contract doc (tool costs, data ownership, termination notice, confidentiality), follow one consistent 4-stage script (`Intro -> Discovery -> Pitch -> Objections`), and audit recorded calls weekly with AI.
- **Onboarding & Timed Upsells:** Onboard closed pilots/clients on the same call to prevent ghosting, ask for an early referral micro-commitment, and time upsells at `24–48h` post-purchase, first quick win, halfway credit rollover, and completion.
- **Play-Alert Follow-Up & `10-No` Diagnostic Ledger:** Check `/[slug]` pages via `/preview` to avoid polluting play notifications; trigger personal follow-ups when a lead actively watches the VSL, and log the first **10 `"No's"`** in a diagnostic ledger to refine framing and hidden-cost objections while keeping the core offer standardized.
