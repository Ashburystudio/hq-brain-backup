# Workflow: short form (short dramas, 20–30 s shorts, series)

For Robert's own shorts and series on the personal account (the meme account stays outside this team, D-006). Ideas come from `ideas/board.md`, not an `order`. Defaults, exploring, who does which step and the bot-mode defaults for his skills: `creative-pipeline` skill. Same gates as films: G1, G2, G3 (levels in `taste/autonomy.md`). **These are the Studio's own projects: they end at G3.** 10 packages the release and Robert posts it himself; no `release` or `costs` message goes to Business unless he asks. The Critic (18, `creative-critique`) reviews at K1 to K4, and Robert can make any job hands-off (taste-loop §9).

Idea first: the film folder is made only after Robert approves the idea at G1: `python ops/new_film.py <slug> --type drama|short --idea <board-id> [--series <series-slug>]` (it checks the board). A series also gets `series/<series-slug>/` (`bible.md`, `cast.md`, `locations.md`), filled by 05 with the first episode. Robert's interrupts and new ideas: taste-loop §8; notes for a job live in its `robert-notes.md`.

## A. Short drama episode (1–3 min)
| # | Stage | Owner | Output | Done when |
|---|---|---|---|---|
| D1 | Pitch | 05 (short-drama-idea-bank) | Pitch cards in `ideas/pitches/` and rows on `ideas/board.md`: three scored, one recommended, each with story outline, Look and sound line, explore flag, evidence from `results/lessons.md`, and 05's Robert check | One structure per idea; stress test passed if a series |
| **G1** | Idea and story | 15 → Robert | `packets/G1.md`: the chosen pitch card, cost estimate, proposed cap (taste-loop §8) | `G1 APPROVED` + cap, board status `approved`. Nothing below starts before it |
| D0 | Brief | 15 | Film folder from `new_film.py`; `brief.md` filled (format, aspect, platform, target model, cap); pitch card copied to `script/idea-card.md` | Model profile in `lab/model-profiles/` named |
| D2 | Story, cast, voices | 05 (short-drama-screenwriter Steps 1–3) | four parts, cast, voices, continuity in `script/` | |
| D3 | Looks and places | 06 (outfit-designer, location-prompter) | `cast.md`, `locations.md`, asset prompts | No two characters alike; every place anchored |
| D4 | Blueprints, scenes | 05 (Step 2B) | Scene Blueprints, dialogue | |
| D5 | Shot specs | 05 (Steps 5, 6, Shot Cards) | clip plan, `script/shot-specs.md` | Every beat has a Shot Card |
| **K1** | Story & logic check | 18 (`creative-critique`, `reality-check` Gate R1) | `critic/K1-r1.md` (`preflight-script`, flags shots for `blender-previs`) | PASS before any image credits |
| D5b | 3D Pre-vis | 06 (`blender-previs`) | `shots/previs/` (`outline`/`clay`/`depth`/Start+End `keyframes`, `contact_sheet.png`) | Visually verified for hero, motion, & K1-flagged shots |
| D6 | Reference stills | 07 (`image-prompter-2`) | faces, outfits, sheets, locations, keyframes in `shots/style-frames/` (anchored to `shots/previs/` when present) | Within 15% of the cap |
| **K2** | Stills & reality check | 18 (`creative-critique`, `reality-check` Gate R2a) | `critic/K2-r1.md` (`extract-stills` + `lighting-audit`) | PASS before video generation |
| **G2** | Shots | 15 → Robert | `packets/G2.md`: cast, places, specs, stills, cost, K1 and K2 reviews | `G2 APPROVED` (hands-off: K2 PASS) |
| D7 | Render and generate | 07 (video-prompter-2, generation-runs) | clip prompts for the target model, takes, log | A select for every clip |
| D8 | Select review | 06 with 05 | pass, retake or cut, against the Shot Cards | |
| **K3** | Takes & motion check | 18 (`creative-critique`, `reality-check` Gate R2b) | `critic/K3-r1.md` (`extract-video` + `lighting-audit`) | PASS before sound |
| D9 | Voices and sound | 08 | `sound/` from the cue sheets | Licenses logged |
| D10 | Edit plan, finish sheet | 09 | `edit/`, rough cut (hands-off: the FFmpeg finish), and `ops/frame_grab.py` frames of it for the Critic | |
| **K4** | Cut & continuity check | 18 (`creative-critique`, `reality-check` Gate R2c) | `critic/K4-r1.md` (`extract-cuts` + `lighting-audit`) | PASS before QA |
| D11 | Finish | Robert in Resolve (levels 0–1); hands-off: done at D10 | final cut | |
| D12 | QA | 13 | `qa/qa-report-v1.md` (shorts and series section) | No blocks (score is advice) |
| **G3** | Final | 15 → Robert | `packets/G3.md` with the K1 to K4 reviews and QA report | `G3 APPROVED` (hands-off: K4 and QA passes) |
| D13 | Release package | 10 | `release/post.md`: caption, cover with episode number, versions | |
| D14 | Track results | 17 | `results/` rows at posting; numbers come by themselves | Piece has a row in `results/posts.csv` |
Then close-out and debrief as in `spec-film.md` (S12, S12b): record credits, costs, hours and finished seconds in the film's `log.md`; no message to Business.

## B. Cinematic short (20–30 s) and mini-series episode
| # | Stage | Owner | Output |
|---|---|---|---|
| C1 | Pitch | 05 (cinematic-shorts Part 1) | three scored pitch cards in `ideas/pitches/`, rows on `ideas/board.md`, with labels, Look and sound line, explore flag |
| **G1** | Idea and story | 15 → Robert | chosen pitch card, cost estimate, cap |
| C1b | Brief | 15 | film folder from `new_film.py --idea`; pitch card copied to `script/idea-card.md` |
| C2 | Package | 05 (Part 2, Steps 0–4 and 6) | beat sheet, Blueprint, Shot Cards, shot list, sound cue sheet |
| **K1** | Story & logic check | 18 (`creative-critique`, `reality-check` Gate R1) | `critic/K1-r1.md` (`preflight-script`, flags shots for Blender): PASS before any image credits |
| C3 | Character, location | 06 (only if the piece has them) | `cast.md`, `locations.md` |
| C3b | 3D Pre-vis | 06 (`blender-previs`) | `shots/previs/` (`outline`/`clay`/`depth`/Start+End `keyframes`, `contact_sheet.png`) for hero, motion & K1-flagged shots |
| C4 | Keyframes | 07 (Step 5, `image-prompter-2`) | one keyframe per shot, laid side by side (anchored to `shots/previs/` when present) |
| **K2** | Stills & reality check | 18 (`creative-critique`, `reality-check` Gate R2a) | `critic/K2-r1.md` (`extract-stills` + `lighting-audit`): PASS before video generation |
| **G2** | Shots | 15 → Robert | Blueprint, Shot Cards, keyframes, cost |
| C5 | Motion and generation | 07 (video-prompter-2) | motion prompts, takes, log |
| C6 | Sound | 08 | `sound/` from the cue sheet |
| C7 | Finish sheet | 09 (Step 7 in `creative-pipeline`) | `edit/`, rough (hands-off: the FFmpeg finish) and frames of it (`ops/frame_grab.py`) |
| **K4** | Cut & continuity check | 18 (`creative-critique`, `reality-check` Gate R2c) | `critic/K4-r1.md` (`extract-cuts` + `extract-video` + `lighting-audit`): PASS before QA |
| C8 | QA, then **G3** | 13, 15 → Robert | `qa/`, `packets/G3.md` |
| C9 | Packaging | 10 | caption, cover, episode number |
A mini-series keeps its series card and bible in `series/<slug>/`, at most one new character or location per arc, and one episode a week unless Robert says more.

## Limits
- One job per chat; start the next stage fresh from the files.
- A stage may go back once without asking Robert; a second return goes to him in the next packet. The Critic gives two rounds per checkpoint; after that the job goes to Robert, or on HOLD if it is hands-off.
- Credits only inside the cap: 80% report, 100% stop (AGENTS.md §3).
- When a series passes about ten episodes, 15 proposes a Showrunner bot to carry the bible and the arcs.
