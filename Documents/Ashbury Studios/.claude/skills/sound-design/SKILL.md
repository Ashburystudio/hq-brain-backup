---
name: sound-design
description: Brand tone, sound plans, listening (earshot), licences, mix sheet.
---

# Sound design

## The brand tone: "the light"
One clear crystal tone, like a fingertip on a glass rim, the sound of the point of light arriving.
- **Plays only:** when the point appears in the logo or a title card, and on the end card.
- **Spec:** 4 seconds; instant attack, 3-second tail.
- **Starting prompt (ElevenLabs sound effects):** "Single pure crystal glass tone, fingertip on wet glass rim, clean attack, long shimmering decay, intimate, high fidelity."
- Make 6–10 variations, give Robert the best 3 at the next gate, and once he picks one, store it in `bible/sound/the-light-v1.wav` with its prompt and license. Every film reuses that file. Never regenerate it per film.

## Sound plan per film — `sound/sound-plan-v1.md` (`templates/sound-plan.md`)
For each beat: what the picture can't do that sound must (presence, texture, time), the sound, its source, its level. **Silence is a choice; write it in.**
Rules (brief §5 Sound):
- The tone is never layered with another tone at the same moment.
- Cuts land on sound, not the reverse. Mark the frames 09 should cut on.
- No stock whooshes, risers, bass drops. No low rumbles, dissonance, or swells that never resolve. Presence, not tension.
- Foley that implies touch is welcome: a crown click, a stopper, fabric, a drop on glass, when a specific film needs it (brief §5 "Not adopted" list: only by need).

## Listening (earshot; required)
You can hear through earshot. Nothing leaves your hands unheard.
- Every take: `earshot describe <file>` and `earshot realness <file>`. Reject a take it labels as noise, static, hiss or code-synthesized, or whose labels don't name the sound you asked for. Prompt ElevenLabs with physical sources and materials (sand on canvas, boots on packed grit), never moods.
- The mix on picture: `earshot timeline <cut.mp4>` (every key event has a sound and every sound has a cause on screen) and `earshot critique <cut.mp4>`.
- Against the reference: `earshot compare <mix.wav> --refs taste/library/sound/`. The card's Sound line names which reference it should sit near.
- **Body.** The mix has weight as well as air, unless the card asks for thin. Stereo, 48 kHz.

## One round
One round of takes (2 per cue at most), one mix, one fix pass after 18. Fix what the listen and the review name; don't chase meter readings. A sound still wrong after the fix pass is cut (silence is a choice) or HOLD.

## Sources and licenses
Every file gets a row in `sound/licenses.csv`: `file,source,creator,license,commercial_ok,url_or_id,date`. Generated sounds record the tool and plan. Music needs a license that covers commercial use and the platforms used. Unknown license = can't use.

## Mix sheet (for 09 and Robert's finish)
Per film: cue list with timecodes, levels, fades. Delivery loudness targets come from the finish-and-deliver skill. No audio on the website.

## Credits
ElevenLabs credits come from the film's cap. Log them in `takes/take-log.csv` with `type` = `sound`.
