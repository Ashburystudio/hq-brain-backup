# RED — Higgsfield Runtime Contest Handoff Brief

**Mode:** `[DIRECTOR]` (Checkpoint-by-checkpoint; Robert approves each gate before proceeding)  
**Target:** Top-5 Winner (`$50,000`) — Higgsfield Runtime Hackathon  
**Deadline:** **December 13, 2026, 12:00 UTC (4:00 AM Pacific)**  
**Local Working Folder:** `c:\Users\Bots\Documents\Content Factory\productions\standalone\red\`

---

## 1. Mandatory Contest & Project Locks (Zero Violations)

* **Higgsfield Contest Project (ONLY project allowed for all AI generation):**
  * **Name:** `Runtime Contest`
  * **Project ID:** `2bf40d71-9f66-46e1-ba35-96095453018f`
  * **Workspace ID:** `db6ac05b-c5d3-4803-ae9b-b639b9550623` (Plan: `ultra`, Balance at handoff: `7,753.69` credits)
  * **Folders inside `Runtime Contest`:**
    * `Characters`: `289d84d4-d36c-4c9c-b38f-2a1a2ea8afdf`
    * `Locations`: `a2ef8b8b-d86c-44f3-ae3f-9012fc003e76` (contains 6 `gpt_image_2_6` anchor images)
    * `Props`: `3fb9e537-d503-451a-a58e-c374c877fecf`
    * `References`: `f9e8d94f-af4b-45e0-b679-8b10f7f0f298` (contains 6 reference sheets: 5 `gpt_image_2_6`, 1 `nano_banana_2_1`)
    * `Generations`: `5265b8d2-ce39-4621-b79c-ab0c6747b770`
    * Root (`2bf40d71-9f66-46e1-ba35-96095453018f`) currently holds existing `happy_wan` video clips.
* **Hard Rules (Higgsfield Runtime Official Rules, Effective Dec 4, 2026):**
  1. **All AI image & video generation MUST happen inside `Runtime Contest`** (`2bf40d71-9f66-46e1-ba35-96095453018f`). **Never** use external `image-generator` (Nano Banana outside Higgsfield) unless uploaded + transformed by a Qualifying Higgsfield Edit (§5.3), and **never** delete any existing assets/history from `Runtime Contest` (§5.6, §9.2).
  2. **Blender (`blender-previs`), FFmpeg (`ffmpeg-skill`), DaVinci Resolve, and `reality-check` are 100% permitted** under §5.4 (traditional 3D/editing/grading/compositing — no external AI generative fill/relighting). Note: If any Blender image were ever used directly on screen (which we avoid — we only use Blender as control/reference or stay 100% Higgsfield-generated), keep every final pixel generated on Higgsfield inside `Runtime Contest`.
  3. **Audio (§5.5):** **100% of music, voices, and wordless vocalizations (Hal's huff, June's laugh, shared chuckle) MUST be AI-generated** (NO stock music, NO human recordings). Sound effects may be AI-generated or owned/licensed SFX (`earshot` / Higgsfield SFX / licensed library).
  4. **Format & Assignment (§4.1–§4.2):** **45–90 seconds** inclusive (target **75–80s**), **16:9**, **green** clearly visible before credits (held back until Shot 18), **mandatory unaltered 16:9 Higgsfield Contest Watermark** from `Runtime Contest` applied on final export.
  5. **Prohibited (§6):** Fictional characters/cars/brands only (no real people, no real brands/logos/music).
  6. **Submission (§4.4):** Upload final video in `Runtime Contest`, write English Project Description (≤ 1,000 chars), post publicly on X with title + Higgsfield models used + `"Made in @higgsfield"`, and submit X link from `Runtime Contest`.

---

## 2. Source Files From Previous Thread

* **Original Rough Cut (`RED_full_roughcut_v1.mp4`):**
  `C:/Users/Bots/.gemini/antigravity/brain/90d8fe6d-c9ac-4981-bf1a-9f611aa48a7c/.user_uploaded/media_1797097435116_406972f1.mp4`
* **Full Production Bible (25 shots + Logic Sheet + Character Locks + Sound Spine):**
  `C:/Users/Bots/.gemini/antigravity/brain/90d8fe6d-c9ac-4981-bf1a-9f611aa48a7c/.user_uploaded/media_1797097558789_ddb9785c.md`

---

## 3. Diagnosed Defects in `v1` (7 Breaks to Fix)

1. **Bloated setup / starved romance:** 33s before June appears (`01`–`02` static for 7s, 6 waiting gags back-to-back), leaving only 1s on Shot `11b` before the wedding (`0:46`).
2. **Shot `03` (00:07):** No pickup truck crosses; Hal's tie floats sideways in front of an empty road.
3. **Shot `11a`–`11b` (00:36–00:38):** Hal's eyes stay stuck up-left; June's car jumps to ~4 feet off his bumper instead of across the ~25m junction.
4. **Shot `13` (00:44):** Amber turn-signal sync is completely invisible in the distant Camera E wide.
5. **Shots `15` vs. `16`–`17` (00:51–01:00):** Hal's house & June's picket fence vanish on Camera E; moving boxes still fill both back seats 20 years later (`01:07`, `01:14`).
6. **Shots `18`–`21c` (01:01–01:18 — Broken Climax):** Signal starts already green (no RED → GREEN snap); June's signal at `01:04` faces wrong way above her roof; June's interior (`01:14`) reuses Hal's exact car/boxes/horizon; neither character turns toward opposite roads; June never clicks her signal off.
7. **Shot `25` (01:28):** Lasts 1s and lacks the `NO TURN ON RED` sign.

---

## 4. Salvage Plan & 5-Checkpoint Workflow

* **Keep & tighten (~60% of existing clips, 0 video credits):** `01` (`1.4s` + `RED` title punch-in), `02` (`2.2s` + subtle push-in), `05` (`2.2s`), `06` (`2.2s`), `07` (`2.5s`), `08` (`2.0s`), `10` (`2.8s`), `12` (`3.2s`), `14` (`4.5s`), `15` (`2.8s`), `21a` (`1.6s`), `22`+`22b` (`2.8s`), `23` (`2.6s`), `24` (`3.5s` + slow push-in). Cut `04` (tumbleweed), `09` (tortoise), `16` (duplicate wide) unless Robert opts to keep `04`/`09`.
* **Re-roll only the 8 broken beats inside `Runtime Contest`** (use a stronger model than `happy_wan`, e.g., Seedance 2.5 / Kling / Veo via `estimate_video_cost` first):
  1. `03` (Pickup blast + tie whip + huff)
  2. `11a`–`11b` (Eye drop from red light + 2.5s hold on June across real 25m junction) — **`blender-previs` blocked**
  3. `13` (Tight low-angle telephoto of both cars' front amber lamps blinking out of sync → locking together) — **`blender-previs` blocked**
  4. `17` (Warm dusk medium close-up / cross-cut of Hal 51 & June 48 raising mugs/candles, **no moving boxes**, porch glow)
  5. `18` (Start RED `@SignalHead` → End GREEN left arrow crisp snap)
  6. `19a` & `19b` (Hal 51 green-lit looks screen-right west; June 48 distinct car/horizon + signal facing HER looks screen-left east; **no moving boxes**) — **`blender-previs` blocked**
  7. `20` + `21b` (Green OTS rhyme of `11b` + matching `1.2s` insert of June's hand in mustard cuff clicking stalk off in unison) — **`blender-previs` blocked**
  8. `25` (Echo of Shot `02` at dusk with `NO TURN ON RED` sign + charcoal car right blinker + impatient creep/stop, `3.2s`) — **`blender-previs` blocked**

### Checkpoints
1. **Checkpoint 1 *(Next in new thread)*:** Lock cut sheet (`04`/`09` keep vs. cut), target video model, and credit cap.
2. **Checkpoint 2 (`blender-previs`, \$0 credits):** Render 3D outlines/clay/Start+End keyframes for `11b/20`, `13`, `19b`, `25` → Robert approves contact sheets.
3. **Checkpoint 3 (Stills in `Runtime Contest` + `reality-check` Gate R2a):** Generate & scan updated stills → Robert approves contact sheet.
4. **Checkpoint 4 (8 Video Clips in `Runtime Contest` + `reality-check` Gate R2b):** Generate videos (audio off), run `extract-video` + `lighting-audit`, auto-fix any P0 physics/continuity error → Robert approves clips.
5. **Checkpoint 5 (Sound + Final Cut + `reality-check` Gate R2c + Watermark):**
   * *Note:* ElevenLabs MCP returned `invalid_api_key` (API key ID instead of `sk_...` key) in prior thread; fix key before Checkpoint 5 or use Higgsfield `generate_audio` / AI music + `earshot` SFX.
   * Build 90 BPM `TICK`/`TOCK` spine, M1/M2 AI score, foley, wordless AI laughs/huff, `-14 LUFS` mix, subtle push-ins, `RED` title card, **16:9 Higgsfield Contest Watermark**, `extract-cuts` QA → final `.mp4` + X post copy + Project Description (≤ 1,000 chars).
