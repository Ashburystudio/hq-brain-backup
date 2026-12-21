---
name: topic-scoring
description: How the Scout finds and ranks business-history stories — outlier math (views ÷ channel median), demand signals, the fit rubric, a 100-point score card, prior-coverage and structure-rotation checks, and the weekly backlog and topic-card formats. Use when building the weekly topic backlog or writing the chosen topic card.
---

# Topic scoring

Goal each week: **10 scored topics that pass the safe-story filter** in `topics/backlog.md`, best first. Anything that fails `legal-and-fairness` section 0 is dropped before scoring and never shown to the owner (log it in one line at the bottom of the backlog so it isn't re-proposed).

## 1. Find candidates (aim for 25–30, score the best 10)

| Source | How | What you're looking for |
|---|---|---|
| **Outlier videos** | `scripts/yt_outliers.py` (needs `YT_API_KEY`), queries like "hostile takeover history", "family business feud", "how X lost Y" | Business-history videos with views ≥ 3× their channel's median |
| **Retold stories** | Web search for the same story told by 3+ creators or outlets | Proven demand; also the competition to beat |
| **Unanswered comment questions** | Comments on outlier videos ("but what happened to...?", "why didn't they...?") | A gap our angle can fill |
| **Search interest** | Web search autocomplete/related questions for the company + "story / scandal / takeover / feud" | Ongoing curiosity, not a one-day spike |
| **Anniversaries & news hooks** | Round anniversaries (10/25/50 years) in the next 4–8 weeks; a company in today's news whose history explains it | Timeliness (never live-market situations — banned topic 6) |
| **Lessons log** | `analytics/lessons-log.md` | Topic types, structures and hooks that worked or failed for us |

### Outlier math

`outlier ratio = video views ÷ median views of that channel's last 30 uploads` (exclude Shorts and anything under 7 days old).
- **≥ 3×** = outlier. **≥ 10×** = strong outlier.
- One outlier on a small channel is weaker evidence than three outliers on the same story across channels. Record every example: title, channel, views, median, ratio, upload date.

```
python3 .claude/skills/topic-scoring/scripts/yt_outliers.py "porsche volkswagen short squeeze" --max 25 --cache topics/yt-cache.json
```

### YouTube API data rules (the key is the owner's; breaking these can cost the channel its API access)

- **30-day rule.** Anything that came from the API (views, medians, ratios, titles, channel names) may be kept at most 30 days. Every API row carries `"source": "youtube-api"` and `"retrieved"`; every API table or line in a markdown file sits between `<!-- yt-api retrieved: YYYY-MM-DD -->` and `<!-- /yt-api -->` (`yt_outliers.py` and `score_topic.py` write these markers themselves). When you copy outlier evidence into a topic card or fact sheet, keep the markers around it.
- **Purge weekly** (and before every upload): `python3 .claude/skills/topic-scoring/scripts/yt_purge.py topics episodes --apply`. It deletes expired API rows and marked sections (the one allowed deletion, owner decision 2026-11-19: `yt_purge.py` may delete expired YouTube API data older than 30 days, marked `source: youtube-api`, and nothing else), and exits 1 if it finds YouTube numbers written without markers — mark or remove them. `score_topic.py` ignores rows older than 30 days and says so; re-run `yt_outliers.py` for fresh numbers.
- **Never** scrape YouTube pages, make extra API keys or projects to get more quota, or put the key in any file. The key lives only in the `YT_API_KEY` environment variable.
- **Outlier ratios are a derived metric.** YouTube allows custom ratios for analytics only after the owner accepts its derived-metrics amendment (API contact form → "Analytics & Reporting"). Until the owner confirms that's done, treat it as an open item and mention it in the weekly backlog note; don't publish or share the ratios outside the team.
Without an API key, collect views and a channel median by hand from the channel's videos page (note "manual, approximate"), or score Outlier strength 0 and say so.

## 2. Score card (100 points)

| Group | Criterion | Points | Scoring guide |
|---|---|---|---|
| **Demand (40)** | Outlier strength | 15 | best ratio ≥10× and 2+ examples = 15; ≥10× = 12; 5–10× = 9; 3–5× = 6; <3× = 2; no data = 0 |
| | Unanswered questions | 10 | 3+ distinct recurring questions = 10; 1–2 = 5; none = 0 |
| | Search interest | 10 | steady multi-year interest = 10; moderate = 6; niche = 2 |
| | Timeliness | 5 | anniversary or news hook in 4–8 weeks = 5; loose = 2; none = 0 |
| **Fit (40)** | Structure fit | 6 | maps cleanly onto heist / rivalry / dynasty / autopsy |
| | Story material | 10 | a protagonist who wants something, real opposition, and 3+ dated, documented moments that can be told as scenes (statements, votes, rulings, price days, quotes on record) = 10; some = 5; only numbers and outcomes = 0 |
| | Power-map potential | 8 | 4–10 nodes, clear ownership/board/money/control shifts, a decisive moment on the map |
| | Visual potential | 6 | iconic places, objects, moments that 2D animation can show (no real faces needed) |
| | Lesson strength | 5 | how control worked in this story can be explained clearly with real mechanisms (thresholds, share classes, blocking stakes) |
| | Company recognisability | 5 | household name = 5; known to business fans = 3; obscure = 1 |
| **Angle (20)** | Packaging promise | 10 | a title + thumbnail you can picture right now, extreme but honest |
| | Gap vs existing coverage | 10 | clear thing the top videos miss or get wrong = 10; partial = 5; saturated = 0 |

Hard gates (fail any = not in backlog): safe-story filter; not covered by our channel; not a banned topic.
Soft gate: **structure rotation** — a topic with the same structure as the last uploaded episode can stay in the backlog but is flagged and can't be the next pick.

Score with the script so totals and flags are consistent:

```
python3 .claude/skills/topic-scoring/scripts/score_topic.py topics/candidates.json --last-structure heist --covered-file topics/covered.txt > topics/backlog.md
```
`topics/candidates.json` format is in `references/candidates-example.json`. `topics/covered.txt` holds one covered story slug per line (the Scout keeps it current from `episodes/`).

## 3. Backlog format (`topics/backlog.md`)

The script writes the ranked table. Under it, one 3-line block per topic: the one-sentence story, the outlier evidence line, and the proposed angle. At the bottom: "Dropped by filter: [topic — reason]".

## 4. Chosen topic card (`episodes/NN-slug/01-topic.md`)

```markdown
# [Working title]
Score: NN/100 (Demand NN · Fit NN · Angle NN)   Structure: [x]   Type: [evergreen / what actually happened / what if]
Story in one sentence: ...
Why now: ...
Outlier evidence: <!-- yt-api retrieved: YYYY-MM-DD -->[title — channel — views / median = ratio×], ...<!-- /yt-api -->
Unanswered questions we answer: ...
Proposed angle: [what we show that the top videos don't]
Power map sketch: [nodes; the decisive shift]
Wow moment candidate: ...
Lesson: ...
Safe-story filter: Resolved ✓ (matters + outcome + date checked) · Documented ✓ · Business ✓ · Past ✓ · No litigants ✓ · No conspiracy magnet ✓
Known risks: ...
```
