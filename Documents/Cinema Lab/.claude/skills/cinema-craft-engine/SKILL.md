---
name: cinema-craft-engine
description: Translate master film directors (Villeneuve, Nolan, Deakins, Fincher, Kubrick) and composers/sound directors (Hans Zimmer, classical masters, theatrical mixing) into concrete AI prompting, shot, sound-spotting, and clip-analysis rules.
---

# Cinema Craft Engine

Read `AGENTS.md`, `library/master-directors.md`, and `library/sound-and-composers.md` before running a craft study or clip analysis.

## Core Cinema Principles (Non-Negotiable)
1. **Story Before Spectacle:** Visual beauty without a dramatic spine fails immediately. Every piece needs a clear dramatic question, escalating pressure, an emotional turn, and an earned ending.
2. **Director-Grade Visual Grammar:** Apply motivated lighting, deliberate focal length & depth planes, screen-direction continuity, and restrained camera physics—never random AI camera swoops.
3. **Sound-First Cinema:** Never treat audio as "post-processing polish." Design the **Spotting Sheet** (room tone, hard-synced foley, designed transitions/silence, thematic motif) alongside the shot list.

## Analyzing Reference Clips Dropped in `drop/`
When Robert drops a reference film, commercial, or AI clip into `drop/`:
1. Run:
   ```powershell
   py ops/clip_analyze.py drop/<filename>
   ```
   This extracts opening frames (`hook-sheet.jpg`), scene-cut frames (`scenes-sheet.jpg`), shot-length pacing distribution (`min / median / avg / max`, cuts/sec), AND **FFmpeg `ebur128` audio dynamics** (`Integrated LUFS`, `Loudness Range LRA`, `True Peak dBTP`) into `facts.md`, then moves the clip to `done/`.
2. Inspect `facts.md`, `hook-sheet.jpg`, and `scenes-sheet.jpg` (open single frames only when a contact-sheet tile isn't clear).
3. Diagnose why the clip feels cinematic (or why an AI test clip failed):
   - **Pacing curve:** Do shot lengths breathe (e.g., 4s hold before a 0.8s impact sequence) or feel flat/arbitrary?
   - **Lighting & texture:** Is light motivated from one direction with depth, or plastic/flat?
   - **Audio dynamics:** Does LRA (`6–12 LU`) show real quiet-to-loud contrast and clean silence, or is it squashed (`<4 LU`) / muddy?

## Writing a Craft Study (`craft-studies/YYYY-MM-DD-<topic>.md`)
Use `templates/craft-study-template.md` to translate any director, composer, or cinematic problem into deterministic AI rules (Shot Card fields, prompt constraints, sound-spotting rules, and Critic/QA failure checks).
