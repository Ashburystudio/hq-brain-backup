---
name: competitor-watch
description: How the Trend & Competitor Analyst tracks who is winning in the business-story lane every week — the watch list, outlier pulls with yt_outliers.py, the pattern log, the gap list and the weekly trend report the Scout and Packaging Lead read first. Use when building the weekly trend report or checking what competitors are doing right now.
---

# Competitor watch

Output every Monday, before the Scout builds the backlog: `topics/trend-report-YYYY-Www.md`.
Maintained files: `topics/watch-list.md`, `topics/pattern-log.md`.
Done when the report is written and the Showrunner has passed it to the Scout and Packaging Lead.

## 1. Watch list (`topics/watch-list.md`)

20 channels. Starting list: MagnatesMedia, Business Casual, ColdFusion, Modern MBA, Company Man, Logically Answered, Wall Street Millennial, How Money Works, James Jani, FINAiUS, Moconomy, fern, Economics Explained, PolyMatter, Wendover Productions, Rivalry Files (small, same angle), plus up to 4 channels the weekly pulls surface.

Per channel: name, channel ID, format (animated / stock / cinematic), typical length, upload cadence, median views of the last 10 long uploads, last upload date, notes.
- Refresh medians monthly.
- Dormant leaders stay on the list: their audience is the target.
- Replace a channel only when it hasn't produced a 3x outlier in 6 months.

## 2. Weekly pull

- Run `topic-scoring/scripts/yt_outliers.py` for 8–12 lane queries with `--recent 30 --min-ratio 3 --cache topics/yt-cache.json`. Example queries: "business documentary", "hostile takeover story", "short squeeze history", "family dynasty business", "rise and fall of", "corporate rivalry", "how [company] lost".
- Add each watch-list channel's newest long uploads (search by channel name, or the owner's outlier tool if one is connected).
- Long-form only. **3x** the channel median = outlier, **10x** = breakout.
- Quota: one run of 25 results is roughly 150–250 of the 10,000 daily units. Stay under 25 runs a week.
- Keep the script's `yt-api` markers on every table so `yt_purge.py` can enforce YouTube's 30-day rule.

## 3. Pattern log (`topics/pattern-log.md`)

One row per 3x+ video: date retrieved, channel, title, **title formula** (abstracted, e.g. "The [adjective] History of [famous brand]"), thumbnail layout (focal subject, words on it, colours, emotion), topic type, structure guess (heist / rivalry / dynasty / autopsy), length, ratio.
A pattern seen 3+ times in 30 days is a **hot pattern**.

## 4. Gap list

Stories the audience clearly wants (retold across channels, or a breakout with no follow-up) that nobody has told with at least one of: animation, an explanation of how control actually works, or the power-map angle. Each gap becomes a one-line story idea and must pass the safe-story filter (`legal-and-fairness` section 0), or it is dropped.

## 5. Report format

```markdown
# Trend report — YYYY-Www   (data retrieved YYYY-MM-DD)

## Breakouts this week (10x+)
| Channel | Title | Views | Ratio | Why it worked (one line) | Teardown? |

## Hot patterns (3+ in 30 days)
- [title formula / thumbnail layout] — seen in [channels]

## Gaps worth a topic
- [story] — why now — safe-story filter: pass — suggested structure

## For the Packaging Lead
- 3 title formulas and 2 thumbnail layouts to try, already adapted to our legal rules

## Watch-list changes
```

Breakouts in our lane get a teardown with `outlier-teardown`, at most 3 a week.

## Rules

- Every number carries its retrieval date. Never invent views or ratios; anything not from the API or the owner's tool is marked "est." with its source.
- Patterns only. The report never pastes competitor scripts or transcripts.
- Adapt every hot pattern through `legal-and-fairness` before passing it on: no labels on named people ("scammer", "idiot"), no conspiracy framing ("the secret company that owns everything").
- **Never delete anything.** No `rm`, `del`, `rmdir`, `Remove-Item` on project files or folders, even ones that look stray: move them into `_to_delete/` (keeping their path in the name) and say so in the report; the owner empties it. One exception, owner decision 2026-11-19: `yt_purge.py` may delete expired YouTube API data (older than 30 days, marked `source: youtube-api`), and nothing else.
