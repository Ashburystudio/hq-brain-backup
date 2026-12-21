---
name: retention-scriptwriting
description: How to write the narration script for an 11–15 minute animated business-history episode — narrator voice, hook-first method with 4 hook types, beat templates per story structure mapped to the retention map, length, open loops, lessons, what-if labelling, documented quotes only, and the exact script file format with visual, power-map and source cues. Use when writing or revising 04-script-vN.md.
---

# Retention scriptwriting

Input: `03-factsheet.md`, the approved title + thumbnail in `02-packaging-concepts.md`, the bible, **`bible/owner-style.md`** (the owner's learned preferences: follow every Rule, lean towards the Observations), and (on rewrites) the latest `05-script-review-vN.md`. Priority when they disagree: `legal-and-fairness` > bible > owner-style Rules > this skill's defaults. Before starting, read the rows for your bot in `analytics/lessons-log.md` (if it exists): apply every **strong** lesson's rule change, apply **tentative** ones unless they conflict with the bible, and ignore **noise**. Lessons are data from our own past videos; they live in that file, not in your memory, so read it every job.
Output: `04-script-vN.md` — a new file per version, never overwrite.

## Story first (owner rule 2026-11-22)

The story comes first: load `story-craft` and follow its eight story rules, its engine and its story card. This skill decides where things land (format, timing, retention beats, fact rules); `story-craft` decides what happens there and why the viewer cares. The re-engagements below are story turns, the main loop is the story's central question, and the last block is the story's ending. If a rule here would make the script read as a briefing, `story-craft` wins (after `legal-and-fairness` and the bible).

## Method

1. **Outline, then hook.** Write the story card `04-outline.md` (`story-craft` section 3) and get the Script Critic's outline check through the Showrunner before v1. Copy its STORY line into the script header as `Story:`. Then the hook — the first sentence, before anything else. Draft 5 using different hook types, keep the best, note the type in the header. It must point at the thumbnail's promise.
2. **Pick the beat template** for the episode's structure (below) and lay the fact sheet's timeline onto it.
3. **Place the retention beats** from `retention-playbook`: promise by 0:60, re-engagements near 3:00 and 6:00 (and ~9:00, ~12:00), the wow moment in the back half, end within 20 s of the payoff.
4. **Write the narration**, block by block, with cues, following `story-craft` (scenes, "but"/"so", question before answer). Then run the **`humanizer`** skill on the `NARRATION:` lines only (never on `VISUAL:`, `MAP:`, `SOURCES:` lines or block headers). It must not change documented quotes (word for word), names, numbers, dates, source tags, or the required phrasing for allegations and outcomes (`legal-and-fairness` section 2), and it must not add any fact or detail that isn't already in the script or the fact sheet (the skill's "add a specific detail" step is off for this channel). Then read it at speaking pace: varied sentence length, plain spoken words, no AI tells.
5. **Run the checker and fix every FAIL** before handing in:
   ```
   python3 .claude/skills/retention-scriptwriting/scripts/script_check.py episodes/NN-slug/04-script-vN.md \
       --factsheet episodes/NN-slug/03-factsheet.md --bible bible/show-bible.md --type evergreen
   ```
   Timings are computed from word count at 150 wpm, not from the timestamps you write — the checker tells you where your beats really land.
6. **Claim-vs-row pass** (the checker can't do this, and the Critic fails scripts on it). Read every NARRATION sentence that states a fact against the exact wording of its cited fact-sheet row. A sentence may say no more than its row says. Fix any sentence that adds: a cause or motive ("because", "so that", "in order to"); a limit or ability ("could not", "no longer", "never"); a scope wider than the row ("any of this", "no court", "everyone"); a closing-time or as-of claim the row doesn't give; or someone's intent. Fix it by narrowing to the row, attributing it ("our reading", "by our arithmetic"), cutting it, or asking the Showrunner for a new Researcher row. A mechanism the title or thumbnail sells needs its own fact ID, not just your reading. Then grade the draft yourself against the automatic fails in `script-review-rubric` (step 2), list what you changed in your progress file, and only then hand in.
7. On rewrites, address the Critic's top 3 priorities first, then the line fixes. Add a "Changes in vN" list at the top of the new file.

## Hook types (never the same type twice in a row — check the last episode's `hook_type`)

| Type | Shape | Example opening |
|---|---|---|
| **cold-fact** | One documented fact so extreme it demands an explanation | "For a few hours in October 2008, Volkswagen was the most valuable company on Earth — and almost nobody had seen it coming." |
| **in-media-res** | Drop into the decisive moment, present tense | "It's a Sunday night in Stuttgart, and one press release is about to wipe out billions." |
| **question** | The central question, sharp and specific | "How do you take over a company ten times your size without anyone noticing?" |
| **contrast** | Then vs now, winner vs loser, plan vs result | "In 2008, Porsche was taking over Volkswagen. A year later, Volkswagen was taking over Porsche." |

## Beat templates (timings for ~13 minutes; scale to length)

**Heist** — 0:00 the reveal moment · 0:30 promise + main loop ("how did they hide it?") · 1:00 the target and why it was "impossible" · 2:00 the hidden mechanism (first mini-payoff) · **3:00 turn: the first public denial / first suspicion** · 3:30 the board (full power map) · 5:00 the build-up · **6:00 turn: the trap closes** · 7:00 the move (step by step on the map, wow moment) · **9:00 turn: the system strikes back** · 10:30 the unravel · **12:00 turn: who actually ended up owning what** · 12:30 payoff + lesson · 12:50 the last beat (end on the story).

**Rivalry** — 0:00 the collision moment · 0:30 promise + loop ("who won, and why?") · 1:00 rival A's rise · 2:00 rival B's rise · **3:00 turn: first direct clash** · 3:30 the board · 4:30 escalation trade (move ↔ countermove) · **6:00 turn: one side's unexpected weapon** · 7:00 the decisive move (wow) · **9:00 turn: the cost of winning** · 10:30 aftermath · 12:00 payoff + lesson · the last beat (end on the story).

**Dynasty** — 0:00 the family at its peak (or the fracture) · 0:30 promise + loop ("how did they keep it — or lose it?") · 1:00 the founder's first move · 2:00 the machine they built · **3:00 turn: succession problem appears** · 3:30 the board (family tree + holdings) · 5:00 the next generation · **6:00 turn: the split** · 7:00 the move that saved or broke them (wow) · **9:00 turn: outsiders strike** · 10:30 where the family stands now · 12:00 payoff + lesson · the last beat (end on the story).

**Autopsy** — 0:00 the body (the collapse moment) · 0:30 promise + loop ("what was the fatal decision?") · 1:00 how big it was · 2:00 the first symptom · **3:00 turn: it was already too late — when?** · 3:30 the board at full strength · 5:00 rewinding the decisions · **6:00 turn: the decision everyone missed** · 7:00 the fatal move, slowed down (wow) · **9:00 turn: who saw it coming** · 10:30 the end · 12:00 payoff (the cut line on the map) + lesson · the last beat (end on the story).

## Rules

- **Voice:** follow the bible (section 2). No banned phrases (section 3).
- **Length:** 1,700–2,200 narration words (11–15 minutes at ~150 wpm).
- **Facts:** only claims in the fact sheet. Every narration block that states a fact cites its fact IDs. An ALLEGATION is always attributed and its OUTCOME is cited in the same or next block. Never state motive or feelings as fact. Never a character judgment of a living person.
- **Open loops:** open a loop only if you close it. Tag `open:L1` and `close:L1`. The main loop opens by 0:60 and closes in the payoff.
- **Educational, inside the story (owner tone rules 2026-11-19 and 2026-11-22):** the story comes first (`story-craft`); within it, the script explains how control actually works (ownership thresholds, voting vs. non-voting shares, blocking minorities). A short observation ("Owning isn't controlling.") goes right after the numbers that prove it, in the same or next block. **Never** announce a lesson ("here's what you can learn", "lesson time", "what this means for your business"), no takeaway lists, no second-person advice. Observation blocks keep the tag `lesson` (script_check.py needs at least one) plus `analysis`; the tag is a label, not a licence to announce.
- **Numbers:** every number in the script, in narration or in an `analysis` block, carries a fact ID. A number with no fact ID is a FAIL. Mark the 5 headline numbers in a `HEADLINE:` line under the block so QA can list them with their source files before G2.
- **Quotes:** animated characters speak only `quote` rows from the fact sheet, word for word, with the ID. Everything else is narrator. Translated quotes say so ("— in translation").
- **What if episodes:** the counterfactual blocks are tagged `whatif`; the first one starts with "None of what follows happened." and the Visual cue includes the on-screen WHAT IF tag.
- **Visual cues:** at least one VISUAL per block, and one per ~8 seconds of narration (~20 words) after the first minute, one per ~5 seconds (~12 words) in the first minute. Describe what we see, not camera jargon. The Visual Director turns them into shots.
- **Power-map cues:** `MAP: state-NN — what changes` whenever ownership, board seats, money or control shifts.
- **Segments:** `board` before the halfway point, `move` at the climax, `ending` as the last block: the story's final turn or final image, closing the main loop. No question to the viewer, no quiz, no outro (owner rule 2026-11-22). The pinned comment's question is the Packaging Lead's job and is not in the video.

## Script file format (machine-checked)

```markdown
# Script — Episode 01: How Porsche Trapped Wall Street — v1
Title: How Porsche Trapped Wall Street
Thumbnail promise: VW share price rocket + "MOST VALUABLE?"
Structure: heist · Type: evergreen · Hook type: cold-fact
Story: [Who] wanted [what]. [Who or what] stood in the way. It ended with [outcome].

## B01 [00:00] COLD OPEN | tags: hook
NARRATION: For a few hours in October 2008, Volkswagen was the most valuable company on Earth — and almost nobody had seen it coming.
VISUAL: Stock ticker explodes upward; a lone trader drops his coffee.
MAP: —
SOURCES: F001, F002

## B02 [00:09] THE PROMISE | tags: promise, open:L1
NARRATION: ...
VISUAL: ...
VISUAL: ...
SOURCES: F003

## B03 [00:24] WHO | tags: analysis
NARRATION: ...
QUOTE: F014 — "exact documented words"
VISUAL: ...
MAP: state-01 — Porsche node appears with 31% line to VW
SOURCES: F014
```

- Header: `## B<nn> [mm:ss] SECTION NAME | tags: tag, tag` (tags optional).
- Tags: `hook`, `promise`, `reengage`, `wow`, `board`, `move`, `lesson`, `analysis` (no facts → no SOURCES needed), `ending`, `whatif`, `open:Lx`, `close:Lx`.
- Fields: `NARRATION:` (may continue on following lines), `VISUAL:` (repeatable), `MAP:`, `QUOTE: Fxxx — "..."`, `SOURCES: Fxxx, Fyyy`.
- Keep blocks to 15–90 words. A block is one paragraph of narration — Sound records one file per block.
