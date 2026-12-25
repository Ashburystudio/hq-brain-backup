# Project Handoff Baton (`HANDOFF.md`)

> Read `Content Factory/AGENTS.md`, `Content Factory/DIRECTOR.md`, `Content Factory/lessons_learned.md`, plus `STATE.md`, `production_constraints.json`, and `script_v2.md` in this folder before touching any files.

---

- **Last Model & Timestamp:** Claude · `2026-12-23 23:40 UTC`
- **Active Venture / Folder:** `Content Factory` — `C:\Users\Bots\Documents\Content Factory\productions\standalone\the_fifth_gear`
- **Phase / Gate:** `v04 proof cut (19.2s), waiting for Robert's score. v03 proof not cohesive (Robert). v02 stays REJECTED (2/10).`

## 000000. v08 Proof Status (2026-12-24, read this first; supersedes the next steps below)

- **Last Model & Timestamp:** Claude Opus 5.6, 2026-12-24.
- **Completed:** 39.9s, 33-segment proof `review/cuts/proof_v08_t1.mp4`, on the Review Board as cut `v08`. Built by `previs/build_v08_proof.py`: the song is placed once, uncut, at 3.60s; `at(beat)` puts each shot on a song beat (132 BPM). New takes in `videos_480p/v08/`, stills in `stills/v08/` (`_rejected_*` are old versions).
- **Locked Decisions (Robert's v07 notes):** never splice the song, choreograph to its words and hits; the control room never moves in the hangar; Cole must be lit by the room he is in; every alien shot is built from the official MOB sheet `cae4058f-81f3-48be-961b-c8d212bf41c8`.
- **What works:** dance prompts need big separate moves (left, hold, right, hold), "shimmy" alone gave a static take. Shooting from behind the dancers fixes the pasted-in look. End Kling alien leaps early, it turns upright in the air.
- **Takes used (Higgsfield):** S04p/S04r `7da161a1-8a87-451c-b502-32901c2615af`, S05s `5e97032f-02a8-4142-abd7-030ed0d42c69`, S07k/S07f `b4c7bb43-9ef8-4049-8637-348560261487`, S08 `99d6958e-8eec-4b00-8a78-2cfae4aff8b2`, S08b `5c14ca86-f6d4-4208-96c4-321b024f3469`, S09/S09f `35cefc89-c941-4c33-8177-a7611ae66959`, S10 `961e6367-7287-421e-9fbb-37635f6c8395`, S10b/S10c `59be862e-590b-43e7-9268-27af9715ee42`.
- **Checks:** song offset 0.0s in all 17 windows (uncut), Cole's line word-accurate (faster-whisper), -13.7 LUFS, no silences or black frames, 958 frames. ElevenLabs STT and earshot NOT run. Not watched in playback.
- **Credits:** balance went 6,993.28 to 6,934.53 = 58.75 of the 90 cap. 0 on 1080p.
- **Exact Next Step:** read Robert's v08 notes (`py ops/edl_render.py map-notes <project> --cut v08 --markdown`), fix them in one pass. At about 8/10 build the rest of the film the same way. Contest closes Dec 28, 8:59 AM PST.

## 00000. v07 Proof Status (2026-12-23, read this first; supersedes the next steps below)

- **Last Model & Timestamp:** Claude Opus 5.6, 2026-12-23.
- **Completed:** 27.6s, 26-segment proof `review/cuts/proof_v07_t1.mp4`, on the Review Board as cut `v07`. Built by `previs/build_v07_proof.py` (red light LUT, sync meter and sound are all in that script). New takes in `videos_480p/v07/`, stills in `stills/v07/`; the rest reuses v06/v05/v04 takes.
- **Locked Decisions (Robert's v06 notes):** red emergency light in every hangar scene; Cole never leaves the ring; the alien stays visible on the glass until it leaps; sync must be shown succeeding (meter 42 > 78 > 99.4%, SYNC LOCKED) before the kill; Cole makes the slash, then the mech makes the same slash.
- **What works:** monsters attack properly only when large in the foreground (shoot from outside the glass, dancers small behind it). Seedance refused the S10 arm cross with a copyright flag (not charged); Kling made it from the same still.
- **Takes used (Higgsfield):** S09 `e8b222c8-3ee1-4879-aa54-ee841b056ca1`, S09b `d2bc43a3-39c7-4272-b973-3625ce68b4ab`, S10 `00eacdb9-66ed-417b-b90e-23e734bf9b1c`, S10b/S10c `30ec02db-1e25-442b-9a4f-76e8ea24f4b2`, S12a `5649da79-bf44-456f-b066-b905db410ed8`, S13 `7077a51e-96d4-4aad-8ae3-37ad497fcf23`.
- **Checks:** Cole's line and one clean count found by faster-whisper, -13.7 LUFS, no black frames, only the planned 0.3s dropout before the kill. ElevenLabs STT NOT run. Not watched in playback.
- **Credits:** 35.25 of the 60 cap spent; live balance 6,993.28. 0 on 1080p.
- **Robert's v07 notes (needs work, 4 notes, no score given):** (1) stop cutting the song up, design the dance around its beats and hits; (2) S08b: the control room slides along the wall, looks bad; (3) S09: Cole looks pasted into the room; (4) S10: alien looks cartoony, it must be realistic and scary like the official first episode in every shot.
- **Diagnosis:** v04-v07 used three separate chunks of the song. The window shots (S09, S09b, S10, S10b) drifted off the official MOB sheet `stills/ref_mob.jpg` (`cae4058f-81f3-48be-961b-c8d212bf41c8`) into an upright purple humanoid with ribs; the real MOB is a low four-legged predator, bone-grey armour, tusks, many eyes, scythe forelegs, 2-2.5m.
- **Song map (song seconds, play uncut from 0):** count 0-3.6 | bling-bling, BOOM 6.7 | sugar-sugar 7.5-10.8 | pop left 11.8, right 12.7 | shimmy 15.0-18.1 | spin 18.2, oh-oh 21.2 | kiss 23.1, monsters go 24.5 | strike the pose 26.8 | one-two-three 27.9-29.1 | fifth gear magic 29.7-32.4 | built-in hard stop about 32.5, then the soft breakdown.
- **Exact Next Step:** v08 plan was put to Robert in chat (whole song uncut, moves on the lyrics, kill on the hard stop, 8 new shots); it needs a 90-credit cap approved before generating.

## 0000. v06 Proof Status (2026-12-23, read this first; supersedes the next step in section 000)

- **Last Model & Timestamp:** Claude Opus 5.6, 2026-12-23.
- **Completed:** 25.8s, 22-cut proof `review/cuts/proof_v06_t1.mp4`, on the Review Board as cut `v06`. Built by `previs/build_v06_proof.py`; new takes in `videos_480p/v06/`, stills in `stills/v06/` (`_rejected_*` are old versions). S05, S09, S10, S11, S13 kept from `v05/`, S06 from `v04/`.
- **Locked Decisions (Robert's v05 notes):** alien small and always actively destroying, never idling in a background; Haru lip-synced at normal speed; dance feminine, cheesy, embarrassing (no punches); Cole, Haru and mech must visibly do the same move together; no teleporting, show how the alien gets from place to place.
- **What works:** large foreground figures dance, tiny figures in the window stay still, so crop them out or shoot from inside the bay. Take Haru's own generated voice instead of matching her to the song. Penguin-hands hip wiggle and flower-under-chin are the funniest moves so far.
- **Takes used (Higgsfield):** S00 `ebf7a28f-4f43-4f0b-a3dc-6429b8836980`, S01 `1d280627-2f03-492b-8070-f3a633f116a1`, S02 `faffd250-dbbe-4b36-8358-a3a36dbb53a4`, S03a `2f229096-e3ea-40eb-a15c-65e8fb1fe653`, S03b `b9d400f3-46c7-4312-980c-0cba244e0b4d`, S04a `612486a7-de39-4a5d-ad97-963a8bb6104e`, S04b `82a6933b-537a-47a7-8441-6bf691a100c3`, S07 `154273bf-dc00-462a-bd2e-2903f0e107c2`, S08 `361418a2-dfcd-4858-96f5-29004ec029ba`, S08b `a5062324-1372-4475-8d5c-10f9f3176fe9`, S11b `b354667a-f38a-4c03-a203-4059a4d85936`, S12 `3abee2d3-9165-4eb4-9b2c-b61858b8f325`.
- **Checks:** Cole's line and Haru's count found by faster-whisper, -13.6 LUFS, no black frames or silences, earshot timeline run. ElevenLabs STT NOT run. Not watched in playback.
- **Credits:** 71.25 of the 90 cap spent; live balance 7,028.53. 0 on 1080p.
- **Robert's v06 score: 5/10, "much better again but needs work", 6 notes** (on the Review Board, cut `v06`): red emergency light in every hangar scene; "five" is heard twice (cause: S02a runs 0.9s and catches the start of the next word, end it by 0.6s into the take); Cole must stay on the ring dancing, never standing at the window; the alien must stay visible on the glass during the arm cross; hangar windows still read as broken; show a clear moment where the sync succeeds and Cole gets full-power control, and show Cole doing the same slash as the mech.
- **Exact Next Step:** v07 fix plan was put to Robert in chat; it needs a credit cap approved before generating. A free red grade on neutral pixels was tested on stills and works (protect purple blood, green bay, cyan blades).

## 000. v05 Proof Status (2026-12-23, read this first; supersedes the v05 plan and next step in section 00)

- **Last Model & Timestamp:** Claude Opus 5.6, 2026-12-23.
- **Completed:** 21.6s proof `review/cuts/proof_v05_t1.mp4`, on the Review Board as cut `v05`. Built by `previs/build_v05_proof.py`; takes in `videos_480p/v05/` (S04, S06, S08 kept from `v04/`); stills in `stills/v05/` (`_rejected_*` are old versions).
- **Locked Decisions (Robert's v04 notes):** see the 4/10 bullet in section 00.
- **What works:** new masters bay `7d05f4f3-b4de-4b1a-a43e-2024f514301b` and hangar `852e1d2a-a6ba-4e24-8f56-d90a8459a6d0` keep alien and mech apart. Dance shots must start from a relaxed standing still, not a posed one (posed stills stayed stiff in 3 takes).
- **Takes used (Higgsfield):** S01 `9211917b-e20b-4ff6-a863-d9d75045267a`, S02 `d54ccc73-c826-4577-8282-b25703a47975` (slowed 1.3x to match the sung count), S03 `674f6ac7-c185-4e4d-913d-8c48e07e0d67`, S05 `f1c2da12-e681-49a8-9588-fa2093da598a`, S07 `c08eef46-6dad-4e4a-8a9b-2e4e4c27ff69`, S09 `85ed8b87-c208-446b-bff6-20fc1f27a92f`, S10 `3225ab85-257f-40a1-8f6d-b9d5dd2122b9`, S11 `868111f1-e8d7-4893-bde9-396da11b6ad9`, S12 `9d44b308-d395-4cdc-84f6-613fead4b7f4`, S13 `9ae2bdd2-6111-45da-b9e9-8d515904a993`.
- **Checks:** Cole's line word-accurate (faster-whisper), -13.7 LUFS, no silences or black frames, earshot timeline run. ElevenLabs STT NOT run. Not watched in playback.
- **Credits:** 66.75 of the 100 cap spent; live balance 7,099.78. 0 on 1080p. The earlier 319-credit drop was other work on the account (mostly Kling 3.0 Turbo jobs, evening of 2026-12-23), not this film.
- **Robert's v05 verdict: needs work, 6 notes** (on the Review Board, cut `v05`): alien too big and barely moving in the bay shots; Haru's count-in not lip-synced and laggy (cause: the 1.3x slowdown, do not slow her again); dance reads as punches, must be feminine, cheesy and embarrassing so Cole looks goofy; Cole and Haru must visibly do the hip pop at the same time as the mech; alien teleports from being knocked away to Cole's window.
- **Exact Next Step:** v06 fix plan was put to Robert in chat; it needs a credit cap approved before generating. (Superseded: read the v05 notes.) At 8/10 or better, plan the rest of the film the same way.

## 00. v04 Proof Status (2026-12-23, read this first)

- **Review Board:** v04 is registered as cut `v04` (`review/cuts/cut_v04.manifest.json`). Robert leaves timed notes at http://localhost:8765 (`py ops/review_board.py <project_dir>`; launch.json name `fifth-gear-review-board`). Read them all with `py ops/edl_render.py map-notes <project_dir> --cut v04 --unresolved-only --markdown`, then fix in one batch. Register every new cut there.
- **Completed:** 19.2s fight/dance proof `review/cuts/proof_v04_t1.mp4` (12 cuts on the 132 BPM grid). Built by `previs/build_v04_proof.py`; takes in `videos_480p/v04/`; stills in `stills/v04/` (`_rejected_*` are old versions; `storyboard_v04.jpg` predates the still fixes).
- **Why v04:** Robert said v03 doesn't look cohesive. All shots come from two master images (bay and hangar), and each Cole move is followed by the mech doing the same move.
- **Locked Decisions (Robert):** Keep cuts short. Big camera moves, varied angles, fast exciting motion to match the song. The laid-out process may be skipped where it gets in the way, but never edited.
- **Song edit (Claude's choice, not yet approved):** proof uses count-in, then the "pop it left", "spin it like a cutie" and "give a little kiss" lines so lyrics match the moves. It skips the chorus opening. Drums added under the count-in.
- **Takes used (Higgsfield):** S01 `0163ab74-dc7d-44c3-9253-207879e94d3c`, S02 `8398984a-5b75-44da-8bce-54303f0d5fda`, S03 `848c0885-f464-4a89-94ee-1775301823b5` + `43a35cae-84be-483e-8140-91e68498bd60`, S04 `6ffb4e94-4b43-4278-9330-77e8725f344e`, S05 `66fbe59d-fbdd-4891-b228-213c83e15f7a`, S06 `554e8f8f-d1a4-4e37-8394-3146acce3213`, S07 `514d281c-1de0-4e13-8eb3-d47416d54064`, S08 `9ed4d86e-e882-41ca-be9b-255a2936268d`, S09 `1abe6c94-e7f5-4cd7-ab7e-52b32e9e3144`, S10 `1e23304f-3726-41c4-8359-551c2a0f6e21`, S11 `935f7ffc-336c-40f8-a9b9-c74bf3da1837`.
- **Masters:** bay `3b7a89af-1c97-45d4-bfd6-cb75fcda7234`, hangar `06c75320-9b15-4faa-b867-c70b229cf429`.
- **Checks:** Cole's line word-accurate (faster-whisper), no silences or black frames, peak -1.3 dBFS. ElevenLabs STT and earshot NOT run on v04. Claude's own score 7/10 from frames, not playback.
- **Known flaws:** Cole's hip pop is the weakest move (S03, 2 takes used); hologram nose band-aid still reads as glitter; alien looks smaller when it hits the glass.
- **Credits:** 87.75 of the 90 cap spent; live balance 7,485.57. 0 spent on 1080p.
- **Robert's v04 score: 4/10, needs work (2026-12-23).** Notes are on the Review Board. Locked from them: alien and mech must read as two separate things; alien stays one size and is destroying things and going for the mech's center; no broken glass in the hangar; the green bay stays level and high on the wall; finger hearts are OUT (Cole and mech); the glass splat and slide is OUT; the dancing is the only joke, the fight is serious; Cole and the building are in real danger; the mech must gruesomely kill the alien with its blades.
- **Proposed v05 (NOT approved, cap 100 credits):** redo S01, S02, S03, S05, S07; keep S04, S06, S08; replace S09-S11 with alien attacking the glass, Cole and hologram crossing arms, mech crossing arms as blades snap out, X-slash with purple blood, halves hitting the floor.
- **Credits:** live balance read 7,166.53 on 2026-12-23, 319.04 lower than the 7,485.57 logged after v04. This session generated nothing in between; cause not checked.
- **Exact Next Step:** get Robert's OK on the v05 plan and cap, then stills first.

## 0. v03 Status (2026-12-22, superseded by v04 above)
- **Completed:** v03 shot plan (`shot_plan_v03.md`, 35 shots). Proof slice of shots 2.8, 2.9, 3.1-3.4: `review/cuts/proof_v03_t2.mp4` (t1 is the earlier mix and grade). Takes in `videos_480p/v03/`. ElevenLabs STT and `earshot` checks passed on t1; t2 changes only the mix and the colour of the last two shots.
- **Credits:** 43.5 spent on the proof (cap 85.5). Live balance 8,148.76. 0 spent on 1080p.
- **Locked Decisions:** Drafts use Seedance 2.6 Flash 720p + Kling 4.5 480p (Robert, to save credits; Seedance 2.5 dropped). Whole-film target about 1,200 credits. Cole's line comes before the count-in. Submit by Dec 27.
- **Higgsfield jobs used:** 2.8 `ef18ad4c-f2cb-49d2-9306-f68e41d749ab`, 2.9 `c160edb7-15a7-44b2-ac60-133d9640065a`, 3.2 `36453984-69b0-43a2-b578-72c77e37fd66`, 3.3 `bfb60d12-2632-419c-aeaf-32591c95b0f8`, 3.4 `e48f33e3-7d39-49c2-aad1-ccb98d2a7bb8`. New stills: hologram count-in `273dd544-5134-45ed-9381-d7407c7ea30b`, mech wake-up `1d8d3cc1-e57f-432d-a61f-19bf4b2efabe`.
- **earshot:** run one command at a time with `NUMBA_CACHE_DIR` set to a separate folder, or `critique` can crash.
- **Exact Next Step:** Robert scores the proof. At 8/10 or better, get sign-off for the full draft. Below 8, fix the named shots first. Section 5 below is the older v02 next step.

## 1. Completed & Locked Assets to KEEP (Do NOT Re-Roll)
- **Higgsfield Workspace / Project:** Workspace `db6ac05b-c5d3-4803-ae9b-b639b9550623` (`ultra`) · Project `WCC Special · Ash` (`19c996ee-c653-4c6e-ae2c-2aabe211f556`) · Live balance: **`8,192.26 cr`** (`402.68 cr` spent total; **`0.00 cr` `1080p`**).
- **Locked `@Elements` & Official Refs:**
  - Haru Min `H16`: `f35fc16e-c6d3-40fe-889f-8966ceef59a2` (4K `89ab87d4-221e-40e6-b338-1a1bcba0012d`)
  - Cole `G2`: `470feb2c-b1d6-4da4-bfba-40092ba27dd2` (4K `bf195ec4-8d18-479f-94d4-1f349267c047`)
  - Official Zephyr refs folder `01_References`: `615d6e89-51e5-4a3c-8f45-5f77ead94161`
- **Locked Empty-Cockpit Canon `@haru_mech`:** `stills/locked/ref_haru_mech_empty_cockpit_canon.png` (`80e84245-79df-4ad6-a05c-c639f281a2a7`)
- **Locked Pre-Recorded Bodysuit Hologram Haru (Scenes 2–3 ONLY):** `stills/locked/haru_hologram_bodysuit.jpg` (`9aae0419-214a-4721-9c18-4219482d5698`)
- **Locked Song (`SUGAR-GEAR OVERDRIVE`, 132 BPM, 51s):** `audio/music__20261219_140800.mp3` + Demucs 4 stems (`audio/stems/htdemucs/music__20261219_140800/`)
- **Locked Pilot Vocal Anchors (from `pilot_scene1_v1.mp4`):**
  - Haru: `645a67b7-e09f-486a-996f-fddaccea1477` (`audio/voices/haru_pilot_anchor.{wav,mp3}`)
  - Cole: `bf86a349-f56f-411a-89e5-01aefe51aa9d` (`audio/voices/cole_pilot_anchor.{wav,mp3}`)
- **Director-Approved Proof Clips (Quality Floor to Beat):**
  - `videos_480p/pilot_scene1_v1.mp4` (`seedance_2_6_flash`, `720p`)
  - `videos_480p/poc_seedance_dance_v3.mp4` (`seedance_2_6_flash`, `omni_reference`, `720p`)
- **Approved `2K` Storyboard Stills (`stills/storyboard_v2/`):** Includes sealed-glass `KF_11 v2` (`62756253-033e-4cf6-95ec-99db2b9a20ef`) & `KF_12 v3` (`b1a30164-bfe1-4488-b0d0-09d39364d505`), plus `stills/keyframes/v3_fixes/bay_wide_neon_lime_v3_2k.png` (`3b7a89af-1c97-45d4-bfd6-cb75fcda7234`).
- **Working Audio / Edit Tooling:** `previs/build_v02_cut.py` (sample-accurate 48 kHz PCM mixer that fixed FFmpeg's silent outro bug), `ops/edl_render.py`, `ops/review_board.py`.

## 2. Why `v02` (`review/cuts/cut_v02.mp4`) Failed (`2/10` — DO NOT PROMOTE TO `1080p`)
1. **Abused `start_image + end_image` across different poses/angles over `8–10s`** (`B1`, `B3`, `B5`–`B8`), causing sluggish rubber-band AI morphing instead of crisp cuts.
2. **Massively overstuffed prompts** (e.g., 7 distinct actions crammed into 8s `B7`), violating the "1 action + 1 camera move per shot" rule.
3. **Dropped unified Global Visual/Camera/Lighting DNA header AND dropped `@Elements` / `audio_references`** by switching everything to `kling_4_5_preview` `480p` start/end-only mode — abandoning `Seedance 2.6` (the exact model that produced both clips Robert actually liked).
4. **Shipped completely deaf** — ElevenLabs `speech_to_text` returned `401` (NOW FIXED by Robert) and `earshot 1.0.0` was installed (`listen: true`) but never fetched its ~1.1 GB models (`py -m earshot doctor --fetch`) and was never run.
5. **Rubber-stamped 9/10 first takes** off coarse 12-frame thumbnails instead of using the approved 3-take budget, Blender 5.3.1 blocking (`previs/master_set.py`), or alternate angles/models.

## 3. Locked Creative Decisions (Do Not Re-Litigate)
- **Contest:** `WCC Special: Zephyr` (`16:9`, `60–180s`, `by primeandpeculiar`, `OWL-NC-1.0`).
- **Sync Bay & Cast Locks:** Neon lime-green (`#39FF14`) floor pad + upward underlighting; bubblegum-pink translucent Hologram Haru in bodysuit ONLY (no skirt/halter); stressed, sweating, ultra-focused Chad Cole (never scared/panicked, never smiling).
- **Mech & Glass Physics:** Mech mirrors Cole's cute K-pop moves (`0–95%`), then wrist-mounted dual-blade X-slash with heavy viscous purple alien blood (`99.4% BLADES LIVE`). Overlook blast glass stays 100% solid cracked (never an open hole).
- **Ending Beat:** Scene 4 keeps distant slow-to-fast song breakdown rising into `"Show me how you did that."` → `"Uhh... no."` → smash-cut outro `THE FIFTH GEAR` / `by primeandpeculiar`.
- **Quality Bar:** Do NOT present a cut as ready until it legitimately clears **`8/10`**. Robert explicitly approved up to **3 takes per shot** plus **Blender previs / editing / model switching** when a scene isn't landing.

## 4. Audio Tooling Status for Claude
- **ElevenLabs API Key:** Permissions fixed (`speech_to_text` enabled) — verify on the first dialogue clip and enforce word-accuracy diff on every spoken take.
- **`earshot 1.0.0`:** **100% READY!** Installed at `C:\Users\Bots\AppData\Roaming\Python\Python312\site-packages\earshot` (`listen: true`, `measure: true`, `images: true`). Both listening models (`laion/larger_clap_general` & `MIT/ast-finetuned-audioset-10-10-0.4593`) are cached and `matplotlib 3.11.2` is installed — ready for `earshot timeline`, `earshot critique`, and `earshot sheet` immediately.

## 5. Exact Next Step for Claude
1. **All 7 Top-1% Workflow Upgrades are APPROVED & LOCKED** (2026-12-21) in `Content Factory/DIRECTOR.md`, `Content Factory/lessons_learned.md`, and `video-prompter-2/SKILL.md` (auto-synced to `C:\Users\Bots\.claude\skills\video-prompter-2\SKILL.md`).
2. Inspect `review/cuts/cut_v02.mp4` (plus `videos_480p/pilot_scene1_v1.mp4` and `videos_480p/poc_seedance_dance_v3.mp4` as the quality reference floor) and verify ElevenLabs `speech_to_text` + `earshot` work cleanly before spending credits.
3. Re-architect Scene 1–4 into **short, unified `2–5s` single-beat shots** (`1 action + 1 camera move`, `<= 80–120` lean I2V words) using a **verbatim Global Film DNA Header** across every prompt, **zero cross-angle `end_image` morphs**, proper model routing (keep `Seedance 2.6` / `Happy Wan Prime` for acting/dialogue/dance, short `start_image`-only clips for kinetic hits, Blender blocking after 2 failed takes), and mandatory **ElevenLabs STT + `earshot`** dual audio QA.
4. Roll one short **`15–20s` mixed vertical-slice proof** and get Robert's thumbs-up (`>= 8/10` trajectory, honest 5-pillar scorecard listing top 3 flaws first) *before* rolling the entire film.
