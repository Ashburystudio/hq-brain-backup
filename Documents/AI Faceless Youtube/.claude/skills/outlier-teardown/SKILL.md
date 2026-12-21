---
name: outlier-teardown
description: How to reverse-engineer a breakout video in the lane into reusable patterns — the teardown template (promise, title formula, thumbnail layout, hook, beats, re-engagements, pacing, ending), Higgsfield video analysis on the opening minutes, and the copy-the-pattern-never-the-content rule. Use when a competitor video breaks out, or when the Writer or Packaging Lead asks how a winning format works.
---

# Outlier teardown

Output: `topics/teardowns/YYYY-MM-DD-<channel>-<slug>.md`. At most 3 a week.

## 1. What to tear down

- Long-form videos at **10x+** their channel median, or **3x+** from a watch-list leader, uploaded in the last 90 days.
- Or a leader's all-time top 10 when a format question comes up (e.g. "how do MagnatesMedia openings work?").

## 2. Gather

- Title, thumbnail (described in words; don't save copies into the project), length, views, ratio, upload date, chapters.
- Higgsfield `video_analysis_create` with `youtube_url`, then poll `video_analysis_status` until completed (usually 3–5 minutes). The analysis is most accurate on short spans, so study the **first 2–3 minutes** in detail and use chapters and the description for the rest.
- Never store a competitor's full transcript. Take structure and timing notes only.

## 3. Template

```markdown
# Teardown — <title> (<channel>)
Views / ratio / length / upload date / retrieved:
Promise (what title + thumbnail promise, one line):
Title formula (abstracted):
Thumbnail layout: focal subject · words · colours · emotion
Hook 0:00–0:30: technique (cold open at climax / question / contradiction / number) · how the promise is shown · first visual
Beat map: timestamp · beat · what changes on screen (first 3 minutes in detail, then by chapter)
Re-engagements: times and what they were
Pacing: average shot length in minute one vs after · visual style
Ending: how it lands · outro length
Why it worked (3 bullets)
Patterns we can borrow
What we must not borrow
Legal adaptation (how the pattern changes to pass legal-and-fairness)
Route to: Writer / Packaging Lead / Visual Director / Editor
```

## 4. Copy the pattern, never the content

- **Borrow:** title formulas, thumbnail layouts, hook techniques, story structures, pacing, length, segment ideas.
- **Never:** scripts or phrasing, their research or unique findings (we find our own sources), visuals or edits, exact titles, characters, music.
- A teardown that recommends anything on the "never" list is invalid and goes back for a rewrite.

## 5. Hand-off

The Showrunner routes each teardown: title and thumbnail patterns to the Packaging Lead, hook and beats to the Writer, pacing to the Visual Director and Editor. When an episode uses a pattern, note it in that episode's status notes so the Analyst can judge whether it worked.
