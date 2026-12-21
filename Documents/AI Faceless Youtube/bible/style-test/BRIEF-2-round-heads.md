# G0 style test, part 2 — round-head 2D characters (brief for Production, via the Showrunner)

**Goal:** test 5 simple 2D styles where people have round heads, against the 6 graphic-novel styles in `BRIEF.md`. Images only: no video, no animation, no narration.
**Credit cap: 40** for this part (on top of part 1's 60). Run `estimate_image_cost` before the batch and stop and ask before going over.
**Order:** finish part 1 (styles A–F, including re-downloading any image that isn't a real file) before starting this.

## Rules
- Everything in `BRIEF.md` → Rules still applies (fictional characters only, no logos or real brands, no text in images, max 2 tries, log every generation in `bible/style-test/generation-log.csv`), **except the "never cute" line**: these styles are simple and round, but the tone stays adult. Business suits, serious expressions, dramatic moments. No baby proportions, no big sparkly eyes, no kids'-show look.
- Round heads only work if the characters can still show emotion: give every style a clear way to show expression (eyebrows, mouth line, posture).
- Don't copy the look of Business Casual, MagnatesMedia or any other channel, artist or show. Describe styles in plain visual terms only.
- Same model as part 1. Save every file only with `generation-production/scripts/fetch_media.py`. A file counts only when the script prints `OK`. **Never write a placeholder file.**

## The 5 styles
| Code | Style | Palette |
|---|---|---|
| G | **Flat vector:** perfect circle heads, dot eyes, simple eyebrows, no nose, thick even outlines, flat colour, clean geometric backgrounds | navy #0E1A2B, cream #F2E8D5, brass #C9A227, red #B3202A |
| H | **Paper cut-out:** round heads and bodies cut from textured paper, layered with soft drop shadows, slight handmade unevenness | kraft brown, off-white, charcoal, one teal accent |
| I | **Noir round-heads:** circle-head characters, but lit dramatically: hard shadows, ink hatching, halftone texture. Simple characters in a serious, moody world | black, parchment #F2E8D5, oxblood #A3262A, brass #C9A227 |
| J | **Isometric diorama:** small round-head figures in detailed isometric scenes (factories, offices, trading floors) seen from above at an angle, like a model city | soft greys, white, one strong accent per scene (amber or red) |
| K | **Mid-century print:** round heads, 1950s printed look, limited flat palette, grain and slight misregistration, angular furniture and buildings | cream, black, mustard #E3A82B, teal #2E6E6A, red #B3202A |

## The 4 test shots (same as part 1, so the styles compare fairly)
1. **Face:** close-up of a fictional executive at night, lit by red trading screens, serious expression.
2. **Scale:** enormous factory complex at dawn, one small car in the foreground.
3. **Crowd:** trading floor in chaos, many traders, papers in the air.
4. **Symbol:** chessboard, a small knight cornering a much larger king, dramatic side light, empty space on one side (thumbnail test). If the style has characters in this shot, give them round heads too.

All 16:9. No text anywhere in the images.

## Deliver
- `bible/style-test/<code>/shot-1.png … shot-4.png` for G–K (20 images).
- `bible/style-test/contact-sheet-2.png`: all 20 in a grid, one row per style, labelled with the style code.
- Credits used for part 2.

## Then: the virality check
The Trend & Competitor Analyst adds G–K to `bible/style-test/scorecard.md` with the same 6 scores as A–F (phone size, thumbnail test, faces, consistency, stands out, production risk) plus one more for this part:
- **Click appeal:** put shot 4 of each style next to the current top thumbnails from the watch-list channels at 160×90. Which ones would get the click? Note which styles already dominate the lane (too similar = harder to stand out).

Then it ranks all 11 styles (A–K) together and recommends the **top 2 overall**, with one line each on why.

The Virality Predictor needs video, so it isn't used on these stills. If the owner wants it, the follow-up is the optional motion test below. Don't run it without the owner's approval.

## Optional, owner approval only: finalist motion test
After the owner picks the top 2 at G0: for each finalist, one 5-second 480p draft clip animating shot 4 (or shot 2), with a cost estimate first. The Analyst runs the Virality Predictor on both and adds the results to the scorecard. It's a weak signal: a 5-second silent clip isn't a real opening. The real virality check is the pre-G4 one on the first 60 seconds of episode 1.
