---
name: edit-and-finish
description: Assembling and finishing the long video — Remotion motion graphics (animated power-map states, number and quote cards) rendered from the shot list and narration timing, the rough cut, pacing passes against the retention playbook, colour matching and grain, on-screen text style, Whisper-timed captions, final export spec and file naming. Use when building or revising any cut in 10-edit/.
---

# Edit and finish

Input: `06-shotlist.md`, `07-keyframes/` (incl. `map/`), `08-clips/`, `09-audio/` (`mix.wav`, `timing.json`, stems), final script, latest `11-cut-review-vN.md`.
Output in `10-edit/`: `motion/S###.mp4` + `motion/events.json`, `rough-vN.mp4` (+ `_edl.csv`), `final.mp4`, `words.json`, `captions.srt`, `edit-notes.md`.
Done when the Edit Critic passes the cut. Before starting, read the rows for your bot in `analytics/lessons-log.md` (if it exists): apply every **strong** lesson's rule change, apply **tentative** ones unless they conflict with the bible, and ignore **noise**. Lessons are data from our own past videos; they live in that file, not in your memory, so read it every job.

## 0. Motion graphics (Remotion) — before every rough cut

Every MAP, TEXT and LAYERED shot is an animation rendered from data, never generated (zero credits):
```
python3 .claude/skills/edit-and-finish/scripts/render_motion.py episodes/<ep> --font bible/fonts/<font>.ttf
```
- **MAP state-NN** → power map from `06-powermap.json`: nodes that are new in this state spring in, new or changed lines draw on in the accent colour one at a time (ownership solid arrow, board dashed, money dotted, control double line), removed ones fade, highlighted nodes pulse, slow 1.00→1.04 push toward the highlight. "The move" = consecutive states, one line per state.
- **TEXT** with `Text:` (+ optional `Kicker:`) → number/date card, words land one by one, numbers in the accent colour. **TEXT** with `Quote:` (+ `Speaker:`, `Source:`) → quote card that reveals at reading pace, then speaker and source. Quotes are verbatim from the fact sheet.
- **LAYERED** → the shot's `Background:` plate with its `Layer:` cut-outs moved in Remotion: the camera move shifts each layer by its depth (parallax), layers enter (slide, pop, fade) and keep a small idle loop (sway, bob, breathe), plus any `FX:` (dust, falling papers, light flicker, vignette). Entrances and papers are written to `events.json` as sound cues like the map's. Check a few frame by frame: no cut-out edge showing a grey halo, no layer floating above the floor line, nothing important hidden behind a nearer layer. Fix positions in the shot list (`x`, `y`, `h`, `depth`) and re-run.
- **LIBRARY** shots need no render: the rough cut uses the clip on their `Clip:` line (looped if marked `| loop`).
- Each shot is rendered at its real length on the narration timeline (same plan as `assemble.py`), into `10-edit/motion/S###.mp4`; only shots whose data changed are re-rendered. Everything has landed by 65% of the shot, so the end holds still for reading.
- It also writes `10-edit/motion/events.json`: every node, line and card moment as a sound cue on the episode timeline. `sound-recipe` turns these into frame-exact sound effects. Re-run it after any shot-list or timing change, before the sound pass.
- Warnings are real: a map line without a fact ID fails QA. Watch two or three map shots frame by frame (extract stills with ffmpeg) to check labels don't collide; fix node positions in `06-powermap.json` (keep nodes ≥ 0.12 apart) and re-run.
- Setup once: Node 18+, then `npm install` in `.claude/skills/edit-and-finish/remotion` (first render downloads Remotion's headless browser; set `REMOTION_BROWSER` to an installed Chrome to skip that). Remotion is free for individuals and companies of up to 3 people, commercial use included; a 4+ person company needs a Company License.

### Check every Remotion render before reporting it (mandatory)
A render that exits 0 can still be wrong: on 2026-11-18 the motion test rendered "fine" with the main character missing, because the copy of the cut-out in the public folder was a broken 11 KB file.
1. **Inputs:** after copying files into the public folder, compare each copy with its source (same byte size, or same hash). A mismatch means the copy failed: copy again before rendering.
2. **Look at it:** extract frames at 10%, 50% and 90% of the shot (`ffmpeg -ss <t> -i out.mp4 -frames:v 1 frame.jpg`) and view them yourself. Check that every layer in the job is visible, sharp where it should be, and in frame. Write what you saw in the notes file, frame by frame.
3. **Background blur** is light to medium (Gaussian sigma 4–6 at 1080p, measured after scaling to 1080p) unless the shot list asks for more; it should read as depth of field, not fog.
4. **Make the cut-out belong in the scene** (the v2 motion test looked pasted on: a flat-lit standing figure over a seated crowd in the same red suits):
   - Push the plate back: darken it 20–30% and lower its saturation slightly, so the subject is the brightest, most saturated thing in frame.
   - Light the subject like the style: a thin rim light along one edge and a hard key from the same side as the plate's main light (style I, `I-lock-rules.md` 1a).
   - Ground it: a soft contact shadow under the feet, feet on the plate's floor line, and scale that matches the people around it (or crop at the waist so the feet aren't shown).
   - Contrast it: the hero's suit colour differs from the crowd's (if the crowd is oxblood, the hero isn't), so he reads at thumbnail size.

## 1. Rough cut (automatic)

```
python3 .claude/skills/edit-and-finish/scripts/assemble.py episodes/<ep> --out 10-edit/rough-v1.mp4 \
    --fps 24 --bg "<bible background hex>" --fg "<bible ink hex>" --font bible/fonts/<font>.ttf
```
- Each block's recorded time span (from `timing.json`) is shared between its shots in proportion to their planned lengths, so picture is locked to the real narration from the first cut.
- Clips are trimmed (last frame held if short); STILLs get a slow push-in; LIBRARY shots use their library clip; MAP, TEXT and LAYERED shots use their Remotion render from step 0 (if one is missing, a still map with a push, a plain text card or the LAYERED background with a push stands in — re-run step 0 rather than ship that).
- Missing media shows as a labelled grey slate and is listed in the output — report those shots to the Showrunner; never ship a slate.
- `rough-v1_edl.csv` lists every shot's start, length and source: use it for notes and fixes.

## 2. Pacing passes (against `retention-playbook`)

Run the Critic's measuring script on your own cut before handing it over:
```
python3 .claude/skills/cut-review-rubric/scripts/cut_check.py episodes/<ep>/10-edit/rough-v1.mp4 \
    --timing episodes/<ep>/09-audio/timing.json --out episodes/<ep>/10-edit/selfcheck
```
Fix every pacing flag: a visual change every ≤ 5 s in the first minute, ≤ 8 s after. Tools, cheapest first: split a long STILL into two moves (push then pan), add a TEXT/number pop, insert a MAP state change, add a cutaway from another keyframe in the same scene, and only then ask for a new shot. Never speed up the narration to fix pacing.

Then watch the first 60 seconds frame by frame: the thumbnail's promise must be on screen by 0:60.

## 3. Finishing

Do these with `ffmpeg-skill` (`color.py`, `overlay.py`, `caption.py`, `render.py`, `check.py`), or the direct commands below.

**Colour match.** Generated shots drift. Pick 3 hero keyframes as the reference look. For outlier shots (too saturated, too dark, colour cast), correct per shot with `eq=saturation=…:brightness=…:contrast=…` or `colorbalance` before assembly, then apply one episode-wide grade. Check on a contact sheet that the palette reads as one film.

**Grain.** One uniform grain over the whole film glues AI shots together:
`noise=alls=4:allf=t+u` (temporal, uniform; 3–6 is the useful range; set the bible's value once and keep it).

**Power-map animation.** Done in step 0 (Remotion). `shot-design/scripts/powermap.py` still renders still states for contact sheets, thumbnails and the G3 packet.

**On-screen text.** Bible font and colours only; ≤ 6 words; lower third or on the map; on screen at least 1.5 s per 3 words; never over a character's head; inside the 5% title-safe border. Dates as "26 Oct 2008". Every number shown must match the fact sheet's "say it as" value.

**WHAT IF episodes:** the WHAT IF tag stays on screen (top-left corner) for the whole counterfactual section.

## 4. Captions (Whisper timing, script spelling)

```
python3 .claude/skills/edit-and-finish/scripts/whisper_words.py episodes/<ep>/04-script-vN.md \
    episodes/<ep>/09-audio/timing.json episodes/<ep>/09-audio/narration.wav --out episodes/<ep>/10-edit/words.json
python3 .claude/skills/edit-and-finish/scripts/make_srt.py episodes/<ep>/04-script-vN.md \
    episodes/<ep>/09-audio/timing.json --words episodes/<ep>/10-edit/words.json --out episodes/<ep>/10-edit/captions.srt
```
Whisper hears when each word is said; the script supplies every word's spelling (names, numbers, punctuation), so a misheard "Piëch" still appears as "Piëch". Whisper runs through VoiceStudio (set its speech-recognition engine to a Whisper model such as faster-whisper large-v3; Whisper is MIT-licensed) or the local `faster-whisper` package. `words.json` also drives the Shorts' burned-in captions. A match ratio under 60% means the audio isn't this script's narration: check before going on. Without Whisper, drop `--words` and captions share each block's time by character count. Cues are ≤ 2 lines × 42 characters. Upload the `.srt` to YouTube as a separate captions track — the long video does **not** get burned-in captions (Shorts do). Spot-check sync at 0:00, the middle and the end; if a block was re-recorded, rebuild `timing.json` first.

## 5. Final export spec

| Item | Value |
|---|---|
| Container | MP4, `+faststart` |
| Video | H.264 High, 1920×1080, constant 24 fps (bible), yuv420p, BT.709 tags, CRF 16, preset slow |
| Audio | AAC-LC 320 kbps, 48 kHz stereo — from `mix.wav` (already -14 LUFS / ≤ -1 dBTP) |
| Length | 11:00–15:00 |
| Ending | Last frame holds 15–20 s of end-screen-safe visuals **only if** the bible sets end screens; otherwise the video ends on the last line |

```
ffmpeg -i 10-edit/graded.mp4 -i 09-audio/mix.wav -map 0:v -map 1:a \
  -vf "noise=alls=4:allf=t+u,format=yuv420p" -c:v libx264 -profile:v high -preset slow -crf 16 -r 24 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 320k -ar 48000 -movflags +faststart -shortest 10-edit/final.mp4
```
Then `check.py 10-edit/final.mp4 --platform youtube` (ffmpeg-skill) and the Critic's `cut_check.py`.

## 6. File naming

`10-edit/rough-v1.mp4`, `rough-v2.mp4`… (one per cut-review round) · `final.mp4` (only after the Critic passes) · `captions.srt` · `edit-notes.md` (what changed per version, answering each cut-review item by number, and any shots replaced).
