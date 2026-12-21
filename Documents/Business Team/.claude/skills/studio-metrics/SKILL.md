---
name: studio-metrics
description: Costs, pricing memos, content/outreach/clone numbers, weekly report, summarize script.
---

# Studio metrics

Calculate with code, never in your head. Every rate shows its sample size.

## Files
| File | Columns | Who writes |
|---|---|---|
| `analytics/film-costs.csv` (from the Studio's `costs` messages) | `film,type,category,finished_seconds,shots,image_credits,video_credits,sound_credits,other_cost_usd,robert_hours,bot_sessions,start,g3_date,notes` | 12, at S12 close-out |
| `analytics/content.csv` | `date,account,platform,post_slug,type,views,saves,shares,comments,profile_visits,link_clicks,inquiries,followers_after` | 12, from the Studio's weekly `results` message (17 gets the numbers from Instagram by script; same columns), or numbers Robert pastes |
| `pipeline/crm.csv` | see sales-pipeline | 03 |
| `analytics/clone.csv` | the Studio's weekly `clone-week` rows | 12 |

## Summarize script
```
python .claude/skills/studio-metrics/scripts/summarize.py            # whole studio
python .claude/skills/studio-metrics/scripts/summarize.py --since 2026-11-01
```
Reports: credits and cost per film and per finished second (average of the last 3 films), outreach reply rate by headline version with sample sizes, and content totals per account. Paste its output into the weekly report.

## Estimates
G1 credit estimates are made by the Studio (generation-runs skill). If Robert asks Finance for a budget view, use the averages from `analytics/film-costs.csv` and say how many films they rest on.

## Pricing memos (Robert decides; nothing public until he does)
Three anchors, each shown separately:
1. **Floor:** real cost (credits converted to dollars at the plan rate + Robert's hours × his target hourly rate) × 1.5.
2. **Market:** what comparable studios charge, only from sources 01 finds and cites. If nothing is found, say so; don't guess.
3. **Value:** what a film is worth to the client's launch, framed as the cost of the alternative (a traditional shoot), with sources.
Then 2–3 tier options (for example one hero film; hero + 3 social cuts; monthly retainer), each with margin at the floor.

## Weekly report (`analytics/weekly-YYYY-MM-DD.md`)
Sections: Films (shipped, cost vs cap) · Outreach (sent, replies, calls, by headline) · Content (per account: posts, saves, shares, profile visits, inquiries) · Clone (from `analytics/clone.csv`: followers, Robert's minutes, autonomy level) · One thing to repeat · One thing to cut.

## Honesty rules
- A difference isn't a cause. "B got 3 replies from 20 and A got 1 from 20: too few to call" is the right tone.
- Under 30 data points, say "early signal."
- Never fill a missing number with an estimate unless it's labeled as one.
