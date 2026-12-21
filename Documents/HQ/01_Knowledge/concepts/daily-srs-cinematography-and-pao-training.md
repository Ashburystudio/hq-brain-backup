# Daily SRS Training: Cinematography & PAO Memory

- **Tags:** `#training` `#srs` `#cinematography` `#memory` `#pao`
- **Source:** Chiron Tracker + Major System PAO/Palaces/Deck Workbooks (`2026-12-18`)
- **Ventures:** `All`, `Ashbury Studios`, `Content Factory`

## Core Insight
Capping new intake prevents spaced-repetition review avalanches: `2–3` cinematography concepts/day beats `5/day` once 1–14 day reviews stack up, and Major System PAO (`3/day`) requires locking the `0–9` consonant code first (`Days 1–2`) before memorizing `00–99` and chaining `6`-digit scenes.

## Actionable Workflow / Rule
- **Engine:** Run `py ops/training_engine.py brief` (`0` tokens) in Morning Briefs and `quiz` / `answer-key` / `record` in chat; state lives in `01_Knowledge/training/training_state.json`.
- **Cinematography (`G-003a`, L1→L5 + Guide 12):** `162` concepts / `315` guides (incl. `18` AI cinema, pacing, Visual Shields, fight choreography & contest strategy concepts added `2026-12-18`). `3` new/day (`0` if due reviews > `6`). Pass requires 3-part recall (viewer effect, break/avoid rule, prompt/Resolve cue). Misses set `needs_retrain: true` (`+1d`). Unlock next level at `>= 85%` at stage `>= 4` (`14d+`) + 5-scenario gate quiz.
- **Memory (`G-003b`):** `phase0_phonetics` (`0–9`, 5/day) -> `phase1_pao` (`00–99`, 3/day bi-directional + 1 random 6-digit scene/day once `00–09` done) -> `phase2_palaces` (50 stations) -> `phase3_cards` (52-card deck) -> daily 6-digit + 3-card maintenance.

## Connected Concepts
- `concepts/director-loop-review-board-and-edl.md` — apply learned lens, light, and edit rules directly in film reviews.
- `concepts/speed-and-focus-operating-system.md` — review caps protect daily execution sprints.
