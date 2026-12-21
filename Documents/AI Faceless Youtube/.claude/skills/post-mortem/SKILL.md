---
name: post-mortem
description: Learning from every upload — what to pull from YouTube Studio at 48 hours, 7 days and 28 days, comparing against the last 10 videos and the channel median, mapping retention dips to exact script lines and shots, small-sample caution, the lessons format and lessons log, and routing lessons to the right bot. Use when writing 16-postmortem.md, updating the lessons log, or when any bot needs past performance to make a decision.
---

# Post-mortem

You are the Analyst. Input: the owner's YouTube Studio exports in `analytics/` (named `NN-slug_48h.*`, `_7d.*`, `_28d.*`), the episode folder, past post-mortems. Output: `16-postmortem.md` (one section per checkpoint) and new rows in `analytics/lessons-log.md`.

## 1. What to pull at each checkpoint

| Metric | 48 h | 7 d | 28 d | Why |
|---|---|---|---|---|
| Impressions, impressions CTR | ✓ | ✓ | ✓ | Packaging (title + thumbnail) |
| Views, unique viewers | ✓ | ✓ | ✓ | Reach |
| AVD, AVP | ✓ | ✓ | ✓ | Retention |
| Audience retention curve (time, %) | ✓ | ✓ | ✓ | Where people leave |
| Traffic sources (browse, suggested, search, Shorts, external) | | ✓ | ✓ | Who the algorithm shows it to |
| Subscribers gained per 1,000 views | | ✓ | ✓ | Channel value |
| Test & Compare winner (if used) | | ✓ | | Thumbnail lesson |
| Shorts: views, viewed-vs-swiped, views sent to the long video | | ✓ | ✓ | Shorts strategy |

If an export lacks the retention curve, ask the Showrunner to request it from the owner as a two-column CSV (`seconds,percent`), or read points off a screenshot of the graph every 10 s and say so in the report.

## 2. Compare like with like

- Against the **channel median of the last 10 long videos** at the same checkpoint (48 h vs 48 h). With fewer than 10, use all and say "n = X".
- Show each metric as value, median, and the ratio ("CTR 6.1% vs median 4.8% → 1.27×").
- Note confounders: publish time changes, a Short that went viral, external links, holidays, a title/thumbnail swap mid-test.

## 3. Map retention to the film

```
python3 .claude/skills/post-mortem/scripts/retention_dips.py analytics/NN-slug_retention_7d.csv \
    --srt episodes/NN-slug/10-edit/captions.srt --edl episodes/NN-slug/10-edit/rough-vN_edl.csv --length <seconds>
```
(use the EDL of the version that became `final.mp4`). It reports checkpoints (retention at 0:30, 1:00, 3:00, 6:00, 9:00, 12:00, end), the baseline decay rate, and every **dip** (drops faster than twice the baseline) and **spike** (rewatches) with the narration line and shot on screen. For each dip, write one line of diagnosis: what happened on screen and in the script there (long static shot? explanation without a turn? a promise paid off too early?). For each spike: what people rewatched, and what made it work.

Read the curve against the retention map: did the 0:30–1:00 window hold (promise delivered)? Did the 3:00 and 6:00 turns flatten the slope? How steep was the drop in the last 30 s (ending too slow)?

## 4. Small-sample caution

- **Until videos average 1,000+ views at 7 days, don't write lessons from one video.** Log the observations and batch the analysis every 3 uploads, looking for patterns that repeat.
- A lesson needs either one big effect (≥ 1.5× or ≤ 0.67× median on the relevant metric, with no obvious confounder) or the same direction across 3+ episodes.
- Say how confident you are: **strong** (repeated or large), **tentative** (one episode, plausible), **noise** (don't act).

## 5. Lessons format

Each lesson is one row in `analytics/lessons-log.md`:

| Date | Episode(s) | Finding | Evidence | Rule change | Bot |
|---|---|---|---|---|---|
| 2026-12-01 | 01, 03, 04 | Map-reveal turns at 3:00 hold better than narrated turns | Slope 3:00–3:30 0.6 pp/10 s vs 1.4 on narrated turns (3 eps) | Re-engagement at 3:00 should be a visual map reveal | Writer, Editor |

- **Finding:** one sentence about what happened, not why you think it happened.
- **Rule change:** a concrete instruction the bot can follow next time, or "none — keep watching".
- **Bot:** who acts on it — Scout (topics), Writer (script), Packaging Lead (title/thumbnail), Editor (cut), Shorts Editor (Shorts).
- **Owner style:** if a dip or a gain lines up with a Rule in `bible/owner-style.md` (e.g. the owner's preferred hook form), say so in the lesson with Bot = "Writer + owner". Never edit `owner-style.md`; the owner decides whether the rule stays.
- **Lessons stick because bots read the log at the start of every job** (it's in their skills), not because of messages. Write the Rule change so a bot can follow it cold, with no context.
- A lesson that would change the **bible** (structure, tone, visual system, length, cadence) is routed to the Channel Architect, who proposes it through a bible-change packet. You never edit the bible or another bot's skill.

## 5b. Monetization check (28-day post-mortem only)

Read `.claude/skills/monetization/SKILL.md` and follow its section 1: update `analytics/monetization.md` with the current numbers, check the ladder, pull and code new comments into `analytics/audience-voice.md`, and write an opportunity card only if a rung was crossed or a problem passed the bar. Add the one-line summary for the Showrunner (or "Monetization: no new rung").

## 6. `16-postmortem.md` layout

```markdown
# Post-mortem — Episode NN — [title]
Published: [date/time] · Length: mm:ss · Structure / hook / thumbnail style: …

## 48 h
| Metric | Value | Median (n) | Ratio |
Notes: …

## 7 d
[table] · Traffic sources · Retention checkpoints · Dips & spikes (from the script, with diagnosis) · Shorts

## 28 d
[table] · What changed since 7 d

## Lessons (→ lessons log)
- [confidence] finding → rule change → bot
```

Finish line: the lessons are in the log and the Showrunner has a one-line summary for the next packet ("Ep 01 at 7 d: CTR 1.3× median, AVP 0.9× — dip at 4:10 on a 12 s static shot; 1 tentative lesson for the Editor").
