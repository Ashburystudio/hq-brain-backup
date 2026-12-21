---
name: content-learning
description: How 17 turns posted-content numbers into lessons: ledger, weekly note, post-mortems, experiments, mistakes.
---

# Content learning

Every post should teach the studio something, and what is learned must reach the next idea. Be honest about small numbers: most early findings are guesses.

## Files (`results/`)
| File | What | Who writes |
|---|---|---|
| `posts.csv` | One row per posted piece: id (`P-001`), film, series, episode, account, platform, format, date_posted, url, length_s, structure, hook, look, explore, model, credits, robert_min, qa, notes | 17 |
| `metrics.csv` | Snapshots of the platform's numbers per post (`post_id,date_checked,views,reach,likes,comments,saves,shares,profile_visits,follows,link_clicks,inquiries,avg_watch_s,followers`). Blank means unknown | 17 |
| `ig-media.csv`, `fetch-log.csv`, `fetch-last.txt` | Which Instagram post is which ledger row; what each automatic fetch did, and the last run's output | the fetch script |
| `inbox/` | Robert's drops, only for what the fetch can't see or when it is down: exports, screenshots, numbers typed in chat. Processed files move to `inbox/done/` | Robert |
| `weekly/YYYY-WW.md`, `monthly/YYYY-MM.md` | The weekly note and monthly scorecard (`templates/weekly.md`) | 17 |
| `lessons.md`, `experiments.md`, `mistakes.md`, `tags.md` | What we believe and how sure; tests; what went wrong; the label list | 17 |

## 1. Rows and numbers
- **A post gets its row when Robert says it is posted** (or a drop shows a post you have no row for: ask which piece). Fill tags from the film folder: Look and sound line and model from `brief.md`, structure from `script/idea-card.md`, credits from the take log, explore from the idea board. For client films use `content/<week>/<post>/post.md` and the public post only; don't open client files. For clone episodes log the public post and numbers only; never open `clone/`.
- **Numbers arrive by themselves.** A daily task runs `.claude/skills/content-learning/scripts/fetch_instagram.py run` (read-only) and adds snapshots to `metrics.csv` (about day 2, 7, 14, 30). Start each task with `fetch_instagram.py status` and read `results/fetch-last.txt`. If an account says TOKEN, NO_INSIGHTS or NOT SET UP, say so at the top of the weekly note and in the HANDOFF to 15: Robert fixes it (`ops/instagram-numbers-setup.md`). Never ask him for the token or open its file. `UNLINKED` lines are posts it can't match: find the film (date, caption, `post.md`), add the `posts.csv` row, and put the post's link in `url` so the next run links it; if you can't tell, ask Robert.
- **Fallback (his drops):** inquiries, and anything when the fetch is down or an account isn't connected. Read screenshots yourself; add each as a new `metrics.csv` row with the `date_checked` he gives (today if he says nothing). A post whose first numbers arrive after day 14 is shown as `late` and not scored (platforms show totals so far, so it can't be compared). Never fill a blank or estimate. No new numbers: say so in the note.
- **Main numbers** (content plan): Ashbury account = saves per post, plus inquiries. Personal account = saves + shares per post, plus followers. Views are context, not the goal.
- Run `python .claude/skills/content-learning/scripts/results.py check`, then `report`. It compares each post, at its first snapshot 7 to 14 days after posting, with that account's own usual (index 1.0 = usual; WIN at 2.0+, MISS at 0.5 or less) and labels each group by size: under 5 posts = anecdote, 5–29 = early signal, 30+ = pattern.

## 2. Weekly note (one page Robert reads in a minute)
Write `weekly/YYYY-WW.md` from `templates/weekly.md`: what posted; how it did against the usual; what stands out and why we might be seeing it (labeled guesses); **one change to try next week**; **for the idea board** (what to pitch more of, less of, what to explore); numbers still needed. You can't watch the video: read the paper trail (idea card, Shot Cards, `post.md`, QA report, Robert's notes) and say so when it limits the guess.

## 3. Post-mortems (every WIN and MISS)
Five lines in the weekly note or a dated file: what we made · what the numbers say (age, n) · two possible reasons, each labeled a guess, with what in the paper trail points to it · what to keep or stop · the cheapest test that would tell. Also check our side: a QA finding, artifacts, off-model faces, a mismatch with the idea card, a caption or timing problem. Anything that went wrong goes in `mistakes.md`.

## 4. Lessons
`lessons.md` rows: `L-014 · hook · <statement> · n=7, median index 1.4 · early signal · P-003, P-007 · since 2026-12-03 · active`.
- A lesson needs 2+ posts pointing the same way. Label it by size. It is advice for the idea board and 10's captions, not a law.
- Retire it when evidence flips (status `retired` plus why); never delete.
- **Robert's instructions and `taste/taste-profile.md` outrank lessons** (AGENTS.md §2). When data and his taste disagree, show both in the weekly note and let him decide; log his decision.
- Explore pieces are judged on what they taught and what they cost, not on their index. Write a finding line for each, even a flop: "tried X; saw Y; keep or drop".

## 5. Experiments
`experiments.md`: one variable, written **before** posting: hypothesis, the change, the posts that test it (at least 3 per side; say so if the calendar can't give that), the number that decides, the rule for deciding, then the result (adopt, drop, or inconclusive). You propose; Robert approves like any idea; 05 carries the experiment id on the pitch card.

## 6. Mistakes
`mistakes.md` rows: date · piece · what went wrong · found by (Robert, QA, audience, numbers) · cost (credits, rounds, minutes) · fix · repeat? Sources: `taste/corrections.csv`, `qa/` reports, take logs (rejected takes, credits per finished second), result flags. A repeat of a logged mistake means a rule failed: say so and propose a stronger one.

## 7. Monthly scorecard
Per account: posts, median index, saves (and shares) per post; explore pieces and what they taught; credits per finished second; Robert's minutes per piece; corrections per job and prediction hit rate (`taste/autonomy.md`); QA average; lessons promoted and retired; repeated mistakes; the trend against the last three months. End with up to three proposals, each a patch (file, old text, new text), the evidence and its label. 15 applies a patch only after Robert says "confirmed".

## 8. Who gets what
- **05:** "For the idea board" before each pitching round. **10:** caption, hook and timing lessons (tag `10`). **15:** the one change, and the weekly rows from `results.py content-rows` for the `results` message to Business (12 appends them to `analytics/content.csv`). **14** can read `results/` for the clone's weekly row. A lesson that needs outside evidence ("is it only us?"): ask 15 to ask 16.

## Honesty rules
Blank is unknown. A difference is not a cause; name n. Don't chase views against Robert's taste. Don't call a lesson a pattern under 30 posts. Never log in anywhere, post, or contact anyone. The fetch script is the only thing that uses the token.
