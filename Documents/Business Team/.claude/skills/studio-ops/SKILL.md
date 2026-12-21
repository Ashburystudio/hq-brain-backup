---
name: studio-ops
description: Team-lead toolkit: status boards, task cards, gate packets, weekly plan, decision memos.
---

# Studio ops

## Status board (`status-board.md` in your team's folder; 00 or 15 keeps it)
One table, newest activity first. Update it at the end of every session.
```
| Item | Type | Stage | Owner | Next step | Due | Blocker |
|---|---|---|---|---|---|---|
| 01-meridian-gmt | spec film | S4 shot design | 06 | shot list v1 | 11-25 | — |
| outreach 11-24 | outreach | step 5 drafts | 03 | 10 drafts | 11-26 | — |
| clone week 48 | clone | episode 2 of 3 | 14 | voice pass | 11-26 | — |
```
Types: spec film, client film, original, outreach, content week, clone, setup.

## Task card (how you assign work)
Paste into the owner bot's chat, or write to the item's `log.md`:
```
TASK  To: <bot>   Item: <slug>   Stage: <S#>
Goal: <one sentence>
Inputs: <file paths>
Output: <file path + format>
Done when: <the stage's "Done when" from the workflow>
Limits: <credit cap left, deadline, anything Robert said>
```

## Approval packets
One file per gate: `films/<film>/packets/G#.md` (Studio), or `packets/<type>-<date>.md` for content weeks and clone weeks. G4 belongs to Business and goes in its `packets/`. Template: `templates/approval-packet.md`.

Rules:
- Decision first, in one line Robert can answer with `G# APPROVED` or a change.
- Show the work itself (paths or embedded stills), not a description of it.
- Include the QA result for G3 and G4. No QA, no packet.
- Max three questions, each with your recommended answer.
- Cost so far against the cap, every time.
- Robert's time needed after approval (for example "1 Resolve session, about 2 h").

## Weekly plan (Monday) — `weekly-plan-YYYY-MM-DD.md` in your folder
Template: `templates/weekly-plan.md`. Plan Robert's sessions on his free days (he works about three early shifts a week). Orders from Business set the 80/20 split between client/spec work and Originals.

## Friday summary (00) — in chat and `weekly-summary-YYYY-MM-DD.md`
Five lines max per heading: Shipped · Waiting on Robert · Blocked · Numbers (from 12) · Next week's one priority.

## Decision memos
When Robert must choose (pricing, accent, handle): `memos/<topic>.md` (Studio: `packets/<topic>.md`) with the question, 2–3 options, trade-offs, a recommendation, and what changes once he decides. The owner bot drafts it; you put it in the next packet.

## Decision log
When Robert states a decision in chat, 00 adds an entry to `bible/decisions.md` (date, decision, why, what it changes). Quote his words. Never record a decision he didn't state. Studio bots can't edit it (their copy is read-only): they send 00 a `request`.
