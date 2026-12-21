# G0 style test — images only (brief for Production, via the Showrunner)

**Goal:** pick the channel's art style from still images. No video, no animation, no narration for this test.
**Credit cap: 60.** Stop and ask before going over.

## Rules
- Fictional, generic characters only. No real people, no real faces, no likeness of anyone.
- No logos, brand marks, real newspaper mastheads or exchange names. Cars are generic silhouettes.
- Don't imitate any named artist, comic, film or franchise. Describe the style in plain visual terms only.
- Every style must read as serious and adult: never cute, chibi or kids' cartoon.
- One try per image. Retry only if an image fails the continuity checks (text or logos in the image, realistic face, wrong style); max 2 tries.
- Model: nano_banana_2_1 (or the current best for style consistency). Use free unlimited generations if the account has them.
- Log every generation in `bible/style-test/generation-log.csv`.

## The 6 styles
| Code | Style | Palette |
|---|---|---|
| A | **Ink noir:** heavy black inks, hard shadows, cross-hatching, halftone texture, high contrast | navy #0E1A2B, parchment #F2E8D5, brass #C9A227, oxblood #A3262A |
| B | **Painted graphic novel:** painterly brushwork, soft dramatic light, visible brush texture | forest #1E3B2F, ivory #F5F0E6, antique gold #B8963E, burgundy #6D1A36 |
| C | **Clean line:** uniform clean outlines, flat colour, detailed backgrounds, no hatching | 5 colours of your choosing, cool and restrained |
| D | **Engraving:** fine engraved line work like an old banknote or etching, cross-hatched shading | cream paper, sepia ink, one accent red #B3202A |
| E | **Screenprint poster:** bold flat shapes, 3–4 colours, slight misregistration and grain | cream #F7EFDF, black #141414, mustard #E3A82B, red #B3202A |
| F | **Cinematic digital comic:** cel-shaded, dramatic film lighting, rich shadows, one saturated accent | dark teal base, warm skin tones, amber accent |

## The 4 test shots (same for every style)
1. **Face:** close-up of a fictional executive at night, lit by red trading screens, serious expression.
2. **Scale:** enormous factory complex at dawn, one small car in the foreground.
3. **Crowd:** trading floor in chaos, many traders, papers in the air.
4. **Symbol:** chessboard, a small knight cornering a much larger king, dramatic side light, empty space on one side (thumbnail test).

All 16:9. No text anywhere in the images.

## Deliver
- `bible/style-test/<code>/shot-1.png … shot-4.png` for A–F (24 images).
- `bible/style-test/contact-sheet.png`: all 24 in a grid, one row per style, labelled with the style code (`generation-production/scripts/contact_sheet.py`).
- Credits used.

## Then
The Trend & Competitor Analyst writes `bible/style-test/scorecard.md`, scoring each style 1–5 on:
- **Readable at phone size:** view at 360 px wide.
- **Thumbnail test:** shot 4 cropped to 1280×720 and viewed at 160×90. Does it pop?
- **Faces:** expressive and serious, with no realistic skin and no likeness.
- **Consistency:** does the style hold across all 4 shots?
- **Stands out:** looks different from MagnatesMedia, Business Casual and the other watch-list channels.
- **Production risk:** how easily the model held the style.

It recommends the top 2. (The Virality Predictor needs video, so it isn't used in this test.) The Showrunner puts the contact sheet and scorecard into the G0 packet.
