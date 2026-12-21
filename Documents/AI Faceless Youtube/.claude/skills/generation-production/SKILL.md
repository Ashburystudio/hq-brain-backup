---
name: generation-production
description: How Production makes images and clips with Higgsfield — keyframes first and animation only after G3, cut-outs with background removal, background plates and the reusable library, per-run model check, character reference elements, batching, cost estimate before every batch, credit-cap pause, 3 tries per shot, file naming, generation log and continuity checks. Use when generating keyframes, character sheets or clips for an episode.
---

# Generation production

Input: `06-shotlist.md`, `bible/characters/`, the bible's credit cap. Output: `07-keyframes/`, `08-clips/`, `07-keyframes/generation-log.csv`, credit entries via the status tool.
You make what the shot list says. You don't redesign shots — after 3 failed tries a shot goes back to the Visual Director.

## Hard rules

1. **Keyframes first. No video credits before G3 is APPROVED** (`episode.py show` → gates).
2. **Estimate before every batch.** Before each `generate_*` call or batch: price it with `estimate_image_cost` / `estimate_video_cost`, then run
   `python3 .claude/skills/pipeline-ops/scripts/episode.py credits <ep> --check <estimate>`.
   Exit code 2 = over the cap → **stop, generate nothing**, and report to the Showrunner (shots left, credits needed, cheapest alternative). Never split a batch to sneak under the cap.
   **Backstop, after every batch:** add up this run's real spend with `transactions` (newest first; the spends since the run started) and compare it with the cap. That count includes retries and anything missing from the log. At or over the cap → stop and report. This applies to tests outside an episode too (for example the style test), using the cap in that brief.
3. **Log every credit spent** right after each batch completes: `episode.py credits <ep> --add <actual> --note "<batch>"`.
4. **3 tries per shot.** Before each try (the first one too): `episode.py loop <ep> shot <S###>`. Exit code 3 = limit → mark the shot `NEEDS REWRITE` in the generation log and move on.
5. Pass the user's choice on free/unlimited generations through as given; if a tool returns an `unlim_choice` question, ask the Showrunner, don't guess.

## Each run: check the models (5 minutes)

Models change. At the start of each episode's production run:
- `models_explore` with `action: recommend` for (a) 2D stylized keyframes with reference images, (b) image-to-video animation of a 2D keyframe, and `action: get` on the models the shot list names.
- Confirm each named model still exists, supports the aspect ratio (16:9), the reference method you need (reference elements, `image_references` or `start_image`), and the duration. If a named model is gone or worse, pick the closest and note the swap in the log.
- **Style consistency beats novelty:** don't switch the episode's keyframe model mid-episode. Change models between episodes only with a test frame compared to the style sheet.

Known-good starting points (verify each run): keyframes `nano_banana_pro` (strong with up to 14 reference images and element placeholders); animation `seedance_2_5` (I2V via `start_image`, 4–30 s, has a 480p **draft** mode you can finalize later — use it to check motion cheaply on complex shots) or `kling3_0` (needs `start_image` to honour elements). Always turn native audio **off** (`generate_audio: false` / `sound: "off"`) — Sound makes all audio, and silent generation is often cheaper.

## Characters (before the first keyframe of any episode that adds one)

1. Generate the character sheet from the bible description: front, side, three-quarter on a plain background, in the STYLE BLOCK.
2. Create a reference element from the best image: `manage_reference_elements` `action: create`, `category: character`, name = character slug. Record the element id in `bible/characters/<slug>.md`. Only `status: completed` elements are usable.
3. New characters appear in the G3 packet for the owner's approval with the keyframes.

## Where results live (read first)

Every result goes into the channel's Higgsfield project. Its IDs are in `ops/higgsfield.json` (`workspace_id`, `project_id`, `folder_id`).

1. **Pass `folder_id` from `ops/higgsfield.json` on every `generate_image`, `generate_image_batch`, `generate_video` and `generate_video_batch` call** (inside `params`). Never create another project.
2. **Save each result right after `jobs_wait` reports it done** (`fetch_media.py`, see Keyframes step 3), and write its row in the generation log with the `job_id`.
3. **To find anything you made, at any time:** `list_project_assets` with the `workspace_id` and `project_id` from `ops/higgsfield.json`, `order_by: created_at`, `ordering: desc` (add `output_kinds: ["image"]` or `["video"]`). Each item's `item_id` is the job id. Then `show_generation_by_ids` with those ids gives the result URLs. Match them to shots with the generation log.
4. **Never use `show_generations`** (Higgsfield's general history). It doesn't list every job and will show you old, unrelated work.
5. A job made without `folder_id` can be added afterwards with `attach_project_asset` (`source: {type: "job", id: <job_id>}`).
6. **Never regenerate an image or clip because saving or finding it failed.** It still exists: recover it with step 3. Regenerating spends the credits again.

## Keyframes

1. Group shots by model and settings; use `generate_image_batch` for independent prompts (one batch per ~10–20 shots), then `jobs_wait`.
2. Use prompts exactly as written in the shot list (with `<<<element_id>>>` placeholders). Don't "improve" them.
3. Download results into `07-keyframes/` with the naming below, **only** with the download script (it works on Windows, checks the file is a real image or clip, and deletes anything that isn't):
   ```
   python .claude/skills/generation-production/scripts/fetch_media.py <result-url> <output-path>
   python .claude/skills/generation-production/scripts/fetch_media.py --list downloads.txt   # one "<url> <path>" per line
   ```
   Don't use `curl`: in Windows PowerShell it is a different command and the download fails. Use `python` (Windows) or `python3` (Mac/Linux), whichever exists, here and for every other script in these skills.
   **A file only counts as saved when the script prints `OK`.** If it prints `FAIL`, retry once (result URLs can expire: get a fresh one with `show_generation_by_ids` using the logged `job_id`, or find it with `list_project_assets`), then stop and report the shot and the error to the Showrunner. **Never write a placeholder, empty or stand-in file in place of a result, and never report a shot as done without the real file on disk.**
4. MAP shots: render with `python3 .claude/skills/shot-design/scripts/powermap.py episodes/<ep>/06-powermap.json --out episodes/<ep>/07-keyframes/map --sheet` (zero credits).
5. Continuity check every keyframe against its character sheet and the style block (see below). A failure is a retry.
6. Build the G3 keyframe sheet(s) — 30 labelled frames per page, in shot order:
   ```
   python3 .claude/skills/generation-production/scripts/contact_sheet.py \
       episodes/<ep>/07-keyframes/keyframe-sheet episodes/<ep>/07-keyframes/S*_final.png
   ```
   (Needs Pillow: `pip install pillow`.) MAP states are reviewed on `07-keyframes/map/map-sheet.png`.

## Cut-outs, backgrounds and the library

LAYERED shots need transparent cut-outs and empty background plates. They are images, so they're cheap, and most are reused.

1. **Library first.** If the shot list points to `library/...` or `bible/characters/<slug>/cutouts/...`, the file already exists: generate nothing. Check the file is really there; report any missing path to the Showrunner.
2. **New cut-out:** generate from the shot list's `Layer prompt:` (flat light-grey background, full figure). Then remove the background with Higgsfield `remove_background` (check its cost the first time and log it). Save as a transparent PNG with `fetch_media.py` to the path the shot list names. Check it: no grey halo around the edges, nothing cropped, feet/base intact. A bad edge is a retry.
3. **New background plate:** generate from its prompt, save with `fetch_media.py`. Check there are no people in it and the space the shot list reserved is empty.
4. **`LIBRARY-ADD` assets:** after the episode's G3 approval, copy them into the library with a descriptive name, not the shot number: `library/cutouts/banker-standing-a.png`, `library/backgrounds/boardroom-night.png`, `library/clips/handshake-a.mp4`. Real people's cut-outs go to `bible/characters/<slug>/cutouts/<pose>.png` instead. Add one row per asset to `library/index.md`:

   | id | file | type | what it shows | pose / length | loop | style | made in | credits |
   |---|---|---|---|---|---|---|---|---|
   | banker-standing-a | cutouts/banker-standing-a.png | cutout | generic banker, dark suit, arms crossed | standing, facing right | — | variant A | 01-porsche-vw | 3 |

5. **Library clips** (ANIMATED shots flagged `LIBRARY-ADD`): 5 s, one simple action, no named person, camera locked or gentle, and loopable where possible (the first and last frames match). These are the only clips allowed outside the first minute and the WOW unless the shot list says `MOTION-NEEDED`.
6. If the bible's style changes, library pieces from the old style are marked `retired` in `library/index.md`, never mixed into new episodes.

## Still resolution (keyframes, plates, cut-outs)

Every still that goes into the edit is at least **2048 px on its long side** (2K or higher in the image model's settings). LAYERED shots push in and move layers in parallax, so a 1376×768 image gets enlarged about 1.5× and looks soft at 1080p (the style I motion test, 2026-11-18). If a model can't output 2K, upscale the approved image once (`upscale_image`) before it goes to the Editor or the library. Log the final size in the generation log `params` (`size=2752x1536`).

## Clips (after G3 only)

- Image-to-video with the approved keyframe as `start_image` (upload the file first if it isn't a Higgsfield job: `media_upload` → PUT bytes → `media_confirm`, or pass the completed image job id).
- Motion prompt exactly as in the shot list. Duration = the model's minimum that covers the shot; trimming happens in the edit.
- Resolution 1080p for final; use 480p drafts first only for shots flagged `HIGH RISK` or `WOW`.
- STILL, MAP and TEXT shots get **no** clip.

## File naming

```
07-keyframes/S014_t1.png  S014_t2.png  S014_final.png      (final = the approved try, copied)
08-clips/S014_t1.mp4  S014_final.mp4
07-keyframes/map/state-04.png
```

## Generation log (`07-keyframes/generation-log.csv`)

Header: `shot,try,kind,model,params,job_id,credits,status,file,notes`
**Write the row the moment a job is submitted, before waiting for it.** To re-find a result or get a fresh URL, see "Where results live" above. The file name in a result URL also contains the job id (`hf_<date>_<time>_<job_id>.png`).

One row per generation. `status` ∈ `ok`, `retry`, `failed`, `NEEDS REWRITE`. `params` holds resolution / duration / seed as `key=value;key=value`. This log plus `ops/credit-log.csv` are the audit trail.

## Face-rule styles (round heads or any strict face rule)

If the bible's style has a strict face rule (for example style I, `bible/style-test/I-lock-rules.md`):
- Every keyframe with people gets a **face-rule check**: count figures that break the rule for their depth tier. Zero is the only pass.
- Fix with an **edit pass** first: the keyframe goes back to the image model as an edit with a precise instruction (which figure, what to change, "keep everything else identical"). One image's cost instead of a full retry. Max 2 edit passes, then a normal retry. Log as `fixed`.
- Use at least two references per generation with people: the character or archetype sheet and the face-rule sheet.

## Continuity checks (each keyframe and clip)

- Faces keep the character sheet's design; no realistic or photoreal faces and no likeness of a real person; character's signature colour, hair silhouette and props match its sheet. Style matches the bible's graphic-novel variant (ink weight or brush texture), with no drift into flat cartoon or 3D.
- Palette within the bible's colours (no stray saturated hues); line weight consistent.
- No text, letters, logos or brand marks generated in the image (blur/crop isn't a fix — retry).
- Screen direction and era details match neighbouring shots.
- Clips: no morphing faces, no limb glitches, no style drift into 3D, motion matches the prompt.

## Finish line

Report to the Showrunner: shots done, shots `NEEDS REWRITE` (with the failure reason), credits spent this run, credits left under the cap, model swaps, and the keyframe-sheet paths.
