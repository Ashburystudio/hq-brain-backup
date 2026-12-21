# RED — Post-Production Review & Continuous Improvement Report

**Project:** `RED` (`Runtime Contest` Hackathon Entry — `2bf40d71-9f66-46e1-ba35-96095453018f`)  
**Review Date:** `2026-12-13`  
**Final Master:** [RED_FINAL_1080p_WATERMARKED.mp4](file:///c:/Users/Bots/Documents/Content%20Factory/productions/standalone/red/RED_FINAL_1080p_WATERMARKED.mp4) (`1920×1080`, `24 fps`, `77.96s`, `52.32 MB`, `-13.6 LUFS`, `-1.5 dBTP`)  
**Thumbnails:** [RED_thumbnail_B.png](file:///c:/Users/Bots/Documents/Content%20Factory/productions/standalone/red/thumbnails/RED_thumbnail_B.png), [RED_thumbnail_A.png](file:///c:/Users/Bots/Documents/Content%20Factory/productions/standalone/red/thumbnails/RED_thumbnail_A.png)

---

## 1. Project Debrief
- **Brief & Contest Locks:** `45–90s` `16:9` wordless 3D Pixar-style rom-com proving *"My life will start once I get there"* false at a stuck red light; required unambiguous green before credits, unaltered `16:9` watermark, `100%` AI audio, and all AI visuals inside `Runtime Contest`.
- **Stack Used:** `Nano Banana 3` (`2K` stills & key-art thumbnails), `Seedance 2.5` (`480p` drafts -> native `1080p`), legacy `Happy Wan` salvaged clips (`02`, `04`, `06`, `15`, `23`), `ElevenLabs MCP` (`music_v2` + SFX, `23` MP3s), `Blender 5.3.1` (`blender-previs`), Python/PIL/FFmpeg (`build_red_cut.py`, `composite_1080p_blinkers.py`), `reality-check`.
- **Cost & Credit Accounting:** Started at `7,753.69 cr`, ended at `5,594.94 cr` -> **`2,158.75 cr` total spent**. **`512.00 cr` (`8 × 64 cr`)** was pure rework from promoting `17` clips to `1080p` before picture lock and having to replace `8` of them in Checkpoint 8B.
- **Asset Volume (Pre-Cleanup):** **`519.48 MB`** across `36` saved stills (`4` versioned folders), `106` local MP4s (`16` salvaged, `6` bonus, `41` `videos_draft`, `9` `videos_draft_v4`, `30` `videos_1080p`, `3` roughcuts, `1` final), `26` Blender renders, and `23` audio MP3s.
- **Revision Cadence:** `8+` major checkpoints (CP1–CP8B + Option 1 audit + Thumbnail pass), including `6` re-roll loops on intersection stills (`13`/`17`/`19b`) and `6` attempts on Shot `14` wedding before Blender blocking solved it on Attempt 1.

---

## 2. Calibrated Creative Assessment (Director Sign-Off)

*Benchmarked against high-end commercial / short-film standards, calibrated with Robert's final Director scoring:*

| Criterion | Score | Assessment & Evidence |
| :--- | :---: | :--- |
| **Concept** | **8.5 / 10** | Original premise with strong irony and a smart moving-boxes callback (`02` -> `22`/`25`). |
| **Storytelling** | **3.5 / 10** | **Severely overstuffed for ~78s.** Trying to compress 20 years (stranger arrival, courtship, wedding, aging, green light, refusal, impatient kid, baton pass) left zero room for scenes to breathe. Story logic also breaks on abrupt jumps (`17_aging` porch -> `19a` cars; `23` Hal waving in car -> `24_porch` empty cars & porch embrace). Probably belonged in a 10–20 min format or a radically simpler 3-beat short. |
| **Cinematography** | **6.8 / 10** | Clean Camera A visual spine and clear OTS angles (`19b`/`20`), but over-static framing (`~40%` on Camera A) and jarring `480p` salvage quality drop (`23`). |
| **Visual Quality** | **7.0 / 10** | Native `1080p` `Seedance 2.5` shots and `2K` thumbnails look strong; upscaled `480p` salvaged shots (`02`, `04`, `06`, `15`, `23`) noticeably clash when cut adjacent to `1080p`. |
| **Art Direction** | **7.8 / 10** | Warm cohesive Mojave palette, effective pre-Shot-18 green-browning (`selectivecolor`), clean serif `R E D` cards. |
| **Consistency** | **3.0 / 10** | **Major weakness.** Even after final fixes, June visibly de-ages in `19b` next to grey-haired Hal (`19a`/`20`), `23` clashes in light/signal/house continuity, and huge time/credits were burned fighting intersection layout drift (`13`, `14`, `17`, `19b`). |
| **Editing & Pacing** | **4.0 / 10** | Rushed cut rhythm forced by trying to cram 26 beats into `78s`; viewers cannot absorb emotional turns or character development cleanly at 2.5–3.5s per life milestone. |
| **Sound** | **5.0 / 10** | Instrumental discipline (`M1_v2`/`M2_v2`) and `-13.6 LUFS` loudness fixed early vocal clutter, and blinker sync improved, **but** overall audio felt below studio bar: generic foley textures, aggressive `car_passby` rev, and an unearned *"everything is wrapped up nicely"* ending piano cadence (`M2_v2`) rather than a signature handcrafted sonic motif. |
| **Emotional Impact** | **2.0 / 10** | Minimal emotional payoff because rushed pacing + continuity jumps prevented the audience from investing in Hal & June's relationship before asking for a tearful resolution. |
| **Contest / Brand Alignment** | **9.0 / 10** | Meets every `RUN:TIME` rule (`77.96s`, `16:9` `1080p`, green reveal, unaltered watermark, `100%` AI audio, `Runtime Contest` generation history). |
| **Professional Polish** | **5.0 / 10** | Salvaged from rough AI draft chaos into a passable contest entry with clean final blinkers, **but** still unfinished against commercial standards and needed extra production days + cleaner 3D-driven pipeline discipline. |
| **OVERALL SCORE** | **4.0 / 10** | **Strong core concept undermined by script-to-runtime overstuffing, late 3D/Blender adoption, consistency leakage, premature `1080p` spend, and under-developed sound design.** |

---

## 3. Root Causes of Significant Problems
1. **No Script-Only & Runtime-Fit Gate 0:** Visual generation began before stripping the story down to plain scenes + action/dialogue beats with realistic target seconds per beat. That hid the fact that 20 years of relationship beats could not breathe inside `78s`.
2. **Missing Master Blender 3D Set & Animated Video Blocking:** Prompting 6 angles of a 4-way crossroads via 2D text caused 6 re-roll loops; meanwhile skipping animated Blender clay blocking (`animatic.mp4`) on complex motion shots forced video models to guess car paths and gestures.
3. **Weak Early `reality-check` Enforcement:** Agents showed repeated geometry, traffic-light, closed-glass clipping, driving-background (`absdiff`), and misaligned-blinker errors to the Director instead of catching and blocking them programmatically first.
4. **No Locked Multi-Age Character Sheets:** Having no single locked Young + Older turnaround sheet for Hal and June allowed June to de-age in `19b` and caused multi-round face/wardrobe drift.
5. **No "PERFECT 480p Complete Cut" Gate (`512 cr` Waste):** Promoting `17` clips to `1080p` before watching and signing off on a complete, audio-mixed, VFX-synced `480p` film guaranteed expensive `1080p` rework.
6. **Below-Bar Audio Craft:** Audio was built as utilitarian click/SFX fills instead of an `audio-master` + `earshot`-critiqued sound world with custom `composition_plan` music and cohesive diegetic textures.

---

## 4. Prioritized Improvement Register (Actioned in Studio Systems)

| Priority | Problem | Implemented / Target System Fix | Measurement |
| :---: | :--- | :--- | :--- |
| **P0** | Overstuffed story crammed into tight runtime | **Gate 0 (Script-Only + Timing Check)** added to `GEMINI.md` & `lessons_learned.md`: review raw scene/dialogue script + sec/beat before any 3D/visual gen | Story-to-runtime sign-off before Shot 1 still |
| **P0** | Repeated intersection/perspective & motion errors | **Master Blender 3D Set + Animated Clay Blocking (`animatic.mp4`)** codified in `GEMINI.md`, `lessons_learned.md`, and `blender-previs/SKILL.md` | `>= 80%` first-pass still/motion approval |
| **P0** | Obvious/repeated visual errors reaching Director | Upgraded `reality_scan.py` (`parked-roi-check`, `uv-zoom-probe`) + **Defect Regression Memory** rule in `reality-check/SKILL.md` | `0` repeat errors or misplaced VFX overlays |
| **P0** | Wasted `1080p` credits before film lock (`512 cr`) | **Hard `PERFECT 480p Complete Cut` Gate** in `GEMINI.md` & `lessons_learned.md` + `<= 3` chunked `1080p` promotions | `0 cr` discarded `1080p` promotions |
| **P1** | Character age/wardrobe drift (`19b` June) | **Locked Multi-Age Character Sheets** required on Day 1 in `GEMINI.md` & `lessons_learned.md` | `0` age/wardrobe mismatches across cuts |
| **P1** | Sub-studio audio & cheap ending score | Elevated `audio-master` + `earshot` + ElevenLabs `composition_plan` bar in `GEMINI.md` & `lessons_learned.md` | Full audio-first mix review at `480p` lock |
| **P2** | Mixed `480p`/`1080p` salvage seams & `519 MB` clutter | Zero-salvage `1080p` parity rule + built `Content Factory/ops/archive_project.py` | `< 350 MB` archived footprint; `100%` `1080p` |

---

## 5. Retained Knowledge (`RED`)
- **[PROVEN]** Master Blender 3D clay guides turn 5× failing multi-object/intersection prompts into Attempt-1 passes (`Shot 14`).
- **[PROVEN]** `4×` zoomed `0.005`-UV lamp probing + OFF-dim/ON-bloom compositing eliminates floating VFX overlays (`11/11` shots).
- **[PROVEN]** Frame-exact FFmpeg filtergraph cuts (`trim=end_frame=N`) + 2-pass `ebur128` loudnorm lock zero A/V drift (`77.96s`, `-13.6 LUFS`).
- **[PROVEN]** Textless `2K` key-art plates (`Nano Banana 3`) + post-composited typography with `320×180` feed check yields studio thumbnails on Attempt 1.
- **[TESTED]** Quantitative `parked-roi-check` (`absdiff < 4.5` on exterior window ROIs) cleanly catches AI driving parallax before Director review.
- **[TESTED]** Chunking `seedance_2_5` `1080p` promotions to `<= 3` concurrent jobs avoids Higgsfield's false `"Out of credits"` concurrency lock.
- **[OBSERVED]** Pre-gestured start frames (`22b_start.png` hand already over watch) bias `Seedance 2.5` away from preceding actions; keep start poses neutral.

---

## 6. Performance Tracking Baseline (`RED` = Studio Benchmark #1)
- **Overall Creative Score:** `4.0 / 10` (Target Next Project: `>= 7.5 / 10`)
- **Total Higgsfield Spend:** `2,158.75 cr` (`512 cr` `1080p` rework) -> Next target: `0 cr` `1080p` rework
- **Assets Generated / Final Shots:** `36` saved stills (`~60+` rolls) & `75` video gens (`50` drafts + `25` `1080p`s) for `26` shots -> Next target: `<= 1.4×` stills, `<= 1.3×` drafts, `1.0×` `1080p`
- **Checkpoints:** `8+` -> Next target: `<= 4`

---

## 7. Top 5 Priorities for Next Project
1. **Run Gate 0 Script-Only + Timing Check first** — validate story fit to target runtime (and escalate to 10–20 min if needed) before touching visuals.
2. **Build 1 Master Blender 3D Set + Multi-Camera Rig + Animated Clay Blocking (`animatic.mp4`)** for both stills and complex video shots.
3. **Lock Character Sheets for every age/wardrobe state on Day 1** (and ban mixed `480p` legacy salvage in `1080p` cuts).
4. **Enforce automated `reality-check` gates + Defect Regression Memory** (`parked-roi-check`, `uv-zoom-probe`, tile-by-tile verification) so zero obvious or repeat errors reach you.
5. **Lock a PERFECT complete `480p` film (with `audio-master` + `earshot`-vetted sound) before spending `1` credit on `1080p`**.

---

## 8. The Ultimate Question
> *"If we produced `RED` again tomorrow, what would we do differently to achieve a better result with less time, fewer resources, and less unnecessary work?"*

1. **Before spending 1 credit:** Write the script as pure scenes + exact beat timings (`sec/beat`). Immediately recognize that a 20-year arc either needs a 10–20 min runtime OR a tighter 3-turn `75s` script (Hal waiting -> June arriving & one shared season -> Green light & turning signals off), eliminating unfocused montage clutter.
2. **Hour 0–1 (Blender + Character Lock):** Build **one** reusable Blender Mojave crossroads set (`cam_A`, `cam_OTS_hal`, `cam_OTS_june`, `cam_wedding`, `cam_dusk`) plus animated clay `animatic.mp4` guides for motion shots (`10`, `14`, `22`, `22b`, `23`, `25`), alongside locked Young & Older turnaround sheets for Hal and June.
3. **Hour 1–3 (`480p` Complete Cut + Studio Sound):** Roll stills + `Seedance 2.5` `480p` drafts guided by Blender blocking, gate every shot automatically through `reality-check` (`absdiff < 4.5`, `0.005`-UV zoomed probes, `0` repeat defects), design bespoke thematic `composition_plan` score + realistic acoustic-matched foley vetted via `earshot`, and iterate at `480p` until the entire assembled film is genuinely **100% locked**.
4. **Hour 3–3.5 (Single-Pass `1080p` + Cleanup):** Promote ONLY the locked `480p` shots once in `<= 3`-job chunks (`0` wasted `1080p` rework), render `1080p` master + `2K` thumbnails, and run `ops/archive_project.py`.
