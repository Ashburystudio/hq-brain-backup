# G1 — hands-off cinematic short: "desert-short" (working slug)

Date: 2026-11-29 · Lead: 15 Studio Director · Account: Robert's personal · Type: cinematic short (20–30 s), own project
Mode: **hands-off** (taste-loop §9) — his request is G1; 18 Critic stands in for G2, 18 K4 + 13 QA stand in for G3. Nothing is posted; Robert posts.

## Decision: settled 2026-11-29 — no extra credits needed
Robert: **"run it at 480p to optimize credits and use less. keep the credit cap 300."** So the cap stays **300**, every Seedance 2.5 generation is **480p**, and the question of a raise is closed. At 480p the whole piece commits about **171 credits worst case (57% of the cap)**, with roughly 125 left for retakes — see `films/01-desert-short/plan.md`.

**One conflict named, not absorbed (AGENTS.md §2):** 480p runs against R-008, the rule he confirmed earlier today — high fidelity with gritty film grain, never the smooth AI look. His instruction wins and the job runs at 480p. Mitigations are in the plan: the turn is built from shape and contrast rather than texture, the hero keyframe stays at 4K, grain and halation go on at full size after the upscale to 1080×1920. If he reacts to softness at delivery, re-running the five locked selects at 720p costs 175 and still fits the 300 cap — which is exactly what the cheap 480p pass buys.

The options below are kept as the record of what was estimated before he decided.

### What was offered (superseded)

## His request (= G1)
> "Hands-off job. Make a 20–30 s cinematic short for my personal account: Inspired by the upcoming Dune 3 movie. Cap: 300 Higgsfield credits. Run it per taste-loop §9 and give me the task card for the first bot. If you need additional credits, estimate how much total you'd need and ask first."

Logged in `ideas/inbox.md` 2026-11-29. 05 writes the pitch card and the board row (`approved`, his words quoted).

## Scope
| | |
|---|---|
| Format | Cinematic short, world piece or sensory piece (05 picks; `cinematic-shorts` Part 1) |
| Length | 20–30 s, 9:16 composed for itself (R-006) |
| Shots | 5 (Option A) or 6 (Option B), ≤ 8 either way |
| Characters | At most one figure, no dialogue, no face-consistency chain |
| Models | Seedance 2.5 image-to-video; Soul 2.0 for keyframes, Nano Banana Pro 4K for the hero frame |
| Chain | C1 (05) → K1 (18) → C1b brief (15) → C4 keyframes (07) → K2 (18, = G2) → C5 motion (07) → C6 sound (08) → C7 FFmpeg finish (09) → K4 (18) → C8 QA (13) → G3 packet (15) |

## Rights: my call, say the word and I change it (AGENTS.md §3, `quality-and-rights`)
"Inspired by Dune 3" is the starting point, not the content. A homage to its register — desert scale, monolithic architecture, a small figure against a vast world — is ours to make. Lifting from the film is not, and 13 QA treats "lifting from a movie, show or game" as a hard block, which in a hands-off job means HOLD instead of a delivery.

So the piece is briefed as an **original desert world**: no Dune names, places, houses or terms, no sandworm or ornithopter design, no character likeness or costume copy, no shot recreated from the films or trailers, no Zimmer-style cue, and no public caption tying it to Dune. The 300-credit cap buys a piece that stands on its own; it does not buy a Dune clip.

If you want it closer to the film than that — named elements, a recreated shot — tell me and I'll put it to you as a rights question before anything is generated, rather than deciding it myself.

## Cost estimate
Figures from 16 Technique Scout, `lab/model-profiles/higgsfield-credits.md`, Higgsfield's own pages, checked 2026-11-29. Seedance 2.5 720p works out at **7 credits per generated second**; 1080p at **16**. A take that finishes and you dislike is charged; only outright failures refund.

| | Option A (your cap) | Option B (recommended) | Option C (all 1080p) |
|---|---|---|---|
| Shots | 5 × 5 s, 720p | 6 × 5 s: 1 at 1080p, 5 at 720p | 6 × 5 s, all 1080p |
| First takes | 175 | 255 | 480 |
| Retake margin | ~3 clips (105) | ~1.6 takes/shot (165) | ~1.6 takes/shot (300) |
| Keyframes (Soul 2.0 at 0.125/image + 4 hero frames on Nano Banana Pro 4K) | 20 | 30 | 30 |
| **Total** | **300** | **450** | **810** |
| Finished length | ~23 s | ~26 s | ~26 s |
| Risk | Two shots missing on the first take eats the whole margin → HOLD | Comfortable; one shot can go three rounds | None on credits |

**Why B.** This is the Studio's first real generation job, so there is no take log yet: I have no measured first-take hit rate to budget against. Option A assumes Seedance lands almost every shot first time, with nothing left for a reshoot. Option B buys the margin that keeps a hands-off job from stopping at a HOLD, and puts the one shot you'll look at hardest at full resolution — R-008 (high fidelity, gritty grain, never the smooth AI look) is the rule most at risk at 720p.

**The money.** Higgsfield's top-up pack price is only shown at checkout, so I can't quote it: 16 verified the pack sizes (100–4,000 credits, expiring after 90 days) but not the price. Published plans: Starter $19/270 credits a month, Plus $59/1,200, Ultra from $129/3,000. Any purchase is yours — the Studio never buys (AGENTS.md §3).

## Robert check (predictions, before the work starts)
| # | What I expect you to change | Rule / evidence | What I did about it up front |
|---|---|---|---|
| 1 | Softness — "it looks like AI" | R-008, L-011, L-012 | Hero shot at 1080p in Option B; grain and halation written into the finish sheet, not left to the model |
| 2 | Too close, too small a world | "Scale: a small subject against a vast world" (L-006, L-009, L-014); ultra-wide lenses (L-001) | 05 is briefed to scale: one figure, vast world, ultra-wide; no mid-shot drama |
| 3 | The orange-trailer grade | "Palette: monochrome or two colours" (L-002, L-017), R-005 | Two colours only: sand-neutral plus one cool accent; blacks at ground, shadows cool green |
| 4 | Too many cuts, too fast | R-003, R-004 | 5–6 shots across ~25 s, straight cuts on sound, one beat of complete stillness before the last cut |
| 5 | It reads as a Dune knock-off | AGENTS.md §3; 13's hard block on lifting from a film | Original world, one new fact, mystery over explanation; rights line above |

Logged as `type=prediction` rows in `taste/corrections.csv`.

## Status (2026-11-29, end of session)
- **C1 done.** 05 wrote I-001 "The Seam" (`ideas/pitches/I-001.md`): a lone walker follows a hair-thin line of pale light standing in a hazy sky, until the haze thins and the sky around it turns out to be a stone wall. Scale reveal, 5 shots, 24 s, one figure, no dialogue. Scored 24/30; it hinges on shot 4 reading as masonry. 0 credits spent.
- **C1b done.** Film folder `films/01-desert-short/`, brief filled (cap 300, 480p, Seedance 2.5 + Soul 2.0 + Nano Banana Pro), `plan.md` written, his two notes in `robert-notes.md`.
- **Rights finding.** Four of his approved library references are film-derived or likeness-close (L-002, L-008, L-009, L-018). They stay as taste evidence but never go into a generator; the rule is now at the top of `taste/library/index.md` and in the brief.
- **Next:** C2 package with 05, then K1 with 18 — both before any image credits.
- **Nothing waiting on Robert.**
