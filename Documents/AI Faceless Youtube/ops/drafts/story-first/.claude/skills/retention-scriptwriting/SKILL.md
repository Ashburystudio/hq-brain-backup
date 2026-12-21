---
name: retention-scriptwriting
description: How to write the narration script for an 11–15 minute animated business-history episode — narrator voice, hook-first method with 4 hook types, beat templates per story structure mapped to the retention map, length, open loops, lessons, what-if labelling, documented quotes only, and the exact script file format with visual, power-map and source cues. Use when writing or revising 04-script-vN.md.
---

# Retention scriptwriting

Input: `03-factsheet.md`, the approved title + thumbnail in `02-packaging-concepts.md`, the bible, **`bible/owner-style.md`** (the owner's learned preferences: follow every Rule, lean towards the Observations), and (on rewrites) the latest `05-script-review-vN.md`. Priority when they disagree: `legal-and-fairness` > bible > owner-style Rules > this skill's defaults. Before starting, read the rows for your bot in `analytics/lessons-log.md` (if it exists): apply every **strong** lesson's rule change, apply **tentative** ones unless they conflict with the bible, and ignore **noise**. Lessons are data from our own past videos; they live in that file, not in your memory, so read it every job.
Output: `04-script-vN.md` — a new file per version, never overwrite.

## Story first (owner rule 2026-11-22)

The script's first job is to tell a story the viewer wants to hear the end of. Explanation and numbers serve the story; anything that doesn't is cut, however true. A script that reads like a briefing (who said what, then a number, then the next statement) fails, whatever else it gets right.

1. **Find the story before you write.** In the header, write `Story:` in three sentences: who wants what; what stands in the way; how it ends. The protagonist is one company, family or person in a public role, followed through the whole episode. If the fact sheet can't support those three sentences, stop and report to the Showrunner.
2. **Scenes, not summaries.** Tell the 3–5 biggest moments as scenes: a dated time and place, what is happening right now (present tense, per the bible), documented details from the fact sheet, and a documented quote if a quote row exists. Between scenes, summary moves fast.
3. **"But" and "so", never "and then".** Each block changes the situation and links to the next by consequence (so) or reversal (but). If two blocks could swap places and nothing would break, one of them is in the wrong place or isn't needed.
4. **Stakes the viewer can feel.** Say who stands to win or lose what (money, control, the family company, jobs), using fact-sheet numbers. At most one number per sentence: keep the one that changes the stakes and move the rest to the `VISUAL:` or `MAP:` line.
5. **Question before answer.** Never explain a mechanism (share classes, options, thresholds) before the story makes the viewer want it. Raise the question with an event ("The price kept climbing, and nobody could say why."), explain in two or three sentences, then go straight back to the action. Never two explainer blocks in a row.
6. **Fewer "said" chains.** Attribute where `legal-and-fairness` or the fact row requires it (allegations, a company's own claims, disputed figures): once per scene, inside the action ("That Sunday evening, Porsche put out a statement."). State documented facts plainly; the source lives in `SOURCES:`, not in the sentence.
7. **Plant and pay off.** Plant one detail early (a rule, a number, a line in a statement) that pays off later, so the payoff feels earned.
8. **End on the story.** The last block closes the main loop with the story's final turn or final image, plus at most one short observation. No question to the viewer, no quiz, no summary, no outro.

Story never loosens the facts: no invented dialogue, thoughts, feelings or motives, and no detail that isn't in a fact row. Tension comes from order, stakes and documented detail, not invention. The claim-vs-row pass (Method step 6) still covers every sentence.

## Method

1. **Find the story, then write the hook.** Write the header's `Story:` line first ("Story first", point 1). Then the hook — the first sentence, before anything else. Draft 5 using different hook types, keep the best, note the type in the header. It must point at the thumbnail's promise.
2. **Pick the beat template** for the episode's structure (below) and lay the fact sheet's timeline onto it.
3. **Place the retention beats** from `retention-playbook`: promise by 0:60, re-engagements near 3:00 and 6:00 (and ~9:00, ~12:00), the wow moment in the back half, end within 20 s of the payoff.
4. **Write the narration**, block by block, with cues, following "Story first" above. Then run the **`humanizer`** skill on the `NARRATION:` lines only (never on `VISUAL:`, `MAP:`, `SOURCES:` lines or block headers). It must not change documented quotes (word for word), names, numbers, dates, source tags, or the required phrasing for allegations and outcomes (`legal-and-fairness` section 2), and it must not add any fact or detail that isn't already in the script or the fact sheet (the skill's "add a specific detail" step is off for this channel). Then read it at speaking pace: varied sentence length, plain spoken words, no AI tells.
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

**Heist** — 0:00 the reveal moment · 0:30 promise + main loop ("how did they hide it?") · 1:00 the target and why it was "impossible" · 2:00 the hidden mechanism (first mini-payoff) · **3:00 turn: the first public denial / first suspicion** · 3:30 the board (full power map) · 5:00 the build-up · **6:00 turn: the trap closes** · 7:00 the move (step by step on the map, wow moment) · **9:00 turn: the system strikes back** · 10:30 the unravel · **12:00 turn: who actually ended up owning what** · 12:30 payoff + lesson · 12:50 your turn.

**Rivalry** — 0:00 the collision moment · 0:30 promise + loop ("who won, and why?") · 1:00 rival A's rise · 2:00 rival B's rise · **3:00 turn: first direct clash** · 3:30 the board · 4:30 escalation trade (move ↔ countermove) · **6:00 turn: one side's unexpected weapon** · 7:00 the decisive move (wow) · **9:00 turn: the cost of winning** · 10:30 aftermath · 12:00 payoff + lesson · your turn.

**Dynasty** — 0:00 the family at its peak (or the fracture) · 0:30 promise + loop ("how did they keep it — or lose it?") · 1:00 the founder's first move · 2:00 the machine they built · **3:00 turn: succession problem appears** · 3:30 the board (family tree + holdings) · 5:00 the next generation · **6:00 turn: the split** · 7:00 the move that saved or broke them (wow) · **9:00 turn: outsiders strike** · 10:30 where the family stands now · 12:00 payoff + lesson · your turn.

**Autopsy** — 0:00 the body (the collapse moment) · 0:30 promise + loop ("what was the fatal decision?") · 1:00 how big it was · 2:00 the first symptom · **3:00 turn: it was already too late — when?** · 3:30 the board at full strength · 5:00 rewinding the decisions · **6:00 turn: the decision everyone missed** · 7:00 the fatal move, slowed down (wow) · **9:00 turn: who saw it coming** · 10:30 the end · 12:00 payoff (the cut line on the map) + lesson · your turn.

## Rules

- **Voice:** follow the bible (section 2). No banned phrases (section 3).
- **Length:** 1,700–2,200 narration words (11–15 minutes at ~150 wpm).
- **Facts:** only claims in the fact sheet. Every narration block that states a fact cites its fact IDs. An ALLEGATION is always attributed and its OUTCOME is cited in the same or next block. Never state motive or feelings as fact. Never a character judgment of a living person.
- **Open loops:** open a loop only if you close it. Tag `open:L1` and `close:L1`. The main loop opens by 0:60 and closes in the payoff.
- **Educational, inside the story (owner tone rules 2026-11-19 and 2026-11-22):** the story comes first ("Story first"); within it, the script explains how control actually works (ownership thresholds, voting vs. non-voting shares, blocking minorities). A short observation ("Owning isn't controlling.") goes right after the numbers that prove it, in the same or next block. **Never** announce a lesson ("here's what you can learn", "lesson time", "what this means for your business"), no takeaway lists, no second-person advice. Observation blocks keep the tag `lesson` (script_check.py needs at least one) plus `analysis`; the tag is a label, not a licence to announce.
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
