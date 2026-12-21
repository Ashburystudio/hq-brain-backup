# AI Video Slop Triage & Blocking Ladder

- **Tags:** `#qa` `#anti-slop` `#blocking` `#blender-previs` `#reality-check`
- **Source:** Higgsfield Workshop (`https://www.youtube.com/watch?v=38f14vHSCFo`), Passport Rush (`https://www.youtube.com/watch?v=reFzEtCG_m8`), 72-Hr Ad (`https://www.youtube.com/watch?v=ktGkJfxNN9M`), Credit Burn (`https://www.youtube.com/watch?v=sCukTWZEt7Q`), Realism (`https://www.youtube.com/watch?v=1BzzdY-nK9A`), Hybrid Anim (`https://www.youtube.com/watch?v=mu_8D93Dkik`) (`2026-12-17`)
- **Ventures:** `Ashbury Studios`, `Content Factory`, `Cinema Lab`, `AI Faceless Youtube`

## Core Insight
Never polish cinematography on top of broken physics or logic. Audit every take bottom-up through a 3-tier slop hierarchy, fix small defects at the reference/frame level rather than re-rolling full scenes, and escalate spatial blocking visually when text drifts.

## Actionable Workflow / Rule
- **3-Tier Slop Hierarchy (Fix Bottom-Up):**
  1. `Integrity`: Morphing, broken physics, scale drift (fix first; directing cannot save broken physics).
  2. `Logic`: Continuity breaks, unmotivated reactions, hidden prop-sheet errors (e.g., RHD steering wheel).
  3. `Cinema`: Flat fill lighting, plastic skin, oversharpening, mushy backgrounds, zero DoF, neon/CG clichés.
- **Surgical Fix Discipline:** When camera/physics already work and only one micro-beat misses, run **0-variable Batch-and-Splice** (roll 2–3 identical draft takes and splice Take A + Take B before rewriting); otherwise change only **1 variable** per re-roll. Fix garbled labels/signs by exporting a frame into Seedream, use `Object Swap` for character swaps, run **Object-Swap Match Cuts** (render clean action clip first, then pass `@Video 1` + target sheet through `Seedance 2.5 Edit` or verified `Genjutsu` to preserve camera/lighting across subject swaps), and match listener eye/blink beats.
- **Blocking Escalation Ladder:** (1) Stick-figure/top-down floor plan → (2) **2-second wide contact shot** at clip start (trim in post) → (3) Self-filmed `@video1` motion ref → (4) Fast **Three.js gray-box** for dialogue blocking → (5) Plain-gray **Blender previs** (zoomed out for spatial context) for complex vehicles, physics, and commercial locks.
- **5-Block Prompt Structure:** (1) Scene Context & Style (first 20% holds highest weight) → (2) Active Refs (`100% match`) → (3) Beat-by-Beat structure → (4) Locks (`no music, SFX only`) → (5) Animation principles.

## Connected Concepts
- `concepts/ai-filmmaking-asset-first-pipeline.md` — Preventing slop upstream via clean references.
- `concepts/ai-video-model-routing-and-credits.md` — Testing blocking cheaply in 480p drafts.
- `concepts/ai-automated-editing-and-motion.md` — Trimming contact shots and polishing cuts in post.
