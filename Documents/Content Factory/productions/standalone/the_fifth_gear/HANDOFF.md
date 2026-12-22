# Project Handoff Baton (`HANDOFF.md`)

> Read `Content Factory/AGENTS.md`, `Content Factory/DIRECTOR.md`, `Content Factory/lessons_learned.md`, plus `STATE.md`, `production_constraints.json`, and `script_v2.md` in this folder before touching any files.

---

- **Last Model & Timestamp:** Claude · `2026-12-22 03:46 UTC`
- **Active Venture / Folder:** `Content Factory` — `C:\Users\Bots\Documents\Content Factory\productions\standalone\the_fifth_gear`
- **Phase / Gate:** `v03 proof slice cut (17.5s), waiting for Robert's score. v02 stays REJECTED (2/10).`

## 0. v03 Status (2026-12-22, read this first)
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
