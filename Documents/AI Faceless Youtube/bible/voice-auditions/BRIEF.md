# G0 voice audition (brief for Sound, via the Showrunner)

**This is the only voice-audition brief.** Ignore any other version (e.g. `bible/style-test/voice-audition/`).
**Goal:** pick the channel's narrator. The voice makes or breaks the channel, so this gets the same care as the style test.
**Passage:** `passage.txt` (about 60 seconds; audition use only, never published). It has a hook, a number, a quiet line, a turn and a question, to hear range.
**Budget:** Higgsfield up to 15 credits; ElevenLabs direct up to 15,000 characters. Check `el_voice.py credits` first.

**Bots can't hear audio.** No bot scores or describes how a voice sounds (warmth, authority, pacing, breaths): any such note is invented. Bots report only what they can measure: length and words per minute (`ffprobe`), whether a Whisper transcript matches the passage (mispronounced names show up as mismatches), and loudness. The owner judges every voice by ear.

## Round 1: 12 candidates from two pools (+1 owner clone if recorded)
1. **ElevenLabs Voice Library (direct):** `el_voice.py search` with `--use-case narrative_story` (also try `informative_educational`), English, both genders, accents american and british. Listen to previews and pick **6**. `add` each to the account, then `audition` the passage.
2. **Higgsfield presets:** `list_voices`, listen to previews, pick **6**, and render the passage with `elevenlabs_v4_turbo` (one call per voice, `folder_id` from `ops/higgsfield.json`, saved with `fetch_media.py`).
3. Use the same default settings for everyone (stability 0.5, similarity 0.75, style 0, speed 1.0) so it's a fair test.
4. Save to `round-1/` as **numbered files only (`01.mp3` … `12.mp3`)**, shuffled. Keep the key (number → voice, pool, id) in `round-1/key.md`. The owner listens blind.

## Owner's own voice (1 extra candidate, if the owner has recorded `owner-sample.wav`)
The owner records about 3 minutes of clean speech (quiet room, mouth 15–20 cm from the mic, no music): the passage twice, then a few minutes of anything read naturally. Save as `bible/voice-auditions/owner-sample.wav`.
- **VoiceStudio clone only, made and run on this computer** (VoxCPM2). Render the passage and add it to round 1 as a numbered file like everyone else, so the owner hears it blind. The key notes its number.
- **The owner's voice never goes online.** Never upload `owner-sample.wav`, or any clip of the clone, to ElevenLabs, Higgsfield (including voice tools and the Virality Predictor) or any other service. If a step would need that, skip it and say so.

## What makes a winner
- Sounds like a person telling a story, not reading. Listen to the long sentences and the quiet line: that's where AI voices give themselves away.
- Authority with warmth: serious, never cold or salesy.
- Names and numbers are clear on first listen.
- Holds attention for 15 minutes: no tiring tics, no sing-song rhythm.
- **Different from the lane:** the Trend & Competitor Analyst notes the narrator type (gender, accent, pace) of the top 5 watch-list channels in `round-1/lane.md`. Avoid sounding like a copy of any one of them.

## Round 2: settings for the owner's top 2
For each finalist, render the passage at stability 0.35 / 0.5 / 0.65 and speed 0.95 / 1.0 → `round-2/`. Owner picks voice + settings at G0.

## After the pick
The Showrunner records route (direct or Higgsfield), voice id, model and settings in the bible (`sound-recipe` section 2). Unused audition voices may stay in the account; nothing else changes.
