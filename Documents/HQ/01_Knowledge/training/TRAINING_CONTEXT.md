# HQ Daily Training Context (`01_Knowledge/training/TRAINING_CONTEXT.md`)

Read this file when running Morning Briefs, Cinematography (Chiron) drills, or Memory (Major System PAO / Palaces / Deck of Cards) drills.

---

## 1. Engine & State Files
- **CLI Engine (0 AI tokens):** `py C:\Users\Bots\Documents\HQ\ops\training_engine.py`
  - `status` — Progress across both tracks (level, phase, due count, gate readiness)
  - `brief` — Today's Morning Brief drill block (due reviews + new items + active challenges)
  - `quiz` — Blind active-recall questions (NO answers printed)
  - `answer-key` — Exact answer key for grading Robert's responses
  - `record --track <cinema|phonetics|pao|palace|cards> --id <id> --result <pass|hard|fail> [--note "..."]`
  - `challenge6 [--all]` — Random 6-digit PAO scene generator (drawn from learned numbers unless `--all`)
  - `challenge-cards [--reveal]` — Random 3-card PAO scene generator from the 52-card deck
  - `set-level <1..5>` / `set-phase <phase>` — Advance level or memory phase after passing a gate
- **Datasets:** `cinematography_curriculum.json` (144 concepts, L1–L5), `cinematography_guides.json` (297 guide entries across Guides 1–8), `memory_pao_system.json` (Phonetics 0–9, PAO 00–99, 5 Palaces / 50 stations, 52-Card Deck).
- **Live State:** `training_state.json` (tracks SRS stage `1..6`, `next_due`, `needs_retrain`, `streak`, and `history`).

---

## 2. Spaced Repetition (SRS) Schedule
- **Intervals by stage (`1..6`):** `1 -> 1 day`, `2 -> 3 days`, `3 -> 7 days`, `4 -> 14 days`, `5 -> 30 days`, `6 -> 60 days (Mastered)`.
- **Grading outcomes:**
  - `pass`: Advances `stage = min(6, stage + 1)`, clears `needs_retrain`, schedules `today + interval[new_stage]`.
  - `hard`: Keeps current `stage` (min `1`), clears `needs_retrain`, schedules `today + 2 days`.
  - `fail`: Resets `stage = 1`, sets `needs_retrain = true`, schedules `today + 1 day` (must be re-taught with a fresh example/contrast before re-testing).

---

## 3. Cinematography Track (Chiron L1 -> L5)
- **Daily Load:** `3` new concepts/day default (`2` on heavy sprint days; `0` new automatically if due reviews > `6` to prevent review avalanche).
- **Sequence:** Sequential clusters within the current unlocked level (`L1: 50`, `L2: 39`, `L3: 27`, `L4: 18`, `L5: 10`).
- **3-Part Mastery Test ("Truth Before Comfort"):** To earn `pass`, Robert must answer without looking:
  1. **Viewer Effect:** What it does to the viewer, in his own words.
  2. **Rule & Break:** When to avoid it or deliberately break it.
  3. **Execution:** How to prompt or execute it in AI video / DaVinci Resolve / ElevenLabs sound.
- **Level Gate:** Unlock next level only when `>= 85%` of the current level reaches SRS stage `>= 4` (`14d+`) AND Robert passes a 5-scenario practical gate quiz.
- **Apply Today:** Each day includes 1 micro-challenge tying the concepts to current film/ad work (e.g., Sakuga, Ashbury, or a 1-frame study).

---

## 4. Memory Track (Major System PAO, Palaces & Deck of Cards)
- **`phase0_phonetics` (Days 1–2):** Lock Major System consonant sounds `0–9` (`5/day`) + decoding rules (`vowels, W, H, Y` ignored; sound beats spelling; `X = 70`; `ng = 2`).
- **`phase1_pao` (Days 3–36):** `3` new PAO numbers/day in decade blocks (`00–09` -> `90–99`), tested bi-directionally (`number -> P/A/O` AND `Person/Action/Object -> number`). Once `>= 10` PAO entries (`00–09`) are learned, add **1 random 6-digit PAO scene/day** drawn strictly from learned numbers.
- **`phase2_palaces` (Days 37–45):** Lock all 5 Palaces (50 stations total) + delayed-recall 12-digit (2-station) chains in `Brengle Terrace Park` (temporary practice palace; `Parents' Old Vista House` reserved for permanent info).
- **`phase3_cards` (Days 46+):** Lock suit/face code (`Spades=0, Diamonds=1, Hearts=4, Clubs=7; J=6, Q=3, K=5`), drill 10 cards/day -> Half Deck (26) -> Full Deck (52 across `Madison Middle 1–10` + `Lake Elementary 1–8`) -> Speed (`<5 min`, `<2 min`).
- **Maintenance:** After full mastery, run 1 random 6-digit scene + 1 random 3-card scene daily alongside due SRS spot checks.
