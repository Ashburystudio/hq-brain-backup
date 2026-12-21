---
name: taste-loop
description: How the Studio learns Robert's taste: profile, corrections log, Robert check, debrief, autonomy, idea gate, interrupts.
---

# Taste loop

The models don't change between jobs; what they read does. Every correction Robert makes becomes a written rule or example that every bot reads before the next job. If it isn't logged, the studio didn't learn it.

## Files (`taste/`)
| File | What it holds | Who writes |
|---|---|---|
| `taste-profile.md` | The rules: short, specific, each with its evidence count. Read before every plan. Under ~150 lines | 15 proposes; changes after Robert says "confirmed" |
| `corrections.csv` | Every change Robert made, one row each | 15 |
| `library/` | Approved and rejected examples: frames, prompts, cuts, with one line on why | 15 + 07 |
| `taste-interview.md` | Robert's own answers about what he loves and hates (one session, before the first film) | Robert |
| `autonomy.md` | Current autonomy level, history, the numbers behind each change | Robert sets the level; 15 keeps the numbers |

## 1. Before every plan: read taste
Read `taste-profile.md` in full. Search `library/index.md` for the same category (watch, jewelry, perfume, study, clone episode) and the same shot types, and look at 3–5 approved examples and 1–2 rejected ones. Name them in the plan so Robert can see what you drew on.

## 2. Robert check (predict, then fix)
Before any gate packet, write a short "Robert check" section in the plan:
- the 3–5 things Robert is most likely to change, each tied to a profile rule or past correction ID;
- what you changed because of each.
Log your predictions in the corrections log as rows with `type=prediction`. After the gate, mark which predictions came true. **Prediction hit rate** is the clearest sign the studio is learning his taste.

## 3. Logging a correction
Any time Robert changes, rejects, or redoes something (in chat, a packet reply, or Resolve if he tells you), add a row to `corrections.csv`:
`id,date,job,stage,category,bot,proposed,robert_changed_to,why,severity,predicted,rule_id`
- `category`: light · composition · move · pacing · cut · grade · sound · words · prompt · story · product-accuracy · other
- `severity`: **major** (the idea or a shot had to change) · **minor** (a tweak) · **taste** (a preference with no right answer)
- `why`: his words. If he didn't say, ask "What made you change that?" Don't guess.
- `predicted`: yes/no (did the Robert check catch it?)
After a Resolve finish session, ask Robert for a 2-minute voice note or list of what he changed, and log each item.

## 4. Debrief (after every job, at S12)
1. Group the job's corrections by category.
2. For each group, either **reinforce** an existing rule (+1 evidence), **sharpen** it (clearer wording, with an example), or **propose a new rule**. A new rule needs either 2 corrections pointing the same way, or 1 major correction Robert explained.
3. Spot contradictions (X here, not-X there) and ask what decides it. Usually that becomes a better rule ("hard light on metal, soft on skin").
4. Add the job's best and worst moments to `library/` (selects and rejected takes, with the reason).
5. Put proposed rule changes in the next packet; apply them after "confirmed."
6. Update the numbers in `autonomy.md` (§6).

**Rule format** in `taste-profile.md`:
`R-012 · light · Metal gets a hard edge light that travels; never a soft wrap. · evidence 4 (C-031, C-044, C-052, C-060) · since 2026-12-03`

Keep the profile short. Past ~150 lines, merge overlapping rules and move rarely used ones to an "archive" section at the bottom. Never delete a rule silently.

## 5. Autonomy ladder
Robert moves the studio up one level at a time in `autonomy.md`. Separate levels for **own content** (studies, clone episodes, Ashbury posts) and **client films**.

| Level | Robert does | Studio does | Move up when (last 3 jobs at this level) |
|---|---|---|---|
| **0 Collaborate** | Co-plans the treatment, approves G1, G2, G3, finishes in Resolve | Drafts plans, produces, cuts roughs | No major corrections and ≤ 3 minor per job |
| **1 Approve plans** | Approves G1 and G2 packets, finishes in Resolve | Plans alone, produces, rough cut + finish sheet | Same, and prediction hit rate ≥ 60% |
| **2 Approve finals** | Approves G1 in one line, approves the final cut at G3, small touch-ups only | Plans, produces, and finishes (FFmpeg; Resolve when scripted) | No major corrections, ≤ 1 minor per job, hit rate ≥ 75% |
| **3 Spot-check** (own content only) | Reviews the weekly batch at G4 and spot-checks one piece in five closely | Everything through QA | Stays while QA ≥ 85 and corrections stay rare |

- **Client films stop at Level 2.** Robert watches every client final before it goes out; it protects the studio's name.
- **Own content stops at Level 2 too** (Robert, 2026-11-28): he confirms every idea and story at G1 and approves every final at G3. Level 3 stays on the ladder only if he reopens it.
- **Any major correction drops the level by one** for that content type. Two jobs in a row with only minor or taste corrections restore it.
- 15 reports the numbers; only Robert changes the level.

## 6. The numbers (`autonomy.md`, after every job)
Per job: Robert's corrections (major/minor/taste), rounds per gate, Robert's minutes, prediction hit rate, QA score, the Critic's hit rate (its PASSes he left unchanged), credits per finished second. Show the trend over the last 5 jobs. "As good as Robert" is measured, not declared.

## 7. Optional blind test (quarterly)
For one piece of own content, the studio makes the cut and Robert makes his own (or picks a past one). A third person, or Robert after a week, chooses without knowing which is which. A record of these is the strongest proof of "as good or better."

## 8. Robert's touchpoints (own content)
Robert is in at three points at every autonomy level (except a hands-off job, §9). The levels only shrink what he sees between them.
1. **Idea gate (G1).** No generation credits are spent until Robert has confirmed the idea and its story and approved the cap. Two ways in:
   - **He starts in chat.** He tells 05 (or 15) he is beginning a project. 05 runs short-drama-idea-bank (or cinematic-shorts Part 1) with him as the skill is written: pitches, his refinements, revisions. When he says go, 05 writes the pitch card and the board row (`approved`, his go in his words) and hands off to 15, who adds the cost estimate and proposes a cap. Text-only work (story, scripts) can start on his go; generation waits for the cap.
   - **Ideas wait on `ideas/board.md`.** 05 writes pitch cards (`ideas/pitches/`) with the story outline, the Look and sound line, a cost estimate and evidence from `results/lessons.md`; Robert picks, changes, parks or rejects. His pick plus "G1 APPROVED" (chat or packet) is the gate. For studies, captions and other small jobs, picking from the board is the gate; 15 can batch a week's picks into one sitting.
   Exploring is his call: the board's explore flag is set only when he directs it.
2. **Interrupts, any time.** What Robert tells any bot is an instruction. The bot he told writes it, dated, to `films/<job>/robert-notes.md` (or `ideas/inbox.md` if there is no job yet) in the same session, then acts on it. Every bot reads that file at the start of each task and before each handoff; 15 reads it at every stage change. Notes land at the next stage boundary; for something immediate, tell the bot that is working. **HOLD** or **STOP** in a note means no new generation, edit or handoff until Robert lifts it. A new idea goes to `ideas/inbox.md`; 05 turns each into a pitch card in its next session.
3. **Final (G3).** Robert approves or changes anything. Every change is logged with his reason (§3).

**Logging idea decisions.** Each pick, change, park or reject on the board is a row in `corrections.csv`: stage `G1`, category `story`, `proposed` = the pitch (id and one line), `robert_changed_to` = picked / changed to … / parked / rejected, `why` = his words. Severity: taste for a pick, minor for a changed idea, major for rejecting what 05 recommended. When 05 pitches, it writes its Robert check too: which pitch it expects him to pick and why (`type=prediction`). The board's round, structure, format and explore columns let the debrief see patterns (quiet or loud, short or long, safe or exploring). Rules from idea picks follow §4.

## 9. Hands-off jobs (his own projects, only when he asks)
Robert can ask for a job made without him ("make this hands-off"). It covers that job only and never changes `autonomy.md`.
- **His request is G1.** 05 develops the idea from it without questions to him, writes the pitch card and a board row (`approved`, his request quoted as his words); 15 writes the estimate. The cap is the one he names, else the estimate. At 80% report, at 100% stop.
- **The Critic and QA stand in.** 18's K1 pass comes before any image credits; its K2 pass stands in for G2 and comes before video generation; K3 follows the takes; 09 finishes the cut in FFmpeg. G3 = 18's K4 pass plus 13's pass (no block). 15 still reviews every stage and writes its Robert check.
- **Below the bar means HOLD.** Two rounds at a checkpoint without a PASS, a QA block, or the cap reached: 15 stops the job and writes `packets/HOLD-<job>.md` (what is stuck, the reviews, the options). Nothing below the bar is delivered.
- **Delivery.** `packets/G3.md` marked "HANDS-OFF: passed 18 and 13; Robert has not seen it", with 18's delivery note and what it could not check (motion, sound). Nothing is posted or sent: Robert posts it himself (AGENTS.md §3).
- **Never hands-off:** client films, clone content (14), anything using Robert's likeness or voice. He can say otherwise for a named job.
- **Own 20-30 s shorts:** lean-short replaces the checkpoints above.
- **Learning continues.** His later changes are logged (§3) and count toward 18's hit rate, not the autonomy level.
