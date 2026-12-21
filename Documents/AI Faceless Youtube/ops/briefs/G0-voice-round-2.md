# Brief: G0 voice round 2 (from Claude, 2026-11-18)

Fresh thread for Sound, on Claude. Progress file: `ops/progress/sound-round2.md` (step list first, tick as you go).

**Owner's round 1 pick: #03 = Zane - Calm, Suspenseful Storyteller** (ElevenLabs Voice Library, direct, voice id `G4MBEL8urIiRY12lcDzS`, model `eleven_v4_turbo`). Picked by ear, "best by far". Only this voice goes to round 2.

## 1. Settings renders
Render `bible/voice-auditions/passage.txt` with Zane via `el_voice.py`, similarity 0.75, style 0, at:
- stability 0.35 / 0.5 / 0.65 × speed 0.95 / 1.0 = **6 files**.
Save to `bible/voice-auditions/round-2/A.mp3 … F.mp3`, shuffled, key in `round-2/key.md` (letter → stability, speed). The owner listens blind again. Add `round-2/measurements.md` (length, WPM, word match, loudness), as in round 1. Budget: ≤6,000 ElevenLabs characters, no Higgsfield credits.

## 2. Voice facts the owner needs (from the API, not guesses)
From the ElevenLabs shared-voices data for `G4MBEL8urIiRY12lcDzS`, report in `round-2/zane-facts.md`:
- how many users have added it and its characters generated (`cloned_by_count`, usage fields), so we know how common it is on YouTube;
- its notice period / availability if the owner stops sharing it, and whether it allows commercial use on our plan;
- which ElevenLabs plan we're on.
If a field isn't in the API response, write "not available" — don't estimate.

## 3. earshot check
Run `earshot --version`. If it isn't installed, install it as `sound-recipe` describes and confirm with `earshot measure` on `round-2/A.mp3`. Report the version. Needed for the sound kit at G0.

**Done when:** all ticks done; report files, characters spent, the facts, and the earshot version.
