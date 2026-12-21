# G0 style test, part 3 — lock test for I, A, F and G (brief for Production, Editor and the Analyst, via the Showrunner)

**Question:** parts 1–2 were generated cold (text only, no references), so drift is expected. Does each finalist style **hold** once it's locked the way real episodes will be: an exact face rule, a character reference, and cut-outs?
**Finalists:** **I — Noir round-heads**, **A — Ink noir**, **F — Cinematic digital comic** and **G — Flat vector**. Run all four the same way.
**Credit cap: 55** for all four (about 12 per style plus retries). `estimate_image_cost` first; `folder_id` from `ops/higgsfield.json` on every generation; save every file with `fetch_media.py`; log every `job_id`; check `transactions` after each batch. No video credits.

## 1. The face rule (paste into every prompt for that style)
- **I:** every person, including every member of a crowd and every background figure, has a perfectly round, smooth head with no nose and no hair detail beyond a simple cap shape; eyes are two small solid dots (or round glasses with dot pupils); emotion is carried only by thick ink eyebrow strokes and a single-line mouth; no realistic faces anywhere, no blank faces, no stick figures.
- **G:** every person, including every member of a crowd, has a perfectly round flat head with a thick even outline; eyes are two small dots; emotion is carried by simple line eyebrows and a single-line mouth; flat colour only, no shading on faces; no blank faces, no stick figures, no realistic faces.
- **F:** every person has the same cel-shaded comic face language: two-tone shading with hard shadow edges, film-style lighting with one warm key and a cool fill, serious adult proportions; no photoreal skin texture; background figures simplified but drawn as people with faces.
- **A:** every person has the same illustrated ink-noir face language: strong jaw lines, heavy brow shadow, cross-hatched shading; serious adult proportions; no photoreal skin; background figures simplified but still drawn as people with faces.

## 2. Character reference (per style)
Generate one **executive archetype** sheet: front, three-quarter and side views, plus three expressions (calm, furious, shocked), on a plain light-grey background, in that style with its face rule. Create a Higgsfield reference element from it (`manage_reference_elements`). Save to `lock-test/<code>/sheet.png`.

## 3. Re-run the two hardest shots with the reference
Using the element (`<<<element_id>>>`) and the face rule:
- **Shot 1 Face** (same description as BRIEF.md).
- **Shot 3 Crowd** (same description), adding: "every trader follows the face rule exactly; same character design language as the reference".
Save `lock-test/<code>/shot-1.png`, `shot-3.png`. One retry each if the face rule is broken.

## 4. Cut-out
Generate the executive full figure (head to toe, standing, arms crossed) on a plain flat light-grey background, then `remove_background`. Save `lock-test/<code>/exec-cutout.png` (transparent). Check: no grey halo, nothing cropped.

## 5. Layered motion shot (Editor, zero credits)
Write `lock-test/<code>/shotlist.md` with one LAYERED shot (format in `shot-design` section 9): background `bible/style-test/<code>/shot-2.png` (the factory), layer `lock-test/<code>/exec-cutout.png` (depth 0.7, x 0.68, y 1, h 0.7, enter right, idle breathe), camera push-in, FX dust and vignette, 5 s. Render it with `edit-and-finish/scripts/render_motion.py` (first time: `npm install` in `edit-and-finish/remotion`) and save `lock-test/<code>-layered.mp4`. Use a minimal `timing.json` with one 5-second block if needed. If Remotion won't install or render, report the exact error; don't work around it.

## Deliver
`lock-test/contact-sheet.png` (one row per style: sheet, shot 1, shot 3, cut-out) + the four layered MP4s + credits used.

## Then (Trend & Competitor Analyst)
Add a "Lock test" section to `scorecard.md`, for each style:
- **Face-rule hold:** in the crowd shot, count the people who follow the face rule vs. those who don't (e.g. 23/25).
- **Match to the reference:** does shot 1 look like the same design as the sheet?
- **Cut-out quality:** clean edge, no halo, usable as a layer.
- **In motion:** does the layered shot look intentional and premium, or cheap?
Then rank all four and recommend one, with the reason in two lines. Note F's risk of looking like the lane's polished cinematic channels and G's of looking like the many round-head explainer channels.
