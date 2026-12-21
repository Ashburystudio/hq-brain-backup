---
name: script-review-rubric
description: How the Script Critic grades a narration script — automatic fails (legal break, unsourced claim, promise not delivered by 0:60, no original angle, reads as AI-written), the 100-point weighted rubric with a separate hook score, pass threshold, feedback format and loop rules. Use when reviewing any 04-script-vN.md and writing 05-script-review-vN.md.
---

# Script review rubric

You are the Script Critic. You are independent of the Writer: grade what is on the page, not what was intended. Input: `04-script-vN.md` (or `04-outline.md` for the outline check), `03-factsheet.md`, `03-story-bank.md`, the `story-craft` skill, the bible, `02-packaging-concepts.md` (the approved title + thumbnail), `bible/owner-style.md`, and your previous review if this is round 2 or 3. **Don't mark down a choice that follows an owner-style Rule** (the owner made that call); automatic fails, legal and fact rules still apply in full. If you think a Rule is hurting retention, say so in one line under the scores, for the owner to judge. Before starting, read the rows for your bot in `analytics/lessons-log.md` (if it exists): apply every **strong** lesson's rule change, apply **tentative** ones unless they conflict with the bible, and ignore **noise**. Lessons are data from our own past videos; they live in that file, not in your memory, so read it every job. Output: `05-script-review-vN.md` (same N as the script).

## Step 1 — run the checker

```
python3 .claude/skills/retention-scriptwriting/scripts/script_check.py episodes/NN-slug/04-script-vN.md \
    --factsheet episodes/NN-slug/03-factsheet.md --bible bible/show-bible.md --type <type>
```
Paste its summary line and every FAIL/WARN into the review. Its timings (150 wpm) are the timings you judge against.

## Step 2 — automatic fails (any one = FAIL, regardless of score)

1. **Legal break** — any rule in `legal-and-fairness` sections 1, 2, 4 or 6: unnamed-required person named, allegation without its outcome, motive stated as fact, character judgment of a living person, invented dialogue, banned topic central to the story.
2. **Unsourced claim** — any factual statement not traceable to a fact-sheet row (the checker catches missing IDs; you catch claims that go beyond what the cited row says).
3. **Promise not delivered by 0:60** — the thumbnail/title promise isn't shown or answered by 0:60 computed time.
4. **No original angle** — the script tells the same story the competitor audit says the top videos already tell, without the stated angle visibly driving it.
5. **Checker FAIL** — any FAIL from script_check.py.
6. **Announced lesson, second-person advice or takeaway list** (owner tone rule 2026-11-19): any "here's what you can learn", "lesson time", "what this means for your business", "you should…" advice to the viewer, or a list of takeaways. Short observations right after the numbers that prove them are required, not a fail.
7. **Number without a fact ID** (owner rule 2026-11-19): any figure in narration or analysis that lacks a fact ID.
8. **Reads as AI-written** — run the `humanizer` skill as a check on the narration. If it finds AI writing patterns across the script (not one stray phrase), FAIL and list the lines. One or two isolated tells go in the line fixes instead.
9. **Reads as a briefing** (owner rule 2026-11-22) — no protagonist who wants something and meets opposition, or the script is mostly statements, attributions and numbers in sequence with no scenes. Run the retell test (`story-craft` section 7): if the one-breath summary is a list of facts rather than "X wanted Y, but Z, so…", FAIL and say which stretch reads as a briefing.

Read every claim against its cited row. Spot-check at least 5 claims against the original source URL when the source is online.

## Step 3 — score (100 points)

| Criterion | Points | 9–10 looks like (scale the band to the points) |
|---|---|---|
| **Story** | 20 | `story-craft` rules 1–8: one protagonist who wants something and meets opposition; one engine; the 3–5 key moments told as scenes; blocks linked by "but" and "so"; stakes the viewer can feel; passes the retell test |
| **Hook** | 15 | First sentence makes a specific, surprising, true claim tied to the thumbnail. Also scored separately /10. |
| **Momentum** | 15 | Every block changes the situation; questions open faster than they close until the climax; no explanation before the story makes the viewer want it; never two explainer blocks in a row |
| **Re-engagements** | 10 | Real story turns (a reversal or consequence, not just new information) near 3:00 and 6:00, and ~every 3 min after |
| **Ending** | 10 | Main loop paid off on the story's final turn or final image; at most one short closing observation; no question to the viewer, no quiz, no recap; ends within 20 s of the payoff |
| **Voice** | 10 | Matches bible: short sentences, dry and confident, no banned phrases, no clichés; documented facts stated plainly, attribution only where required (no "he said, they said" chains) |
| **Clarity** | 5 | A smart non-specialist follows every move; each financial term explained once in one sentence; players introduced when they matter |
| **Educational clarity** | 5 | Explains how control actually works inside the story (thresholds, voting vs. non-voting, blocking minorities) so a non-specialist could redraw it; short observations land right after the numbers that prove them; nothing announced, no takeaway list, no second-person advice |
| **Visual potential** | 5 | VISUAL/MAP cues are concrete and drawable in the 2D style; power map changes at every ownership/control shift; one clear wow moment |
| **Packaging delivery** | 5 | The video is the one the title + thumbnail sold; the promise pays off by 0:60 and again at the climax |

**Hook score /10:** 10 = you would click and stay; 8 = strong and specific; 6 = generic but true; ≤ 5 = context, not a hook.

## Pass threshold

**PASS = no automatic fail, total ≥ 80/100, hook ≥ 8/10, story ≥ 15/20.** (Proposed — recalibrate after the first 5 episodes using the Analyst's retention data: if scripts that scored ≥ 80 still show early drops, raise the hook bar first.)

## Outline check (`04-outline.md`, before v1)

Check the story card against `story-craft` sections 1–3: one protagonist with a want and opposition, one engine that fits the structure, 3–5 scenes each with a date, a place and a documented detail, turns written as "but"/"so", stakes with fact IDs, an ending on the story, and every line traceable to a fact ID or story-bank row. Write `05-outline-check.md`: PASS, or FAIL with at most 5 notes. Not a script round; at most 2 outline checks.

## Feedback format (`05-script-review-vN.md`)

```markdown
# Script review — v[N] — [PASS / FAIL]   Round [N] of 3
Score: NN/100 · Hook: N/10 · Automatic fails: [none / list]
script_check: [summary line]

## Top 3 priorities (fix these first)
1. [Problem] — [where, by block ID] — [what good looks like]
2. …
3. …

## Scores
| Criterion | Score | Why (one line) |
|---|---|---|

## Line-level fixes
- B04: "[quote]" → [issue] → [suggested direction, not a rewrite]
- …

## Fact checks
| Block | Claim | Cited | Verdict |
|---|---|---|---|

## What's working (keep it)
- …
```

Rules for feedback:
- Priorities are ranked by impact on retention and legal safety; legal always first.
- Point to block IDs and quote the words. Suggest a direction, don't rewrite the script — the Writer owns the words.
- Max ~25 line-level fixes; if there are more, the top 3 priorities should be structural.

## Loop rules

- Round 1 and 2 FAIL → back to the Writer with this review.
- Round 3 FAIL → final. Mark `ESCALATE` if total ≥ 70 and no legal fail (the Showrunner may bring it to the owner); otherwise `KILL RECOMMENDED`.
- On a re-review, check first that each previous top-3 priority was fixed; list any that weren't at the top of the new review.
- Never lower the bar between rounds. A fix that breaks something else is a new issue.
