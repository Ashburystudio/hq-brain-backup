# Personalized Gift Film: 60s Template

> **2026-12-23: sections 2 to 4 are out of date.** Follow `../gift_film_kit/README.md`. The order questions (section 1) and lessons (section 6) still apply.

Fixed skeleton, personal content. The 12 beats never change; `{SLOTS}` come from the intake, so every order gets its own script and its own images.
Reuse for Valentine's: swap the DNA header's season and shots 1, 10, 11.

## 1. Intake (the whole order form)
| Slot | Question |
|---|---|
| `{A}` `{B}` | Who is the film about, and who is it for? Names + how to say them |
| Photos | 2-3 clear face photos each (no photo: hair, beard, glasses, build) |
| `{WHERE_MET}` | Where did you meet? |
| `{BEGINNING}` | One detail from how it began |
| `{LAUGH}` | What do you still laugh about? |
| `{TOGETHER}` | What is most "you two" now? (ritual, place, hobby) |
| `{PET}` | Pet to include? Name, breed, colour (optional) |
| `{DEDICATION}` | The last line of the film, in your words (25 words max) |

Family, child or friend film: same slots. "Where you met" becomes "first memory together".
Photo rule: only people who agreed to it. For a child, a parent supplies the photos.

## 2. Global DNA header (paste word for word at the top of EVERY image and video prompt)
> Stylized 3D animated storybook film, original character design, soft rounded shapes, hand-painted textures, expressive eyes. Warm amber window and lantern light against deep blue snowy dusk; accents of crimson and evergreen. 35mm lens look, shallow depth of field, gentle falling snow. No text, no logos, no watermark.

Never name a studio (Disney, Pixar) in a prompt, an ad or on the page.

## 3. Shots (12 x 5s = 60s; one action + one camera move each)
| # | Picture | Camera | Narrator (about 11 words max) |
|---|---|---|---|
| 1 | Snowy village at dusk, storybook opening; title added in edit | slow push in | Once upon a winter, there were two people: {A} and {B}. |
| 2 | {A} alone, doing something typical of them | slow dolly in | {A} was sure life was good just as it was. |
| 3 | {B} alone, elsewhere in the village | slow dolly in | {B} thought exactly the same. |
| 4 | {WHERE_MET}: they see each other for the first time | static, snow drifts | Then came {WHERE_MET}, and neither was quite so sure. |
| 5 | {BEGINNING} | gentle pan | (one line from {BEGINNING}) |
| 6 | {LAUGH}: the setup | static | (one line from {LAUGH}) |
| 7 | {LAUGH}: the payoff, both laughing | quick small push in | They still laugh about it today. |
| 8 | {TOGETHER}, with {PET} if given | slow orbit | (one line from {TOGETHER}) |
| 9 | Snowstorm; one lantern shared between them | slow dolly in | And when winters were hard, they kept each other warm. |
| 10 | Walking hand in hand as village lights come on | crane up, wide | One small light at a time, they built a home. |
| 11 | By the tree they hang an ornament; inside it, the shot 4 scene | push in to ornament | And the best part of the story? |
| 12 | Same ornament, held; dedication added in edit | hold | It isn't over. {DEDICATION} |

Shots 5-8 carry the personalization. If those four could belong to another couple, rewrite them before spending credits.
If {DEDICATION} runs long, let shot 12 run long. Never speed up the narrator.

## 4. Build order
1. **Script:** fill the slots, read aloud with a timer (55-62s). Robert approves.
2. **Character sheet:** photos -> one cartoon sheet per person (front, 3/4, full body, one locked winter outfit). Make 4, pick 1. Robert approves likeness.
3. **Poster:** same characters, shot 10 scene, names set in the edit. This is the future free preview, so log how long it takes.
4. **12 stills:** `nano_banana_3`, 2K, 16:9, sheets as references. View as one contact sheet; fix before animating.
5. **Bake-off:** animate shots 4 and 7 on `kling3_0_turbo` 1080p AND `seedance_2_6_flash` 720p. Use the winner for all 12.
6. **Animate:** still as `start_image`, no end image, 60 words or fewer (action + camera only).
7. **Sound:** one storybook narrator (Eleven v4), one 65s instrumental, 3-4 effects. Check that the names are pronounced correctly.
8. **Assemble:** `ops/edl_render.py`; one shared grade, -14 LUFS, title and dedication as real text. Export 1080p.
9. **Log below.** The log is the point of the test.

## 5. Cost (Higgsfield quotes, 2026-12-23)
| Item | Unit | Clean run | Two takes each |
|---|---|---|---|
| Stills, sheets, poster (Nano Banana 3, 2K) | 0.75 cr | 24 = 18 | 40 = 30 |
| Video, 5s, Kling 3.0 Turbo 1080p | 10 cr | 12 = 120 | 24 = 240 |
| Music, 65s | 9.45 cr | 1 = 9.45 | 2 = 18.9 |
| **Total, before narration and effects (not quoted)** | | **about 147 cr** | **about 289 cr** |

Bake-off adds 15 cr (2 Seedance Flash clips at 7.5). Seedance 2.6 at 1080p is 80 cr per clip (960 for 12): do not use it for this product.
**Hard cap for this test: 350 credits.**

## 6. Test log (fill in)
| Measure | Target | Actual |
|---|---|---|
| Credits, all takes | 350 or less | about 240, including tests and retakes |
| Hands-on minutes | under 60 | not measured; time it on the next film |
| Total time, intake to export | under 24h | same day (2026-12-23), several review rounds |
| Clips needing a retake | 4 of 12 or fewer | 4 (scenes 4, 7, 8, 9) |
| Would the person recognise themselves? | yes | Robert approved the film as final |
| Their reaction | | Kaye has not seen it yet |

### Lessons (Robert & Kaye, 2026-12-23)
- Style: painted storybook beat 3D. Kling 3.0 Turbo 1080p, 2 credits per second, camera locked; add slow zooms in the edit.
- Record the narration BEFORE animating, then order each clip at its line's length. Scene 8 was redone only for length.
- Runs: start the subject far away, camera locked, "growing larger". A moving camera made the dog run in place.
- Say an expression must last ("keeps smiling the whole time"), or it fades.
- Group shots: every AI edit drifts someone's eyes or markings. Check each face up close; blend the good one back. Size changes: do them by hand, the AI ignores them.
- Pets took the most rounds (husky mask, dog's build). Ask for several clear photos per pet and get the sheet approved before any scene.
- Personal lines beat descriptive ones: the plain-detail line 5 was the one Robert rejected.
- `assemble.py` builds the film in about 30 seconds from `clips/` + `audio/`.
