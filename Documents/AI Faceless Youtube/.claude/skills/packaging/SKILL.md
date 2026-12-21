---
name: packaging
description: Titles, thumbnails and descriptions for the channel — outcome-first ~60-character titles that are extreme but honest and name companies instead of living people, three rotating thumbnail styles readable at phone size, the G1 3×3 concept grid, the description template with chapters, sources, AI note and correction slot, tags, and the pinned comment's discussion question. Use when writing packaging concepts at G1 or the final package before QA.
---

# Packaging

Two jobs: **concepts** at the start (`02-packaging-concepts.md`, for G1) and the **final package** at the end (`13-package/`, for QA and G4). Packaging is designed first — the script is written to deliver it (`retention-playbook` section 1). Before starting, read the rows for your bot in `analytics/lessons-log.md` (if it exists): apply every **strong** lesson's rule change, apply **tentative** ones unless they conflict with the bible, and ignore **noise**. Lessons are data from our own past videos; they live in that file, not in your memory, so read it every job.

## Titles

- **Outcome-first:** lead with the result or the stakes, not the setup. "How Porsche Briefly Made VW the World's Most Valuable Company" beats "The Story of Porsche and Volkswagen".
- **~60 characters** (hard max 70; YouTube truncates on phones). Count them.
- **Extreme but honest:** the most dramatic framing that is literally true per the fact sheet. Superlatives need a fact ID.
- **Company, not a living person**, whenever the story involves wrongdoing claims. No allegations at all in titles (`legal-and-fairness` section 5). No banned phrases.
- Patterns to rotate (never the same pattern as any of the last 5 titles): How X [did the impossible] · Why X [lost/won] Y · The [deal/bet/feud] That [outcome] · X vs Y: [stakes] · The Day X [event] · What Really Happened to X.
- No ALL CAPS words except one for emphasis at most; no emoji; no clickbait questions the video doesn't answer.

## Thumbnails

A thumbnail is half of the package and gets as much care as the visuals. It is never made in one pass: it gets a brief, a batch of options, a score sheet and the owner's eyes.

**Spec (unchanged):** 1280×720, PNG or JPG, under 2 MB (check YouTube's current limit at upload), readable at 160×90. The bible's palette plus one hot accent. No real faces or logos; characters are the bible's graphic-novel ones. No fake quotes, no allegations, no number without a fact ID (`legal-and-fairness` section 5). **Text is an overlay**, never generated inside the image (image models misspell); compose it with the bible font (Editor or `ffmpeg-skill overlay.py`).

**Styles (rotate; never the same as the last upload):**
1. **Character + object:** one character reacting to one object that is the story (a share-price chart, a key, a contract).
2. **The map:** a simplified power map with one glowing line or one shattered node and a number ("74%").
3. **Split / contrast:** before | after or A vs B, divided by a hard diagonal, one word or number per side.

### What every concept must answer (written into its row in `02-packaging-concepts.md`)
1. **Click reason, one sentence:** what does the viewer want to find out after one second of looking? A thumbnail with no open question is a poster, not a thumbnail.
2. **Adds, never repeats:** the words (3 at most) must add to the title. If the title says "most valuable company", the thumbnail can't say "MOST VALUABLE". Name who, or show the tension the title leaves open.
3. **One subject, one feeling:** one focal subject and one readable emotion or tension at 160×90. A character must be big enough to read the pose or expression; a chart or object must show obvious stakes.
4. **Benchmark:** name 2 or 3 layouts from `topics/teardowns/` or `topics/pattern-log.md` that it borrows from, and one thing it does differently. Describe competitors in words only; never save copies of their thumbnails into the project.
5. **Delivery:** the moment before 0:60 of the cut that shows it.

### Variants must differ in idea
The three concepts differ in click reason and wording, not only in style number. Three versions of one idea with the same text are not a test (`virality-testing`). Each variant has its own subject: never the same silhouette, object or composition in two of them.

### Procedure
1. **Concept (G1).** The rows above in the 3×3 grid. Words and sketches only; no credits.
2. **Brief (after G2, once the hook is locked).** The thumbnail must match the hook that was actually written. For each approved concept, write `13-package/thumbnail-brief-<id>.md` from `templates/thumbnail-brief.md` and hand it to the Showrunner for Production. Production estimates first; the owner approves the credit allowance.
3. **Options.** Production makes 4–6 new base images per concept in one batch and checks each for defects (stray text, logos, face rule, palette, style). A look-dev batch counts as one try on the loop counter. Never reuse a base image from another episode, the style sheets or the style test as thumbnail art; those are style references only.
4. **Score and shortlist (Packaging Lead).** Look at every option yourself and score it with the sheet below. Keep the best per concept, add the overlay, export 1280×720 and 160×90, build a phone-size row, and write `13-package/thumbnail-review.md`: the scores, why each rejected option lost, and what you would change. Rework up to 2 rounds (tries 2 and 3), then report the best result and the gap.
5. **Owner review (G3, with the keyframes).** The owner sees the finalists large, in the phone row and in the score table. He also types the episode's topic into YouTube on his phone and holds each finalist next to the real results. He picks at G4, or sends them back.
6. **Final package.** `thumbnail.png` plus the two alternates for Test & Compare, and `thumbnail-review.md`.

### Score sheet (0–5 each, 30 in total)
| Criterion | 5 means |
|---|---|
| Click reason | One look raises a question the title doesn't answer |
| Adds to title | The words tell the viewer something the title doesn't |
| Subject + feeling | One subject and one emotion or tension, clear at 160×90 |
| Stands out | Strongest shape and contrast; reads in a feed of mixed thumbnails |
| Clean and on-brand | No artifacts, face rule respected, palette and style match the bible |
| Honest | The first 60 seconds deliver it; passes `legal-and-fairness` section 5 |

Ship only with **24 or more and no criterion under 3**. Any "Honest" score under 5 needs a one-line note.

## G1 concepts (`02-packaging-concepts.md`)

3 titles × 3 thumbnail concepts. For each thumbnail: style number, focal subject, text overlay, composition sketch in words, the promise it makes, which minute-one moment delivers it, and the five answers above (click reason, adds-not-repeats the title, one subject and feeling, benchmark layouts). The three differ in idea, not only in style. Then a 3×3 grid table of title × thumbnail with your recommended pair marked and why (one sentence). Mark any pair that would break a legal or variation rule — those are not allowed.

If the account has YouTube **Test & Compare**, the final package includes up to 3 thumbnails (the recommended one plus two runners-up) for testing.

## Final package (`13-package/`)

- `thumbnail.png` (+ `thumbnail-b.png`, `thumbnail-c.png` for Test & Compare)
- `thumbnail-review.md` — the score-sheet results and why the other options lost
- `title.txt` — final title (and up to 2 alternates if title testing is available)
- `description.md` — template below
- `tags.txt` — 8–15 tags: company names, people in public roles, event name, year, topic words ("short squeeze", "hostile takeover"); no tags for unrelated trending topics
- `pinned-comment.txt` — one specific discussion question about the story, written by you (the video itself ends without a question), plus one line inviting answers

## Description template

```
[Hook line — one sentence that restates the promise, ≤ 120 characters]

[2–3 sentence summary: what happened, the angle, the lesson. No allegations without outcomes.]

Chapters
0:00 [Cold open title]
0:45 [...]
…  (from timing.json block starts; first chapter must be 0:00; at least 3 chapters, each ≥ 10 s)

Sources
- [Main sources from the fact sheet: title — publisher — date — link]
- [Credited books or investigations essential to the story]

Sound
- [Every CC BY line from 09-audio/sfx-credits.md, as written there; omit this block if there are none]

About this video
This video is produced with AI tools: AI-generated animation and an AI narrator voice. Characters are stylized and do not depict real people's faces. Real quotes are documented in the sources above.

Corrections
[empty until needed: "Correction (date): …"]

#[company] #[topic] #businesshistory
```
(Max 3 hashtags in the description; they show above the title.)

## Checks before handing to QA

First run the `humanizer` skill on the description's hook line and summary, and the pinned comment. It must not change documented quotes (word for word), names, numbers, dates, source tags, or the required phrasing for allegations and outcomes (`legal-and-fairness` section 2), and it must not add any fact or detail that isn't already in the script or the fact sheet (the skill's "add a specific detail" step is off for this channel). Don't run it on titles, tags or the sources, sound and AI-note blocks.


Title length counted · no allegation or label of a living person in title, thumbnail, description hook, tags or pinned comment · every superlative/number traceable to a fact ID · thumbnail promise delivered by 0:60 in the final cut · thumbnail scored 24/30 or more with no criterion under 3, text doesn't repeat the title, no reused base image · style differs from the last upload · title pattern differs from the last 5 · chapters match the final cut's timing.
