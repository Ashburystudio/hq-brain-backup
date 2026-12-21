---
name: virality-testing
description: Testing looks, openings and packaging before and after release — the G0 style-test scorecard, the pre-G4 virality check with Higgsfield's Virality Predictor on the cold open and every Short, the YouTube A/B test plan and result, and the calibration log that checks whether the predictor is right. Use when scoring the style test, checking a final cut or Short before G4, or planning or reading an A/B test.
---

# Virality testing

Owned by the Trend & Competitor Analyst. It never edits the work it tests; it measures and reports through the Showrunner.

## 1. G0 style test

Input: `bible/style-test/variant-A/` and `variant-B/`, two 30-second cuts with the same shots, timing and narration.

1. Upload each cut to Higgsfield (`media_upload` → upload → `media_confirm`), then run `virality_predictor` (action `create`, model `virality_predictor`, `medias: [{role: "video", id}]`). Record the scores the dashboard gives (overall, hook strength, attention, retention risk) and the job IDs.
2. Readability: a frame grid every 6 s (`ffmpeg -i cut.mp4 -vf "fps=1/6,scale=480:-1,tile=5x1" grid.png`), then judge at phone size (about 360 px wide). Can you read who is who and what is happening?
3. Consistency: does the style hold across all 8 shots, or drift (into flat cartoon, 3D or photoreal)?
4. Write `bible/style-test/scorecard.md`:

```markdown
# Style test scorecard
| Variant | Predictor overall | Hook | Retention risk | Readable at phone size | Style holds across shots | Credits used | Retries |
Recommendation: A or B — one sentence why.
Where the predictor disagrees with readability or consistency: [say so].
```

The predictor is a second opinion. Readability and consistency matter as much.

## 2. Pre-G4 virality check (`14a-virality-check.md`)

Runs once the final cut and Shorts exist, alongside packaging and QA.

1. Cut the opening: `ffmpeg -ss 0 -t 60 -i 10-edit/final.mp4 -c copy 14a-opening.mp4`. Openings are what the predictor judges best and what loses the most viewers.
2. Run `virality_predictor` on the opening and on the Short candidates in `12-shorts/candidates/` (estimate first: if all of them together would cost more than 10 credits, run the top 4 by pick-sheet score). Write each result into the `predictor` column of `pick-sheet.md` so the owner sees it when picking.
3. Route flags through the Showrunner: a weak hook or high retention risk in the opening goes to the Editor (and the Writer if the words are the problem); Short issues go to the Shorts Editor. **One fix round at most.** The check never blocks G4 on its own: the owner sees the scores in the G4 packet.

```markdown
# Virality check — Episode NN
| Asset | Overall | Hook | Retention risk | Attention | Job ID | Flags |
Recommendation: ship as is / one fix (what, which bot)
```

## 3. A/B test (`17-ab-test.md`)

Planned with the Packaging Lead from `13-package/`.

- **Type:** thumbnail only (default for the first uploads), title only, or title + thumbnail. Up to 3 variants.
- **Make them clearly different:** a different thumbnail style (1 / 2 / 3 from `packaging`) or a different title formula. Near-identical variants take longer and may end with no winner.
- Every variant passes `legal-and-fairness` section 5, and its promise is delivered in the first 60 seconds.
- **Owner steps** (go into the upload kit): YouTube Studio on desktop → the video → A/B Testing → add variants → start. Needs the channel's advanced features (verified account). Runs up to about 14 days; YouTube picks the winner by watch-time share.
- **Result:** when YouTube reports, the owner drops a screenshot into `analytics/NN-slug/`. Record it:

```markdown
# A/B test — Episode NN
Type · started · variants: A (style / title) · B · C
Result: winner · watch-time share A x% / B y% / C z% · YouTube's verdict
Lesson (one line) → Packaging Lead, Analyst, pattern log
```

## 4. Calibration log (`analytics/virality-calibration.md`)

Per episode: predictor scores (opening + each Short) next to the real 7-day numbers (CTR, average view duration, average view percentage, retention at 0:30 and 1:00, Shorts views). Every 5 episodes, write one paragraph: does a higher predictor score go with better real numbers? If not, the Showrunner tells the owner and the check becomes advisory only.

## Rules

- Report the tool's numbers as given, with job IDs. Never turn them into claims like "this will go viral".
- Only our own renders go to the Virality Predictor. Competitor videos are studied through `outlier-teardown` by URL.
- If a predictor run costs credits, log it with `episode.py credits <ep> --add N --note "virality check"`.
