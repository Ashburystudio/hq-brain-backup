# Content Factory — End-to-End Director Production Runbook (`DIRECTOR.md`)

> **Companion to `AGENTS.md`:** Read [AGENTS.md](./AGENTS.md) for operating modes (`[HANDS-OFF]` vs. `[DIRECTOR]`), 4-phase `STATE.md` chats, and token discipline. Follow this file as the single start-to-finish execution loop.

## Quick-Start Prompts
- **Autonomous (`[HANDS-OFF]`):** `"Read AGENTS.md and DIRECTOR.md. Run [HANDS-OFF] on <runtime/format>. Here is my story/brief: ..."`
- **Director-Led (`[DIRECTOR]`):** `"Read AGENTS.md and DIRECTOR.md. I'm the director, you're the production. Here's my story: ..."`
- **Hybrid 3-Gate (`[HYBRID]` — Recommended for Flagship Shorts):** `"Read AGENTS.md and DIRECTOR.md. Run [HYBRID] on <runtime/format>. Stop only at Gate 1 (Script/Genre/Hero Lock), Gate 2 (Full 480p Picture Lock), and Gate 3 (Final 1080p Mix/Grade). Here is my brief: ..."`

---

## Standardized 8-Stage Cinema Pipeline (Mandatory Order — Every Film)

Follow these 8 stages in strict order on **every** production so quality stays studio-grade and any regression maps to one exact stage. Never skip Stage 4 (`frame-composer` storyboard stills), Stage 6 (`2–5s` single-beat shots + verbatim Global Film DNA Header + `15–20s` vertical-slice proof), or dual audio QA (`ElevenLabs STT` + `earshot`).

| Stage | Objective & Gate | Mandatory / Applicable Cinema Skills & Tools | Hard Rule / Exit Check |
| :--- | :--- | :--- | :--- |
| **1. Concept, Benchmark & Script (`Gate 0`)** | Lock premise, 1 Genre Lane, screenplay, dialogue, `Q1→Q4` pacing curve, beat math, creator credit, and `production_constraints.json`. | `ai-film-dissector` *(benchmarks)* · `short-drama-idea-bank` *(new ideas)* · `short-drama-screenwriter` *(`1–7 min`)* **or** `cinematic-shorts` *(`20–90s`)* · `humanizer` | Zero image/video spend until Gate 0 screenplay & beat math lock. |
| **2. Logic & Physics Preflight (`Gate R1`)** | Catch spatial, timeline, scale, motivation, and AI-trap impossibilities before spending credits. | `reality-check` (`preflight-script` + `script-logic-checklist.md`) | `0` P0 logic holes; flag every shot needing `blender-previs`. |
| **3. Cast, Wardrobe, Locations, 3D Set & Audio Bible** | Lock character turnarounds (`@Elements`), single-state props/mechs, environment anchors, 3D multi-camera set, and complete sound/song blueprint. | `outfit-designer` · `location-prompter` · `image-prompter-2` + `still-design` · `blender-previs` *(required if `>= 3` angles or complex blocking)* · `audio-master` · `song-maker` *(if vocal/action song + BPM map + `demucs` stems)* | Lock all sheets & song/audio plan first; single-state mechs/props only. Use **Blank-Base → Wrapped Geometry Lock** for transforming props/vehicles and **2-Panel Video IDs** (speaking CU + silent turnaround) for photoreal dialogue cast. |
| **4. Full Storyboard Keyframe Pass *(Mandatory Before Video)*** | Design and generate `2K` still keyframes for **every shot** (section anchors first, then chained companion stills) on one locked 180° spatial map. | `frame-composer` *(value/color script, 180° screen sides, scale lock, anchor chaining, contact-sheet squint test)* · `reality-check` (`extract-stills` + `lighting-audit`) | **Zero video credits** until the full numbered storyboard contact sheet passes camera-logic & Director sign-off. **Image Model Routing:** `Soul 2` (faces/textures) · `Seedream 5.5` (sheets/1-pass edits) · `Nano Banana 3` (multi-ref storyboards) · `GPT Image 2.6` (logos/type). |
| **5. `480p` Model & Audio Probe** | Verify real model limits, pricing, reference adherence, and native audio on 1 cheap `3–4s` `480p` test clip. Route each beat to the right model (never force one model across the whole film). | `models_explore` + `estimate_video_cost` · `cinematic-video-director` (`video-prompter-2`) · `ffmpeg-skill` (`ffprobe` / `volumedetect`) · `ElevenLabs STT` + `earshot` | **Drafts are `480p` ONLY** (`kling_4_5_preview` `1.0 cr/s` w/ `draft_job_id → 1080p`; `happy_wan_prime` `1.5 cr/s` w/ native audio; `seedance_2_6` / `seedance_2_6_flash` for `@Elements` + `audio_references` acting/dance). **Model-to-Job Routing:** never abandon a model that already proved itself on the PoC. |
| **6. `480p` Single-Beat Drafts, `15–20s` Vertical Slice & 3-Take Escalation** | Roll short **`2–5s` single-beat** `480p` takes (`1 action + 1 camera move`) with a **verbatim Global Film DNA Header** on every prompt. Prove a **`15–20s` mixed vertical slice (`>= 8/10` trajectory)** with the Director before rolling the full film. | `cinematic-video-director` (`video-prompter-2`) · `reality-check` **Gate R2** *(per-clip strips **AND** cross-cut `extract-cuts`)* · `ElevenLabs speech_to_text` + `earshot` (`timeline` / `critique` / `sheet`) | **Ban cross-pose / cross-angle `end_image` morphs** (`end_image` ONLY for tiny same-angle micro-transitions `<= 3–4s`; otherwise `start_image` only or `omni_reference`). Enforce **3-Take Triage** (`0-Variable Batch-and-Splice` when physics/camera work) + **2-Fail Escalation** (after 2 misses, stop rewriting adjectives → escalate to Blender 5.3.1 blocking, split into shorter angles, or swap models). Triage bottom-up via **3-Tier Slop Hierarchy (`Integrity → Logic → Cinema`)**. |
| **7. Rough-Cut Assembly, Dual Audio QA & `< 8/10` Hold (`Gate 2`)** | Cut via plain-text EDL, mix full song + native/VO audio + SFX + draft HUD/outro, run mandatory **Dual Audio QA (`ElevenLabs STT` + `earshot`)**, and register the **mixed cut** on the Review Board. | `ops/edl_render.py` · `audio-master` · `ffmpeg-skill` *(mix, vacuum drops, loudness check)* · `ElevenLabs STT` + `earshot` · `ops/review_board.py` (`map-notes`, Untouched-Shot Law) | **Hard stop if audio QA errors** (never ship deaf). Score honestly across 5 pillars (**Visual Unity, Motion Realism, Acting & Audio, Edit Rhythm, Story Clarity**), list top 3 flaws first, ban `"11/10"` hype, and **hold `< 8/10` cuts internally** until fixed. **Zero `1080p` credits** until `GATE 2 APPROVED`. |
| **8. `1080p` Promotion, Titles, Thumbnail & Final Master (`Gate 3`)** | Upgrade locked EDL keepers only (`<= 3` concurrent), finish audio/grade/titles/outro, inspect cover thumbnail, and archive scratch files. | `kling_4_5_preview` (`draft_job_id → 1080p`) / `happy_wan_prime` (`1080p`) · `audio-master` + `ffmpeg-skill` *(2-pass `-14.0 LUFS` / `<= -1.0 dBTP`)* · `remotion-best-practices` / `motion-design` · `image-prompter-2` + `still-design` *(2K CTR thumbnail)* · `reality-check` final Gate R2 · `ops/archive_project.py` | Apply **Photochemical Finish** (shared DaVinci Resolve `.cube` LUT + Dehancer grain/halation/gate weave), full watch + final Gate R2 pass, and log takeaways in `lessons_learned.md`. |

*(Non-cinema specialty skills such as `remotion-explainer-edit` and `jewelry-photoshoot-prompts` are intentionally excluded from this film pipeline.)*

---

## Stage 0 — Pre-Flight Model Limits & Credit Economics
1. **Read Real Limits First (Auto-Upgrade Frontier Model Policy):** Always run live `models_explore` (both `video` and `image`) at Stage 0 and automatically adopt the newest frontier tier — never use superseded older video models for final editions. Check max clip length, aspect ratios, resolution tiers, prompt character cap, input modes (I2V, start+end frame, multi-ref `@Elements`), and audio capability. Never guess from memory.
   - **Verified Frontier Roster (`2026-12-19` — re-verify every project via `models_explore`):**
     - **Final Video Tier:** `Seedance 2.6` (`seedance_2_6` / `auto`, `seedance_2_6_flash`), `Kling 4.5 Preview` (`kling_4_5_preview`), `Muse Video 2.0` (`muse_video_2_0`), `Happy Wan Prime` (`happy_wan_prime`).
     - **Image Tier:** `Nano Banana 3` (`nano_banana_3`), `Seedream 5.5` (`seedream_5_5`), `Higgsfield Soul 2.0 / Soul Cinema` (`soul_2` / `soul_cinematic`), `GPT Image 2.6` (`gpt_image_2_6`), `FLUX 3.1 Image` (`flux_3_1_image`), `Recraft V4.1` (`recraft_v4_1`).
2. **Price Every Batch Upfront:** Call `estimate_image_cost` / `estimate_video_cost` before launching any batch. Enforce `80%` cap warning and `100%` hard stop.
3. **Two-Speed Credit Spend:**
   - Cast widely in cheap/best-fit image tiers (`Soul 2.0` / `Seedream 5.5` / `Nano Banana 3`).
   - Run rough takes and story pacing in **`480p` draft mode** (`Happy Wan Prime` / `Seedance 2.6` draft).
   - **Zero `1080p` credits** until the full assembled `480p` rough cut locks picture. Promote **only** timeline keepers (`<= 3` concurrent `1080p` jobs) using current frontier video models only.
   - **Hero-Shot Gen Budget & Frame-Locking:** Plan **`~15–20:1`** generation ratios for flagship contest shorts (lock stills/sheets first). When a clip glitches mid-take, use **`Seedance 2.6` / `Genjutsu` (`hf_mult_motion_control`) frame-span locking** (freeze clean head/tail spans, regenerate only broken middle frames) instead of re-rolling whole clips.

---

## Stage 1 — Lock Order & Story Rules (`Chat 1: Pre-Prod`)
Scaffold the workspace first: `py ops/init_production.py <project_dir> --title "..." --runtime <sec> --aspect <16:9|9:16>`.

Lock elements strictly in this order:
1. **Gate 0 Script, Pacing Curve & Shield Lock:** Lock **1 Genre Lane** via `HQ/01_Knowledge/contest_intel/genre_router.md` first (never mix rules across lanes), then lock scenes, dialogue, exact second-by-second beat math, **one `Q1→Q4` quartile pacing curve** (Prestige `Q4` deceleration vs. Dip-and-Spike CQC vs. Monotonic blitz vs. Slapstick), **Character Visual Shield** (photoreal vs. clay/caricature/mask/visor/silhouette), and **Voice Mode** (`silent / AI VO / human VO`).
   - **Intro / Outro, Creator Credit & Thumbnail Lock (Every Project):** Always ask the Owner at Gate 0 which creator credit applies (**`by Robert Lundberg`**, **`by primeandpeculiar`**, or **`by Ashbury Studios`**). Design an **organic, flow-integrated Intro/Outro** matched to runtime and tone (never a generic tacked-on card): for **`20–30s` shorts**, skip heavy intros and use either a subtle persistent credit overlay or a `<= 1.5s` micro-outro; for **`60s+` shorts/films**, weave title + credit into the film's rhythm (song-drop smash cut, `RED`-style calm card, or diegetic background text) while honoring contest runtime caps. Lock the **Thumbnail / Cover** concept early so it reads cleanly at thumbnail size.
   - **Lane-B Calculated Fan-IP Gate (Strict Isolation):** Default to 100% original/public-domain IP. Unpaid solo "hire-me" fan-IP or brand-tribute showcases are allowed *only* inside unaffiliated `Content Factory` channels after passing all 5 gates in `HQ/01_Knowledge/concepts/calculated-fan-ip-and-cinema-authority.md` with explicit Owner sign-off (zero bleed to `Ashbury Studios`, `Business Team`, or paid contests).
2. **Gate R1 Logic Audit:** Run `reality-check` (`preflight-script` + `script-logic-checklist.md`) to catch physics/geography/time traps before spending credits.
3. **Short Story Rules (5–8 rules):** Write non-negotiable visual, physics, palette, and character laws into `production_constraints.json`. Inject them into **every** prompt and verify them in **every** take.
4. **Designs (~6–8 options each):** Generate isolated character sheets (full-body, plain neutral gray background, neutral pose, looking at camera) plus standalone location and hero-prop images. Let the director pick (or auto-select in `[HANDS-OFF]`).
5. **Reference Sheets / `@Elements` + Master Blender Set:** If a location appears in `>= 3` angles or involves vehicles/complex physics, build `previs/master_set.py` (`blender-previs`) first.
6. **Pilot:** Test 2–3 takes to confirm model adherence before batching the film.

---

## Stage 2 — Asset & Reference Strategy (Choose by Model)

### Route A: Native Multi-Ref Models (`Seedance 2.6`, `Muse Video 2.0`, `Happy Wan Prime`)
- **Headless 3-Panel Sheets (4K on gray):** 1 facial close-up + front/back full-body views with full-body heads cropped/blanked so wide shots never pull low-res faces.
- **2-Panel Video IDs (Photoreal Dialogue):** Speaking CU (with baked vocal sample) + silent turnaround, registered as `@Elements`.
- **8-Second Stress Test:** Run one 8s CU-to-walking clip combining locked Character + Location refs before full scenes.
- **One-Pass Edit Rule:** Never chain 4–5 edits on one image (causes AI mush). Revert to the base image and re-edit in one pass.
- **Blank-Base → Wrapped Geometry Lock:** For transforming vehicles or hero props, generate a plain white/neutral base geometry sheet first, then wrap livery/branding/damage onto that exact base in one pass so chassis proportions never morph.
- **Single-State Mech/Weapon Sheets (Zephyr Brief Rule):** Never put open hatches or deployed/retractable weapons on the same master sheet as the closed state (models try to render both simultaneously and collide designs). Keep master sheets single-state, upload separate deployed-state sheets or isolated weapon close-ups only in shots where they deploy, and describe the full physical opening/firing mechanism in text.

### Route B: Start-Frame-Only Models (`Kling 4.5` or I2V-only)
- **6-Frame Throwaway Reference Sheet (`2520×1080`):** Build one wide numbered-panel image containing: lead full-body, 2 close-ups of the lead's face, supporting cast, locations, and key props.
- **Mandatory Opening Rule in Every Prompt:** *"The start frame is a design reference sheet only and is not part of the film. Hold it still for ~6 frames, hard cut into the scene, and never return to it. People and places match their panels; poses, framing, and action come strictly from the text. All timings count from the cut."*
- **Panel Map & Auto-Trim:** Include an explicit map (`Panel 1 = Lead; Panel 2 = Face CU...`). The model holds the sheet for varying frame counts—always trim the sheet off every take in `review/edl.json`.

### Continuity & Blocking Rescue Tools
- **Sheets Leak:** Any stray prop or texture on a panel can bleed into takes. When an unwanted detail keeps appearing, inspect and clean the panel.
- **End-Frame Landing:** To make a new shot land seamlessly on an already-approved shot, pass Frame 1 of the approved shot as the **end frame** of the preceding take.
- **5-Rung Blocking Ladder:** `Floor plan → 2s wide contact shot (trimmed in post) → Self-filmed @video1 ref → Three.js gray-box → Blender previs`.
- **Object-Swap Match Cuts:** For seamless subject-swap transitions, render the clean action clip first, then pass `@Video 1` + target subject sheet through `Seedance 2.6` / `Genjutsu` (`hf_mult_motion_control`) so camera motion and lighting remain 100% locked across the cut.

---

## Stage 3 — Video Prompt Order (Mandatory Sequence)
Write every video prompt in this exact order so models never drop rules (keep **I2V motion text lean at `<= 80–120` words** beyond the header, strictly **`2–5s` single-beat scope: 1 primary action + 1 camera move**):
1. **Verbatim Global Film DNA Header:** Prepend the **exact same locked block** unchanged to every prompt from Shot 1 to the last shot (camera body, lens family, shutter angle, film stock/grain, color polarity, light ratio, and 5–8 Story Rules) so the whole film shares one world.
2. **Incoming / Outgoing Continuity Hook + Reference Rule:** State screen-left/right, incoming energy from the prior cut, and Route A `@Elements` roles (or Route B 6-frame sheet rule + panel map).
3. **Single Timed Beat (`2–5s` max):** One clear physical action + held micro-beat (`0–2s`, `2–4s`). Never cram 4–7 actions into an `8–10s` block, and **ban cross-pose/cross-angle `end_image` morphs** (`end_image` ONLY for tiny same-angle micro-transitions `<= 3–4s`).
4. **Staging & Physical State:** Who is screen-left/right, how impacts land, and **current physical state in words** (wounds, dirt, wetness, held props—re-state every prompt).
5. **Camera & Rhythm:** One deliberate camera move matched to the single primary action.
6. **Performance & Dialogue:** Translate emotions into visible eye, breath, hand, and posture beats. Write each spoken line inline on its beat: `[Speaker, voice card, delivery/feeling]: "Line."` **Avoid flattening words like `"calm"` or `"never shouting"`** (they produce dead deliveries).
7. **Sound & Hard Locks:** Describe SFX by real-world comparison (never generic stock tags). **Forbid music inside takes** (`"No background music."`). Always lock `"No subtitles."` — titles and subtitles go on last in post.

---

## Stage 4 — Pilot → `15–20s` Vertical-Slice Proof → Full `480p` Rough Cut (`Chat 2: Picture Lock`)
1. **Pilot First:** Roll 2–3 takes on one key beat to verify reference adherence, cut timing, and voice match. Patch the sheet or prompt template from what you learn.
2. **Mandatory `15–20s` Vertical-Slice Gate (Before Full-Film Spend):** Assemble and mix **one short `15–20s` proof sequence** (video + SFX + music + cuts) showing `8/10+` trajectory and get Director thumbs-up **before** rolling all scenes.
3. **Whole-Film Rough Cut (`480p`):** Roll ~3 takes per key beat (`2–5s` single-beat shots, routing each beat to the right model). After **2 failed takes**, stop rewriting adjectives and escalate straight to **Blender 5.3.1 blocking**, split into shorter angles, or swap models. Assemble via `ops/edl_render.py` and review pacing as a whole film.
4. **Keep Clean `2–5s` Kinetic Cuts (No Multi-Beat Morph Blocks):** Only stitch a longer block when it is one continuous single-beat oner (`<= 6–8s`) with zero cross-pose `end_image` morphing.
5. **Freeze Winners:** Never regenerate a shot the director already approved.
6. **Edit Triage (Murch's Rule of Six & Kuleshov):** Cut by priority—**Emotion (51%) > Story (23%) > Rhythm (10%) > Eye-trace (7%) > 2D plane (5%) > 3D space (4%)**—never keep an emotionally dead take just because 3D continuity is clean. When AI facial acting warps, use the **Kuleshov Effect**: hold a clean, neutral face and let the adjacent object/reaction cut supply the emotion.

---

## Stage 5 — Visual QA (`reality-check`), Dual Audio QA & `< 8/10` Hold Gate
- **Visual QA (Offload raw PNG scans to `flash` subagent):**
  1. Coarse overview sheet → dense frame strips on candidate takes → frame-by-frame strips on fast action, faces, hands, and **bright impact flash frames** (trim flash frames in EDL).
  2. Cut-pair seam sheets (`extract-cuts`) checking last frame before cut vs. first frame after cut.
  3. Run `lighting-audit` and `parked-roi-check`; triage bottom-up (`Integrity → Logic → Cinema`).
- **Dual Audio QA Gate (Mandatory — Hard Stop If Tools Error; Never Ship Deaf):**
  1. **Speech Word-Accuracy Check:** Run **ElevenLabs `speech_to_text`** (primary; `faster-whisper` fallback) on every dialogue take and diff word-for-word against the script to catch missing, swallowed, or garbled lines.
  2. **Acoustic & Music-Bleed Check:** Run **`earshot timeline` / `critique` / `sheet`** (CLAP/AST + spectrogram) to catch flat/robotic delivery, bad sync transients, and forbidden baked-in music (strip unwanted music with `py -m demucs` if needed).
  3. **Meter Check:** Measure LUFS and true peaks via `ffmpeg-skill` (`-14 LUFS`, `<= -1 dBTP`).
  4. **Anti-Hype 5-Pillar Honest Scorecard (`< 8/10` Hold):** Before presenting any cut, score honestly across **Visual Unity, Motion Realism, Acting & Audio, Edit Rhythm, and Story Clarity**, list the **top 3 flaws first**, explicitly ban `"11/10"` cheerleading, list **"What I did not check"**, and hold cuts scoring **`< 8/10`** internally for fixes. The director's ear is final on sound.

---

## Stage 6 — Plain-Text EDL, Private Review Board & Surgical Fix Loop
Manage every cut as a deterministic frame list (`review/edl.json`) and collect frame-pinned feedback on the private local review board:
```powershell
py ops/edl_render.py init <project_dir> --title "<Title>" --fps 24
py ops/edl_render.py render <project_dir> --cut v01 --note "Rough cut" --unchecked "Director ear check on dialogue emotion"
py ops/review_board.py <project_dir> --lan --port 8765
py ops/edl_render.py map-notes <project_dir> --cut v01
```
**Converting Notes to Fixes:**
1. Read `review/notes.json` via `map-notes` to map every `m:ss.s` note to its exact `source_take` + `source_frame`.
2. Inspect the mapped frames via `reality-check` (`extract-video` / `video-strip`) to diagnose the root cause.
3. Apply the **smallest fix that works**: `EDL frame trim → 0-variable batch-and-splice (when camera/physics work and only one micro-beat misses, roll 2–3 identical draft takes and splice Take A + Take B before rewriting) → single-frame image cleanup → reference panel patch → 1-variable prompt patch + re-roll`.
4. **Untouched-Shot Law:** **Never remove, replace, or re-roll a shot the director did not mark.**
5. Promote any note that applies to `> 1` scene into a global rule in `production_constraints.json` and every active prompt.
6. Publish the next cut (`v02`, `v03`...) with a changelog listing each fix and its new timecode.

---

## Stage 7 — `1080p` Promotion, Post Score, Titles & Cleanup (`Chat 3–4`)
1. **Promote Keepers Only:** After `480p` Picture Lock, re-render/upscale only locked EDL keepers to `1080p`/`4K` (`<= 3` concurrent jobs) and swap paths in `review/edl.json`.
2. **Score, Mix & Photochemical Finish in Post:** Generate bespoke score separately (`audio-master` + ElevenLabs), lay continuous room tone under scenes, duck score 6–10 dB under dialogue, carve **`3–6 dB` pre-impact drops (`0.3–0.8s`)** onto hit-stops, and hit genre loudness (`-14` to `-17.3 LUFS` / `LRA 4–7 LU` action/contest · `-19` to `-23 LUFS` / `LRA 10–14 LU` prestige drama · `<= -1.0 dBTP`). Finish with a shared `.cube` LUT + **photochemical film emulation (`DaVinci Resolve + Dehancer`: grain, halation, gate weave)** to erase digital AI sheen.
3. **Titles, Outro Credit, Subtitles & Thumbnail/Cover Last:** Burn the approved flow-integrated Intro/Outro, creator credit (`Robert Lundberg` / `primeandpeculiar` / `Ashbury Studios`), and verified titles/captions (`ffmpeg-skill` / `remotion-best-practices`) only on the locked final cut—never inside AI video takes. Generate and inspect the **Thumbnail / Cover** at small scale for CTR and Style Champion readability.
4. **Final QA & Cleanup:** Run final `reality-check` Gate R2 + full watch, log lessons in `lessons_learned.md`, and run `py ops/archive_project.py <project_dir> --dry-run` → `--execute`.
