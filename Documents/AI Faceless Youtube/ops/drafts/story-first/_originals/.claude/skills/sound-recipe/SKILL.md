---
name: sound-recipe
description: Voice, sound and mix recipe — narration recorded per script block with ElevenLabs (direct via el_voice.py, or through Higgsfield; VoiceStudio VoxCPM2 as offline fallback) with a pronunciation sheet and timing file; a music mood map with a licence record per track; sound effects from an Openverse library and the earshot channel kit, placed frame-exact by Real SFX, with credits; ducking and mix targets (-14 LUFS, -1 dBTP) with stems. Use when recording narration, building the soundtrack or mixing any episode or Short.
---

# Sound recipe

Input: `04-script-final.md` (the version the owner approved in the script session), `06-shotlist.md`, the bible (voice, pronunciation rules, music direction).
Output in `09-audio/`: `narration/B01.wav…`, `narration.wav`, `timing.json`, `sfx-events.json`, `sfx-work/` (Real SFX), `stems/` (narration, music, sfx, ambience), `mix.wav`, `pronunciation.md`, `sfx-credits.md`, `audio-notes.md` (with licence records).
Done when `mix.wav` measures to spec and every music and SFX file has a license record.

Sound starts right after **G2** (it needs only the final script) and runs in parallel with keyframes.

## 1. Pronunciation sheet (before recording)

`09-audio/pronunciation.md`: every proper noun, foreign word, acronym and number that could be misread → how it should sound → the respelling sent to the voice model (the script text itself never changes).

| Word | Say it | TTS text |
|---|---|---|
| Piëch | "peesh" (German ch) | Peeh-ch |
| VW | "V-W" or "Volkswagen" per bible | V. W. |
| 74.1% | "seventy-four point one percent" | seventy-four point one percent |

Carry the sheet forward: append to `bible/pronunciations.md` so names stay consistent across episodes.

## 2. Narration — one file per script block

**Voice engine: ElevenLabs**, by one of two routes. The bible records the route, voice id, model and settings; every episode uses one voice end to end (never mix engines or routes inside an episode).
- **Direct** (`scripts/el_voice.py`, the owner's ElevenLabs account): the full Voice Library and every voice setting. Paid from the ElevenLabs subscription, not Higgsfield credits.
- **Through Higgsfield** (`elevenlabs_v4_turbo`): about 100 preset voices, about 3 credits per 1,000 characters (roughly 35 credits for a 13-minute episode before retakes).
- **Offline fallback:** VoiceStudio (VoxCPM2), only if both are down, with a designed voice that's a close match.

**The owner's own voice** may be cloned **only in VoiceStudio, locally**, from his own recording: it's his voice and his consent. It never goes to ElevenLabs, Higgsfield or any online service: no uploading the sample, the clone or test clips of it. No one else's voice is ever cloned.

**Never copy an ElevenLabs voice into another tool.** Don't clone it into VoiceStudio or any other engine from our ElevenLabs output: ElevenLabs' terms bar using its output to build voices in other AI models, and library voices often belong to real voice actors. The voice is "saved" by its id, route and settings in the bible.

**Bots can't hear audio.** No bot scores or describes how a voice sounds (warmth, authority, pacing, breaths): any such note is invented. Bots report only what they can measure: length and words per minute (`ffprobe`), whether a Whisper transcript matches the passage (mispronounced names show up as mismatches), and loudness. The owner judges every voice by ear.

### ElevenLabs direct (`el_voice.py`)

The API key comes from the `ELEVENLABS_API_KEY` environment variable or `~/.elevenlabs/api_key.txt`. **Never** read it aloud, print it, copy it into the project, or write it in a log. Commands (all print plain tables; exit 2 = key or permission problem, 3 = not enough credits):
```
python .claude/skills/sound-recipe/scripts/el_voice.py credits
python .claude/skills/sound-recipe/scripts/el_voice.py models
python .claude/skills/sound-recipe/scripts/el_voice.py search --use-case narrative_story --gender male --accent american --out bible/voice-auditions/found.json
python .claude/skills/sound-recipe/scripts/el_voice.py add <public_owner_id> <voice_id> "<Name>"
python .claude/skills/sound-recipe/scripts/el_voice.py audition bible/voice-auditions/passage.txt bible/voice-auditions/round-1 --voices <id>,<id> --model <model>
python .claude/skills/sound-recipe/scripts/el_voice.py narrate episodes/<ep>/04-script-final.md episodes/<ep>/09-audio/narration \
    --voice <bible voice id> --model <bible model> --pron episodes/<ep>/09-audio/pronunciation.md \
    --stability <s> --similarity <s> --style <s> --speed <s> [--blocks B07,B12] [--max-chars N]
```
- `narrate` writes `B01.wav…` (48 kHz) like VoiceStudio did, sends each block with its neighbours' text so tone carries across blocks, checks remaining characters first, and logs every take in `narration/el_log.csv`. Re-record a flagged or mispronounced block with `--blocks`.
- A Voice Library voice must be `add`ed to the account before it can be used.
- `sfx "description" out.mp3 --seconds 2` makes a sound effect, only for a sound the Openverse library and channel kit don't have.
- Before an episode: `credits`. If the episode's characters (about 12,000 for 13 minutes, plus retakes) exceed what's left, stop and report to the Showrunner.

### VoiceStudio (fallback only)

- **Licence rule.** VoiceStudio's default engine, OmniVoice, has **non-commercial weights (CC-BY-NC)** and can't be used on a monetized channel. The channel voice runs on **VoxCPM2** (Apache-2.0, 48 kHz, voice design and cloning); any other engine needs its licence checked in VoiceStudio's Model Manager and recorded in the bible first. `vs_narrate.py` refuses OmniVoice, other non-commercial engines and the `tts-1` aliases (they route to whatever engine is active).
- **The voice** is a VoiceStudio *design* profile made once at G0 from a written description (`design_voice` over MCP, or Voice Design in the app) — never a clone of a real person's voice, **except the owner's own voice**, cloned from his own recording with his consent (the only exception). Its profile id goes in the bible.
- **Record** (VoiceStudio app open; it listens on `http://127.0.0.1:3900`):
  ```
  python3 .claude/skills/sound-recipe/scripts/vs_narrate.py episodes/<ep>/04-script-final.md episodes/<ep>/09-audio/narration \
      --voice <bible voice id> --model voxcpm2 --pron episodes/<ep>/09-audio/pronunciation.md \
      [--speed 1.0] [--instructions "<bible delivery note>"] [--blocks B07,B12]
  ```
  It sends each block's NARRATION with the pronunciation respellings applied, writes `B01.wav…`, logs every take in `narration/vs_log.csv`, and flags blocks more than 15% off `words ÷ 150 × 60` s (SLOW/FAST). Re-record a flagged or mispronounced block with `--blocks` (adjust `--speed`). Exit 2 = VoiceStudio not running or engine/voice missing → stop and report.
- VoiceStudio can stamp an inaudible AI-audio watermark (AudioSeal) on its output when the setting is on; leave the bible's choice as it is, and keep the episode's altered/synthetic disclosure decision unchanged either way.

### ElevenLabs through Higgsfield

`elevenlabs_v4_turbo` (one voice, a `dialogue` list of turns, each `{voice_id, voice_type, text}`, 10,000 characters per call) with the bible's voice id and settings; pass `folder_id` from `ops/higgsfield.json` and save each block with `generation-production/scripts/fetch_media.py`; `generate_audio_batch` for independent blocks; estimate cost first (`estimate_audio_cost`) and log it with `episode.py credits`. Check `models_explore type:audio` each run. Higgsfield output on a paid plan is cleared for commercial use; record plan and date in `audio-notes.md`.

### Either way

- **One file per block** (`B01.wav`, `B02.wav`…). Paragraph-level files make fixes cheap: a changed line re-records one block, not the episode.
- Text sent = the block's NARRATION with pronunciation respellings applied (the script itself never changes). No SSML or tags the engine doesn't support.
- Check each block: duration within ±15%; no mispronounced names (listen, or transcribe with `edit-and-finish/scripts/whisper_words.py` and look for unmatched names); no clipped starts/ends; same tone as the previous block. Log tries in `audio-notes.md`.
- Assemble with exact pauses and write the timing file the Editor and captions use:
  ```
  python3 .claude/skills/sound-recipe/scripts/build_narration.py episodes/<ep>/04-script-final.md \
      episodes/<ep>/09-audio/narration --out episodes/<ep>/09-audio
  ```
  It writes `narration.wav` (48 kHz) and `timing.json` (start/end of every block). Gaps: 0.35 s between blocks, 0.7 s before a block tagged `reengage`, `board`, `move` or `your-turn`; override with `--gap` / `--beat-gap`.

## 3. Music — mood map and licences

- Build a cue sheet in `audio-notes.md` from the script's beats: cue, start block, end block, mood (from the bible's music direction), intensity 1–3. Typical: tension bed under the cold open → lift at the promise → pulses under re-engagements → biggest cue under the move/wow → near silence under the lesson → short sting at the end. Silence is a tool: drop music for the 2–3 s before a reveal.
- Source: generated instrumental music (`elevenlabs_music_v2_5`, `force_instrumental: true`, duration per cue) or a licensed library. **No vocals under narration.** No pastiche of a recognisable song.
- **License record per track** (in `audio-notes.md`): file, source (model + job id, or library + track id), date, account/plan, license terms URL and the date you checked them (does the plan allow commercial YouTube/Instagram/TikTok use?), Content ID status if the library registers tracks. No record = the track can't be used.

## 4. Sound effects — library, placement, credits

Three tools, three jobs: **Openverse** finds real recordings with their licences, **earshot** makes the channel's own signature sounds, **Real SFX** puts each sound on the exact frame. The cue times come from the animations themselves, so a whoosh lands on the frame a power-map line starts to draw.

Layers: **ambience** (room tone, trading floor, street — continuous under a scene), **spot effects** (paper, camera, coins, typing — on the action), **designed accents** (whoosh/hit/tick on map changes, number cards, re-engagements). SFX support the narration and never compete with it. Never rip sounds from other videos.

### Set up once (G0) — the channel sound library in `library/sfx/`

1. **Signature kit (earshot).** Pick the channel's whoosh, hit, tick, pop, riser and sting once, so every episode sounds like the same show:
   ```
   earshot sfx list                                           # browse ids (filter with --kind)
   earshot kit init --preset crisp -o bible/sound-kit.json    # presets: calm, crisp, minimal, launch
   ```
   Set the roles in `bible/sound-kit.json`, then render **3 variants of each** (seeds 1–3) into type folders, check them, and catalogue them as channel-made:
   ```
   earshot sfx render <whoosh id> -o library/sfx/channel-kit/whoosh/kit_whoosh_s1.wav --seed 1     # …s2, s3
   #   folders: whoosh/ impact/ (hits) click/ (ticks) pop/ riser/ chime/ (sting)
   earshot sfx check library/sfx/channel-kit/whoosh/kit_whoosh_s1.wav                               # every file
   python3 .claude/skills/sound-recipe/scripts/openverse_sfx.py catalog library/sfx/channel-kit \
       --own "earshot <version> kit, bible/sound-kit.json, sound-bank terms checked YYYY-MM-DD"
   ```
   Before the first render, read `docs/SFX.md` and `docs/CREDITS_FIT.md` in the installed earshot once: the code is MIT, but some sounds are fitted from CC0 recordings and the bank's terms belong in the `--own` note. Changing the kit later is a bible change.
1b. **The owner judges the kit against picture, never on its own.** A whoosh or a hit alone can't be judged: these sounds exist to serve a moving image, and "is this the right whoosh" has no answer without the shot it lands on. So the kit audition is always two files, in this order:
   - **Defect pass (audio only).** One file, every candidate in order, plus a key file. The owner is asked for three things only: does it sound real rather than synthetic or sci-fi (noir means paper, felt, wood, brass, typewriter); is it clean (no clicks, hiss, distortion, abrupt cut, or an unintended second event in the tail); is it unobtrusive on first listen. Anything that fails is out. Anything that passes is **usable, not chosen** — never record the kit as locked after this pass.
   - **In-picture pass (the real verdict).** A sound can only be judged against the action it belongs to, so the picture must contain real, discrete on-screen events and every sound lands on one of them. **Never place a sound at a time picked in advance.** (Lesson, 2026-11-19: the first in-picture test put a tick at 1.5 s and a pop at 2.5 s on a slow push-in over a still image. Nothing happened on screen at those times, so the owner could not judge anything.) Method:
     1. **Event list first.** Before placing anything, write `<key>-events.md`: each on-screen event with its frame and time, what it is (a node appears, a line draws on, a date or number steps, a hard cut to a different shot, a number or quote card lands, the title card), and the sound role that goes with it. Take the times from the render's own `10-edit/motion/events.json` (`edit-and-finish/scripts/render_motion.py`) when it exists; otherwise find them by looking at frames either side of each event (contact sheet). A role with no event in the footage is not tested on that footage.
     2. **The footage must contain events.** A slow push-in over a still has only its start and end: it can host a whoosh at most, never a tick, pop, hit or riser, and a join between two near-identical clips is not a cut. If the approved footage lacks an event for a role under test, the Editor first builds a short test reel (Remotion, 0 credits, same look as the approved style) with one unmistakable event per role and its `events.json`, and the kit is tested on that reel.
     3. **Shape each sound to its action.** Align the sound's own onset or peak (the kit's `align`) to the event frame; trim or fade a whoosh to the length of the move so it ends when the move ends; a riser's peak lands on the event it builds to; a tick fires once per step of a counter. Production runs `events.json` → `make_cues.py` → Real SFX, so test through the same path where Real SFX can take variant sets; otherwise use `adelay` at the event times.
     4. **Check sync before reporting.** For every placed sound, extract the frame at the event and the frame before it, and confirm the picture event starts at the sound's onset (within one frame, 33 ms at 30 fps). The key lists each sound with its event, time and the frames looked at.
     5. **One question per sound for the owner:** "does this sound belong with this action?" and which variant. Never "which kit sounds best".
     6. **Levels and files.** Mix the kit sounds about 12-18 dB under where narration will sit, so the owner hears them as they will be heard. One short video per variant set plus a key. Costs no credits.
   - **The hit must be a real recording.** A hit is felt, wood and paper (a heavy ledger closing, a stamp on a pad, a fist on a leather desk), not a synthesised impact. The owner rejected earshot's `pro_impact/deep` on 2026-11-19: it sounds like beads dropping over a deep thump, and all three variants are seeds of the same synthesis, so another seed will not fix it. Source candidates from real recordings (Openverse CC0 / PDM / CC BY; search terms such as "ledger book slam", "rubber stamp", "wooden desk thud", "leather book drop", "felt thud"), trim each to one clean event with no secondary tail, and put them through the audio-only defect pass before the picture.
   Only after the in-picture pass does the kit go in the bible. Tell the owner plainly which pass they are doing and what the question is; "listen to this and tell me if it's good" is not a usable brief.
2. **Real recordings (Openverse).** Fetch the starter set (paper, typing, camera, coins, cash register, pen, ambiences, bells, plus fallback whooshes/hits):
   ```
   python3 .claude/skills/sound-recipe/scripts/openverse_sfx.py fill --root library/sfx
   ```
   One-off needs: `openverse_sfx.py search "telex machine"` then `openverse_sfx.py get "telex machine" --type foley --lib library/sfx/openverse --n 3`. Types are Real SFX's roles (`whoosh impact riser pop chime click typing camera paper glass foley water ambience glitch other`; put coins and cash under `other` so Real SFX reads the coin role from the name).
   **Licence rule:** only CC0, Public Domain Mark and CC BY are fetched (public domain first). CC BY needs a credit line in the description (step 4 writes it). Never BY-SA, NC or ND. Every file is logged in the library's `credits.csv` (title, creator, licence, landing page, date). Openverse is anonymous and free: 20 searches a minute, 200 a day — the script paces itself.
3. **Register both with Real SFX** (from the real-sfx skill folder):
   ```
   python scripts/setup.py add-library channel-kit <abs path>/library/sfx/channel-kit --tier main --index
   python scripts/setup.py add-library openverse <abs path>/library/sfx/openverse --tier main --index
   python scripts/setup.py add-library openverse-extra <abs path>/library/sfx/openverse-extra --tier extra --index
   python scripts/setup.py check
   ```
   The kit is in the main tier and Openverse's whooshes/hits are `extra` (used only when the kit has fewer than three fitting sounds), so accents stay the channel's own.

### Per episode

1. **Cue list** (after `edit-and-finish/scripts/render_motion.py` has run, so `10-edit/motion/events.json` exists):
   ```
   python3 .claude/skills/sound-recipe/scripts/make_cues.py episodes/<ep> [--extra episodes/<ep>/09-audio/sfx-extra.json]
   ```
   It merges the animation moments (nodes appearing → pop; ownership line → whoosh; board → paper; money → coins; control → thump; number card → hit; quote card → paper) with the script beats (re-engagement → hit; wow → riser + hit; the move → whoosh), plus any hand cues you add for scene sounds (`[{"t": 41.2, "type": "camera"}]`), and thins them so no two land within 0.15 s. Writes `09-audio/sfx-events.json`.
2. **Ambience beds** per scene: pick from `library/sfx/openverse/ambience/`, place at the scene's first block start with 1–2 s fades in `stems/ambience.wav`, about 20 dB under the narration. (Real SFX's `bed.py` is for one bed under a whole film; we change ambience per scene.)
3. **Place the sounds** with Real SFX, on a rough cut whose audio is the premix — narration + ducked music + ambience (section 5, steps 1–2: `premix_amb.wav`) — built with `edit-and-finish/scripts/assemble.py episodes/<ep> --audio 09-audio/premix_amb.wav --out 10-edit/rough-vN_premix.mp4`:
   ```
   python scripts/from_cues.py <abs ep>/09-audio/sfx-events.json --video <abs ep>/10-edit/rough-vN_premix.mp4 \
       --out <abs ep>/09-audio/sfx-work/cues.json --ui library
   python scripts/mix.py <abs ep>/09-audio/sfx-work/cues.json --out <abs ep>/09-audio/sfx-work/film_sfx.mp4 --voice-safe
   python scripts/critique.py <abs ep>/09-audio/sfx-work/film_sfx_resolved_cues.json <abs ep>/09-audio/sfx-work/film_sfx_sfx_track.wav
   ```
   `from_cues` checks the list against the picture: it should say "the list belongs to this render". Our cues are frame-exact by construction, so never apply `--shift`; if it reports a different cut, rebuild the cues from the current `rough-vN`. Fix the critique's "three worst problems" (`sheet.py`, `levels.py` in the Real SFX skill) and re-run `mix.py`. `--ui library` keeps Real SFX from adding its synthesized UI pack: every sound comes from our library. Copy `film_sfx_sfx_ducked.wav` (the effects, lossless, already pulled down under the voice) to `stems/sfx.wav`; the mix uses it and Shorts reuse it. (`film_sfx.mp4` is Real SFX's own preview with AAC audio: listen to it, don't mix from it.)
4. **Credits** for every library sound the episode used:
   ```
   python3 .claude/skills/sound-recipe/scripts/openverse_sfx.py credits episodes/<ep>/09-audio/sfx-work/film_sfx_resolved_cues.json \
       --lib library/sfx/openverse --lib library/sfx/openverse-extra --lib library/sfx/channel-kit --out episodes/<ep>/09-audio/sfx-credits.md
   ```
   CC BY lines go into the video description (Packaging). Open the landing page of each CC BY sound once and confirm the licence before publishing. Exit 1 = a used file has no licence record: replace it or document it.

If Real SFX or earshot isn't installed, say so in `audio-notes.md`, place the kit and library sounds by hand at the times in `sfx-events.json` (`adelay` + `amix` into `stems/sfx.wav`), and keep the same licence records.

## 5. Mix

Targets (YouTube normalises to about -14 LUFS):
- **Integrated:** -14 LUFS ±0.5 · **True peak:** ≤ -1.0 dBTP · narration short-term around -16 to -18 LUFS
- **Music** ducked 12–18 dB under narration; returns up in gaps (attack ~20 ms, release ~400 ms)
- **SFX** peaks 3–6 dB below narration peaks
- 48 kHz, 24-bit WAV for stems and mix; stereo

Recipe (ffmpeg; or the `ffmpeg-skill` `audio.py` / `loudness.py` scripts if this bot has that skill):

```bash
cd episodes/<ep>/09-audio
# 1) duck the music bed under the narration (sidechain)
ffmpeg -y -i stems/music.wav -i narration.wav -filter_complex \
 "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[m];[1:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit[n][key];\
  [m][key]sidechaincompress=threshold=0.02:ratio=10:attack=20:release=400:makeup=1[md];\
  [n][md]amix=inputs=2:normalize=0[voxmus]" -map "[voxmus]" -c:a pcm_s24le premix.wav
# 2) ambience under it (SFX are placed by Real SFX in section 4 on a cut carrying this premix)
ffmpeg -y -i premix.wav -i stems/ambience.wav -filter_complex "amix=inputs=2:normalize=0" -c:a pcm_s24le premix_amb.wav
#    then Real SFX (section 4) places the effects; add its voice-safe effects track (stems/sfx.wav):
ffmpeg -y -i premix_amb.wav -i stems/sfx.wav -filter_complex "amix=inputs=2:normalize=0" -c:a pcm_s24le premix2.wav   # + SFX
# 3) measure, then normalise (two-pass loudnorm) to -14 LUFS / -1 dBTP
ffmpeg -hide_banner -i premix2.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2> ln.txt
#    read input_i, input_tp, input_lra, input_thresh, target_offset from ln.txt, then:
ffmpeg -y -i premix2.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=<input_i>:measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:offset=<target_offset>:linear=true" -ar 48000 -c:a pcm_s24le mix.wav
# 4) verify
ffmpeg -hide_banner -nostats -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12
```
Second opinion if earshot is installed: `earshot measure mix.wav` (LUFS, true peak, LRA — no models). The two must agree within 0.5 LU.
(TP target -1.5 in loudnorm leaves headroom so the encoded file still lands ≤ -1.0 dBTP.)

The music bed is built by placing each cue at its block's start time from `timing.json` (`adelay`, `afade` in/out of 1–2 s) and mixing cues into `stems/music.wav`. Real SFX has already pulled its effects down under the voice (`--voice-safe`) at levels matched to this premix; the loudnorm pass above sets the final loudness, and the measurements must pass.

## 6. Shorts

Shorts reuse the stems: cut narration + music + SFX (`stems/sfx.wav`) + ambience at the Short's in/out points, re-mix to -14 LUFS / -1 dBTP into `12-shorts/shortN_mix.wav`, and hand that to `render_short.py --audio`. A Short's music should start on the first frame (the hook needs energy from 0:00).

## Finish line (`audio-notes.md` must contain)

Voice route (ElevenLabs direct or through Higgsfield, or the VoiceStudio fallback and why) + voice id + settings · pronunciation sheet link · block re-takes (`vs_log.csv`) · music cue sheet · licence table (music; SFX via `sfx-credits.md`, CC BY lines copied to the description) · Real SFX critique result · final measurements (integrated LUFS, true peak, LRA) · stems list.
