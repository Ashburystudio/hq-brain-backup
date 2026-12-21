# Sound cue sheet: 01-desert-short, "The Seam" (v2, 600 frames at 25 fps)
**1080p native build.** **Magi-2 Sound is off on every generation**, so no model-made audio is ever used. Any audio track that still arrives with a clip is discarded. All sound is 08's, added in the finish (09).
Natural presence only: **no music, voice, riser, whoosh, rumble, bass drop, sub, drone, horn or brand tone** (R-007). Nothing imitates a film score or film sound design. No film or book names in any sound prompt or filename.
Skin line: dry, cooling air; fine coarse-edged sand; huge, still stone.
**Structure: 4 clips, 3 picture cuts** (frames 112, 237, 487). There is no cut at 362. From 237 to 456 the sound is one unbroken span.

**Source types:** `GEN-SFX` = generated sound effect (ElevenLabs, the planned default) · `LIB` = licensed library recording (fallback; the licence must cover commercial and platform use) · `EDIT` = made in the edit, no asset. Every file used gets a row in `sound/licenses.csv`; an unknown licence means it can't be used.

## Assets
Set every duration by hand. Durations follow the budget in `brief.md`.
| ID | Sound | Layer | Source type | Prompt / description | Fallback |
|---|---|---|---|---|---|
| S1 | open-flat wind | bed | GEN-SFX | "Steady light dry wind across a wide open sand flat, soft and airy, even and constant, no whistle, no howl, no low rumble, no music" · 10 s, looped or layered with no audible seam | LIB |
| S2 | skimming sand | foley | GEN-SFX | "Fine dry sand hissing lightly across packed sand in soft gusts, close to the ground, no wind roar" · 6 s, looped | LIB |
| S3 | footfalls | foley | GEN-SFX | "Single slow soft footsteps on dry sand, one person, slight grain crunch, distant, open air, separate steps with gaps" · 3 s; cut into single steps and place by picture | LIB |
| S4 | coat cloth | foley | GEN-SFX | "Heavy plain fabric coat hem shifting once in light wind, soft and dry" · 3 s | LIB |
| S5 | sand pour | hard effect (the plant) | GEN-SFX | "Thin continuous pour of dry sand falling a long way through open air, fine even hiss with a soft grainy edge, no water sound" · 5 s; must cover about 8.5 s (frames 237–450), so crossfade two good variations or loop with no audible seam | LIB |
| S6 | clearing breath | swell inside the bed | GEN-SFX | "One soft long breath of dry wind, very gradual onset and very gradual fade, same character as light open-air wind, no whoosh" · 6 s | LIB, or an edit of S1 |
| S7 | silence | the one silence | EDIT | all layers to digital silence | none |

## Cues (master frames at T = 0; subtract the shot 1 trim T from every frame from 112 onward)
**Time notation:** every time is the **start time of the listed frame** (frame ÷ 25). A span lists the start times of its first and last frames.
Levels are relative starting points: bed = reference. "+" is louder than the bed. 08 sets final loudness under finish-and-deliver.

| Frame(s) | Time (s) | Cue | What happens | Level | Cut / sync |
|---|---|---|---|---|---|
| 0 | 0.00 | S1, S2 in | present from frame 1, no slow fade up (a few ms to avoid a click) | bed; S2 −6 dB | |
| 112–236 | 4.48–9.44 | S3 | first footfall on the cut at 112, then weighted steps placed on the chosen take. **The last footfall lands on frame 236** as the walker comes to a stop: one sound closes shot 2 before the pour opens on 237. Its short natural tail may carry over the cut | +0 to +2 | **cut 1→2**; 236 fixed |
| 162 | 6.48 | S4 | one soft cloth movement, moved to match the coat | −4 | take |
| 237 | 9.48 | S5 in | the pour arrives on the cut, quiet | −8 | **cut 2→3+4** |
| 237–287 | 9.48–11.48 | S5 up | the pour comes forward | −8 rising to +3 | |
| 282 | 11.28 | S2 down | skimming sand eases down over about 12 frames. Sound only: the walker has been standing since 236 | S2 to −12 | |
| 297–349 | 11.88–13.96 | hold the air | S1 steady, S5 forward, S2 faint. Nothing new enters | | |
| 350–387 | 14.00–15.48 | S6 swells | S6 fades in over at least 25 frames, **from inside the bed with no audible start**, so it is already rising as the haze first moves. Its swell tops at about 387 | up to +2 | follows first haze movement |
| 387–454 | 15.48–18.16 | one thinning | **one continuous downward S-shaped (raised-cosine) curve in dB** on S1 and S6 together: gentle at both ends, steepest in its middle third (about 409–432), easing again before frame 437. No step, new entry or bump. S2 is gone by 425 (17.00) | S1+S6 from +2 to −12 | |
| 387–437 | 15.48–17.48 | pour, still clear | S5 eases on the same S shape but stays plainly audible as the last clear detail while the stream is seen falling from the ledge | S5 from +3 to about −6 | picture |
| 437–450 | 17.48–18.00 | pour tapers out | S5 dies away with the picture, thinning smoothly from about −6 to nothing. Gone by about 450; it never runs past the visible stream | −6 to zero | follows take |
| 455–456 | 18.20–18.24 | into silence | very short 2-frame fade on whatever is left (the bed and S6 residue) | to zero | |
| 457–486 | 18.28–19.44 | S7 | **digital silence for 30 frames**, with the frame hold. The pour has already ended in picture and sound | silence | **hold** |
| 487 | 19.48 | S1 return | wind comes back clearly on the cut. S5 does not return | bed | **cut 3+4→5** |
| 512 | 20.48 | S2 faint | skimming sand returns as the haze closes | −8 | follows take |
| 562–599 | 22.48–23.96 | all out | wind falls away to silence by frame 599, under the 16-frame picture fade (584–599) | to silence | |

**If the take clears early or late:** slide the S6 swell so it begins just before the first visible haze movement. Keep the silence fixed at 457–486 and keep one unbroken downward curve into it.
**What 08 and 09 must not do:** put an edit, hit, new onset or level step at frame 362. The ear should not be able to find where the plant ends and the turn begins.
**Two-shot fallback only:** there is then a cut at 362. S6 starts on that cut at +2 with a short soft onset, and the same thinning curve runs from 387 to 454. Everything else is unchanged.
**Loop:** the end is quiet, and the replay opens with S1 and S2 on frame 1.
**Credits:** ElevenLabs allowance is in `brief.md`: no cap from Robert; 15's working ceiling is 4,500 for this film, report at 3,600, about 3,960 budgeted (S1–S6, 33 s × 3 variations, hand-set durations). S7 costs nothing. Log every generation in `takes/take-log.csv` with `type` = `sound`.
**Check by ear (08, 13):** no pitched or musical tone hides in any generated file, no low-end build-up, no audible loop seam, and the pour doesn't sound like water or static.
