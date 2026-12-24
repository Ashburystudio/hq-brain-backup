# Gift film kit: one order, start to finish

Made films 2 and 3 on 2026-12-23: 21 minutes for both together, about 167 and 166 credits, 0 clips redone, 0 human minutes. This replaces sections 2 to 4 of `../christmas_gift_test/FILM_TEMPLATE.md`.
Copy `../valentine_theo_naomi/` for a 1-minute film or `../mothers_day_rosa/` for a 3-minute one (30 lines, 30 scenes). Scripts run from `standalone/` with `python gift_film_kit/<script>`.

1. **`ORDER.md`:** the 8 answers. Photos in `refs/`.
2. **`script.txt`:** 12 lines, one per scene, only details from the answers. Customer approves (skipped in the tests).
3. **Sheets:** one per person and one for the pets (`nano_banana_3`, 2K, photos as `image_references`). A younger version gets its own sheet. Customer approves.
4. **Voice:** `elevenlabs_v4`, Arthur, one job per line, 8 jobs at a time. `voice_check.py <folder>` checks words and writes `audio/lengths.json`.
5. **Stills:** 12, sheets as references. View with `sheet.py`. Fix before animating (0.75 credits each).
6. **Clips:** `kling3_0_turbo` 1080p, still as `start_image`, about 12 to 20 at once worked. Length = speech + 1 second, rounded up.
7. **Music:** `elevenlabs_music_v2_5`, instrumental, 75s.
8. **`film.json`:** title, subtitle, closing title, and any scene that needs a dissolve, zoom or pause. `title_x` moves the title off a busy spot.
9. **The critic**, before building:
   - `critic.py look <folder>` measures every clip (black, frozen, sudden jump, wrong scene) and makes one picture sheet per scene.
   - `critic.py judge <folder>` has Claude look at every sheet (optional: needs the `anthropic` package and an API key; never run live). Without a key, a scheduled Claude session does this step: the agent views the sheets and writes `build/critic/verdicts.json` instead.
   - `critic.py decide <folder>` picks the fix: repaint (up to twice), animate again (once), then use the painting, or refund. A scene without a verdict never ships. Log each retry in `build/critic/tries.json`.
   - `critic.py test` checks the rules. `test_critic.py plant`, then `score`, breaks half the clips of a copy in secret and scores the critic. First run, 2026-12-23: 9 of 9 caught, 0 good clips failed. The judge was the agent that made the film, and the faults were planted by script. Robert decided no more test films are needed (2026-12-23).
10. **`build.py <folder> <out.mp4>`**, then **`qa.py <folder> <out.mp4>`**. Look at `build/qa_*.jpg` too. A scene with no clip shows its painting with a slow camera move; about 1 scene in 3 can be like this.
11. **`poster.py`:** printable poster; add PREVIEW for the free version.

`dl.sh <folder> name=<file part of result URL>` downloads results.

Titles are added after the scene check, so also look at `build/titles.jpg`: no title may touch a face, hair or pet. Set `end_x` in `film.json` to put the closing title in an empty pale area. The critic missed this fault once; its API step does not look at titles yet.

## Put these in the picture prompts
- Seated people: "legs and feet clearly visible". Pets near a table: "whole body visible, on the floor". Covers shipped with a bodiless dog head and legless people (2026-12-23).
- Last scene: leave an empty area at the top or side for the closing title.
- "Painting fills the whole frame edge to edge, no paper border."
- Any prop, seat or room that appears twice: describe it the same way each time.
- Pet markings, side by side ("left half of her face white, right half black"), in every scene with that pet.
- Where each person looks, if the line depends on it.
- No sign writing, no badges, no real car models.
- A room reference makes every scene copy its wide view. Pass it only with a close framing described in words ("waist-up, oven at the left edge").
- To fix one wrong object, edit the finished painting with the object's reference instead of painting again.

## Video prompt
"Painted storybook scene. <one action; the expression lasts 'the whole time'>. Locked static camera, no zoom, no cuts."

## Unattended orders: order.py (built 2026-12-23)
`order.py` runs steps 2 to 10 by itself from `ORDER.json` + `photos/`: Claude (own API key, never Robert's plan: his decision) writes and judges, Runware paints (Nano Banana 3, 2720x1530) and animates (Kling 3.0 Turbo 1080p), the same models as our three films (Robert chose Runware over fal.ai, 2026-12-23: its balance never expires and pictures cost a third), ElevenLabs reads (`eleven_v4`) and scores (`music_v2_5`). Usage is at the top of the file. `test_order.py` runs it with stand-ins; `margins.py` prints what each film leaves.
- Why not Higgsfield: the account login expires and needs a browser. Its API has Kling, but no Nano Banana was found and it has no separate audio.
- Arthur's ElevenLabs voice ID must be found in ElevenLabs. If he isn't there, a new narrator needs Robert's yes.
- Photos travel inside the request and are never put in Runware's storage. How long Runware keeps request inputs on a normal account is not documented (only Zero Data Retention, for enterprise, promises none). Robert decided not to email them (2026-12-23): the site promises deletion only of our own copies.
- Never run live. First live order: watch `spend.json` and look at the paintings.
- Shortcuts: a script line the customer changes must be edited in `plan.json` before `approve`; the extras (song, book, letter, audio story) are not made.

## Not solved
- Not tested: poor customer photos, approval steps, likeness judged by the real person, storybook PDF, 2-hour rush.
- `plan_page/` is the source of the plan page (artifact `XcxHgqjtPvMhPA7MpsSfoT`).
