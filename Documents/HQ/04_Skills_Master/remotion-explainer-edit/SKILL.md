---
name: remotion-explainer-edit
description: Plan-first Remotion visual-explainer editing skill using reference-matrix design rules, preview-still approval gates, and timestamped cue_sheet.md SFX passes. Built for G-CLONE-01 MOF breakdowns and AI Faceless Youtube explainers (never cinema or luxury client films).
---

# Remotion Explainer Edit

Use alongside `remotion-best-practices` to turn scripts, talking-head clips, or narrated segments into high-retention, design-system-consistent Remotion explainer videos.

## 1. Scope & Brand Firewalls
- **Use strictly for:**
  - `G-CLONE-01` MOF breakdowns, educational clips, and case-study Reels on the personal account
  - `AI Faceless Youtube` visual-explainer segments and data/pipeline sequences
- **Never use for:**
  - Cinema short films (`Content Factory`), film contests (`G-FILM-02`), or luxury commercial client films (`Ashbury Studios` client deliverables)
- **Rules to preserve:**
  - Maintain the strict ban on `"comment [word]"` / ManyChat engagement bait on Ashbury and personal accounts.
  - Always use Robert's restrained editorial palette (see `rules/design-rules.md`) — never clone another creator's red-accent styling verbatim.

## 2. Reference-Matrix Calibration Workflow
When building or refreshing a visual explainer style:
1. Collect ~15–20 top-performing reference clips in a local reference folder.
2. Build a master scene matrix with columns: `Scene Type | Design | Animations | When Used`.
3. Store per-scene assets under `references/<scene-slug>/` (`design.png`, `keyframes.png`, `breakdown.md`) and shared fonts/background textures under `assets/`.
4. Distill visual constraints into `rules/design-rules.md` and motion/audio rules into `rules/animation-rules.md`.

## 3. Plan-First 4-Gate Execution (Never Jump Straight to `.tsx`)
1. **Gate 1 — Line-by-Line Visual Plan:**
   - Split the script into beats targeting a `0.5–1.0s` visual refresh rhythm.
   - Map every beat to one of the 17 scene archetypes in `references/scene-archetypes.md` and attach reference screenshots before writing Remotion code.
2. **Gate 2 — Preview Stills Approval:**
   - Mask and track the speaker into the lower third (when A-roll applies).
   - Build modular scene components (e.g., `Hook.tsx`, `Pipeline.tsx`).
   - Render static **preview stills** at key timestamps and get human approval before compiling the full video.
3. **Gate 3 — Draft Video Compile:**
   - Render a draft vertical (`1080x1920`) or horizontal (`1920x1080`) edit enforcing `rules/design-rules.md` and `rules/animation-rules.md`.
4. **Gate 4 — `cue_sheet.md` & Sound Design Pass:**
   - Generate a timestamped `cue_sheet.md` (`Timestamp | Visual Event | Layer | SFX Cue | dB Target`).
   - Place SFX cues onto the timeline with clean headroom (`-14` to `-17 LUFS`, no clipping above `-1.0 dBTP`).
   - Render the final 1080p MP4 after verifying sync and readability.

## 4. Bundled References
- `rules/design-rules.md` — 3-zone vertical layout, editorial palette, backgrounds, typography, and shape theory.
- `rules/animation-rules.md` — Refresh cadence, spring physics, and mandatory QA/audio gates.
- `references/scene-archetypes.md` — 17-row scene archetype matrix and per-scene calibration structure.
