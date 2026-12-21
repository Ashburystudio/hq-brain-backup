---
name: approval-packet
description: The one-screen format for every decision the owner makes — rules, template, what each gate (G0–G4) must show, how to read the owner's reply, and bible-change packets. Use whenever the Showrunner writes approval-G0…G4 or any other packet for the owner.
---

# Approval packets

The owner approves at G0 (once), G1, G2, G3 and G4, and replies with exactly one of: `APPROVE`, `CHANGE: <notes>`, `KILL`. The packet's whole job is to make that reply fast and safe.

## Rules

1. **One screen.** About 250 words of text, plus the real things to look at. If it doesn't fit, cut explanation, never risks.
2. **Recommendation first.** The first line after the header says what you recommend and why, in one sentence.
3. **Show the real thing.** Embed or link the actual titles, thumbnail mockups, script, keyframe sheet, video — never a description of them. Use relative paths from the project root.
4. **Name every risk.** Every legal flag, unverified claim, policy question and cost overrun, each on its own line. "None" is allowed only if QA or the Critic produced zero flags.
5. **Numbers, not adjectives.** Scores, word counts, durations, credits spent vs cap.
6. **Kills since the last packet**, one line each (episode, stage, reason). Write "none" if none.
7. **Only you write packets.** Subagents' reports are inputs; you condense them.
8. Save the packet as `episodes/NN-slug/approval-GN.md` (G0 goes to `bible/approval-G0.md`, bible changes to `bible/approval-change-YYYY-MM-DD.md`) and show it to the owner in the conversation.

## Template

```markdown
# G[N] — [Episode NN: working title]   ·   [date]

**Recommend: [APPROVE / CHANGE x / KILL] — [one-sentence reason].**

**Decision:** [what exactly the owner is approving]

**Options**
1. [Recommended option] ← recommended
2. [Alternative]
3. [Alternative, if one exists]

**Look at:** [paths / embedded images / links]

**Checks passed:** [checklist with numbers, e.g. "Script Critic 86/100, hook 9/10, round 2 of 3"]

**Risks:** 
- [risk → what we did about it / what you need to decide]

**Cost so far:** [credits spent] / [cap] credits · [loop rounds used]

**Kills since last packet:** [one line each, or "none"]

Reply: APPROVE · CHANGE: <notes> · KILL
```

## What each gate shows

| Gate | Decision | Must show | Checks to report |
|---|---|---|---|
| **G0** (setup) | The show bible | 3–5 channel names with recommendation (proposals only: no bot uses a name before the owner picks one); the voice audition exactly as `bible/voice-auditions/BRIEF.md` sets it (round 1: 12+ numbered files the owner hears blind, no bot scores of how voices sound; round 2: settings for the owner's top 2); the style test (contact sheets, the Trend & Competitor Analyst's scorecard, the lock-test MP4s, the owner's stated preference); palette swatches; music direction; credit cap with arithmetic | Name conflicts searched; palette contrast ratio; style-test scores |
| **G1** | Topic + title + thumbnail concept | Topic card summary (score, structure, episode type, why now); 3 titles × 3 thumbnail concepts as a grid with the recommended pair marked, each concept with its click reason and benchmark layouts | Safe-story filter pass; score /100; structure ≠ last episode; prior-coverage check |
| **G2** | Final script + shot list | The 5 headline numbers with fact IDs and source files (`05-number-check.md`) for the owner's spot-check; the opening 60 seconds of narration in full; one-paragraph beat summary; link to full script; shot list summary (shot count, % stills / animated / map, wow shot description, photoreal shots flagged); credit estimate vs cap | Critic score, hook score, rounds used; script_check summary (runtime, re-engagement times, sources coverage); legal fails = 0 |
| **G3** | Keyframes (before any video credits) | The keyframe contact sheet(s) in shot order; the thumbnail finalists (`13-package/thumbnail-review.md`: finalists large, the phone row, the score table); character consistency notes; any shot that used 3 tries; video credit estimate for animation | Every shot has a keyframe; continuity check result; estimate fits cap |
| **G4** | Final cut, package and Shorts pick | Final video path; chosen thumbnail + title; first 3 lines of description; the Shorts pick sheet (`12-shorts/candidates/pick-sheet.png` + the table, with the 3 recommended picks and good extras marked); QA summary table | Edit Critic score and rounds; QA all PASS; AI-disclosure decision; music license count; loudness numbers |

## Reading the reply

- `APPROVE` → record with `episode.py gate <ep> GN APPROVE` and move to the next stage.
- **At G4 only**, the reply may add a `PICKS:` line naming candidate numbers in posting order, with optional extras: `APPROVE` + `PICKS: 3, 1, 6 · extras: 2, 8`. No `PICKS:` line → use the pick sheet's recommended picks. The Shorts Editor then finishes those (stage 2); the finished Shorts don't need another approval unless one changes beyond its audio mix and captions.
- `CHANGE: <notes>` → record, turn the notes into a brief for the owning bot (quote the owner's words exactly), and re-packet only what changed. A CHANGE at G3 or G4 that would push spend past the cap needs its cost stated in the re-packet.
- `KILL` → record (`episode.py gate ... KILL`), pull the next approved topic, mention it in the next packet.
- Anything else (a question, a partial answer) → answer it briefly and re-ask for one of the three replies. Never treat a question as approval.

## Bible-change packets

Same template. Decision line: "Change bible section X". Show the exact old and new lines, the evidence (lesson IDs from the lessons log, with the numbers), and what bots it affects. At most 3 changes per packet; each gets its own APPROVE/CHANGE/KILL line so the owner can approve some and not others.

## Pause packets

When the credit cap would be exceeded, send a short packet: what's left to make, credits needed, the cheapest alternative (stills instead of animation, fewer shots), and a recommendation. Reply format is the same; APPROVE means "spend the extra".
