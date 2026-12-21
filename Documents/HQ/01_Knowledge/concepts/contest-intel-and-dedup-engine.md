# Contest Intelligence & O(1) Idea Dedup Engine

- **Updated:** `2026-12-18`
- **Domain:** AI Filmmaking, Contest Strategy, Story Ideation
- **Connected Ventures:** `Content Factory`, `Ashbury Studios`, `HQ`

## Core Idea
Prevent LLM-convergence duplicates ("3 people on Higgsfield made the same story") and build contest entries to win by separating **storage** (`seen_entries_registry.csv`), **deterministic search** (`ops/contest_intel.py`), and **compact LLM context** (`saturated_tropes_index.md` <= 50 lines, `contest_winning_playbook.md` <= 75 lines).

## O(1) Token Architecture
- **Never** read `seen_entries_registry.csv` into an LLM context window.
- Pre-pitch step 1: read `saturated_tropes_index.md` (~350 tokens max, constant regardless of CSV size).
- Pre-pitch step 2: run `py ops/contest_intel.py check-batch --ideas "..." "..."` (zero AI tokens; returns 1–3 ultra-short lines per idea using TF-IDF cosine + weighted Jaccard + synonym stemming).
- Trigger `[CONTEST MODE]` for contests/festivals: loads `contest_winning_playbook.md` (~700 tokens), scores `/25` (`Judge-Meta Fit`, `0–2s Thumbnail`, `Field Uniqueness`, `Model-Flex`, `Memorability`), and outputs `WHY THIS WINS` + pre-emption.

## Four Contest Archetypes
1. **`prompt_spectacle`** — 0.5s iconic thumbnail, extreme lighting contrast, physics flex, zero artifacts (e.g., dragon/knight/bridge).
2. **`narrative_short`** — human stakes `<10s`, planted twist, emotional flip, sound as 50%.
3. **`commercial_spec`** — frame-1 product hero, tactile sensory craft, transformation turn.
4. **`viral_community`** — mute-ready hook, 1-sentence shareability, tonal snap, loop.

## Originality Firewall
Extract judging mechanics, lighting ratios, pacing, and structural turns only. Every teardown in `01_Knowledge/contest_intel/winners_teardowns/` lists **Off-Limits Assets** so plots, characters, frames, and verbatim prompts are never copied.

## Key Files
- `ops/contest_intel.py`
- `01_Knowledge/contest_intel/saturated_tropes_index.md`
- `01_Knowledge/contest_intel/contest_winning_playbook.md`
- `01_Knowledge/contest_intel/seen_entries_registry.csv`
- `04_Skills_Master/short-drama-idea-bank/SKILL.md`
- `04_Skills_Master/cinematic-shorts/SKILL.md`

## Connected Concepts
- `concepts/short-drama-monetization-and-formula.md`
- `concepts/ai-video-slop-triage-and-blocking.md`
- `concepts/viral-psychology-and-content-funnel-mix.md`
