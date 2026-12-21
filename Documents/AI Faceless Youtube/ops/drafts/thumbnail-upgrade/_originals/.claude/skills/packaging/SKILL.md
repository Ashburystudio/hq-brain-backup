---
name: packaging
description: Titles, thumbnails and descriptions for the channel — outcome-first ~60-character titles that are extreme but honest and name companies instead of living people, three rotating thumbnail styles readable at phone size, the G1 3×3 concept grid, the description template with chapters, sources, AI note and correction slot, tags, and the pinned "your turn" comment. Use when writing packaging concepts at G1 or the final package before QA.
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

Spec: **1280×720**, PNG or JPG, under 2 MB (check YouTube's current limit at upload), readable at 160×90.

- **One focal subject**, ≤ **3 words** of text, high contrast, the bible's palette plus one hot accent. No real faces or logos; characters are the bible's graphic-novel ones. No fake quotes.
- **Text is added as an overlay, never generated inside the image** (image models misspell). Base image: request it from Production (via the Showrunner) as a 16:9 keyframe with empty space where the text goes; compose text with the bible font (Editor or `ffmpeg-skill overlay.py`).
- Three styles, rotated (never the same as the last upload):
  1. **Character + object:** one character reacting to one object that is the story (a share-price chart, a key, a contract).
  2. **The map:** a simplified power map with one glowing line or one shattered node and a number ("74%").
  3. **Split / contrast:** before | after or A vs B, divided by a hard diagonal, one word or number per side.
- Test: at 160×90, can you tell what it's about in one second? Is the promise something the first 60 s will show?

## G1 concepts (`02-packaging-concepts.md`)

3 titles × 3 thumbnail concepts. For each thumbnail: style number, focal subject, text overlay, composition sketch in words, the promise it makes, and which minute-one moment delivers it. Then a 3×3 grid table of title × thumbnail with your recommended pair marked and why (one sentence). Mark any pair that would break a legal or variation rule — those are not allowed.

If the account has YouTube **Test & Compare**, the final package includes up to 3 thumbnails (the recommended one plus two runners-up) for testing.

## Final package (`13-package/`)

- `thumbnail.png` (+ `thumbnail-b.png`, `thumbnail-c.png` for Test & Compare)
- `title.txt` — final title (and up to 2 alternates if title testing is available)
- `description.md` — template below
- `tags.txt` — 8–15 tags: company names, people in public roles, event name, year, topic words ("short squeeze", "hostile takeover"); no tags for unrelated trending topics
- `pinned-comment.txt` — the "your turn" question from the script, word for word, plus one line inviting answers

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


Title length counted · no allegation or label of a living person in title, thumbnail, description hook, tags or pinned comment · every superlative/number traceable to a fact ID · thumbnail promise delivered by 0:60 in the final cut · style differs from the last upload · title pattern differs from the last 5 · chapters match the final cut's timing.
