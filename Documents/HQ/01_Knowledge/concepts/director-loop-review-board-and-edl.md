# Director Loop: Review Board, EDL & Throwaway Ref Sheets

- **Tags:** `#ai-film` `#director-loop` `#review-board` `#edl` `#audio-qa` `#kling`
- **Source:** ITOKIRI `DIRECTOR.md` — Shakhnazar Borboev / Higgsfield via PJ Ace (`https://higgsfield.ai/generate/@shakhnazar_borboev/itokiri?brief=1`) (`2026-12-17`)
- **Ventures:** `Content Factory`, `Ashbury Studios`, `Cinema Lab`

## Core Insight
Chat-based video notes fail because agents guess which shot you meant and break approved frames. Combining a **frame-accurate private review board** (`m:ss.s` comments + verdicts) with a **plain-text script-rendered EDL** turns every director note into a deterministic take/frame lookup and minimal surgical fix.

## Actionable Workflow / Rule
1. **Pre-Flight Limits & Order:** Read real model limits via connector, price batches first (`estimate_video_cost`), and lock in order: `Script → Story Rules → Designs (~8 options) → Ref Sheets → Pilot`.
2. **6-Frame Throwaway Ref Sheet (Start-Frame-Only Models):** Pack cast (full-body + 2 face CUs), locations, and props into one numbered-panel start frame (`2520×1080`). Prompt: *"hold ~6 frames, hard cut into scene, never return; panels are design ref only"*, then auto-trim at the cut. Clean leaked details on the panel; pass frame 1 of an approved shot as the **end frame** of a preceding shot to land transitions. (On native multi-ref models, pilot `@Elements` first.)
3. **Prompt State & Anti-Flat Acting:** Inject the short **story-rules list** and current physical state (wounds, props) into every prompt. Avoid flattening cues (*"calm"*, *"never shouting"*); describe SFX by comparison and forbid music inside takes.
4. **Whole-Film Rough Cut → Long Blocks:** Pilot sheet adherence, cut the entire film at 3 takes/scene first so pacing is judged as a film, then merge consecutive scenes into long blocks for costume/light/face continuity.
5. **Plain-Text EDL + Untouched-Shot Law:** Store cuts as `take, start_frame, end_frame, label` and render via script. Map every review-board timecode to its exact take/frame, apply the smallest fix (trim → frame cleanup → panel patch → re-roll), and **never alter an unmarked shot**.
6. **Blind-Agent Audio QA:** Agents cannot hear—verify dialogue via ASR (`faster-whisper`/STT), check loudness via FFmpeg meters, run audio-model checks (`earshot`) for acting/music bleed, and declare **"What I did not check"** on every cut card.

## Connected Concepts
- `concepts/ai-filmmaking-asset-first-pipeline.md` — Native `@Elements` & headless 3-panel sheets vs. start-frame throwaway sheets.
- `concepts/ai-video-model-routing-and-credits.md` — Two-speed 480p→1080p credit discipline to avoid 244-take burn.
- `concepts/ai-video-slop-triage-and-blocking.md` — Contact sheets, cut-pair audits (`reality-check`), and surgical 1-variable fixes.
- `concepts/ai-automated-editing-and-motion.md` — Script-driven FFmpeg/Resolve assembly and automated post loops.