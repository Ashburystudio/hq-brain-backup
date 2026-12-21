# Workflow: film (spec, client, or original)

This is the master film workflow. Client films and originals use it with the changes listed in `client-film.md` and `original-film.md`. The Critic (18, `creative-critique` + `reality-check`) reviews every film at K1 story & Gate R1 logic/AI-trap audit (after S4, before `blender-previs` / style frames), K2 stills + Gate R2a (after S5, with G2), K3 takes + Gate R2b motion/lighting scan (after S6) and K4 cut + Gate R2c cut-pair continuity scan (after S9, before S10); 13 still runs the final QA. Review files go in `critic/`.

Every film starts from an `order` in `inbox/` (from the Business team). 15 Studio Director runs `python ops/new_film.py <slug> --type spec --category watch --order inbox/<order-file>`, which creates `films/NN-slug/` and copies the order into its `brief.md`.

| # | Stage | Owner | Input | Output (in the film folder) | Done when |
|---|---|---|---|---|---|
| S0 | Order → brief | 15 Studio Director | `order` message from Business | `brief.md` | Object, category, purpose, length, ratios, deadline filled; anything missing asked back as a `request` |
| S0b | Production plan | 15 Studio Director | brief, `taste/` | `plan.md`: approach, examples drawn on, schedule, **Robert check** (predicted corrections and fixes) | Taste profile read; library examples named |
| S1 | Research | 05 Scriptwriter (research-and-sources skill) | `brief.md` | `research/research-v1.md` | Category codes, 3–5 reference films, what to avoid, sources |
| S2 | Treatment | 05 Scriptwriter + 06 Creative Producer | brief, research | `script/treatment-v1.md` | One page; passes brand_check |
| S2b | Cost estimate | 15 Studio Director (generation-runs skill) | treatment, past take logs | Section in G1 packet | Credit estimate + proposed cap |
| **G1** | **Concept** | 15 → Robert | `packets/G1.md` | `G1 APPROVED` + cap | |
| S3 | Script | 05 Scriptwriter | treatment | `script/script-v1.md` | Every line timed; title card and captions follow brief §5 |
| S4 | Shot design | 06 Creative Producer | script | `shots/shot-list-v1.csv`, `shots/lighting-plan-v1.md` | One light per shot, ratios composed, motifs placed |
| S4b | 3D Pre-vis | 06 Creative Producer (`blender-previs`) | shot list + K1 logic flags | `films/<film>/shots/previs/` (`outline`/`clay`/`depth`/`keyframes`, `contact_sheet.png`) | Contact sheet visually verified; zero AI credits spent |
| S5 | Style frames | 07 Generation Artist | shot list + `shots/previs/` anchors | 2–4 stills in `shots/style-frames/`, rows in `takes/take-log.csv` | Within 15% of the G1 cap for this stage |
| **G2** | **Shots** | 15 → Robert | `packets/G2.md` | `G2 APPROVED` | |
| S6 | Generation | 07 Generation Artist | approved shot list + frames | Takes in `takes/`, logged | Selects marked for every shot; cap respected |
| S7 | Sound | 08 Sound Designer | script, selects | `sound/sound-plan-v1.md`, `sound/stems/` | Brand tone only at logo/title/end; cuts land on sound |
| S8 | Edit plan + rough | 09 Editor & Finisher | selects, sound | `edit/edit-plan-v1.md`, `exports/rough-*.mp4` | Rough per ratio; timing per brief |
| S9 | Finish | Robert in DaVinci Resolve at autonomy levels 0–1; 09 at level 2+ | rough, finish sheet | `exports/final-*.mov/mp4` | export_check.py passes; Robert's finish changes logged as corrections |
| S10 | QA | 13 QA & Rights Auditor | finals + all docs | `qa/qa-report-v1.md` | Score ≥ 85, no hard fails |
| **G3** | **Final** | 15 → Robert | `packets/G3.md` | `G3 APPROVED` | |
| S11 | Release package | 10 Social Producer (captions, covers, versions); 15 sends it | finals | `release/post.md` or delivery notes + a `release` message in `outbox/` (with the full Windows paths of the finals) | brand_check passes |
| G4 | Release | Business team (00 → Robert) | the `release` message | Robert posts or sends | |
| S12 | Close-out | 15 Studio Director | take log, Robert's hours | `costs` message in `outbox/` | Credits by type, other costs, hours, finished seconds |
| S12b | **Debrief** | 15 Studio Director | `taste/corrections.csv` for this job | Proposed rule changes, library additions, autonomy numbers (taste-loop skill §4) | Rule changes in the next packet; numbers in `autonomy.md` |
| S13 | Review (day 7) | Business team (12) | platform numbers | Weekly report; anything for the Studio comes back as a `request` | |

## Every change Robert makes is logged
At every gate and after his finish session, 15 logs each change in `taste/corrections.csv` with his reason. That log is how the studio learns (taste-loop skill). Which gates Robert sees depends on the autonomy level; client films always get his G3.

## Loops and limits
- A stage may go back once without asking Robert (for example QA sends a shot back to S6). A second return on the same item goes to Robert in the next packet.
- No stage starts before its input exists. If it's missing, the bot says so in its handoff instead of guessing.
- If the credit total reaches 80% of the cap, the Generation Artist reports it. At 100% it stops.

## Rough timing for a 30-second spec film (planning only)
S0–S2: 1 day · G1 · S3–S5: 1–2 days · G2 · S6–S8: 2–3 days · S9: Robert, 1 session · S10–G3: 1 day. 15 replaces these guesses with real averages after three films.
